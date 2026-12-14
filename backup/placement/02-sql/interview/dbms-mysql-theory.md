# DBMS & MySQL — Theory Q&A (Interview)

Near-universal for backend/full-stack roles. These are the exact questions asked at 0-2 YOE at TCS, Infosys, Wipro, Accenture, Cognizant, and product companies.

---

## Q1. DELETE vs TRUNCATE vs DROP?

- **DELETE** — removes rows one at a time, can use WHERE, logged (rollback-able in a transaction), triggers fire, slower.
- **TRUNCATE** — removes ALL rows at once, resets auto-increment, minimal logging, faster, cannot use WHERE, generally cannot be rolled back.
- **DROP** — removes the entire table structure + data + indexes; the table no longer exists.

## Q2. PRIMARY KEY vs UNIQUE KEY?

- **PRIMARY KEY:** uniquely identifies each row, cannot be NULL, only ONE per table, creates the clustered index (InnoDB).
- **UNIQUE KEY:** also enforces uniqueness but allows one NULL value; a table can have MULTIPLE unique keys.

## Q3. Types of JOINs?

- **INNER JOIN** — only matching rows in both tables.
- **LEFT JOIN** — all left rows + matched right rows (NULL if no match).
- **RIGHT JOIN** — all right rows + matched left rows.
- **FULL OUTER JOIN** — all rows from both (MySQL: simulate with `LEFT JOIN ... UNION ... RIGHT JOIN`).
- **CROSS JOIN** — cartesian product.
- **SELF JOIN** — table joined with itself (employee/manager).

## Q4. Normalization: 1NF, 2NF, 3NF?

