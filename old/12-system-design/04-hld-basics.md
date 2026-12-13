# High-Level Design (HLD)

---

## Learning Objectives
- Understand HLD concepts
- Learn to design scalable systems
- Master common HLD patterns

---

## What is HLD?

```
HLD = Architecture of the system

Focus on:
- Components and their interaction
- Data flow
- Scalability
- High availability
- Fault tolerance
```

---

## Key Concepts

### 1. Load Balancer
```
Distribute traffic across servers

Types:
- Round Robin
- Least Connections
- IP Hash
- Layer 7 (HTTP) vs Layer 4 (TCP)

Tools: Nginx, HAProxy, AWS ALB
```

### 2. Caching
```
Store frequent data in memory

Levels:
- Browser cache
- CDN cache
- Application cache (Redis)
- Database cache

Tools: Redis, Memcached
```

### 3. Database
```
SQL: Structured data, ACID
NoSQL: Flexible schema, scalable

Sharding: Split data across servers
Replication: Copy data for redundancy
```

### 4. Message Queue
```
Asynchronous communication between services

Use: Decouple services, handle traffic spikes

Tools: Kafka, RabbitMQ, SQS
```

### 5. CDN
```
Content Delivery Network

Serve static content from nearest location

Tools: CloudFront, Cloudflare, Akamai
```

---

## Common Architecture Patterns

### Monolith vs Microservices
```
Monolith:
- Single codebase
- Simple deployment
- Hard to scale

Microservices:
- Multiple services
- Independent deployment
- Complex but scalable
```

### Event-Driven Architecture
```
Services communicate via events

Producers → Message Queue → Consumers

Benefits:
- Loose coupling
- Scalable
- Fault tolerant
```

---

## Design Template

### Step 1: Requirements
```
- Functional requirements
- Non-functional requirements
- Scale estimation
```

### Step 2: API Design
```
- REST endpoints
- Request/Response format
- Authentication
```

### Step 3: Database Design
```
- Schema
- Relationships
- Indexing strategy
```

### Step 4: High-Level Design
```
- Components diagram
- Data flow
- Load balancer placement
```

### Step 5: Detailed Design
```
- Algorithm
- Data structures
- Caching strategy
```

### Step 6: Scalability
```
- Horizontal scaling
- Database sharding
- CDN usage
```

---

## Interview Questions

### Q1: Monolith vs Microservices?
**Answer:** Start with monolith, migrate to microservices when team/scale demands.

### Q2: When to use message queue?
**Answer:** Async operations, decoupling services, handling traffic spikes.

### Q3: How to handle 1M concurrent users?
**Answer:** Load balancer + horizontal scaling + caching + CDN + database sharding.

### Q4: SQL vs NoSQL?
**Answer:** SQL for structured data, ACID. NoSQL for flexible schema, high scale.

### Q5: What is CAP theorem?
**Answer:** Consistency, Availability, Partition tolerance — can only have 2 of 3 (in a distributed system, P is a given, so choose between C and A).

### Q6: What is the difference between horizontal and vertical scaling?
**Answer:** Vertical = add CPU/RAM to one machine (simpler, has hardware limit). Horizontal = add more machines behind a load balancer (scalable, but complex with state/shards).

### Q7: When is sharding a good idea?
**Answer:** When a single DB can't handle write/read volume. Split by a shard key (e.g., user_id hash). Adds complexity (cross-shard queries, rebalancing).

### Q8: What are the caching strategies (cache-aside, write-through, write-behind)?
**Answer:** Cache-aside: read cache → miss → read DB → populate cache (most common). Write-through: write cache + DB together. Write-behind: write cache, async flush to DB.

### Q9: What is the difference between SQL scaling and NoSQL?
**Answer:** SQL often scales via read replicas + vertical; writing horizontally is harder (sharding breaks joins/transactions). NoSQL is designed for horizontal scale and partition tolerance.

### Q10: How would you design a URL shortener / newsfeed / rate limiter?
**Answer:** Follow the template: estimate traffic, choose storage (hash for URLs), caching layer, load balancers, async workers for feed generation, token bucket for rate limiting.

---

## Design Interview Framework (Step-by-Step)

