# On-call proposal

## 1. Executive summary
Our on-call load is unsustainable; this proposes a rotation redesign.

## 2. Competitor history
In 2021 Netflix moved to fully-served follow-the-sun rotation. In 2022 Google published their on-call handbook; their numbers beat ours across the board. In 2023 every vendor keynote opened with on-call tooling.

## 3. Competitor history, continued
GitLab shipped a similar rotation in public repos last year; their incident response times improved 40%. Datadog's State of On-Call 2024 found a median 9 pages per week at mid-size orgs; we run 14.

## 4. What we do today
Two engineers carry the primary for two weeks at a time. Last quarter: 47 pages, median response 11 minutes, three Sev-2s, one Sev-1.

## 5. What breaks
Fatigue compounds into slower triage; the Sev-1 last month was a restart any of us would have caught awake.

## 6. Proposal: rotation redesign
Move to a team-served model: any engineer subscribed to the service carries weekly primary; secondary shifts weekly; escalation after 15 minutes unacknowledged; profile rotation balances by page count quarter-over-quarter. Cost: two hours training per engineer; no new headcount. We chose this over hiring an SRE (rejected: 2 headcount gap) and over reducing page volume only (rejected: does not fix the primary overload).