- **Goal:** eliminate redundancy and update anomalies.
- **1NF:** atomic values, no repeating groups (no "phone1, phone2" columns).
- **2NF:** 1NF + no partial dependency (every non-key column depends on the WHOLE composite key).
- **3NF:** 2NF + no transitive dependency (non-key columns don't depend on other non-key columns).
- **Trade-off to mention:** heavy normalization = more joins = slower reads; denormalization is deliberately used for read-heavy/analytics systems.

## Q5. What is an Index? Trade-offs?

A separate data structure (B-Tree in InnoDB) that finds rows without a full table scan — like a book's index. Speeds up SELECT/WHERE/JOIN/ORDER BY. **Trade-off:** every INSERT/UPDATE/DELETE must also update the index → slower writes + extra storage. Only index columns used in WHERE/JOIN/ORDER BY.

## Q6. Clustered vs Non-clustered index?

- **Clustered:** determines physical storage order on disk; a table can have only ONE (InnoDB: the primary key by default).
- **Non-clustered:** separate structure pointing back to the row; a table can have MANY.

## Q7. Foreign Key & ON DELETE CASCADE?

A foreign key enforces referential integrity — child values must exist in the parent. `ON DELETE CASCADE` deletes matching child rows when the parent is deleted. Other options: `SET NULL`, `RESTRICT`, `NO ACTION`.

## Q8. WHERE vs HAVING?

`WHERE` filters rows BEFORE grouping/aggregation. `HAVING` filters groups AFTER `GROUP BY` + aggregates. You cannot use aggregate functions inside `WHERE` — that's what `HAVING` is for.

## Q9. ACID properties?

- **Atomicity** — all-or-nothing; failure rolls back the whole transaction.
- **Consistency** — valid state to valid state, respecting constraints.
- **Isolation** — concurrent transactions don't interfere with each other's intermediate states.
- **Durability** — committed changes survive crashes.

## Q10. Transaction Isolation Levels (weakest → strongest)?

`READ UNCOMMITTED` (dirty reads) → `READ COMMITTED` (no dirty reads, non-repeatable reads possible) → `REPEATABLE READ` (MySQL default; no non-repeatable reads, phantom reads theoretically possible) → `SERIALIZABLE` (fully isolated, slowest).

## Q11. Stored Procedure vs Function?

- **Procedure:** performs actions (INSERT/UPDATE/DELETE), returns zero/multiple values via OUT params, called with `CALL`.
- **Function:** returns exactly ONE value, usable inside SELECT, generally can't modify data.

## Q12. UNION vs UNION ALL?

`UNION` combines results and REMOVES duplicates (implicit sort/dedup — slower). `UNION ALL` keeps duplicates (faster — use whenever duplicates don't matter).

## Q13. Composite Key?

A primary key of TWO OR MORE columns where no single column is unique alone — common in junction tables (e.g., `student_id` + `course_id`).

## Q14. Denormalization?

Deliberately adding redundancy (storing customer name in orders instead of just the FK) to cut JOIN overhead on read-heavy systems — at the cost of extra storage and more complex updates. Common in analytics/reporting and CQRS read models.

## Q15. VARCHAR vs CHAR?

- `CHAR(n)` — fixed length, always n characters (padded) — faster for fixed-size data.
- `VARCHAR(n)` — variable length, stores only what's needed + a length prefix — saves space for variable text.

## Q16. Index optimization gotchas (why is my query still slow)?

- No index on the WHERE column.
- Function applied to the indexed column: `WHERE YEAR(hire_date) = 2024` blocks index use → rewrite as `WHERE hire_date >= '2024-01-01' AND hire_date < '2025-01-01'`.
- Leading wildcard: `LIKE '%abc'` can't use a B-Tree index.
- Implicit type conversion (VARCHAR column vs INT literal).
- Check with `EXPLAIN` — look for `type: ALL` (full scan = bad) vs `ref`/`range`/`const` (index used = good). `EXPLAIN ANALYZE` (MySQL 8.0+) gives real runtime stats.

## Q17. N+1 query problem?

Fetching a list (1 query) then running a query per item (N queries) in a loop. Fix: JOIN, or batch `WHERE id IN (...)`. (This is exactly what Laravel Eloquent eager loading `with()` solves.)

## Q18. Composite index leftmost-prefix rule?

Index on `(department_id, salary)` helps queries filtering on `department_id` alone or both — but NOT `salary` alone. Column order in the index matters.

## Q19. Covering index?

An index containing ALL columns a query needs (SELECT + WHERE) — MySQL never touches the table data, only the index. Much faster for read-heavy queries.

## Q20. Transactions: COMMIT, ROLLBACK, SAVEPOINT?

`COMMIT` makes changes permanent; `ROLLBACK` undoes to the last commit (or savepoint); `SAVEPOINT s` marks a partial point you can roll back to without killing the whole transaction.

## Q21. Views vs Materialized views?

A **view** is a saved query — runs fresh each time (no storage), always current. **Materialized view** physically stores results (faster reads, must be refreshed). MySQL supports views but not materialized views natively.

## Q22. What is a deadlock?

Two transactions each holding a lock the other needs — neither can proceed. MySQL detects and rolls one back. Prevent: consistent lock ordering, shorter transactions, and correct isolation levels.

## Q23. SQL injection & prevention?

Injection: attacker embeds SQL in input ("`' OR '1'='1`"). Prevention: **parameterized queries / prepared statements** (PDO `prepare`, Laravel query builder, `?` placeholders), input validation, least-privilege DB accounts. Never string-concatenate user input into SQL.

## Q24. Key-value of InnoDB vs MyISAM?

**InnoDB:** transactions, foreign keys, row-level locking, crash recovery — the default and recommended.
**MyISAM:** table-level locking, no transactions/FKs — faster for pure read-only legacy workloads only.

## Q25. Explain a real-world example of GROUP BY + HAVING usage.

```sql
SELECT department_id, COUNT(*) AS emp_count
FROM employees
GROUP BY department_id
HAVING COUNT(*) > 5;
```

## Q26. Row-level vs Table-level locking?

InnoDB uses **row-level locking** — only the specific rows being modified are locked, so concurrent transactions on different rows proceed in parallel (better concurrency for OLTP). MyISAM uses **table-level locking** — the whole table is locked during a write, blocking all other writers. There are also **gap locks** and **next-key locks** used under `REPEATABLE READ` to prevent phantoms.

## Q27. What are the different types of keys/constraints?

- **PRIMARY KEY** — unique, not null, one per table.
- **FOREIGN KEY** — references another table's PK, enforces referential integrity.
- **UNIQUE** — all values distinct (allows NULLs).
- **INDEX** — speeds lookups.
- **DEFAULT** — default value if none supplied.
- **NOT NULL** — rejects NULL.
- **CHECK** — validates a condition (enforced from MySQL 8.0.16+).

## Q28. What is a JOIN vs a subquery — when to use which?

Both combine/filter across tables. **JOINs** usually perform better and are more readable for fetching columns from multiple tables. **Subqueries** are cleaner for computing an aggregate once and comparing against it (`WHERE salary > (SELECT AVG(salary) ...)`). Correlated subqueries (reference outer row) can be slow — prefer JOIN or a derived table where possible.

## Q29. What is a window function? Give examples.

A window function computes a value across a set of rows related to the current row **without collapsing them into one** (unlike GROUP BY). Key functions: `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `LAG()`, `LEAD()`, `SUM() OVER (...)`.

```sql
-- Rank employees by salary within each department
SELECT name, department_id, salary,
       RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
FROM employees;

-- Running total per department
SELECT department_id, salary,
       SUM(salary) OVER (PARTITION BY department_id ORDER BY hire_date) AS running_total
FROM employees;
```

## Q30. How do you paginate large result sets efficiently?

Old way: `LIMIT offset, size` — the DB must scan and discard `offset` rows, slow for deep pages. Better for large offsets: **keyset/seek pagination** using a stable unique column with an index.

```sql
-- Offset (slow on deep pages)
SELECT * FROM orders ORDER BY id LIMIT 100000, 20;

-- Keyset pagination (fast, uses index on id)
SELECT * FROM orders WHERE id > last_seen_id ORDER BY id LIMIT 20;
```

## Q31. What is a connection pool and why is it important?

Opening a DB connection is expensive (handshake, auth, memory). A **connection pool** reuses a fixed set of open connections across requests. Frameworks do this by default (e.g., Laravel's connection pool / server connection reuse, PostgreSQL PgBouncer, MySQL ProxySQL). Prevents connection exhaustion under concurrent load.

## Q32. How do you back up a MySQL database and why does replication matter?

- **Logical dump:** `mysqldump -u user -p db > db.sql` — portable, but slow for large DBs.
- **Physical backup:** copy raw data files (fast restore).
- **Binary log / PITR:** point-in-time recovery to any moment.
- **Replication** (primary → replica): keeps a live copy for reads and failover; `async` by default, `semi-sync`/`group replication` for stronger guarantees.

## Q33. What is sharding vs partitioning?

**Partitioning** splits a table's rows across storage within the same database instance (one logical table, multiple partitions — often by date or hash). **Sharding** distributes data across multiple database *servers/instances* (each shard holds a subset of rows) for horizontal scale. Sharding adds complexity: cross-shard joins/queries are hard, and you must pick the shard key carefully to avoid hot spots.

## Q34. What is a B-Tree index and why does MySQL use it?

A **B-Tree** is a balanced multi-way search tree that keeps data sorted and supports O(log n) lookups, range scans, and ordered traversal. It's disk-friendly because nodes are sized to fill disk pages (fewer disk I/Os). MySQL's default InnoDB indexes are B-Trees. (Memory tables/analytics may use hash indexes, which are O(1) but can't do range scans.)

## Q35. What is the difference between `INNER JOIN` and `EXISTS`?

Both can filter, but they behave differently if there are duplicates. `INNER JOIN` can produce duplicate rows if the joined table has multiple matches. `EXISTS` stops at the first match and never returns duplicates from the subquery side — often faster when you only need to test existence.

```sql
-- INNER JOIN (may duplicate)
SELECT e.* FROM employees e JOIN departments d ON e.dept_id = d.id WHERE d.active = 1;

-- EXISTS (no duplicates, usually faster for membership tests)
SELECT e.* FROM employees e
WHERE EXISTS (SELECT 1 FROM departments d WHERE d.id = e.dept_id AND d.active = 1);
```

## Q36. How do you handle race conditions / lost updates in a transaction?

Use **locking reads** or increment in a single atomic statement.

```sql
-- Lost update: read-modify-write in two transactions can overwrite each other
-- Fix 1: atomic update
UPDATE accounts SET balance = balance - 100 WHERE id = 1;

-- Fix 2: pessimistic lock (locking read)
SELECT balance FROM accounts WHERE id = 1 FOR UPDATE;
-- then update, within the same transaction
```

## Q37. What is the difference between `CHAR`, `VARCHAR`, `TEXT`?

`CHAR(n)` — fixed length, padded, fastest for fixed-size codes.
`VARCHAR(n)` — variable length up to n, +1-2 bytes length prefix, best for most text.
`TEXT` — variable up to 64KB, stored off-row in InnoDB (slower for in-row ops), can't have a default in some versions, no full index prefix by default.

## Q38. What is `EXPLAIN` telling you?

`EXPLAIN <query>` shows the execution plan without running it:
- **type** — access method: `const` / `ref` (great, uses index) → `range` (good) → `ALL` (full scan, bad).
- **key** — which index was used (`NULL` = none).
- **rows** — estimated rows scanned (lower is better).
- **Extra**: `Using index` (covering, great), `Using filesort` (needs sorting), `Using temporary` (creates temp table — often a red flag in GROUP BY).

Use `EXPLAIN ANALYZE` (MySQL 8.0.18+) for actual time/cost.

## Q39. What are the differences between SQL vs NoSQL, and when would you pick each?

**SQL:** schema/ACID, joins, strong consistency — great for transactions, relational data (orders, users, financials).
**NoSQL:** flexible schema, horizontal scale, eventual consistency — great for high-volume, rapidly-changing or non-relational data (feeds, session stores, telemetry, graphs).
Examples: key-value (Redis), document (MongoDB), wide-column (Cassandra), graph (Neo4j). Polyglot persistence = using the right store per workload.

## Q40. What does `GROUP BY` do internally and how can it be slow?

`GROUP BY` groups rows by the key and applies aggregates. If no index supports the group key, MySQL may create a **temporary table** + **filesort** (slow). A covering/matching index on the GROUP BY column avoids this. Also beware grouping on non-sargable expressions.

## Q41. CTEs vs subqueries — what's the difference?

A **CTE** (`WITH name AS (SELECT ...)`) gives a subquery a name and purpose; it can be referenced again, supports recursion, and improves readability. It's logically similar to a derived table/subquery but cleaner for multi-step logic.

```sql
WITH high_salary AS (
    SELECT department_id, AVG(salary) AS avg_sal
    FROM employees GROUP BY department_id
)
SELECT * FROM high_salary WHERE avg_sal > 80000;
```

## Q42. What are transactions used for in an application (spread of consistency)?

Transactions group multiple statements so they succeed or fail together — e.g., transferring money (debit + credit), creating an order (order + order_items + inventory decrement). Wrap in `BEGIN ... COMMIT/ROLLBACK`. In Django/Laravel use `transaction()` / `DB::transaction()`.

```sql
START TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;  -- or ROLLBACK if either fails
```

---

## Common Mistakes to Avoid (SQL interviews + work)

```sql
-- Mistake 1: Using GROUP BY without aggregating the other selected columns
SELECT name, department_id, COUNT(*) FROM employees GROUP BY department_id;
-- name is not in GROUP BY and not aggregated -> error / wrong in ONLY_FULL_GROUP_BY

-- Mistake 2: Applying functions to indexed columns kills the index
WHERE YEAR(hire_date) = 2024        -- no index use
WHERE hire_date >= '2024-01-01' AND hire_date < '2025-01-01'  -- uses index

-- Mistake 3: Leading wildcard LIKE
WHERE name LIKE '%abc'              -- can't use index
WHERE name LIKE 'abc%'              -- prefix can use index

-- Mistake 4: Using WHERE on the result of an aggregate (should be HAVING)
-- WHERE COUNT(*) > 5   ->  HAVING COUNT(*) > 5

-- Mistake 5: Deep LIMIT offsets instead of keyset pagination
-- LIMIT 1000000, 20   ->  WHERE id > cursor LIMIT 20

-- Mistake 6: String concatenating user input (SQL injection)
-- f"SELECT * FROM users WHERE name = '{user_input}'"  ->  use parameterized queries

-- Mistake 7: N+1 — querying per row in a loop instead of JOIN / IN (...)

-- Mistake 8: SELECT * in production queries
-- Wastes bandwidth, prevents covering index usage, breaks when schema changes.
-- Always select only the columns you need.

-- Mistake 9: Not using EXPLAIN before optimizing
-- Guessing at indexes without looking at the query plan leads to wasted effort.

-- Mistake 10: Forgetting that NULL != NULL
-- WHERE col = NULL never matches; use WHERE col IS NULL.
-- COUNT(col) ignores NULLs; COUNT(*) counts all rows.
```

---

## SQL Query Patterns Cheat-Sheet

```sql
-- Top-N per group
SELECT * FROM (
  SELECT e.*, ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) rn
  FROM employees e
) t WHERE rn <= 3;

-- Second highest salary
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- Rows with no match (LEFT JOIN ... IS NULL)
SELECT c.id FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;

-- Find duplicates
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;

-- Eliminate duplicates in a table
DELETE u1 FROM users u1 JOIN users u2
  ON u1.email = u2.email AND u1.id > u2.id;

-- Date-range filter that uses an index
WHERE created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY);
```

---

## Cheat-Sheet: SQL Keywords Quick Reference

| Keyword | Category | Purpose |
|---|---|---|
| `SELECT` | DML | Retrieve data |
| `INSERT INTO` | DML | Add rows |
| `UPDATE ... SET` | DML | Modify rows |
| `DELETE FROM` | DML | Remove rows |
| `CREATE TABLE` | DDL | Define table structure |
| `ALTER TABLE` | DDL | Modify table structure |
| `DROP TABLE` | DDL | Delete table entirely |
| `TRUNCATE TABLE` | DDL | Remove all rows, reset auto-increment |
| `CREATE INDEX` | DDL | Build an index |
| `JOIN ... ON` | DML | Combine rows from multiple tables |
| `WHERE` | DML | Filter rows before grouping |
| `GROUP BY` | DML | Group rows for aggregation |
| `HAVING` | DML | Filter groups after aggregation |
| `ORDER BY` | DML | Sort result set |
| `LIMIT` | DML | Cap number of returned rows |
| `UNION` | DML | Combine results (dedup) |
| `UNION ALL` | DML | Combine results (keep dupes) |
| `EXISTS` | DML | Check subquery has any rows |
| `IN` | DML | Match against a set |
| `BETWEEN` | DML | Range filter (inclusive) |
| `LIKE` | DML | Pattern matching (% and _) |
| `CASE WHEN` | DML | Conditional logic in query |
| `COALESCE` | DML | First non-NULL value |
| `IFNULL` | DML | MySQL-specific NULL replacement |
| `START TRANSACTION` | TCL | Begin transaction |
| `COMMIT` | TCL | Persist transaction changes |
| `ROLLBACK` | TCL | Undo transaction changes |
| `SAVEPOINT` | TCL | Partial rollback marker |
| `GRANT` | DCL | Give privileges |
| `REVOKE` | DCL | Remove privileges |

---

## Cheat-Sheet: Isolation Levels Detail

| Level | Dirty Read | Non-Repeatable Read | Phantom Read | Performance |
|---|---|---|---|---|
| READ UNCOMMITTED | YES | YES | YES | fastest |
| READ COMMITTED | no | YES | YES | fast |
| REPEATABLE READ | no | no | YES (MySQL gap locks prevent most) | moderate |
| SERIALIZABLE | no | no | no | slowest |

**Key terms:**
- **Dirty read:** reading uncommitted data from another transaction.
- **Non-repeatable read:** same query returns different results within one transaction (another committed between reads).
- **Phantom read:** new rows appear between two reads of the same range (another transaction inserted and committed).

MySQL default: `REPEATABLE READ` with InnoDB gap locks that prevent most phantom reads in practice.

---

## Cheat-Sheet: Index Rules (When to Index and When Not To)

**Index these:**
- Columns in WHERE clauses (equality and range).
- Columns in JOIN conditions (foreign keys).
- Columns in ORDER BY (avoid filesort).
- Columns used in GROUP BY.
- Low-cardinality columns used with equality (e.g., `status = 'active'`).

**Avoid indexing:**
- Small tables (< 1000 rows) — full scan is faster.
- Columns rarely used in queries.
- Frequently updated columns (index maintenance overhead).
- Very wide columns (wastes index space).

**Index best practices:**
- Use composite index for multi-column WHERE; put the most selective column first.
- Covering index = SELECT + WHERE columns all in the index (no table lookup).
- Use `EXPLAIN` to verify the index is actually used.
- Don't over-index: each index slows down writes.

---

## Cheat-Sheet: JOIN Visual Guide

```
INNER JOIN:          LEFT JOIN:           RIGHT JOIN:         FULL OUTER JOIN:
  A   B                A   B                A   B                A   B
 / \ / \             / \ / \             / \ / \             / \ / \
