# Writing Skills

Three agent skills for editing existing prose, built on the same format as [Humanizer](https://github.com/blader/humanizer): a candidate-only pass, a restraint gate, and source-grounded diagnostics. Use them in Claude Code, Codex, Pi, or any agent that supports skills.

**Line Editor** — line-level tightening without flattening the author's voice. Thirty-six flags across cut/economy, actor-action alignment, Orwell's diagnostics, flow, and register, each with a tier tag (`[inspect]`, `[cluster]`, `[weak alone]`) and a one-example fix. Reads the whole piece, states the voice anchors, proposes grouped findings, waits for approval.

**Voice Consistency** — one voice from first line to last. Finds register whiplash, person/POV/tense drift, term swap, style-sheet drift, and repeated boilerplate across sections. Chained to nothing; reads the piece against its own dominant voice.

**Structural Edit** — architecture, not sentences. Finds buried theses, sagging middles, pacing inversions, repeated sections, internal contradiction, and sections without a job. Proposes an outline-to-outline diff and never touches the original without explicit consent.

They compose: structural decisions first, unity second, lines last.

**Before (Line Editor):**
> The point I wish to make is that the functionality of the dashboard constitutes an improvement with respect to usability. It is widely known that users are very appreciative of the responsiveness of the interface in most circumstances.

**After:**
> The dashboard is more usable, and users notice: the interface responds faster than the old one did.

## Installation

Once installed, invoke with `/line-editor`, `/voice-consistency`, or `/structural-edit`.

**Pi:** add the repo as a package (`package.json` declares all three skills).

**Claude Code / Claude desktop:** add it as a marketplace plugin:

```
/plugin marketplace add schultzp2020/writing-skills
/plugin install writing-skills@writing-skills
```

**Skills CLI (any supported agent):**

```bash
npx skills add schultzp2020/writing-skills --global --agent '*'
```

**Manual:** copy each skill folder (`skills/<name>/`, including any `references/`) into your agent's skill folder.

## Usage

```
/line-editor
[paste the draft]
```

```
/voice-consistency
[paste the draft — or name a file]
```

```
/structural-edit
[paste the outline or the draft]
```

All three read the whole piece before flagging anything, group findings by pattern with before/after examples, and wait for approval before touching text — except embedded mode — line-editor and voice-consistency return the final text only; structural-edit returns a plan only. File mode changes prose only: code blocks, inline code, commands, paths, YAML metadata, data, and link targets stay verbatim.

Each skill carries its sources inline (Lanham, Digital.gov, Orwell, Williams, Zinsser, Dreyer, Pinker): verified quotations where marked, paraphrase elsewhere, full citations at the end of each file. No network fetch is needed to run them. line-editor keeps its 36-flag vocabulary in `references/flag-vocabulary.md` (progressive disclosure); SKILL.md stays lean and the flag list loads on demand.

## House rules

These constraints are deliberate; keep them when editing the repo:

- **No references to other skills.** Each skill is self-contained: its tier legend, restraint gate, injection guard, and return modes live in its own file. Scope fences are stated as scope, never as "use the other skill."
- **Candidate, not a verdict.** Every flag is a diagnostic; the restraint gate decides on voice grounds before any edit is proposed.
- **Propose first.** None of the three rewrites before approval, except when the caller explicitly asked for application (embedded mode).
- **Sources embedded, honestly.** What is quoted is quoted; what is paraphrased is marked as such; editions are named.

## Skill evaluation

Each skill ships with an `evals/` folder (`EVAL.md` guidance plus 13 cases each (a negative, non-trigger case per skill)) run by [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) in CI: `.github/workflows/skill-checks-all-tiers.yml` (tiers 1, 2, 3; min score 70) and `.github/workflows/feedback-all-tiers.yml` (annotates failures on PRs). Both are pinned to reviewed SHAs and kept current by Dependabot (the `skillevaluator` group; the rest by the `github-actions` group).

The workflow runs in the `skillevaluator` environment. To enable it on a fork or a fresh clone, create that environment with two secrets: `OPENAI_API_KEY` and `ENMAAS_API_KEY`. CI passes without them only for the `Check package` job; the SkillEvaluator job will fail closed on PRs that need it.

## Development

`scripts/validate-package.py` checks both manifest JSONs parse, every skill's frontmatter (name matches its directory, description and version present), and the README/CHANGELOG mention all three skills. Run it before pushing. CI needs no Python setup — uv resolves a compatible interpreter on demand. GitHub Actions are SHA-pinned and locked by `.github/workflows/actions.lock` — regenerate with `gh actions-lock` after touching a workflow.
