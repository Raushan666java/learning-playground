# Design Instagram

---

## Learning Objectives

- Design a photo sharing platform with feed generation, media upload, likes, comments, and explore
- Understand fan-out on write vs fan-out on read (hybrid approach for celebrities)
- Design the media processing pipeline for images and reels
- Handle hot-key contention for like counters on viral posts
- Implement keyset/cursor pagination for comments and feeds
- Model hashtag extraction and explore page ranking
- Handle stories with 24-hour TTL expiry

---

## Functional Requirements

```
1. Upload photo or reel with caption
2. View feed of posts from followed users
3. Like and comment on posts
4. Follow/unfollow users
5. Search by username, hashtag, location
6. Explore page (trending posts, personalized)
7. Stories (24-hour expiry)
```

## Non-Functional Requirements

```
1. Feed loads in < 200ms (cached, pre-computed)
2. 99.99% availability
3. Support 2B registered users, 500M DAU
4. Media upload completes in < 5 seconds
5. Like counts update in < 1 second (eventual consistency acceptable)
6. Feed should show posts in reverse-chronological order (with ranking)
```

---

## Capacity Estimation

### Daily volume

```
DAU:                       500,000,000
Posts per user/day:        0.5 (not everyone posts daily)
Total posts/day:           250,000,000
Media per post:            1.5 (some posts have multiple images)
Total media uploads/day:   375,000,000
Likes per user/day:        100
Total likes/day:           50,000,000,000 (50B)
Comments per user/day:     10
Total comments/day:        5,000,000,000 (5B)
Feed requests per user:    10
Total feed requests/day:   5,000,000,000 (5B)
```

### Storage

```
Image upload (avg):        3 MB
Image variants:            3 (thumbnail 150KB, medium 500KB, original 3MB)
Storage per image:         3.65 MB
Media storage/day:         375M * 3.65 MB = 1.37 PB/day
With CDN:                  Original in S3, variants on CDN
Metadata/day:              250M * 1 KB = 250 GB/day
```

### Bandwidth

```
Feed reads:                5B requests/day = ~58K req/s
Peak feed reads:           58K * 3x = 174K req/s
Feed response size:        20 posts * 50 KB (thumbnails) = 1 MB per feed
Peak bandwidth:            174K * 1 MB = 174 GB/s (CDN handles this)
Upload bandwidth:          375M * 3 MB / 86400 = ~13 GB/s
```

---

## High-Level Architecture

```
┌──────────┐     ┌──────────────┐     ┌────────────────┐
│  Client   │────▶│ API Gateway  │────▶│  Post Service  │
│ (Mobile)  │     │ (rate limit) │     │                │
└──────────┘     └──────────────┘     └───────┬────────┘
                                               │
              ┌────────────────────────────────┼──────────────┐
              │                                │              │
       ┌──────▼──────┐  ┌──────────────┐  ┌───▼──────┐ ┌────▼──────┐
       │  Feed        │  │  Media       │  │  Like/   │ │  Comment  │
       │  Service     │  │  Service     │  │  Comment │ │  Service  │
       └──────┬──────┘  └──────┬───────┘  └───┬──────┘ └────┬──────┘
              │                 │              │              │
       ┌──────▼──────┐  ┌──────▼───────┐  ┌───▼──────┐ ┌────▼──────┐
       │  Redis       │  │  S3 + CDN    │  │  Redis   │ │  Cassandra│
       │  (feed cache)│  │  (media)     │  │  (counters)│ │ (comments)│
       └─────────────┘  └──────────────┘  └──────────┘ └───────────┘
```

---

## Media Pipeline

### Upload flow

```mermaid
flowchart TD
    A[Client uploads photo] --> B[API Gateway]
    B --> C[Media Service]
    C --> D[Presigned S3 URL]
    D --> E[Client uploads directly to S3]
    E --> F[S3 event trigger]
    F --> G[Lambda: image processing]
    G --> H[Generate variants]
    H --> H1[Thumbnail 150x150]
    H --> H2[Medium 640x640]
    H --> H3[Original]
    H1 --> I[Store in S3]
    H2 --> I
    H3 --> I
    I --> J[CDN invalidation]
    J --> K[Return media_id to client]
    K --> L[Client creates post with media_id]
```

