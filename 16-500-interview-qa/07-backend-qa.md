# Backend Engineering Interview Q&A (36 Questions)

---

## Python Backend Frameworks (8 Questions)

### Q1: What are the key differences between FastAPI, Flask, and Django?
**Answer:**
- FastAPI: Async-first framework built on Starlette and Pydantic; automatic OpenAPI (Swagger) docs generated from type hints; high performance comparable to Node.js and Go
- Flask: Lightweight micro-framework with no opinions on architecture; large extension ecosystem (Flask-SQLAlchemy, Flask-Login, Flask-RESTful); suitable for small APIs and microservices
- Django: Full-featured "batteries included" framework with built-in ORM, admin panel, authentication, migrations, and form handling; enforces a project structure (apps, settings, urls)
- FastAPI excels for async REST APIs and microservices; Flask for simple endpoints with manual configuration; Django for full-stack applications requiring rapid development
- For AI/ML services, FastAPI is the preferred choice because of native async support, automatic request validation, and seamless Pydantic schema generation for structured model I/O
- Real-world guidance: interviewers care that you understand the trade-offs; a common answer is FastAPI for the API layer over a Django or Flask app when the project already has other services in the same language
- If the team ships an admin dashboard too, Django wins; if the API is the only product, FastAPI wins

### Q2: When would you choose FastAPI over Flask or Django?
**Answer:**
- FastAPI when you need high-concurrency async endpoints, automatic request/response validation, WebSocket support, or a self-documenting API
- Flask when you want minimal overhead, full control over project structure, or a lightweight microservice with few endpoints
- Django when you need a full admin panel, built-in authentication system, ORM with migrations, and rapid full-stack development
- FastAPI is ideal for AI/ML model serving because Pydantic models map directly to request/response schemas
- Flask is still valid for simple internal tools, prototypes, and teams that prefer minimal framework opinions
- Django is preferred for applications with complex data models, user management, and content-heavy backends
- Consider team expertise: a team experienced with Flask may ship faster on Flask than learning FastAPI for a simple project

### Q3: What is the difference between async and sync request handling in Python web frameworks?
**Answer:**
- Sync: each request ties up a thread from the worker pool; blocking I/O (DB query, HTTP call) blocks that thread until it completes
- Async: uses an event loop (uvloop or asyncio); non-blocking I/O allows thousands of concurrent connections on a single thread without blocking
- FastAPI and Starlette natively support async/await; Flask added async view support in 2.2 but still runs under sync worker processes by default
- Django added async views in 3.1 and async ORM support in 4.1, but the full middleware and admin ecosystem is not fully async yet
- Use async for I/O-bound services: database queries, external API calls, file uploads, WebSocket connections
- Use sync for CPU-bound work, simple CRUD services, or when simplicity and debugging ease matter more than concurrency
- Under high concurrency, async services handle more requests with fewer resources, reducing infrastructure costs
- Key insight for interviews: async is not faster for a single request; it allows more requests to progress concurrently while waiting on I/O; CPU-bound endpoints see little benefit
- Danger zone: calling a blocking library (requests, time.sleep, or a sync DB driver) inside an async handler blocks the entire event loop and freezes all concurrent requests
- Performance rule: fast endpoints scale best with async; heavy CPU work should be offloaded to worker threads, processes, or a separate job queue

### Q4: How does Pydantic validation work in FastAPI?
**Answer:**
- Pydantic models define expected request body schemas as Python dataclasses with type hints and constraints
- FastAPI automatically parses JSON, validates all fields, returns a 422 Unprocessable Entity on validation failure with detailed error messages
- BaseModel validates and coerces data on instantiation; extra fields are rejected by default (configurable via model_config)
- Nested models validate complex request bodies; Field constraints (ge, le, max_length, regex) enforce business rules
- Pydantic v2 uses a Rust core for validation, giving 5-50x speed improvement over v1 for complex models
- Response models use the same Pydantic schemas to validate outgoing data and filter sensitive fields
- Automatic OpenAPI schema generation uses Pydantic model definitions to produce documentation without manual annotation
- Example of a validation failure: sending {"age": "not-a-number"} to an endpoint expecting int returns 422 with a message such as "value is not a valid integer"; the client gets structured errors, not crashes

### Q5: Explain dependency injection in FastAPI.
**Answer:**
- FastAPI has a built-in dependency injection system via the Depends() function on route parameters
- Dependencies are functions or classes that run before the route handler and provide resources such as database sessions, authenticated users, or configuration objects
- Declare dependencies in the route signature; FastAPI resolves the dependency graph automatically, including nested dependencies
- Use yield in a dependency function to create setup and teardown logic: code before yield runs on request entry, code after yield runs after the response is sent (useful for closing DB connections)
- Dependencies can be scoped per-request (default), per-route (using cache), or per-application (using the app-level dependency overrides)
- Common dependencies: get_db_session (yields a SQLAlchemy session), get_current_user (validates JWT and returns the user), get_settings (loads environment config)
- Dependency overrides allow replacing real dependencies with mocks during testing, enabling isolated unit tests without external services
- Benefits over manual init: automatic cleanup, testability, centralization of setup logic, and type-safe resolution at compile time
- Scope control: a heavy dependency (model loading, DB engine) can be scoped to the application lifetime with a small_cache or lifespan dependency instead of creating it per request

### Q6: What is middleware and how does it differ in FastAPI vs Django?
**Answer:**
- Middleware sits between the incoming request and the route handler; it can modify headers, log requests, add CORS headers, compress responses, or block requests based on rules
- FastAPI: middleware is implemented as ASGI middleware classes or simple function decorators; each request passes through the middleware stack defined in the app
- Django: middleware classes implement request and response hooks (process_request, process_response); each request flows through the full chain in the order defined in settings.MIDDLEWARE
- Common middleware for both frameworks: CORS, authentication, rate limiting, request logging, gzip compression, security headers (HSTS, X-Content-Type-Options)
- Debugging skill: a middleware that swallows exceptions can turn errors into successful responses; request-logging middleware that records status codes makes silent layer failures visible
- FastAPI CORS is configured via CORSMiddleware with explicit allow_origins, allow_methods, allow_headers, and allow_credentials
- Django provides built-in middleware for common tasks; FastAPI relies on third-party or custom middleware for most non-CORS functionality
- Middleware execution order matters: authentication middleware should run before rate limiting; logging should run first to capture all requests

