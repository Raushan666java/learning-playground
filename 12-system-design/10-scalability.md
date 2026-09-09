# Scalability Patterns

---

## Learning Objectives

- Understand the scalability ladder: vertical, horizontal, cache, queue, shard, microservices
- Configure load balancers (L4 vs L7, algorithms, health checks, connection draining)
- Implement caching strategies (TTL, invalidation, write-through, cache-aside, stampede protection)
- Scale stateless vs stateful services (externalize sessions, auto-scaling)
- Shard databases effectively (sharding keys, hot partitions, denormalization)
- Use message queues for decoupling (ordering, idempotency, backpressure)
- Implement rate limiting (token bucket, sliding window)
- Apply resilience patterns (circuit breaker, retries, timeout budgets)
- Build observability (RED/USE metrics, p99 latency, SLI/SLO)

---

## The Scalability Ladder

```
Level 1: Vertical Scaling (scale up)
  - Bigger machine (more CPU, RAM, disk)
  - Simple: no code changes
  - Limit: largest machine has finite capacity
  - Cost: exponential (doubling resources costs > 2x)

Level 2: Horizontal Scaling (scale out)
  - More machines behind a load balancer
  - Linear cost scaling
  - Requires: stateless services, session externalization
  - Handles: 90% of scaling needs

Level 3: Caching
  - Store frequently accessed data closer to client
  - Redis/Memcached for application cache
  - CDN for static assets
  - Reduces database load by 90%+

Level 4: Message Queues
  - Decouple synchronous request/response
  - Buffer burst traffic
  - Enable async processing
  - Kafka, RabbitMQ, SQS

Level 5: Database Sharding
  - Split database across multiple machines
  - Each shard handles a subset of data
  - Requires: careful sharding key selection
  - Handles: data that exceeds single machine capacity

Level 6: Microservices
  - Split monolith into independent services
  - Each service owns its data
  - Independent scaling and deployment
  - Adds operational complexity
```

---

## Load Balancing

### L4 vs L7 load balancers

```
L4 (Transport layer):
  - Operates on TCP/UDP packets
  - No inspection of HTTP content
  - Faster: simple forwarding (no parsing)
  - Use case: raw TCP, database connections, gRPC
  - Examples: AWS NLB, HAProxy (TCP mode)

L7 (Application layer):
  - Operates on HTTP requests
  - Can inspect headers, URL, cookies
  - Routing: /api/* to service-A, /static/* to service-B
  - Features: SSL termination, compression, rate limiting
  - Use case: web applications, REST APIs
  - Examples: AWS ALB, Nginx, HAProxy (HTTP mode)

Recommendation:
  - Use L7 for web applications (flexibility)
  - Use L4 for non-HTTP protocols (databases, gRPC)
  - L4 + L7 in tandem: L4 distributes across L7 instances
```

### Load balancing algorithms

```
Round Robin (RR):
  - Requests distributed sequentially: A, B, C, A, B, C...
  - Simple, works when all servers are equal
  - Problem: doesn't account for server load differences

Least Connections:
  - Route to server with fewest active connections
  - Good for: long-lived connections (WebSocket, gRPC)
  - Requires: tracking connection count per server

IP Hash:
  - hash(client_ip) % num_servers -> server
  - Same client always hits same server (sticky)
  - Good for: session affinity (if sessions not externalized)
  - Problem: uneven distribution if hash collisions

Weighted Round Robin:
  - Servers have weights based on capacity
  - Server A (weight=3) gets 3x more requests than Server B (weight=1)
  - Good for: heterogeneous server fleet

Least Response Time:
  - Route to server with lowest avg response time
  - Requires: measuring response times (adds overhead)
  - Good for: latency-sensitive applications

Random:
  - Route to random server
  - Statistically even over many requests
  - Simple, no state tracking needed
```

### Health checks and connection draining

```
Health checks:
  - Active: load balancer sends /health endpoint every 10s
  - Passive: monitor error rates from real traffic
  - Unhealthy threshold: 3 consecutive failures -> mark down
  - Healthy threshold: 2 consecutive successes -> mark up
  - Check: TCP connect (L4) or HTTP 200 response (L7)

Connection draining:
  - When server marked unhealthy, don't kill existing connections
  - Grace period (e.g., 30 seconds) for in-flight requests
  - New requests routed to healthy servers only
  - After grace period, close remaining connections

Configuration example (Nginx):
  upstream backend {
      server 10.0.0.1:8080 max_fails=3 fail_timeout=30s;
      server 10.0.0.2:8080 max_fails=3 fail_timeout=30s;
      server 10.0.0.3:8080 max_fails=3 fail_timeout=30s;
  }
```

