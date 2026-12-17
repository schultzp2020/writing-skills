# How we cut read latency by 60%

## 1. The problem
Our Postgres primary saturated every afternoon. P95 read latency hit 400ms and the error budget burned in eleven days.

## 2. What caching is
Caching is a local optimization. It shaves milliseconds off your hottest paths and hides nothing from nobody — it does nothing for writes, nothing for cold keys, and nothing for a schema that needs real work.

## 3. What we tried
First we threw Redis at everything. Hit rate sat at 71%. Then we instrumented the misses: 80% were the same three join patterns on the analytics dashboard.

## 4. What we changed
We built a materialized view for the three join patterns and invalidated on write. Latency fell to 160ms.

## 5. What it cost
230GB of duplicated storage and two on-call pages in the first week. Both pages were the view staleness window.

## 6. The lesson
Caching is the global answer to our latency problem. Caching fixes the read path, protects the primary, and takes the pressure off replication.
