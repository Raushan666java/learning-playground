# SQL — Interview Q&A

## Q1: Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN.
**A**: INNER JOIN returns only rows with matches in both tables. LEFT JOIN returns all rows from the left table, with NULLs for unmatched right rows. FULL OUTER JOIN returns all rows from both tables, putting NULLs where no match exists. RIGHT JOIN is the mirror of LEFT JOIN. In practice, prefer INNER JOIN when you only need matched data and LEFT JOIN when you must preserve the left table's full set.

## Q2: What are window functions? Give an example.
**A**: Window functions perform calculations across a set of rows related to the current row without collapsing them (unlike GROUP BY). They use OVER() with optional PARTITION BY and ORDER BY clauses. Common ones: ROW_NUMBER(), RANK(), DENSE_RANK(), LAG(), LEAD(), SUM() OVER(). Example: `ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC)` assigns a rank per department. RANK() gives ties the same number; DENSE_RANK() skips no ranks.

## Q3: How does database indexing work and what are trade-offs?
**A**: Indexes are sorted data structures (B-Tree default, Hash for equality, GIN for full-text, BRIN for large ordered tables) that speed up lookups and sorts by reducing disk I/O. Trade-offs: slower INSERT/UPDATE/DELETE (index must be updated), increased disk usage, and maintenance overhead. A covering index includes all columns a query needs, avoiding table lookups entirely. Always check EXPLAIN before adding indexes.

## Q4: What is normalization? Explain 1NF, 2NF, and 3NF.
**A**: Normalization reduces redundancy by splitting tables. 1NF: atomic columns, no repeating groups. 2NF: 1NF + every non-key column depends on the entire primary key (no partial dependencies). 3NF: 2NF + no transitive dependencies (non-key columns do not depend on other non-key columns). BCNF is stricter: every determinant must be a candidate key. Over-normalization can hurt read performance, so denormalize strategically for hot paths.

## Q5: Explain the difference between UNION and JOIN.
**A**: UNION combines rows from two queries with the same column structure vertically, deduplicating results. JOIN combines columns from different tables horizontally based on related keys. UNION ALL skips deduplication and is faster. Use UNION when stacking results from similar tables; use JOIN when enriching rows with data from related tables.

## Q6: What is a transaction and what are ACID properties?
**A**: A transaction groups SQL statements into an all-or-nothing unit. Atomicity: all or nothing. Consistency: constraints remain valid before and after. Isolation: concurrent transactions don't interfere (levels: READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ, SERIALIZABLE). Durability: committed data survives crashes via WAL/redo logs. In PostgreSQL, default is READ COMMITTED; in MySQL InnoDB, REPEATABLE READ.

## Q7: What is the difference between DELETE, TRUNCATE, and DROP?
**A**: DELETE removes rows one by one (can be rolled back, triggers fire, logs each row). TRUNCATE deallocates data pages fast (minimal logging, cannot be rolled back easily, resets identity counter, fires only page-level triggers). DROP removes the entire table structure and data from the schema. Use DELETE with a WHERE clause for selective removal; TRUNCATE for full table wipe; DROP when the table is no longer needed.

## Q8: How do you optimize a slow query?
**A**: Run EXPLAIN (or EXPLAIN ANALYZE in PostgreSQL) to find full table scans, nested loops on large sets, or missing indexes. Add indexes on WHERE/JOIN/ORDER BY columns. Avoid SELECT *, push filters into WHERE early, replace IN with EXISTS for correlated subqueries, and consider partitioning large tables. Check for implicit type casts that prevent index usage. Rewrite correlated subqueries as JOINs when possible.

## Q9: What is the difference between a B-tree index and a Hash index?
**A**: B-tree indexes support range queries (>, <, BETWEEN), ORDER BY, and prefix lookups. They store data in a balanced tree with O(log n) lookups. Hash indexes store a hash of the key and only support equality comparisons (=). Hash is slightly faster for exact matches but cannot do range scans. PostgreSQL supports hash indexes since v10; MySQL InnoDB does not support them natively but uses adaptive hash indexing internally.

## Q10: Explain CTE (Common Table Expression) and when to use it.
**A**: A CTE is a named temporary result set defined with WITH that exists only for a single query. It improves readability for recursive queries (org hierarchies, graph traversal) and complex multi-step aggregations. PostgreSQL supports RECURSIVE CTEs; MySQL since 8.0. CTEs are not materialized by default in PostgreSQL (they inline), so for repeated subqueries, consider materialized CTEs or temporary tables.