---

## Caching

### Cache layers

```
Layer 1: Browser/Client cache
  - HTTP Cache-Control headers
  - ETags for conditional requests
  - localStorage for app data

Layer 2: CDN cache
  - Static assets (images, CSS, JS)
  - API responses with Cache-Control
  - Edge locations worldwide

Layer 3: Application cache (Redis/Memcached)
  - Database query results
  - Computed values (feed, recommendations)
  - Session data

Layer 4: Database cache
  - Query cache (MySQL)
  - Buffer pool (InnoDB)
  - Materialized views (Postgres)

Strategy: Cache at the highest layer possible
  - Cache in browser first (zero server cost)
  - Cache at CDN edge (reduces origin traffic)
  - Cache at application layer (reduces DB queries)
  - Cache at database layer (last resort)
```

### TTL and invalidation

```
TTL (Time-To-Live):
  - Set expiration on cache entries
  - Pros: simple, self-cleaning
  - Cons: stale data until TTL expires
  - Use case: data that can be slightly stale (user profile, feed)

Invalidation:
  - Explicitly remove cache entry on data change
  - Pros: always fresh data
  - Cons: complex, cache miss on invalidation
  - Use case: data that must be fresh (account balance, inventory)

Cache invalidation strategies:
  1. Write-through: write to cache AND DB simultaneously
  2. Write-behind: write to cache, async write to DB
  3. Cache-aside: read from cache, miss -> read DB -> populate cache
  4. Event-driven: DB change event invalidates cache entry
```

```python
class CacheAsidePattern:
    def __init__(self, redis_client, db_client):
        self.redis = redis_client
        self.db = db_client

    def get_user(self, user_id):
        # 1. Check cache
        cached = self.redis.get(f"user:{user_id}")
        if cached:
            return json.loads(cached)

        # 2. Cache miss: query database
        user = self.db.query(
            "SELECT * FROM users WHERE user_id = %s", user_id
        )

        # 3. Populate cache with TTL
        if user:
            self.redis.setex(
                f"user:{user_id}",
                300,  # TTL: 5 minutes
                json.dumps(user)
            )

        return user

    def update_user(self, user_id, data):
        # 1. Update database
        self.db.execute(
            "UPDATE users SET name=%s WHERE user_id=%s",
            data['name'], user_id
        )

        # 2. Invalidate cache (or update)
        self.redis.delete(f"user:{user_id}")
```

### Stampede protection (single-flight)

```
Problem: Cache expires, 1000 concurrent requests all miss cache,
all query database simultaneously (thundering herd).

Solution: Single-flight (distributed lock)

  Request 1: acquires lock, queries DB, populates cache
  Requests 2-1000: wait for lock, read from cache (populated by Request 1)

Implementation:
  def get_with_singleflight(key, fetch_fn, ttl=300):
      cached = redis.get(key)
      if cached:
          return json.loads(cached)

      lock_key = f"lock:{key}"
      if redis.set(lock_key, "1", nx=True, ex=10):  # acquire lock
          try:
              data = fetch_fn()
              redis.setex(key, ttl, json.dumps(data))
              return data
          finally:
              redis.delete(lock_key)
      else:
          # Another request is fetching, wait and retry
          time.sleep(0.1)
          return get_with_singleflight(key, fetch_fn, ttl)
```

### Redis cluster

```
Redis Cluster for scaling beyond single instance:

Sharding:
  - 16,384 hash slots distributed across master nodes
  - Each key hashed: CRC16(key) % 16384 -> slot -> node
  - Client sends command to correct node (smart client or proxy)

Replication:
  - Each master has 1+ replicas (slave nodes)
  - Async replication (data may lag on replica)
  - Failover: replica promoted to master on failure

Configuration:
  - Minimum: 3 masters (for 16384 slots coverage)
  - Each master + 1 replica = 6 nodes minimum
  - Supports linear scaling: add master to add capacity

Commands that don't work across slots:
  - MGET (use separate GET per key, or use hash tags)
  - Transactions (only within single node)
  - Lua scripts (only keys in same slot)
```

---

## Horizontal Scaling

### Stateless vs stateful services

