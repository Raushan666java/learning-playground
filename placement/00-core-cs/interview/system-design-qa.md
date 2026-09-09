# System Design Interview Q&A (Bonus)

## Q1: How would you design a URL shortener like TinyURL?
**A**: Core: generate unique short keys (base62 encoding of auto-increment ID or hash). Store key->URL mapping in a key-value store (Redis/Cassandra) for fast reads. Handle 10K+ writes/sec with a distributed ID generator (Snowflake). Redirect with HTTP 301.

## Q2: Design a real-time chat system like WhatsApp
**A**: WebSocket for persistent connections. Message queue (Kafka/RabbitMQ) for async delivery. Store messages in Cassandra (write-optimized). Group chats: fan-out on write for small groups, fan-out on read for large groups. Presence via heartbeat.

## Q3: How would you design a news feed system?
**A**: Two approaches: fan-out on write (pre-compute feeds for active users, store in Redis list) -- fast reads but high write cost for celebrities. Fan-out on read (compute feed on request) -- flexible but higher read latency. Hybrid: celebrities use fan-out on read.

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
**A**: Notification service -> rate limiter -> template engine -> channel dispatcher (email, SMS, push, in-app). Use message queue for async processing. Deduplicate by ID. Batch sends for non-urgent notifications. Track delivery status with retry logic.

## Q10: Design a web crawler for a search engine
**A**: URL frontier (priority queue with politeness) -> fetcher (distributed workers) -> parser -> dedup (Bloom filter) -> content storage. Handle robots.txt, rate limiting per domain. Store metadata in HBase. Re-crawl based on change frequency.

---

## Part 2 -- The Framework You Must Narrate (30-minute interview is a story, not a Q&A)

### The 5-phase template (memorize the order)

```
1. CLARIFY REQUIREMENTS  (3-5 min) -- ask, don't assume:
   - Scale: DAU? QPS? (daily active users -> QPS x 10 as peak)
   - Latency: is 200ms ok? p99?
   - Durability vs speed: what's a "considerable" write?
   - Consistency: can a read be slightly stale? (CAP choice encoded here)
   - Features to include / exclude ("do we need offline mode?")

2. CAPACITY ESTIMATION  (3-5 min) -- always write numbers:
   - QPS, storage (bytes x writes x retention), bandwidth, # servers
   - Round friendly: 1 month = 2.6M sec = 2.6x10^6; 1M DAU -> ~1-2M QPS peak writes is wrong for most designs -- sanity-check.

3. API DESIGN  (3-5 min) -- REST endpoints + request/response objects
   - POST /users, GET /tweets/{id}, POST /follows, GET /feed (cursor)

4. HIGH-LEVEL DESIGN  (5-8 min) -- box diagram, then walk traffic
   - LB -> stateless app tier -> cache -> DB (+ queue for async, CDN for reads)
   - Draw with verbal map: "client hits LB, app server validates, Redis serves hot feed, misses go to SQL read replica."

5. DEEP DIVE + TRADEOFFS  (10-15 min) -- the section that separates levels
   - Pick 1-2 hard components the interviewer flags (feed fan-out, message ordering, unique ID generation, hot partition)
   - Always name the tradeoff ("I choose write-time fan-out for QPS<10k; above that read-time for celebrities")
```

### The "always usable" generic scalability ladder
Stateless app tier scales out trivially (just add behind LB). The hard parts are the 4 stateful bottlenecks -- memorize the fix for each:
1. **DB reads** -> read replicas + Redis cache + CDN + pagination/indexing.
2. **DB writes** -> message queue (decouple burst) + sharding (by user_id), hot rows are the real enemy.
3. **Session/state** -> externalize to Redis (stateless app servers can restart anytime).
4. **Data growth** -> partition/shard + archival/cold storage (S3/Glacier) + data compaction.