## Q11: What is the N+1 query problem and how do you fix it?
**A**: The N+1 problem occurs when you fetch N rows and then execute a separate query for each row's related data (e.g., loading a post then each comment individually). Fix it with JOIN + GROUP BY, subqueries, or ORM batching (SQLAlchemy's selectinload, Django's select_related/prefetch_related). Example: `SELECT p.*, c.* FROM posts p JOIN comments c ON c.post_id = p.id` replaces N+1 with a single query.

## Q12: Explain OFFSET-based vs keyset (cursor) pagination.
**A**: OFFSET pagination uses `LIMIT 20 OFFSET 1000`, which scans and discards 1000 rows before returning 20. It degrades at high offsets. Keyset pagination uses a cursor (e.g., WHERE id > last_seen_id or WHERE created_at > last_cursor ORDER BY created_at LIMIT 20). It's O(1) regardless of page depth and is index-friendly. Keyset is preferred for infinite scroll and APIs; OFFSET is fine for admin dashboards with small datasets.

## Q13: What is connection pooling and why does it matter?
**A**: Connection pooling maintains a cache of reusable database connections instead of opening/closing one per request. It reduces TCP handshake overhead and limits concurrent connections to prevent DB overload. Python options: SQLAlchemy's QueuePool, psycopg2's pool, asyncpg's pool. Configure min/max connections, idle timeout, and overflow. Without pooling, a web server handling 200 concurrent requests could exhaust database max_connections.

## Q14: When should you use SQL vs NoSQL databases?
**A**: Use SQL (PostgreSQL, MySQL) for structured data with relationships, ACID compliance, complex joins, and transactional integrity (financial, e-commerce). Use NoSQL (MongoDB, Redis, Cassandra) for flexible schemas, horizontal scaling, high write throughput, or denormalized access patterns (logs, sessions, real-time analytics). Many systems use both: SQL for core data, Redis for caching, Elasticsearch for search.

## Q15: What is denormalization and when is it justified?
**A**: Denormalization intentionally adds redundant data to reduce JOIN complexity and improve read speed. Justified when: read-to-write ratio is very high, queries consistently need expensive multi-table JOINs, or you're building read-heavy reporting/analytics tables. Use materialized views, summary tables, or denormalized columns. The cost: increased write complexity, data inconsistency risk, and larger storage. Always denormalize based on measured query performance, not assumptions.

## Q16: Explain database isolation levels with examples.
**A**: READ UNCOMMITTED allows dirty reads (reading uncommitted changes). READ COMMITTED only reads committed data (PostgreSQL default). REPEATABLE READ guarantees consistent reads within a transaction but may allow phantom reads (MySQL InnoDB default). SERIALIZABLE prevents all anomalies via serialization but with the highest locking overhead. Most applications use READ COMMITTED or REPEATABLE READ. Use SERIALIZABLE for financial transfers where correctness outweighs performance.

## Q17: What are aggregate functions and GROUP BY rules?
**A**: Aggregate functions (COUNT, SUM, AVG, MIN, MAX) collapse multiple rows into a single result. GROUP BY groups rows by one or more columns before aggregating. Rule: every column in SELECT must either be in GROUP BY or wrapped in an aggregate. HAVING filters after GROUP BY (WHERE filters before). Example: `SELECT department, AVG(salary) FROM employees GROUP BY department HAVING AVG(salary) > 80000`.

## Q18: What is a correlated subquery and when should you rewrite it?
**A**: A correlated subquery references outer query columns and executes once per outer row, causing O(n*m) performance. Example: `SELECT * FROM employees e WHERE salary > (SELECT AVG(salary) FROM employees WHERE department = e.department)`. Rewrite as a JOIN or window function: `SELECT * FROM employees e JOIN (SELECT department, AVG(salary) AS avg_sal FROM employees GROUP BY department) d ON e.department = d.department WHERE e.salary > d.avg_sal`.

