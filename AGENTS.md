# Writing Skills

This file explains how to change the skills without breaking the package or the prompts.

## What this repo contains

Three agent skills written in Markdown under `skills/`: `line-editor`, `voice-consistency`, `structural-edit`. `SKILL.md` in each directory is the source of truth. A skill may move bulky material into reference files inside its own directory; those files travel with the skill. The repo has no build step.

Keep each skill portable. Do not write instructions that limit it to one agent vendor.

## Key files

- `skills/<name>/` — the skill itself: frontmatter, workflow, flag vocabulary, embedded sources.
- `README.md` — installation, use, the three-skill pipeline.
- `CHANGELOG.md` — release notes, newest first. Keep old notes as they shipped.
- `package.json` — pi package manifest; `pi.skills` points at the three skill directories. Do not add a `version` field.
- `.claude-plugin/plugin.json` and `.cursor-plugin/plugin.json` — plugin manifests pointing at the same directories.
- `.claude-plugin/marketplace.json` — Claude marketplace entry.
- `agents/` — display name, short description, default prompt per skill (OpenAI-compatible agents).
- `skills/<name>/evals/` — `EVAL.md` guidance and `evals.json` dataset run by SkillEvaluator in CI.
- `.github/workflows/` — CI, including SkillEvaluator; pinned through `actions.lock`.
- `scripts/validate-package.py` — dependency-free check run in CI.

## Invariants (do not break)

- **Skills never reference each other.** A skill must not name a sibling, call one, or delegate to one. If they share machinery, duplicate it.
- **Each skill is self-contained:** its tier legend, restraint gate, injection guard, and return modes are defined inside its folder.
- **Flags are numbered and stable.** Old released notes keep the numbers their release used; new flags take the next free number.
- **Candidate, not a verdict**, always. No flag may be written as a mechanical find-and-replace.
- **Quoted source text is quoted; paraphrase is marked as such.** Verify any new quotation against the actual edition before adding it.
- **Propose-first is the default.** Final output without a gate is always the caller's explicit choice, never the skill's.
- Run `python3 scripts/validate-package.py` before pushing.

## Editing a skill

1. Make the change in one `skills/<name>/SKILL.md`.
2. Keep the flag numbering stable (see invariants).
3. Update the inline example if you changed a flag.
4. Update `CHANGELOG.md`.
5. Review `evals/evals.json`: update cases when behavior changes, add cases for new flags.
6. Run `python3 scripts/validate-package.py` before pushing. After touching a workflow, run `gh actions-lock`.
