# DBMS — Complete Guide

---

## Learning Objectives
- Understand DBMS fundamentals
- Learn normalization
- Learn transactions
- Learn indexing
- Master interview questions

---

## 1. What is DBMS?

```
DBMS = Database Management System

Types:
- Hierarchical
- Network
- Relational (SQL)
- NoSQL
```

---

## 2. SQL vs NoSQL

```
Feature         SQL                 NoSQL
────────────────────────────────────────────
Structure       Structured          Unstructured
Schema          Fixed schema        Dynamic schema
Scaling         Vertical            Horizontal
ACID            Yes                 Eventual consistency
Examples        MySQL, PostgreSQL   MongoDB, Redis
```

---

## 3. Normalization

### First Normal Form (1NF)
```
- Atomic values (no multi-valued attributes)
- Unique column names
- Each row is unique
```

### Second Normal Form (2NF)
```
- In 1NF
- No partial dependency (non-key depends on full primary key)
```

### Third Normal Form (3NF)
```
- In 2NF
- No transitive dependency (non-key depends on another non-key)
```

### BCNF
```
- In 3NF
- Every determinant is a candidate key
```

### Worked Example: 1NF → BCNF
Start with a single unnormalized table capturing student course enrollments.

| StudentID | StudentName | Course | Instructor | Grade |
|-----------|-------------|--------|------------|-------|
| S1        | Alice       | DBMS   | Prof. Rao  | A     |
| S1        | Alice       | OS     | Prof. Sen   | B     |
| S2        | Bob         | DBMS   | Prof. Rao  | A     |

**1NF violation**: the table is already atomic (single values per cell), but a common 1NF
violation is a cell holding a list, e.g. `(DBMS, OS)` or `Alice, Bob` in one cell. To reach 1NF
we split those multi-valued cells into separate rows and give every row a unique key
(`StudentID + Course`).

**Partial dependency** (a violation of 2NF): `StudentName` depends only on `StudentID`, not on
the full key `(StudentID, Course)`. To reach 2NF, split into:
```
Student(StudentID, StudentName)
Enrollment(StudentID, Course, Grade)
```

**Transitive dependency** (a violation of 3NF): if we added `Instructor_Phone` that depended on
`Instructor`, then `Grade → Instructor → Instructor_Phone` would be transitive. We remove it by
splitting into a `Course(Course, Instructor)` or `Instructor(Instructor, Phone)` table.

**BCNF**: in the `Enrollment` table there could be a column that is a determinant but not a
candidate key. For example, if every course is taught by exactly one instructor, then
`Course → Instructor`, but `Course` is not a candidate key (a student takes many courses), so
the table is not in BCNF even if it is in 3NF. We normalize by moving `Course`, `Instructor`
into their own `Course(Course, Instructor)` table.

**Takeaway**: the normal forms remove redundancy and update anomalies (insert/update/delete) by
ensuring every non-key attribute depends on the whole key, nothing but the key.

---

## 4. ACID Properties

```
Atomicity:     All or nothing
Consistency:   Valid state transitions
Isolation:     Concurrent transactions don't interfere
Durability:    Committed data persists
```

### ACID in Action: A Money Transfer
Transfer ₹100 from account A to account B.

```sql
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 100 WHERE id = 'A';  -- deduct
UPDATE accounts SET balance = balance + 100 WHERE id = 'B';  -- credit
COMMIT;   -- or ROLLBACK if either step fails
```

- **Atomicity**: if the second UPDATE fails, the whole transaction rolls back and A's balance is
  restored. The bank is never left with money taken from A and not credited to B.
- **Consistency**: the sum of balances is unchanged before and after; any constraint (e.g.
  balance >= 0) is preserved.
- **Isolation**: concurrent transfers from or to A do not see partial state; each transaction
  behaves as if it ran alone.
- **Durability**: once COMMIT returns, the new balances survive a power cut or crash.

```
States:
Active → Partially Committed → Committed
Active → Failed → Aborted (rollback)
```

---

## 5. Transactions