### Q7: How do WebSockets work in FastAPI?
**Answer:**
- FastAPI supports WebSocket connections via the @app.websocket decorator on a route
- The client initiates an HTTP request with an Upgrade header; the server upgrades the connection to WebSocket for persistent bidirectional communication
- Use the WebSocket object for sending and receiving messages; handle WebSocketDisconnect for connection cleanup
- WebSocket endpoints run alongside regular HTTP endpoints in the same application; ASGI servers handle both protocols
- Common use cases: real-time chat applications, live dashboards, collaborative editing, notification streams, multiplayer game state
- FastAPI handles connection lifecycle: the connection stays open until the client or server closes it; no polling or long-polling needed
- For scaling WebSocket connections across multiple server instances, use Redis Pub/Sub as a message bus between instances
- A common interview trap: WebSockets are not supported if the server is behind a default Nginx config that does not pass the Upgrade header; you must set Upgrade and Connection headers in the proxy config
- Connection limits: each WebSocket keeps a long-lived socket open, so an async server is a better fit than a thread-per-connection sync server for large fan-out

### Q8: What is the ASGI protocol and why does it matter for modern Python web servers?
**Answer:**
- ASGI (Asynchronous Server Gateway Interface) is the spiritual successor to WSGI for async Python applications
- ASGI servers (uvicorn, hypercorn, daphne) handle HTTP/1.1, HTTP/2, and WebSocket connections natively using asyncio
- WSGI servers (gunicorn sync workers, waitress, mod_wsgi) are limited to synchronous HTTP request-response cycles
- ASGI middleware can intercept and modify both HTTP and WebSocket connections; WSGI middleware only handles HTTP
- FastAPI, Starlette, and Django Channels all run on ASGI servers; Flask and Django (without channels) traditionally run on WSGI servers
- Uvicorn with uvloop (a fast event loop written in Cython) provides near-Node.js performance for I/O-bound workloads
- In production, use Gunicorn with UvicornWorker to get Gunicorn's process management with Uvicorn's async I/O handling
- ASGI applications receive a scope dict and an asyncio coroutine interface; the protocol handles three message types: http.request, http.response, and websocket frames
- WSGI is synchronous and runs one request per worker thread; ASGI can multiplex many requests per process, which reduces memory and CPU per request

---

## APIs and Authentication (8 Questions)

### Q9: What makes a REST API well-designed?
**Answer:**
- Resources are nouns in plural form: /users, /orders, /products; actions are expressed through HTTP methods
- HTTP methods map to CRUD: GET (read, idempotent), POST (create, non-idempotent), PUT (full replace, idempotent), PATCH (partial update), DELETE (remove, idempotent)
- Status codes are used correctly: 200 OK, 201 Created with Location header, 204 No Content for deletes, 400 Bad Request for validation errors, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Unprocessable Entity, 500 Internal Server Error
- Stateless design: each request contains all information needed (authentication tokens, context); no server-side sessions for API clients
- Consistent response format: JSON for all endpoints, consistent error structure with error code, message, and details field
- Pagination for list endpoints using cursor-based or offset-based approach; include total count, next/previous links
- Documentation via OpenAPI (Swagger) for automatic client SDK generation and interactive testing
- Design-first vs code-first: write the OpenAPI spec first and generate stubs, or generate the spec from the code (FastAPI does the latter automatically)
- Evolution: REST is not the only style; GraphQL suits client-driven data shapes, gRPC suits internal low-latency service-to-service calls; know when each is a better fit
- Avoid verbs in URLs (/createUser); use the noun form (/users) with POST; actions on a resource use a sub-resource like POST /users/{id}/activate
- HATEOAS is optional in practice; most APIs provide rel-style links and hypermedia only when the product needs discoverability

### Q10: What are idempotent operations and why do they matter?
**Answer:**
- An idempotent operation produces the same result even if the client sends it multiple times with the same parameters
- GET, PUT, DELETE are naturally idempotent; POST is not idempotent because repeated calls create duplicate resources
- Idempotency is critical for reliable distributed systems: if a network timeout occurs after the server processes the request, the client can safely retry without causing side effects
- Implement idempotency keys for POST endpoints that must be safe to retry: payments, order creation, resource provisioning
- The client generates a unique Idempotency-Key header; the server stores the result and returns the cached response on duplicate requests within a TTL window
- Stripe's API uses idempotency keys for all POST requests; this is a widely adopted pattern in financial APIs
- Idempotency does not mean "no side effects" in the first call; it means repeated calls do not create additional side effects
- Implementation detail: the server stores (key -> response) in Redis or the database with a TTL; on duplicates within the window, return the stored response and the same HTTP status code
- Scope the key to the authenticated user: a key of user-42-payment-abcdef prevents one client from replaying another client's request

### Q11: What are common API versioning strategies?
**Answer:**
- URL path versioning: /api/v1/users, /api/v2/users; simple, explicit, widely used, easy to test in browser and curl
- Header versioning: Accept: application/vnd.api.v1+json; clean URLs but harder to test and discover
- Query parameter versioning: /users?version=1; explicit but clutters the URL and complicates caching
- Content negotiation: use Accept header with custom media types; REST purist approach but complex to implement
- Best practice: keep backward compatibility for at least one previous version; support two versions simultaneously; deprecate old versions with a clear timeline and migration guide
- Semantic versioning for APIs: increment major version for breaking changes, minor for new features, patch for fixes
- Document all versions with OpenAPI specs; provide migration guides for version transitions
- When to version: breaking a field (renaming, changing type), changing default behavior, removing an endpoint; never bump the version for additive, backward-compatible changes
- A pragmatic versioning answer for system design: begin with v1 in the URL, add v2 only when the contract changes, and retire v1 after a documented deprecation window