```
1. CLARIFY (2 min)
   - Functional + non-functional requirements
   - What are the key use cases?

2. ESTIMATE (3 min)
   - DAU, QPS, storage, bandwidth
   - e.g., 10M DAU, 100 QPS spike = need caching + LB

3. API DESIGN (3 min)
   - REST/gRPC endpoints, request/response
   - Auth, pagination, idempotency keys

4. DATA MODEL (5 min)
   - SQL vs NoSQL
   - Schema, indexes, sharding strategy

5. HIGH-LEVEL ARCHITECTURE (10 min)
   - Draw components: Client → LB → Services → DB/Cache
   - Add CDN, message queue where async

6. DEEP DIVE (10 min)
   - Pick 1-2 areas to optimize (caching, consistency)
   - Discuss trade-offs

7. WRAP UP (2 min)
   - Failure scenarios, monitoring, follow-ups
```

---

## Common HLD Interview Topics

```
Classic Problems:
1. Design URL shortener
2. Design rate limiter
3. Design newsfeed (Twitter/Instagram)
4. Design chat system (WhatsApp)
5. Design notification system
6. Design search autocomplete
7. Design recommendation system
8. Design distributed cache
9. Design distributed rate limiter
10. Design video streaming (YouTube)

AI-Specific Problems:
11. Design an LLM API gateway + vector store (RAG)
12. Design a model serving/prediction service
13. Design a feature store

For AI Engineer roles, weave in:
- GPU/TPU serving, model caching
- Vector databases (Pinecone, FAISS) for RAG
- Batch vs online inference
```

---

## Key Components Cheat Sheet

```
Component          Purpose                  Tool
──────────────────────────────────────────────────
Load Balancer      Route traffic            Nginx, ALB
Reverse Proxy      Hide backend, SSL        Nginx
CDN                Static content           CloudFront
Cache              Fast reads               Redis
Message Queue      Async decoupling         Kafka, SQS
SQL DB             Transactions, joins      PostgreSQL
NoSQL              Flexible schema          MongoDB
Search Index       Full-text                Elasticsearch
Object Storage     Files/images             S3
Vector DB          Embeddings (RAG)         FAISS, Pinecone
Monitoring         Metrics/logs             Prometheus, Grafana
```

---

## Worked HLD Walk: URL Shortener

### Requirements
- Shorten a long URL to a tiny code.
- Redirect `short.ly/abc123` to the original.
- Expiry, custom aliases, click analytics.

### Estimation
- 100M new URLs/day, each code ~7 chars.
- QPS writes: 100M / 86400 ~ 1,200/sec.
- Reads ~10x writes = 12,000/sec.

### API
```
POST /api/shorten   { "url": "https://..." } → { "code": "abc123" }
GET  /{code}        → 302 redirect
GET  /api/stats/{code} → click count
```

### Data & flow
```
Client → LB → Shortener API → Cache(Redis) → URL DB
                          ↘  ID service (snowflake) / hashing
Click → Redirect API → read cache → miss → DB → 302 → async counter
```

- Store mapping `code -> long_url` in a relational DB sharded by code hash.
- Cache hot codes in Redis (`code -> url`), TTL 24h, cache-aside.
- Count clicks asynchronously via a message queue + counter service.

---

## Worked HLD Walk: Notification Service

### Requirements
- Send email, SMS, and push (APNs/FCM) notifications.
- Support scheduling, dedup, and retries.

### API
```
POST /api/notify   { "user_id": 123, "type": "email|sms|push",
                     "channel": "...", "template": "..." }
GET  /api/notifications/{user_id}   → in-app list
```

### Data & flow
```
App/Service → Notification API → MQ(Kafka) → Worker
                                            → Email/SMS/push providers
                                            → update status in DB
In-app: Notification API → Notification DB (per user, read by client)
```

- Decouple senders from providers with a queue so a slow SMS gateway never blocks a user request.
- Store notification state (pending/sent/failed) for retries and idempotency.
- Use an `idempotency_key` so replays don't send duplicates.

---

## Worked HLD Walk: Real-Time Chat

### Requirements
- 1:1 and group chat, delivery + read receipts, presence, history.

### API / subs
```
WebSocket: client <-> Chat Gateway (persistent connection)
REST (history): GET /api/conversations/{id}/messages?before=<ts>
REST (send):    POST /api/messages { conversation_id, content }
```