### Capacity estimation worked example (say this out loud)
"2M DAU, avg 5 actions/day -> 10M writes/day -> 10^7 / 86,400 = 120 writes/sec average, ~400 peak. That's trivially handled by one DB + one queue -- so my bottleneck is READ traffic, hence Redis + CDN + replicas. Storage: 2M users x 500 B profile = 1 GB. Tweets: 1M new tweets/day x ~1 KB = 1 GB/day = ~365 GB/yr -- fits on a single SSD but I'll shard for hot-follower writes." Always prefer **reading-heavy -> scale replicas + caches; writing-heavy -> queue + shard.**

---

## Part 3 -- The Deep-Dive Toolkit (smaller building blocks you reuse)

### Q11. How do you generate unique IDs at scale (no single DB auto-increment)?
Snowflake layout: `[timestamp 41-bit | machine-id 10-bit | sequence 12-bit]` = 2^41 ms (~69 years), 4096 IDs per machine per ms. Alternatives: UUIDv4 (2^122 space, random, no ordering -> bad for index locality), ULID (sortable, timestamp prefix), Redis INCR batches. Tradeoff to name: random IDs <- good for security (not enumerable), bad for B-tree locality; Snowflake gives time-ordered IDs -> great for feed pagination but leaks creation-rate.

### Q12. How do you shard data, and what's the hidden cost?
Shard key choice is THE decision. `user_id % N` -- even distribution, but super-user (celebrity) shard becomes hot. **Hot partition** is what interviewers probe next: fix by shard-key with random salt (e.g., `user_id % N` collides) or split celebs into their own shard + read replicas. Joins across shards are painful (app-layer joins, denormalize, or accept fan-out reads). Add ID -> `WHERE user_id` guarantee: always design your query pattern BEFORE choosing the shard key.

### Q13. When do you use a message queue vs direct calls -- and what's the failure mode each hides?
- Direct call: simple, but if downstream is slow, your latency = their latency; failure cascades.
- Queue: producer writes fast, consumer drains async -- you gain burst absorption, retry, work independently, but you trade a *temporarily consistent* view and two hard problems: **ordering** and **exactly-once vs at-least-once**. Deep answer: use partitions keyed by entity ID to keep per-user ordering; make consumers idempotent (dedupe by event ID) instead of promising exactly-once.

### Q14. How does a cache stay consistent with the database?
Prefer **cache-aside (lazy) + invalidation**: read -> miss -> load from DB -> write cache. On update -> **invalidate** (delete key) rather than write-through (avoids stale windows & write amplification). For read-heavy hot keys, add a **write-back buffer** with a short TTL and eventual flush. The subtle interview point: invalidation must happen *after* DB commit, with a few ms tolerance -- you mention you'd use a distributed lock only when strictly needed.

