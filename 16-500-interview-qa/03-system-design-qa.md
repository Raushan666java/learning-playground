# System Design Interview Q&A (50 Questions)

---

## LLD & OOP (8 Questions)

### Q1: What are SOLID principles?
**Answer:**
- Single Responsibility: A class should have only one reason to change
- Open/Closed: Open for extension, closed for modification
- Liskov Substitution: Subtypes must be substitutable for their base types
- Interface Segregation: Many specific interfaces are better than one general-purpose interface
- Dependency Inversion: Depend on abstractions, not concretions

### Q2: Explain the Factory design pattern with a real use case.
**Answer:**
- Factory method defines an interface for creating objects but lets subclasses decide which class to instantiate
- Use case: Notification system where NotificationFactory creates EmailNotification, SMSNotification, or PushNotification based on user preference
- Benefits: Decouples object creation from usage, follows open-closed principle
- Drawback: Can lead to many subclasses if the product hierarchy grows large

### Q3: When would you use Singleton over a static class?
**Answer:**
- Singleton: Lazy initialization, can implement interfaces, can be subclassed, instance-level state
- Static class: Eager loading, no instance state, no interface implementation
- Use Singleton when you need a single shared resource with lazy init (database connection pool, config manager, logger)
- Singleton can be tested with mocks; static classes cannot easily be mocked
- Prefer dependency injection over Singleton in modern codebases

### Q4: Explain Observer pattern and where it is used.
**Answer:**
- Observer defines a one-to-many dependency so that when one object changes state, all dependents are notified automatically
- Subject maintains a list of observers, provides attach/detach/notify methods
- Use cases: Event systems, GUI event handling, message broker subscriptions, reactive streams, stock price notifications
- Loose coupling between subject and observers
- Risk of memory leaks if observers are not properly detached

### Q5: What is Strategy pattern and when do you choose it over inheritance?
**Answer:**
- Strategy defines a family of algorithms, encapsulates each one, and makes them interchangeable
- Choose Strategy over inheritance when algorithms change frequently, when you need runtime behavior switching, or when you want to avoid class explosion
- Example: Payment processing where CreditCardStrategy, PayPalStrategy, and CryptoStrategy are interchangeable at runtime
- Eliminates conditional statements for algorithm selection
- Each strategy is independently testable

### Q6: What is Dependency Injection and why is it important?
**Answer:**
- DI is a technique where an object receives its dependencies from external sources rather than creating them itself
- Types: Constructor injection (most common), setter injection, interface injection
- Benefits: Loose coupling, easier testing with mocks, better separation of concerns, flexibility to swap implementations
- Without DI: classes are tightly coupled to their dependencies, hard to test, hard to change
- Most frameworks provide DI containers (Spring, .NET Core, NestJS)

### Q7: What is the difference between Composition and Inheritance?
**Answer:**
- Inheritance models "is-a" relationship: Car is a Vehicle
- Composition models "has-a" relationship: Car has an Engine
- Composition is preferred because it is more flexible, avoids tight coupling, and supports runtime behavior change
- Inheritance creates strong coupling between parent and child classes
- "Favor composition over inheritance" is a core OOP best practice
- Composition allows changing behavior at runtime by swapping components

### Q8: Explain the difference between Abstract Factory and Factory Method.
**Answer:**
- Factory Method: Creates a single product via subclassing. One method returns one type
- Abstract Factory: Creates families of related products. Multiple methods each return a different product type
- Use Abstract Factory when a system must be independent of how its objects are created (e.g., UI toolkit supporting Windows and macOS themes)
- Factory Method is simpler; use it when you only need to create one product
- Abstract Factory often uses Factory Methods internally

---

## HLD Basics (10 Questions)

### Q9: What is horizontal vs vertical scaling?
**Answer:**
- Vertical (scale-up): Add more CPU/RAM to a single machine. Simple but has a hardware ceiling
- Horizontal (scale-out): Add more machines. Requires distributed system design but scales almost indefinitely
- Vertical is simpler to implement (no code changes needed), horizontal requires load balancing and stateless design
- Most modern systems use horizontal scaling with stateless services behind a load balancer
- Cloud auto-scaling is fundamentally horizontal scaling

