# Writing Skills

This file explains how to change the skills without breaking the package or the prompts.

## What this repo contains

Three agent skills written in Markdown under `skills/`: `line-editor`, `voice-consistency`, `structural-edit`. `SKILL.md` in each directory is the source of truth. The repo has no build step.

Keep each skill portable. Do not write instructions that limit it to one agent vendor.

## Key files

- `skills/<name>/SKILL.md` — portable YAML frontmatter, the phases, the flag vocabulary, the restraint gate, the embedded sources.
- `README.md` — installation, use, the three-skill pipeline.
- `CHANGELOG.md` — release notes, newest first. Keep old notes as they shipped.
- `package.json` — pi package manifest; `pi.skills` points at the three skill directories. Do not add a `version` field.
- `.claude-plugin/plugin.json` and `.cursor-plugin/plugin.json` — plugin manifests pointing at the same directories.
- `.claude-plugin/marketplace.json` — Claude marketplace entry.
- `agents/` — display name, short description, default prompt per skill (OpenAI-compatible agents).
- `scripts/validate-package.py` — dependency-free check run in CI.

## Invariants (do not break)

- **Skills never reference each other.** A skill must not name a sibling, call one, or delegate to one. If they share machinery, duplicate it. The house rule is no cross-references, period.
- **Each skill is self-contained:** its tier legend (`[strong]` / `[cluster]` / `[weak alone]`, where used), restraint gate, injection guard, and return modes are defined in the file itself.
- **Flags are numbered and stable.** Old released notes keep the numbers their release used; new flags take the next free number.
- **Candidate, not a verdict**, always. No flag may be written as a mechanical find-and-replace.
- **Quoted source text is quoted; paraphrase is marked as such.** Verify any new quotation against the actual edition before adding it.
- **Propose-first is the default.** Embedded mode is the only mode that returns final text without a gate, and it is always the caller's choice, never the skill's.
- Run `python3 scripts/validate-package.py` before pushing.

## Editing a skill

1. Make the change in one `skills/<name>/SKILL.md`.
2. Keep the flag numbering stable (see invariants).
3. Update the inline example if you changed a flag.
4. Update `CHANGELOG.md`.
5. Run the validator; CI runs it too.
