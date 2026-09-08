# Python Multithreading & Concurrency Interview Q&A

> 15 questions covering threading, multiprocessing, asyncio, GIL, and real-world patterns.

---

## Q1: What is the GIL and why does it matter?

The Global Interpreter Lock (GIL) is a mutex that allows only ONE thread to execute Python bytecode at a time, even on multi-core machines.

**Impact:** CPU-bound threads don't get true parallelism. Two threads computing fibonacci won't run faster than one.

**When GIL doesn't matter:** I/O-bound tasks (network calls, file reads, database queries) release the GIL during waits, so threads can run concurrently.

**Workarounds:** Use multiprocessing for CPU-bound, asyncio for I/O-bound, or C extensions (NumPy releases GIL for array ops).

---

## Q2: threading vs multiprocessing vs asyncio?

| Approach | Best for | Spawns | Memory | GIL |
|----------|----------|--------|--------|-----|
| threading | I/O-bound | OS threads | Shared | Holds GIL |
| multiprocessing | CPU-bound | Processes | Separate | Separate GIL per process |
| asyncio | High-concurrency I/O | Single thread coroutines | Minimal | N/A (single-threaded) |

**Rule of thumb:**
- Thousands of network requests -> asyncio
- Image/video processing -> multiprocessing
- Simple background tasks -> threading

---

## Q3: How do you create and manage threads in Python?

```python
import threading
from concurrent.futures import ThreadPoolExecutor

# Simple thread
t = threading.Thread(target=worker, args=(arg1,))
t.start()
t.join()

# Thread pool (preferred)
with ThreadPoolExecutor(max_workers=10) as executor:
    futures = [executor.submit(fetch_url, url) for url in urls]
    for f in futures:
        print(f.result())
```

**Thread safety:** Use threading.Lock() to protect shared state:

```python
lock = threading.Lock()
with lock:
    counter += 1
```

---

## Q4: How does asyncio work?

Single-threaded concurrency using an event loop and coroutines.

```python
import asyncio

async def fetch(url):
    await asyncio.sleep(1)
    return f"Done {url}"

async def main():
    results = await asyncio.gather(
        fetch("a.com"), fetch("b.com")
    )

asyncio.run(main())
```

**Key concepts:**
- `async def` defines coroutine
- `await` yields control back to event loop
- `asyncio.gather()` runs multiple coroutines concurrently

---

## Q5: What is a race condition and how do you prevent it?

When two threads access shared data simultaneously and the result depends on timing.

```python
# RACE CONDITION
counter = 0
# Thread A reads counter (0), Thread B reads counter (0)
# Both write 1 -- should be 2!

# FIX: use a lock
lock = threading.Lock()
with lock:
    counter += 1
```

**Common race conditions:**
- Check-then-act (TOCTOU): if key not in dict: dict[key] = value
- Iterator invalidation: modifying a list while iterating
- File write interleaving: two threads writing to the same file

---

## Q6: What is a deadlock and how do you avoid it?

Two threads each holding a lock the other needs.

```python
lock_a = threading.Lock()
lock_b = threading.Lock()
# Thread 1: acquires lock_a, then tries lock_b
# Thread 2: acquires lock_b, then tries lock_a
# Both wait forever
```

**Prevention:**
1. Always acquire locks in the same order
2. Use lock.acquire(timeout=5)
3. Use threading.RLock() (reentrant lock)
4. Use concurrent.futures instead of manual locks

---

## Q7: Explain Python's concurrent.futures module

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# Thread pool (I/O-bound)
with ThreadPoolExecutor(max_workers=20) as executor:
    for future in executor.map(fetch_url, urls):
        print(future)

# Process pool (CPU-bound)
with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(cpu_heavy_task, data))
```

**Benefits:** Context manager cleanup, as_completed() for streaming, map() for ordered results.

---

## Q8: Producer-consumer pattern with Queue

```python
import queue
import threading

q = queue.Queue()

def producer():
    for i in range(100):
        q.put(i)
    q.put(None)

def consumer():
    while True:
        item = q.get()
        if item is None:
            break
        process(item)

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
p.start(); c.start()
c.join()
```

---

## Q9: How do you handle exceptions in threads?

Threads silently swallow exceptions. Use concurrent.futures:

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = {executor.submit(task, arg): arg for arg in args}
    for future in as_completed(futures):
        try:
            result = future.result()
        except Exception as e:
            print(f"Task failed: {e}")
```

---

## Q10: What are daemon threads?

Daemon threads die when all non-daemon threads exit.

```python
t = threading.Thread(target=background_task, daemon=True)
t.start()
```

Non-daemon (default): join() must be called or program hangs.
Daemon: Program exits even if thread is running.

---

## Q11: How do you profile multithreaded code?

```python
import cProfile
cProfile.run('my_function()', sort='cumtime')
```

Tools: cProfile (CPU), line_profiler (per-line), memory_profiler (memory), py-spy (sampling).

---

## Q12: What is an event loop?