## Q19: Explain MySQL vs PostgreSQL key differences.
**A**: PostgreSQL supports advanced features: JSONB, arrays, CTEs, window functions, full ACID with MVCC, and extensibility (custom types, extensions like PostGIS). MySQL is faster for simple reads, has broader hosting support, and simpler replication. PostgreSQL uses strict SQL compliance; MySQL has non-standard behaviors (e.g., implicit type coercion). For new projects, PostgreSQL is generally preferred for correctness and feature richness.

## Q20: How do EXPLAIN plans work?
**A**: EXPLAIN shows the query planner's execution strategy without running the query; EXPLAIN ANALYZE runs it and shows actual timings. Look for: Seq Scan (full table scan, often needs an index), Index Scan (good), Nested Loop vs Hash Join vs Merge Join (compare for your data size), and estimated vs actual row counts (large mismatch means stale statistics). Run ANALYZE periodically to update planner statistics.

## Q21: Explain window functions vs GROUP BY with a concrete example
GROUP BY collapses rows: `SELECT department, COUNT(*) FROM emp GROUP BY department` produces one row per department. Window functions keep all rows while computing aggregates: `SELECT name, department, salary, RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rank FROM emp` returns every employee row with a computed rank. Use GROUP BY for summaries; use window functions when you need the aggregate alongside individual rows.

```sql
-- GROUP BY: collapses rows
SELECT department, AVG(salary) AS avg_sal
FROM employees
GROUP BY department;

-- Window function: keeps all rows, adds computed column
SELECT name, department, salary,
       AVG(salary) OVER (PARTITION BY department) AS dept_avg,
       salary - AVG(salary) OVER (PARTITION BY department) AS diff_from_avg
FROM employees;
```

## Q22: What is MVCC and why does it matter for concurrency?
Multi-Version Concurrency Control keeps multiple versions of each row. Readers never block writers, writers never block readers — each transaction sees a snapshot as of its start time. PostgreSQL uses MVCC via tuple visibility (old versions stay in the table until vacuumed). MySQL InnoDB uses undo logs for MVCC. The tradeoff: dead tuples accumulate and need vacuuming/undo management. MVCC is why PostgreSQL defaults to READ COMMITTED with no read locks.

## Q23: What is a covering index and when should you create one?
A covering index includes all columns needed by a query, so the database answers the query entirely from the index without touching the table (index-only scan). Great for read-heavy, narrow queries. The downside: wider indexes consume more disk and slow writes.

```sql
-- Query: SELECT user_id, created_at FROM orders WHERE status = 'shipped'

-- Regular index on status: still needs table lookup for user_id, created_at
CREATE INDEX idx_orders_status ON orders(status);

-- Covering index: index-only scan, no table access
CREATE INDEX idx_orders_covering ON orders(status, user_id, created_at);
```

Check with EXPLAIN — look for "Index Only Scan" in the plan. In PostgreSQL, the visibility map must be up-to-date for index-only scans.

## Q24: Explain the difference between WHERE and HAVING
WHERE filters rows before grouping/aggregation (cannot use aggregate functions). HAVING filters groups after GROUP BY (can use aggregate functions). Put non-aggregate filters in WHERE for performance (reduces rows before grouping); put aggregate filters in HAVING.

```sql
-- WHERE filters before aggregation (fast: fewer rows to group)
-- HAVING filters after aggregation (only for group-level conditions)
SELECT department, COUNT(*) AS cnt
FROM employees
WHERE hire_date >= '2023-01-01'     -- row-level filter
GROUP BY department
HAVING COUNT(*) >= 5;               -- group-level filter
```

Common mistake: putting aggregate conditions in WHERE. `WHERE COUNT(*) >= 5` is a syntax error.

## Q25: What is a materialized view and when does it help?
A materialized view stores the result of a query physically on disk, unlike a regular view which re-executes the query each time. Refresh it periodically (in PostgreSQL: `REFRESH MATERIALIZED VIEW CONCURRENTLY`). Use when: complex aggregations run on large datasets, dashboards need fast reads, or JOINs across many tables are too slow to compute live. The tradeoff: data is stale until refreshed, and refresh is expensive.

```sql
-- Create materialized view for a slow dashboard query
CREATE MATERIALIZED VIEW mv_monthly_sales AS
SELECT date_trunc('month', created_at) AS month,
       product_id, SUM(amount) AS total_sales
FROM orders
GROUP BY 1, 2;

-- Refresh (PostgreSQL: CONCURRENTLY allows reads during refresh)
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_monthly_sales;
```

