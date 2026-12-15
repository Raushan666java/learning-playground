# Design Twitter

---

## Requirements

### Functional
```
- Post tweets (140 chars)
- Follow/unfollow users
- View timeline (home feed)
- View user profile
- Search tweets
- Like/Retweet
```

### Non-Functional
```
- High availability
- Low latency (< 500ms)
- Scalable (500M users)
- Eventual consistency
```

---

## Estimation

```
Users: 500M daily active
Tweets: 500M/day → 6000/sec
Timeline: 100M users × 10 tweets/day = 1B reads/day
Storage: 500M tweets × 280 chars × 2 bytes = 280GB/day
```

---

## API Design

```python
# Post tweet
POST /api/tweets
Body: {"content": "Hello world"}

# Get timeline
GET /api/timeline?user_id=123&page=1

# Follow user
POST /api/follow
Body: {"follower_id": 123, "following_id": 456}

# Get user tweets
GET /api/users/{user_id}/tweets
```

---

## Database Design

### Users Table
```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    email VARCHAR(100),
    created_at TIMESTAMP
);
```

### Tweets Table
```sql
CREATE TABLE tweets (
    id BIGINT PRIMARY KEY,
    user_id BIGINT,
    content VARCHAR(280),
    created_at TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Follows Table
```sql
CREATE TABLE follows (
    follower_id BIGINT,
    following_id BIGINT,
    created_at TIMESTAMP,
    PRIMARY KEY (follower_id, following_id)
);
```

---

## High-Level Design

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENTS                              │
│                    (Mobile, Web)                             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                     LOAD BALANCER                           │
│                    (Nginx, HAProxy)                          │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   API SERVER 1  │ │   API SERVER 2  │ │   API SERVER 3  │
└─────────────────┘ └─────────────────┘ └─────────────────┘
              │               │               │
              └───────────────┼───────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│    CACHE     │     │   DATABASE   │     │   QUEUE      │
│   (Redis)    │     │ (PostgreSQL) │     │   (Kafka)    │
└──────────────┘     └──────────────┘     └──────────────┘
```

---

## Detailed Design

### Timeline Generation

### Pull Model (Simple)
```
User requests timeline
→ Fetch tweets from all followed users
→ Merge and sort
→ Return top 100

Problem: Slow for users following many people
```

### Push Model (Fan-out)
```
When user posts tweet:
→ Fan-out to all followers' timelines

When user requests timeline:
→ Just read from pre-computed timeline

Problem: Large fan-out for popular users
```

### Hybrid Model (Best)
```
Use push for normal users (< 10K followers)
Use pull for celebrities (> 10K followers)

Merge at query time
```

### Timeline Service
```python
class TimelineService:
    def get_timeline(self, user_id):
        # Get pre-computed timeline from cache
        timeline = redis.get(f"timeline:{user_id}")
        
        if timeline:
            return timeline
        
        # Compute timeline
        following = db.get_following(user_id)
        tweets = []
        
        for followee in following:
            if followee.is_celebrity:
                # Pull model for celebrities
                tweets.extend(db.get_recent_tweets(followee.id, 10))
            else:
                # Read from pre-computed timeline
                tweets.extend(redis.get(f"timeline:{followee.id}"))
        
        # Sort by timestamp
        tweets.sort(key=lambda t: t.created_at, reverse=True)
        
        # Cache result
        redis.setex(f"timeline:{user_id}", 300, tweets[:100])
        
        return tweets[:100]
```

---

## Scalability

### Database Sharding
```
Shard by user_id
→ User 1-1000 → Shard 1
→ User 1001-2000 → Shard 2
→ etc.
```

### Caching Strategy
```
- Cache user profiles
- Cache timelines (5 min TTL)
- Cache trending tweets (1 min TTL)
```

### CDN Usage
```
- Serve profile pictures via CDN
- Serve static assets via CDN
```

---

## Interview Questions

### Q1: How to handle trending topics?
**Answer:** Use Redis sorted sets with timestamp as score. Update in real-time with Kafka.

### Q2: How to handle celebrity tweets?
**Answer:** Hybrid model — pull for celebrities, push for normal users.

