# 02 — SQL, MySQL & DBMS (10 chapters)

## Topics
SELECT → Aggregates → JOINs → Subqueries/CTEs → Window Functions → Set Ops → Indexes → Design → Transactions → MySQL & DBMS theory

## What's Here

| Resource | Path | What it gives you |
|---|---|---|
| **DBMS & MySQL theory (25 Q&A)** | `interview/dbms-mysql-theory.md` | DELETE vs TRUNCATE vs DROP, ACID, isolation levels, normalization, indexes, joins, N+1, EXPLAIN, SQL injection, deadlocks |
| **Interview query problems (30+ full solutions)** | `practice/mysql-interview-queries.sql` | 2nd/Nth highest salary, window functions, running totals, pivots, recursive CTEs, median, anti-joins |
| SQL interview Q&A | `interview/qa.md` | JOINs, window functions, indexing, transactions |
| Practice database | `practice/sql-queries.sql` | Schema + inserts + queries (SQLite-runnable) |

## Key Concepts

| Query | Purpose |
|-------|---------|
| `SELECT * FROM t WHERE c > 5` | Basic filtering |
| `JOIN t2 ON t1.id = t2.fk` | Combine tables |
| `ROW_NUMBER() OVER (PARTITION BY x)` | Window function |
| `WITH cte AS (...)` | Common Table Expression |
| `CREATE INDEX ON t(c)` | Speed up queries |
| `BEGIN; ... COMMIT;` | Transaction |
| `DENSE_RANK() OVER (ORDER BY s DESC)` | Nth-highest patterns |
| `SUM(CASE WHEN ... THEN ... END)` | MySQL pivot trick |

## Run

```powershell
# SQLite (practice database):
sqlite3 placement.db < practice/sql-queries.sql

# MySQL (interview queries — uses window functions, MySQL 8+):
mysql -u root -p < practice/mysql-interview-queries.sql
```

## DBMS Cheat Sheet (interview must-knows)

- **ACID:** Atomicity, Consistency, Isolation, Durability
- **Isolation levels:** READ UNCOMMITTED → READ COMMITTED → REPEATABLE READ (MySQL default) → SERIALIZABLE
- **Index types:** clustered (1 per table, physical order) vs non-clustered (many, points to rows)
- **1NF/2NF/3NF:** atomic → no partial dependency → no transitive dependency
- **WHERE vs HAVING:** pre-aggregation vs post-aggregation filter
- **Slow query:** `EXPLAIN` → look for `type: ALL` (full scan = bad)