### Q12: What are the differences between cursor-based and offset-based pagination?
**Answer:**
- Offset-based: ?page=3&limit=20; simple to implement with LIMIT and OFFSET in SQL; works well for small datasets
- Offset pagination becomes slow on large datasets because the database must scan and skip all preceding rows (O(n) for offset)
- Cursor-based: ?cursor=eyJpZCI6MTAwfQ; reads from an indexed column; each page starts from the last seen record; O(1) per page
- Cursor-based is stable under concurrent inserts and deletes; offset-based can miss or duplicate records when rows are added or removed between requests
- Cursor encoding: base64 encode the last seen ID (or composite key); the server decodes and queries WHERE id > cursor ORDER BY id LIMIT n
- For infinite scroll UIs, cursor-based is strongly preferred because performance does not degrade as the user scrolls deeper
- Trade-off: cursor-based does not support jumping to an arbitrary page; offset-based does; choose based on your use case
- Real example: chat history pagination uses cursor-based because new messages arrive continuously; admin tables use offset-based because users want page numbers
- Deep pages in offset pagination are the classic performance bug: page 100 with limit 20 is a full scan of 2000 rows even if only 20 are returned

### Q13: Compare JWT, OAuth2, and session-based authentication.
**Answer:**
- JWT (JSON Web Token): a stateless token containing claims (user ID, roles, expiry); the server validates the signature without storing session data; sent in Authorization: Bearer header
- Session-based: the server stores session data in memory, Redis, or a database; the client holds a session cookie; simple but does not scale horizontally without shared session storage
- OAuth2: an authorization framework for third-party access; supports grant types (authorization code for web apps, client credentials for machine-to-machine, PKCE for SPAs and mobile)
- JWT with OAuth2 is the standard for APIs: short-lived access tokens (15 min) for requests, long-lived refresh tokens (7 days) for obtaining new access tokens
- Use session-based authentication for server-rendered apps where simplicity matters; use JWT for SPAs, mobile apps, and microservices
- Security: JWT is signed, not encrypted; anyone can read the payload, so keep it to non-sensitive claims (user id, roles, issuer, expiry)
- Where each shines: sessions are the easiest correct choice for server-rendered apps; JWTs avoid session lookup on every request; OAuth2 is required when third parties need scoped access
- Refresh token rotation: when a refresh token is used, invalidate the old one and issue a new pair; this detects token theft
- Blacklist/deny-list: for logout, keep a short-lived deny-list (Redis) of revoked JWT IDs until their natural expiry; session tokens can be revoked instantly instead

### Q14: What is CORS and how do you handle it in a backend API?
**Answer:**
- CORS (Cross-Origin Resource Sharing) is a browser security mechanism that blocks JavaScript on origin A from making requests to APIs on origin B unless the server explicitly allows it
- The browser sends a preflight OPTIONS request with Origin, Access-Control-Request-Method, and Access-Control-Request-Headers headers
- The server responds with Access-Control-Allow-Origin, Access-Control-Allow-Methods, and Access-Control-Allow-Headers
- Simple requests (GET, HEAD, POST with simple Content-Type values) skip the preflight; the browser adds Origin and checks the response
- In FastAPI: add CORSMiddleware with explicit allow_origins (list of allowed origins, not wildcard with credentials), allow_methods, allow_credentials, allow_headers
- Never use Access-Control-Allow-Origin: * in production with credentials; always whitelist specific origins
- Credentials (cookies, Authorization header) require Access-Control-Allow-Credentials: true and a specific origin, not wildcard
- Common production bug: the API and SPA are on different origins and the developer lazily allows all origins; this defeats the CORS protection and invites CSRF-style abuse
- For mobile apps and server-to-server calls, CORS does not apply (no browser); do not rely on CORS as the only security control
- Preflight caching: send Access-Control-Max-Age so the browser caches the OPTIONS result and skips repeated preflights for allowed requests

### Q15: What is rate limiting and how would you implement it?
**Answer:**
- Rate limiting controls the number of requests a client can make in a defined time window; prevents abuse, ensures fair usage, and protects backend services
- Algorithms: fixed window (simple counter per time bucket), sliding window (weighted average of current and previous buckets, smoother), token bucket (allows controlled bursts while maintaining average rate), leaky bucket (processes requests at a constant rate, queues excess)
- Fixed window is simplest but has burst issues at window boundaries; sliding window is smoother; token bucket is most flexible
- Implementation: use Redis to store per-client counters or token buckets; enforce at middleware level before reaching route handlers
- Return 429 Too Many Requests with Retry-After header indicating when the client can retry
- Rate limit by: client IP, API key, authenticated user ID, or a combination; tier different limits for free vs paid users
- Apply separate limits for different endpoints: strict for expensive operations (file upload, search), relaxed for simple reads
- Distribution strategy: to avoid one user exhausting the shared capacity, limit per user ID as the primary key and per IP as a fallback for anonymous traffic
- A common interviewer follow-up: "what happens when the rate limit counter dies?" — use Redis persistence or an atomic in-memory counter with short windows if approximate limits are acceptable