### Q3: How to search tweets?
**Answer:** Use Elasticsearch for full-text search. Index tweets in real-time.

### Q4: How to handle viral tweets?
**Answer:** Cache aggressively, use CDN, pre-compute timelines.

### Q5: How to prevent spam?
**Answer:** Rate limiting, content moderation, ML-based detection.

### Q6: What DB would you pick and why?
**Answer:** Tweets/users → MySQL/PostgreSQL (relational, ID gen, ACID). Timeline → Redis (cached list). Trends → Redis sorted sets. Search → Elasticsearch (inverted index). Hybrid: use the right store per workload.

### Q7: How do you handle the 280-char limit and media (images/videos)?
**Answer:** Store tweet metadata in SQL; offload media to object storage (S3) + CDN; keep only URLs in the DB. Use async jobs (Kafka) for media processing.

### Q8: How do you generate globally unique tweet IDs?
**Answer:** Don't use auto-increment (leaks volume, collides on shards). Use snowflake IDs (timestamp + machine id + sequence) or a dedicated ID service.

### Q9: What happens when a user with 10M followers posts a tweet (fan-out problem)?
**Answer:** Pushing to 10M timelines is too slow. Use the hybrid model: normal users get push fan-out; celebrities use pull (others fetch their timeline on read and merge).

### Q10: How do you handle a news-feed request with good latency (<500ms)?
**Answer:** Pre-compute timelines in background and serve from Redis cache. Only on cache miss do a pull-based merge and re-cache. Response is mostly a cache read.

### Q11: How do you keep lists (timelines) sharded and consistent?
**Answer:** Shard tweets by user_id; timelines are per-user keys in Redis. Consumer group in Kafka writes to each follower's timeline list; idempotency keys avoid duplicates.

### Q12: How would you design the notification service?
**Answer:** Fan-out events to Kafka → notification service → push (FCM/APNs) / in-app. Deduplicate and batch. Separate from timeline fan-out.

---

## Common Mistakes to Avoid (for your design interview)

```python
# ❌ Mistake 1: Designing one big monolith without separation of concerns
# Split tweet ingestion, timeline, search, notifications into services

# ❌ Mistake 2: Assuming push fan-out for every user
# Celebrity fan-out explodes; use hybrid pull/push

# ❌ Mistake 3: No caching strategy or wrong TTL
# Timeline reads dominate (read-heavy) — cache aggressively

# ❌ Mistake 4: Using a single DB for everything
# Pick per workload: SQL, Redis, Elasticsearch, object storage

# ❌ Mistake 5: Ignoring failure/queue backpressure
# Kafka consumer lag, retry, DLQ (dead-letter queue)

# ❌ Mistake 6: Forgetting rate limiting and abuse
# Tweet flood, spam, follower farms — protect the write path

# ❌ Mistake 7: Auto-increment IDs across shards
# Use snowflake / UUID for distributed uniqueness

# ❌ Mistake 8: Ignoring read-your-writes on your own timeline
# Async fan-out means your own tweet may lag; merge your own tweets on read

# ❌ Mistake 9: Blocking push providers (APNs/FCM) in the write path
# Put notifications behind Kafka workers with batching, throttling, DLQ

# ❌ Mistake 10: Forgetting replica lag / hot partition on celebrities
# Split hot partitions by time bucket; serve celeb feed from replicas/cache

# ❌ Mistake 11: Synchronous search indexing on every tweet
# Index via async workers — ES lag is acceptable, blocking the post is not
```

---

## Deep-Dive: Fan-out Architecture

```mermaid
flowchart LR
    U[User posts tweet] --> G[Gossip/Ingress API]
    G --> K[(Kafka topic: tweets)]
    K --> F[Fan-out worker]
    F -->|followers <= 10k| TL[(Push to follower timelines in Redis)]
    F -->|celebrity followers > 10k| CL[Mark timeline as 'pull' for celebrities]
    TL --> TM[Timeline service reads cache]
    CL --> Q[Request-time merge w/ pull from SQL]
    TM --> R[Respond to client]
```