Event loop runs coroutines, handles I/O events, schedules callbacks.

```python
import asyncio

async def main():
    await asyncio.gather(fetch("a.com"), fetch("b.com"))

asyncio.run(main())
```

Python 3.10+: asyncio.run() handles loop creation/cleanup.

---

## Q13: Thread-safe state sharing

```python
from threading import Lock, Condition, Event, Semaphore
import queue

# Use threading primitives
lock = threading.Lock()
semaphore = threading.Semaphore(5)

# Or use queue.Queue (thread-safe by design)
q = queue.Queue()
q.put(data)
data = q.get()

# Best: avoid sharing state, use message passing
```

---

## Q14: asyncio vs threading for network I/O?

**Threading:** Each connection needs ~8MB stack. 1000 connections = ~8GB RAM.
**asyncio:** All connections share one thread (~few KB). 1000 connections = ~few MB.

asyncio wins for high-concurrency I/O. Threading wins when calling blocking C libraries.

---

## Q15: Build a connection pool (real-world pattern)

```python
import asyncio

class ConnectionPool:
    def __init__(self, host, port, max_size=10):
        self.semaphore = asyncio.Semaphore(max_size)
        self.pool = asyncio.Queue()

    async def acquire(self):
        if not self.pool.empty():
            return self.pool.get_nowait()
        conn = await self._create_connection()
        await self.semaphore.acquire()
        return conn

    async def release(self, conn):
        await self.pool.put(conn)
        self.semaphore.release()

    async def execute(self, sql):
        conn = await self.acquire()
        try:
            return await conn.query(sql)
        finally:
            await self.release(conn)
```

**Key points:** Semaphore limits max connections, Queue provides pooling.

---

## Q16: Thread-local data — when is it useful? (vs the GIL)

`threading.local()` gives each thread its own copy of an attribute — no locks needed because there's no sharing.

```python
import threading

ctx = threading.local()

def worker(user_id):
    ctx.user = user_id          # per-thread, invisible to other threads
    do_request()

# Great for: per-request request-id, DB connections, caches
```

**Interview angle:** Web frameworks (Flask's `g`, FastAPI's contextvars) use thread-locals / contextvars so each request carries its own state without passing args through every function. In asyncio the equivalent is `contextvars` (1 call per task, automatic across awaits).

---

## Q17: What is the difference between `ThreadPoolExecutor` and raw `threading.Thread`?

| | `threading.Thread` | `ThreadPoolExecutor` |
|---|---|---|
| N tasks vs N threads | 1 thread per task (unbounded!) | fixed pool, tasks queued |
| Creation cost | paid per task | paid once |
| Result capture | manual (list + join) | `future.result()` |
| Exceptions | silent, need manual capture | re-raised at `.result()` |
| Cleanup | manual `join()` | context manager |

Layperson framerate analogy: raw threads = hire a new employee per task; a pool = a fixed team taking tasks off a single inbox.

---

## Q18: How do you handle thousands of WebSocket or DB connections?

Never one thread per connection. Three real answers:

