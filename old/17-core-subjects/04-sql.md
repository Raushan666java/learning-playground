# SQL — Complete Guide

---

## Learning Objectives
- Master SQL queries
- Learn advanced SQL
- Practice 50+ queries
- Master interview questions

---

## 1. Basic Queries

### SELECT
```sql
SELECT * FROM users;
SELECT name, email FROM users;
SELECT DISTINCT country FROM users;
SELECT name, salary * 12 AS annual_salary FROM users;
```

### WHERE
```sql
SELECT * FROM users WHERE age > 18;
SELECT * FROM users WHERE country = 'India';
SELECT * FROM users WHERE age BETWEEN 18 AND 25;
SELECT * FROM users WHERE country IN ('India', 'USA');
SELECT * FROM users WHERE name LIKE '%john%';
SELECT * FROM users WHERE email IS NOT NULL;
```

### ORDER BY
```sql
SELECT * FROM users ORDER BY name ASC;
SELECT * FROM users ORDER BY salary DESC;
SELECT * FROM users ORDER BY country, name;
```

### LIMIT
```sql
SELECT * FROM users LIMIT 10;
SELECT * FROM users LIMIT 10 OFFSET 20;
```

---

## 2. Aggregate Functions

```sql
SELECT COUNT(*) FROM users;
SELECT AVG(salary) FROM users;
SELECT MAX(salary) FROM users;
SELECT MIN(salary) FROM users;
SELECT SUM(salary) FROM users;
```

### GROUP BY
```sql
SELECT country, COUNT(*) FROM users GROUP BY country;
SELECT country, AVG(salary) FROM users GROUP BY country;
```

### HAVING
```sql
SELECT country, COUNT(*) 
FROM users 
GROUP BY country 
HAVING COUNT(*) > 10;
```

---

## 3. Joins

### Inner Join
```sql
SELECT users.name, orders.amount
FROM users
INNER JOIN orders ON users.id = orders.user_id;
```

### Left Join
```sql
SELECT users.name, orders.amount
FROM users
LEFT JOIN orders ON users.id = orders.user_id;
```

### Right Join
```sql
SELECT users.name, orders.amount
FROM users
RIGHT JOIN orders ON users.id = orders.user_id;
```

### Full Outer Join
```sql
SELECT users.name, orders.amount
FROM users
FULL OUTER JOIN orders ON users.id = orders.user_id;
```

### Cross Join
```sql
SELECT users.name, products.name
FROM users
CROSS JOIN products;
```

### Self Join
```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
INNER JOIN employees m ON e.manager_id = m.id;
```

---

## 4. Subqueries

### WHERE Subquery
```sql
SELECT * FROM users 
WHERE id IN (SELECT user_id FROM orders WHERE amount > 100);
```

### FROM Subquery
```sql
SELECT * FROM (
    SELECT country, AVG(salary) AS avg_salary
    FROM users
    GROUP BY country
) AS country_stats
WHERE avg_salary > 50000;
```

### EXISTS
```sql
SELECT * FROM users u
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.user_id = u.id
);
```

---

## 5. Window Functions

### ROW_NUMBER
```sql
SELECT name, salary,
ROW_NUMBER() OVER (ORDER BY salary DESC) AS rank
FROM users;
```

### RANK
```sql
SELECT name, salary,
RANK() OVER (ORDER BY salary DESC) AS rank
FROM users;
```

### DENSE_RANK
```sql
SELECT name, salary,
DENSE_RANK() OVER (ORDER BY salary DESC) AS rank
FROM users;
```

### LAG/LEAD
```sql
SELECT name, salary,
LAG(salary) OVER (ORDER BY salary) AS prev_salary,
LEAD(salary) OVER (ORDER BY salary) AS next_salary
FROM users;
```

### PARTITION BY
```sql
SELECT name, country, salary,
ROW_NUMBER() OVER (PARTITION BY country ORDER BY salary DESC) AS rank
FROM users;
```

---

## 6. CTEs (Common Table Expressions)

