# Design review: cache expiry policy

## 1. Context
Our cache hit rate fell from 84% to 61% after last week's ingest change.

## 2. What broke
The new ingest writes 40% smaller objects with 4x higher cardinality. The LRU no longer holds the working set.

## 3. The fix we want
TTL by content class, plus a size-bounded admission window for cold keys.

## 4. Why TTL works here
TTLs aligned to our read patterns let cold keys age out without evicting hot content during bursts.

## 5. Failure modes
TTL too short: thundering-herd recomputes. Admission window too wide: cache fills with junk again.

## 6. Cost
Two engineer-weeks, no new infra spend, one config change in the ingest path.