### Image processing pipeline

```python
from PIL import Image
import io

class ImageProcessor:
    VARIANTS = {
        "thumbnail": (150, 150),
        "medium":    (640, 640),
        "original":  None,  # keep original dimensions
    }

    def process(self, image_bytes: bytes) -> dict[str, bytes]:
        img = Image.open(io.BytesIO(image_bytes))
        results = {}
        for name, size in self.VARIANTS.items():
            if size is None:
                results[name] = image_bytes
            else:
                resized = img.copy()
                resized.thumbnail(size, Image.LANCZOS)
                buf = io.BytesIO()
                resized.save(buf, format='JPEG', quality=85)
                results[name] = buf.getvalue()
        return results

    def extract_metadata(self, image_bytes: bytes) -> dict:
        img = Image.open(io.BytesIO(image_bytes))
        return {
            "width": img.width,
            "height": img.height,
            "format": img.format,
            "exif": img.getexif() if hasattr(img, 'getexif') else {},
        }
```

### Reel processing

```
Reels (video) require additional processing:
1. Receive video upload (up to 90 seconds)
2. Transcode to multiple qualities (360p, 720p, 1080p)
3. Segment into HLS (2-4 second chunks)
4. Generate thumbnail strip (for scrubbing preview)
5. Audio normalization (loudness level)
6. Store segments in S3, manifest on CDN

Timeline: Upload -> Transcode (30-60 seconds) -> Published
User sees "Processing" state until transcode completes
```

---

## Feed Generation

### Fan-out on write (for most users)

```
When user with 1,000 followers creates a post:
1. Post service creates post record
2. Fan-out worker:
   a. Fetch all follower IDs from followers table
   b. For each follower, prepend post_id to their feed list
   c. Feed stored in Redis: ZADD feed:{user_id} timestamp post_id
   d. Cap feed at 800 entries (ZREMRANGEBYRANK to trim)

Write amplification: 1 post = 1,001 writes (1 post + 1,000 feed updates)
For users with < 10K followers: acceptable
```

### Fan-out on read (for celebrities)

```
When user with 10M followers creates a post:
- Fan-out on write = 10M writes per post (unacceptable)
- Instead: store post, do NOT fan out

Feed read for a follower of this celebrity:
1. Read pre-computed feed from Redis (for normal users' posts)
2. Check "celebrity_posts" list for any new posts from followed celebrities
3. Merge: pre-computed feed + celebrity posts (sorted by timestamp)
4. Return merged feed

Celebrity posts stored in: Redis SET celebrity:{celebrity_id} = [post_ids]
Or: store in a separate "live feed" table, merge at read time
```

### Hybrid fan-out strategy

```python
def fan_out_post(post, author_id, followers):
    follower_count = get_follower_count(author_id)

    if follower_count < 10_000:
        # Fan-out on write: push to all followers' feeds
        for follower_id in followers:
            redis.zadd(f"feed:{follower_id}",
                       {post.post_id: post.created_at})
            redis.zremrangebyrank(f"feed:{follower_id}", 0, -801)
    else:
        # Fan-out on read: mark as celebrity post
        redis.sadd(f"celebrity_posts:{author_id}", post.post_id)
        redis.expire(f"celebrity_posts:{author_id}", 86400)

def get_feed(user_id, cursor=None, limit=20):
    # 1. Get pre-computed feed (fan-out on write posts)
    precomputed = redis.zrevrange(f"feed:{user_id}", 0, -1)

    # 2. Get celebrity posts from followed users
    followed_celebrities = get_followed_celebrities(user_id)
    celebrity_posts = []
    for celeb_id in followed_celebrities:
        posts = redis.smembers(f"celebrity_posts:{celeb_id}")
        celebrity_posts.extend(posts)

    # 3. Merge and deduplicate
    all_posts = set(precomputed) | set(celebrity_posts)

    # 4. Fetch post details, sort by timestamp
    posts = fetch_posts_details(all_posts)
    posts.sort(key=lambda p: p.created_at, reverse=True)

    # 5. Apply cursor pagination
    if cursor:
        posts = [p for p in posts if p.created_at < cursor]

    return posts[:limit]
```