### Q10: Explain different load balancing algorithms.
**Answer:**
- Round Robin: Distributes requests sequentially. Simple but ignores server load
- Least Connections: Sends request to server with fewest active connections. Better for uneven workloads
- IP Hash: Routes based on client IP for session affinity. Risk of hotspots
- Weighted Round Robin: Assigns weights based on server capacity
- Least Response Time: Routes to server with lowest latency
- L4 load balancer works at transport layer (TCP/UDP), L7 at application layer (HTTP)
- Examples: NGINX, HAProxy, AWS ALB/NLB

### Q11: What is caching and what are the common caching strategies?
**Answer:**
- Caching stores frequently accessed data closer to the consumer to reduce latency and database load
- Cache-Aside: Application checks cache first, falls back to DB, then populates cache. Most common
- Read-Through: Cache layer fetches from DB automatically on miss
- Write-Through: Writes go to cache and DB simultaneously. Data is always consistent
- Write-Behind (Write-Back): Writes go to cache first, async flush to DB. Better write performance but risk of data loss
- Cache invalidation strategies: TTL, event-based, versioned keys
- Common tools: Redis, Memcached

### Q12: What is a CDN and when should you use one?
**Answer:**
- Content Delivery Network caches static assets at edge locations geographically close to users
- Use CDN for: static files (images, CSS, JS), video streaming, software downloads, API acceleration
- Push CDN: You upload content to CDN. Good for infrequent updates
- Pull CDN: CDN pulls from origin on first request, then caches. Good for frequent updates
- Benefits: Reduced latency, reduced origin load, DDoS protection
- Examples: CloudFront, Cloudflare, Akamai, Fastly

### Q13: Explain database sharding and its strategies.
**Answer:**
- Sharding horizontally splits data across multiple database instances to distribute load
- Hash-based: Shard key hashed to determine placement. Even distribution but rehashing is expensive
- Range-based: Data divided by range (e.g., date). Simple but can create hotspots
- Directory-based: Lookup table maps keys to shards. Flexible but adds a single point of failure
- Challenges: Cross-shard queries, rebalancing, distributed transactions, unique ID generation
- Alternatives to sharding: Read replicas, vertical partitioning, caching

### Q14: What is the CAP theorem?
**Answer:**
- In a distributed system, you can only guarantee two of three: Consistency, Availability, Partition Tolerance
- Partition Tolerance is mandatory in distributed systems (network failures happen)
- CP systems: Consistent but may reject requests during partition (e.g., HBase, MongoDB with majority write)
- AP systems: Available but may return stale data (e.g., Cassandra, DynamoDB)
- CA systems: Only possible in single-node setups
- In practice, most systems choose AP with eventual consistency

### Q15: What is the difference between strong, eventual, and causal consistency?
**Answer:**
- Strong consistency: Every read returns the most recent write. Requires synchronization overhead
- Eventual consistency: Given enough time without new updates, all replicas converge to the same value
- Causal consistency: Operations that are causally related are seen in order by all nodes. Concurrent operations may be seen in different orders
- Strong: Banking transactions, booking systems
- Eventual: Social media feeds, DNS propagation
- Causal: Collaborative editing, wikis

### Q16: What is consistent hashing and why is it used?
**Answer:**
- Consistent hashing maps both servers and keys to a ring (0 to 2^32). A key is assigned to the next server clockwise
- When a server is added or removed, only nearby keys are redistributed (not all keys)
- Reduces redistribution cost from O(n) to O(n/k) where k is number of servers
- Virtual nodes are used to ensure even distribution across servers
- Used in: distributed caches (Redis Cluster), load balancers, distributed databases