## Q26: How do you handle NULLs correctly in SQL?
NULL means "unknown" — it is not equal to anything, not even itself. Use `IS NULL` / `IS NOT NULL` for checks. `NULL = NULL` returns NULL (not TRUE). `NULL + 5` returns NULL. `COUNT(*)` counts all rows; `COUNT(column)` ignores NULLs. `COALESCE(a, b)` returns the first non-NULL value. `NULLIF(a, b)` returns NULL if a = b (useful to avoid division by zero).

```sql
-- Common NULL pitfalls and fixes
SELECT * FROM users WHERE age = NULL;         -- WRONG: returns nothing
SELECT * FROM users WHERE age IS NULL;        -- RIGHT

SELECT COALESCE(nickname, username) AS display FROM users;  -- fallback

-- Avoid division by zero
SELECT total / NULLIF(count, 0) AS average FROM stats;
```

## Q27: What is query plan analysis and what should you look for in EXPLAIN?
EXPLAIN output shows the execution tree: which tables are scanned first, what join algorithm is used, estimated row counts, and cost estimates. Key things to check:
- **Seq Scan on large tables**: likely missing an index on the filtered column.
- **Nested Loop on large datasets**: hash join or merge join may be faster.
- **Estimated vs actual rows**: large mismatch means stale statistics (run ANALYZE).
- **Sort operations**: if not using an index for ORDER BY, add one.

```sql
-- PostgreSQL: detailed analysis
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT)
SELECT * FROM orders WHERE user_id = 42 AND status = 'pending';
-- Look for: Index Scan (good), Seq Scan (bad for large tables)
-- Buffers: shared hit = cache, shared read = disk
```

## Q28: Explain table partitioning and when it helps
Partitioning splits a large table into smaller physical pieces (partitions) based on a key (e.g., date range). The query planner only scans relevant partitions (partition pruning). PostgreSQL supports range and list partitioning. Benefits: faster queries on recent data, easier data lifecycle management (drop old partitions), and better vacuuming performance. Downside: cross-partition queries are slower, and partition management adds complexity.

```sql
-- PostgreSQL range partitioning by date
CREATE TABLE orders (
    id BIGSERIAL,
    created_at TIMESTAMP NOT NULL,
    amount NUMERIC
) PARTITION BY RANGE (created_at);

CREATE TABLE orders_2024_q1 PARTITION OF orders
    FOR VALUES FROM ('2024-01-01') TO ('2024-04-01');
CREATE TABLE orders_2024_q2 PARTITION OF orders
    FOR VALUES FROM ('2024-04-01') TO ('2024-07-01');

-- Query only scans relevant partition
SELECT * FROM orders WHERE created_at >= '2024-03-01';
```

## Q29: What is the difference between clustered and non-clustered indexes?
A **clustered index** determines the physical order of rows in a table — there can be only one (the primary key is clustered by default in MySQL InnoDB). The index leaves contain the actual data rows. Range scans are fast because rows are physically adjacent. A **non-clustered index** is a separate structure that stores the indexed columns plus a pointer to the actual row (or to the clustered key in InnoDB). You can have many non-clustered indexes. When a non-clustered index lookup requires columns not in the index, it does a "key lookup" back to the clustered index (extra disk I/O).

```sql
-- MySQL InnoDB: PRIMARY KEY is the clustered index
CREATE TABLE orders (
    id BIGINT PRIMARY KEY,        -- clustered
    user_id BIGINT NOT NULL,
    created_at TIMESTAMP,
    status VARCHAR(20),
    INDEX idx_status (status),    -- non-clustered
    INDEX idx_user_date (user_id, created_at)  -- composite
);

-- PostgreSQL: tables are heaps; all indexes are non-clustered,
-- each row is referenced via a page/offset (ctid)
```

## Q30: What is the difference between lock-based and MVCC-based concurrency control?
**Lock-based** (SQL Server, some MySQL modes): transactions acquire shared/exclusive locks; writers block readers and vice versa. Simple correctness, reduced concurrency. **MVCC** (PostgreSQL, InnoDB): each transaction sees a consistent snapshot; writers don't block readers and vice versa. Versions of rows are kept; old versions are cleaned up (vacuum/undo). MVCC is why read-heavy OLTP workloads scale: reads never wait on writes, writes never wait on reads. The cost: dead tuple overhead, more storage, and the need for background cleanup.

