# System Design Interview — The 7-Step Framework

> This is the single most reusable artifact in your placement prep. Memorize the skeleton,
> drill the estimation math, and practice the exact phrases below until they are automatic.
> Every design question follows the same structure — the system changes, the method does not.

---

## Step 0 — Mental Model (10 seconds before you start)

Before the interviewer finishes the prompt, have this mental checklist ready:

1. Read the problem out loud, paraphrase it back in your own words
2. Identify the system type: CRUD? Real-time? Streaming? Data pipeline? ML serving?
3. Pick the first 2-3 functional requirements you will confirm

---

## Step 1 — Requirements Gathering (2-3 min)

### What to say

> "Before I start designing, let me clarify the scope. I'll ask about functional
> requirements first, then non-functional constraints, then we'll estimate scale."

### Functional requirements (the WHAT)

Ask these in order, adapt per system:

| Category | Question | Example for URL Shortener |
|----------|----------|--------------------------|
| Core action | What is the primary operation? | Create short URL, redirect |
| Read/write ratio | What is the expected read:write ratio? | 100:1 (reads dominate) |
| Users | Who are the users? Auth required? | Anonymous creation, public redirect |
| Lifecycle | Do URLs expire? Can they be deleted? | Optional TTL, no edit |
| Analytics | Do we track clicks? | Yes, count + geography |
| Search | Is there a search/list feature? | No (not MVP) |

### Non-functional requirements (the HOW WELL)

| Constraint | Question | Typical answer range |
|------------|----------|---------------------|
| Scale | How many DAU? Peak QPS? | 10M DAU, 1K QPS write, 100K QPS read |
| Latency | What is the p99 latency target? | Redirect < 100ms, creation < 500ms |
| Availability | What uptime do we need? | 99.9% (3 nines) or 99.99% (4 nines) |
| Consistency | Strong or eventual consistency? | URL creation eventual (OK if short delay) |
| Durability | Must data survive crashes? | Yes, URLs must not be lost |
| Security | Abuse prevention needed? | Rate limiting, spam detection |

### Exact phrases interviewers want to hear

- "Let me confirm the functional scope before designing anything."
- "What is the read-to-write ratio?" (shows you think about asymmetry)
- "Are we optimizing for latency or throughput here?"
- "Is strong consistency required, or can we tolerate eventual?"
- "What is the failure mode the interviewer cares most about?"

---

## Step 2 — Capacity Estimation (2-3 min)

### The formula bank

```
DAU = daily active users
QPS = DAU * requests_per_user / 86400
Peak_QPS = 2x to 5x average QPS
Storage_per_year = QPS_write * bytes_per_record * 86400 * 365
Bandwidth = QPS * avg_response_size
```

### Worked Example 1 — URL Shortener (10M DAU)

```
Given:
  DAU = 10,000,000
  Each user creates 1 URL/day, reads 10 URLs/day
  URL record: short_code (7 bytes) + long_url (500 bytes) + user_id (8 bytes) + created_at (8 bytes)
  Total per record: ~523 bytes

Write QPS:
  10M writes / 86400 = ~116 writes/s
  Peak: 116 * 3 = 348 writes/s

Read QPS:
  100M reads / 86400 = ~1,157 reads/s
  Peak: 1157 * 3 = 3,471 reads/s

Storage per year:
  10M * 365 = 3.65B records/year
  3.65B * 523 bytes = ~1.91 TB/year
  With indexes: ~2.5 TB/year

Bandwidth (read-heavy):
  3,471 peak reads * 500 bytes = 1.7 MB/s (trivial)
  CDN absorbs 90%+ of reads
```

### Worked Example 2 — Chat System (1M concurrent)

```
Given:
  1,000,000 concurrent users
  Each sends 40 messages/hour = ~11 messages/min
  Avg message: 100 bytes payload + 20 bytes metadata = 120 bytes

Message write QPS:
  1M * 11 / 60 = ~183,333 messages/s
  Peak: 183K * 2 = 366K msgs/s

Delivery read QPS (each message read once per recipient):
  Assume 1:1 chat mostly: 183K reads/s
  Group chats (avg 5 members): 183K * 3 avg = 550K reads/s
  Peak: 1.1M reads/s

Storage per month:
  183K * 120 bytes * 86400 * 30 = ~572 GB/month
  With message history retention (1 year): ~6.9 TB

Connections:
  1M WebSocket connections
  Each connection ~10KB state = 10GB RAM for connection state
  Need connection pooling across multiple servers
```

