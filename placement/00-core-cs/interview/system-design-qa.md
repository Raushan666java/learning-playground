# System Design Interview Q&A (Bonus)

## Q1: How would you design a URL shortener like TinyURL?
**A**: Core: generate unique short keys (base62 encoding of auto-increment ID or hash). Store key→URL mapping in a key-value store (Redis/Cassandra) for fast reads. Handle 10K+ writes/sec with a distributed ID generator (Snowflake). Redirect with HTTP 301.

## Q2: Design a real-time chat system like WhatsApp
**A**: WebSocket for persistent connections. Message queue (Kafka/RabbitMQ) for async delivery. Store messages in Cassandra (write-optimized). Group chats: fan-out on write for small groups, fan-out on read for large groups. Presence via heartbeat.

## Q3: How would you design a news feed system?
**A**: Two approaches: fan-out on write (pre-compute feeds for active users, store in Redis list) — fast reads but high write cost for celebrities. Fan-out on read (compute feed on request) — flexible but higher read latency. Hybrid: celebrities use fan-out on read.

## Q4: Design a rate limiter (e.g., for API gateway)
**A**: Token bucket or sliding window algorithm. Use Redis with TTL per key (user ID, IP, API key). Distributed: use Redis cluster + Lua scripts for atomic increments. Return 429 with Retry-After header. Configurable limits per tier.

## Q5: How would you design a search autocomplete system?
**A**: Trie data structure stored in memory (replicated across servers). Top-K suggestions: each trie node stores top 10 searches. Update asynchronously with MapReduce jobs. Return top 5 matches. Use CDN for edge caching of popular queries.

## Q6: Design a video streaming platform (YouTube-like)
**A**: Upload: chunk video, store in object storage (S3), transcoding pipeline (lambda + FFmpeg) generates multiple resolutions. Serving: CDN edge caches popular videos, adaptive bitrate streaming (HLS/DASH). Metadata in SQL DB, recommendations via ML.

## Q7: How would you design a recommendation system?
**A**: Two phases: offline training (collaborative filtering, matrix factorization, or neural embeddings) and online serving (pre-computed top-K per user in Redis). Handle cold start with popularity-based fallback. A/B test new models against baseline.

## Q8: Design a distributed key-value store (like DynamoDB)
**A**: Consistent hashing for data distribution. Replication factor = 3 (Quorum: R + W > N). Vector clocks for conflict resolution. Gossip protocol for membership. Merkle trees for anti-entropy. CAP tradeoff: prefer availability and partition tolerance.

## Q9: How would you design a notification system?
**A**: Notification service → rate limiter → template engine → channel dispatcher (email, SMS, push, in-app). Use message queue for async processing. Deduplicate by ID. Batch sends for non-urgent notifications. Track delivery status with retry logic.

## Q10: Design a web crawler for a search engine
**A**: URL frontier (priority queue with politeness) → fetcher (distributed workers) → parser → dedup (Bloom filter) → content storage. Handle robots.txt, rate limiting per domain. Store metadata in HBase. Re-crawl based on change frequency.

---

## Part 2 — The Framework You Must Narrate (30-minute interview is a story, not a Q&A)

### The 5-phase template (memorize the order)

```
1. CLARIFY REQUIREMENTS  (3-5 min) — ask, don't assume:
   - Scale: DAU? QPS? (daily active users → QPS × 10 as peak)
   - Latency: is 200ms ok? p99?
   - Durability vs speed: what's a "considerable" write?
   - Consistency: can a read be slightly stale? (CAP choice encoded here)
   - Features to include / exclude ("do we need offline mode?")

2. CAPACITY ESTIMATION  (3-5 min) — always write numbers:
   - QPS, storage (bytes × writes × retention), bandwidth, # servers
   - Round friendly: 1 month = 2.6M sec ≈ 2.6×10^6; 1M DAU → ~1-2M QPS peak writes is wrong for most designs — sanity-check.

3. API DESIGN  (3-5 min) — REST endpoints + request/response objects
   - POST /users, GET /tweets/{id}, POST /follows, GET /feed (cursor)

4. HIGH-LEVEL DESIGN  (5-8 min) — box diagram, then walk traffic
   - LB → stateless app tier → cache → DB (+ queue for async, CDN for reads)
   - Draw with verbal map: "client hits LB, app server validates, Redis serves hot feed, misses go to SQL read replica."

5. DEEP DIVE + TRADEOFFS  (10-15 min) — the section that separates levels
   - Pick 1-2 hard components the interviewer flags (feed fan-out, message ordering, unique ID generation, hot partition)
   - Always name the tradeoff ("I choose write-time fan-out for QPS<10k; above that read-time for celebrities")
```