### Feed stored in Redis

```
Redis sorted set: feed:{user_id}
  - Score: timestamp (epoch milliseconds)
  - Member: post_id
  - Capped at 800 entries (most recent)

Operations:
  ZADD feed:123 1694000000000 post_abc     (add to feed)
  ZREVRANGE feed:123 0 19                    (get top 20)
  ZREMRANGEBYRANK feed:123 0 -801           (trim beyond 800)
  ZSCORE feed:123 post_abc                   (check if in feed)

Why Redis sorted set:
- O(log N) insert
- O(log N + M) range query
- Automatic ordering by score
- Memory-efficient (compact encoding for small sets)
```

---

## Post Metadata (Postgres/MySQL)

### Why relational database

```
- Post metadata is relational (user -> post -> likes -> comments)
- Needs ACID transactions for like/unlike (avoid double-like)
- Query patterns: get posts by user, get post by ID
- Not write-heavy for metadata (media goes to S3)
- Strong consistency needed for post existence checks
```

### Schema

```sql
CREATE TABLE posts (
    post_id         UUID PRIMARY KEY,
    user_id         UUID NOT NULL REFERENCES users(user_id),
    caption         TEXT,
    media_type      VARCHAR(10),  -- 'image', 'reel', 'carousel'
    media_ids       UUID[],       -- array of media asset IDs
    like_count      INT DEFAULT 0,
    comment_count   INT DEFAULT 0,
    created_at      TIMESTAMP DEFAULT NOW(),
    updated_at      TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_posts_user ON posts(user_id, created_at DESC);

CREATE TABLE follows (
    follower_id     UUID,
    followee_id     UUID,
    created_at      TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (follower_id, followee_id)
);

CREATE INDEX idx_follows_followee ON follows(followee_id);
-- Find all followers of a user: SELECT follower_id FROM follows WHERE followee_id = ?
```

### Likes as counter vs separate table

```
Option 1: Counter column on posts table
  - like_count on posts table (fast reads, no join)
  - Problem: hot-key contention on popular posts (thousands of likes/sec)
  - Solution: Redis INCR for real-time count, periodic sync to DB

Option 2: Separate likes table
  CREATE TABLE likes (
      user_id     UUID,
      post_id     UUID,
      created_at  TIMESTAMP DEFAULT NOW(),
      PRIMARY KEY (user_id, post_id)
  );
  - Supports "who liked this" query
  - COUNT(*) is slow for popular posts
  - Problem: table grows unbounded

Recommended: Hybrid
  - Redis INCR like:{post_id} for real-time counter
  - likes table for "did user X like this" check
  - Periodic batch job syncs Redis counter to posts.like_count
  - For hot posts: use Redis counter only (skip table for display)
```

### Hot-key contention for popular posts

```
Problem: Post by celebrity gets 10,000 likes/second
- Redis single key like:{post_id} becomes a bottleneck
- All like operations hit the same Redis shard

Solutions:
1. Local counter aggregation: Each app server aggregates likes in memory,
   flush to Redis every 1 second (reduces Redis writes by 1000x)
2. Sharded counter: like:{post_id}:{shard} where shard = random(0,9)
   - Total = sum of all shards
   - Reduces contention by 10x
3. Accept eventual consistency: like count may be off by a few for 1-2 seconds
```

```python
class LikeService:
    def __init__(self, redis_client):
        self.redis = redis_client

    def like(self, post_id: str, user_id: str):
        # Check if already liked (idempotent)
        if self.redis.sismember(f"liked:{post_id}", user_id):
            return

        # Add to liked set
        self.redis.sadd(f"liked:{post_id}", user_id)

        # Increment sharded counter
        shard = hash(user_id) % 10
        self.redis.incr(f"like_count:{post_id}:{shard}")

    def get_like_count(self, post_id: str) -> int:
        total = 0
        for shard in range(10):
            count = self.redis.get(f"like_count:{post_id}:{shard}")
            total += int(count or 0)
        return total

    def has_liked(self, post_id: str, user_id: str) -> bool:
        return self.redis.sismember(f"liked:{post_id}", user_id)
```