### Worked Example 3 — News Feed System (500M DAU)

```
Given:
  DAU = 500,000,000
  Each user scrolls feed 5x/day, loads 20 posts per scroll
  Each user creates 0.5 posts/day on average

Feed read QPS:
  500M * 5 * 20 / 86400 = ~578,703 reads/s
  Peak: 579K * 3 = 1.74M reads/s

Post write QPS:
  500M * 0.5 / 86400 = ~2,901 writes/s
  Peak: 2901 * 3 = 8,703 writes/s

Fanout calculation (write-side):
  Average user follows 200 people
  Each post fans out to 200 follower feeds
  Fanout writes = 2,901 * 200 = 580,200/s (heavy!)
  Optimization: fanout-on-read for users with >10K followers (celebrities)

Storage per year:
  500M * 0.5 * 365 = 91.25B posts/year
  Post metadata: ~500 bytes → 45.6 TB/year
  Media: separate CDN/S3, not counted here
```

---

## Step 3 — API Design (3-5 min)

### Conventions to state aloud

- "I will use REST for resource-oriented APIs; GraphQL if the client needs flexible field selection."
- "All endpoints are behind an API gateway with auth, rate limiting, and request logging."
- "Request/response payloads use JSON with snake_case fields."
- "Pagination via cursor-based approach for feeds; offset for admin lists."

### System 1 — URL Shortener

```
POST /v1/urls
  Request:  { "long_url": "https://...", "custom_alias": "my-link", "ttl_hours": 72 }
  Response: { "short_url": "https://sho.rt/abc123", "expires_at": "2026-09-12T00:00:00Z" }
  Status:   201 Created, 409 Conflict (alias taken), 400 (invalid URL)

GET /{short_code}
  Response: 302 Redirect to long_url
  Side effect: increment click counter (async via queue)
  Cache: CDN edge caches GET for 1h

GET /v1/urls/{short_code}/stats
  Response: { "clicks": 14823, "unique_visitors": 9812, "top_countries": [...] }
```

### System 2 — Chat Application

```
POST /v1/conversations
  Request:  { "type": "direct", "participant_ids": [123, 456] }
  Response: { "conversation_id": "conv_789" }

POST /v1/conversations/{id}/messages
  Request:  { "content": "Hello!", "type": "text" }
  Response: { "message_id": "msg_012", "timestamp": "2026-09-09T10:30:00Z" }
  Status:   201 Created, 403 (not a member)

GET /v1/conversations/{id}/messages?before=msg_012&limit=50
  Response: { "messages": [...], "has_more": true, "cursor": "msg_010" }

WebSocket: wss://chat.example.com/v1/stream?token=...
  Events: message.new, message.read, user.typing, user.online
```

### System 3 — News Feed

```
GET /v1/feed?cursor=abc123&limit=20
  Response: { "posts": [...], "next_cursor": "def456", "has_more": true }
  Auth: required, serves personalized feed

POST /v1/posts
  Request:  { "content": "Hello world", "media_ids": ["img_001"], "visibility": "public" }
  Response: { "post_id": "post_789", "created_at": "..." }
  Side effect: async fanout to follower feeds (via message queue)

GET /v1/posts/{post_id}
  Response: { "post": {...}, "comments_count": 42, "like_count": 156 }
```

---

## Step 4 — Data Model (3-5 min)

### SQL vs NoSQL decision table

| Factor | Choose SQL | Choose NoSQL |
|--------|-----------|-------------|
| ACID transactions | Required (financial, orders) | Not needed |
| Schema | Stable, well-defined | Evolving, polymorphic |
| Query patterns | Complex joins, aggregations | Simple key-value, document lookups |
| Scale | Vertical (single node) | Horizontal (shard across nodes) |
| Relationships | Many foreign keys | Denormalized, embedded |
| Consistency | Strong consistency | Eventual is acceptable |
| Examples | PostgreSQL, MySQL | DynamoDB, Cassandra, MongoDB |

### When to denormalize

Denormalize when:
1. Read latency matters more than write overhead (cache invalidation is the price)
2. The data is read together 99% of the time (embedding comments inside a post document)
3. Joins become expensive at scale (pre-computed fanout for feed generation)
4. The data is immutable or append-only (event logs, time series)

