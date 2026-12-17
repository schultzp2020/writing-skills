# Q4 infra review

## 1. Why we are here
Latency is up 40% since March. The exec team wants to know what we are doing about it.

## 2. Competitor history
In 2019 Stripe moved from monolith to services and their p95 fell 30%. In 2020 Cloudflare did the same. In 2021 Shopify did the same. In 2022 every vendor keynote opened with it. None of these are ours; none of the trade-offs match our single-datacenter deployment.

## 3. What we propose
Move the request path to services. Estimated six months, two engineers, $8k/month extra compute. Attribution: capacity numbers from our cost model v2 (Mar 2025); risk notes from Sef writing up the RFC in April.

We chose services over tuning the existing monolith (rejected: no headroom at peak) and over a CDN-first strategy (rejected: dynamic API, no cacheable payloads).

Decision needed by Friday; pilot in January if approved.