### The "always usable" generic scalability ladder
Stateless app tier scales out trivially (just add behind LB). The hard parts are the 4 stateful bottlenecks — memorize the fix for each:
1. **DB reads** → read replicas + Redis cache + CDN + pagination/indexing.
2. **DB writes** → message queue (decouple burst) + sharding (by user_id), hot rows are the real enemy.
3. **Session/state** → externalize to Redis (stateless app servers can restart anytime).
4. **Data growth** → partition/shard + archival/cold storage (S3/Glacier) + data compaction.

### Capacity estimation worked example (say this out loud)
"2M DAU, avg 5 actions/day → 10M writes/day → 10^7 / 86,400 ≈ 120 writes/sec average, ~400 peak. That's trivially handled by one DB + one queue — so my bottleneck is READ traffic, hence Redis + CDN + replicas. Storage: 2M users × 500 B profile ≈ 1 GB. Tweets: 1M new tweets/day × ~1 KB = 1 GB/day → ~365 GB/yr — fits on a single SSD but I'll shard for hot-follower writes." Always prefer **reading-heavy → scale replicas + caches; writing-heavy → queue + shard.**

---

## Part 3 — The Deep-Dive Toolkit (smaller building blocks you reuse)

### Q11. How do you generate unique IDs at scale (no single DB auto-increment)?
Snowflake layout: `[timestamp 41-bit | machine-id 10-bit | sequence 12-bit]` = 2^41 ms (~69 years), 4096 IDs per machine per ms. Alternatives: UUIDv4 (2^122 space, random, no ordering → bad for index locality), ULID (sortable, timestamp prefix), Redis INCR batches. Tradeoff to name: random IDs ← good for security (not enumerable), bad for B-tree locality; Snowflake gives time-ordered IDs → great for feed pagination but leaks creation-rate.

### Q12. How do you shard data, and what's the hidden cost?
Shard key choice is THE decision. `user_id % N` — even distribution, but super-user (celebrity) shard becomes hot. **Hot partition** is what interviewers probe next: fix by shard-key with random salt (e.g., `user_id % N` collides) or split celebs into their own shard + read replicas. Joins across shards are painful (app-layer joins, denormalize, or accept fan-out reads). Add ID → `WHERE user_id` guarantee: always design your query pattern BEFORE choosing the shard key.

### Q13. When do you use a message queue vs direct calls — and what's the failure mode each hides?
- Direct call: simple, but if downstream is slow, your latency = their latency; failure cascades.
- Queue: producer writes fast, consumer drains async — you gain burst absorption, retry, work independently, but you trade a *temporarily consistent* view and two hard problems: **ordering** and **exactly-once vs at-least-once**. Deep answer: use partitions keyed by entity ID to keep per-user ordering; make consumers idempotent (dedupe by event ID) instead of promising exactly-once.

### Q14. How does a cache stay consistent with the database?
Prefer **cache-aside (lazy) + invalidation**: read → miss → load from DB → write cache. On update → **invalidate** (delete key) rather than write-through (avoids stale windows & write amplification). For read-heavy hot keys, add a **write-back buffer** with a short TTL and eventual flush. The subtle interview point: invalidation must happen *after* DB commit, with a few ms tolerance — you mention you'd use a distributed lock only when strictly needed.