### Q17: What is rate limiting and what algorithms are used?
**Answer:**
- Rate limiting controls the number of requests a client can make in a given time window
- Token Bucket: Tokens added at fixed rate, each request consumes one. Allows bursts up to bucket size
- Fixed Window: Counts requests in fixed time windows. Simple but has boundary burst problem
- Sliding Window Log: Stores timestamp of each request, counts within sliding window. Accurate but memory-heavy
- Sliding Window Counter: Combines current and previous window counts. Good balance of accuracy and efficiency
- Implement at API gateway (Kong, NGINX) or application level with Redis

### Q18: What is the difference between synchronous and asynchronous communication?
**Answer:**
- Synchronous: Caller blocks until response received. Simple but creates tight coupling and cascading failures
- Asynchronous: Caller sends message and continues. Decoupled, resilient, better for variable load
- Use synchronous for: real-time queries, health checks, operations requiring immediate confirmation
- Use asynchronous for: notifications, email sending, data processing pipelines, cross-service communication
- Asynchronous requires: message brokers (Kafka, RabbitMQ), idempotency handling, eventual consistency

---

## Databases (8 Questions)

### Q19: When would you choose SQL over NoSQL and vice versa?
**Answer:**
- SQL: Structured data, complex queries with JOINs, ACID transactions, well-defined schema
- NoSQL: Flexible schema, high write throughput, horizontal scaling, hierarchical or graph data
- Document DB (MongoDB): JSON-like documents, good for content management, user profiles
- Key-Value (Redis, DynamoDB): Simple lookups, caching, session storage
- Column-Family (Cassandra): Time-series data, write-heavy workloads, wide columns
- Graph (Neo4j): Relationship-heavy data, social networks, recommendation engines
- Choose SQL for consistency-critical systems, NoSQL for scale-critical systems

### Q20: How does database indexing work and when should you add an index?
**Answer:**
- Index is a data structure (usually B-tree) that speeds up data retrieval at the cost of write performance and storage
- Add index on: columns used in WHERE clauses, JOIN columns, ORDER BY columns, columns with high cardinality
- Do not index: small tables, columns with few unique values, columns that are frequently updated
- Composite index: Index on multiple columns. Order matters (leftmost prefix rule)
- Covering index: Index includes all columns needed for a query, avoiding table lookup
- Over-indexing slows down writes and increases storage costs

### Q21: What is the difference between row-oriented and column-oriented storage?
**Answer:**
- Row-oriented: Stores entire rows together. Good for OLTP (reads/writes individual records)
- Column-oriented: Stores columns together. Good for OLAP (analytical queries on subsets of columns)
- Column storage achieves much better compression because values in a column are similar
- Column stores are faster for aggregate queries (SUM, AVG, COUNT) over large datasets
- Row stores are better for transactional workloads with many columns per query
- Examples: PostgreSQL (row) vs ClickHouse, Redshift (column)

### Q22: Explain database replication strategies.
**Answer:**
- Single-leader (primary-replica): Writes go to leader, reads from replicas. Most common
- Multi-leader: Multiple nodes accept writes, sync between them. Complex conflict resolution needed
- Leaderless (Dynamo-style): Any node accepts reads/writes, uses quorum for consistency
- Synchronous replication: Leader waits for replica confirmation. Strong consistency but higher latency
- Asynchronous replication: Leader does not wait. Lower latency but risk of data loss on failover
- Semi-synchronous: At least one replica confirms. Balance of consistency and performance

### Q23: What is database connection pooling and why is it needed?
**Answer:**
- Creating a database connection is expensive (TCP handshake, authentication, memory allocation)
- Connection pool maintains a set of open connections that are reused across requests
- Benefits: Reduced connection overhead, controlled concurrency, protection against connection exhaustion
- Key parameters: min connections, max connections, connection timeout, idle timeout
- Without pooling, each request creates and destroys a connection, leading to high latency and potential connection limit issues
- Libraries: HikariCP (Java), pgBouncer (PostgreSQL), SQLAlchemy pool (Python)

