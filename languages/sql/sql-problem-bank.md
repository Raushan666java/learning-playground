# SQL Problem Bank — 100 Problems

## Schema

```sql
employees (id, name, department_id, salary, hire_date)
departments (id, name, location)
orders (id, customer_id, order_date, total_amount)
customers (id, name, email, city)
products (id, name, category, price)
order_items (order_id, product_id, quantity)
sales (id, product_id, sale_date, amount)
```

## Difficulty Key

| Level | Symbol |
|-------|--------|
| Easy | ⭐ |
| Medium | ⭐⭐ |
| Hard | ⭐⭐⭐ |

---

## 1. Basic Queries (SELECT, WHERE, ORDER BY, LIMIT)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 1 | ⭐ | Find all employees with salary > 50000 | id, name, salary sorted by salary desc |
| 2 | ⭐ | List customers from 'New York' ordered by name | id, name, email |
| 3 | ⭐ | Show top 5 most expensive products | id, name, price sorted by price desc |
| 4 | ⭐ | Find employees hired in 2023 | id, name, hire_date |
| 5 | ⭐ | List all distinct cities from customers table | distinct city names |
| 6 | ⭐ | Find orders with total_amount between 100 and 500 | id, customer_id, total_amount |
| 7 | ⭐ | Show products whose name starts with 'A' | id, name, price |
| 8 | ⭐ | Find employees with salary in top 3 using LIMIT | id, name, salary |
| 9 | ⭐ | List all departments sorted by name ascending | id, name, location |
| 10 | ⭐ | Find all orders placed in the last 7 days | id, order_date, total_amount |

## 2. Joins (INNER, LEFT, RIGHT, FULL, CROSS, SELF)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 11 | ⭐ | List employees with their department names (INNER JOIN) | emp_name, dept_name |
| 12 | ⭐ | Show all departments and employees even if department has none (LEFT JOIN) | dept_name, emp_name (NULL for empty) |
| 13 | ⭐⭐ | Find customers who have never placed an order (LEFT JOIN with NULL) | customer name, email |
| 14 | ⭐⭐ | List all orders with customer details (INNER JOIN) | order_id, customer_name, total_amount |
| 15 | ⭐⭐ | Show products that have never been sold (LEFT JOIN) | product name, category |
| 16 | ⭐⭐ | Find employees who work in the same department as 'Alice' (SELF JOIN) | employee name, department |
| 17 | ⭐⭐ | List each product with its category and total quantity sold (JOINs + GROUP BY) | product_name, category, total_qty |
| 18 | ⭐⭐ | Show all possible employee–project combinations (CROSS JOIN) | emp_name, project_name |
| 19 | ⭐⭐ | Find pairs of employees in the same department (SELF JOIN, different id) | emp1_name, emp2_name, dept |
| 20 | ⭐⭐ | List all orders, including those with missing customer references (RIGHT JOIN) | order_id, customer_name |
| 21 | ⭐⭐⭐ | Find employees whose salary is above their department average (SELF JOIN + subquery) | emp_name, salary, dept_avg |
| 22 | ⭐⭐⭐ | Show full employee–department mapping even when either side may miss (FULL JOIN) | emp_name, dept_name |
| 23 | ⭐⭐ | Find the highest-paid employee in each department (JOIN + subquery) | dept_name, emp_name, salary |
| 24 | ⭐⭐ | List departments with more than 1 employee (JOIN + GROUP BY + HAVING) | dept_name, employee_count |
| 25 | ⭐⭐ | Show customers along with their most recent order date (LEFT JOIN + aggregate) | customer_name, last_order_date |

## 3. Aggregate Functions (COUNT, SUM, AVG, MIN, MAX, GROUP BY, HAVING)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 26 | ⭐ | Count total number of employees | total_count |
| 27 | ⭐ | Find average salary across all employees | avg_salary |
| 28 | ⭐ | Find max and min product price | max_price, min_price |
| 29 | ⭐ | Count number of orders per customer | customer_id, order_count |
| 30 | ⭐⭐ | Find total revenue (SUM of total_amount) from all orders | total_revenue |
| 31 | ⭐⭐ | Find average order amount per customer | customer_id, avg_order_amount |
| 32 | ⭐⭐ | Find departments with average salary > 80000 | dept_name, avg_salary |
| 33 | ⭐⭐ | Count products per category with price > 50 | category, product_count |
| 34 | ⭐⭐ | Find total sales amount per product | product_name, total_sales |
| 35 | ⭐⭐ | Find months with total order amount > 10000 | month, total_revenue |

