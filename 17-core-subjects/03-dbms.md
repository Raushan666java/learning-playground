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

---

## 4. ACID Properties

```
Atomicity:     All or nothing
Consistency:   Valid state transitions
Isolation:     Concurrent transactions don't interfere
Durability:    Committed data persists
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

---

## Summary

```
Concept         Key Points
────────────────────────────────────
Normalization   1NF, 2NF, 3NF, BCNF
ACID            Atomicity, Consistency, Isolation, Durability
Indexing        B-Tree, Hash
Joins           Inner, Left, Right, Full, Cross
Views           Virtual tables
Triggers        Automatic actions
```