### Q24: What is the N+1 query problem and how do you solve it?
**Answer:**
- N+1 problem: 1 query to fetch parent records, then N queries to fetch related children (one per parent)
- Example: Fetch 100 orders (1 query), then fetch items for each order (100 queries) = 101 queries total
- Solutions: Eager loading (JOIN in single query), batch loading (IN clause), DataLoader pattern (batch + cache per request)
- ORMs like SQLAlchemy and Hibernate provide eager loading and joined/batch loading options
- In GraphQL, use DataLoader to batch and deduplicate within a single request

### Q25: What are ACID properties?
**Answer:**
- Atomicity: Transaction is all-or-nothing. Partial failures are rolled back
- Consistency: Transaction brings database from one valid state to another. Constraints are enforced
- Isolation: Concurrent transactions do not interfere with each other
- Durability: Committed data survives crashes (written to persistent storage)
- Isolation levels: Read Uncommitted, Read Committed, Repeatable Read, Serializable
- Higher isolation prevents more anomalies but reduces concurrency and throughput

### Q26: What is the difference between vertical and horizontal partitioning?
**Answer:**
- Vertical partitioning: Splits a table by columns into separate tables (e.g., user profile vs user settings). Reduces row width
- Horizontal partitioning (sharding): Splits rows across multiple tables/databases by a key. Distributes load
- Vertical: Good when a table has many columns and queries only use a subset. Reduces I/O
- Horizontal: Good when a table has too many rows for one database. Enables parallel queries
- Both can be combined. Vertical reduces per-row size, horizontal distributes across machines

---

## Messaging & Async (6 Questions)

### Q27: What is the difference between message queues and pub-sub?
**Answer:**
- Queue (point-to-point): One consumer receives each message. Good for work distribution and task processing
- Pub-Sub (broadcast): Every subscriber receives every message. Good for event notification and fan-out
- Queue ensures load balancing: messages are distributed among consumers
- Pub-Sub does not load balance: each subscriber independently processes all messages
- Pub-Sub can have multiple topics with subscribers per topic
- Some systems (Kafka) combine both: topics with consumer groups (partitioned queue semantics per topic)

### Q28: Compare Kafka and RabbitMQ.
**Answer:**
- Kafka: Distributed commit log, high throughput, message retention, replay capability. Consumer pulls messages
- RabbitMQ: Traditional message broker, supports complex routing, message acknowledgment and deletion. Broker pushes messages
- Kafka: Better for event streaming, log aggregation, event sourcing, high-throughput pipelines
- RabbitMQ: Better for task queues, RPC, complex routing patterns, low-latency message delivery
- Kafka retains messages for configurable duration regardless of consumption. RabbitMQ deletes after acknowledgment
- Kafka scales via partitions. RabbitMQ scales via clustering and shovels

### Q29: What is idempotency and why is it critical in distributed systems?
**Answer:**
- Idempotent operation produces the same result regardless of how many times it is executed
- Critical because: network retries, at-least-once delivery, and message duplicates are inevitable
- Implementation: Store idempotency key (e.g., request ID) and return cached result for duplicate requests
- Examples: Payment processing (use transaction ID), order creation (use client-generated UUID)
- GET, PUT, DELETE are naturally idempotent. POST is not idempotent by default
- Database level: Use unique constraints. API level: Use idempotency keys in header

### Q30: What is message queue dead letter queue (DLQ)?
**Answer:**
- DLQ is a queue where messages are sent when they cannot be processed (after max retries, malformed, expired)
- Prevents poison messages from blocking the main queue
- Operators can inspect, debug, and replay messages from DLQ after fixing the issue
- Every production queue system should have DLQ configured
- Monitor DLQ depth as a system health indicator
- Tools: SQS DLQ, RabbitMQ dead-letter exchange, Kafka with error topics

### Q31: Explain fan-out and fan-in patterns.
**Answer:**
- Fan-out: One message is sent to multiple consumers or queues. Used for broadcasting events to multiple services
- Fan-in: Multiple messages or results are collected and aggregated into one response. Used for aggregation
- Fan-out example: Order placed event triggers inventory update, payment processing, notification, and analytics
- Fan-in example: MapReduce where multiple mappers output is collected by reducers
- Fan-out in HTTP: API Gateway forwards request to multiple microservices in parallel
- Fan-in in async: Collect results from multiple async tasks using async/await or promise.all

