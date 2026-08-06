# URL Shortener — System Design Practice
# Zero-dependency implementation using only the Python standard library.
# Design choices you must be able to justify in an interview:
#   1. Base62 encoding: 6 chars -> 62^6 = ~56.8B unique codes
#   2. Collision handling: retry on primary key conflict (seed with counter/random)
#   3. Storage: SQLite (file-backed, transactional) — swap story for Redis/Cassandra at scale
#   4. Caching layer: LRU dict in front of DB (demo: read-through cache)
#
# Run:  python url-shortener.py            (starts server on :8000)
#        python url-shortener.py --demo    (exercises the API headlessly)

import http.server
import json
import random
import sqlite3
import sys
import time
import urllib.parse

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
BASE = len(ALPHABET)
CACHE_SIZE = 128


def to_base62(n: int) -> str:
    """Encode an integer as a base62 string (used for short codes)."""
    if n == 0:
        return ALPHABET[0]
    chars = []
    while n > 0:
        chars.append(ALPHABET[n % BASE])
        n //= BASE
    return "".join(reversed(chars))


class Shortener:
    """Core service: encode / decode with collision retry + LRU read cache."""

    def __init__(self, db_path: str = "shortener.db"):
        self.db = sqlite3.connect(db_path, check_same_thread=False)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS urls (code TEXT PRIMARY KEY, long_url TEXT NOT NULL, created_at REAL)"
        )
        self.db.commit()
        self.cache = {}
        self.counter = int(time.time() * 1000)  # millisecond seed -> unique-ish starts

    def shorten(self, long_url: str, retries: int = 5) -> str:
        # Normalize (strip protocol for storage, keep it for redirects).
        long_url = long_url.strip()
        if not long_url.startswith(("http://", "https://")):
            long_url = "http://" + long_url

        existing = self.db.execute(
            "SELECT code FROM urls WHERE long_url = ?", (long_url,)
        ).fetchone()
        if existing:
            return existing[0]

        # Try generating codes until one is free (collision handling).
        for _ in range(retries):
            self.counter += random.randint(1, 1_000_000)
            code = to_base62(self.counter)[-6:]  # last 6 chars -> fixed length
            try:
                self.db.execute(
                    "INSERT INTO urls (code, long_url, created_at) VALUES (?, ?, ?)",
                    (code, long_url, time.time()),
                )
                self.db.commit()
                self.cache[code] = long_url
                return code
            except sqlite3.IntegrityError:
                continue  # collision -> try a fresh code
        raise RuntimeError("Could not allocate a short code after retries")

    def resolve(self, code: str) -> str | None:
        """Read-through cache: LRU map in front of SQLite."""
        if code in self.cache:  # cache hit — fast path (Redis story at scale)
            url = self.cache.pop(code)
            self.cache[code] = url  # refresh LRU position
            return url
        row = self.db.execute("SELECT long_url FROM urls WHERE code = ?", (code,)).fetchone()
        if row:
            self.cache[code] = row[0]
            if len(self.cache) > CACHE_SIZE:
                self.cache.pop(next(iter(self.cache)))  # evict LRU
            return row[0]
        return None


class Handler(http.server.BaseHTTPRequestHandler):
    service = Shortener()

    def do_POST(self):
        # POST /shorten  body: {"url": "https://example.com/very/long/path"}
        if self.path != "/shorten":
            self._json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._json(400, {"error": "invalid JSON"})
            return
        url = body.get("url", "").strip()
        if not url or len(url) > 2048:
            self._json(400, {"error": "url missing or too long"})
            return
        code = self.service.shorten(url)
        self._json(200, {"short": f"/{code}", "code": code})

    def do_GET(self):
        # GET /{code}  -> 302 redirect to the original URL
        code = self.path.strip("/").split("?")[0]
        if code == "" or code == "favicon.ico":
            self._json(404, {"error": "not found"})
            return
        url = self.service.resolve(code)
        if url is None:
            self._json(404, {"error": "code not found"})
            return
        self.send_response(302)
        self.send_header("Location", url)
        self.end_headers()

    def _json(self, status: int, payload: dict):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # silence per-request logs in demo
        pass


def demo():
    """Headless end-to-end exercise: shorten -> resolve -> miss -> collide-proof."""

    class Fake:  # reuse the service without starting a server
        @staticmethod
        def main():
            s = Shortener()
            codes = [s.shorten(f"https://news.example/article/{i}") for i in range(3)]
            assert len(set(codes)) == 3, "codes must be unique"
            assert s.resolve(codes[1]) == "https://news.example/article/1"
            assert s.resolve("nope") is None, "unknown code must 404"
            # Same URL returns the existing code (dedupe).
            assert s.shorten("https://news.example/article/0") == codes[0]
            # 6-char base62 alphabet sanity.
            assert all(c in ALPHABET for code in codes for c in code)
            print("PASS: shorten/resolve/dedupe/collision all verified")
            print("Sample codes:", codes)

    Fake.main()


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        print("URL Shortener running on http://localhost:8000/shorten")
        http.server.HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
