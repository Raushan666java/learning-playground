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

---

## Summary

```
Component         Purpose
──────────────────────────────
Load Balancer     Distribute traffic
API Servers       Handle requests
Cache (Redis)     Fast timeline access
Database          Store tweets, users
Queue (Kafka)     Fan-out tweets
CDN               Serve static content
```