### Fan-out worker pseudocode
```python
def fan_out_tweet(tweet, followers):
    if len(followers) <= 10000:            # push model
        pipeline = redis.pipeline()
        for f in followers:
            pipeline.lpush(f"timeline:{f}", tweet_id)
        pipeline.expire(f"timeline:{f}", 300)
        pipeline.execute()
    else:                                   # pull model (celebrity)
        redis.sadd("celebrity_users", tweet.user_id)
        # followers pull & merge on query
```

---

## Capacity & Throughput Notes
- Writes ~6k tweets/sec handled by sharded write path + Kafka buffering.
- Reads ~1B timeline requests/day dominated by cache hits (>90%).
- Cache per-user timeline with 300s TTL; trending with 60s TTL.
- SQL sharded by user_id; indexes on `(user_id, created_at)` for tweet listing.
- Object storage for media, CDN for static + media delivery.

---

## Interview Questions (expanded)

### Q13: How do you count 'likes' and 'retweets' scalably?
**Answer:** Use a counter service backed by Redis (increment/decrement) with periodic async flush to the DB; keep exact counts in cache for hot tweets.

### Q14: How would you ensure eventual consistency for the fan-out?
**Answer:** Kafka ensures ordered, at-least-once delivery; timeline is eventually consistent within seconds. Idempotent writes prevent duplicates.

### Q15: What is your latency budget breakdown for the timeline?
**Answer:** ~500ms total: cache lookup <10ms, merge (if miss) <300ms, network + rendering the rest. p99 must stay under budget.

### Q16: How do you handle the hot-partition problem (a celebrity's feed)?
**Answer:** The celebrity's timeline is computed on read (pull) and cached; shard by content/user to avoid skew; use CDN/replication for read-heavy hot keys.

---

## Timeline Generation Deep-Dive (fan-out on write vs read)

### Fan-out on write (push)
```
User posts tweet
  → Fan-out service reads the author's follower list
  → For EVERY follower: append tweet_id to their timeline in Redis
  → Timeline read = pure cache hit.
Cost: O(followers) writes per tweet -> can't scale for celebrities.
```

### Fan-out on read (pull)
```
User posts tweet  → just store it (fast, cheap write).
Timeline read:
  → fetch tweet_ids from every followed user (pull)
  → merge + sort by time  → return top N
Cost: O(following) reads per timeline request -> slow for power users.
```

### Hybrid (real Twitter approach)
```
Threshold: followers <= 10,000 (normal) -> push (fan-out on write)
           followers >  10,000 (celebrity) -> pull (fan-out on read)

Normal user posts   -> push to follower timelines as usual.
Celebrity posts     -> do NOT push. Mark tweet as "celebrity authored".
Timeline read       -> read own pre-built Redis list
                      + at query time pull recent celebrity tweets
                      + merge two sorted lists, take top N.
```
The hybrid keeps writes bounded (no 10M fan-out) and reads fast (only merges a few celeb users per query).

### Redis feed cache layout
```
PB : feed:home:{user_id}  -> ZSET(tweet_id, score=timestamp_ms)
     ZADD feed:home:123 45213 1725300000123
     ZREVRANGE feed:home:123 0 99  → top 100 tweet_ids

PF : feed:celeb:{user_id} -> ZSET of that user's recent tweets (pull side)
     ZADD feed:celeb:999  90001 1725300000123

Trends: zset keyed per topic, score = tweet volume in last window.
```
Sorted sets make insert (push) O(log n) and top-N reads O(log n + N). The score is the tweet timestamp, so ordering is automatic and pagination is a `ZREVRANGE` with an offset.

---

## Tweet Storage: Why NoSQL/Column Store + Sharding

### Why tweets are not primarily in a normal SQL table
- Twitter-scale is write-heavy bursts and huge read fan-out; you want horizontal scale and flexible columns (retweet_of, reply_to, media IDs).
- Column stores (Cassandra-style) give high write throughput, time-ordered partitions, and fast per-user scans by clustering key.

