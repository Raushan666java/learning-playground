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

## Q31: What is record locking and when does it matter?
Record-level locks restrict access to specific rows rather than entire tables. In PostgreSQL, `SELECT ... FOR UPDATE` takes an exclusive row lock. In MySQL InnoDB, reads take shared locks and writes take exclusive locks. Record locking matters when concurrent transactions modify overlapping rows — without it, you get lost updates. Lock granularity tradeoff: row locks give best concurrency but highest overhead; table locks are simple but block all concurrent access. Avoid deadlocks by always acquiring locks in a consistent order (e.g., always lock rows sorted by ID).

```sql
-- PostgreSQL: lock a specific row before updating
BEGIN;
SELECT * FROM accounts WHERE id = 1 FOR UPDATE;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
COMMIT;

-- MySQL InnoDB: explicit locking
SELECT * FROM accounts WHERE id = 1 FOR UPDATE NOWAIT;
```

## Q32: Explain memory layout of a typical C program and why it matters
A C/C++ process memory has four segments: **Text** (read-only compiled code), **Data** (global/static initialized variables), **Heap** (dynamically allocated, grows up), **Stack** (local variables, function frames, grows down). Stack overflow occurs when recursive calls exceed the stack limit (typically 1-8 MB). Heap fragmentation causes wasted memory and slow allocations. In interviews, this comes up when discussing buffer overflows, memory leaks, or why a recursive solution crashes on large input.

```
High address
  ┌─────────────────┐
  │   Command-line   │
  │   args & env     │
  ├─────────────────┤
  │     Stack        │ ← grows down (local vars, return addrs)
  │        ↓        │
  │                 │
  │        ↑        │
  │     Heap        │ ← grows up (malloc, new)
  ├─────────────────┤
  │  BSS (uninit)   │
  ├─────────────────┤
  │  Data (init)    │
  ├─────────────────┤
  │  Text (code)    │ ← read-only
  └─────────────────┘
Low address
```

## Q33: Explain the memory hierarchy and cache locality
From fastest to slowest: registers → L1 cache (~1ns) → L2 cache (~4ns) → L3 cache (~10ns) → main RAM (~100ns) → SSD (~100μs) → HDD (~10ms). **Spatial locality**: accessing `arr[i]` means `arr[i+1]` is likely in the same cache line (64 bytes). **Temporal locality**: recently accessed data is reused. Arrays beat linked lists for iteration because of cache-friendly contiguous layout. In Python, this explains why NumPy (contiguous C arrays) is orders of magnitude faster than Python lists of lists for numerical operations.

```python
# Cache-unfriendly: linked list traversal
# Each node is a separate allocation scattered in memory

# Cache-friendly: numpy array
import numpy as np
arr = np.arange(1_000_000)  # contiguous block, prefetch-friendly
total = arr.sum()  # C loop, cache-line aligned, SIMD vectorized
```

## Q34: What is thrashing and how do you diagnose it?
Thrashing occurs when the system spends more time swapping pages in and out of memory than executing useful work. Symptoms: CPU usage drops (processes blocked on I/O), disk I/O is maxed out, system becomes unresponsive. Causes: running too many memory-intensive processes, working set exceeds physical RAM. Diagnosis: `vmstat` (check si/so columns for swap in/out), `top` (RES column shows resident memory), `free -h`. Fix: reduce concurrent processes, add RAM, optimize application memory usage, or use containers with memory limits.

```bash
# Diagnose thrashing on Linux
vmstat 1 5           # si/so columns show swap activity
free -h              # total vs available memory
top -o %MEM          # sort by memory usage
cat /proc/meminfo    # detailed memory stats
```

## Q35: What is the difference between optimistic and pessimistic locking?
**Pessimistic locking** assumes conflicts will happen: acquire a lock before reading, hold it through the write. Safe but reduces concurrency (other transactions block). Use `SELECT ... FOR UPDATE`. **Optimistic locking** assumes conflicts are rare: read without locking, check a version number or timestamp at write time, abort if the row changed. No blocking but requires retry logic. Use when contention is low (most reads, few writes). E-commerce inventory: optimistic with version column. Banking transfer: pessimistic with row locks.

```sql
-- Optimistic locking example
UPDATE products
SET stock = stock - 1, version = version + 1
WHERE id = 42 AND version = 5;
-- If 0 rows affected, someone else modified it: retry

-- Pessimistic locking example
BEGIN;
SELECT * FROM products WHERE id = 42 FOR UPDATE;
-- ... check stock, modify ...
UPDATE products SET stock = stock - 1 WHERE id = 42;
COMMIT;
```