---

## Comments

### Comment structure (Cassandra)

```sql
CREATE TABLE comments (
    post_id     UUID,
    comment_id  TIMEUUID,
    user_id     UUID,
    content     TEXT,
    like_count  INT,
    parent_id   UUID,  -- for nested replies (null = top-level)
    created_at  TIMESTAMP,
    PRIMARY KEY (post_id, comment_id)
) WITH CLUSTERING ORDER BY (comment_id DESC);
```

### Cursor pagination for comments

```
Problem with offset pagination:
  - OFFSET 1000 LIMIT 20 requires scanning 1020 rows
  - As offset grows, query gets slower
  - New comments inserted cause offset shift (user sees duplicate)

Keyset/cursor pagination:
  - Use last comment_id as cursor
  - WHERE post_id = X AND comment_id < last_cursor
  - LIMIT 20
  - Always O(1) regardless of page number
  - New comments don't affect pagination
```

```python
def get_comments(post_id, cursor=None, limit=20):
    if cursor:
        query = """
            SELECT * FROM comments
            WHERE post_id = %s AND comment_id < %s
            ORDER BY comment_id DESC
            LIMIT %s
        """
        rows = db.execute(query, post_id, cursor, limit + 1)
    else:
        query = """
            SELECT * FROM comments
            WHERE post_id = %s
            ORDER BY comment_id DESC
            LIMIT %s
        """
        rows = db.execute(query, post_id, limit + 1)

    has_more = len(rows) > limit
    comments = rows[:limit]
    next_cursor = comments[-1]['comment_id'] if comments else None

    return {
        "comments": comments,
        "next_cursor": next_cursor,
        "has_more": has_more
    }
```

---

## Hashtag and Mention Extraction

```
When a post is created:
1. Parse caption for hashtags: #topic #trending
2. Parse caption for mentions: @username
3. Store in Elasticsearch for search

Elasticsearch indexing:
{
  "post_id": "p_abc",
  "hashtags": ["topic", "trending"],
  "mentions": ["user_123"],
  "caption": "Great day! #topic #trending @user_123",
  "like_count": 1500,
  "created_at": "2024-09-06T12:00:00Z"
}

Search by hashtag:
  GET /posts/_search
  {
    "query": { "term": { "hashtags": "trending" } },
    "sort": [{ "like_count": "desc" }, { "created_at": "desc" }],
    "size": 20
  }

Autocomplete:
  GET /posts/_search
  {
    "query": {
      "match_phrase_prefix": { "hashtags": "tren" }
    },
    "size": 5
  }
```

---

## Explore Page

```
Explore page shows trending and personalized content:

1. Trending posts: Posts with highest like_count in last 24h
   - Precomputed by batch job every hour
   - Stored in Redis: ZADD trending_posts timestamp post_id
   - Score = like_count * recency_weight

2. Personalized: Posts similar to what user has liked before
   - User's liked posts -> extract tags/topics
   - Find posts with similar tags
   - Score by relevance + popularity

3. Location-based: Popular posts near user's location
   - Redis GEORADIUS on posts with location data
   - Combine with trending score

Architecture:
  Batch job (hourly) ->
    1. Query posts from last 24h
    2. Compute trending_score = like_count / (hours_since_post + 2)^1.5
    3. Store top 1000 in Redis ZADD trending:global
    4. Store top 100 per category in Redis

  Online (per request):
    1. Fetch trending posts from Redis
    2. Filter out already-seen posts (user's view history)
    3. Mix in personalized recommendations (30% trending, 70% personalized)
    4. Return 20 posts
```

---

## Stories

### TTL-based system