```
Stateless:
  - No in-memory session state
  - Any instance can handle any request
  - Horizontal scaling: just add more instances
  - Examples: API servers, workers, compute nodes

Stateful:
  - Stores state in memory (sessions, caches, connections)
  - Cannot freely scale horizontally
  - Examples: WebSocket gateways, database, Redis

Externalize sessions:
  - Move session state from app server to Redis
  - Any app server can serve any request
  - Session data survives app server restarts
  - Enables stateless horizontal scaling

  Before: Client -> Server A (session in memory) -> can't use Server B
  After:  Client -> Any Server -> Redis (session externalized)
```

### Auto-scaling

```
Metrics-based auto-scaling:
  - CPU > 70% for 5 minutes: add instance
  - CPU < 30% for 10 minutes: remove instance
  - Queue depth > 1000: add worker instances
  - Custom metrics: requests/sec, error rate

Scaling policies:
  - Target tracking: maintain CPU at 50% (scale up/down to hit target)
  - Step scaling: add N instances per threshold breach
  - Predictive: use historical patterns to pre-scale

Cooldown period:
  - After scaling event, wait 3-5 minutes before next evaluation
  - Prevents rapid scale up/down oscillation

Configuration (AWS example):
  Min instances: 2
  Max instances: 100
  Target CPU: 50%
  Cooldown: 300s
```

---

## Database Scaling

### Read replicas

```
Problem: Single database handles all reads and writes
Solution: Read replicas (secondary databases that replicate from primary)

Write path: Application -> Primary DB (writes only)
Read path:  Application -> Replica DB (reads only)

Replication:
  - Asynchronous: primary writes, replica catches up (eventual consistency)
  - Synchronous: primary waits for replica confirmation (strong consistency, slower)
  - Semi-synchronous: at least one replica confirms (balanced)

Scaling reads:
  - 1 primary + 5 replicas = 6x read capacity
  - Route read queries to replicas via connection pool
  - Writes still go to primary (single writer)

Trade-offs:
  - Read replicas add replication lag (milliseconds to seconds)
  - Stale reads possible (user posts, then refreshes, doesn't see post)
  - Solution: read from primary for critical reads (e.g., after user action)
```

### Connection pool sizing

```
Formula:
  pool_size = (core_count * 2) + effective_spindle_count

For SSD (spindle_count ≈ 0):
  pool_size = core_count * 2

Example:
  - App server: 8 cores
  - Pool size: 8 * 2 = 16 connections
  - 10 app servers * 16 connections = 160 total connections to DB
  - DB max_connections = 200 (headroom for admin connections)

Why not more connections:
  - Each connection uses ~10MB memory on DB server
  - Context switching between connections costs CPU
  - More connections != more throughput beyond optimal point

Monitoring:
  - PostgreSQL: SHOW pool_status; (PgBouncer)
  - MySQL: SHOW STATUS LIKE 'Threads_connected';
  - Alert if connections > 80% of max_connections
```

### Sharding

```
Sharding: split data across multiple database instances
Each shard holds a subset of the total data.

Sharding key selection:
  - User ID: most common, users distributed across shards
  - Geographic region: data locality, reduces cross-shard queries
  - Time-based: time-series data, older data on different shards

Sharding strategies:
  1. Hash-based: shard = hash(user_id) % num_shards
     - Even distribution
     - Resharding is painful (must move data)

  2. Range-based: shard by ID ranges
     - shard_1: user_id 1-1000000
     - shard_2: user_id 1000001-2000000
     - Hot partitions if ranges are uneven

  3. Directory-based: lookup table maps key -> shard
     - Flexible resharding (update lookup table)
     - Single point of failure (directory service)
```

### Hot partitions

```
Problem: One shard receives disproportionate traffic
  - Celebrity user on shard 3: 1M reads/sec to one shard
  - Temporal hotspot: midnight, everyone posts at once

Solutions:
  1. Replicate hot shard: multiple replicas of the hot shard
  2. Split hot partition: subdivide hot shard further
  3. Cache aggressively: hot data in Redis (absorbs read traffic)
  4. Pre-aggregate: compute aggregates offline, serve from cache
  5. Virtual sharding: consistent hashing distributes hot keys across shards
```

### Denormalization

```
Problem: JOINs across sharded tables are expensive
Solution: Denormalize (duplicate data to avoid JOINs)

Example: Feed query needs user name + post content
  Normalized: JOIN posts + users (cross-shard if sharded by user_id)
  Denormalized: Store user_name IN posts table

Trade-offs:
  + Read performance (no JOIN, single query)
  + Works across shards
  - Write complexity (update both copies)
  - Storage overhead (duplicated data)
  - Consistency challenges (must update all copies)

When to denormalize:
  - Read-heavy workload (100:1 read:write ratio)
  - Cross-shard JOINs needed
  - Latency requirements < 10ms
```