## Q36: Explain the difference between I/O-bound and CPU-bound workloads
**I/O-bound**: the program spends most time waiting for disk, network, or database. Symptoms: high idle time, low CPU usage. Fix: async I/O, connection pooling, caching, parallel I/O (threads). **CPU-bound**: the program spends most time computing. Symptoms: high CPU usage, low I/O wait. Fix: vectorization, multi-processing, algorithmic optimization. Most web servers are I/O-bound (waiting on DB), which is why async frameworks like FastAPI handle more concurrent requests than thread-per-request models.

| Metric | I/O-Bound | CPU-Bound |
|--------|-----------|-----------|
| CPU usage | Low | High |
| I/O wait | High | Low |
| Fix | Async, pooling, caching | Multiprocessing, vectorization |
| Example | Web server hitting DB | Image processing, ML training |

## Q37: What is a file system journal and why does it exist?
A journal (or log) is a write-ahead record of changes before they are applied to the actual file system data structures. If the system crashes mid-write, the journal replays on next boot to bring the file system to a consistent state. ext4 and NTFS both use journaling. Three modes: **journal** (data + metadata journaled, safest, slowest), **ordered** (only metadata journaled, data flushed first — default on ext4), **writeback** (only metadata, no data ordering guarantee). Journaling prevents full `fsck` scans after crashes but adds write overhead.

## Q38: Explain the producer-consumer problem and solutions
One or more threads produce data, one or more threads consume it. The buffer between them has limited capacity. Solutions: **bounded buffer** with mutex + condition variables, **message queue** (Redis, RabbitMQ), **Go channels** (built-in), **Python queue.Queue** (thread-safe). The key invariant: producers must block when the buffer is full, consumers must block when empty. In distributed systems, this maps to Kafka (producer writes to topic partitions, consumer groups read).

```python
import queue, threading

buffer = queue.Queue(maxsize=10)

def producer():
    for i in range(100):
        buffer.put(i)  # blocks if full

def consumer():
    while True:
        item = buffer.get()  # blocks if empty
        print(item)
        buffer.task_done()

threading.Thread(target=producer).start()
threading.Thread(target=consumer, daemon=True).start()
```

## Q39: What is the difference between a semaphore and a mutex?
A **mutex** (mutual exclusion) allows exactly one thread to hold it at a time — binary by nature. A **semaphore** is a counter that allows N concurrent accesses. A binary semaphore (count=1) behaves like a mutex, but a counting semaphore (count=3) allows 3 threads through simultaneously. Use mutexes for protecting shared data. Use semaphores for limiting concurrency (e.g., max 10 connections to a pool, rate limiting).

```python
import threading

mutex = threading.Lock()        # binary: one at a time
semaphore = threading.Semaphore(3)  # three at a time

# Mutex: protect shared state
with mutex:
    shared_counter += 1

# Semaphore: limit concurrency
with semaphore:
    call_external_api()  # max 3 concurrent calls
```

## Q40: Explain the difference between text, binary, and object files
**Text files** store data as human-readable characters (ASCII/UTF-8), one byte per character, with line endings (\n on Unix, \r\n on Windows). Easily editable with any text editor. **Binary files** store data in raw byte format — executables, images, compressed archives. Not human-readable; byte order (endianness) matters. **Object files** (.o, .obj) are intermediate compiled output from a compiler — contain machine code, relocation tables, and symbol tables, but are not yet linked into a final executable. The linker combines object files into an executable.

| Type | Readable | Example | Line Endings |
|------|----------|---------|--------------|
| Text | Yes | .txt, .py, .csv | \n or \r\n |
| Binary | No | .exe, .png, .zip | N/A |
| Object | Partially | .o, .obj | N/A |

---

## Common Mistakes (interview killers)
1. **Saying "OSI model is obsolete"** — it's a debugging/vocabulary tool; TCP/IP is what's implemented.
2. **Mixing latency with throughput** — CDN lowers latency, not necessarily throughput.
3. **CAP = "pick 2 of 3 always"** — it's only during *partitions* that you choose; and P is non-optional in distributed systems.
4. **Claiming 401 = authorization** — wrong; 401 = authentication, 403 = authorization.
5. **Believing "exactly-once" is standard** — queues guarantee at-least-once; idempotency is the fix.
6. **No mention of caching when asked to scale reads** — every read-heavy design should surface Redis/CDN/cache invalidation.
7. **Diving into code before measuring** — debug by evidence (timings, EXPLAIN, logs), not intuition.
8. **Confusing optimistic and pessimistic locking** — optimistic = version check at write; pessimistic = lock before read.
9. **Ignoring cache locality in algorithm choice** — arrays beat linked lists for traversal due to spatial locality.
10. **Treating all workloads as CPU-bound** — most web apps are I/O-bound; async/threading helps more than multiprocessing.
11. **Not mentioning WAL when discussing durability** — write-ahead logging is how databases guarantee committed data survives crashes.
12. **Forgetting that threads share a process's address space** — this is why race conditions happen and mutexes exist.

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