Do NOT denormalize when:
1. Data updates frequently (dual writes = consistency bugs)
2. The denormalized copy grows unboundedly (embedding all comments in a post)
3. Storage is the bottleneck (rare — compute usually bottlenecks first)

### Sharding key selection

The shard key determines data placement across nodes. Bad shard keys cause hot spots.

| System | Good shard key | Why |
|--------|---------------|-----|
| URL shortener | short_code | Uniform hash distribution |
| Chat | conversation_id | All messages for a chat co-located |
| Feed | user_id (reads), post_id (writes) | Read-locality for personal feed |
| E-commerce | order_id or customer_id | Depends on query pattern |

Rules:
- Never shard on a timestamp or auto-increment ID (sequential = hot spot on one shard)
- Prefer high-cardinality keys with uniform distribution
- Co-locate related data on the same shard (joins become local)

### Replication strategies

```
Leader-Follower (Primary-Replica):
  - Writes go to leader only
  - Reads can go to any follower
  - Async replication: follower lags behind (eventual consistency)
  - Sync replication: writes block until follower confirms (strong consistency, slower)

Multi-Leader:
  - Multiple nodes accept writes
  - Conflict resolution needed (last-write-wins, CRDTs)
  - Used for multi-datacenter or offline-first apps

Leaderless (Dynamo-style):
  - Any node accepts reads/writes
  - Quorum: W + R > N for consistency
  - Tunable: W=1 fast writes, W=N strong consistency
```

---

## Step 5 — High-Level Design (5-7 min)

### The component stack (draw this as your default diagram)

```
                         ┌──────────┐
                         │  Clients  │
                         │ (Web/Mob) │
                         └─────┬────┘
                               │
                         ┌─────▼────┐
                         │   CDN     │
                         │ (CloudFront│
                         └─────┬────┘
                               │
                    ┌──────────▼──────────┐
                    │    Load Balancer     │
                    │    (ALB / NLB)       │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
        ┌─────▼─────┐  ┌──────▼──────┐  ┌─────▼─────┐
        │ App Server │  │ App Server  │  │ App Server │
        │  (stateless│  │  (stateless)│  │ (stateless)│
        └─────┬─────┘  └──────┬──────┘  └─────┬─────┘
              │                │                │
              └────────────────┼────────────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
        ┌─────▼─────┐  ┌──────▼──────┐  ┌─────▼─────┐
        │   Cache    │  │  Database   │  │  Message  │
        │  (Redis)   │  │ (Primary +  │  │  Queue    │
        │            │  │  Replicas)  │  │  (Kafka)  │
        └────────────┘  └─────────────┘  └───────────┘
```

### Data flow narrative (say this out loud)

> "A user request hits the CDN edge. If cached, it returns immediately (90%+ hit rate for
> read-heavy systems). Otherwise it goes to the load balancer, which distributes to a
> stateless app server. The server checks the cache (Redis, sub-millisecond). On cache
> miss, it queries the database (read replica for reads, primary for writes). Writes
> go through a message queue for async side effects."

### Component choices by system type

| System type | Primary DB | Cache | Queue | Special |
|-------------|-----------|-------|-------|---------|
| URL shortener | Redis (key-value) or DynamoDB | Redis for redirect | SQS for click events | Bloom filter for existence check |
| Chat | Cassandra (wide-column) | Redis for online status | Kafka for message delivery | WebSocket connection manager |
| Feed | MySQL + Redis | Redis for precomputed feeds | Kafka for fanout | Graph DB for follower relationships |
| Rate limiter | Redis (sorted sets) | Redis IS the store | None | Lua script for atomic operations |

---

## Step 6 — Deep Dive (5-8 min)

### Bottleneck brainstorming technique

> "Now let me address the top 3 bottlenecks I see in this design."

For each bottleneck, follow this template:
1. **Name the problem**: "At 100K QPS, our single database becomes the bottleneck."
2. **Propose a solution**: "We add read replicas and shard the database by user_id."
3. **State the tradeoff**: "This improves read throughput 10x but adds complexity for cross-shard queries."
4. **Mention alternatives**: "Alternative: migrate to DynamoDB for automatic sharding, but we lose SQL joins."

### Deep dive prompts (pick 2-3 per interview)

- "How does this handle 10x more traffic?"
- "What happens when the primary database goes down?"
- "How do we reduce p99 latency from 200ms to 50ms?"
- "How do we handle a sudden traffic spike (Black Friday)?"
- "How do we ensure data consistency across services?"
- "How do we handle stale data in the cache?"
- "What is the blast radius if component X fails?"