---

## Message Queues

### When to introduce a queue

```
Introduce a message queue when:
1. Work is bursty: 10K requests/sec spike, normal 1K/sec
2. Processing is slow: email sending, image processing (seconds)
3. Decoupling needed: service A doesn't need to wait for service B
4. Fan-out needed: one event triggers multiple downstream services
5. Reliability needed: work must not be lost if consumer crashes

Don't use a queue when:
1. Synchronous response needed (user expects immediate result)
2. Simple request/response pattern
3. Low volume (overhead not worth it)
```

### Ordering guarantees

```
Per-partition ordering (Kafka):
  - Messages within a partition are ordered
  - Partition key: user_id, order_id, etc.
  - Same key always goes to same partition
  - Different keys may be processed out of order

Global ordering:
  - Use single partition (limits throughput)
  - Not needed for most use cases
  - Accept eventual consistency for most events

When ordering matters:
  - Order status updates: requested -> confirmed -> shipped (must be ordered)
  - User actions: like -> unlike -> like (must be ordered per user)
  - Financial transactions: must be ordered per account

Implementation:
  - Partition by entity_id (order_id, user_id)
  - Consumer processes messages for one partition sequentially
  - Multiple partitions = parallel processing for different entities
```

### Idempotent consumers

```
Problem: Consumer processes message, crashes before acknowledging.
Queue redelivers message -> consumer processes again -> duplicate side effects.

Solution: Idempotent consumers (processing same message twice has same effect)

Techniques:
  1. Deduplication table:
     - Store processed message_ids
     - Before processing: check if already processed
     - Use database unique constraint or Redis SET

  2. Natural idempotency:
     - SET operations (not increment): SET balance = 100 (idempotent)
     - INSERT ... ON CONFLICT DO NOTHING
     - UPSERT (insert or update, same result either way)

  3. Conditional updates:
     - UPDATE orders SET status='shipped' WHERE id=X AND status='confirmed'
     - Only affects rows in expected state (prevents double-update)

Python example:
  def process_payment(message):
      payment_id = message['payment_id']

      # Deduplication check
      if redis.sismember('processed_payments', payment_id):
          return  # Already processed, skip

      # Process payment
      db.execute(
          "UPDATE orders SET status='paid' WHERE order_id=%s AND status='pending'",
          message['order_id']
      )

      # Mark as processed
      redis.sadd('processed_payments', payment_id)
      redis.expire('processed_payments', 86400)
```

### Backpressure

```
Problem: Producer sends messages faster than consumer can process.
Queue grows unbounded -> memory/disk exhaustion.

Solutions:
  1. Consumer-driven: consumer pulls messages at its own pace
     - Kafka: consumer controls fetch rate (pull-based)
     - RabbitMQ: prefetch limit (consumer fetches N messages at a time)

  2. Bounded queue: set max queue size
     - When queue full: oldest messages dropped or producer blocked
     - Risk: data loss if oldest messages are important

  3. Rate limiting on producer:
     - Limit how fast producer can send
     - Throttle or reject when rate exceeded

  4. Auto-scaling consumers:
     - Monitor queue depth
     - Scale consumer instances when depth > threshold
     - Scale down when depth < threshold

Kafka backpressure:
  - Consumer controls poll() frequency
  - max.poll.records limits messages per poll
  - Consumer lag metric: how far behind consumer is
  - Alert if consumer lag > 10,000 messages
```

---

## Rate Limiting

### Token bucket algorithm

```python
import time

class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity          # max tokens
        self.refill_rate = refill_rate    # tokens per second
        self.tokens = capacity
        self.last_refill = time.time()

    def allow(self):
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(
            self.capacity,
            self.tokens + elapsed * self.refill_rate
        )
        self.last_refill = now

        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

# Usage: 100 requests per second, burst of 200
limiter = TokenBucket(capacity=200, refill_rate=100)

if limiter.allow():
    handle_request()
else:
    return 429 Too Many Requests
```

### Sliding window counter