### Q15. How do you serve a news feed for both 1-user users and 10M-follower celebrities?
Pure fan-out-on-write (precompute every follower's feed on each post) dies at celebrity scale. Pure fan-out-on-read (compute on request by merging follow lists) fails for heavy small users. Standard hybrid: **normal users → write-time fan-out; celebrities → read-time merge** (their posts merged at read using a cached "celebrity" list). Also merge strategy is O(followers) per post — acceptable because you cap celebrities dynamically by follower count.

### Q16. WebSocket vs HTTP polling for large real-time audiences?
Rooms/chats get WebSocket (persistent, bidirectional, low latency); but at millions of connections, WS becomes a connection-stability problem (reconnect storms, heartbeat). For passive consumption (notifications, live scores), **SSE** is simpler (HTTP-only, auto-reconnect) and sufficient. The engineering answer: "choose the protocol by directionality and update frequency — and put a proxy like Cloudflare/ALB to offload connection handling from app servers."

### Q17. How do you keep this design available during a DC outage?
Multi-AZ/multi-region: DNS (Route 53) for failover, DB primary in us-east-1 + replica in us-west-2 promoted on failure, CDN absorbs static. The **RTO/RPO** words matter: RTO = time to recover (accept e.g., 15 min), RPO = data loss allowed (accept e.g., 1 min of logs). If you answer "RPO 1 min via replicated logs + RTO 15 min via automated promotion," you've demonstrated senior-level operational vocabulary.

### Q18. When is in-memory computation enough — and when do you need a big data pipeline?
Single-server in-memory (Redis, a few GB RAM) solves top-N, counters, gaming leaderboards trivially. When you exceed that: **stream processing** (Kafka + Flink/Spark Streaming) for real-time aggregates, **batch** (Spark on S3 parquet) for daily/hourly recomputation. The decision hinge is volume + freshness: "<= a few 10^7 events/day and minutes-old freshness → Redis is enough; >= that or seconds freshness → stream."

### Q19. How do you design for a sudden 100× traffic spike (viral event)?
Layer protections from outside in: (1) **CDN** absorbs static at the edge, (2) **rate limiting** at LB/API gateway (429 with Retry-After), (3) **auto-scaling** app tier (spot + on-demand mix), (4) **queue** the writes so DB isn't overwhelmed, (5) **circuit breakers** fail fast rather than pile up, (6) **graceful degradation** (feature flags turn off expensive recommendations). The one-sentence differentiator: "I design for the same service degrading, never dying."

### Q20. How do you make a strongly-consistent system fast when you mostly need to read?
Separate the write path (STRONG consistency on the primary) from the read path (eventual on replicas + cache). Most products tolerate seconds of staleness. If a specific business rule requires strong read-after-write (e.g., "user sees their own new post" — very common!), pin writes to the primary and read-your-writes via session affinity or version stamp. Tell the interviewer what's strong vs eventually consistent — they're checking you understand the tradeoff exists, not that everything can be fast.

---

## Practice Checklist (final)
- [ ] Can design URL shortener with diagrams
- [ ] Can design chat system with WebSocket architecture
- [ ] Can design news feed with fan-out tradeoffs
- [ ] Can design rate limiter with Redis
- [ ] Can design search autocomplete with trie
- [ ] Can narrate the 5-phase framework in order
- [ ] Can do capacity estimation with numbers aloud
- [ ] Can explain shard key + hot partition fix
- [ ] Can answer "how do IDs stay unique" (Snowflake)
- [ ] Can name RTO/RPO and replication roles

---

## Chapter Quiz (5 MCQ)

1. What is the recommended sequence of a system-design interview?
   a) code immediately  b) requirements → capacity → API → high-level → deep dive  c) architecture → then revise requirements  d) pick a tech stack first
   **Answer: b**

2. Which of the following best handles hot celebrity writes in a feed?
   a) fan-out-on-write for everyone  b) hybrid: read-time merge for celebrities  c) no cache  d) a single giant DB table
   **Answer: b**

3. Snowflake IDs are superior to random UUIDs because:
   a) they're shorter  b) they're time-ordered (index-friendly)  c) they're more random  d) they're smaller
   **Answer: b**

4. RPO (recovery point objective) measures:
   a) how long to recover  b) how much data loss is acceptable  c) how long a request may take  d) how many replicas you keep
   **Answer: b**

5. Under cache-aside, when a record is updated you should:
   a) write straight to cache  b) invalidate the cache key (then lazy re-populate)  c) flush all cache  d) never use cache
   **Answer: b**

---

## Next
Pair with the **DSA pattern practice** (`dsa-interview-book/`), then run a full **mock loop** under `gap-closure/mock-interview-day-*.md` — requirements-first, timed, self-graded.