---

## Step 7 — Tradeoffs and Wrap-up (2-3 min)

### The tradeoff cheat-sheet

| Dimension | Option A | Option B | When to pick A |
|-----------|----------|----------|----------------|
| Consistency vs Availability | Strong (2PC, sync replication) | Eventual (async, quorum reads) | Financial, inventory, healthcare |
| Latency vs Throughput | Precompute/cache (low latency) | Batch process (high throughput) | User-facing APIs vs analytics |
| Monolith vs Microservices | Simple deployment, tight coupling | Independent deploy, network overhead | Small team, < 10 services needed |
| SQL vs NoSQL | Joins, ACID, schema | Horizontal scale, flexible schema | Relational data, transactions |
| Push vs Pull | Real-time delivery (WebSocket) | Client polls (simpler) | Chat, notifications vs feeds |
| Read-heavy vs Write-heavy | Cache + CDN + replicas | Write-ahead log, sequential writes | 90% read systems vs logging |

### The exact phrases to close

> "In summary, this design handles [X] QPS with [Y] latency, uses [Z] for storage,
> and trades off [A] for [B]. If I had more time, I would explore [C]."

> "The top tradeoffs are: [1] we chose eventual consistency for [reason], [2] we use
> caching which adds staleness risk, [3] our failure mode is [X] with [Y] mitigation."

---

## Component Recipes (Reusable Patterns)

### Load Balancer

Algorithms: Round Robin, Least Connections, IP Hash, Weighted Round Robin.
State is the key consideration — sticky sessions (IP hash) for stateful backends,
least connections for variable request durations. Health checks every 10s, 3 failures = mark down.

### Cache-Aside (Lazy Loading)

```
Read path:
  1. Check cache (Redis GET)
  2. Cache hit → return value
  3. Cache miss → query DB → write to cache (SET with TTL) → return

Write path:
  1. Write to DB (primary)
  2. Invalidate cache (DELETE key)
  3. Next read will repopulate cache

TTL strategy:
  - Short TTL (1-5 min) for hot, frequently-changing data
  - Long TTL (1h+) for stable data (user profiles)
  - Stale-while-revalidate for background refresh
```

### Message Queue

Use cases: async side effects, decoupling producers/consumers, buffering spikes.
Ordering guarantees: Kafka (per-partition), SQS (best-effort, FIFO optional).
Dead letter queue: messages that fail 3+ times go to DLQ for manual inspection.
Backpressure: if consumer lag exceeds threshold, shed load or scale consumers.

### CDN

Cache static assets at edge locations. Cache-Control headers control TTL.
Dynamic content: use CDN for API caching with short TTL and surrogate keys for invalidation.
Cache hit ratio target: > 90%. Below that, investigate cache key design.

### Rate Limiter

```python
import time
from collections import defaultdict

class SlidingWindowCounter:
    def __init__(self, window_seconds: int, max_requests: int):
        self.window_seconds = window_seconds
        self.max_requests = max_requests
        self.counts: dict[str, list[float]] = defaultdict(list)

    def is_allowed(self, key: str) -> bool:
        now = time.time()
        window_start = now - self.window_seconds

        # Remove expired entries
        self.counts[key] = [
            ts for ts in self.counts[key] if ts > window_start
        ]

        if len(self.counts[key]) < self.max_requests:
            self.counts[key].append(now)
            return True
        return False

    def remaining(self, key: str) -> int:
        now = time.time()
        window_start = now - self.window_seconds
        current = sum(1 for ts in self.counts[key] if ts > window_start)
        return max(0, self.max_requests - current)


# Distributed version uses Redis:
# INCR key; EXPIRE key window_seconds
# If count > max_requests, reject
# Atomic with Redis MULTI/EXEC
```

### ID Generation