```python
import time
from collections import defaultdict

class SlidingWindowCounter:
    def __init__(self, window_seconds, max_requests):
        self.window = window_seconds
        self.max_requests = max_requests
        self.counts = defaultdict(int)  # bucket_key -> count

    def _get_bucket_key(self, timestamp):
        return int(timestamp // self.window)

    def allow(self, user_id):
        now = time.time()
        current_bucket = self._get_bucket_key(now)
        prev_bucket = current_bucket - 1

        # Weight previous bucket based on overlap with current window
        elapsed_in_window = now % self.window
        prev_weight = 1 - (elapsed_in_window / self.window)

        prev_count = self.counts.get(f"{user_id}:{prev_bucket}", 0)
        curr_count = self.counts.get(f"{user_id}:{current_bucket}", 0)

        estimated = prev_count * prev_weight + curr_count

        if estimated < self.max_requests:
            self.counts[f"{user_id}:{current_bucket}"] += 1
            return True
        return False

# Usage: 1000 requests per hour
limiter = SlidingWindowCounter(window_seconds=3600, max_requests=1000)
```

### Distributed rate limiter (Redis)

```python
class DistributedRateLimiter:
    def __init__(self, redis_client):
        self.redis = redis_client

    def is_allowed(self, key, limit, window_seconds):
        """Sliding window using Redis sorted sets."""
        now = time.time()
        window_start = now - window_seconds

        pipe = self.redis.pipeline()
        pipe.zremrangebyscore(key, 0, window_start)  # remove old entries
        pipe.zadd(key, {str(now): now})              # add current request
        pipe.zcard(key)                               # count requests in window
        pipe.expire(key, window_seconds + 1)          # auto-cleanup
        results = pipe.execute()

        request_count = results[2]
        return request_count <= limit

# Usage:
# 100 requests per minute per user
limiter = DistributedRateLimiter(redis)

def handle_request(user_id):
    if limiter.is_allowed(f"rate:{user_id}", 100, 60):
        return process()
    else:
        return Response(status=429, headers={"Retry-After": "30"})
```

---

## Resilience Patterns

### Circuit breaker

```
States:
  CLOSED (normal): requests flow through
  OPEN (broken): requests fail immediately (no call to downstream)
  HALF-OPEN (testing): allow 1 request through to test recovery

Implementation:
  - Track failures: if failure_count > threshold (e.g., 5 in 30s)
  - Trip circuit: state = OPEN, start reset timer (e.g., 30s)
  - During OPEN: return fallback/error immediately
  - After timer expires: state = HALF-OPEN
  - Allow 1 probe request:
    - Success: state = CLOSED, reset failure count
    - Failure: state = OPEN, restart timer

Purpose:
  - Prevent cascading failures (one service down kills all)
  - Fast fail: don't wait for timeout (saves client time)
  - Give failing service time to recover
```

### Retries with exponential backoff

```python
import random
import time

def retry_with_backoff(func, max_retries=3, base_delay=1.0):
    for attempt in range(max_retries + 1):
        try:
            return func()
        except TransientError:
            if attempt == max_retries:
                raise
            # Exponential backoff with jitter
            delay = base_delay * (2 ** attempt)
            jitter = random.uniform(0, delay * 0.1)
            time.sleep(delay + jitter)

# Example: 1s, 2s, 4s delays (with jitter)
# Why jitter: prevent thundering herd (all clients retry at same time)
```

### Timeout budget

```
Problem: Service A calls B calls C.
  A timeout: 5s, B timeout: 5s, C timeout: 5s
  If C is slow: A waits 5s for B, B waits 5s for C = 10s total

Solution: Timeout budget (propagate remaining time)

  A starts with 5s budget
    -> A calls B with 5s budget
      -> B calls C with 3s budget (2s consumed by B's processing)
        -> C must respond in 3s
      -> B must respond in 5s total
    -> A must respond in 5s total

Implementation:
  def call_with_timeout(func, deadline):
      remaining = deadline - time.time()
      if remaining <= 0:
          raise TimeoutError("Budget exhausted")
      return func(timeout=remaining)

  # Usage
  deadline = time.time() + 5.0  # 5-second budget
  result = call_with_timeout(lambda: service_b.call(req), deadline)
```

---

## Observability

### RED metrics (for services)

```
R - Rate:      requests per second
E - Errors:    errors per second (or error rate %)
D - Duration:  latency distribution (p50, p95, p99)

Example dashboard:
  Rate:     10,000 req/s
  Errors:   50 errors/s (0.5% error rate)
  Duration: p50=15ms, p95=80ms, p99=200ms

Why RED:
  - Covers the three things that can go wrong with a service
  - High rate + high errors = service is failing
  - High latency = service is slow (even if error rate is low)
  - p99 matters more than average (1% of users see worst case)
```