| Aspect | Lock-based | MVCC |
|--------|-----------|------|
| Reader vs writer | Blocked | Non-blocking |
| Storage overhead | Minimal | Dead tuples/undo |
| Cleanup | Not needed | Vacuum/undo management |
| Latency under contention | Higher | Lower |
| Example DBs | SQL Server | PostgreSQL, InnoDB |

## Q31: What is horizontal vs vertical partitioning?
**Horizontal partitioning (sharding)**: split a table's rows across multiple tables/nodes (e.g., `users_0`, `users_1` by user_id mod 2). Scales write throughput — each shard handles its own writes. Tradeoff: cross-shard queries (JOINs) become expensive; you must choose the shard key carefully. **Vertical partitioning**: split a table's columns across multiple tables (common columns in one table, rarely-used large TEXT/BLOB columns in another). Reduces row width, improves cache efficiency, but requires JOINs to reassemble.

```sql
-- Horizontal partitioning (by range)
CREATE TABLE events (
    id BIGSERIAL,
    created_at TIMESTAMP NOT NULL,
    metadata JSONB
) PARTITION BY RANGE (created_at);

-- Vertical partitioning pattern
-- users table: id, name, email (hot columns)
-- user_profiles table: user_id, bio, avatar_url (cold columns)
```

## Q32: Explain write-ahead logging (WAL) and why it exists
WAL records every data change to a log *before* modifying the actual data pages. On crash, the DB replays the WAL to restore committed transactions (durability). Benefits: crash recovery is fast (no need to scan all pages), writes are batchable, and read replicas can stream the WAL (streaming replication in PostgreSQL).

```sql
-- PostgreSQL settings
SHOW wal_level;            -- replica / logical / minimal
SHOW synchronous_commit;   -- on (blocking, safe) | local | off (faster, data-loss window)

-- Check WAL location
SELECT pg_current_wal_lsn() AS current_lsn;
```

Why it matters in interviews: durability (ACID D) is implemented via WAL, not by fsyncing every data page. RPO (Recovery Point Objective) is driven by how frequently WAL is archived.

## Q33: What is SQL injection prevention — parameterized queries vs escaping?
Parameterized queries (prepared statements) separate the SQL statement from the data — the database parses the statement once, then treats parameters purely as values. The SQL structure cannot be manipulated. Escaping (e.g., `addslashes`) modifies the input, which is fragile and can be bypassed (character-set tricks). Always use parameterized queries; never build SQL by string concatenation.

```python
# WRONG: string concatenation
cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")
# name = "'; DROP TABLE users; --"  → catastrophic

# RIGHT: parameterized query
cursor.execute("SELECT * FROM users WHERE name = %s", (name,))

# ORM parameterization (SQLAlchemy / Django ORM) handles this for you
```

## Q34: What are shared and exclusive locks, and what causes deadlocks?
**Shared locks (S)**: multiple transactions can hold them simultaneously — allow reads, block writes. **Exclusive locks (X)**: only one holder — allow writes, block both reads and writes. Deadlocks occur when transactions lock resources in different orders (Txn A locks row 1 then wants row 2; Txn B locks row 2 then wants row 1 → both wait forever). Detection: MySQL detects "wait-for" graphs and rolls back one victim; PostgreSQL reports `40P01 deadlock detected`. Prevention: always lock in the same deterministic order (e.g., ascending ID), keep transactions short, and avoid user interaction inside transactions.

```sql
-- Deadlock-prone: two transactions lock in different orders
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;  -- then wants id = 2
-- Txn B does the reverse → deadlock

-- Fix: both transactions update id = 1 first, then id = 2 (consistent order)
```

## Q35: What is backup and recovery — RTO, RPO, and the three backup types?
**RPO (Recovery Point Objective)**: how much data you can afford to lose (5 minutes → 5-minute window). **RTO (Recovery Time Objective)**: how fast you must recover (4 hours to restore the service). Backup types:
- **Full backup**: complete snapshot — slow, large, needed as baseline for restore.
- **Incremental backup**: only changes since the last backup — fast, small, but restore requires replaying the full snapshot + all increments.
- **Point-in-time recovery (PITR)**: full backup + continuous WAL archiving — can restore to any minute, RPO of minutes.