### Q32: What is event sourcing?
**Answer:**
- Instead of storing current state, store the full sequence of events that led to current state
- Current state is derived by replaying events from the beginning (or from a snapshot)
- Benefits: Full audit trail, ability to time-travel to any past state, easy debugging, event-driven architecture enabler
- Drawbacks: Complexity, event schema evolution is hard, replay time grows without snapshots
- CQRS often pairs with event sourcing: write side produces events, read side maintains optimized projections
- Use when audit trail is critical (financial, healthcare, legal systems)

---

## API Design (6 Questions)

### Q33: When would you choose REST over GraphQL?
**Answer:**
- REST: Simple CRUD, caching is important, multiple teams own different endpoints, HTTP semantics matter
- GraphQL: Flexible queries, mobile apps need specific data shapes, nested/related data, reducing over-fetching
- REST is easier to cache (HTTP caching), simpler to monitor, and more widely supported
- GraphQL solves over-fetching and under-fetching, reduces number of network requests
- GraphQL drawbacks: Complexity, N+1 queries, harder to rate limit, cache invalidation is complex
- Use GraphQL for complex frontend-driven APIs, REST for backend-driven or simple APIs

### Q34: What are the best practices for API versioning?
**Answer:**
- URI versioning: /api/v1/users. Simple and explicit. Most common
- Header versioning: Accept: application/vnd.api.v1+json. Clean URIs but harder to test in browser
- Query parameter: /api/users?version=1. Simple but clutters URL
- Best practice: Version at URI level for major changes, use additive changes (new fields) for minor changes
- Never remove or rename fields, only deprecate them. Add new fields instead
- Communicate deprecation timeline clearly with sunset headers

### Q35: How do you design an idempotent API?
**Answer:**
- Client generates a unique idempotency key (UUID) and sends it in the request header
- Server stores key with result in a database or cache with TTL
- On first request: process normally, store result with key
- On duplicate request: return stored result without reprocessing
- Protects against: network retries, client bugs, at-least-once delivery guarantees
- Time window: Keys expire after a configurable period (e.g., 24 hours)
- Use for non-idempotent operations: POST endpoints, payment processing, order creation

### Q36: What are the different pagination strategies for APIs?
**Answer:**
- Offset-based: ?page=3&limit=20. Simple, supports random page access. Bad for large datasets and concurrent inserts
- Cursor-based: ?cursor=abc123&limit=20. Uses a opaque token pointing to a position. Consistent under concurrent writes
- Keyset-based: ?id>1000&limit=20. Uses the last seen value. Requires a sortable, unique column
- Cursor-based is recommended for most APIs. Offset-based for admin dashboards with random page access
- Always return a hasMore flag or next cursor so client knows when to stop
- Consider adding total count separately (can be expensive, make it optional)

### Q37: How would you handle file uploads in a REST API?
**Answer:**
- Small files (<5MB): Send as multipart/form-data directly to the API server
- Large files: Use pre-signed URLs. API returns a pre-signed upload URL (S3, GCS), client uploads directly to storage
- Pre-signed URL flow: Client requests upload URL, uploads to cloud storage, notifies API of completion
- Benefits of pre-signed: Reduces server load, supports large files, resumable uploads with multipart
- Always validate file type, size, and content on the server or via pre-signed policy
- Return a file reference/ID from the API, not the file content itself

### Q38: How do you handle errors in REST APIs?
**Answer:**
- Use standard HTTP status codes: 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Unprocessable, 429 Too Many Requests, 500 Internal Server Error
- Response body should include: error code, human-readable message, and field-level errors if applicable
- Consistent error format: { "error": { "code": "VALIDATION_ERROR", "message": "...", "details": [...] } }
- Never expose internal errors, stack traces, or database details to clients
- Log server errors with full context for debugging
- 429 responses should include Retry-After header