### USE metrics (for resources)

```
U - Utilization:  % of resource in use
S - Saturation:   queue depth / waiting requests
E - Errors:       resource-level errors

Example (database server):
  Utilization: 75% CPU
  Saturation:  50 queries waiting in queue
  Errors:      2 connection refused errors

USE applies to: CPU, memory, disk, network, database connections
RED applies to: services, endpoints, APIs
```

### Why p99 matters

```
Average latency can be misleading:
  - 99% of requests: 20ms (fast)
  - 1% of requests: 5000ms (very slow)
  - Average: 0.99 * 20 + 0.01 * 5000 = 69.8ms (looks fine!)

p99 latency:
  - 1% of requests experience 5000ms (unacceptable)
  - At 1M requests/day: 10,000 users see 5-second delays

Percentiles to track:
  - p50: median (typical user experience)
  - p95: tail latency (bad but not worst)
  - p99: worst case (1 in 100 users)
  - p999: extreme tail (1 in 1000 users)

SLA targets:
  - p50 < 50ms
  - p95 < 200ms
  - p99 < 500ms
```

### SLI/SLO

```
SLI (Service Level Indicator):
  - Metric that measures service behavior
  - Examples: availability %, latency p99, error rate

SLO (Service Level Objective):
  - Target value for SLI
  - Examples: 99.9% availability, < 200ms p99 latency

SLA (Service Level Agreement):
  - Contract with users (financial penalties for missing)
  - Examples: 99.9% uptime = max 8.76 hours downtime/year

Error budget:
  - SLO = 99.9% availability
  - Error budget = 0.1% = 43 minutes/month
  - If budget consumed: freeze deployments, focus on reliability
  - If budget remaining: safe to ship risky changes

Example SLOs:
  Availability:  99.99% (52 min/year downtime)
  Latency:       p99 < 200ms
  Error rate:    < 0.1% of requests
  Durability:    99.999999999% (11 nines, for storage)
```

---

## Capacity Estimation Formulas

### Storage

```
storage_per_day = daily_events * avg_event_size
storage_per_year = storage_per_day * 365 * replication_factor

Example:
  1B events/day * 1 KB * 365 * 3 replicas = 1.095 PB/year
```

### Bandwidth

```
throughput = requests_per_second * avg_request_size
bandwidth = concurrent_users * avg_bitrate

Example (video streaming):
  10M concurrent * 5 Mbps = 50 Tbps
```

### QPS

```
QPS = DAU * requests_per_user / 86400
peak_QPS = QPS * peak_multiplier (typically 2-3x)

Example:
  100M DAU * 10 req/day = 1B/day = 11,574 QPS
  Peak: 11,574 * 3 = 34,722 QPS
```

### Database connections

```
total_connections = num_app_servers * pool_size_per_server
max_connections = total_connections * safety_factor (1.5x)

Example:
  50 app servers * 20 connections * 1.5 = 1,500 max_connections
```

### Cache sizing

```
cache_size = hot_data_percentage * total_data_size
hot_data: data accessed in last 24h (typically 20% of total)

Example:
  Total user data: 100 GB
  Hot data (20%): 20 GB
  Redis cluster: 3 nodes * 8 GB = 24 GB (enough)
```

---

## Common Mistakes

```
1. Premature optimization: sharding before read replicas
   -> Read replicas handle 10x read traffic with zero code changes
   -> Shard only when data exceeds single machine capacity

2. No circuit breaker: cascading failures
   -> One slow service kills all dependent services
   -> Implement circuit breaker at every service boundary

3. Cache stampede: thundering herd on cache expiry
   -> Use single-flight pattern (distributed lock)
   -> Or: stagger TTLs (add jitter: TTL = base + random(0, 60s))

4. Wrong sharding key: hot partition
   -> Sharding by timestamp: all new data hits one shard
   -> Shard by user_id or order_id (even distribution)

5. Synchronous processing in request path
   -> Sending email, processing image, generating PDF in request
   -> Move to async queue, return 202 Accepted immediately

6. No rate limiting: DoS vulnerability
   -> Unbounded requests exhaust server resources
   -> Implement rate limiting at API gateway (first line of defense)

7. Ignoring p99 latency
   -> Average looks fine, but 1% of users see terrible experience
   -> Always track p95, p99, p999 percentiles

8. Over-reliance on caching
   -> Cache miss storm when cache restarts
   -> Always have a fallback path (cache-aside with DB fallback)
```