```sql
WITH country_stats AS (
    SELECT country, AVG(salary) AS avg_salary
    FROM users
    GROUP BY country
)
SELECT * FROM country_stats
WHERE avg_salary > 50000;
```

---

## 7. Set Operations

```sql
-- UNION
SELECT name FROM users1
UNION
SELECT name FROM users2;

-- UNION ALL
SELECT name FROM users1
UNION ALL
SELECT name FROM users2;

-- INTERSECT
SELECT name FROM users1
INTERSECT
SELECT name FROM users2;

-- EXCEPT
SELECT name FROM users1
EXCEPT
SELECT name FROM users2;
```

---

## 8. Indexes

```sql
-- Create index
CREATE INDEX idx_users_email ON users(email);

-- Create unique index
CREATE UNIQUE INDEX idx_users_email ON users(email);

-- Drop index
DROP INDEX idx_users_email;
```

---

## 9. Views

```sql
-- Create view
CREATE VIEW active_users AS
SELECT * FROM users WHERE status = 'active';

-- Use view
SELECT * FROM active_users;

-- Drop view
DROP VIEW active_users;
```

---

## 10. Stored Procedures

```sql
-- Create procedure
CREATE PROCEDURE GetUsersByCountry(IN country VARCHAR(50))
BEGIN
    SELECT * FROM users WHERE country = country;
END;

-- Call procedure
CALL GetUsersByCountry('India');
```

---

## 50 Practice Queries

### Easy (15 Queries)
```sql
-- 1. Select all users
SELECT * FROM users;

-- 2. Select users from India
SELECT * FROM users WHERE country = 'India';

-- 3. Count users
SELECT COUNT(*) FROM users;

-- 4. Average salary
SELECT AVG(salary) FROM users;

-- 5. Users with salary > 50000
SELECT * FROM users WHERE salary > 50000;

-- 6. Users sorted by name
SELECT * FROM users ORDER BY name;

-- 7. Users sorted by salary DESC
SELECT * FROM users ORDER BY salary DESC;

-- 8. Top 5 users by salary
SELECT * FROM users ORDER BY salary DESC LIMIT 5;

-- 9. Users from India or USA
SELECT * FROM users WHERE country IN ('India', 'USA');

-- 10. Users with email
SELECT * FROM users WHERE email IS NOT NULL;

-- 11. Users with name starting with 'J'
SELECT * FROM users WHERE name LIKE 'J%';

-- 12. Users with name containing 'ohn'
SELECT * FROM users WHERE name LIKE '%ohn%';

-- 13. Users between 18 and 25
SELECT * FROM users WHERE age BETWEEN 18 AND 25;

-- 14. Distinct countries
SELECT DISTINCT country FROM users;

-- 15. Users sorted by country then name
SELECT * FROM users ORDER BY country, name;
```

### Medium (20 Queries)
```sql
-- 16. Count users by country
SELECT country, COUNT(*) FROM users GROUP BY country;

-- 17. Average salary by country
SELECT country, AVG(salary) FROM users GROUP BY country;

-- 18. Countries with more than 10 users
SELECT country, COUNT(*) 
FROM users 
GROUP BY country 
HAVING COUNT(*) > 10;

-- 19. Inner join users and orders
SELECT users.name, orders.amount
FROM users
INNER JOIN orders ON users.id = orders.user_id;

-- 20. Left join users and orders
SELECT users.name, orders.amount
FROM users
LEFT JOIN orders ON users.id = orders.user_id;

-- 21. Users who have orders
SELECT * FROM users
WHERE EXISTS (SELECT 1 FROM orders WHERE orders.user_id = users.id);

-- 22. Users with total orders > 1000
SELECT users.name, SUM(orders.amount) AS total
FROM users
INNER JOIN orders ON users.id = orders.user_id
GROUP BY users.name
HAVING SUM(orders.amount) > 1000;

-- 23. Window function - rank by salary
SELECT name, salary,
RANK() OVER (ORDER BY salary DESC) AS rank
FROM users;

-- 24. Window function - rank by country
SELECT name, country, salary,
ROW_NUMBER() OVER (PARTITION BY country ORDER BY salary DESC) AS rank
FROM users;

-- 25. CTE - country stats
WITH country_stats AS (
    SELECT country, AVG(salary) AS avg_salary
    FROM users
    GROUP BY country
)
SELECT * FROM country_stats WHERE avg_salary > 50000;

-- 26. Union of two tables
SELECT name FROM users1
UNION
SELECT name FROM users2;

-- 27. Self join - find managers
SELECT e.name AS employee, m.name AS manager
FROM employees e
INNER JOIN employees m ON e.manager_id = m.id;

-- 28. Subquery - users with high orders
SELECT * FROM users
WHERE id IN (SELECT user_id FROM orders WHERE amount > 1000);

-- 29. Aggregate - total sales by country
SELECT country, SUM(amount) AS total_sales
FROM users
INNER JOIN orders ON users.id = orders.user_id
GROUP BY country;

-- 30. Having - countries with avg salary > 50000
SELECT country, AVG(salary)
FROM users
GROUP BY country
HAVING AVG(salary) > 50000;
```