## Q41: What is context switching and when does it become expensive?
Context switching is the OS saving the state of one process/thread and restoring another. The cost includes saving/restoring registers, flushing TLB entries, and potential cache pollution. Process context switches are expensive (1-10 microseconds, kernel mode required). Thread context switches within the same process are cheaper (no address space switch). Context switching becomes expensive under high concurrency: too many threads cause the system to spend more time switching than executing. This is why thread pools (bounded concurrency) outperform unbounded thread creation.

## Q42: Explain the difference between blocking and non-blocking I/O
**Blocking I/O**: the calling thread waits until the operation completes (read from socket, query DB). The thread cannot do other work while waiting. **Non-blocking I/O**: the call returns immediately with a result or "not ready" indicator. The thread must poll or use select/epoll to check readiness. Most production systems use async I/O (event loop + non-blocking sockets) to handle thousands of concurrent connections without thousands of threads. This is why FastAPI (async) handles more requests per worker than Flask (blocking).

| Type | Behavior | Thread Usage | Scale |
|------|----------|-------------|-------|
| Blocking | Waits for completion | One thread per connection | ~100s connections |
| Non-blocking | Returns immediately | Shared event loop | ~100K connections |
| Async I/O | Combines both | Few threads, cooperative | ~100K+ connections |

## Q43: What is a syscall and why does it matter in performance?
A syscall is the interface between user-space application and kernel-space OS services. Every file read, network packet, and memory allocation crosses this boundary. Syscalls are expensive: ~100-500 nanoseconds each (mode switch, parameter validation, kernel stack setup). A single HTTP request may trigger 50-200 syscalls (socket, read, write, epoll). This is why: (1) connection pooling matters (avoids repeated socket syscalls), (2) batch operations beat individual ones (fewer syscalls), and (3) io_uring (Linux) reduces syscall overhead by batching I/O in shared rings.

```bash
# Count syscalls for a simple command
strace -c ls /tmp
# Shows: 12 open, 12 read, 12 close, 1 write, etc.

# Count syscalls for an HTTP request
strace -c curl -s http://localhost:8000/health
# Shows: ~50-200 syscalls depending on TLS, keep-alive, etc.
```

## Q44: What is the difference between a race condition and a data race?
A **race condition** is a broader bug where the program's behavior depends on the timing of uncontrollable events (e.g., reading stale data from cache before DB write propagates). A **data race** is a specific type: two threads access the same memory location concurrently, at least one writes, and no synchronization exists. Data races cause undefined behavior in C/C++. In Python, the GIL prevents data races on Python objects, but race conditions still exist at the application level (check-then-act: `if item in cache: use(cache[item])` — item could be removed between check and use).

```python
# Race condition (application-level, even with GIL)
import threading
cache = {}
def get_or_compute(key):
    if key not in cache:          # check
        cache[key] = expensive(key)  # act — another thread may have set it
    return cache[key]

# Fix: use a lock or a thread-safe structure
lock = threading.Lock()
def get_or_compute_safe(key):
    with lock:
        if key not in cache:
            cache[key] = expensive(key)
        return cache[key]
```

## Q45: Explain the concept of an inode and why it matters
An inode is a data structure on disk that stores metadata about a file (permissions, owner, timestamps, pointer to data blocks) — but NOT the filename. Filenames are directory entries that map names to inode numbers. This is why: (1) you can have multiple filenames pointing to the same inode (hard links), (2) deleting a file removes the directory entry but the inode and data blocks persist until the link count hits zero, and (3) "disk full" errors can mean "no free inodes" even with free space (`df -i` checks inode usage).

```bash
# Check inode usage
df -i /var

# Find directories consuming most inodes
find /var -xdev -printf '%h\n' | sort | uniq -c | sort -rn | head -10

# Hard link: same inode, two names
ln /data/original.txt /data/alias.txt
ls -li /data/original.txt /data/alias.txt  # same inode number
```

