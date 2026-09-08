# Core CS — Interview Q&A

## Q1: What's the difference between a process and a thread?
**A**: A process is an independent program with its own memory space, while a thread is a lightweight unit of execution within a process that shares the process's memory. Threads are faster to create and switch between, but require synchronization to avoid race conditions.

## Q2: Explain deadlock and its four necessary conditions.
**A**: Deadlock occurs when two or more processes wait indefinitely for resources held by each other. The four conditions are Mutual Exclusion (resources can't be shared), Hold and Wait (process holds resources while waiting), No Preemption (resources can't be forcibly taken), and Circular Wait (circular chain of processes waiting).

## Q3: What is a TCP three-way handshake?
**A**: It's how TCP establishes a connection: the client sends a SYN packet, the server responds with SYN-ACK, and the client replies with ACK. This ensures both sides agree on initial sequence numbers and are ready to exchange data reliably.

## Q4: How does indexing work in a database?
**A**: An index is a data structure (usually B-Tree) that maps column values to disk locations, enabling fast lookups without full table scans. It speeds up SELECT queries but slows down INSERT/UPDATE/DELETE because the index must be updated on writes.

## Q5: What's the difference between SQL and NoSQL databases?
**A**: SQL databases use structured schemas, ACID transactions, and relational joins, making them ideal for consistency-critical apps. NoSQL databases (e.g., MongoDB, Redis) offer flexible schemas, horizontal scaling, and eventual consistency, better for large-scale or unstructured data.

## Q6: Explain the four pillars of OOP.
**A**: Encapsulation bundles data and methods, hiding internal state. Abstraction hides implementation details behind interfaces. Inheritance lets a class derive properties from a parent class. Polymorphism allows objects of different types to respond to the same interface in different ways.

## Q7: What is virtual memory?
**A**: Virtual memory lets a process use more memory than physically available by mapping virtual addresses to physical RAM or disk (swap). It provides isolation between processes and simplifies memory management through paging or segmentation.

## Q8: Describe ACID properties in databases.
**A**: Atomicity ensures transactions are all-or-nothing. Consistency guarantees the database stays in a valid state. Isolation prevents concurrent transactions from interfering. Durability ensures committed transactions survive crashes (typically via write-ahead logging).

## Q9: What's the difference between asymmetric and symmetric encryption?
**A**: Symmetric encryption uses one shared key for both encryption and decryption (e.g., AES), making it fast but requiring secure key exchange. Asymmetric encryption uses a public-private key pair (e.g., RSA), enabling secure key exchange and digital signatures at the cost of speed.

## Q10: How does a router differ from a switch?
**A**: A switch operates at Layer 2 (data link), forwarding frames based on MAC addresses within a local network. A router operates at Layer 3 (network), forwarding packets based on IP addresses between different networks, and performing NAT, firewalling, and routing table lookups.

## Q11: Explain the 4 OSI layers you actually use day-to-day (TCP/IP view)
TCP/IP collapses OSI into 4: **Application** (HTTP, DNS, SMTP — what your code touches), **Transport** (TCP/UDP — ports, reliability), **Internet** (IP — addressing, routing), **Link** (Ethernet/WiFi — MAC, framing). Interview trick: "TLS sits at which layer?" Best answer: *"application layer from a TCP/IP perspective, though it's often called presentation-layer in OSI terms."*

## Q12: What exactly happens on a page fault?
Access to a virtual page not in RAM → MMU traps to kernel → OS checks validity (invalid → SIGSEGV) → finds a free frame (or evicts one via LRU/clock) → loads page from disk → updates page table → restarts the faulting instruction. **Thrashing** = the working set exceeds RAM → constant faults → CPU starves, disk saturates.

## Q13: Why is a mutex slower than a lock-free (CAS) operation — and when does it matter?
Mutex: must enter kernel/syscall, may block, context-switch cost. CAS (compare-and-swap): single hardware instruction, spin-retry in user space — lock-free structures scale better under contention. In Python, the GIL makes most simple "atomics" effectively safe, but you should not *rely* on it — use `queue.Queue`/locks for correctness and mention C extensions (NumPy) release the GIL.

## Q14: What is the difference between latency, bandwidth, and throughput?
Latency = time for one unit (RTT). Bandwidth = theoretical max bits/sec. Throughput = actual bits/sec (bandwidth minus overhead + loss). Optimization differs: CDN cuts latency; compression and bigger pipes raise throughput; retransmission kills TCP throughput at high loss.

## Q15: How does TLS actually secure a request? (two-phase answer)
Phase 1 (handshake, asymmetric): client+server agree on cipher suite, exchange certificates (verify via CA chain of trust), run ECDHE to derive a **shared session key** with forward secrecy. Phase 2 (data, symmetric): AES-GCM/ChaCha20 encrypts actual payload using that session key. Why both: asymmetric is slow but solves key exchange; symmetric is fast for bulk data.