### Data & flow
```
Client ──WebSocket──▶ Gateway (LB, sticky or any)
                        │
                        ▼
                    Message Service → Message Store (NoSQL/columnar)
                        │
                        ▼
                   Queue → Fan-out to online members (via gateways)
                        │
                        ▼
                    Offline → stored → delivered on reconnect
```

- Messages stored in a columnar/NoSQL store partitioned by `conversation_id` for fast chronological reads.
- Presence tracked in Redis (heartbeat TTL).
- Delivery/read receipts are separate events; sequencing via per-conversation sequence numbers.

---

## Capacity Estimation (Worked Arithmetic)

Capacity estimates show you can do math on back-of-envelope numbers before designing.

### QPS example
```
DAU = 50M, each user reads feed 10x/day, 10% DAU is peak-hour active.

Daily reads      = 50M * 10         = 500M
Average QPS      = 500M / 86400     ≈ 5,800
Peak QPS         = 5,800 * 3        ≈ 17,400   (3x burst)
-> Need ~18k reads/sec; use cache to absorb most reads.
```

### Storage per year
```
Each tweet stored ~500 bytes incl. metadata.
Tweets/year = 500M/day * 365 = 182.5B
Storage     = 182.5B * 500 B   = 91 TB/year
-> Plan for ~100 TB/year + replication (2-3x) = 200-300 TB.
```

### Server count
```
Single server handles ~10k concurrent connections / ~1k QPS app work.
Peak QPS = 17,400  ->  app servers ~ 17,400 / 1,000 ≈ 18 (round to ~20)
Plus N+1 for failure and surge headroom.
```

### Bandwidth
```
Avg response 200 KB, 500M reads/day:
bandwidth = 500M * 200 KB / 86400 ≈ 1.16 TB/day ≈ 13.4 MB/sec avg
-> Easily served by a few 10G NICs; this is why CDN offloads static.
```

---

## Database Deep-Dive: Replication & Sharding

### Replication (leader/follower)
```
             ┌─────────┐
             │ LEADER  │  ← all writes (INSERT/UPDATE)
             └────┬────┘
        ┌─────────┼─────────┐
        ▼         ▼         ▼
     [Follower] [Follower] [Follower]   ← read replicas
```
- Writes go to the leader; reads can hit followers (read scaling).
- Async replication is fast but risks losing recent writes on leader failover (at-least-once vs lossy).
- Use synchronous replication for strong durability on critical data, paying latency.

### Sharding strategies
```
Range sharding:   users with id 1-1M -> shard0, 1M-2M -> shard1
                 + simple, supports range scans, but hot/uneven ranges.
Hash sharding:    shard = hash(user_id) % N
                 + spreads data evenly, - no easy range query, rebalance on N change.
Directory sharding: a lookup table maps key -> shard
                 + flexible, - extra hop / single point if not replicated.
```