### Transaction States
```
Active → Partially Committed → Committed
Active → Failed → Aborted
```

### Concurrency Control
```
Lock-Based:
  - Binary Lock
  - Shared/Exclusive Lock
  - Two-Phase Locking (2PL)

Timestamp-Based:
  - Order transactions by timestamp
```

### Deadlock
```
Two transactions waiting for each other
Prevention: Wait-die, Wound-wait
Detection: Wait-for graph
```

---

## 6. Indexing

### What is Indexing?
```
Data structure to speed up queries
Similar to book index
```

### Types of Index
```
Primary Index:   On primary key
Secondary Index: On non-primary column
Clustered Index: Physical order matches index
Non-clustered:   Logical order differs from physical
```

### B-Tree Index
```
Self-balancing tree
O(log n) search
Most common index type
```

### Hash Index
```
Hash table based
O(1) average lookup
Good for equality queries
```

---

## 7. Joins

### Inner Join
```
Returns matching rows from both tables
SELECT * FROM A INNER JOIN B ON A.id = B.id
```

### Left Join
```
All rows from left, matching from right
SELECT * FROM A LEFT JOIN B ON A.id = B.id
```

### Right Join
```
All rows from right, matching from left
SELECT * FROM A RIGHT JOIN B ON A.id = B.id
```

### Full Outer Join
```
All rows from both tables
SELECT * FROM A FULL OUTER JOIN B ON A.id = B.id
```

### Cross Join
```
Cartesian product
SELECT * FROM A CROSS JOIN B
```

---

## 8. Views

```
Virtual table based on query
Doesn't store data physically
Used for security and simplicity

CREATE VIEW view_name AS
SELECT column1, column2 FROM table WHERE condition
```

---

## 9. Stored Procedures

```
Pre-compiled SQL code
Stored in database
Reusable and maintainable

CREATE PROCEDURE procedure_name
AS
BEGIN
  -- SQL statements
END
```

---

## 10. Triggers

```
Automatic action on event
Types: BEFORE, AFTER, INSTEAD OF

CREATE TRIGGER trigger_name
BEFORE INSERT ON table_name
FOR EACH ROW
BEGIN
  -- SQL statements
END
```

---

## 11. Transactions & Isolation Levels

### Problems Without Isolation
- **Dirty read**: a transaction reads uncommitted changes from another transaction.
- **Non-repeatable read**: the same row read twice returns different values because another
  transaction committed in between.
- **Phantom read**: the same query returns a different set of rows because another transaction
  inserted/deleted rows.

### Isolation Levels
```
Level              Dirty Read   Non-repeatable   Phantom
────────────────────────────────────────────────────────────
Read Uncommitted   Possible     Possible         Possible
Read Committed     Prevented    Possible         Possible
Repeatable Read    Prevented    Prevented        Possible (usually)
Serializable       Prevented    Prevented        Prevented
```

Trade-off: stronger isolation = safer but lower concurrency. **Serializable** gives the highest
consistency but the least concurrency. Most databases default to Read Committed (PostgreSQL/Oracle)
or Repeatable Read (MySQL InnoDB).

### Locking
- **Shared lock (S)**: multiple transactions may hold S locks to read the same data.
- **Exclusive lock (X)**: only one transaction may hold X to write, and others must wait.
- **Two-Phase Locking (2PL)**: a transaction grows (acquires locks) then shrinks (releases). Strict
  2PL holds write locks until commit, which guarantees serializability and avoids cascading aborts.

### Deadlock in a Database
```
T1: LOCK row A; then wait for row B
T2: LOCK row B; then wait for row A
```
Each holds a lock the other wants → deadlock. Databases detect cycles in a wait-for graph and
roll back one victim transaction. Applications retry the aborted transaction.

---

## 12. Indexing Deep Dive