### Storage model
```
tweets table (Cassandra-style columnar):
  partition key : user_id
  clustering key: tweet_id (or created_at)
  columns       : content, created_at, retweet_of, reply_to, media_ids, ...

Why partition by user_id:
  - The dominant query is "all tweets by user X, newest first"
    -> one partition, sequential scan, fast.
```

### Sharding by user_id
- Hash `user_id` to one of N shards; a shard holds all of a user's tweets.
- All user-scoped writes (post, like) and reads (their tweets, their replies) are single-shard operations - no cross-shard scatter.
- Global timelines / trending must be built at a higher layer since data is spread across shards.

### Hot partitions
```
Celebrity user_id contains millions of tweets -> one partition is huge and
replicated everywhere -> the shard holding it saturates while others idle.

Mitigations:
  - Split the celebrity's partition by time buckets
    (user_id + month) -> partition (user_id, "2026-09").
  - Cache the celebrity's recent tweets aggressively (pull on read).
  - Read the celebrity feed from replicas, not the primary shard.
```

---

## Unique ID Generation: Snowflake-Style

Tweets need globally unique, roughly time-ordered, sortable IDs — not auto-increment (leaks volume, collides across shards) and not random UUID (not sortable by time).

### Snowflake layout (64-bit)
```
 41 bits  : timestamp (ms since epoch)   -> ~69 years
 10 bits  : machine / shard id           -> 1024 workers
 12 bits  : sequence                     -> 4096 ids per ms per worker
  1 bit   : sign (unused / 0)
```

```python
import time

class Snowflake:
    def __init__(self, worker_id, epoch_ms=1609459200000):
        self.worker_id = worker_id
        self.epoch_ms = epoch_ms
        self.sequence = 0
        self.last_ms = -1

    def next_id(self):
        now = int(time.time() * 1000)
        if now == self.last_ms:
            self.sequence = (self.sequence + 1) & 4095
            if self.sequence == 0:      # rolled over in same ms
                while now <= self.last_ms:
                    now = int(time.time() * 1000)
        else:
            self.sequence = 0
        self.last_ms = now
        return ((now - self.epoch_ms) << 22) | (self.worker_id << 12) | self.sequence
```

```python
# Usage: one Snowflake instance per API server (worker_id = server index)
gen = Snowflake(worker_id=7)
tweet_id = gen.next_id()
print(tweet_id)          # e.g. 7171694932072038400
```
The timestamp prefix makes IDs sortable; the worker bits make it decentralized (no single ID service bottleneck); the sequence handles same-ms collisions.

---

## Elasticsearch for Search + Timeline

### When to add it
Add a search index when full-text search becomes a real requirement (search users, hashtags, tweet text). Do NOT force the primary store to handle substring queries — it cannot scale.

### How it fits
```
Tweet write path:
  API -> Kafka -> Indexer worker -> Elasticsearch (inverted index)
Timeline search request:
  Client -> Search API -> ES query (text + hashtags + user filter)
                         -> PostFilter: check permissions / blocked authors
                         -> sort by recency -> return ids -> hydrate from store
```

### Reasons and limits
- ES gives relevance ranking, fuzzy match, typo tolerance (`fuzzy`, `match_phrase`), geo filters, and aggregations for trending.
- It does NOT replace the source of truth; store tweets in the columnar cache first, index asynchronously (index lag is acceptable for search).
- Chatty writes are fanned out: every tweet = one index operation; batch via workers, not synchronously in the API path.

---

## Notifications: Push (APNs/FCM) + Queue Fan-out

```
Tweet posted -> Fan-out service
              -> if followers are "notification-subscribed"
              -> enqueue notification event into Kafka (topic: notifications)
Notification worker:
  -> reads batch of follower device tokens
  -> groups by platform (APNs for iOS, FCM for Android)
  -> sends provider notification (throttled per provider limits)
  -> deduplicate by event_id (idempotent consumer)
  -> in-app timeline of notifications in a DB per user
```
- Never send APNs/FCM synchronously in the tweet API path: provider latency and rate limits would block posting.
- Batch + throttle: APNs accepts thousands/sec, but respect per-device rate limits; use exponential backoff and a dead-letter queue for failures.
- Unsubscribe implications: build the recipient list from the follow graph AND a notification-preference table.