### Q16: What is the difference between authentication and authorization?
**Answer:**
- Authentication answers "who are you?": verifying identity via login credentials, token validation, biometrics, or certificate
- Authorization answers "what can you do?": checking permissions, roles, or policies for a specific resource or action
- Authentication is typically the first middleware in the request pipeline; authorization happens at the route, resource, or field level
- Common authorization patterns: RBAC (role-based: admin, editor, viewer), ABAC (attribute-based: user department, time of day), PBAC (policy-based: IAM policies with conditions)
- Always authenticate before authorizing; never trust client-side authorization checks alone
- Deny by default: if no explicit permission grants access, deny the request
- Use libraries like FastAPI's OAuth2PasswordBearer, Django's permission classes, or Casbin for policy-based authorization
- Remember the fence-test: authentication determines identity; authorization determines scope; mixing the two (e.g. an admin token that also bypasses permissions) is a classic privilege-escalation bug
- Interview example: authentication confirms "this is user 42"; authorization then decides whether user 42 may delete an order, view another user's profile, or access the admin endpoint

---

## Databases (8 Questions)

### Q17: When should you choose SQL vs NoSQL?
**Answer:**
- SQL (PostgreSQL, MySQL, SQLite): structured data with a fixed schema; complex joins across multiple tables; ACID transactions for consistency; well-defined relationships between entities
- NoSQL (MongoDB for documents, DynamoDB for key-value, Cassandra for wide-column, Redis for in-memory): flexible schema; high write throughput; horizontal scaling; denormalized data optimized for specific access patterns
- SQL for financial systems, inventory management, user accounts, and any data requiring strict consistency and complex queries
- NoSQL for event logs, real-time analytics, session stores, content management with varying structures, and IoT data ingestion
- Many modern applications use both: SQL as the primary data store for core business data, NoSQL for caching, search indexing, and analytics
- Consider data consistency requirements: SQL guarantees strong consistency; NoSQL often uses eventual consistency for availability and partition tolerance (CAP theorem)
- MongoDB is a good choice when your data shape changes frequently or when you need to store nested, hierarchical documents
- Hybrid pattern: keep transactional business data (orders, payments) in SQL; replicate or index it into Elasticsearch or Redis for search and caching
- Interview sanity check: if you need multi-row transactions, referential integrity, or ad-hoc joins, the answer is SQL; NoSQL is chosen for scale and schema flexibility, not as the default

### Q18: How do database indexes work and when should you add them?
**Answer:**
- Indexes are data structures (B-tree, hash, GIN, GiST, BRIN) that maintain a sorted or hashed reference to rows, enabling faster lookups without full table scans
- B-tree indexes are the default; they support equality and range queries efficiently; used on primary keys and foreign keys
- Add an index on columns frequently used in WHERE clauses, JOIN ON conditions, and ORDER BY clauses
- Composite indexes: the order of columns matters; the index can only be used if the query filters on a left prefix of the composite key
- Unique indexes enforce uniqueness constraints and are faster for equality lookups than non-unique indexes
- Avoid over-indexing: each index slows INSERT, UPDATE, and DELETE operations because the index must be updated; each index consumes storage
- Monitor with EXPLAIN ANALYZE to see if queries use indexes or fall back to sequential scans; add indexes based on actual query patterns, not assumptions
- Index maintenance: VACUUM/ANALYZE in PostgreSQL rebuilds statistics; the query planner decides index usage based on these statistics, so stale statistics cause bad plans
- Explain ANALYZE is the tool: it shows whether a query uses an index, how many rows it examines, and where the cost is; run it before and after adding an index

### Q19: Explain ACID transactions and the four isolation levels.
**Answer:**
- Atomicity: all operations in a transaction succeed or all are rolled back; no partial updates
- Consistency: the database moves from one valid state to another; all defined constraints (unique, foreign key, check) are satisfied
- Isolation: concurrent transactions do not interfere with each other; as if transactions execute sequentially
- Durability: once committed, changes survive crashes; written to non-volatile storage (WAL in PostgreSQL, redo log in MySQL InnoDB)
- Read Uncommitted: allows dirty reads (reading uncommitted data from other transactions); fastest but least safe
- Read Committed: each statement sees only committed data; prevents dirty reads; allows non-repeatable reads (same query returns different results within a transaction)
- Repeatable Read: within a transaction, repeated reads of the same row return the same result; prevents non-repeatable reads; allows phantom reads (new rows appear between queries)
- Serializable: full isolation; transactions appear to execute sequentially; uses serializable snapshot isolation (SSI) in PostgreSQL; slowest due to conflict detection
- PostgreSQL defaults to Read Committed; MySQL InnoDB defaults to Repeatable Read; choose based on your consistency vs performance requirements
- Choose the highest isolation level that your application can tolerate; assume Read Committed and only escalate to Repeatable Read or Serializable when a specific bug proves the need
- Impact of higher isolation: Serializable in Postgres does not block readers but can abort transactions that would violate a serialization anomaly; retry logic is therefore a first-class concern

### Q20: What is the difference between pessimistic locking and optimistic concurrency control?
**Answer:**
- Pessimistic locking: the database acquires a lock on rows before modifying them; other transactions that try to access the same rows block until the lock is released; safe but reduces concurrency and can cause deadlocks
- Optimistic concurrency: no locks during the read phase; on write, the application checks if the row has been modified since it was read (via a version column or timestamp); if modified, the write is rejected or retried
- Optimistic is better for low-contention workloads where conflicts are rare; reads are never blocked, so throughput is higher
- Pessimistic is better for high-contention workloads, long-running transactions, or when the cost of retry is high (e.g. complex multi-step operations)
- PostgreSQL implements pessimistic locking with SELECT FOR UPDATE, SELECT FOR SHARE; optimistic via a version column checked in WHERE clause
- DynamoDB uses optimistic locking via a ConditionExpression that checks a version attribute before allowing writes
- Deadlock prevention in pessimistic locking: always acquire locks in a consistent order across transactions
- Interview example: two transactions locking user A then B, and B then A, deadlock; the database detects it and aborts one, so retry logic must handle deadlock exceptions

