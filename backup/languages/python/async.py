"""
languages/python/async.py — Async Python Starter
Run:  python languages/python/async.py

Why async matters for AI engineers: every LLM/RAG API call is IO-bound.
Async lets you fire 5 API requests concurrently in the time a sync code
takes for 1. Covers: coroutines, event loop, asyncio.gather, timeout,
semaphores, practical httpx pattern. Run it, then rewrite from memory.

If httpx isn't installed:  pip install httpx
"""

import asyncio
import time

# =====================================================
# SECTION 1: Sync vs Async — the problem
# =====================================================

def io_task_sync(label, delay):
    """Simulate an IO-bound call (API/DB/file)."""
    time.sleep(delay)
    return f"[sync] {label} done ({delay}s)"

def run_sync():
    start = time.perf_counter()
    results = [io_task_sync(f"call-{i}", 0.5) for i in range(4)]
    elapsed = time.perf_counter() - start
    print(f"\n=== Sync (sequential) ===")
    for r in results:
        print(f"  {r}")
    print(f"  total: {elapsed:.2f}s  (4 x 0.5s = 2.0s)")

# =====================================================
# SECTION 2: Async basics — coroutines + event loop
# =====================================================

async def io_task_async(label, delay):
    """async def -> coroutine (nothing runs until awaited)."""
    await asyncio.sleep(delay)        # non-blocking sleep
    return f"[async] {label} done ({delay}s)"

async def run_async():
    start = time.perf_counter()

    # gather() runs them all concurrently on one thread
    results = await asyncio.gather(
        io_task_async("call-0", 0.5),
        io_task_async("call-1", 0.5),
        io_task_async("call-2", 0.5),
        io_task_async("call-3", 0.5),
    )
    elapsed = time.perf_counter() - start
    print("\n=== Async (concurrent with gather) ===")
    for r in results:
        print(f"  {r}")
    print(f"  total: {elapsed:.2f}s  (4 x 0.5s, but all run in parallel)")

# =====================================================
# SECTION 3: Task groups — structured concurrency
# =====================================================

async def run_task_groups():
    """Python 3.11+ TaskGroup is the modern alternative to gather()."""
    start = time.perf_counter()
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(io_task_async("alpha", 0.3))
        task2 = tg.create_task(io_task_async("beta",  0.4))
        task3 = tg.create_task(io_task_async("gamma", 0.2))

    elapsed = time.perf_counter() - start
    print(f"\n=== TaskGroup (Python 3.11+) ===")
    print(f"  results: {task1.result()}, {task2.result()}, {task3.result()}")
    print(f"  total:   {elapsed:.2f}s   (max latency of the three)")

# =====================================================
# SECTION 4: Timeout — don't let one slow call block everything
# =====================================================

async def slow_api():
    await asyncio.sleep(5)
    return "slow response"

async def run_timeout():
    print("\n=== Timeout (first-or-fail) ===")
    try:
        result = await asyncio.wait_for(slow_api(), timeout=1.0)
        print(f"  result: {result}")
    except asyncio.TimeoutError:
        print("  timed out after 1s — the call was too slow, moving on")

# =====================================================
# SECTION 5: Semaphore — rate-limiting concurrent calls
# =====================================================

semaphore = asyncio.Semaphore(3)   # max 3 concurrent calls

async def rate_limited_call(i):
    async with semaphore:
        print(f"  [sem] call-{i} started")
        await asyncio.sleep(0.3)
        print(f"  [sem] call-{i} done")
        return f"call-{i} ok"

async def run_semaphore():
    print("\n=== Semaphore (max 3 concurrent) ===")
    start = time.perf_counter()
    # fire 10 calls — only 3 run at a time
    await asyncio.gather(*(rate_limited_call(i) for i in range(10)))
    elapsed = time.perf_counter() - start
    print(f"  10 calls, 3 at a time, 0.3s each -> {elapsed:.2f}s total")

# =====================================================
# SECTION 6: Practical pattern — concurrent LLM API calls
# =====================================================

async def call_llm(prompt: str, latency: float = 0.2) -> dict:
    """Fake LLM call. In production: httpx.AsyncClient.post(...)."""
    await asyncio.sleep(latency)
    return {"prompt": prompt[:20], "response": f"LLM answer to '{prompt[:30]}...'"}

async def run_llm_batch():
    """Fan-out: many LLM calls concurrently, fan-in: collect results."""
    print("\n=== Concurrent LLM calls (fan-out/fan-in) ===")
    prompts = [
        "What is RAG?",
        "Explain LangGraph",
        "Compare LoRA vs QLoRA",
        "What is MCP?",
        "Design a URL shortener",
    ]
    start = time.perf_counter()
    results = await asyncio.gather(*(call_llm(p) for p in prompts))
    elapsed = time.perf_counter() - start
    for r in results:
        print(f"  {r['response']}")
    print(f"  5 LLM calls in {elapsed:.2f}s  (sequential would be 1.0s)")

# =====================================================
# SECTION 7: Async HTTP with httpx (production pattern)
# =====================================================

async def fetch_url(client, url: str) -> dict:
    """One async HTTP call — used inside an AsyncClient context manager."""
    try:
        resp = await client.get(url, timeout=5.0)
        return {"url": url, "status": resp.status_code, "length": len(resp.text)}
    except Exception as e:
        return {"url": url, "error": str(e)[:60]}

async def run_httpx_demo():
    try:
        import httpx
    except ImportError:
        print("\n=== httpx demo skipped (pip install httpx)")
        return

    print("\n=== Async HTTP (httpx) ===")
    async with httpx.AsyncClient() as client:
        start = time.perf_counter()
        results = await asyncio.gather(
            fetch_url(client, "https://httpbin.org/get"),
            fetch_url(client, "https://httpbin.org/delay/1"),
            fetch_url(client, "https://httpbin.org/status/404"),
        )
        elapsed = time.perf_counter() - start
        for r in results:
            print(f"  {r}")
        print(f"  3 async requests in {elapsed:.2f}s")

# =====================================================
# SECTION 8: A common bug — forgetting await
# =====================================================

async def buggy():
    """Shows the classic 'coroutine was never awaited' mistake."""
    print("\n=== Common bug: forgetting await ===")
    result = io_task_async("test", 0.1)   # WRONG: no await -> coroutine object
    print(f"  type(result) = {type(result).__name__}  <-- BUG, not a string!")
    result = await io_task_async("test", 0.1)   # CORRECT
    print(f"  type(result) = {type(result).__name__}  <-- now it's a str")

# =====================================================
# SECTION 9: Running it all
# =====================================================

async def main():
    run_sync()                    # sync first so comparison is clear
    await run_async()
    await run_task_groups()
    await run_timeout()
    await run_semaphore()
    await run_llm_batch()
    await run_httpx_demo()
    await buggy()

if __name__ == "__main__":
    asyncio.run(main())
    print("\nAsync basics done. You're ready for FastAPI + async agents.")