### B-Tree vs Hash Index
```
Property        B-Tree                Hash
─────────────────────────────────────────────────────────
Lookup type     Range + equality      Equality only
Typical cost    O(log n)              O(1) average
Ordering        Sorted, useful for    No ordering, cannot
                ORDER BY, <, >        sort or range scan
Use case        General queries       Key-value lookups
```
A B-tree index supports `WHERE id > 100` and `ORDER BY name`; a hash index supports only
`WHERE id = 5`. Hash indexes are great for exact-match dictionary lookups but useless for
range scans.

### Covered Index
A **covered index** contains all columns needed by a query, so the database never reads the table
rows:
```sql
CREATE INDEX idx_emp_dept ON employees(dept, salary);

SELECT dept, salary FROM employees WHERE dept = 'IT';
```
Both `dept` and `salary` are in the index → index-only scan, no table access.

### When an Index Hurts
- Adds overhead on every INSERT/UPDATE/DELETE (must maintain the index tree).
- Takes disk and memory space.
- Low-selectivity columns (e.g. a boolean) rarely help.
- Too many single-column indexes where a composite index would do; the optimizer may pick the
  wrong one.
- A query using a function on the indexed column (`WHERE YEAR(dob) = 2000`) often can't use the
  index unless it is a functional index.

---

## 13. Joins vs Subqueries

### Join
```sql
SELECT e.name, d.name
FROM employees e
JOIN departments d ON e.dept_id = d.id;
```

