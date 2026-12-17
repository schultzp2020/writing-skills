## Decision
This PR removes the per-request config fetch and bakes config into the binary at build time. We discussed this in #412 and the conclusion was Option B.

## Diff summary
- 47 files: config loader moved to `internal/config`, all callsites updated
- New `--config-version` flag, added to CI schema check
- Removed the old fetch path and its 3 retries

## Background
Every request made one `GET /config` call to the config service. P99 grew from 4ms to 90ms under config restarts. The service also paged us twice at 3am last week.