---

## Microservices (6 Questions)

### Q39: What are the advantages and disadvantages of microservices over monolith?
**Answer:**
- Advantages: Independent deployment, technology flexibility, fault isolation, team autonomy, fine-grained scaling
- Disadvantages: Network latency between services, distributed transactions complexity, operational overhead, debugging difficulty, data consistency challenges
- Start with monolith, extract microservices when you have clear domain boundaries and team scale
- Microservices require: service discovery, API gateway, distributed tracing, centralized logging, container orchestration
- Monolith is simpler to develop, test, and deploy for small teams and early-stage products

### Q40: What is service discovery and why is it needed?
**Answer:**
- In microservices, instances scale up and down. Hardcoded addresses break. Service discovery resolves this
- Client-side discovery: Client queries a service registry (Consul, Eureka) and load balances among instances
- Server-side discovery: Load balancer queries the registry and routes the request. Client just hits the load balancer
- DNS-based: Use DNS SRV records or Kubernetes services for discovery
- Health checking: Registry removes unhealthy instances from the pool
- Without discovery: Manual configuration, no auto-scaling support, no fault tolerance

### Q41: What is the circuit breaker pattern?
**Answer:**
- Prevents a service from repeatedly calling a failing downstream service (stops cascading failures)
- Three states: Closed (requests pass through), Open (requests immediately fail/fast-fail), Half-Open (limited requests to test recovery)
- Closed: All requests go through. Failures are counted
- Open: After failure threshold, circuit opens. Requests fail immediately without calling downstream
- Half-Open: After timeout, a few requests pass through to test if the service recovered
- Libraries: Hystrix (deprecated), Resilience4j (Java), Polly (.NET), opossum (Node.js)

### Q42: What is distributed tracing and why do you need it?
**Answer:**
- Traces a request across multiple services to understand the end-to-end flow and identify bottlenecks
- Every request gets a trace ID. Each service hop creates a span with timing and metadata
- Components: Trace ID (propagated across all services), Span ID (individual service call), timestamps, status
- Tools: Jaeger, Zipkin, AWS X-Ray, OpenTelemetry (standard)
- Helps with: debugging latency issues, understanding service dependencies, finding error sources
- Without tracing: Debugging in microservices is nearly impossible (you would need to correlate logs manually)

### Q43: What is the Saga pattern for distributed transactions?
**Answer:**
- Saga manages distributed transactions by breaking them into a sequence of local transactions with compensating actions
- If any step fails, compensating transactions undo previous steps in reverse order
- Choreography: Each service listens for events and decides what to do. Simple but hard to track flow
- Orchestration: A central orchestrator coordinates the saga steps. Easier to understand but adds a single point of coordination
- Example: Order saga: reserve inventory, charge payment, ship order. If shipping fails, refund payment and release inventory
- Each step must be idempotent. Compensating actions must be reliable

### Q44: What is the API Gateway pattern?
**Answer:**
- Single entry point for all client requests that routes to appropriate microservices
- Responsibilities: request routing, authentication, rate limiting, response aggregation, protocol translation
- Benefits: Client talks to one endpoint, cross-cutting concerns handled centrally, microservice internals are hidden
- Aggregation: Gateway combines responses from multiple services into one (reduces client round trips)
- Drawback: Can become a bottleneck, single point of failure, and may need its own scaling
- Examples: Kong, AWS API Gateway, NGINX, Envoy, Zuul

### Q45: How do you handle data management in microservices?
**Answer:**
- Database per service: Each microservice owns its data store. No direct database access between services
- Communication between services for data: Use APIs or events (not shared databases)
- CQRS: Separate read and write models. Write model optimizes for writes, read model for queries
- Event sourcing: Store events instead of state. Other services consume events to build their own views
- Data duplication is expected: Each service maintains a local copy of data it needs (denormalization)
- Challenges: Keeping data consistent across services, querying across services (use API composition or data mesh)