```bash
# PostgreSQL: pg_basebackup + WAL archiving for PITR
pg_basebackup -D /backup/full -F tar -z -P
# postgresql.conf: archive_mode = on, archive_command = 'cp %p /archive/%f'

# MySQL: logical backup via mysqldump + binary logs
mysqldump --single-transaction --all-databases > full.sql
```

## Q36: What is sharding and what are its pitfalls?
Sharding splits a database across multiple physical machines by a shard key; each shard holds a subset of rows. Benefits: distributes write load, scales beyond a single node. Pitfalls: cross-shard JOINs become application-level, distributed transactions are needed for multi-shard writes, shard key selection is critical (a bad key creates one hot shard), resharding is painful, and global secondary indexes must be maintained separately.

```python
# Shard key selection
# GOOD: user_id — read/write locality per user, natural distribution
def shard_key(user_id):
    return user_id % SHARD_COUNT

# BAD: created_at — all writes burst onto ONE hot shard
```

## Q37: When do you choose SQL vs NoSQL? The "one true answer."
The best interview answer has three parts: (1) SQL gives strong consistency, ACID transactions, and flexible ad-hoc queries via JOINs; (2) NoSQL gives horizontal scaling, flexible schemas, and simpler write scaling — at the cost of consistency and complex queries; (3) modern systems are polyglot: PostgreSQL for core relational data, Redis for cache/queues, Elasticsearch for search, DynamoDB for hot-path reads. Always anchor on access patterns and workload, not on fashion.

| Capability | SQL (PostgreSQL/MySQL) | NoSQL (DynamoDB/MongoDB) |
|-----------|----------------------|--------------------------|
| Schema | Strict, enforced | Flexible, per-document |
| Transactions | ACID, multi-row | Single-row or limited |
| Queries | Any join/filter | Pre-designed access patterns |
| Scale | Vertical first, sharding hard | Horizontal by design |
| Consistency | Strong by default | Eventual or configurable |

---

## Common Mistakes

**1. Using OFFSET pagination at scale**
```sql
-- WRONG: slow at high offsets
SELECT * FROM orders ORDER BY id LIMIT 20 OFFSET 100000;

-- RIGHT: keyset pagination
SELECT * FROM orders WHERE id > 45678 ORDER BY id LIMIT 20;
```

**2. Forgetting that NULL breaks comparison**
```sql
-- WRONG: returns no rows for NULL values
SELECT * FROM users WHERE age != 25;

-- RIGHT: include NULLs explicitly
SELECT * FROM users WHERE age != 25 OR age IS NULL;
```

**3. SELECT * in production queries**
```sql
-- WRONG: fetches unnecessary data, breaks on schema changes
SELECT * FROM orders JOIN users ON orders.user_id = users.id;

-- RIGHT: select only what you need
SELECT orders.id, users.name FROM orders JOIN users ON orders.user_id = users.id;
```

**4. Using IN instead of EXISTS for correlated subqueries**
```sql
-- WRONG: can be slow with large subquery result sets
SELECT * FROM users WHERE id IN (SELECT user_id FROM orders);

-- RIGHT: EXISTS short-circuits on first match
SELECT * FROM users u WHERE EXISTS (SELECT 1 FROM orders o WHERE o.user_id = u.id);
```

**5. Not using parameterized queries**
```python
# WRONG: SQL injection vulnerability
cursor.execute(f"SELECT * FROM users WHERE name = '{name}'")

# RIGHT: parameterized query
cursor.execute("SELECT * FROM users WHERE name = %s", (name,))
```

**6. Ignoring index on JOIN columns**
```sql
-- WRONG: full table scan on the join
SELECT o.*, u.name FROM orders o JOIN users u ON o.user_id = u.id;
-- If users.id is not indexed, this is O(n*m)

-- RIGHT: ensure indexed columns
CREATE INDEX idx_orders_user_id ON orders(user_id);
```

**7. Using HAVING without GROUP BY**
```sql
-- WRONG: produces unexpected results in MySQL
SELECT department, COUNT(*) FROM employees HAVING COUNT(*) > 5;

-- RIGHT: use GROUP BY + HAVING
SELECT department, COUNT(*) FROM employees GROUP BY department HAVING COUNT(*) > 5;
```