## Q46: What is a database vs a flat file — and when is a file the right answer?
A database (PostgreSQL, MySQL, SQLite) provides: atomic transactions, concurrent access safety, indexes for fast lookups, consistency constraints, and crash durability. A flat file (JSON, CSV, log) has none of these built in — it is a single writer with read-append semantics and no conflict detection. Use a database when: multiple writers, concurrent reads, querying by arbitrary fields, integrity matters. Use a flat file when: logs, telemetry (append-only), config that a human edits, or a single-writer workload where a full re-read is acceptable. Rule of thumb: "if you need two writers, a query filter, or an atomic update, you want a database."

## Q47: How do the file system, database, and cache interact in one request?
A typical read request maps to three layers. (1) **Cache** (Redis in RAM): a hash lookup — O(1), returns instantly on hit. (2) **Database** (PostgreSQL): an index traversed to find the page, then the page is read from the OS page cache — a few milliseconds. (3) **File system / disk**: if the page isn't in the page cache, the kernel reads from SSD/HDD — the slowest step (100us-10ms). The mental model: "cache avoids the DB query; the DB's buffer pool avoids disk reads; the OS page cache avoids the disk; they form a hierarchy." This is why cache hit ratio, buffer pool size, and disk I/O are the three numbers you quote while debugging.

```
Request → Redis (RAM, µs) ──miss──→ PostgreSQL (index + buffer pool) ──miss──→ OS page cache ──miss──→ Disk
```

## Q48: What is the difference between threading, async, and multiprocessing for concurrency?
**Threads**: OS-scheduled; good for I/O concurrency; heavyweight per thread; share memory (need locks). **Async (event loop, coroutines)**: one thread, cooperative scheduling; ideal for I/O-bound at huge scale; CPU work must yield or everything stalls. **Multiprocessing**: separate processes, true parallelism (each own GIL in Python / own core in C); synchronization via IPC (queues, pipes, shared memory). Interview answer: "I/O-bound → async or threads; CPU-bound → multiprocessing (Python) or true threads (C/Rust/Go); long-running background work → a job queue (Celery/Redis)." This is the single most common architecture question in system-design rounds.

---

## Q49: Walk through what happens when you type a URL (25-second answer)
This question links every CS theme into one story. (1) Browser checks its cache, then asks the OS resolver; (2) DNS lookup (local cache → recursive resolver → root/TLD/authoritative) returns the IP; (3) TCP handshake to the IP:443; (4) TLS handshake (cert chain, ephemeral key exchange, session key); (5) HTTP request sent; (6) the server terminates TLS, the load balancer picks a healthy backend, the backend hits its cache/DB per Q47; (7) the response travels back, the browser parses HTML/CSS/JS, fetches sub-resources, and renders. Every step has a famous performance lever: DNS prefetch, keep-alive, HTTP/2 multiplexing, CDN, cached responses, database indexes.

## Q50: What are the classic CPU scheduling policies and real-world tradeoffs?
First-in-First-Out (FIFO): simple, but a long job starves short ones (convoy effect). Shortest-Job-First (SJF): minimizes average wait time but is impossible to know in advance. Round Robin with time quantum: good interactivity, bad for CPU-bound jobs if quantum too small (context-switch overhead) or too large (becomes FIFO). Priority scheduling: starvation unless aging is used. Multi-Level Feedback Queue (MLFQ, what realistic kernels use): several Round Robin queues with decreasing priority; jobs get demoted when they use their quantum, so short interactive jobs get-fast CPU and I/O-bound jobs rarely hit the slow queue. Mental model for interviews: "MLFQ approximates SJF without knowing job lengths, by observing behavior."

```bash
# Observe the real scheduler on Linux
ps -eo pid,pri,nice,stat,comm --sort=-pri | head -10

# Renice a CPU-heavy process
sudo renice -n -5 -p 1234
```

## Q51: Why do databases use B+ trees for indexes instead of arrays or binary trees?
An index must support range scans, ordered lookup, and page-aligned storage on disk. A sorted array gives O(log n) find but O(n) insert (moving elements). A binary tree gives O(log n) inserts but terrible disk locality (one node per 8-byte pointer, deep tree = many disk reads). A B+ tree solves both: every internal node holds hundreds of keys (one node = one disk page of ~4-16KB), so a few hundred million rows need only 2-4 levels; all data lives in the leaf pages which are sorted and linked for range scans. The answer that impresses: "B+ trees minimize the number of disk page reads — the constant factor in database performance is I/O, not CPU, so a fat branching factor of ~500 beats a skinny binary tree's log depth of 30."

```sql
-- See the index in action
EXPLAIN ANALYZE SELECT * FROM orders WHERE user_id = 42 ORDER BY created_at;

-- Index structure concept (branching factor ~500 means depth 3 holds 125M+ rows)
-- level 1 (root): 1 page, ~500 keys
-- level 2: 500 pages, ~250K keys
-- level 3 leaves: 250K pages, ~125M rows — 3 disk reads per lookup
```