```
Stories expire after 24 hours. Implementation:

1. Story creation:
   - Store story in S3 (media)
   - Store metadata: {user_id, story_id, created_at, expires_at}
   - expires_at = created_at + 24 hours
   - Add to Redis: ZADD stories:{user_id} expires_at story_id

2. Story display:
   - Fetch from Redis: ZRANGEBYSCORE stories:{user_id} now +inf
   - Stories with expires_at > now are active

3. Expiry job:
   - Cron job runs every 5 minutes
   - Delete stories where expires_at < now
   - Clean up Redis: ZREMRANGEBYSCORE stories:{user_id} -inf now
   - Delete from S3 (lifecycle policy handles this automatically)

Redis structure:
  ZADD stories:{user_id} {expires_at_epoch} {story_id}
  ZRANGEBYSCORE stories:{user_id} {current_time} +inf
```

### Story rings (who has stories)

```
Feed page shows colored rings around profile pictures of users with stories:

1. When user views feed:
   - Fetch list of followed user IDs
   - Batch check: which followed users have stories?
   - MGET story_status:{user1}, story_status:{user2}, ...

2. Redis structure:
   SET story_status:{user_id} = "active" (TTL 24 hours)
   On story creation: SET story_status:{user_id} "active" EX 86400
   On story deletion: DEL story_status:{user_id}

3. Story ranking: newest stories first
   ZADD story_ring:{viewer_id} {story_timestamp} {author_id}
```

---

## Detailed Design Components

### Follow/unfollow flow

```python
class FollowService:
    def follow(self, follower_id, followee_id):
        # Idempotent: check if already following
        if self.db.exists("SELECT 1 FROM follows WHERE follower_id=%s AND followee_id=%s",
                          follower_id, followee_id):
            return

        self.db.execute(
            "INSERT INTO follows (follower_id, followee_id) VALUES (%s, %s)",
            follower_id, followee_id
        )

        # Invalidate follower's feed cache (optional, or let it recompute)
        self.redis.delete(f"feed:{follower_id}")

    def unfollow(self, follower_id, followee_id):
        self.db.execute(
            "DELETE FROM follows WHERE follower_id=%s AND followee_id=%s",
            follower_id, followee_id
        )
        self.redis.delete(f"feed:{follower_id}")
```

### Post creation flow

```mermaid
sequenceDiagram
    participant C as Client
    participant API as API Gateway
    participant PS as Post Service
    participant MS as Media Service
    participant FS as Fan-out Service
    participant R as Redis

    C->>API: upload photo(s)
    API->>MS: presigned S3 URLs
    C->>MS: upload to S3 directly
    MS->>MS: process (resize, thumbnails)
    MS-->>C: media_ids

    C->>API: create post (caption, media_ids)
    API->>PS: create_post(user_id, caption, media_ids)
    PS->>PS: save to Postgres
    PS->>FS: fan_out(post_id, user_id)
    FS->>R: ZADD feed:{follower_id} for each follower
    PS-->>C: post created
```

### Image download flow

```
1. Client requests post
2. API returns post metadata with media_ids
3. Client requests image URLs:
   GET /api/v1/media/{media_id}/urls
4. Server returns:
   {
     "thumbnail": "https://cdn.example.com/thumb/{media_id}.jpg",
     "medium": "https://cdn.example.com/medium/{media_id}.jpg",
     "original": "https://cdn.example.com/original/{media_id}.jpg"
   }
5. Client loads thumbnail in feed (fast, small)
6. Client loads medium on tap (detail view)
7. Client loads original on zoom (full resolution)
```

---

## Common Mistakes

```
1. Global counter contention on viral posts
   -> Single Redis key becomes bottleneck (10K writes/sec)
   -> Use sharded counters or local aggregation before flush

2. Unbounded feed rebuild on follow
   -> Following a celebrity with 10M followers: 10M feed updates
   -> Use hybrid fan-out: celebrities use fan-out on read

3. Offset pagination for comments
   -> OFFSET 10000 LIMIT 20 scans 10020 rows
   -> Use keyset/cursor pagination (WHERE comment_id < cursor)

4. Storing media in database
   -> Database becomes bloated, backups slow
   -> Store in S3, reference by media_id

5. No feed cache invalidation strategy
   -> Feed becomes stale if not refreshed
   -> Option A: TTL-based (expire after 5 min)
   -> Option B: Event-driven (new post invalidates follower feeds)
   -> Option C: Hybrid (pre-computed + real-time merge)

6. Synchronous fan-out on post creation
   -> If 100K followers, fan-out takes minutes
   -> Use async fan-out with background workers (Kafka queue)

7. No rate limiting on post creation
   -> Spam accounts can flood the feed
   -> Rate limit: 5 posts/hour per user, 100 likes/hour

8. Fetching full post details for every feed item
   -> Feed response becomes large (all media URLs, all metadata)
   -> Return minimal data (post_id, thumbnail, like_count)
   -> Client fetches full details on tap (detail view)
```