## Q16: What are cache invalidation strategies, and why is cache consistency hard?
- **TTL** (time-based) — simple, but stale until expiry.
- **Write-through** — write cache+DB together; consistent, high write latency.
- **Write-back** — write cache, flush lazily/periodically; fast writes, crash risk.
- **Invalidate-on-write** — delete cached key on update; next read repopulates (most common).
Hard part: **distributed** caches + concurrent reads/writes + old copies in CDN/Nginx layer → that's why "cache invalidation is one of the two hard things in CS."

## Q17: What is the CAP theorem — and what does it NOT mean?
Three properties of a distributed system: Consistency (all nodes see the same data), Availability (every request gets a non-error response), Partition tolerance (system works despite network splits). Theorem: **when a partition occurs, you choose C or A** — you can't have both. It does NOT mean you pick two out of three at all times; it's a *partition-time* tradeoff. SQL Clusters (PostgreSQL+Raft) = CP; DynamoDB/Cassandra = AP with eventual consistency.

## Q18: How does a load balancer know a backend is healthy?
- **Health checks**: scheduled TCP connect, HTTP GET `/health`, gRPC probe.
- **Passive**: connection failures / 5xx thresholds mark the node crashed.
- **Connection draining**: on shutdown, stop new traffic, finish in-flight.
Then it routes via round-robin, least-connections, sticky sessions (cookie/IP-hash), or weighted routing. L4 (IP+port) vs L7 (path/host/headers) is the classic split.

## Q19: What data structures would you use for a search autocomplete?
Trie (prefix tree) built from query logs, each node caching top-K suggestions (top 10). Async updates: suffix aggregation jobs rebuild the trie periodically, hot popular queries served from CDN. Constraints: memory (~shared, replicated), one server → no; distribute by design and shard; latest hits promoted via frequency weighting + personalization on top.

## Q20: Design a simple URL shortener end to end (60-second version)
1. Client POSTs long URL → service generates short key: base62 of an auto-increment ID (61.7 billion from 6-7 chars) or hash + collision retry.
2. Store mapping in a key-value store (Redis for hot, Cassandra for full history) keyed by short key.
3. Redirect: `t.co/abc123` → look up key → `301 Moved Permanently` (cached by browsers = fast).
4. Scale: Snowflake for distributed unique IDs; pre-generate ID batches to cut write contention; analytics via Kafka for click streams.
Tradeoff: predictable keys (base62) vs random keys (hash) — predictables let you do caching better, randoms avoid enumeration.

## Q21: What does "idempotency" mean and why do payments need it?
An operation is idempotent when repeating it produces the same result as doing it once. **POST /payments** must be idempotent because a client retry on a network timeout must not double-charge: client sends `Idempotency-Key`, server stores `key → result`; duplicate key returns the original result. Compare: GET is naturally idempotent; PUT/DELETE are; POST is not by default — add idempotency keys at the API gateway.

## Q22: What is the difference between horizontal and vertical scaling — and when each?
Vertical = bigger machine (RAM/CPU) — simple, same code, but has an upper bound and single point of failure. Horizontal = more machines behind a load balancer — no hard ceiling, but you inherit distributed-systems costs: consistency, rebalancing, distributed transactions, failover. Guidance: start vertical for early-stage simplicity; go horizontal when you need beyond a single machine or redundancy.

## Q23: How does DNS caching work, and why do record changes take time?
Every resolver caches results for the record's **TTL**. `dig` shows TTL in seconds. Chain: browser cache → OS resolver → recursive resolver (ISP/Cloudflare) → TLD → authoritative. Change propagation time ≈ the sum of TTLs along the chain — you can't instantly "fix" a bad DNS record for users already cached. Lower TTL = faster failover but more resolver load. This is why DNS TTL != IP TTL (hop count) is a favorite trick question.

## Q24: Explain Big-O and select the right structure for a queue, a lookup, and a sorted insert
Big-O describes **growth rate** of time/space as input grows (worst/avg/best case). Examples: `list.index()` O(n); membership in `set`/`dict` O(1); sorted insert in a list O(n) but O(log n) search; `heapq` push/pop O(log n); balanced BST search O(log n). Interview rule: profile greedy algorithms on the *bottleneck* operation — if it's lookups, use a hash map.