|  X   |             |  X   |             |   X  |             | X X |
 \ / \ /             \ / \ /             \ / \ /             \ / \ /
  only both           all A + matches     all B + matches      everything

-- MySQL FULL OUTER: LEFT JOIN UNION RIGHT JOIN

CROSS JOIN:          SELF JOIN:
A x B                A joined with itself
cartesian product    (employee.manager_id = manager.id)
every combo          (useful for hierarchies)
```

---

## Cheat-Sheet: Window Functions Reference

| Function | Purpose | When to use |
|---|---|---|
| `ROW_NUMBER()` | Sequential number per partition | Dedup (keep one row per group) |
| `RANK()` | Rank with gaps on ties | Leaderboards (ties skip numbers) |
| `DENSE_RANK()` | Rank without gaps on ties | Leaderboards (ties share number) |
| `LAG(col, n)` | Value from n rows before | Compare with previous row |
| `LEAD(col, n)` | Value from n rows after | Compare with next row |
| `SUM() OVER` | Running or partition total | Running totals, cumulative sums |
| `AVG() OVER` | Running or partition average | Moving averages |
| `NTILE(n)` | Split into n buckets | Percentile calculations, data binning |
| `FIRST_VALUE(col)` | First value in window frame | Compare with first row in group |
| `LAST_VALUE(col)` | Last value in window frame | Compare with last row in group |

**Syntax template:**
```sql
FUNCTION() OVER (
    PARTITION BY group_column
    ORDER BY sort_column
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW  -- window frame
)
```

---

## Query Writing Drill: 10 Problems with Answers

### Drill 1: Find the second highest salary (no LIMIT tricks)
```sql
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