## 4. Subqueries (IN, EXISTS, correlated subqueries)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 36 | ⭐ | Find employees whose department is in a specific location (subquery with IN) | emp_name, dept_name |
| 37 | ⭐⭐ | Find customers who have placed at least one order (EXISTS) | customer_name, email |
| 38 | ⭐⭐ | Find employees earning more than the average salary (scalar subquery) | name, salary |
| 39 | ⭐⭐ | Find the most expensive product in each category (correlated subquery) | category, name, price |
| 40 | ⭐⭐ | Find departments that have no employees (NOT EXISTS) | dept_name |
| 41 | ⭐⭐ | Find products whose price is above the category average (correlated) | name, category, price, cat_avg |
| 42 | ⭐⭐ | Find the third highest salary (subquery with DISTINCT + LIMIT + OFFSET) | salary |
| 43 | ⭐⭐⭐ | Find employees whose salary is in the top 3 of their department (correlated) | dept_name, emp_name, salary |
| 44 | ⭐⭐ | Find products that have never been ordered (NOT IN subquery) | id, name |
| 45 | ⭐⭐⭐ | Find customers who have spent more than the average customer spend (subquery in HAVING) | customer_name, total_spent |

## 5. Window Functions (ROW_NUMBER, RANK, DENSE_RANK, NTILE, LAG, LEAD, SUM/AVG OVER)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 46 | ⭐⭐ | Assign row numbers to employees ordered by salary descending | row_num, name, salary |
| 47 | ⭐⭐ | Rank employees by salary within each department (RANK) | name, dept, salary, dept_rank |
| 48 | ⭐⭐ | Use DENSE_RANK to find top 3 salaries without gaps | name, salary, dense_rank |
| 49 | ⭐⭐ | Divide employees into 4 salary quartiles (NTILE) | name, salary, quartile |
| 50 | ⭐⭐ | Show each employee's salary alongside the previous employee's salary (LAG) | name, salary, prev_salary |
| 51 | ⭐⭐ | Show each employee's salary alongside the next employee's salary (LEAD) | name, salary, next_salary |
| 52 | ⭐⭐ | Running total of order amounts per customer (SUM OVER) | customer_id, order_date, total_amount, running_total |
| 53 | ⭐⭐ | Moving average of salary over 3 employees ordered by hire_date (AVG OVER) | name, hire_date, salary, moving_avg |
| 54 | ⭐⭐ | Find first and last salary in each department (FIRST_VALUE / LAST_VALUE) | dept, first_salary, last_salary |
| 55 | ⭐⭐ | Rank products by price within each category (ROW_NUMBER) | category, name, price, rank_in_cat |
| 56 | ⭐⭐ | Show salary difference from department average (SUM OVER / AVG OVER) | name, dept, salary, dept_avg, diff |
| 57 | ⭐⭐ | Find employees whose salary is higher than the previous by department (LAG + comparison) | name, dept, salary, prev_salary |
| 58 | ⭐⭐⭐ | Calculate running total of sales per product over time (SUM OVER ORDER BY date) | product_id, sale_date, amount, running_total |
| 59 | ⭐⭐⭐ | Find the salary gap between consecutive employees in same department (LEAD - salary) | dept, name, salary, next_salary, gap |
| 60 | ⭐⭐⭐ | Assign dense rank to orders by total_amount per customer, find top 2 per customer | customer_id, order_id, total_amount, order_rank |

## 6. CTEs (WITH, recursive CTEs)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 61 | ⭐⭐ | Use a CTE to find employees with salary above average | name, salary |
| 62 | ⭐⭐ | Use a CTE to compute department salary stats and join back | dept_name, avg_salary, max_salary |
| 63 | ⭐⭐⭐ | Use a recursive CTE to generate a sequence of numbers 1 to 10 | number |
| 64 | ⭐⭐⭐ | Use a recursive CTE to generate dates for a calendar month | date_value, day_of_week |
| 65 | ⭐⭐ | Use a CTE to find the top 3 products by sales amount | product_name, total_sales |
| 66 | ⭐⭐⭐ | Use a recursive CTE to build an employee org chart hierarchy (manager → reports) | emp_name, manager_name, level |
| 67 | ⭐⭐ | Use multiple CTEs to find customers with above-average order frequency | customer_name, order_count |
| 68 | ⭐⭐ | Use a CTE with window function to find department salary rankings | dept, name, salary, dept_rank |
| 69 | ⭐⭐⭐ | Use a recursive CTE to find all possible paths in a flight route graph | origin, destination, stops |
| 70 | ⭐⭐ | Use a CTE to deduplicate rows with row_number and keep only first | id, name, dedup_rank |

