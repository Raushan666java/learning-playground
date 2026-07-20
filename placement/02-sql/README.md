# 02 — SQL & Databases (10 chapters)

## Topics
SELECT → Aggregates → JOINs → Subqueries/CTEs → Window Functions → Set Ops → Indexes → Design → Transactions → PostgreSQL

## Key Concepts

| Query | Purpose |
|-------|---------|
| `SELECT * FROM t WHERE c > 5` | Basic filtering |
| `JOIN t2 ON t1.id = t2.fk` | Combine tables |
| `ROW_NUMBER() OVER (PARTITION BY x)` | Window function |
| `WITH cte AS (...)` | Common Table Expression |
| `CREATE INDEX ON t(c)` | Speed up queries |
| `BEGIN; ... COMMIT;` | Transaction |

## Practice

```sql
-- File: practice/joins.sql
-- File: practice/windows.sql  
-- File: practice/optimization.sql
```

## Run

```powershell
# Install SQLite or use PostgreSQL
sqlite3 placement.db < practice/basics.sql
```