### Drill 2: Find employees who earn more than their department average
```sql
SELECT e.name, e.salary, e.department_id
FROM employees e
WHERE e.salary > (
    SELECT AVG(salary) FROM employees
    WHERE department_id = e.department_id
);
```
Better with a CTE:
```sql
WITH dept_avg AS (
    SELECT department_id, AVG(salary) AS avg_sal
    FROM employees GROUP BY department_id
)
SELECT e.name, e.salary
FROM employees e JOIN dept_avg d ON e.department_id = d.department_id
WHERE e.salary > d.avg_sal;
```

### Drill 3: Delete duplicate rows keeping the one with the lowest id
```sql
DELETE e1 FROM employees e1
INNER JOIN employees e2
ON e1.email = e2.email AND e1.id > e2.id;
```

### Drill 4: Monthly revenue with running total
```sql
SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS month,
    SUM(amount) AS monthly_revenue,
    SUM(SUM(amount)) OVER (ORDER BY DATE_FORMAT(order_date, '%Y-%m')) AS running_total
FROM orders
GROUP BY DATE_FORMAT(order_date, '%Y-%m');
```

### Drill 5: Find departments with no employees
```sql
SELECT d.id, d.name
FROM departments d
LEFT JOIN employees e ON e.department_id = d.id
WHERE e.id IS NULL;
```
Alternative with NOT EXISTS:
```sql
SELECT d.id, d.name
FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.department_id = d.id);
```