## 7. Indexes & Performance (CREATE INDEX, EXPLAIN, query optimization)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 71 | ⭐⭐ | Write a query to find employees by department and salary range, add a composite index | CREATE INDEX statement + query |
| 72 | ⭐⭐ | Use EXPLAIN to analyze a slow query on orders by customer_id and order_date | EXPLAIN output explanation |
| 73 | ⭐⭐ | Create a partial index on high-value orders (> 1000) | CREATE INDEX with WHERE clause |
| 74 | ⭐⭐ | Rewrite a slow query using EXISTS instead of IN for better performance | BEFORE and AFTER query |
| 75 | ⭐⭐⭐ | Identify a missing index by analyzing a query plan for customer-city lookup | Index recommendation + creation |

## 8. Normalization & Schema Design (1NF, 2NF, 3NF, denormalization)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 76 | ⭐⭐ | Identify and fix a 1NF violation: a table with multiple phone numbers in one column | Normalized schema |
| 77 | ⭐⭐ | Normalize a table to 2NF: remove partial dependencies | 2NF decomposition |
| 78 | ⭐⭐ | Normalize a table to 3NF: remove transitive dependencies | 3NF decomposition |
| 79 | ⭐⭐⭐ | Given an unnormalized orders table, produce 3NF schema | Full normalized schema |
| 80 | ⭐⭐⭐ | Design a denormalized schema for a reporting dashboard to avoid JOINs | Denormalized table design |

## 9. Views, Transactions, Stored Procedures

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 81 | ⭐⭐ | Create a view showing employee details with department name | CREATE VIEW statement |
| 82 | ⭐⭐ | Create a view for monthly sales summary | CREATE VIEW with aggregation |
| 83 | ⭐⭐ | Write a transaction to safely transfer funds between two accounts | BEGIN, UPDATE, COMMIT |
| 84 | ⭐⭐ | Write a transaction with ROLLBACK on error | BEGIN, UPDATE, ROLLBACK |
| 85 | ⭐⭐⭐ | Create a stored procedure to get employees by department with pagination | CREATE PROCEDURE with OFFSET/FETCH |

## 10. Advanced Scenarios (pagination, deduplication, gaps & islands, date/time)

| # | Difficulty | Problem | Expected Output |
|---|------------|---------|-----------------|
| 86 | ⭐⭐ | Implement pagination: show orders 11–20 sorted by date | OFFSET 10 LIMIT 10 / FETCH NEXT |
| 87 | ⭐⭐ | Deduplicate customers by email, keeping the latest entry | id, name, email, dedup_rank |
| 88 | ⭐⭐⭐ | Find gaps in employee IDs (missing IDs in sequence) | gap_start, gap_end |
| 89 | ⭐⭐⭐ | Find date islands: consecutive days where sales > 1000 | island_start, island_end, total_sales |
| 90 | ⭐⭐ | Find employees hired in the last 6 months | name, hire_date |
| 91 | ⭐⭐ | Calculate age of employees in years as of today | name, hire_date, years_employed |
| 92 | ⭐⭐ | Find orders placed on weekends (Saturday or Sunday) | id, order_date, day_name |
| 93 | ⭐⭐ | Extract month and year from order_date and aggregate sales | year_month, total_revenue |
| 94 | ⭐⭐⭐ | Find the longest consecutive streak of daily sales > 0 | Start_date, end_date, streak_length |
| 95 | ⭐⭐⭐ | Find products whose price increased over time (price changes table) | product_name, old_price, new_price, change_date |
| 96 | ⭐⭐⭐ | Generate a date spine for the year 2024 with daily sales | date, COALESCE(sales, 0) |
| 97 | ⭐⭐ | Find the median salary of all employees (using NTILE or PERCENTILE) | median_salary |
| 98 | ⭐⭐⭐ | Identify duplicate orders (same customer_id, same date, same amount) | customer_id, order_date, amount, duplicate_count |
| 99 | ⭐⭐ | Find the top-selling product category each month | year_month, category, sales |
| 100 | ⭐⭐⭐ | Calculate running 30-day total sales for each product | product_id, sale_date, amount, running_30d |