### Q15. How do you serve a news feed for both 1-user users and 10M-follower celebrities?
Pure fan-out-on-write (precompute every follower's feed on each post) dies at celebrity scale. Pure fan-out-on-read (compute on request by merging follow lists) fails for heavy small users. Standard hybrid: **normal users -> write-time fan-out; celebrities -> read-time merge** (their posts merged at read using a cached "celebrity" list). Also merge strategy is O(followers) per post -- acceptable because you cap celebrities dynamically by follower count.

### Q16. WebSocket vs HTTP polling for large real-time audiences?
Rooms/chats get WebSocket (persistent, bidirectional, low latency); but at millions of connections, WS becomes a connection-stability problem (reconnect storms, heartbeat). For passive consumption (notifications, live scores), **SSE** is simpler (HTTP-only, auto-reconnect) and sufficient. The engineering answer: "choose the protocol by directionality and update frequency -- and put a proxy like Cloudflare/ALB to offload connection handling from app servers."

### Q17. How do you keep this design available during a DC outage?
Multi-AZ/multi-region: DNS (Route 53) for failover, DB primary in us-east-1 + replica in us-west-2 promoted on failure, CDN absorbs static. The **RTO/RPO** words matter: RTO = time to recover (accept e.g., 15 min), RPO = data loss allowed (accept e.g., 1 min of logs). If you answer "RPO 1 min via replicated logs + RTO 15 min via automated promotion," you've demonstrated senior-level operational vocabulary.

### Q18. When is in-memory computation enough -- and when do you need a big data pipeline?
Single-server in-memory (Redis, a few GB RAM) solves top-N, counters, gaming leaderboards trivially. When you exceed that: **stream processing** (Kafka + Flink/Spark Streaming) for real-time aggregates, **batch** (Spark on S3 parquet) for daily/hourly recomputation. The decision hinge is volume + freshness: "<= a few 10^7 events/day and minutes-old freshness -> Redis is enough; >= that or seconds freshness -> stream."

### Q19. How do you design for a sudden 100x traffic spike (viral event)?
Layer protections from outside in: (1) **CDN** absorbs static at the edge, (2) **rate limiting** at LB/API gateway (429 with Retry-After), (3) **auto-scaling** app tier (spot + on-demand mix), (4) **queue** the writes so DB isn't overwhelmed, (5) **circuit breakers** fail fast rather than pile up, (6) **graceful degradation** (feature flags turn off expensive recommendations). The one-sentence differentiator: "I design for the same service degrading, never dying."

### Q20. How do you make a strongly-consistent system fast when you mostly need to read?
Separate the write path (STRONG consistency on the primary) from the read path (eventual on replicas + cache). Most products tolerate seconds of staleness. If a specific business rule requires strong read-after-write (e.g., "user sees their own new post" -- very common!), pin writes to the primary and read-your-writes via session affinity or version stamp. Tell the interviewer what's strong vs eventually consistent -- they're checking you understand the tradeoff exists, not that everything can be fast.

---

## Design Walkthrough 1: URL Shortener (Full Worked Example)

### Requirements

Functional:
- Given a long URL, generate a short URL (e.g., `bit.ly/abc123`)
- Given a short URL, redirect to the original long URL
- Optional: custom aliases, URL expiration, click analytics

Non-functional:
- 100M URLs created per month (write)
- 10:1 read-to-write ratio -> 1B redirects per month
- p99 redirect latency < 100ms
- 99.9% uptime
- URLs are durable (once created, never silently disappear)

### Capacity Math

```
Writes: 100M / 30 days / 86400 sec = ~39 writes/sec average
  Peak (3x): ~120 writes/sec
  Storage per year: 100M * 12 * (500 bytes URL + 100 bytes metadata) = ~720 GB/year
  5-year retention: ~3.6 TB

Reads: 1B / 30 / 86400 = ~390 reads/sec average
  Peak: ~1,200 reads/sec

Key space: 7-char base62 ID = 62^7 = ~3.5 trillion unique URLs
  At 100M/year, this lasts 35,000 years -- more than enough.
```

### API Design

```
POST /v1/urls
  Request:  { "long_url": "https://...", "custom_alias": "mylink", "ttl_hours": 720 }
  Response: 201 { "short_url": "https://sho.rt/abc123", "expires_at": "2026-10-09T..." }

GET /{short_code}
  Response: 302 Redirect to original long_url
  Headers:  Location: https://example.com/original-page

GET /v1/urls/{short_code}/stats
  Response: 200 { "clicks": 1523, "created_at": "...", "last_clicked": "..." }
```

### Data Model

```sql
-- Primary table (key-value pattern for fast lookup)
CREATE TABLE urls (
    short_code  VARCHAR(10) PRIMARY KEY,
    long_url    TEXT NOT NULL,
    user_id     BIGINT,
    created_at  TIMESTAMP DEFAULT NOW(),
    expires_at  TIMESTAMP,
    click_count BIGINT DEFAULT 0
);

-- Secondary index for deduplication
CREATE TABLE url_dedup (
    long_url_hash VARCHAR(64) PRIMARY KEY,  -- SHA-256 of normalized URL
    short_code    VARCHAR(10) NOT NULL
);
```

### High-Level Design

```mermaid
graph TD
    Client --> LB[Load Balancer]
    LB --> App1[App Server 1]
    LB --> App2[App Server 2]
    App1 --> Redis[Redis Cache<br/>short_code -> long_url<br/>TTL 24h]
    App2 --> Redis
    App1 --> PG[PostgreSQL Primary]
    App2 --> PG
    PG -->|replication| Replica[Read Replica]
    App1 --> Kafka[Kafka Click Stream]
    Kafka --> Analytics[ClickHouse Analytics]
```

### Deep-Dive: Short Code Generation

Three approaches:
1. **MD5 hash + base62:** Hash the long URL, take first 7 chars. Collision risk -- retry with salt.
2. **Auto-increment + base62:** Sequential, predictable, centralized ID generator.
3. **Pre-generated IDs (recommended):** A dedicated ID service generates batches of IDs (Snowflake-like). App servers pull from a local queue. No DB round-trip per creation, no collision risk.

### Tradeoffs

- Pre-generated IDs give fast creation but require an ID service. Hash-based is simpler but needs collision handling.
- Redis caching gives fast reads but adds staleness risk if URL is deleted. Mitigate with short TTL (24h).
- Sharding by short_code hash distributes load evenly. Joins are not needed (single-table lookup).

---

## Design Walkthrough 2: Real-Time Chat System

### Requirements

Functional:
- 1:1 messaging and group chats (up to 100 members)
- Message delivery with ordering guarantees
- Online/offline presence indicators
- Read receipts, typing indicators
- Message history (search past messages)

Non-functional:
- 50M daily active users
- 40 messages/sec average, 400 messages/sec peak
- p99 message delivery latency < 200ms
- Messages must not be lost (durability)
- Eventually consistent is OK for read history (but delivery must be reliable)

### Capacity Math

```
Users: 50M DAU
Messages: 50M users * 40 msgs/day = 2B messages/day
  2B / 86400 = ~23,000 msgs/sec average
  Peak (5x): ~115,000 msgs/sec
  Storage: 2B * 200 bytes = 400 GB/day = ~146 TB/year

WebSocket connections: 50M concurrent (at peak, maybe 20M simultaneously active)
  Each connection = ~10 KB memory = 200 GB RAM for connection state
```

### API Design

```
POST /v1/messages
  Request:  { "conversation_id": "...", "content": "Hello!", "type": "text" }
  Response: 201 { "message_id": "...", "timestamp": "..." }

GET /v1/conversations/{id}/messages?before=<msg_id>&limit=50
  Response: 200 { "messages": [...], "has_more": true }

WebSocket: ws://chat.example.com/ws?token=<auth>
  Events: message.new, message.read, typing.start, presence.update
```

### Data Model

```sql
-- Messages table (Cassandra for write-heavy pattern)
CREATE TABLE messages (
    conversation_id  UUID,
    message_id       TIMEUUID,  -- time-ordered
    sender_id        BIGINT,
    content          TEXT,
    content_type     TEXT,  -- text, image, file
    created_at       TIMESTAMP,
    PRIMARY KEY (conversation_id, message_id)
) WITH CLUSTERING ORDER BY (message_id DESC);

-- Conversations
CREATE TABLE conversations (
    conversation_id  UUID PRIMARY KEY,
    type             TEXT,  -- 1:1 or group
    members          SET<BIGINT>,
    last_message_at  TIMESTAMP
);
```

### High-Level Design

```mermaid
graph TD
    Client1[Mobile Client] --> LB[Load Balancer]
    Client2[Web Client] --> LB
    LB --> WS1[WS Server 1<br/>Connection Manager]
    LB --> WS2[WS Server 2]
    WS1 --> Redis[Redis Pub/Sub<br/>Cross-server message routing]
    WS2 --> Redis
    WS1 --> Kafka[Kafka Message Queue]
    WS2 --> Kafka
    Kafka --> MsgService[Message Service<br/>Persistence]
    MsgService --> Cassandra[Cassandra<br/>Message Store]
    MsgService --> Notifier[Push Notification Service]
```

### Deep-Dive: Message Delivery

1. Client sends message via WebSocket to WS Server 1.
2. WS Server 1 persists to Kafka (async, non-blocking).
3. WS Server 1 looks up recipient's connection in Redis (which WS server holds their connection?).
4. If recipient is on WS Server 2, publish to Redis Pub/Sub -> WS Server 2 delivers to recipient.
5. If recipient is offline, push notification service sends via FCM/APNs.

**Ordering guarantee:** Messages within a conversation are ordered by TIMEUUID (time-serial). No global ordering needed.

### Tradeoffs

- Cassandra is write-optimized and handles the 23K writes/sec easily. Reads use time-UUID DESC clustering for "latest 50 messages."
- Redis Pub/Sub is ephemeral. For guaranteed delivery, the consumer must persist before acknowledging.
- WebSocket connections are stateful. When a WS server dies, clients reconnect (with backoff) and the new server picks up from Redis.

---

## Design Walkthrough 3: News Feed System

### Requirements

Functional:
- Users see a feed of posts from people they follow
- Can create posts (text, images, links)
- Feed is sorted by recency (or relevance)
- Pagination via cursor

Non-functional:
- 300M DAU
- 500M posts created per day
- Feed read: 10B feed requests per day (avg 33 reads/user/day)
- Feed must load in < 200ms
- Celebrity problem: some users have 100M followers

### Capacity Math

```
Writes: 500M posts/day = ~5,800 posts/sec average, ~17,000 peak
  Storage: 500M * 500 bytes = 250 GB/day = ~91 TB/year

Reads: 10B feeds/day = ~116,000 feed requests/sec average, ~350,000 peak
  Each feed request returns ~20 posts = 10 KB = ~1.16 GB/sec peak read bandwidth

Fan-out writes (for non-celebrity):
  Avg user follows 200 people
  500M posts/day * 200 followers = 100B feed writes/day
  That is ~1.16M feed-write operations/sec -- manageable with sharded Redis.
```

### API Design

```
POST /v1/posts
  Request:  { "content": "Hello world", "media_ids": ["img_123"] }
  Response: 201 { "post_id": "...", "created_at": "..." }

GET /v1/feed?cursor=<timestamp>&limit=20
  Response: 200 { "posts": [...], "next_cursor": "..." }

POST /v1/follows
  Request:  { "target_user_id": "..." }
  Response: 201
```

### Data Model

```sql
-- Posts
CREATE TABLE posts (
    post_id    BIGINT PRIMARY KEY,
    user_id    BIGINT NOT NULL,
    content    TEXT,
    media_ids  LIST<TEXT>,
    created_at TIMESTAMP,
    like_count INT DEFAULT 0
);

-- Feed (pre-computed, stored in Redis)
-- Key: feed:{user_id}  Value: sorted set of post_ids scored by timestamp
-- Redis ZADD feed:123 <timestamp> post_id_456
-- Redis ZREVRANGEBYSCORE feed:123 <cursor> -inf LIMIT 0 20
```

### High-Level Design

```mermaid
graph TD
    Client --> LB[Load Balancer]
    LB --> App[App Servers]
    App --> FeedService[Feed Service]
    FeedService --> RedisFeed[Redis Feed Cache<br/>Pre-computed feeds<br/>sorted sets]
    App --> PostService[Post Service]
    PostService --> SQL[Posts Table<br/>PostgreSQL]
    PostService --> Fanout[Fan-out Service]
    Fanout --> RedisFeed
    Fanout --> Kafka[Kafka<br/>Fan-out events]
    Kafka --> FanoutWorkers[Fan-out Workers]
    FanoutWorkers --> RedisFeed
    App --> CDN[CDN<br/>Static media]
```

### Deep-Dive: Fan-out Strategy (The Celebrity Problem)

**Fan-out-on-write (push model):**
When user X posts, immediately write the post_id to the feed sorted set of every follower.
- Pro: Feed reads are O(1) -- just fetch from Redis.
- Con: A celebrity with 100M followers means 100M Redis writes per post. This is infeasible.

**Fan-out-on-read (pull model):**
When user Y requests their feed, fetch recent posts from all 200 people they follow, merge, return top 20.
- Pro: No write amplification.
- Con: 200 DB queries per feed request. Slow for users who follow many people.

**Hybrid (the standard answer):**
- Normal users (< 10K followers): fan-out-on-write. Their posts are pushed to follower feeds.
- Celebrity users (> 10K followers): fan-out-on-read. Their posts are NOT pre-computed into follower feeds. Instead, at read time, the feed service fetches recent celebrity posts and merges them into the pre-computed feed.
- **Threshold:** 10K followers is the typical cutoff. Tune based on your system.

### Tradeoffs

- Fan-out-on-write gives consistent, fast reads but requires a robust fan-out pipeline (Kafka + workers).
- Celebrity handling via fan-out-on-read adds read latency (5-20ms extra per feed request) but keeps write costs bounded.
- Feed cache TTL: if a user has not opened the app in 7 days, evict their feed cache to save Redis memory.

---

## Common Mistakes

1. **Not asking clarifying questions.** Jumping straight to "I'll use Kafka" without knowing the scale. Always ask: DAU? QPS? Read-heavy or write-heavy? Latency requirements?

2. **Skipping capacity math.** "I'll use 3 servers" is not an answer. "100M writes/day = 1,160 writes/sec, which one Postgres instance handles" is an answer.

3. **Drawing the architecture before the API.** You cannot design the system without knowing what the client sends and receives. API first, then architecture.

4. **Picking a DB without justification.** "I'll use MongoDB" is not an answer. "I'll use Cassandra because the access pattern is write-heavy with time-ordered reads, and Cassandra's LSM trees optimize for exactly that" is an answer.

5. **Ignoring the celebrity problem.** Any design that fans out writes to all followers breaks at celebrity scale. Always address it explicitly.

6. **Not discussing tradeoffs.** Every design decision has a cost. If you say "I'll use Redis for caching" but do not mention cache invalidation or memory limits, the interviewer sees a gap.

7. **Forgetting about failures.** What happens when a cache node dies? When a DB replica falls behind? When a message queue is full? Mention graceful degradation.

8. **Over-engineering for the stated scale.** If the question says 1M DAU, do not design for 1B. Match the design to the requirements.

9. **Not naming the tradeoff.** "I choose fan-out-on-write for normal users and fan-out-on-read for celebrities" is good. "I use a hybrid approach" without explaining the boundary is incomplete.

10. **Ignoring data model details.** The schema tells the interviewer you have actually built something, not just read blog posts. Include column types, primary keys, and index choices.

11. **Forgetting about the read path.** Many candidates design the write path in detail but hand-wave the read path. "Users see a feed" -- how? From cache? From DB? With what latency?

12. **Not discussing monitoring.** "I'd track QPS, p99 latency, error rate, cache hit rate" shows operational maturity.

---

## Self-Grading Practice Table

For each system below, time yourself (30 minutes) using the 5-phase framework. Score yourself after.

| System | Requirements | Capacity | API | HLD Diagram | Deep Dive | Total /25 |
|--------|:---:|:---:|:---:|:---:|:---:|:---:|
| URL Shortener | /5 | /5 | /5 | /5 | /5 | /25 |
| Real-time Chat | /5 | /5 | /5 | /5 | /5 | /25 |
| News Feed | /5 | /5 | /5 | /5 | /5 | /25 |
| Rate Limiter | /5 | /5 | /5 | /5 | /5 | /25 |
| Search Autocomplete | /5 | /5 | /5 | /5 | /5 | /25 |
| Recommendation System | /5 | /5 | /5 | /5 | /5 | /25 |

**Scoring guide per section:**
- 5: Complete, correct math/diagram, named tradeoffs
- 3: Mostly correct but missing a piece (e.g., no math, no tradeoff)
- 1: Attempted but major gaps
- 0: Skipped

**Target:** Score 20+ on each system before your interview. If any section is below 3, re-read the corresponding walkthrough above and redo that section.

---

## Chapter Quiz (5 MCQ)

1. What is the recommended sequence of a system-design interview?
   a) code immediately  b) requirements -> capacity -> API -> high-level -> deep dive  c) architecture -> then revise requirements  d) pick a tech stack first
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
Pair with the **DSA pattern practice** (`dsa-interview-book/`), then run a full **mock loop** under `gap-closure/mock-interview-day-*.md` -- requirements-first, timed, self-graded.