### Drill 6: Rank employees by salary, assign dense_rank, find top 3 per department
```sql
SELECT * FROM (
    SELECT name, department_id, salary,
           DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS drnk
    FROM employees
) ranked
WHERE drnk <= 3;
```

### Drill 7: Percentage contribution of each employee to total salary
```sql
SELECT name, salary,
       ROUND(salary * 100.0 / SUM(salary) OVER(), 2) AS pct_contribution
FROM employees;
```

### Drill 8: Find consecutive login days (gaps and islands)
```sql
WITH numbered AS (
    SELECT user_id, login_date,
           login_date - INTERVAL ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date) DAY AS grp
    FROM logins
)
SELECT user_id, MIN(login_date) AS start_date, MAX(login_date) AS end_date,
       COUNT(*) AS consecutive_days
FROM numbered
GROUP BY user_id, grp
HAVING COUNT(*) >= 3;
```

### Drill 9: Pivot rows to columns (conditional aggregation)
```sql
SELECT student_id,
       MAX(CASE WHEN subject = 'Math' THEN score END) AS math,
       MAX(CASE WHEN subject = 'Science' THEN score END) AS science,
       MAX(CASE WHEN subject = 'English' THEN score END) AS english
FROM scores
GROUP BY student_id;
```

### Drill 10: Find customers who placed orders in every month of 2024
```sql
SELECT customer_id
FROM orders
WHERE YEAR(order_date) = 2024
GROUP BY customer_id
HAVING COUNT(DISTINCT MONTH(order_date)) = 12;
```