### Subquery
```sql
SELECT name
FROM employees
WHERE dept_id IN (SELECT id FROM departments WHERE location = 'Pune');
```
Often equivalent to the join. The optimizer may rewrite one into the other, so performance
differences are usually small. Guidelines:
- Use JOINs when you need columns from both tables.
- Use subqueries / derived tables for scalar comparisons or aggregates (e.g. "employees with
  salary above the average").
- A correlated subquery that runs per row can be slow; a join or a window function may be faster.

---

## 14. Sharding vs Partitioning

```
Partitioning                          Sharding
────────────────────────────────────────────────────────────
Splits one table within ONE database Splits data across MULTIPLE databases/servers
Same schema, logical division        Each shard is a full independent DB
Helps manage large tables, archiving Distributes load and scales horizontally
Transparent to app (mostly)          App/router must know which shard has the data
E.g. partition by range on date      E.g. shard key = user_id % 10
```

**Shard key** choice matters: a bad shard key makes one server a hot spot. Consistent hashing
keeps data balanced when shards are added/removed.

---

## 15. SQL vs NoSQL Decision Table

```
Ask yourself                        Choose
────────────────────────────────────────────────────────────
Need strong consistency & joins?    SQL
Fixed, well-defined schema?         SQL
Complex transactions (ACID)?        SQL
Relational data with relationships? SQL
Huge scale, horizontal write scale? NoSQL
Flexible / evolving schema?         NoSQL
High write throughput, sessions?    NoSQL (e.g. Redis)
Document-style data (JSON)?         NoSQL (MongoDB)
Graph relationships?                NoSQL (Neo4j)
```
There is no universally "best"; many systems are polyglot — SQL for transactional data and NoSQL
for caching/search/analytics.

---

## 16. Common Mistakes

- **Treating 2NF/3NF as "splitting everything"**: normalizing too aggressively causes many joins.
- **Forgetting that denormalization is a deliberate, performance-driven choice**, not an error.
- **Claiming hash indexes are better than B-trees for everything**: they fail range queries.
- **Confusing the `-2` in subnetting or forgetting the `-1` for "most common index"** (B-tree).
- **Saying TRUNCATE cannot be rolled back in all cases**: in some DBs it can within a transaction.
- **Mixing up 401 vs 403 equivalents in SQL auth** — not a DB concern, but a common interview
  follow-up.
- **Using an index on every column**: writes slow down; the optimizer may ignore useless indexes.

---

## Interview Questions

### Q1: What is normalization?
**Answer:** Process of organizing data to reduce redundancy. Forms: 1NF, 2NF, 3NF, BCNF.

### Q2: What is ACID?
**Answer:** Atomicity, Consistency, Isolation, Durability. Properties ensuring reliable transactions.

### Q3: Difference between DELETE, TRUNCATE, DROP?
**Answer:**
- DELETE: Removes rows, can rollback
- TRUNCATE: Removes all rows, faster, cannot rollback
- DROP: Removes table entirely

### Q4: What is indexing?
**Answer:** Data structure to speed up queries. B-Tree most common.

### Q5: What is a view?
**Answer:** Virtual table based on query. Doesn't store data.

### Q6: What is a stored procedure?
**Answer:** Pre-compiled SQL code stored in database. Reusable.

### Q7: What is a trigger?
**Answer:** Automatic action on event (INSERT, UPDATE, DELETE).

### Q8: What is deadlock?
**Answer:** Two transactions waiting for each other. Prevention and detection techniques.

### Q9: What is the difference between WHERE and HAVING?
**Answer:**
- WHERE: Filters rows before GROUP BY
- HAVING: Filters groups after GROUP BY

### Q10: What is a composite key?
**Answer:** Primary key consisting of two or more columns.

### Q11: Explain the four isolation levels with an example of a dirty read.
**Answer:** Read Uncommitted, Read Committed, Repeatable Read, and Serializable. Under Read
Uncommitted a transaction T1 can read a balance changed by T2 before T2 commits; if T2 rolls
back, T1 read a dirty (never-committed) value.

### Q12: What is the difference between shared and exclusive locks?
**Answer:** Multiple transactions can hold shared locks simultaneously for reading the same row.
An exclusive lock grants write access to only one transaction at a time and conflicts with
both other exclusive locks and shared locks, forcing others to wait.

### Q13: When does an index hurt query performance?
**Answer:** An index adds write overhead during INSERT/UPDATE/DELETE, consumes storage, and can
be ignored by the optimizer if the column has low selectivity or a function is applied to it.
Too many redundant indexes can slow writes without helping reads.

### Q14: What is the difference between sharding and partitioning?
**Answer:** Partitioning splits a table logically within a single database/server. Sharding
distributes data across multiple independent database servers (or shards) to scale horizontally;
the application or a router must determine which shard stores a given row based on the shard key.

### Q15: How would you detect and resolve a database deadlock?
**Answer:** The DBMS builds a wait-for graph of transactions and their locks; when it detects a
cycle it chooses a victim, rolls back its transaction, and raises a deadlock error. Applications
catch the error and retry the transaction, typically a bounded number of times with a short delay.

---

## Exercises

1. Normalize the following table to BCNF and justify each step: `Orders(OrderID, CustomerID,
   CustomerName, ProductCode, ProductName, Qty, OrderDate)` given `CustomerID → CustomerName`
   and `ProductCode → ProductName`.
2. Write a SQL transaction that transfers money between two accounts and rolls back correctly if
   the destination account does not exist. Explain how each ACID property is enforced.
3. For the table `Employee(EmpID, DeptID, DeptName, ManagerID)`, create the SQL that renames a
   department and show what anomaly would occur without normalization.
4. Given a 10 GB `Orders` table where the app queries `WHERE order_date BETWEEN ...` and
   `WHERE order_id = ?`, recommend indexes (composite, covered, B-tree or hash) and justify.
5. Explain which isolation level you would choose for (a) a banking ledger, (b) a read-heavy
   analytics dashboard, and (c) a shopping cart. Justify with the anomalies each must prevent.
6. Model a shard key for a multi-tenant SaaS where one customer can be very large. Why might
   `tenant_id` work or fail?

## Summary

```
Concept         Key Points
────────────────────────────────────
Normalization   1NF, 2NF, 3NF, BCNF
ACID            Atomicity, Consistency, Isolation, Durability
Indexing        B-Tree, Hash, covered index
Isolation       4 levels, dirty/non-repeatable/phantom reads
Locking         Shared/Exclusive, 2PL, deadlock
Joins           Inner, Left, Right, Full, Cross
Sharding        Horizontal scale, shard key
SQL vs NoSQL    Consistency/joins vs scale/flexibility
Views           Virtual tables
Triggers        Automatic actions
```
