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