```python
import time
import threading

class SnowflakeIDGenerator:
    """
    Snowflake ID: 64-bit
    [1 sign bit][41 timestamp bits][10 worker bits][12 sequence bits]
    Max 4096 IDs per millisecond per worker, 1024 workers
    """
    EPOCH = 1_609_459_200_000  # 2021-01-01 in ms
    WORKER_BITS = 10
    SEQUENCE_BITS = 12
    MAX_WORKER = (1 << WORKER_BITS) - 1  # 1023
    MAX_SEQUENCE = (1 << SEQUENCE_BITS) - 1  # 4095

    def __init__(self, worker_id: int):
        if worker_id > self.MAX_WORKER:
            raise ValueError(f"worker_id must be <= {self.MAX_WORKER}")
        self.worker_id = worker_id
        self.sequence = 0
        self.last_timestamp = -1
        self.lock = threading.Lock()

    def _current_millis(self) -> int:
        return int(time.time() * 1000)

    def generate(self) -> int:
        with self.lock:
            timestamp = self._current_millis()

            if timestamp == self.last_timestamp:
                self.sequence = (self.sequence + 1) & self.MAX_SEQUENCE
                if self.sequence == 0:
                    # Sequence exhausted, wait for next millisecond
                    while timestamp <= self.last_timestamp:
                        timestamp = self._current_millis()
            else:
                self.sequence = 0

            self.last_timestamp = timestamp

            return (
                ((timestamp - self.EPOCH) << (self.WORKER_BITS + self.SEQUENCE_BITS))
                | (self.worker_id << self.SEQUENCE_BITS)
                | self.sequence
            )
```

---

## Practice Protocol

### 6 Systems to Drill (memorize one per day for 6 days)

| Day | System | Key challenge | Key tradeoff |
|-----|--------|---------------|-------------|
| 1 | URL Shortener | ID generation, read-heavy | Bloom filter vs DB lookup |
| 2 | Chat System | Real-time delivery, ordering | WebSocket vs SSE, message queue ordering |
| 3 | News Feed | Fanout scale, personalization | Fanout-on-write vs fanout-on-read |
| 4 | Rate Limiter | Distributed counting, low latency | Redis atomic ops vs local + sync |
| 5 | Video Streaming | Adaptive bitrate, CDN, chunking | Client-side vs server-side ABR |
| 6 | Search Engine | Inverted index, ranking, freshness | Real-time indexing vs batch |

### Self-grading rubric

| Criterion | 0-5 | 6-7 | 8-9 | 10 |
|-----------|-----|-----|-----|----|
| Structure | Jumped into diagram | Most steps covered | All 7 steps, clear order | Natural flow, asks good questions |
| Estimation | Wrong order of magnitude | Right ballpark | Correct arithmetic | Includes peak, capacity, storage |
| Data model | No model or wrong DB | Reasonable tables/collections | Appropriate DB choice, indexes | Sharding, replication, tradeoffs |
| Deep dive | No bottlenecks identified | Names 1-2 bottlenecks | 2-3 bottlenecks with solutions | Tradeoffs named, alternatives given |
| Communication | Long silences, unclear | Mostly organized | Clear narratives, numbers | Invites feedback, adapts |

### 45-minute timed script

```
Minutes 0-2:   Listen to prompt, paraphrase back, ask 3 clarifying questions
Minutes 2-5:   Requirements (functional + non-functional), confirm scope
Minutes 5-8:   Capacity estimation (DAU, QPS, storage, bandwidth)
Minutes 8-11:  Data model (schema, DB choice, sharding key)
Minutes 11-14: API design (3-5 endpoints with request/response)
Minutes 14-22: High-level diagram (components, data flow, label every arrow)
Minutes 22-32: Deep dive (2-3 bottlenecks, solutions, tradeoffs)
Minutes 32-38: Scaling discussion (10x traffic, failure modes)
Minutes 38-42: Tradeoff summary + monitoring plan
Minutes 42-45: Wrap up, ask follow-up questions, "what I would do with more time"
```

---

## Common Mistakes (checklist)

1. **Jumping to design without requirements** — always confirm scope first
2. **Forgetting to estimate** — numbers prove you understand scale
3. **Designing for 1x traffic** — always discuss 10x scale
4. **Single point of failure** — every component needs redundancy
5. **No monitoring** — mention metrics, alerts, dashboards
6. **Ignoring failures** — "what happens when X goes down?" should be your last deep dive
7. **Not naming tradeoffs** — explicitly say "this gives us X but costs Y"
8. **Overcomplicating first pass** — start simple, then optimize
9. **Drawing a diagram with no labels** — label every box and every arrow
10. **Running out of time** — practice the 45-min script until you finish with 3 min buffer

---

## Summary

The 7-step framework works for every system design question. The systems change; the method
does not. Requirements, estimation, data model, API, high-level design, deep dive, tradeoffs.
Practice the exact phrases. Drill the estimation math. Memorize the component recipes.
Run the timed script 6 times before your first interview. When you sit down, you will already
know the structure — the only variable is the specific system.
