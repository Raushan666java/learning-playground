"""Indexing lab: measure it, do not guess.

Run:  python "12-system-design/code/indexing_lab.py"

This is the second highest-yield backend interview topic after concurrency, and
the one most people answer with folklore ("just add an index"). Everything below
is measured on 200,000 rows, in your own process, in a few seconds.

What it proves, in order:

  1. A query without an index reads every row.     -> SCAN
  2. The same query with an index reads a few.     -> SEARCH ... USING INDEX
  3. A composite index only helps its leftmost column first.
  4. LIKE '%x' and functions on a column cannot use an index.
  5. A covering index avoids the trip back to the table.
  6. Every index you add is paid for on every write.

The last one is the one interviewers use to separate people who memorised
"add an index" from people who have actually run a database.
"""

from __future__ import annotations

import sqlite3
import statistics
import tempfile
import time
from pathlib import Path

ROWS = 200_000
COUNTRIES = ["IN", "US", "GB", "DE", "BR"]
STATUSES = ["active", "trial", "cancelled"]


def fresh_db() -> str:
    return str(Path(tempfile.mkdtemp(prefix="indexlab-")) / "app.db")


def build(path: str, rows: int = ROWS, indexes: list[str] | None = None) -> None:
    conn = sqlite3.connect(path)
    conn.execute(
        """CREATE TABLE users (
               id         INTEGER PRIMARY KEY,
               email      TEXT NOT NULL,
               country    TEXT NOT NULL,
               status     TEXT NOT NULL,
               created_at TEXT NOT NULL
           )"""
    )
    for ddl in indexes or []:
        conn.execute(ddl)

    conn.executemany(
        "INSERT INTO users (email, country, status, created_at) VALUES (?, ?, ?, ?)",
        (
            (
                f"user{i}@example.com",
                COUNTRIES[i % len(COUNTRIES)],
                STATUSES[(i // 7) % len(STATUSES)],
                f"2026-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}",
            )
            for i in range(rows)
        ),
    )
    conn.commit()
    conn.close()


def plan(conn: sqlite3.Connection, sql: str, params: tuple = ()) -> str:
    """What the query planner says it will do."""
    rows = conn.execute("EXPLAIN QUERY PLAN " + sql, params).fetchall()
    return " | ".join(str(row[3]) for row in rows)


def timed(conn: sqlite3.Connection, sql: str, params: tuple = (), runs: int = 5) -> float:
    """Median wall time in milliseconds, after a warm-up run."""
    conn.execute(sql, params).fetchall()
    samples = []
    for _ in range(runs):
        started = time.perf_counter()
        conn.execute(sql, params).fetchall()
        samples.append((time.perf_counter() - started) * 1000)
    return statistics.median(samples)


def show(label: str, sql: str, plan_text: str, ms: float) -> None:
    print(f"   {label:<38} {ms:9.3f} ms   {plan_text}")


def main() -> None:
    print("=" * 92)
    print(f" indexing lab - {ROWS:,} rows")
    print("=" * 92)

    # ------------------------------------------------------------------
    print("\n 1-2. the same query, before and after an index\n")
    path = fresh_db()
    build(path)
    conn = sqlite3.connect(path)

    q = "SELECT id, email FROM users WHERE email = ?"
    args = ("user150000@example.com",)
    show("no index", q, plan(conn, q, args), timed(conn, q, args))

    conn.execute("CREATE INDEX idx_users_email ON users(email)")
    show("with index on email", q, plan(conn, q, args), timed(conn, q, args))

    # ------------------------------------------------------------------
    print("\n 3. composite indexes only help from the left\n")
    conn.execute("CREATE INDEX idx_users_country_status ON users(country, status)")

    left = "SELECT id FROM users WHERE country = ? AND status = ?"
    show("country + status (leftmost both)",
         left, plan(conn, left, ("IN", "active")),
         timed(conn, left, ("IN", "active")))

    right = "SELECT id FROM users WHERE status = ?"
    show("status alone (cannot seek)",
         right, plan(conn, right, ("active",)),
         timed(conn, right, ("active",)))

    print("\n   -> an index on (country, status) cannot be *seeked* for status alone,")
    print("      so it walks the entire index instead. It is still a full scan - just")
    print("      of a narrower structure than the table. Order composite columns by")
    print("      how your queries actually filter.\n")

    # ------------------------------------------------------------------
    print(" 4. patterns that defeat an index entirely\n")

    like = "SELECT id FROM users WHERE email LIKE ?"
    show("LIKE '%@example.com'", like, plan(conn, like, ("%150000@example.com",)),
         timed(conn, like, ("%150000@example.com",)))

    func = "SELECT id FROM users WHERE lower(email) = ?"
    show("lower(email) = ?", func, plan(conn, func, ("user150000@example.com",)),
         timed(conn, func, ("user150000@example.com",)))

    print("\n   -> a leading wildcard and a function call both hide the column")
    print("      from the index. Rewrite the query, or store a normalised copy.\n")

    # ------------------------------------------------------------------
    print(" 5. covering index - answer from the index, skip the table\n")

    conn.execute("CREATE INDEX idx_users_country_email ON users(country, email)")
    # Same filter, same rows returned - the ONLY difference is whether every
    # requested column lives in the index.
    cover = "SELECT email FROM users WHERE country = ?"
    nocover = "SELECT email, created_at FROM users WHERE country = ?"

    show("covering (index has both columns)",
         cover, plan(conn, cover, ("IN",)), timed(conn, cover, ("IN",)))
    show("not covering (needs created_at)",
         nocover, plan(conn, nocover, ("IN",)), timed(conn, nocover, ("IN",)))

    print("\n   -> 'USING COVERING INDEX' means every requested column was already in")
    print("      the index, so the engine never visits the table. Asking for one more")
    print("      column that is not in the index forces a row lookup per match.\n")

    conn.close()

    # ------------------------------------------------------------------
    print(" 6. the cost of indexes: every write pays for them\n")

    plain = fresh_db()
    started = time.perf_counter()
    build(plain, rows=50_000)
    plain_ms = (time.perf_counter() - started) * 1000

    indexed = fresh_db()
    heavy = [
        "CREATE INDEX i1 ON users(email)",
        "CREATE INDEX i2 ON users(country, status)",
        "CREATE INDEX i3 ON users(country, email)",
        "CREATE INDEX i4 ON users(created_at)",
        "CREATE INDEX i5 ON users(status, created_at)",
    ]
    started = time.perf_counter()
    build(indexed, rows=50_000, indexes=heavy)
    indexed_ms = (time.perf_counter() - started) * 1000

    print(f"   {'50k inserts, 0 secondary indexes':<38} {plain_ms:9.1f} ms")
    print(f"   {'50k inserts, 5 secondary indexes':<38} {indexed_ms:9.1f} ms"
          f"   ({indexed_ms / plain_ms:.2f}x slower)")

    print("\n" + "=" * 92)
    print(" The rules, in interview language")
    print("=" * 92)
    print("""
 1. Index the columns you filter, join and sort on - not every column.
 2. For a composite index, the leftmost column must appear in the query.
    (country, status) serves WHERE country=? and WHERE country=? AND status=?,
    but never WHERE status=? alone.
 3. Any function applied to the column (LOWER(email), DATE(created_at)) or a
    leading wildcard (LIKE '%x') disables the index.
 4. A covering index contains every column the query needs, so the engine never
    returns to the table.
 5. Indexes are paid for on writes: more indexes, slower INSERT/UPDATE, and more
    disk. Five indexes on a write-heavy table is a real trade-off, not free.
 6. Always read EXPLAIN before and after. An index you assume is used often is not.

 How to say it:
   "I read EXPLAIN QUERY PLAN, saw a full scan on 200k rows at 25 ms, added an
    index matching the filter, and it dropped to 0.1 ms. Then I checked the write
    path, because five indexes made inserts 3.6x slower."
""")


if __name__ == "__main__":
    main()
