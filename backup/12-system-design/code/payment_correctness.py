"""The three concurrency bugs that fail backend interviews.

Run:  python "12-system-design/code/payment_correctness.py"

Every backend interview at 2-4 years asks some version of:

    "Two users buy the last item at the same time. What happens?"
    "The payment provider sends the same webhook twice. How do you not charge twice?"

Most candidates answer with a pattern name. This file answers with a test that
reproduces the bug and then proves the fix, using nothing but SQLite and threads.

Three scenarios, each run for real:

  A. read-modify-write  -> oversells inventory
  B. atomic UPDATE      -> sells exactly what exists
  C. check-then-insert  -> charges twice on a replayed webhook
  D. UNIQUE constraint  -> charges once

The lesson is the same in all four: a correctness guarantee must live in the
database, not in application code. Application code runs in many threads, on
many servers, in many processes - between any two lines it can be interrupted.
"""

from __future__ import annotations

import sqlite3
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WORKERS = 50
STOCK = 10


def fresh_db() -> str:
    """A throwaway database file - separate connections need a real file."""
    directory = Path(tempfile.mkdtemp(prefix="concurrency-"))
    return str(directory / "shop.db")


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, timeout=10.0, isolation_level=None)  # autocommit
    conn.execute("PRAGMA busy_timeout = 5000")
    return conn


def setup_stock(path: str) -> None:
    conn = connect(path)
    conn.execute("CREATE TABLE stock (item TEXT PRIMARY KEY, qty INTEGER NOT NULL)")
    conn.execute("INSERT INTO stock VALUES ('widget', ?)", (STOCK,))
    conn.close()


def run_concurrently(fn, workers: int) -> list:
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(fn, range(workers)))


# ---------------------------------------------------------------------------
# A. Read-modify-write: the classic lost update
# ---------------------------------------------------------------------------


def scenario_read_modify_write() -> tuple[int, int]:
    """Read the quantity, decide, then write. Wrong, and it looks fine."""
    path = fresh_db()
    setup_stock(path)

    sold: list[int] = []
    lock = threading.Lock()

    def buy(_: int) -> None:
        conn = connect(path)
        row = conn.execute("SELECT qty FROM stock WHERE item = 'widget'").fetchone()
        qty = row[0]
        # This sleep stands in for everything that really happens between those
        # two statements: a network call, a GC pause, a context switch.
        time.sleep(0.002)
        if qty > 0:
            conn.execute("UPDATE stock SET qty = ? WHERE item = 'widget'", (qty - 1,))
            with lock:
                sold.append(1)
        conn.close()

    run_concurrently(buy, WORKERS)

    conn = connect(path)
    remaining = conn.execute("SELECT qty FROM stock WHERE item = 'widget'").fetchone()[0]
    conn.close()
    return len(sold), remaining


# ---------------------------------------------------------------------------
# B. Atomic conditional update: the fix
# ---------------------------------------------------------------------------


def scenario_atomic_update() -> tuple[int, int]:
    """Let the database decide, in one statement, that cannot be interleaved."""
    path = fresh_db()
    setup_stock(path)

    sold: list[int] = []
    lock = threading.Lock()

    def buy(_: int) -> None:
        conn = connect(path)
        # One statement: check and decrement are the same operation. The
        # database takes a write lock, so no other thread can observe the
        # quantity between the check and the write.
        cursor = conn.execute(
            "UPDATE stock SET qty = qty - 1 WHERE item = 'widget' AND qty > 0"
        )
        if cursor.rowcount == 1:      # 0 means "sold out", not an error
            with lock:
                sold.append(1)
        conn.close()

    run_concurrently(buy, WORKERS)

    conn = connect(path)
    remaining = conn.execute("SELECT qty FROM stock WHERE item = 'widget'").fetchone()[0]
    conn.close()
    return len(sold), remaining


# ---------------------------------------------------------------------------
# C. Check-then-insert on a webhook
# ---------------------------------------------------------------------------


