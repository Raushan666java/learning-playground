"""
Practice 1: Thread Pool Web Scraper
Fetch 20 URLs concurrently using ThreadPoolExecutor.
Compare serial vs parallel execution time.
"""
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.request

URLS = [
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
] * 4  # 20 URLs total, each takes 1 second


def fetch_url(url: str) -> dict:
    """Fetch a URL and return status info."""
    start = time.time()
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            data = resp.read()
            return {
                "url": url,
                "status": resp.status,
                "size": len(data),
                "time": round(time.time() - start, 2),
            }
    except Exception as e:
        return {"url": url, "error": str(e), "time": round(time.time() - start, 2)}


def serial_fetch(urls: list[str]) -> list[dict]:
    results = []
    for url in urls:
        results.append(fetch_url(url))
    return results


def parallel_fetch(urls: list[str], max_workers: int = 10) -> list[dict]:
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_url = {executor.submit(fetch_url, url): url for url in urls}
        for future in as_completed(future_to_url):
            results.append(future.result())
    return results


if __name__ == "__main__":
    print("=== Serial Fetch ===")
    start = time.time()
    serial_results = serial_fetch(URLS)
    serial_time = time.time() - start
    print(f"Time: {serial_time:.2f}s")
    print(f"Success: {sum(1 for r in serial_results if 'status' in r)}/{len(URLS)}")

    print("\n=== Parallel Fetch (10 workers) ===")
    start = time.time()
    parallel_results = parallel_fetch(URLS, max_workers=10)
    parallel_time = time.time() - start
    print(f"Time: {parallel_time:.2f}s")
    print(f"Success: {sum(1 for r in parallel_results if 'status' in r)}/{len(URLS)}")

    print(f"\nSpeedup: {serial_time/parallel_time:.1f}x")