---

## Analytics Pipeline (Kafka -> stream processing)

```
Events everywhere (tweets, likes, views, follows)
  -> append to Kafka topics (events: {event_type, user_id, tweet_id, ts})
  -> Stream processing (Flink / Spark / Kafka Streams):
       - rolling counts per minute  -> trending topics
       - per-tweet engagement       -> feed ranking signals
       - per-user activity          -> recommendations
  -> Aggregate store (ClickHouse / time-series DB / Redis) for dashboards
  -> Batch job nightly -> warehouse (S3 + Spark) for deep analysis
```
- Statistics live in the pipeline, not in the tweet write path, so metrics never slow down posting.
- Use windowed aggregations (e.g., 5-min tumbling windows) for near-real-time trends; separate cold/batch from hot/stream.

---

## Failure Modes

### 1. Follower storm (celebrity tweets at 3 AM)
```
Celebrity with 10M followers posts.
Push fan-out would enqueue 10M timeline writes instantly
-> Kafka lag spikes, Redis write saturation, workers backlog.

Mitigation:
  - Hybrid model: celebrity tweets go to pull path (no fan-out).
  - Priority queues: high-priority celebs bypass the batch queue.
  - Backpressure: consumer lag monitoring + auto-scale workers;
    if lag grows, shed non-critical fan-out (notifications before... no,
    timeline first, notifications can lag seconds).
```

### 2. Read-your-writes on your own timeline
```
User posts a tweet, then opens their own timeline.
Fan-out is async -> their own tweet may not have been pushed yet
-> user "loses" their own tweet for a moment (bad UX).

Mitigation:
  - Merge the author's own latest tweets into the timeline read path.
  - Route the author's own timeline read to a replica that just wrote
    (monotonic reads / session pinning to leader).
  - The author's timeline is always "pull + push" so their own post
    is visible immediately.
```

### 3. Replica lag on followers (old data after refresh)
```
A follower refreshing right after a popular tweet may not see it
(seconds of eventual consistency).

Mitigation:
  - This is accepted (eventual consistency); keep lag < 2s via
    replication config; harden for VIP users with session-pinned reads.
```

---

## Interview Questions (final set)

### Q17: Explain fan-out on write vs read with a real threshold.
**Answer:** Write = push to each follower's timeline at post time (fast reads, O(followers) writes) — good under ~10k followers. Read = pull + merge at timeline request (cheap writes, O(following) reads). Twitter hybrid: push normal users, pull for celebrities > 10k followers.

### Q18: How do you store the timeline in Redis?
**Answer:** One ZSET per user: `feed:home:{user_id}` scoring `tweet_id -> timestamp`. Push appends via `ZADD`; reading is `ZREVRANGE 0 99`. TTL ~300s, rebuild on miss by pull-merging. ZSET gives sorted insert + O(log n) top-N reads.