### Q21: What is a database connection pool and why use one?
**Answer:**
- A connection pool maintains a fixed number of open database connections shared across all incoming requests
- Creating a new connection per request is expensive: TCP three-way handshake, database authentication, SSL negotiation, memory allocation on the database server
- Pool parameters to configure: min_connections (minimum idle connections), max_connections (upper limit), idle_timeout (how long idle connections persist), connection_timeout (max wait for a connection from the pool)
- Python libraries: SQLAlchemy has built-in connection pooling with pool_size and max_overflow settings; asyncpg provides an async connection pool; psycopg2 uses pgbouncer for external pooling
- Connection leak detection: if a connection is checked out but never returned, the pool shrinks; monitor pool utilization metrics
- Monitor pool health: watch for connection exhaustion (all connections in use), idle connection buildup (too many idle connections consuming DB resources), and timeout errors (clients waiting too long for a connection)
- PgBouncer or ProxySQL sit between the application and database to provide connection pooling at the infrastructure level, useful when multiple application instances connect to the same database
- In serverless (Lambda), connection pooling is essential: Lambda instances scale up quickly and each can open many connections; a pool boundary like RDS Proxy reuses connections across invocations
- Tuning tip: keep the pool smaller than the database's max_connections, accounting for every application instance, otherwise requests will time out waiting for pool slots

### Q22: What Redis caching patterns are commonly used?
**Answer:**
- Cache-aside (lazy loading): the application reads the cache first; on a miss, it reads the database, then writes the result to the cache with a TTL; the cache is populated on demand
- Write-through: the application writes to both the cache and the database simultaneously; the cache is always consistent but writes are slower
- Write-behind (write-back): the application writes to the cache; the cache asynchronously flushes writes to the database; faster writes but risk of data loss if the cache fails before flushing
- Read-through: the cache handles database reads transparently; the application only talks to the cache; the cache fetches from the DB on miss
- TTL (time-to-live) on cache entries prevents stale data; set TTL based on how fresh the data needs to be (5 min for user profiles, 60 sec for stock prices)
- Cache invalidation is one of the two hard problems in computer science; use event-driven invalidation (invalidate cache when the DB is updated), versioned keys (append a version to the key), or cache-aside with short TTLs as a fallback
- Cache stampede (thundering herd): when a popular cache key expires, many requests hit the database simultaneously; solve with request coalescing, early expiration, or lock-based refresh
- Eviction policies: Redis defaults to noeviction (writes fail when full); configure allkeys-lru or volatile-lru for hot-cache workloads and monitor maxmemory
- Data consistency: cache is always a performance layer over the database, never the source of truth; persist critical data in the database first
- Choose the cache granularity: whole-response caching is simplest; fine-grained entity caching composes better but needs careful key design and invalidation wiring

### Q23: How do message queues fit into backend architecture?
**Answer:**
- Queues decouple producers and consumers; the producer sends a message and does not wait for the consumer to finish processing
- RabbitMQ: traditional message broker with routing (exchanges, binding keys), acknowledgments, dead letter queues, and priority queues; good for task queues and work distribution
- Kafka: distributed commit log; messages are persisted to disk and replicated across brokers; supports replay, event sourcing, and stream processing; good for event streaming, audit trails, and data pipelines
- SQS (AWS Simple Queue Service): fully managed; standard queue (at-least-once delivery, best-effort ordering) and FIFO queue (exactly-once, ordered); good for decoupled microservices on AWS
- Use queues for: email sending, image/video processing, order fulfillment, log ingestion, inter-service communication, batch job scheduling
- Key considerations: ordering guarantees (FIFO vs unordered), at-least-once vs exactly-once delivery semantics, dead letter queues for failed messages, retry policies with exponential backoff, message TTL and visibility timeout
- Retry semantics: a consumer that crashes mid-processing leaves the message unconfirmed; RabbitMQ redelivers after timeout, SQS uses a visibility timeout to redeliver, Kafka relies on committed offsets
- Visibility timeout tuning: too short causes double delivery of slow messages; too long delays recovery of a crashed consumer; set it to a small multiple of the typical processing time
- Backpressure: if consumers cannot keep up, queues grow; monitor queue depth and alert before the backlog becomes hours
- Delivery semantics in practice: at-least-once is the norm, so make consumers idempotent (store a processed-message ID) rather than chasing exactly-once delivery

### Q24: What is the N+1 query problem and how do you fix it?
**Answer:**
- N+1 occurs when you fetch N parent records and then execute 1 additional query per parent to fetch related data; total queries = N + 1
- Example: fetch 100 users (1 query), then for each user fetch their orders (100 queries) = 101 total queries; extremely slow at scale
- Fix with SQL JOINs: fetch parents and related data in a single query; but be careful of data duplication (fan-out) when a parent has many children
- When using GraphQL or object-relational mappers, the DataLoader pattern is the standard fix: it batches all IDs collected in a single request and issues one bulk query per association
- Use eager loading: SQLAlchemy provides joinedload (single JOIN query, best for one-to-one/one-to-many) and selectinload (two queries, best for many-to-many and large result sets)
- Django provides select_related (JOIN, for ForeignKey and OneToOneField) and prefetch_related (separate query with Python-level joining, for ManyToManyField and reverse relations)
- Indexed pagination and cutting the payload both reduce how much the client requests, which indirectly reduces N+1 exposure on list endpoints
- Use the DataLoader pattern in GraphQL and REST APIs to batch and deduplicate related queries per request; each DataLoader instance batches queries within a single request
- Monitor with query logging: any endpoint making more than 3-5 database queries should be reviewed for N+1 issues; use django-debug-toolbar or SQLAlchemy query logging to detect them
- Fix principle: bring the data needed for the whole request in as few queries as possible, then assemble associations in memory; this trades a little CPU for an order-of-magnitude reduction in database round trips
- How to detect: enable query logging in development; watch the query count in test logs; any repeated pattern with N distinct IDs is almost certainly N+1
- Django example: select_related('author').prefetch_related('tags').filter(published=True) gives two queries total for a page of posts with authors and tags