---

## Interview Questions and Answers

### Q1: Explain fan-out on write vs fan-out on read for feed generation

```
Answer:
Fan-out on write (push):
  - When user posts, push post_id to all followers' feed caches
  - Pro: Feed reads are fast (pre-computed)
  - Con: Write amplification (1 post = N follower updates)
  - Works for: Users with < 10K followers (write amplification bounded)

Fan-out on read (pull):
  - Post stored once; followers fetch on read
  - Pro: No write amplification
  - Con: Slow reads (must merge posts from all followees)
  - Works for: Celebrity accounts (10M+ followers, can't push to all)

Instagram hybrid:
  - Normal users: fan-out on write (push to followers)
  - Celebrities (10K+ followers): fan-out on read (merge at read time)
  - Feed = pre-computed feed + celebrity posts (sorted by timestamp)
```

### Q2: How do you handle like count for a post with 10M likes?

```
Answer:
- Single Redis key becomes hot: 10K likes/sec all hitting one shard
- Solution: Sharded counters
  like_count:{post_id}:{shard} where shard = hash(user_id) % 10
  - 10 separate keys, each handles 1K writes/sec
  - Total = sum of all 10 shards
- Alternative: Local aggregation
  - Each app server accumulates likes in memory
  - Flush to Redis every 1 second (reduces writes 1000x)
  - Accept off-by-a-few for 1 second
- Periodic sync to Postgres for persistence
```

### Q3: How do you design the feed ranking algorithm?

```
Answer:
- Score = f(recency, engagement, relationship)
- recency: time since post created (exponential decay)
- engagement: like_count + comment_count + share_count (weighted)
- relationship: how often user interacts with author (likes, comments, DMs)
- Score = 0.4 * recency + 0.3 * engagement + 0.3 * relationship

Implementation:
- Batch precompute scores for all posts in user's feed (nightly)
- Store in Redis sorted set: feed:{user_id} (score = ranking_score)
- On read: ZREVRANGE to get top 20 by score
- Re-score on the fly for real-time accuracy (lightweight formula)
```

### Q4: How do you implement stories with 24-hour expiry?

```
Answer:
- Redis sorted set: stories:{user_id} with score = expires_at epoch
- On creation: ZADD stories:{user_id} {created_at + 86400} {story_id}
- On read: ZRANGEBYSCORE stories:{user_id} now +inf
- Background job: ZREMRANGEBYSCORE every 5 min to clean expired
- S3 lifecycle policy: auto-delete objects after 24h
- Story ring indicator: SET story_status:{user_id} "active" EX 86400
```

### Q5: How do you handle the explore page at scale?

```
Answer:
1. Batch job (hourly): compute trending posts from last 24h
   trending_score = like_count / (hours_since_post + 2)^1.5
   Store top 1000 in Redis: ZADD trending:global

2. Online serving:
   - Fetch trending posts from Redis (O(log N + M))
   - Filter out already-seen posts (check user's view history)
   - Mix with personalized recommendations (70% personalized, 30% trending)
   - Apply diversity: no 2 consecutive posts from same author/hashtag

3. Cold start: show global trending (no personalization)
4. After 50+ likes: switch to personalized explore
```

### Q6: How do you implement cursor-based pagination?

```
Answer:
- Offset pagination: OFFSET 20 LIMIT 20 (scans 40 rows, gets slower with offset)
- Cursor pagination: WHERE created_at < last_cursor ORDER BY created_at DESC LIMIT 20

Advantages:
- O(1) regardless of page number (uses index, no offset scanning)
- Stable: new insertions don't shift results
- Efficient for Cassandra (clustering key range scan)

Implementation:
- Return next_cursor = last item's created_at or ID
- Client sends cursor in next request
- Server: WHERE post_id < cursor ORDER BY post_id DESC LIMIT 20
```

