"""Lead store: every unanswered question becomes a followable lead.

SQLite on purpose: zero infrastructure for a client's first deployment. The
upgrade path is Postgres later - the interface stays.
"""

from __future__ import annotations

import sqlite3
import threading
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class Lead:
    id: int
    business_id: str
    phone: str
    message: str
    intent: str
    status: str
    created_at: str


class LeadStore:
    def __init__(self, db_path: str | Path) -> None:
        # FastAPI serves sync endpoints from a threadpool, so the connection
        # is shared across threads: allow that, and serialise writes with a lock.
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._lock = threading.Lock()
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                business_id TEXT NOT NULL,
                phone TEXT NOT NULL,
                message TEXT NOT NULL,
                intent TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'new',
                created_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def add(self, business_id: str, phone: str, message: str, intent: str = "lead_capture") -> int:
        with self._lock:
            cursor = self._conn.execute(
                "INSERT INTO leads (business_id, phone, message, intent, status, created_at) "
                "VALUES (?, ?, ?, ?, 'new', ?)",
                (business_id, phone, message, intent, datetime.now(timezone.utc).isoformat()),
            )
            self._conn.commit()
        return int(cursor.lastrowid)

    def list_for(self, business_id: str) -> list[Lead]:
        with self._lock:
            rows = self._conn.execute(
                "SELECT id, business_id, phone, message, intent, status, created_at "
                "FROM leads WHERE business_id = ? ORDER BY id DESC",
                (business_id,),
            ).fetchall()
        return [Lead(*row) for row in rows]

    def count(self, business_id: str) -> int:
        with self._lock:
            row = self._conn.execute(
                "SELECT COUNT(*) FROM leads WHERE business_id = ?", (business_id,)
            ).fetchone()
        return int(row[0])