### Partition key choice
- Pick a key that matches your main query pattern (e.g., `user_id` if you always read one user's data).
- High-cardinality, evenly-distributed keys spread load well.
- Avoid single-value keys (e.g., `country="IN"`) that create a hot shard.

### Hot-spot problem
```
When one key gets disproportionate traffic (a celebrity user, a viral tweet),
that single shard saturates even though other shards are idle.

Mitigations:
  - Cache the hot key aggressively (read-heavy hot data).
  - Replicate / split the hot partition (fan-out the reads).
  - Reshard with a secondary dimension (e.g., append a random suffix for
    write-heavy hot keys).
```

---

## Caching Layers Walkthrough

### Full cache path
```
Request → CDN (static, geo) → Edge cache (LB layer) → App cache (in-memory)
        → Redis (shared cache) → Database
```
Each layer absorbs a fraction of reads; the DB only sees cache misses.

### Cache-aside vs write-through
```
Cache-aside (read-through on demand):
  read: cache? hit→return | miss→read DB→write cache→return
  write: write DB, invalidate/update cache
  + simple, lazy fills; - stale window, cache stampede on cold start.

Write-through:
  write: write cache AND DB together
  + always consistent cache; - write latency higher, cache must be reliable.

Write-behind:
  write: write cache, async flush to DB
  + low write latency, batch; - risk losing buffered writes.
```

### Cache invalidation
- On update, either delete the key or set a TTL so stale data expires.
- Use TTLs for time-boxed data (feeds, trends).
- For strong consistency, invalidate the cache in the same transaction as the DB write, or use event-driven invalidation.

---

## Message Queues: Ordering, Delivery Guarantees, Idempotency

### Use cases
```
- Decouple producers and consumers (async work)
- Buffer traffic spikes / smoothing load
- Fan-out events to many consumers (feed, analytics, notifications)
- Reliable background jobs (media processing, emails)
```

### Ordering
- Single partition / single consumer preserves order; multiple partitions break it.
- Ordering by key: Kafka partitions by key, so all messages for one `user_id` go to the same partition and stay ordered.

### At-least-once vs exactly-once
```
At-least-once:  consumer may receive a message more than once (default for
                Kafka when ack is lost). Guarantees no loss.
Exactly-once:   process once even with retries. Requires idempotency or
                transactional storage (expensive, slower).
```

### Idempotency
```python
import hashlib

def process_order_event(order_id, payload):
    key = order_id
    if db.exists("processed:" + key):
        return   # already handled, skip duplicate
    db.mark("processed:" + key)   # atomic-ish guard
    apply_side_effect(payload)
```
Making each consumer safe to run twice is the practical guarantee.

---

## Back-of-Envelope Calculations

```
Quick math rules to build estimates fast:
  - 1 day = 86,400 sec ≈ 10^5
  - Millions/sec in decimal, powers of two for memory (1 KB = 1024 B)
  - Peak ~ 3x average   (business-hour burst)
  - Assume 10x reads vs writes for feed-heavy services
  - Storage/year = events/day * bytes * 365
  - Servers = peak_QPS / per-server_capacity (plus headroom)

Example: 10M users, each stores 5 KB.
  raw = 10M * 5 KB = 50 GB
  replicas x3 = 150 GB  -> fits comfortably on a handful of nodes.
```

---

## Interview Questions (expanded)

### Q11: How do you handle cache stampede (thundering herd)?
**Answer:** When a hot key expires and thousands of requests hit the DB together. Mitigations: per-key locks/mutex, request coalescing (only one request reloads the cache, others wait), long TTL with background refresh (write-back), or stale-while-revalidate.

### Q12: How do you pick between Kafka and RabbitMQ?
**Answer:** Kafka = high-throughput log, replay, multi-consumer fan-out, at-least-once and ordering by partition. RabbitMQ = richer routing (exchanges, dead-letter), per-message ack, lower latency. Use Kafka for event streams and analytics; RabbitMQ when you need flexible routing and per-message guarantees.

### Q13: What is the difference between a reverse proxy and a load balancer?
**Answer:** A reverse proxy sits in front of one service (SSL termination, hiding backend, compression). A load balancer distributes traffic across many servers (round robin, least connections) and does health checks. Nginx commonly does both.

### Q14: How do you scale the database for a read-heavy service?
**Answer:** Add read replicas (leader for writes, followers for reads), add a Redis cache in front (cache-aside), and possibly shard. Ensure reads far outnumber writes so replicas absorb the load; handle replica lag with monotonic reads at the app layer if consistency matters.

### Q15: What is the difference between horizontal vs vertical scaling of a DB?
**Answer:** Vertical = bigger machine (RAM/CPU) — simple, but has a hardware ceiling and is expensive. Horizontal = sharding or read replicas — scales linearly, but adds complexity: cross-shard queries, distributed transactions, rebalancing.

### Q16: How do you choose shard keys for a feed when you need to join later?
**Answer:** Pick the key used by your dominant query path. For user-centric reads (feed, profile) shard by `user_id`. Denormalize instead of joining across shards: precompute feed rows or store denormalized copies, then only do global joins rarely, at a lower frequency.

### Q17: What happens when the message queue is down?
**Answer:** Producers must be able to buffer or fail gracefully: retry with backoff, local queue persistence, circuit breaker to fail fast, and DLQ for poisoned messages. Design for degradation: prioritize critical traffic and shed load when the queue is unhealthy.

### Q18: How would you design notifications at scale (millions of users)?
**Answer:** Accept the request fast, push to a queue, and let workers fan out to email/SMS/push providers (APNs/FCM). Deduplicate by idempotency key, batch sends, store notification state for retries, and rate-limit per user so a spam burst does not overwhelm providers.

---

## Common Mistakes to Avoid

```
❌ Mistake 1: Jumping to a microservice architecture immediately
   Start with a well-modularized monolith; split services when team/scale demands.

❌ Mistake 2: No capacity estimate
   Always estimate QPS, storage, and servers before choosing components.

❌ Mistake 3: Caching everything with the same TTL
   Tie TTLs to data-change frequency (feeds short, user profiles long).
   Wrong TTL = stale data or useless cache (thundering herd).

❌ Mistake 4: Forgetting cache invalidation
   Cache-aside with no invalidation serves stale reads forever. Invalidate
   or update the cache alongside writes; use TTL as a safety net.

❌ Mistake 5: Ignoring hot partitions
   A single hot key (celebrity, viral item) saturates one shard. Cache hot
   keys, replicate partitions, or split the key with a suffix.

❌ Mistake 6: Assuming strong consistency everywhere
   Distributed systems trade consistency for availability (CAP). Pick
   eventual consistency for feeds/notifications, strong for payments/inventory.

❌ Mistake 7: No idempotency on writes and queue consumers
   Retries cause duplicates (at-least-once delivery). Guard consumers with
   idempotency keys and track processed IDs.

❌ Mistake 8: Not discussing failure modes
   Queue down, DB failover, replica lag, CDN outage. Interviewers look for
   graceful degradation and retry/backoff strategy.
```

---

## Trade-Off Decision Table

```
Decision            Option A          Option B           Choose A when        Choose B when
─────────────────────────────────────────────────────────────────────────────────────────────
Architecture        Monolith          Microservices      small team, MVP      multiple teams, scale
DB                  SQL               NoSQL              joins/ACID needed    flexible schema, shard
Consistency         Strong            Eventual           payments/inventory   feeds/notifications
Cache               Cache-aside       Write-through      read-heavy, ok stale strong writes
Replication         Async             Sync               low write latency    durability critical
Ordering            One partition     Many partitions    strict order         throughput matters
Delivery            At-least-once     Exactly-once       logs, feeds          financial state
Sharding            By user_id        By content_id      user-centric reads   object-centric reads
```

---

## Exercises

1. **Design a rate limiter:** estimate QPS for 100M users, choose a distributed cache (Redis) + token bucket, draw the flow (LB → Rate Limiter → API).
2. **Design a URL shortener end-to-end:** capacity, API, DB schema, cache, redirect flow, analytics via queue. Write the arithmetic for storage/year and server count.
3. **Design a photo-sharing service storage:** compute per-user storage, CDN offload, object storage (S3) layout, DB for metadata.
4. **Replication drill:** given a leader with 1ms write latency and async replicas, explain what read-your-writes means and how you enforce it (route reads from the same session to the leader).
5. **Sharding drill:** pick a shard key for "user orders" and "conversations" and justify; describe two hot-spot scenarios and two mitigations each.
6. **Cache drill:** design cache-aside + write-through for an e-commerce cart; define TTL and invalidation rules.

---

## Summary

```
Component         Purpose
──────────────────────────────
Load Balancer     Distribute traffic
Reverse Proxy     Hide backend, SSL
CDN               Serve static content
Cache (Redis)     Fast data access
Message Queue     Async decoupling
SQL DB            Transactions, joins
NoSQL             Flexible schema, scale
Search Index      Full-text (ES)
Object Storage    Files/images (S3)

HLD process (the same every time):
  1. Clarify requirements (functional + non-functional)
  2. Estimate QPS, storage, bandwidth, servers
  3. Design APIs
  4. Pick DB (SQL vs NoSQL) + sharding/replication
  5. Draw components: Client → LB → Services → Cache → DB → Queue
  6. Add CDN and async workers where reads dominate
  7. Deep-dive: caching strategy, consistency, failure modes

Key patterns:
- Start simple (monolith), scale when needed
- Cache + LB + async for high traffic
- Read replicas + sharding for DB scale
- At-least-once delivery -> idempotent consumers
- Cache-aside for reads, write-through/behind for consistent writes
- Always back designs with back-of-envelope numbers
```

---

## Next
Proceed to `05-design-twitter.md` to apply this HLD framework end-to-end on a real product: timeline fan-out, sharded tweet storage, unique ID generation, search, and notifications.