---

## Interview Questions and Answers

### Q1: What is the difference between horizontal and vertical scaling?

```
Answer:
Vertical (scale up): Bigger machine (more CPU/RAM)
  + Simple (no code changes)
  + No distributed system complexity
  - Limited by largest machine available
  - Cost grows exponentially

Horizontal (scale out): More machines
  + Linear cost scaling
  + No single point of failure
  + Theoretically unlimited
  - Requires stateless services
  - Adds operational complexity (load balancing, deployment)
  - Network overhead between nodes
```

### Q2: When would you use a message queue?

```
Answer:
Use a message queue when:
1. Processing is slow (email, image processing) - async offload
2. Traffic is bursty (10x spikes) - queue absorbs bursts
3. Services need decoupling (A doesn't need to wait for B)
4. Fan-out needed (one event triggers multiple consumers)
5. Reliability needed (work survives consumer crashes)

Don't use when:
- Synchronous response needed (user expects immediate result)
- Simple, low-volume patterns (overhead not worth it)
```

### Q3: How do you prevent cache stampede?

```
Answer:
Cache stampede: cache expires, 1000 requests all miss and hit DB.

Solutions:
1. Single-flight: distributed lock ensures only 1 request queries DB
   - Others wait and read from populated cache
2. Staggered TTL: add jitter (TTL = 300 + random(0, 60))
   - Different keys expire at different times
3. Background refresh: refresh cache before it expires
   - If TTL=300s, refresh at 270s in background
   - Cache never actually expires
4. Lease-based: cache returns a "lease token" on miss
   - Only lease holder queries DB, others wait
```

### Q4: Explain consistent hashing and why it matters

```
Answer:
Problem with simple hashing (hash(key) % N):
  - Adding/removing a server changes N
  - Almost all keys remap to different servers
  - Cache invalidation disaster

Consistent hashing:
  - Hash both servers AND keys onto a ring (0 to 2^32)
  - Key maps to next server clockwise on ring
  - Adding server: only keys between new server and previous need to move
  - Removing server: only keys on that server need to move

Virtual nodes:
  - Each server has multiple positions on the ring
  - Improves distribution (reduces hot spots)
  - Allows heterogeneous capacity (more vnodes for bigger servers)

Used by: DynamoDB, Cassandra, Redis Cluster (similar concept)
```

### Q5: How do you design a rate limiter at scale?

```
Answer:
- Token bucket algorithm: allows burst up to capacity, refills at steady rate
- Redis implementation: atomic operations (MULTI/EXEC or Lua script)
- Distributed: Redis cluster with rate limit key per user
- Key structure: rate:{user_id}:{window} -> counter
- Sliding window: sorted set with timestamp as score
  - ZREMRANGEBYSCORE to remove old entries
  - ZCARD to count current window requests

Considerations:
- Race condition: multiple requests arrive simultaneously
  -> Use Redis WATCH/MULTI or Lua script for atomicity
- Clock skew: use server time, not client time
- Response headers: X-RateLimit-Limit, X-RateLimit-Remaining, Retry-After
```

### Q6: When should you use L4 vs L7 load balancing?

```
Answer:
L4 (TCP level):
  - No HTTP inspection needed
  - Maximum throughput (no parsing overhead)
  - Use for: databases, gRPC, custom TCP protocols
  - Example: AWS NLB

L7 (HTTP level):
  - URL-based routing (/api/* to service A)
  - Header inspection (auth tokens, content type)
  - SSL termination (decrypt once, distribute plain)
  - Use for: web apps, REST APIs, microservices
  - Example: AWS ALB, Nginx

Common pattern: L4 in front of L7
  - L4 distributes across L7 instances
  - L7 does intelligent routing to backends
```

### Q7: How do you handle database sharding hot partitions?

```
Answer:
Hot partition: one shard receives disproportionate traffic.

Solutions (in order of preference):
1. Cache hot data in Redis (absorbs 99% of reads)
2. Replicate hot shard (read replicas of the hot shard)
3. Split hot partition further (sub-shard the hot shard)
4. Pre-aggregate: compute popular data offline, serve from cache
5. Virtual sharding: consistent hashing spreads hot keys across shards

Example: Celebrity profile (1M followers, 10K reads/sec)
  -> Cache celebrity profile in Redis (TTL 60s)
  -> 10K reads/sec becomes 10K Redis reads/sec (Redis handles this easily)
  -> Database only sees 167 reads/sec (10K / 60s TTL)
```