---

## Quick-Reference Glossary

| Term | Definition |
|---|---|
| **ACID** | Atomicity, Consistency, Isolation, Durability — transaction guarantees |
| **B-Tree** | Balanced search tree used for MySQL indexes; O(log n) lookups |
| **CTE** | Common Table Expression — named subquery using WITH |
| **Clustered Index** | Determines physical row order; one per table (InnoDB: PK) |
| **Deadlock** | Two transactions blocking each other's locks indefinitely |
| **EXPLAIN** | Shows the query execution plan without running it |
| **Gap Lock** | Locks a range of index values to prevent phantom reads |
| **Isolation Level** | Trade-off between consistency and concurrency for transactions |
| **Materialized View** | Physically stored query results (not in MySQL natively) |
| **N+1 Problem** | 1 query for a list + N queries per item; fix with JOIN or IN |
| **Non-Clustered Index** | Separate structure pointing to row data; many per table |
| **Partitioning** | Splitting one table's rows across storage within one instance |
| **Phantom Read** | New rows appear between two range reads in one transaction |
| **Row-Level Lock** | Lock only the affected rows, not the whole table |
| **Sargable** | Query condition can use an index (no functions on the column) |
| **Sharding** | Distributing data across multiple DB servers for horizontal scale |
| **Stored Procedure** | Precompiled SQL program stored in the DB |
| **Transaction** | Group of statements that succeed or fail atomically |
| **Trigger** | SQL code that runs automatically on INSERT/UPDATE/DELETE |
| **Window Function** | Computation over a set of rows without collapsing them |
| **Covering Index** | Index contains all columns needed by a query (no table lookup) |

---

## Chapter Quiz (5 MCQ)

1. Which operation removes all rows and resets auto-increment, but keeps the table?
   a) DELETE  b) TRUNCATE  c) DROP  d) ALTER
   **Answer: b**

2. A table has how many PRIMARY KEYs?
   a) 0  b) 1  c) many  d) unlimited
   **Answer: b**

3. `HAVING` filters:
   a) rows before GROUP BY  b) groups after aggregation  c) columns  d) indexes
   **Answer: b**

4. Which index type does InnoDB store the primary data in?
   a) hash  b) B-Tree (clustered)  c) bitmap  d) full-text
   **Answer: b**

5. `WHERE name LIKE '%abc'` fails to use an index because of:
   a) the equals sign  b) the leading wildcard `%`  c) lowercase  d) the column name
   **Answer: b**

---

## Next
Continue to the other interview books for core CS — see `00-core-cs/books/` (Networks, OS) for the companion theory Q&A sets, and `02-sql/interview/qa.md` for the general question bank that links back to these topics.