---

## Deployment and Scaling (6 Questions)

### Q25: What is the difference between horizontal and vertical scaling?
**Answer:**
- Vertical scaling (scale up): increase CPU, RAM, or disk on a single server; simple to implement; no application changes required; but has a physical ceiling and creates a single point of failure
- Horizontal scaling (scale out): add more servers behind a load balancer; theoretically unlimited capacity; improves fault tolerance; but requires stateless design or external state stores (Redis, database)
- Vertical is simpler for stateful applications (databases, legacy monoliths) because shared state does not need to be distributed
- Horizontal is the standard for modern cloud architectures: containers, microservices, and serverless are designed for horizontal scaling
- Interview trap: many candidates say "horizontal scaling is always better"; that is wrong — databases with strong consistency requirements often scale vertically with read replicas until sharding becomes necessary
- Some workloads benefit from vertical scaling: ML model inference with large models that need to fit in memory, databases with complex joins that do not shard easily
- Most production systems combine both: vertically scale individual components (large RDS instance) and horizontally scale stateless layers (many API server replicas)
- Scaling down is equally important: right-size instances, use autoscaling for variable load, and terminate idle capacity to control costs

### Q26: What is the role of a reverse proxy in production?
**Answer:**
- A reverse proxy sits in front of application servers and handles all incoming client requests; clients never talk directly to the backend
- Nginx, Caddy, HAProxy, and AWS ALB are common reverse proxy implementations
- Functions: TLS termination (handles HTTPS so backend servers do not), load balancing (distributes requests across instances), request buffering (absorbs slow clients), static file serving (serves assets without hitting the application), rate limiting, request routing based on path or host
- Reverse proxy hides backend server details from clients (internal IPs, number of instances); adds a security layer by filtering malformed requests
- Use Nginx as a reverse proxy in front of Gunicorn or Uvicorn for production Python deployments; Nginx handles slow clients, static files, and TLS; the Python server handles application logic
- Configure upstream blocks for load balancing algorithms: round-robin (default), least-connections (better for uneven request durations), IP hash (session stickiness)
- Compression: enable gzip in the reverse proxy to cut payload size; balance compression CPU cost against bandwidth savings
- TLS: put certificates on the proxy, keep the app server on plain HTTP inside the private subnet, and enforce HSTS for browsers

### Q27: How do Gunicorn and Uvicorn workers differ?
**Answer:**
- Gunicorn: a WSGI HTTP server; supports sync workers (one thread per connection), gevent workers (cooperative multitasking), and uvicorn worker classes (async)
- Uvicorn: an ASGI server; natively supports async/await; required for FastAPI WebSocket and async endpoints; uses uvloop for high-performance event loop
- Gunicorn can use UvicornWorker or UvicornWorker with --worker-class uvicorn.workers.UvicornWorker to run ASGI apps; this gives you Gunicorn's process management with Uvicorn's async I/O
- Worker count rule of thumb: (2 x CPU cores) + 1 for sync workers; CPU cores for async workers; do not exceed CPU cores for CPU-bound work
- Use Gunicorn + UvicornWorker in production for FastAPI; use Gunicorn with sync workers for Flask and Django without WebSocket needs
- Gunicorn handles worker lifecycle: automatic restart of crashed workers, graceful shutdown on SIGTERM, preloading the application for shared memory
- Monitor worker count and request queue depth; if workers are consistently saturated, add more instances or optimize slow endpoints
- Timeouts: set a request timeout so a hung synchronous request cannot occupy a worker forever; async workers are more sensitive to blocking code than sync workers
- Ticketing tip for interviews: mention that gunicorn sync workers preload forked processes once, and that uvicorn workers multiplex connections, which is why the worker counts differ

### Q28: What are health checks and why are they critical?
**Answer:**
- Health checks are endpoints that report whether the service is alive and ready to handle incoming traffic
- Liveness check: is the process running and responsive? If the check fails, the orchestrator (Kubernetes, ECS) restarts the container
- Readiness check: can the service handle requests right now? Check database connectivity, cache availability, disk space, and dependent service health; if the check fails, the orchestrator removes the instance from load balancer targets
- Kubernetes uses livenessProbe and readinessProbe (and startupProbe for slow-starting containers) to manage pod lifecycle
- Load balancers (ALB, Nginx, HAProxy) use health checks to stop routing traffic to unhealthy instances; unhealthy instances are replaced
- Always include a /health or /healthz endpoint; keep it lightweight (do not make expensive downstream calls); return 200 for healthy, 503 for unhealthy
- Startup probes prevent liveness probes from killing containers that are still initializing; configure a generous initialDelaySeconds and failureThreshold for slow-starting applications
- Health check depth: a readiness check that queries the database gives early warning of degraded dependencies; a liveness check should be independent of dependencies so a DB outage does not cause restart churn
- A readiness check that contacts an external model or API can slow deployment; a good compromise is to verify connectivity only, not wait for a full inference test
- Health endpoint contract: return 200 with a small JSON body; return 503 with a reason; orchestrators and load balancers both read the status code

### Q29: How should secrets be managed in a backend application?
**Answer:**
- Never commit secrets (API keys, passwords, tokens, certificates) to source code, Docker images, or configuration files
- Use environment variables at runtime; inject via the orchestrator: Kubernetes Secrets mounted as volumes or env vars, Docker secrets, ECS task definition environment
- Use a dedicated secrets manager for production: AWS Secrets Manager (with automatic rotation), HashiCorp Vault (with dynamic secrets), Azure Key Vault, Google Secret Manager, Doppler
- Rotate secrets regularly; use short-lived credentials where possible (e.g. AWS STS temporary credentials, database passwords rotated every 30 days)
- Separate secrets per environment (dev, staging, production); never share production secrets with developers or development environments
- Audit secret access: log who accessed which secret and when; most secrets managers provide audit trails
- Use sealed-secrets or SOPS for encrypting secrets in Git repositories so they can be stored alongside application code
- Defense in depth: never log secrets, never return them in API responses, restrict them to the smallest scope that works, and change them on employee offboarding or suspected leaks
- Common interview answer structure: (1) never commit, (2) inject at runtime, (3) use a manager for rotation, (4) restrict with IAM/scopes, (5) audit access

