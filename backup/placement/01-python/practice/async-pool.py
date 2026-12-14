"""
Practice 2: Asyncio Connection Pool
Build a connection pool with rate limiting using asyncio.
"""
import asyncio
import time
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class FakeConnection:
    host: str
    port: int
    _connected: bool = field(default=False, repr=False)
    _id: int = field(default=0, repr=False)

    async def connect(self):
        await asyncio.sleep(0.01)
        self._connected = True
        print(f"  Connected to {self.host}:{self.port}")

    async def query(self, sql: str) -> str:
        if not self._connected:
            raise RuntimeError("Not connected")
        await asyncio.sleep(0.05)  # simulate network latency
        return f"Result for: {sql}"

    async def close(self):
        self._connected = False


class AsyncConnectionPool:
    def __init__(self, host: str, port: int, max_size: int = 5):
        self.host = host
        self.port = port
        self.semaphore = asyncio.Semaphore(max_size)
        self.pool: asyncio.Queue = asyncio.Queue()
        self._created = 0

    async def acquire(self) -> FakeConnection:
        if not self.pool.empty():
            conn = self.pool.get_nowait()
            print(f"  Reusing connection (pool size: {self.pool.qsize()})")
            return conn
        conn = FakeConnection(host=self.host, port=self.port)
        await conn.connect()
        self._created += 1
        await self.semaphore.acquire()
        return conn

    async def release(self, conn: FakeConnection):
        await self.pool.put(conn)
        self.semaphore.release()

    async def execute(self, sql: str) -> str:
        conn = await self.acquire()
        try:
            return await conn.query(sql)
        finally:
            await self.release(conn)


async def worker(pool: AsyncConnectionPool, task_id: int):
    print(f"Task {task_id}: acquiring connection")
    result = await pool.execute(f"SELECT * FROM users WHERE id={task_id}")
    print(f"Task {task_id}: {result}")
    return result


async def main():
    pool = AsyncConnectionPool("localhost", 5432, max_size=3)

    print("Launching 10 tasks with pool size 3:")
    start = time.time()
    tasks = [worker(pool, i) for i in range(10)]
    results = await asyncio.gather(*tasks)
    elapsed = time.time() - start

    print(f"\nCompleted {len(results)} queries in {elapsed:.2f}s")
    print(f"Connections created: {pool._created} (pool size: 3)")


if __name__ == "__main__":
    asyncio.run(main())
