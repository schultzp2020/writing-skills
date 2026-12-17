# Changelog

## 1.0.1

Adds the SkillEvaluator scaffold.

SkillEvaluator rubric pass. All three skills gained worked example traces across paste, file, and embedded modes, ambiguity and conflicting-anchor protocols, and embedded-mode reconciliation (case se-004 now expects plan-only output, matching the file). Evals: structural-edit cases se-002–se-004 and se-008–se-012 stage task material under `evals/files/` via the case's `files` key; le-010 gained a deterministic `output_contains` check; every dataset gained a negative non-trigger coding case. Descriptions carry a "Not for:" exclusion branch.

Restraint-gate rework from a live-edit postmortem. Voice anchors now map tonal range (baseline plus intentional peaks). Phase 3 leads with a steelman check — "If this was chosen on purpose, what job is it doing here?" Stylistic bets default to Keep when the surrounding prose does not undermine them. `[strong]` renamed `[inspect]`. Phase 4 splits findings into clear snags, judgment calls, and Keep. Elevation caveats ride on §6, §8, §14, §36.

All three skills gained `metadata.author`/`metadata.tags`, Purpose/Prerequisites/Limitations/Troubleshooting sections, and fenced worked examples. Each flag vocabulary moved to `references/flag-vocabulary.md`; SKILL.md carries the workflow only. Descriptions shortened to ≤200 characters.

Tier 3 contract pass (advisory): timeout 300→600; map-first guardrail in voice-consistency; identifiers (literal error strings, code symbols, config keys) are verbatim exempt; vc-012 staged with a fixture; fire phrasings and boundary cases in worked examples.

## 1.0.0

Initial release. Three skills:

- **line-editor** — 36 flags in five families (cut and economy, actor and action, Orwell's diagnostics, flow and coherence, register and candor); phased workflow (read, flag, restraint gate, surgical apply); sources embedded (Lanham's Paramedic Method, Digital.gov Plain Language, Orwell's *Politics and the English Language*, Williams, Zinsser, Dreyer).
- **voice-consistency** — 14 flags across register and tone, person and viewpoint, tense and mood, terms and style sheet, repetition across sections; seam-test verification; sources embedded (Zinsser's *On Writing Well*, Digital.gov, Dreyer, Williams).
- **structural-edit** — 15 flags across thesis and spine, order and pacing, cross-section redundancy and contradiction, signposting; outline-to-outline diff; new-file revisions by default; sources embedded (Zinsser, Williams, Pinker's *The Sense of Style*).

All three were reviewed in draft by a five-model pass (GPT-6.1 Terra, GLM 5.3, Inkling-class, Muse Spark, DeepSeek-class) and audited against writing-for-agents. No skill references any other skill.