### Q30: What are the 12-factor app principles and which are most relevant for backend services?
**Answer:**
- I. Codebase: one codebase tracked in version control, many deploys (one repo per service, not per environment)
- II. Dependencies: explicitly declare and isolate dependencies (requirements.txt, package.json; never rely on system packages)
- III. Config: store configuration in environment variables, not in code or config files committed to the repo
- IV. Backing services: treat databases, queues, caches, and external APIs as attached resources; connect via URL or environment config
- V. Build, release, run: strictly separate the build stage (compile, test) from release (versioned artifact + config) and run (running the process)
- VI. Processes: stateless processes; store any required state in backing services (Redis, database, object storage)
- VII. Port binding: export services via port binding; the app is self-contained and does not depend on an external web server
- VIII. Concurrency: scale out via the process model; run multiple worker processes or containers rather than making one process larger
- IX. Disposability: fast startup (seconds) and graceful shutdown (finish in-flight requests, close connections, drain queues)
- X. Dev/prod parity: keep development, staging, and production as similar as possible; minimize the time gap between environments
- XI. Logs: treat logs as event streams; write to stdout/stderr; let the orchestrator collect and aggregate logs
- XII. Admin processes: run one-off tasks (migrations, batch jobs, REPL) as separate processes, not within the running application
- Interview framing: the 12 factors solve the classic problem of environments diverging ("works on my machine") by making config explicit and processes disposable
- Most common violations in the wild: config in code (factor 3), stateless violations (factor 6), and logs written to files instead of a stream (factor 11)

---

## Production Backend Patterns (6 Questions)

### Q31: How do Gunicorn and Uvicorn worker process models differ?
**Answer:**
- Gunicorn default worker: the sync worker, a fork of the master process; each worker accepts a connection and handles it sequentially, so one sync worker serves one request at a time
- Sync worker model: the master (arbiter) forks N workers; a long-running request blocks its worker for everyone waiting behind it; to handle I/O-heavy requests you must shard concurrency across more workers
- Because sync workers block, the classic fix is gevent/thread workers for I/O parallelism or switching to an async worker (Uvicorn) that multiplexes many connections on one event loop
- Uvicorn worker: an ASGI/async worker running an asyncio event loop; a single worker can hold thousands of connections while they wait on I/O (DB queries, HTTP calls), switching between them with zero blocking
- The combined production pattern: Gunicorn (arbiter) manages worker lifecycle - restart crashed workers, graceful shutdown on SIGTERM, and --preload to load the application once before forking
- Preload insight: with --preload the master imports the app once and forks copies, so one-time CPU cost (model loading, heavy init) is paid once and shared across workers
- Worker count rules: sync workers = (2 x CPUs) + 1, because I/O wait periods free the CPU for other workers; async workers = roughly CPU cores, because one event loop already multiplexes concurrency
- Request timeout: Gunicorn kills a hung sync worker after the configured timeout and respawns it; async workers are more sensitive to blocking code, since a blocking call freezes the entire event loop
- Interview insight: the process model sets the concurrency ceiling; 4 sync workers serve only 4 requests at once, while 4 async workers can serve thousands of overlapping I/O waits

### Q32: What are the SQL JOIN types and when do you use each?
**Answer:**
- INNER JOIN: returns rows that satisfy the join condition in both tables; unmatched rows are dropped; the most common join for related data
- LEFT (OUTER) JOIN: returns all rows from the left table plus matching right rows; unmatched right columns become NULL; used when the left entity must always appear (all users with or without orders)
- RIGHT (OUTER) JOIN: mirror of LEFT JOIN; all rows from the right table; rarely used because swapping table order with a LEFT JOIN reads more clearly
- FULL (OUTER) JOIN: returns all rows from both sides, NULL where no match exists; ideal for reconciliation and audit jobs where unmatched rows on both sides matter
- CROSS JOIN: cartesian product - every row of one table combined with every row of the other; used to generate combinations (all sizes x all colors)
- SELF JOIN: a table joined to itself via aliases; used for hierarchical data such as employees and manager_id or category trees
- Example: SELECT u.name, o.id FROM users u INNER JOIN orders o ON u.id = o.user_id returns only users who have at least one order
- Example: SELECT u.name, o.id FROM users u LEFT JOIN orders o ON u.id = o.user_id returns every user plus their orders; a user with no orders shows NULL in o.id
- Counting users without orders: LEFT JOIN with WHERE o.id IS NULL isolates the unmatched left rows
- Outer join filter trap: filter conditions on the many side must go in the ON clause, not WHERE; a WHERE condition such as o.status = 'paid' silently converts a LEFT JOIN back into an INNER JOIN and drops users without paid orders
- Performance: join keys need indexes; an unindexed join forces a hash or nested-loop scan over large tables, which is the usual cause of slow reporting queries

