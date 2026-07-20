# SQL — Interview Q&A

## Q1: Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN.
**A**: INNER JOIN returns only rows with matches in both tables. LEFT JOIN returns all rows from the left table, with NULLs for unmatched right rows. FULL OUTER JOIN returns all rows from both tables, putting NULLs where no match exists.

## Q2: What are window functions? Give an example.
**A**: Window functions perform calculations across a set of rows related to the current row without collapsing them. For example, `ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC)` assigns a rank to each employee within their department.

## Q3: How does database indexing work and what are trade-offs?
**A**: Indexes are sorted data structures (B-Tree or Hash) that speed up lookups and sorts by reducing I/O. Trade-offs include slower writes (index must be updated), increased disk usage, and the need for query planner analysis to choose the right columns.

## Q4: What is normalization? Explain 1NF, 2NF, and 3NF.
**A**: Normalization reduces data redundancy by splitting tables. 1NF requires atomic columns with no repeating groups. 2NF requires 1NF plus every non-key column fully dependent on the primary key. 3NF requires 2NF plus no transitive dependencies on non-key columns.

## Q5: Explain the difference between UNION and JOIN.
**A**: UNION combines rows from two queries with the same column structure vertically, deduplicating results. JOIN combines columns from different tables horizontally based on a related key. Use UNION ALL to skip dedup for performance.

## Q6: What is a transaction and what are ACID properties?
**A**: A transaction groups multiple SQL statements into a single unit that either commits or rolls back fully. ACID stands for Atomicity, Consistency, Isolation, and Durability—guaranteeing reliable processing even during failures or concurrency.

## Q7: What's the difference between clustered and non-clustered indexes?
**A**: A clustered index determines the physical order of data on disk—each table can have only one (like a dictionary). A non-clustered index is a separate structure pointing to data rows—you can have many (like a book's index).

## Q8: How do you optimize a slow query?
**A**: Check the execution plan to find full table scans, then add appropriate indexes. Avoid SELECT *, use EXISTS instead of IN for subqueries, filter early with WHERE, and consider partitioning large tables or rewriting complex joins.

## Q9: What is the difference between DELETE, TRUNCATE, and DROP?
**A**: DELETE removes rows one by one (can be rolled back, triggers fire). TRUNCATE deallocates data pages fast (minimal logging, cannot be rolled back easily, resets identity). DROP removes the entire table structure and data from the schema.

## Q10: Explain CTE (Common Table Expression) and when to use it.
**A**: A CTE is a named temporary result set defined with `WITH` that exists only for a single query. It improves readability for recursive queries (e.g., org hierarchies) and complex multi-step aggregations without creating temporary tables.