1. **asyncio** — single-threaded event loop multiplexing I/O (Uvicorn, FastAPI).
2. **Evented / non-blocking** — epoll/kqueue in the runtime (Node, nginx, asyncio's selector loop).
3. **Process + thread pools tuned** — Gunicorn workers (each a process with a fixed thread pool) with worker count ≈ cores.

The mental model interviewers want: the cost that scales is the *blocking wait*, not the connection — so collapse waits into the event loop.

---

## Q19: What is a coroutine and how is it different from a thread?

A coroutine is a function that can be **suspended and resumed** — it yields control at each `await`, and the event loop decides when to come back:

```python
async def fetch(url):
    data = await http_get(url)   # suspends here — thread is NOT blocked
    return parse(data)
```

Compare with threads: even while waiting, a thread occupies an OS thread, its stack (≈8 MB that allocation can be, though lazily mapped), and scheduler slots. Coroutines are single-threaded cooperative multitasking — cheap (thousands fit on one thread), but you must never `time.sleep()` or block — use `await asyncio.sleep()`.

---

## Q20: Lock-free programming & atomic operations in Python

There are no lock-free atomics for pure-Python object state, but two primitives make certain patterns safe:

```python
# 1. Objects whose mutation IS atomic (single reference op)
from itertools import count
id_gen = count(1)                 # safe: next() is atomic in C
counter = threading.local()       # safe: no shared state

# 2. GIL as an accidental mutex — 'append'/'list[0]' are atomic enough
#    for simple counter increments in CPython (not portable!, avoid claiming this
#    unless you mention the GIL caveat)
```

**Better interview answer:** "For correctness you use locks or `queue.Queue`; for lock-free algorithms you drop to C/C++ with CAS (compare-and-swap), which is how Rust and Go build wait-free structures. Python's GIL makes some ops look atomic, but I never rely on it."

---

## Q21: asyncio primitives that mirror threading

```python
import asyncio

# Lock
lock = asyncio.Lock()
async with lock:
    ...

# Semaphore — limit concurrent downloads to 5
sem = asyncio.Semaphore(5)
async def limited(url):
    async with sem:
        return await fetch(url)

# Event — signal between tasks
ready = asyncio.Event()
await ready.wait()

# Queue — the asyncio producer-consumer
queue = asyncio.Queue(maxsize=100)
await queue.put(item); item = await queue.get()

# Timeouts — THE most important for interviews
try:
    result = await asyncio.wait_for(api_call(), timeout=3)
except asyncio.TimeoutError:
    ...
```

---

## Q22: What is a "blocking call" and why do you avoid it in asyncio?

A blocking call returns control to the OS and keeps the (single) thread busy — so while one coroutine is blocked, every other coroutine starves:

```python
async def bad():
    time.sleep(1)      # ❌ busyloop event loop for 1 second
    requests.get(url)  # ❌ thread blocked on socket — all coroutines stall

async def good():
    await asyncio.sleep(1)                    # ✅ yields to loop
    data = await asyncio.to_thread(req.get, url)  # ✅ run blocking in a wart thread
```

Interviewers love this: **"Why is calling `requests.get` inside an async function a bug?"** Answer: it blocks the event loop → all concurrent tasks freeze. Fixes: `asyncio.to_thread` / `loop.run_in_executor` / use `aiohttp`/httpx async client.

---

## Q23: What is the correct number of worker threads / processes?

- **CPU-bound (processes):** `os.cpu_count()` workers (plus a little for OS noise). Oversubscribing adds context-switch pain.
- **I/O-bound (threads):** not CPU-limited — bounded by upstream rate limits, DB pool size, and memory. Rule of thumb 2×–10× cores, but really: **match the external bottleneck** (e.g., DB max_connections).
- **asyncio:** one loop is enough for I/O; scale processes by cores when the workload mixes CPU.

Formula to say out loud: "size by the *bottleneck resource* — for I/O that's RTT × concurrency budget; for CPU it's cores."

---

## Q24: Real scenario — you need this pattern promise

A rate-limited third-party API, 100k URLs, max 10 concurrent, must be fast and never fail the program:

```python
import asyncio

async def fetch_with_limit(url, sem, session):
    async with sem:
        for attempt in range(3):
            try:
                async with session.get(url, timeout=5) as r:
                    return r.status
            except Exception:
                if attempt == 2:
                    raise
                await asyncio.sleep(2 ** attempt)   # backoff

async def main(urls):
    sem = asyncio.Semaphore(10)
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_with_limit(u, sem, session) for u in urls]
        return await asyncio.gather(*tasks, return_exceptions=True)
```

This one answer covers semaphores, timeouts, retries, backoff, gather, and exception hygiene — a complete senior-ish response.

---

## Common Mistakes (what trips candidates)

1. **Saying the GIL means "threads are useless."** Threads still win for I/O (locks/GIL is released during waits). Say: "GIL serializes *bytecode*, but I/O releases it."
2. **Using `lock.acquire()` without `finally`.** An exception before `release()` leaves the lock held forever — deadlock. Always `with lock:`.
3. **`queue.Queue.get()` in a producer-only script** — blocks forever. Pass `None` / sentinel, or use timeout.
4. **`import time` in asyncio code** — blocks the whole loop. Prefer `await asyncio.sleep()`.
5. **Creating one thread per task for 10k tasks** — memory + scheduler pressure. Use pools.
6. **Mixing thread and asyncio locks** — `threading.Lock` is not awaitable; `asyncio.Lock` must be used with `async with`. They do not interoperate.
7. **Believing `counter += 1` is atomic** — it's read-modify-write; two threads can both read the old value (race). Lock it.
8. **Deadlock from lock ordering** — always acquire locks in the same global order, or use a single lock, or timeouts.

---

## Chapter Quiz (5 MCQ)

1. Which approach gives true parallelism for CPU-bound work in CPython?
   a) threading  b) multiprocessing  c) asyncio (single-threaded)  d) threads with higher priority
   **Answer: b**

2. `await asyncio.sleep(1)`:
   a) blocks the whole process  b) yields control to the event loop  c) spawns a thread  d) raises an error
   **Answer: b**

3. The GIL is released during:
   a) heavy Python loops  b) I/O waits (network/file/socket)  c) list comprehensions  d) dict lookups
   **Answer: b**

4. Which is the correct way to limit concurrency in asyncio?
   a) `asyncio.Semaphore(5)`  b) `threading.Lock()`  c) `queue.Queue()`  d) `time.sleep(1)`
   **Answer: a**

5. A deadlock occurs when:
   a) one thread waits for a lock forever that no one releases because owners each wait on each other's lock  b) a thread crashes  c) the GIL blocks  d) daemon threads exit
   **Answer: a**

---

## Next
Combine this with the **DSA patterns** and **DBMS** interview books, then practice the OS scheduling + networking worked problems from `00-core-cs/books/` for a complete core-CS placement loop.