## Q52: What is an LSM tree, and why do NoSQL databases like Cassandra use them?
Log-Structured Merge trees trade reads for writes: new writes go to an in-memory memtable (a sorted structure), and when it fills, it is flushed to disk as a sorted SSTable — no random writes, pure sequential append, great write throughput. Reads check memtable, then query multiple SSTables (recent to old), sometimes via Bloom filters (per-SSTable "does key possibly exist?" in ~1 byte/key). Background compaction merges SSTables to bound the number of files. The tradeoff: writes are fast but reads can touch several SSTables (amplification), so they need a Bloom filter + caching. Mental model: "Postgres B+ tree = read-optimized; Cassandra LSM = write-optimized. Choose based on your workload shape."

```
memtable (sorted, RAM)  --flush-->  SSTable 0  --compact-->  SSTable N (merged, sorted)
        ^                                     |
        | writes (append-only WAL first)      v
                                       Bloom filter per SSTable
```

## Q53: What is a cache stampede and how do you prevent it?
A cache stampede (thundering herd): a hot cache key expires, and thousands of concurrent requests all miss the cache and hammer the database simultaneously — the DB crashes, the cache stays empty, and the miss storm compounds. Three standard defenses. (1) **Locks/key-based deduplication**: only one request recomputes, others wait and read the fresh value (in Redis: `SET key value NX EX ttl` — only the winner writes; losers read after). (2) **Early/soft expiration**: refresh at 90% of TTL instead of the expiry moment, or use a background refresh to the DB layer. (3) **Jittered TTLs**: add random ±30% to TTL so many keys sharing a TTL don't expire as one synchronized wave. Interview answer ends with: "always reason about what happens at TTL boundaries — that is where distributed systems break."

```python
def get_user(user_id):
    key = f"user:{user_id}"
    val = cache.get(key)
    if val:
        return val
    # cache stampede risk here — every miss tries to recompute
    val = db.fetch_user(user_id)
    cache.set(key, val, ex=600)
    return val

# Fix: single-flight via lock, jittered TTL
import time, random
val = cache.get(key)
if not val:
    if cache.set(f"lock:{key}", 1, nx=True, ex=5):
        val = db.fetch_user(user_id)
        cache.set(key, val, ex=600 + random.randint(-90, 90))
        cache.delete(f"lock:{key}")
    else:
        time.sleep(0.05)      # another worker is recomputing
        val = cache.get(key)
```

## Summary

Core CS fundamentals span hardware-to-application layers: memory hierarchy and cache locality drive algorithm performance, process/thread models define concurrency boundaries, and networking protocols (TCP, TLS, DNS) underpin every distributed system. Database concepts (ACID, indexing, locking) and distributed systems theory (CAP, sagas, idempotent messaging) are the most commonly tested topics in placement interviews. The newer additions (context switching costs, blocking vs non-blocking I/O, syscalls, race conditions vs data races, inodes) test the deeper understanding that separates placement-ready candidates from surface-level rote memorizers.

## Key Takeaways

- Know the memory hierarchy and why cache-friendly data structures (arrays over linked lists) perform better.
- Understand process vs thread, mutex vs semaphore, and optimistic vs pessimistic locking.
- CAP theorem is a partition-time tradeoff, not a permanent architecture choice.
- 401 = unauthenticated, 403 = unauthorized; TLS uses asymmetric for handshake, symmetric for data.
- At-least-once delivery + idempotent consumers is the practical gold standard for reliable messaging.
- Always measure before optimizing: `EXPLAIN`, `curl -w`, `vmstat`, profiling tools.
- Monolith-first is the right default; split into microservices only when scaling pressure demands it.
- Context switching and syscalls are the hidden costs of naive concurrency — bound your thread pools and batch your I/O.
- The URL-journey story (DNS → TCP → TLS → LB → cache → DB) ties networking, OS, and databases into one mental model.
- Scheduling answers should reference MLFQ and aging; it shows you know real kernels, not just textbook algorithms.
- B+ tree (read-optimized databases) vs LSM tree (write-optimized NoSQL) is the index-structure debate; tie it to your workload.
- Bloom filters make "does this key possibly exist" cheap — why they power Cassandra and caches.

---

## Next
Review the deep dives in `00-core-cs/books/os-interview-book.md` and `networks-interview-book.md` for worked examples, then practice the system-design Q&As in `system-design-qa.md` — the pair makes a complete core-CS + systems placement loop.
