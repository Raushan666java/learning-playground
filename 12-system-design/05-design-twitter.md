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

## Summary

```
Component           Purpose
──────────────────────────────
Load Balancer       Distribute traffic
API Servers         Handle requests
Cache (Redis)       Fast timeline access
Database (SQL)      Store tweets, users, follows
Queue (Kafka)       Fan-out tweets / async work
Search              Elasticsearch for tweets
Object Storage      Media files
CDN                 Serve static + media content

Key patterns:
- Hybrid fan-out (push for normal, pull for celebrity)
- Read-heavy → cache timelines aggressively
- Shard by user_id; snowflake IDs for tweets
- Use the right store per workload
```
