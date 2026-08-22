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