### Q19: Why do tweets go to a columnar/NoSQL store instead of plain SQL?
**Answer:** High write throughput, per-user partition locality (primary query = one user's tweets by recency), flexible columns, and horizontal scaling. A single relational table cannot absorb 500M tweets/day with reads and indexing on text.

### Q20: How do you generate unique IDs that are also sortable by time?
**Answer:** Snowflake: `[timestamp_ms | worker_id | sequence]` in 64 bits. Time prefix = sortable; worker bits = decentralized (no single ID service); sequence handles same-ms collisions. Better than auto-increment (leaks volume, collides across shards) or UUID (not time-orderable).

### Q21: When would you actually introduce Elasticsearch?
**Answer:** When full-text search (tweet text, hashtags, users) becomes a first-class feature. Add an async indexer (Kafka -> worker -> ES) so the write path is not blocked. ES handles relevance/typo ranking; the primary store stays the source of truth.

### Q22: How do you design push notifications at Twitter scale?
**Answer:** On tweet, enqueue a notification event (user_id, tweet_id, kind) to Kafka; workers batch followers' device tokens by platform and call APNs/FCM with throttling, idempotency, retries, and a DLQ. Never call push providers from the posting path.

### Q23: What failure do you design for when a celebrity posts at 3 AM?
**Answer:** A follower storm: 10M fan-out writes spike. Hybrid pull path for celebrities, priority queues, worker auto-scaling, and backpressure so timeline stays acceptable while notifications may lag.

### Q24: How do you keep read-your-writes on someone's own timeline?
**Answer:** Fan-out is async, so merge the author's own recent tweets at read time and/or pin their reads to the leader for monotonic reads. Guarantee: a user always sees their own tweet immediately.

### Q25: How would you build the analytics/trending backend?
**Answer:** Emit provider-agnostic events to Kafka; stream-process rolling windows (Flink/Spark) for counts, then store aggregates. Trends = tweet volume/time bins; engagement = per-tweet counters feeding feed ranking. Batch to warehouse nightly.

## End-to-End Flow Recap

```mermaid
flowchart LR
    A[Client: post tweet] --> B[LB + Write API]
    B --> C[Snowflake ID service]
    B --> D[Kafka: tweets topic]
    D --> E[Fan-out worker]
    E -->|<=10k followers| F[Redis: follower home ZSETs]
    D --> G[Indexer worker]
    G --> H[(Elasticsearch)]
    D --> I[Analytics worker]
    I --> J[(ClickHouse aggregates)]
    D --> K[Notification worker]
    K --> L[APNs / FCM]
    M[Client: read timeline] --> N[LB + Timeline API]
    N --> O{Redis cache hit?}
    O -->|yes| P[Return top 100 tweet_ids]
    O -->|no| Q[Pull-merge: own tweets + celebrity feeds]
    Q --> F
```

### Walk-through
```
Write: post -> snowflake id -> store in tweet store -> Kafka.
Fan-out: worker pushes to follower ZSETs (or marks pull for celebrities).
Read: cache hit returns instantly; cache miss pulls own + celeb feeds.
Background: indexer -> ES; analytics -> aggregates; notifier -> APNs/FCM.
Result: writes never block on search/push/analytics; reads are cache-first.
```

---

## Exercises

1. **Run the Snowflake code** and generate 100 ids from two worker instances; verify no duplicates and that ids are monotonic within a worker.
2. **Redis ZSET drill:** write pseudocode for `ZADD` a new tweet into 1000 follower timelines in one pipeline, and for a paginated `ZREVRANGE` read.
3. **Hybrid threshold tuning:** pick three thresholds (2k, 10k, 100k followers) and argue the fan-out cost for each at 500M tweets/day.
4. **Design a hot-celebrity fix:** explain partition splitting and reactive caching for a user with 50M followers whose shard saturates; write the mitigation as a decision list.
5. **Notification budget:** compute QPS of notification events for 500M tweets/day if 30% of followers subscribe; size the Kafka topic and worker count.
6. **Failure walkthrough:** simulate the 3 AM follower storm, then the read-your-writes gap; for each, write the design change that fixes it.

---

## Summary

```
Component           Purpose
──────────────────────────────
Load Balancer       Distribute traffic
API Servers         Handle requests
Cache (Redis)       Fast timeline access (ZSET per user)
Database (NoSQL)    Tweet store sharded by user_id
Queue (Kafka)       Fan-out, notifications, analytics events
Search              Elasticsearch for tweets (async index)
Object Storage      Media files
CDN                 Serve static + media content

Key patterns:
- Hybrid fan-out: push normal users, pull celebrities (threshold ~10k)
- Timeline = Redis ZSET(tweet_id -> timestamp); TTL 300s
- Tweets in a columnar store partitioned by user_id; hot partitions split by time
- Snowflake IDs: [ts | worker | seq] for globally unique, time-sortable ids
- ES only for search (async indexer), source of truth stays the store
- Notifications and analytics go through Kafka; never block the write path
- Design for failure: 3 AM follower storm, read-your-writes on your own feed
```

---

## Next
Proceed to `06-design-whatsapp.md` to design a real-time chat system: WebSocket gateways, message ordering, presence, fan-out for groups, and multi-device sync.