### Q33: Redis Pub/Sub vs Redis Lists vs Streams - which should you use for a queue?
**Answer:**
- Lists: a FIFO queue with durable messages; a worker consumes with BRPOP (blocking pop) and, for reliability, BRPOPLPUSH - pop the job to a processing list, delete it from the processing list only after success
- Pub/Sub: fire-and-forget broadcast; a published message reaches only currently connected subscribers; if a subscriber is offline at publish time, the message is gone forever (no persistence)
- Pub/Sub is correct for event fan-out, chat broadcast, cache-invalidation signals, and notifications - never for job queues where a lost message means lost work
- Lists are durable and support blocking consumers, but many consumers compete on a single list; the common fix is sharding into N lists by hash(job_id) so each shard has its own consumer group
- Streams (XADD/XRANGE/XREADGROUP) are the modern Redis queue primitive: consumer groups give per-message acknowledgments (XACK), at-least-once delivery, and backlog replay from any offset
- The Pending Entries List (PEL) tracks unacked messages; a crashed consumer's messages can be claimed (XAUTOCLAIM) and reprocessed by healthy consumers, which is impossible with plain Lists or Pub/Sub
- When to pick: Pub/Sub for loss-tolerant fan-out, Lists for a simple FIFO task queue, Streams when you need acknowledgments, replay, and consumer groups or exactly-once-per-group processing
- Scale guidance: beyond roughly a few hundred thousand messages per day, prefer Kafka, RabbitMQ, or SQS; Redis is an in-memory, cache-first store and queueing at scale pressures memory
- Interview answer structure: name the three options, say which is queue-appropriate (Lists/Streams), and note that Streams add ack/replay - that directly answers "how do you avoid losing jobs?"

### Q34: JWT vs opaque session tokens - which should you use?
**Answer:**
- JWT: a self-contained signed token whose payload carries claims (user_id, roles, expiry); any service validates it by checking the signature, with no storage lookup per request
- Opaque token: a random string stored server-side; every request requires a lookup (Redis, database, or session table) to resolve the token back to the holder and expiry
- JWT pros: stateless validation, works across microservices without a shared session store, and carries user context (roles, scopes) for authorization at the edge
- JWT cons: cannot be revoked early without a deny-list (blacklist the jti until natural expiry); the payload is readable base64, so never put secrets in it; ~1KB tokens inflate every request header
- Opaque token pros: instant revocation (delete the key), tiny token size, no client-side claim parsing; a clean fit when the auth server and API run in one trusted deployment
- Opaque token cons: every request hits shared storage (adds ~1-5ms), and that store itself must scale; outages hurt auth globally unless it is cached with a short TTL
- The hybrid everyone uses in practice: a short-lived JWT (5-15 min) for API calls plus a revocable opaque refresh token that is rotated on every use
- Because JWT is signed, not encrypted, the signing key is the crown jewel: rotate it, store it in a secrets manager, and use RS256/ES256 asymmetric keys so clients never see the private part
- Interview framing: choose JWT when resource servers are separate from the auth server (distributed microservices); choose opaque tokens when you control the whole stack and need instant logout/revocation

### Q35: How do you size a database connection pool?
**Answer:**
- First rule: total connections across all application instances must stay below the database max_connections, with headroom reserved for admin, migrations, and the DB's own background processes
- Per-instance budget: (database max_connections - reserved headroom) / number of instances; this division must account for every web replica, worker, and batch job
- A sane starting baseline: pool_size 10 with max_overflow 20 per API instance; more users rarely means more connections, because requests share the pool and wait their turn
- Concurrency math: pool size roughly tracks cpu_cores x 2 plus an I/O wait factor; PostgreSQL forks a backend process per connection (several MB each), so hundreds of idle connections waste real memory
- Why small pools win: N requests hammering the same slow query are I/O waiting; a pool of 10-50 connections routinely serves thousands of requests/sec, and a queue is far cheaper than unlimited connections
- Too small: clients time out waiting for a slot when a slow query holds all connections - surface pool-timeout errors and monitor the wait queue length, not just pool utilization
- Too large: DB memory exhaustion and process/thread scheduling thrash; PostgreSQL degrades measurably once backend processes outnumber CPU cores
- PgBouncer (transaction pooling) decouples app connections from real DB connections: 1000 app sockets multiplex into ~100 actual connections, letting you over-allocate per instance safely
- Health signals to tune against: active/total utilization, checkout wait time, idle timeout kills; if the pool sits at max with queueing during load tests, raise it, but first look for slow queries holding connections
- Interview answer: size hits a budget (max_connections / instances), scale of tens per instance is normal, and the real lever is bounding slow queries, not inflating the pool

### Q36: Horizontal vs vertical sharding - how do databases scale?
**Answer:**
- Vertical scaling (scale up): move to a larger single database (more CPU, memory, IOPS); no application or query changes; but it hits a hardware ceiling, keeps one point of failure, and every query still contends on one cluster
- Read replicas are the first real scaling step: writes stay on the primary, reads spread to replicas; they do nothing for write saturation or total data size - the point where sharding enters
- Horizontal sharding (scale out): split rows across many databases using a shard key, e.g. shard_index = hash(user_id) % N; each shard serves its own subset and the router sends each query to the right shard
- The shard key is the single most important decision: it must match the dominant access pattern (user_id in per-user apps, tenant_id in multi-tenant SaaS); a poor key makes every other query a scatter-gather to all shards
- Sharding erodes relational guarantees: cross-shard joins, transactions, and unique constraints become expensive fan-outs; you denormalize, duplicate reference data, or move boundaries so writes stay single-shard
- Rebalancing is the painful part: adding a shard changes hash targets and moves data; use consistent hashing (minimal keys move) or a directory/key-mapping table that you can update without rehashing
- When to shard: only after a cache, read replicas, and a vertical upgrade are all saturated - either write throughput, data size beyond a few TB, or query latency is the binding constraint
- Prefer managed sharding: Citus (PostgreSQL), Vitess/PlanetScale (MySQL), MongoDB sharded clusters, and DynamoDB partition keys save your team from hand-rolling distributor and rebalance logic
- Interview answer structure: cache -> read replicas -> vertical upgrade -> shard by the hot key; always close by naming the shard key, because that is what makes or breaks a sharded architecture

---

## Summary

```
Category                   Questions
────────────────────────────────────────
Python Backend Frameworks    8 questions
APIs and Authentication      8 questions
Databases                    8 questions
Deployment and Scaling       6 questions
Production Backend Patterns  6 questions
Total                       36 questions
```
