# Shipping our first platform service

## 1. What we built
A deployment service that wraps our existing pipeline with a stable API.

## 2. Why it matters
It removes 190 manual deploy steps a month and makes rollbacks one click.

## 3. The anecdote
Before the service existed, our first production deploy took our small team eleven hours. Nobody had done a prod deploy before; our runbook was three Slack messages and a shared checklist that one person kept in their head. At hour six the build cache corrupted and nobody knew which cache it was. At hour nine we found the staging environment had drifted from prod and the "seed data" differed in 2,000 rows. At hour ten the deploy key expired. Someone fetched a wrench, someone else fetched a laptop charger, we restarted the pipeline, and at 06:40 the thing was up. We laughed, we cried, we wrote it all down. It took eleven hours because nobody had ever deployed before and everything was new.

## 4. What we learned
Manual deploys do not scale. Every hour above was avoidable with a managed path.

## 5. Ask
Approve the pilot rollout to the payments team next quarter.
