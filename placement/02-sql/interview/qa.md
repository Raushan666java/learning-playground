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

## Next

- Continue with [03-dsa/interview/qa.md](../03-dsa/interview/qa.md) for data structures and algorithms interview prep
- See [02-sql/practice/](../02-sql/practice/) for hands-on SQL exercises
- Review the DBMS theory book for deeper normalization, transactions, and indexing concepts
