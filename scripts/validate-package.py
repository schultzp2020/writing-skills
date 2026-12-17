#!/usr/bin/env python3
"""Check the writing-skills package without external dependencies."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["line-editor", "voice-consistency", "structural-edit"]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def require_match(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        fail(message)
    return match


def read_skill(name: str) -> str:
    path = ROOT / "skills" / name / "SKILL.md"
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        fail(f"cannot read {path.relative_to(ROOT)}: {error}")


def check_skill(name: str) -> None:
    text = read_skill(name)
    frontmatter = require_match(
        re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL),
        f"{name}: missing YAML frontmatter",
    ).group(1)
    if not re.search(rf"^name: {re.escape(name)}$", frontmatter, re.MULTILINE):
        fail(f"{name}: frontmatter name does not match its directory")
    for key in ("description:", "license: MIT"):
        if key not in frontmatter:
            fail(f"{name}: frontmatter missing {key.rstrip(':')}")
    if not re.search(r'version: "\d+\.\d+\.\d+"', frontmatter):
        fail(f"{name}: metadata version missing or not semver")
    for section in ("## How to work", "## When not to act", "## Source"):
        if section not in text:
            fail(f"{name}: missing required section: {section}")
    legend_paths = [ROOT / "skills" / name / "references" / "flag-vocabulary.md"]
    legend_ok = name == "structural-edit" or any(
        lf.exists() and "tier tags" in lf.read_text(encoding="utf-8").lower()
        for lf in legend_paths
    )
    if not legend_ok:
        fail(f"{name}: tier-tag legend missing (SKILL.md and references/)")


def check_manifests() -> None:
    for relative, required in (
        (".claude-plugin/plugin.json", None),
        (".claude-plugin/marketplace.json", "plugins"),
        (".cursor-plugin/plugin.json", None),
        ("package.json", "pi"),
    ):
        path = ROOT / relative
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            fail(f"{relative}: {error}")
        if required and required not in data:
            fail(f"{relative}: missing {required!r}")
    pi_skills = json.loads((ROOT / "package.json").read_text())["pi"]["skills"]
    for skill in SKILLS:
        if f"./skills/{skill}" not in pi_skills:
            fail(f"package.json pi.skills missing ./skills/{skill}")


def check_docs() -> None:
    for doc in ("README.md", "CHANGELOG.md", "AGENTS.md"):
        text = (ROOT / doc).read_text(encoding="utf-8")
        for name in SKILLS:
            if name not in text:
                fail(f"{doc}: does not mention {name}")


for skill in SKILLS:
    check_skill(skill)
check_manifests()
check_docs()
print(f"OK: {len(SKILLS)} skills, manifests, docs")
