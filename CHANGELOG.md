# Changelog

## 1.0.1

Adds the SkillEvaluator baseline.

SkillEvaluator rubric pass (Tier 1 RUBRIC_EVAL structural-edit 75.5 → targets example_quality): worked end-to-end examples for all three skills (three distinct operating modes each: paste/file/embedded), ambiguity and conflicting-anchor protocols, embedded-mode reconciliation — dataset case se-004 now expects plan-only output, matching the file's rule. Tier 3 fixes: structural-edit cases se-002..se-004 and se-008..se-012 staged with task fixtures under `evals/files/` (declared via each case's `files` key) instead of prompts referencing absent material; le-010 hardened with a deterministic `output_contains` check; negative (`expected_skill: null`) coding cases added to all three skills (dataset-sufficiency). Descriptions gain an exclusion branch ("Not for: …"). writing-for-agents pass: "Queries that fire" sections dropped (description is the single pointer), descriptions front-load leading words, tier legend aligned across siblings (`[weak alone]` = fire only when it repeats or stacks in one place), steelman question canonical ("If this was chosen on purpose, what job is it doing here?"), voice-consistency seam-test verification promoted to its own numbered step, voice-consistency gains the unreadable-file protocol and a flag-list label, structural-edit Phase 4 states plainly that proposal approval authorizes a new file while in-place overwrite needs the word `overwrite`.

All three skills gained `metadata.author`/`metadata.tags`, Purpose/Prerequisites/Limitations/Troubleshooting sections; worked examples are fenced code blocks. line-editor moved its flag vocabulary to `references/flag-vocabulary.md`; voice-consistency and structural-edit moved theirs in the same way. SKILL.md files now carry the workflow and sources only. Descriptions shortened to ≤200 chars for discoverability.

Tier 3 contract pass (advisory tier; no assertion golf): timeout 300→600; map-first guardrail in voice-consistency (map is the deliverable, asking is the tiebreaker); literal error-string/code-symbol/config-key identifiers verbatim exempt; vc-012 staged with a fixture; boundary/redirect phrasings added to the worked examples of all three skills after evaluator feedback.

Restraint-gate rework from a live-edit postmortem: tonal-range voice mapping (baseline + intentional peaks), steelman-first intent check in Phase 3, `[strong]` renamed to `[inspect]` with a mechanical-vs-stylistic high-bar sentence, judgment-calls separated from proposed fixes, elevation caveats inside §6, §8, §14, §36, dynamic-range anchor in both sibling skills.

## 1.0.0

Initial release. Three skills:

- **line-editor** — 36 flags in five families (cut & economy, actor & action, Orwell's diagnostics, flow & coherence, register & candor), each tier-tagged `[strong]`, `[cluster]`, or `[weak alone]`; phased workflow (read → flag → restraint gate → surgical apply); sources embedded (Lanham's Paramedic Method, Digital.gov Plain Language, Orwell's *Politics and the English Language*, Williams, Zinsser, Dreyer).
- **voice-consistency** — 14 flags across register & tone, person & viewpoint, tense & mood, terms & style sheet, repetition across sections; seam-test verification; sources embedded (Zinsser's *On Writing Well*, Digital.gov, Dreyer, Williams).
- **structural-edit** — 15 flags across thesis & spine, order & pacing, cross-section redundancy & contradiction, signposting; outline-to-outline diff; new-file revisions by default; sources embedded (Zinsser, Williams, Pinker's *The Sense of Style*).

All three were reviewed in draft by a five-model pass (GPT-6.1 Terra, GLM 5.3, Inkling-class, Muse Spark, DeepSeek-class) and audited against writing-for-agents. No skill references any other skill.
