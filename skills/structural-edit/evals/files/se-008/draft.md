# Incident review: the 2025-09-14 outage

## 1. Timeline
02:14 alert fired. 02:31 IC joined. 03:05 mitigation applied. 03:40 resolved.

## 2. Root cause
A config roll that re-ordered firewall rules dropped inter-AZ traffic. Rollback restored service inside 35 minutes.

## 3. Document everything
We documented the incident the same week. Same evidence as always: timeline, cause, action items with owners. The last four reviews taught us this habit pays when the next one happens.

## 4. Document everything
It also matters for compliance. Same evidence: timeline, cause, action items with owners, signed off by security. Re-litigating it every quarter wastes the same review we already did.

## 5. What changed
Firewall changes now require a dry-run plan and a second approver; our rollout tool gained a diff view.

## 6. Document everything
Write it down properly or the next engineer relearns it the hard way. Same evidence one more time: timeline, cause, action items with owners. Tribal memory is not a control.

## 7. Ask
Approve the firewall RFC. Pilot starts next sprint.