## Q25: What is a distributed transaction, and when do you avoid them?
Distributed transaction = a transaction spanning multiple databases/services (e.g., deduct payment + debit inventory). Full 2PC (two-phase commit) is slow and blocks on coordinator failure — avoid where possible. Alternatives: **saga pattern** (compensating actions — each step has an undo), **outbox pattern** (write event to local DB then publish), **idempotency + retries**. The interview gold answer: "prefer eventual consistency + sagas over distributed locks + 2PC."

## Q26: What is the difference between authentication and authorization?
Authentication (authn) = verifying identity ("who are you?" — login, password, OTP, mTLS). Authorization (authz) = verifying permissions ("what can you do?" — RBAC, roles, scopes). In HTTP: 401 Unauthorized actually means *unauthenticated*; 403 Forbidden means *unauthorized* (valid login but no permission). JWT solves authn (signed claims); authz still needs policy checks server-side.

## Q27: How would you debug a slow API endpoint? (systematic ladder)
1. Isolate: curl with `-w` timings (DNS, connect, TTFB, total) — is the slowness network or app?
2. App layer: request logs → DB query time (EXPLAIN ANALYZE, missing index) → external calls (timeouts) → GC pause/event-loop block.
3. Parallel vs serial: N+1 queries = biggest offender.
4. Caching layer: add Redis with TTL; pagination and selective fields.
5. Infrastructure: connection pool tuning, read replicas, CDN for static parts.
Answer pattern: always *measure* before optimizing; never guess.

## Q28: What is the difference between a monolith, microservices, and serverless?
- **Monolith**: one deployable — simple, fast iteration, painful scaling of a single component.
- **Microservices**: independent services — bounded contexts, independent scaling/deploy, but distributed-system tax (networking, testing, observability).
- **Serverless/FaaS**: functions scale automatically, pay-per-invocation — ideal for bursty/event-driven (image resize on upload), but cold starts and state limits.
Interview answer: "monolith-first; split only when the team and the scaling pressure justify the tax."

## Q29: How do you keep a message queue reliable (at-least-once vs exactly-once)?
- **At-most-once**: produce, fire and forget — risk of loss.
- **At-least-once**: consumer **acks** after processing; on failure, message is redelivered → possible duplicates → you must make consumers **idempotent** (dedupe by message ID).
- **Exactly-once**: hard; needs transactional outbox + idempotent consumers, or Kafka's transactional API (still 'effectively once').
Interview gold: "I target at-least-once + idempotent consumers; exactly-once is a business problem solved by idempotency, not by the queue."

## Q30: What is the SOLID of scalable architecture? (recurring theme)
Ask "what happens when this grows 10×/100×?" — embarrassingly parallel stateless workloads (web/API) scale horizontally trivially; stateful ones (DB, sessions, queues) are the bottleneck. Plan: stateless app tier + managed state (DB replicas, Redis clusters) + queues to decouple write spikes + CDN for reads. "Scale out stateless, scale the state carefully" is the one-liner.

---

## Common Mistakes (interview killers)
1. **Saying "OSI model is obsolete"** — it's a debugging/vocabulary tool; TCP/IP is what's implemented.
2. **Mixing latency with throughput** — CDN lowers latency, not necessarily throughput.
3. **CAP = "pick 2 of 3 always"** — it's only during *partitions* that you choose; and P is non-optional in distributed systems.
4. **Claiming 401 = authorization** — wrong; 401 = authentication, 403 = authorization.
5. **Believing "exactly-once" is standard** — queues guarantee at-least-once; idempotency is the fix.
6. **No mention of caching when asked to scale reads** — every read-heavy design should surface Redis/CDN/cache invalidation.
7. **Diving into code before measuring** — debug by evidence (timings, EXPLAIN, logs), not intuition.

---

## Chapter Quiz (5 MCQ)

1. Which TCP/IP layer handles ports and reliability?
   a) Application  b) Transport  c) Internet  d) Link
   **Answer: b**

2. TLS uses which encryption for the actual data payload?
   a) RSA (asymmetric)  b) symmetric AES/cipher like AES-GCM  c) none  d) only for handshake
   **Answer: b**

3. Immediately after a network partition, a CP system:
   a) keeps serving writes and diverges  b) may reject writes to preserve consistency  c) spins up more nodes  d) drops to eventually consistent
   **Answer: b**

4. A `403 Forbidden` means the client is:
   a) unauthenticated  b) authenticated but not permitted  c) rate-limited  d) not found
   **Answer: b**

5. Which pattern fixes duplicate messages from a queue?
   a) exactly-once queue  b) idempotent consumers  c) bigger batch size  d) faster poll loop
   **Answer: b**

---

## Next
Review the deep dives in `00-core-cs/books/os-interview-book.md` and `networks-interview-book.md` for worked examples, then practice the system-design Q&As in `system-design-qa.md` — the pair makes a complete core-CS + systems placement loop.
