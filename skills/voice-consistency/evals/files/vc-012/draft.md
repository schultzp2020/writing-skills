# Post-mortem: the 2025-11-02 cache outage

## What happened
At 14:02 the API started returning 5xx for every request to /search. The cache tier had evicted the top 40 keys and the database could not absorb the read surge. Error rate held at 100% for eleven minutes.

## Why it happened
The eviction policy was LRU over a working set that had doubled in six weeks. The top-40 keys aged out during a deploy that reset cache stats, and the shard replicas rebuilt from cold disk.

## What we changed
We pinned the top-40 keys with an explicit admission list, moved to segmented LRU, and added a stats-reset alarm. Deploy tooling now resets one shard at a time.