---

## Classic Designs (6 Questions)

### Q46: Design a URL shortener (like bit.ly).
**Answer:**
- Requirements: Shorten URLs, redirect short URLs to original, analytics (click count), high read:write ratio (100:1)
- Capacity: 100M URLs/day write = ~1200 writes/sec. 10B redirects/day read = ~115K reads/sec
- Components: API server, database (NoSQL like DynamoDB), cache (Redis for hot URLs), analytics pipeline
- Short URL generation: Base62 encode auto-increment ID, or MD5 hash of original URL and take first 7 chars
- Storage: Store mapping (short_code -> long_url) in database. Cache hot URLs in Redis
- Tradeoffs: Pre-generated ID pool vs real-time generation, base62 vs hash collision handling
- Redirect: 301 (permanent, browser caches) vs 302 (temporary, allows analytics)

### Q47: Design a chat application (like WhatsApp).
**Answer:**
- Requirements: 1-on-1 and group messaging, message delivery status (sent/delivered/read), offline message storage
- Capacity: 1B messages/day = ~12K messages/sec. 50M daily active users
- Components: Chat servers, WebSocket connections for real-time, message queue (Kafka), databases, push notification service
- WebSocket for real-time bidirectional communication. Long polling as fallback
- Message flow: Sender -> Chat Server -> Message Queue -> Recipient Chat Server -> Recipient via WebSocket
- Storage: Messages in Cassandra (write-heavy, time-ordered), user profiles in PostgreSQL
- Group chat: Fan-out on write (replicate message to each member's inbox) or fan-out on read (query all groups on read)

### Q48: Design a news feed system (like Twitter/Facebook feed).
**Answer:**
- Requirements: Post updates, follow users, see personalized feed, high read throughput
- Capacity: 300M users, 500M posts/day, 2B feed requests/day
- Two key operations: Fan-out (post creation) and feed generation (timeline request)
- Fan-out on write: When user posts, push to all followers' feed caches. Fast reads, slow writes for celebrities
- Fan-out on read: When user opens feed, query all followings and merge by timestamp. Fast writes, slow reads
- Hybrid approach: Pre-compute feeds for normal users, compute on-the-fly for celebrity followers
- Storage: Post storage (MySQL/PostgreSQL), social graph (graph DB), feed cache (Redis sorted sets)

### Q49: Design a payment processing system.
**Answer:**
- Requirements: Process payments, support multiple payment methods, handle refunds, ensure no double charges
- Capacity: 10M transactions/day = ~115 transactions/sec peak ~500/sec
- Components: Payment service, idempotency key store, payment gateway integration (Stripe/PayPal), ledger, notification service
- Idempotency is critical: Every payment request has a unique idempotency key. Duplicate requests return cached result
- Flow: Validate -> Create payment record (pending) -> Call payment gateway -> Update status (success/failure) -> Notify
- Double-entry ledger: Every transaction has a debit and credit entry. Ensures accounting integrity
- PCI compliance: Never store raw card numbers. Use tokenization. Offload to PCI-compliant providers (Stripe)

### Q50: Design a web crawler.
**Answer:**
- Requirements: Crawl billions of web pages, handle politeness (robots.txt, rate limiting), deduplicate URLs, store crawled content
- Capacity: 1B pages/day = ~12K pages/sec. Storage: ~100TB for raw HTML
- Components: URL frontier (priority queue), DNS resolver, fetcher, content parser, deduplication layer, storage
- BFS vs DFS: BFS is preferred for breadth of coverage. Priority queue allows importance-based ordering
- Politeness: Respect robots.txt, rate limit per domain (e.g., 1 req/sec per host), use different IP addresses
- URL deduplication: Bloom filter (probabilistic, memory-efficient) or set of visited URLs (exact but memory-heavy)
- Avoid duplicate content: Normalize URLs, handle redirects, check content hash for near-duplicates
- Storage: URL queue in Redis, page content in distributed file system (S3/HDFS), metadata in NoSQL