### Q8: What is the difference between SLI, SLO, and SLA?

```
Answer:
SLI (Service Level Indicator):
  - Metric: availability %, latency p99, error rate
  - "We measured 99.95% availability last month"

SLO (Service Level Objective):
  - Target: "We aim for 99.99% availability"
  - Internal commitment
  - Error budget = 1 - SLO = 0.01% = 4.3 min/month

SLA (Service Level Agreement):
  - Contract with customer: "99.9% uptime or we refund 10% of fee"
  - External commitment with financial consequences
  - Stricter than SLO (SLO is internal target)

Relationship: SLI measures, SLO targets, SLA guarantees
```

### Q9: How do you implement idempotent consumers?

```
Answer:
Problem: Consumer processes message, crashes before ACK, message redelivered.

Solutions:
1. Deduplication table:
   - Store processed message_ids in Redis SET
   - Before processing: SISMEMBER check
   - If exists: skip (idempotent return)
   - If not: process and SADD

2. Database constraint:
   - INSERT ... ON CONFLICT DO NOTHING
   - UNIQUE constraint prevents duplicate inserts

3. Conditional update:
   - UPDATE orders SET status='paid' WHERE id=X AND status='pending'
   - Only affects rows in expected state
   - Rows already 'paid' are not affected

4. Natural idempotency:
   - SET operations: SET balance = 100 (idempotent, not increment)
   - UPSERT: insert or update, same result
```

### Q10: Why does p99 latency matter more than average?

```
Answer:
Average is misleading:
  - 99% of requests: 20ms
  - 1% of requests: 5000ms
  - Average: 0.99 * 20 + 0.01 * 5000 = 69.8ms (looks fine!)

p99 shows the worst-case experience:
  - 1 in 100 users sees 5 seconds
  - At 1M requests/day: 10,000 users affected
  - At scale: 10K unhappy users/day = bad reviews, churn

Percentiles to track:
  - p50: median experience (50% of users)
  - p95: bad but not worst (5% of users)
  - p99: worst case (1% of users)
  - p999: extreme (0.1% of users, often outliers)

At scale, even 0.1% means thousands of users seeing bad performance.
```

---

## Exercises

```
1. Design a rate limiter:
   - 1000 requests/hour per user
   - Implement token bucket in Python
   - Test with simulated traffic (100 users, varying rates)

2. Implement circuit breaker:
   - CLOSED/OPEN/HALF-OPEN states
   - Failure threshold: 5 failures in 30 seconds
   - Reset timeout: 30 seconds
   - Test with a flaky downstream service

3. Calculate database connection pool size:
   - 20 app servers, 8 cores each
   - PostgreSQL database
   - Determine optimal pool size per server
   - Calculate total connections to database

4. Design sharding for a user table:
   - 1 billion users
   - Choose sharding key and strategy
   - Handle hot partition (celebrity user)
   - Plan resharding strategy

5. Implement Redis-based distributed cache:
   - Cache-aside pattern with TTL
   - Stampede protection (single-flight)
   - Measure cache hit rate under varying load
```

---

## Summary

```
Scalability is built layer by layer:
1. Start vertical (bigger machine, simplest)
2. Add horizontal scaling (more machines, load balancer)
3. Introduce caching (Redis, CDN, browser cache)
4. Add message queues (async processing, decoupling)
5. Shard database (when data exceeds single machine)
6. Decompose to microservices (when team/org needs independence)

Key patterns:
- Load balancing: L7 for HTTP, L4 for TCP, health checks, connection draining
- Caching: TTL, cache-aside, stampede protection, Redis cluster
- Statelessness: externalize sessions to Redis, auto-scale freely
- Database scaling: read replicas first, shard only when necessary
- Message queues: idempotent consumers, ordering via partition key, backpressure
- Rate limiting: token bucket (burst-friendly), sliding window (accurate)
- Resilience: circuit breaker, exponential backoff, timeout budgets
- Observability: RED for services, USE for resources, p99 over average

The #1 mistake: over-engineering scalability before understanding actual bottlenecks.
Measure first (RED/USE), then scale what's actually slow.
```

---

## Next

Continue to `13-mlops/` to learn about Machine Learning Operations,
including model training pipelines, deployment strategies, monitoring,
and the ML lifecycle.