**8. N+1 query with ORM**
```python
# WRONG: fires N+1 queries
posts = session.query(Post).all()
for post in posts:
    print(post.comments)  # separate query each time

# RIGHT: eager loading
posts = session.query(Post).options(joinedload(Post.comments)).all()
```

**9. Assuming indexed columns are always fast**
```sql
-- WRONG: function on indexed column prevents index usage
SELECT * FROM users WHERE YEAR(created_at) = 2024;

-- RIGHT: use range condition that the index can serve
SELECT * FROM users WHERE created_at >= '2024-01-01' AND created_at < '2025-01-01';
```

**10. Forgetting that ORDER BY on non-indexed column causes a sort**
```sql
-- Check with EXPLAIN: if you see "Sort" node, add an index
CREATE INDEX idx_orders_created ON orders(created_at);
```

**11. Not understanding transaction boundaries in ORMs**
```python
# WRONG: every statement auto-commits, partial writes on failure
for user in users:
    db.execute(bonus_update, user.id)  # some succeed, some fail

# RIGHT: wrap in a single transaction (all-or-nothing)
with db.transaction():
    for user in users:
        db.execute(bonus_update, user.id)
```

**12. Creating indexes during peak production load**
```sql
-- WRONG: blocks writes while building the index
CREATE INDEX idx_users_email ON users(email);

-- RIGHT (PostgreSQL): build without locking the table
CREATE INDEX CONCURRENTLY idx_users_email ON users(email);
```

---

## Chapter Quiz (5 MCQ)

**Q1: Which clause filters groups AFTER aggregation?**
- A) WHERE
- B) HAVING
- C) GROUP BY
- D) ORDER BY

**Answer: B**

**Q2: What does a Hash index NOT support?**
- A) Equality comparisons (=)
- B) Range queries (BETWEEN, >, <)
- C) Fast exact-match lookups
- D) Low memory overhead for equality workloads

**Answer: B**

**Q3: Which isolation level prevents all concurrency anomalies?**
- A) READ UNCOMMITTED
- B) READ COMMITTED
- C) REPEATABLE READ
- D) SERIALIZABLE

**Answer: D**

**Q4: Keyset pagination is preferred over OFFSET because:**
- A) It uses less disk space
- B) It avoids scanning and discarding rows at high page depths
- C) It supports random page access
- D) It works without an ORDER BY clause

**Answer: B**

**Q5: What is the N+1 query problem?**
- A) Running a query that returns N+1 columns
- B) Executing 1 query to fetch a list, then N separate queries for related data
- C) A JOIN that creates N+1 duplicate rows
- D) Using OFFSET with LIMIT 1

**Answer: B**

---

## Summary

SQL placement questions cluster around five themes: join types and query writing, indexing and query optimization (EXPLAIN, covering indexes, clustered vs non-clustered), transaction isolation and ACID (MVCC, WAL, locking and deadlocks), window functions vs GROUP BY, and pagination strategies. The ability to read an EXPLAIN plan, explain MVCC concurrency, and diagnose slow queries are the most practical skills tested in SQL interviews.

## Key Takeaways

- INNER JOIN returns matched rows; LEFT JOIN preserves the left table; FULL OUTER JOIN preserves both.
- Window functions compute across related rows without collapsing them; GROUP BY collapses rows.
- OFFSET pagination degrades at high page depths; keyset (cursor) pagination is O(1).
- Always use EXPLAIN ANALYZE before adding indexes — measure, don't guess.
- MVCC (PostgreSQL, InnoDB) means readers never block writers and vice versa — key for OLTP scalability.
- WAL + point-in-time recovery gives an RPO of minutes; full + incremental backups give coarser recovery.
- Deadlocks are prevented by locking resources in one consistent order everywhere in the codebase.
- NULL is not equal to anything; use IS NULL, COALESCE, and NULLIF for correct handling.
- Parameterized queries are the only reliable defense against SQL injection.
- SQL vs NoSQL is not a popularity contest — anchor on access patterns, consistency needs, and workload.

---

## Next

- Continue with [03-dsa/interview/qa.md](../03-dsa/interview/qa.md) for data structures and algorithms interview prep
- See [02-sql/practice/](../02-sql/practice/) for hands-on SQL exercises
- Review the DBMS theory book for deeper normalization, transactions, and indexing concepts