def scenario_check_then_insert() -> int:
    """Same idempotency key delivered by 10 concurrent retries. Count charges."""
    path = fresh_db()
    conn = connect(path)
    conn.execute("CREATE TABLE payments (id INTEGER PRIMARY KEY, idem TEXT, amount INTEGER)")
    conn.close()

    def charge(_: int) -> None:
        conn = connect(path)
        exists = conn.execute("SELECT 1 FROM payments WHERE idem = 'evt_123'").fetchone()
        if not exists:
            time.sleep(0.002)   # the window between "check" and "insert"
            conn.execute("INSERT INTO payments (idem, amount) VALUES ('evt_123', 4999)")
        conn.close()

    run_concurrently(charge, 10)

    conn = connect(path)
    charges = conn.execute("SELECT COUNT(*) FROM payments").fetchone()[0]
    conn.close()
    return charges


# ---------------------------------------------------------------------------
# D. UNIQUE constraint: the fix
# ---------------------------------------------------------------------------


def scenario_unique_constraint() -> int:
    """Let the database enforce "this key exists at most once"."""
    path = fresh_db()
    conn = connect(path)
    conn.execute(
        """CREATE TABLE payments (
               id INTEGER PRIMARY KEY,
               idem TEXT NOT NULL UNIQUE,
               amount INTEGER NOT NULL
           )"""
    )
    conn.close()

    def charge(_: int) -> None:
        conn = connect(path)
        try:
            conn.execute("INSERT INTO payments (idem, amount) VALUES ('evt_123', 4999)")
        except sqlite3.IntegrityError:
            # Duplicate delivery. Not an error condition - just do nothing.
            pass
        conn.close()

    run_concurrently(charge, 10)

    conn = connect(path)
    charges = conn.execute("SELECT COUNT(*) FROM payments").fetchone()[0]
    conn.close()
    return charges


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------


def main() -> None:
    print("=" * 72)
    print(f" {WORKERS} concurrent buyers competing for {STOCK} units")
    print("=" * 72)

    a_sold, a_left = scenario_read_modify_write()
    b_sold, b_left = scenario_atomic_update()

    # 50 orders were accepted for 10 units, and the counter does not even agree
    # with that: it says 7 left, when 50 sales should have driven it negative.
    # Both symptoms come from the same lost update.
    a_status = (f"OVERSOLD: {a_sold} orders for {STOCK} units, "
                f"and the counter is corrupted too" if a_sold > STOCK else "ok")
    print(f" A. read-modify-write : sold {a_sold:3d}  remaining {a_left:4d}"
          f"   {a_status}")
    print(f" B. atomic UPDATE     : sold {b_sold:3d}  remaining {b_left:4d}"
          f"   {'ok' if b_sold == STOCK and b_left == 0 else 'WRONG'}")

    print()
    print("=" * 72)
    print(" same webhook delivered 10 times")
    print("=" * 72)

    c_charges = scenario_check_then_insert()
    d_charges = scenario_unique_constraint()

    print(f" C. check-then-insert : {c_charges:3d} charges"
          f"   {'DOUBLE CHARGED x' + str(c_charges) if c_charges > 1 else 'ok'}")
    print(f" D. UNIQUE constraint : {d_charges:3d} charges"
          f"   {'ok' if d_charges == 1 else 'WRONG'}")

    print()
    print("=" * 72)
    print(" What to say in the interview")
    print("=" * 72)
    print("""
 Inventory:
   "Decrement with a single conditional UPDATE ... WHERE qty > 0 and use the
    affected row count to decide if the purchase succeeded. Never read the
    quantity into the application and write it back, because the read and the
    write are two separate operations and anything can happen between them.
    Under high contention I would use SELECT ... FOR UPDATE in Postgres, or an
    atomic decrement in Redis."

 Payments:
   "Store an idempotency key with a UNIQUE constraint and let the insert fail
    on duplicates. A SELECT-then-INSERT is not idempotent, because two retries
    can both pass the SELECT before either INSERT commits. The constraint is
    the only guarantee that survives concurrency across multiple servers."

 Follow-ups they will ask, and the honest answers:
   - "What if the process crashes after the decrement but before the response?"
     -> the client retries; the idempotency key makes the retry safe.
   - "What about a distributed system with several databases?"
     -> you need exactly-once delivery, which is really at-least-once plus
        deduplication. Say that; it is the correct answer.
   - "Why not a lock in application code?"
     -> it does not survive multiple processes, pods or servers.
""")


if __name__ == "__main__":
    main()