### Hard (15 Queries)
```sql
-- 31. Second highest salary
SELECT MAX(salary) FROM users
WHERE salary < (SELECT MAX(salary) FROM users);

-- 32. Nth highest salary
SELECT DISTINCT salary FROM users
ORDER BY salary DESC
LIMIT 1 OFFSET N-1;

-- 33. Delete duplicates
DELETE FROM users
WHERE id NOT IN (
    SELECT MIN(id) FROM users GROUP BY name, email
);

-- 34. Find consecutive numbers
SELECT DISTINCT num FROM logs
WHERE (num, num+1, num+2) IN (
    SELECT num, num, num FROM logs
);

-- 35. Pivot query
SELECT country,
SUM(CASE WHEN gender = 'M' THEN 1 ELSE 0 END) AS male_count,
SUM(CASE WHEN gender = 'F' THEN 1 ELSE 0 END) AS female_count
FROM users
GROUP BY country;

-- 36. Running total
SELECT name, salary,
SUM(salary) OVER (ORDER BY id) AS running_total
FROM users;

-- 37. Percentage of total
SELECT name, salary,
salary * 100.0 / SUM(salary) OVER () AS percentage
FROM users;

-- 38. Moving average
SELECT name, salary,
AVG(salary) OVER (ORDER BY id ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS moving_avg
FROM users;

-- 39. First and last value
SELECT name, salary,
FIRST_VALUE(salary) OVER (ORDER BY salary DESC) AS highest,
LAST_VALUE(salary) OVER (ORDER BY salary DESC ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS lowest
FROM users;

-- 40. NTILE - divide into groups
SELECT name, salary,
NTILE(4) OVER (ORDER BY salary DESC) AS quartile
FROM users;
```

---

## Interview Questions

### Q1: What is the difference between WHERE and HAVING?
**Answer:** WHERE filters rows before GROUP BY, HAVING filters groups after GROUP BY.

### Q2: What is the difference between DELETE and TRUNCATE?
**Answer:** DELETE removes specific rows, can rollback. TRUNCATE removes all rows, cannot rollback.

### Q3: What is a window function?
**Answer:** Function that performs calculation across set of rows related to current row.

### Q4: What is a CTE?
**Answer:** Common Table Expression. Temporary named result set for readability.

### Q5: What is the difference between UNION and UNION ALL?
**Answer:** UNION removes duplicates, UNION ALL keeps all rows.

---

## Summary

```
Topic           Key Points
────────────────────────────────────
Basic Queries   SELECT, WHERE, ORDER BY
Aggregates      COUNT, AVG, MAX, MIN, SUM
Joins           Inner, Left, Right, Full, Cross
Subqueries      WHERE, FROM, EXISTS
Window          ROW_NUMBER, RANK, LAG, LEAD
CTEs            WITH clause
Set Operations  UNION, INTERSECT, EXCEPT
```