### Q7: How do you prevent duplicate likes?

```
Answer:
- Redis SET: liked:{post_id} contains user_ids who liked
- Before liking: SISMEMBER liked:{post_id} user_id
- If already member: return (idempotent, no-op)
- If not member: SADD liked:{post_id} user_id + INCR like_count
- Also enforce in DB: PRIMARY KEY (user_id, post_id) on likes table
- Double protection: Redis for fast check, DB for durability
```

### Q8: How do you handle hashtags in search?

```
Answer:
- On post creation: extract hashtags from caption via regex
- Index in Elasticsearch: hashtags as keyword field
- Search: term query on hashtags field
- Autocomplete: match_phrase_prefix on hashtags
- Faceted search: aggregate by hashtag, show top 10 trending hashtags
- Caching: Redis cache for popular hashtag search results (TTL 60s)
```

### Q9: How do you design media upload for Instagram?

```
Answer:
1. Client requests presigned S3 URL from media service
2. Client uploads directly to S3 (no server proxy)
3. S3 triggers Lambda on upload
4. Lambda: generates thumbnail (150x150), medium (640x640), keeps original
5. All variants stored in S3 under same media_id prefix
6. CDN (CloudFront) serves images from S3
7. Client creates post referencing media_ids
8. Total upload time: < 3 seconds for a 3MB image (direct to S3)

Why presigned URLs:
- Application server doesn't proxy uploads (saves bandwidth/CPU)
- Direct S3 upload: faster, more reliable
- CDN handles downloads (reduces S3 egress costs)
```

### Q10: How do you handle viral posts that crash the system?

```
Answer:
- Viral post: 100K likes/min, 10K comments/min
- Like count: sharded Redis counters (10 shards, 10K/min = 1K/min per shard)
- Comments: Cassandra (write-optimized, handles high write throughput)
- Feed: fan-out on write may be slow (if author has 1M followers)
  -> Use async fan-out with Kafka (workers process in parallel)
  -> Users see post on next feed refresh (not instant)
- CDN: pre-cache the post's media (thumbnail already on CDN from upload)
- Rate limiting: prevent like-spam (max 100 likes/minute per user)
```

---

## Exercises

```
1. Implement the hybrid fan-out strategy:
   - Normal user: push post to all followers' Redis feeds
   - Celebrity: store in separate list, merge at read time
   - Test with 100 normal users and 1 celebrity with 10K followers

2. Design the Redis data model for:
   - Feed (sorted set, capped at 800)
   - Like counts (sharded counters)
   - Stories (sorted set with TTL)

3. Build cursor-based pagination:
   - Fetch 20 comments per page
   - Return next_cursor for next page
   - Test with 1000 comments

4. Implement like with deduplication:
   - Check Redis SET before adding
   - Increment sharded counter
   - Return total count

5. Design the explore page algorithm:
   - Trending score = like_count / (hours + 2)^1.5
   - Precompute top 1000 trending posts
   - Mix with personalized recommendations
```

---

## Summary

```
Instagram is a social media platform built on:
- Hybrid fan-out: push for normal users, pull for celebrities
- Redis sorted sets for feed cache (capped at 800 entries)
- Postgres for relational metadata (posts, follows, likes)
- Cassandra for write-heavy comments (time-series friendly)
- S3 + CDN for media (presigned URLs for direct upload)
- Sharded Redis counters for viral like counts
- Keyset pagination for comments and feeds (cursor-based)
- Elasticsearch for hashtag/mention search with autocomplete
- Stories: Redis sorted set with 24-hour TTL expiry
- Batch trending computation for explore page (hourly Spark job)

Key insight: Instagram's feed generation is the hardest problem.
Fan-out on write is fast to read but expensive to write (N followers = N writes).
Fan-out on read is cheap to write but slow to read (must merge at read time).
The hybrid approach (push for normal, pull for celebrities) balances both extremes.
```

---

## Next

Continue to `10-scalability.md` to learn about scalability patterns
including load balancing, caching, database scaling, and message queues.
