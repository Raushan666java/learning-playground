# SQL Practice: 50 Graded Queries

> 50 SQL problems organized by difficulty. Practice for backend/AI-ML engineer interviews.
> Each problem includes: schema, query, explanation, and complexity.

---

## Schema (Used Across All Problems)

```sql
-- E-commerce database schema
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    city VARCHAR(50),
    signup_date DATE,
    is_premium BOOLEAN DEFAULT FALSE
);

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    name VARCHAR(200),
    category VARCHAR(50),
    price DECIMAL(10,2),
    stock INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    order_date TIMESTAMP,
    total_amount DECIMAL(10,2),
    status VARCHAR(20) DEFAULT 'pending'
);

CREATE TABLE order_items (
    item_id INT PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    quantity INT,
    unit_price DECIMAL(10,2)
);

CREATE TABLE reviews (
    review_id INT PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    product_id INT REFERENCES products(product_id),
    rating INT CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE payments (
    payment_id INT PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    amount DECIMAL(10,2),
    payment_method VARCHAR(20),
    payment_date TIMESTAMP,
    status VARCHAR(20) DEFAULT 'completed'
);
```

---

## Easy (10 Problems)

### Q1: Users by City
```sql
-- Find the number of users in each city, sorted by count descending.
SELECT city, COUNT(*) AS user_count
FROM users
GROUP BY city
ORDER BY user_count DESC;
```
**Why:** GROUP BY + COUNT is the most basic aggregation. Interviewers use this as a warm-up.

---

### Q2: Products Above Average Price
```sql
-- Find products priced above the average price.
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;
```
**Why:** Subquery in WHERE clause. The subquery returns a single value (scalar subquery).

---

### Q3: Recent Orders
```sql
-- Find all orders from the last 7 days with user names.
SELECT o.order_id, u.name, o.total_amount, o.order_date
FROM orders o
JOIN users u ON o.user_id = u.user_id
WHERE o.order_date >= CURRENT_DATE - INTERVAL '7 days'
ORDER BY o.order_date DESC;
```
**Why:** JOIN + date filter. Every backend interview uses date ranges.

---

### Q4: Products Never Ordered
```sql
-- Find products that have never been ordered.
SELECT p.product_id, p.name
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
WHERE oi.item_id IS NULL;
```
**Why:** LEFT JOIN + IS NULL is the standard pattern for "not exists" queries. Alternative: `NOT EXISTS` or `NOT IN`.

---

### Q5: Average Rating per Product
```sql
-- Find average rating for each product, only products with 3+ reviews.
SELECT product_id, ROUND(AVG(rating), 2) AS avg_rating, COUNT(*) AS review_count
FROM reviews
GROUP BY product_id
HAVING COUNT(*) >= 3
ORDER BY avg_rating DESC;
```
**Why:** HAVING filters groups (unlike WHERE which filters rows). This is a common confusion point.

---

### Q6: Total Revenue per Category
```sql
-- Calculate total revenue per product category.
SELECT p.category, ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;
```
**Why:** Multi-table JOIN + aggregation. The bread and butter of analytics queries.

---

### Q7: Premium Users with Orders
```sql
-- List all premium users who have placed at least one order.
SELECT DISTINCT u.user_id, u.name, u.email
FROM users u
JOIN orders o ON u.user_id = o.user_id
WHERE u.is_premium = TRUE;
```
**Why:** DISTINCT eliminates duplicates from JOIN. Alternative: `EXISTS` subquery.

---

### Q8: Product Stock Status
```sql
-- Categorize products by stock: 'Out of Stock' (0), 'Low' (1-10), 'In Stock' (11+).
SELECT name, stock,
    CASE
        WHEN stock = 0 THEN 'Out of Stock'
        WHEN stock <= 10 THEN 'Low Stock'
        ELSE 'In Stock'
    END AS stock_status
FROM products
ORDER BY stock;
```
**Why:** CASE expression is SQL's if-else. Used everywhere in reporting.

---

### Q9: Orders with Payment Status
```sql
-- Find orders that are completed but payment is pending/failed.
SELECT o.order_id, o.total_amount, p.status AS payment_status
FROM orders o
LEFT JOIN payments p ON o.order_id = p.order_id
WHERE o.status = 'completed'
  AND (p.status IS NULL OR p.status != 'completed');
```
**Why:** LEFT JOIN + multiple conditions. Tests understanding of NULL handling.

---

### Q10: Daily Order Count
```sql
-- Count orders per day for the last 30 days.
SELECT order_date::DATE AS order_day, COUNT(*) AS order_count
FROM orders
WHERE order_date >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY order_day
ORDER BY order_day;
```
**Why:** Date truncation + GROUP BY. Essential for time-series analytics.

---

## Medium (15 Problems)

### Q11: Running Total of Orders per User
```sql
-- Calculate running total of order amounts for each user.
SELECT user_id, order_id, total_amount,
    SUM(total_amount) OVER (PARTITION BY user_id ORDER BY order_date) AS running_total
FROM orders
ORDER BY user_id, order_date;
```
**Why:** Window function `SUM() OVER()` is the most asked SQL topic. PARTITION BY resets the sum per user.

---

### Q12: Rank Products by Revenue within Category
```sql
-- Rank products by total revenue within each category.
SELECT category, name, total_revenue,
    RANK() OVER (PARTITION BY category ORDER BY total_revenue DESC) AS rank_in_category
FROM (
    SELECT p.category, p.name, SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category, p.name
) ranked
ORDER BY category, rank_in_category;
```
**Why:** RANK() vs DENSE_RANK() vs ROW_NUMBER() — the classic window function question.

---

### Q13: Users Who Bought All Products in a Category
```sql
-- Find users who bought every product in the 'Electronics' category.
SELECT user_id
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
WHERE p.category = 'Electronics'
GROUP BY user_id
HAVING COUNT(DISTINCT oi.product_id) = (
    SELECT COUNT(*) FROM products WHERE category = 'Electronics'
);
```
**Why:** "Bought ALL" = division in relational algebra. The HAVING COUNT = total pattern is the standard solution.

---

### Q14: Month-over-Month Revenue Growth
```sql
-- Calculate month-over-month revenue growth percentage.
WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', order_date) AS month,
        SUM(total_amount) AS revenue
    FROM orders
    GROUP BY month
)
SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS prev_month,
    ROUND(
        (revenue - LAG(revenue) OVER (ORDER BY month)) /
        NULLIF(LAG(revenue) OVER (ORDER BY month), 0) * 100, 2
    ) AS growth_pct
FROM monthly_revenue
ORDER BY month;
```
**Why:** LAG() window function + CTE + NULLIF for division-by-zero safety. This exact query is asked at Amazon.

---

### Q15: Top 3 Products per Category by Orders
```sql
-- Find top 3 most ordered products in each category.
WITH product_orders AS (
    SELECT p.category, p.name, SUM(oi.quantity) AS total_ordered,
        ROW_NUMBER() OVER (PARTITION BY p.category ORDER BY SUM(oi.quantity) DESC) AS rn
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category, p.name
)
SELECT category, name, total_ordered
FROM product_orders
WHERE rn <= 3
ORDER BY category, rn;
```
**Why:** ROW_NUMBER() with CTE for "top N per group." Alternative: RANK() if you want ties.

---

### Q16: Customer Lifetime Value (CLV)
```sql
-- Calculate CLV: total spent, order count, average order value, days since first order.
SELECT
    u.user_id,
    u.name,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.total_amount) AS total_spent,
    ROUND(AVG(o.total_amount), 2) AS avg_order_value,
    EXTRACT(DAY FROM MAX(o.order_date) - MIN(o.order_date)) AS active_days
FROM users u
JOIN orders o ON u.user_id = o.user_id
GROUP BY u.user_id, u.name
HAVING COUNT(DISTINCT o.order_id) >= 2
ORDER BY total_spent DESC;
```
**Why:** CLV calculation is a real business metric. The GROUP BY + multiple aggregates pattern is universal.

---

### Q17: Consecutive Day Orders (Users Active 3+ Days in a Row)
```sql
-- Find users who placed orders on 3 or more consecutive days.
WITH daily_orders AS (
    SELECT DISTINCT user_id, order_date::DATE AS order_day
    FROM orders
),
with_row_num AS (
    SELECT user_id, order_day,
        order_day - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY order_day) AS grp
    FROM daily_orders
)
SELECT user_id, MIN(order_day) AS streak_start, MAX(order_day) AS streak_end,
    COUNT(*) AS consecutive_days
FROM with_row_num
GROUP BY user_id, grp
HAVING COUNT(*) >= 3
ORDER BY consecutive_days DESC;
```
**Why:** The "consecutive rows" pattern: subtract ROW_NUMBER from the date. If the difference is constant, rows are consecutive. This is a classic hard SQL question.

---

### Q18: Products with No Reviews
```sql
-- Find products that have never been reviewed.
SELECT p.product_id, p.name, p.category
FROM products p
WHERE NOT EXISTS (
    SELECT 1 FROM reviews r WHERE r.product_id = p.product_id
);
```
**Why:** NOT EXISTS is often faster than NOT IN (avoids NULL issues) and is preferred in production.

---

### Q19: Average Days Between Orders per User
```sql
-- Calculate average days between consecutive orders for each user.
WITH order_gaps AS (
    SELECT user_id, order_date,
        LEAD(order_date) OVER (PARTITION BY user_id ORDER BY order_date) AS next_order
    FROM orders
)
SELECT user_id,
    ROUND(AVG(EXTRACT(DAY FROM next_order - order_date)), 1) AS avg_days_between
FROM order_gaps
WHERE next_order IS NOT NULL
GROUP BY user_id
HAVING COUNT(*) >= 2
ORDER BY avg_days_between;
```
**Why:** LEAD() to get the next row's value, then compute the gap. Essential for retention analysis.

---

### Q20: Pivot: Orders per Status per Month
```sql
-- Pivot: count orders by status for each month.
SELECT
    DATE_TRUNC('month', order_date) AS month,
    COUNT(*) FILTER (WHERE status = 'pending') AS pending,
    COUNT(*) FILTER (WHERE status = 'completed') AS completed,
    COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled
FROM orders
GROUP BY month
ORDER BY month;
```
**Why:** FILTER clause (PostgreSQL) or CASE-based pivoting. This is how you create cross-tab reports.

---

### Q21: Products Frequently Bought Together
```sql
-- Find pairs of products that appear in the same order (market basket analysis).
SELECT
    oi1.product_id AS product_a,
    oi2.product_id AS product_b,
    COUNT(DISTINCT oi1.order_id) AS order_count
FROM order_items oi1
JOIN order_items oi2 ON oi1.order_id = oi2.order_id
    AND oi1.product_id < oi2.product_id
GROUP BY oi1.product_id, oi2.product_id
HAVING COUNT(DISTINCT oi1.order_id) >= 5
ORDER BY order_count DESC;
```
**Why:** Self-join with `product_a < product_b` to avoid duplicates. This is market basket analysis.

---

### Q22: User Retention Cohort
```sql
-- Cohort analysis: how many users from each signup month return in month+1, month+2, etc.
WITH cohort AS (
    SELECT user_id, DATE_TRUNC('month', signup_date) AS cohort_month
    FROM users
),
activity AS (
    SELECT DISTINCT o.user_id, DATE_TRUNC('month', o.order_date) AS activity_month
    FROM orders o
)
SELECT
    c.cohort_month,
    EXTRACT(MONTH FROM AGE(a.activity_month, c.cohort_month)) AS months_since_signup,
    COUNT(DISTINCT a.user_id) AS active_users
FROM cohort c
JOIN activity a ON c.user_id = a.user_id
GROUP BY c.cohort_month, months_since_signup
ORDER BY c.cohort_month, months_since_signup;
```
**Why:** Cohort analysis is the gold standard for user retention. Asked at every product company.

---

### Q23: Sessionized User Activity
```sql
-- Define a "session" as activity within 30 minutes of the previous action.
-- Find each user's session count and average session length.
WITH ordered_actions AS (
    SELECT user_id, order_date,
        LAG(order_date) OVER (PARTITION BY user_id ORDER BY order_date) AS prev_action
    FROM orders
),
with_session_break AS (
    SELECT *,
        CASE WHEN EXTRACT(EPOCH FROM order_date - prev_action) > 1800
             THEN 1 ELSE 0 END AS new_session
    FROM ordered_actions
),
session_ids AS (
    SELECT *,
        SUM(new_session) OVER (PARTITION BY user_id ORDER BY order_date) AS session_id
    FROM with_session_break
)
SELECT user_id,
    COUNT(DISTINCT session_id) AS total_sessions,
    ROUND(AVG(EXTRACT(EPOCH FROM MAX(order_date) - MIN(order_date)) / 60), 1) AS avg_session_minutes
FROM session_ids
GROUP BY user_id;
```
**Why:** Sessionization is how web analytics tools (Google Analytics, Mixpanel) define sessions. The LAG + threshold pattern is universal.

---

### Q24: Percentile Ranking of Users by Spend
```sql
-- Rank users into percentile buckets (top 10%, 10-25%, 25-50%, 50-100%).
WITH user_spend AS (
    SELECT user_id, SUM(total_amount) AS total_spent
    FROM orders
    GROUP BY user_id
)
SELECT user_id, total_spent,
    NTILE(4) OVER (ORDER BY total_spent DESC) AS percentile_bucket,
    CASE NTILE(4) OVER (ORDER BY total_spent DESC)
        WHEN 1 THEN 'Top 25%'
        WHEN 2 THEN '25-50%'
        WHEN 3 THEN '50-75%'
        WHEN 4 THEN 'Bottom 25%'
    END AS percentile_label
FROM user_spend
ORDER BY total_spent DESC;
```
**Why:** NTILE() divides rows into equal buckets. Used for customer segmentation.

---

### Q25: Fill-Date Series (Missing Dates)
```sql
-- Generate a report with zero counts for days with no orders.
WITH date_series AS (
    SELECT generate_series(
        CURRENT_DATE - INTERVAL '30 days',
        CURRENT_DATE,
        INTERVAL '1 day'
    )::DATE AS order_day
)
SELECT
    d.order_day,
    COALESCE(COUNT(o.order_id), 0) AS order_count
FROM date_series d
LEFT JOIN orders o ON d.order_day = o.order_date::DATE
GROUP BY d.order_day
ORDER BY d.order_day;
```
**Why:** `generate_series` + LEFT JOIN fills gaps. Essential for time-series charts (no missing days).

---

## Hard (15 Problems)

### Q26: Median Order Value
```sql
-- Calculate the median order value (50th percentile).
WITH ordered AS (
    SELECT total_amount,
        ROW_NUMBER() OVER (ORDER BY total_amount) AS rn,
        COUNT(*) OVER () AS total
    FROM orders
)
SELECT AVG(total_amount) AS median_value
FROM ordered
WHERE rn IN (FLOOR((total + 1) / 2), CEIL((total + 1) / 2));
```
**Why:** SQL has no built-in MEDIAN. This row-number approach handles both odd and even counts.

---

### Q27: Running Average with Window Frame
```sql
-- Calculate 7-day moving average of daily revenue.
WITH daily_revenue AS (
    SELECT order_date::DATE AS day, SUM(total_amount) AS revenue
    FROM orders
    GROUP BY day
)
SELECT day, revenue,
    ROUND(AVG(revenue) OVER (
        ORDER BY day
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ), 2) AS moving_avg_7d
FROM daily_revenue
ORDER BY day;
```
**Why:** Window frame clause `ROWS BETWEEN n PRECEDING AND CURRENT ROW` controls the window size.

---

### Q28: Hierarchical Category Tree (Recursive CTE)
```sql
-- Given a categories table with parent_id, traverse the tree.
CREATE TABLE categories (
    cat_id INT PRIMARY KEY,
    name VARCHAR(100),
    parent_id INT REFERENCES categories(cat_id)
);

-- Recursive CTE to get full path for each category
WITH RECURSIVE cat_tree AS (
    SELECT cat_id, name, parent_id, name AS path, 1 AS depth
    FROM categories
    WHERE parent_id IS NULL

    UNION ALL

    SELECT c.cat_id, c.name, c.parent_id,
        ct.path || ' > ' || c.name,
        ct.depth + 1
    FROM categories c
    JOIN cat_tree ct ON c.parent_id = ct.cat_id
)
SELECT * FROM cat_tree ORDER BY path;
```
**Why:** Recursive CTEs are used for org charts, file systems, category trees, and graph traversal. Asked at Google and Amazon.

---

### Q29: Gap-and-Island: Find Continuous Product Availability
```sql
-- Find periods where a product was continuously in stock (stock > 0).
-- Simulate with a daily stock snapshot table.
CREATE TABLE stock_snapshots (
    product_id INT,
    snapshot_date DATE,
    stock INT
);

WITH daily_status AS (
    SELECT product_id, snapshot_date,
        CASE WHEN stock > 0 THEN 1 ELSE 0 END AS in_stock,
        snapshot_date - ROW_NUMBER() OVER (
            PARTITION BY product_id, CASE WHEN stock > 0 THEN 1 ELSE 0 END
            ORDER BY snapshot_date
        ) AS grp
    FROM stock_snapshots
    WHERE stock > 0
)
SELECT product_id,
    MIN(snapshot_date) AS period_start,
    MAX(snapshot_date) AS period_end,
    COUNT(*) AS days_in_stock
FROM daily_status
GROUP BY product_id, grp
ORDER BY product_id, period_start;
```
**Why:** Gap-and-island problem: find consecutive sequences. The ROW_NUMBER subtraction trick is the standard solution.

---

### Q30: Percent Difference from Average
```sql
-- For each product, show revenue and % difference from the category average.
WITH product_revenue AS (
    SELECT p.category, p.name, SUM(oi.quantity * oi.unit_price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category, p.name
),
category_avg AS (
    SELECT category, AVG(revenue) AS avg_revenue
    FROM product_revenue
    GROUP BY category
)
SELECT pr.*,
    ROUND(ca.avg_revenue, 2) AS category_avg,
    ROUND((pr.revenue - ca.avg_revenue) / ca.avg_revenue * 100, 2) AS pct_diff
FROM product_revenue pr
JOIN category_avg ca ON pr.category = ca.category
ORDER BY pr.category, pct_diff DESC;
```
**Why:** Self-join with CTE for comparison against group average. Common in business analytics.

---

### Q31: Pivoted Product Sales Matrix
```sql
-- Create a user x product matrix showing quantity purchased.
SELECT
    u.name AS user_name,
    SUM(CASE WHEN p.name = 'Laptop' THEN oi.quantity ELSE 0 END) AS laptop_qty,
    SUM(CASE WHEN p.name = 'Phone' THEN oi.quantity ELSE 0 END) AS phone_qty,
    SUM(CASE WHEN p.name = 'Tablet' THEN oi.quantity ELSE 0 END) AS tablet_qty
FROM users u
JOIN orders o ON u.user_id = o.user_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY u.name
ORDER BY u.name;
```
**Why:** CASE-based pivoting is the SQL way to create cross-tab reports. Essential for dashboards.

---

### Q32: Deduplicate Orders (Keep Most Recent per User)
```sql
-- Remove duplicate orders, keeping only the most recent per user.
DELETE FROM orders
WHERE order_id NOT IN (
    SELECT MAX(order_id)
    FROM orders
    GROUP BY user_id
);
```
**Why:** Deduplication is a real data engineering task. Alternative: use ROW_NUMBER() in a CTE with DELETE.

---

### Q33: Cumulative Distribution Function
```sql
-- Show what percentage of users spent less than each order amount.
WITH user_spend AS (
    SELECT user_id, SUM(total_amount) AS total_spent
    FROM orders GROUP BY user_id
)
SELECT total_spent,
    ROUND(
        CUME_DIST() OVER (ORDER BY total_spent) * 100, 2
    ) AS percentile
FROM user_spend
ORDER BY total_spent;
```
**Why:** CUME_DIST() and PERCENT_RANK() are SQL's built-in distribution functions.

---

### Q34: Complex Aggregation: Revenue Contribution
```sql
-- Show each category's revenue as % of total revenue AND % of top category.
WITH cat_revenue AS (
    SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category
)
SELECT category, revenue,
    ROUND(revenue / SUM(revenue) OVER () * 100, 2) AS pct_of_total,
    ROUND(revenue / MAX(revenue) OVER () * 100, 2) AS pct_of_top_category,
    SUM(revenue) OVER (ORDER BY revenue DESC ROWS UNBOUNDED PRECEDING) AS cumulative_revenue
FROM cat_revenue
ORDER BY revenue DESC;
```
**Why:** Multiple window functions in one query. UNBOUNDED PRECEDING gives running total.

---

### Q35: LAG/LEAD for Sequential Analysis
```sql
-- For each user, find their first order, second order, and the gap between them.
WITH user_orders AS (
    SELECT user_id, order_date, total_amount,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY order_date) AS order_num
    FROM orders
)
SELECT
    u1.user_id,
    u1.order_date AS first_order_date,
    u1.total_amount AS first_order_amount,
    u2.order_date AS second_order_date,
    u2.total_amount AS second_order_amount,
    EXTRACT(DAY FROM u2.order_date - u1.order_date) AS days_between
FROM user_orders u1
JOIN user_orders u2 ON u1.user_id = u2.user_id
    AND u1.order_num = 1 AND u2.order_num = 2;
```
**Why:** Self-join with ROW_NUMBER for "first N rows per group." Common in conversion analysis.

---

### Q36: Temporal Table Query (SCD Type 2)
```sql
-- Given a slowly changing dimension table, find the active record for each user on a given date.
CREATE TABLE user_addresses (
    user_id INT,
    address VARCHAR(200),
    valid_from DATE,
    valid_to DATE DEFAULT '9999-12-31'
);

-- Find address for each user on 2024-06-15
SELECT user_id, address
FROM user_addresses
WHERE valid_from <= '2024-06-15'
  AND valid_to >= '2024-06-15';
```
**Why:** SCD Type 2 is the standard pattern for historical tracking in data warehousing.

---

### Q37: Query Optimization: Exists vs In
```sql
-- Find users who have never left a review (show both approaches).

-- Approach 1: NOT IN (avoid if column has NULLs)
SELECT user_id, name
FROM users
WHERE user_id NOT IN (SELECT user_id FROM reviews);

-- Approach 2: NOT EXISTS (preferred)
SELECT u.user_id, u.name
FROM users u
WHERE NOT EXISTS (SELECT 1 FROM reviews r WHERE r.user_id = u.user_id);

-- Approach 3: LEFT JOIN (often fastest)
SELECT u.user_id, u.name
FROM users u
LEFT JOIN reviews r ON u.user_id = r.user_id
WHERE r.review_id IS NULL;
```
**Why:** Interviewers ask "what's the difference?" NOT IN fails with NULLs. NOT EXISTS is NULL-safe. LEFT JOIN can be fastest with proper indexing.

---

### Q38: Window Function: First and Last Value
```sql
-- For each user, get their first order amount and most recent order amount.
SELECT DISTINCT user_id,
    FIRST_VALUE(total_amount) OVER w AS first_order_amount,
    LAST_VALUE(total_amount) OVER (
        PARTITION BY user_id ORDER BY order_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS last_order_amount
FROM orders
WINDOW w AS (PARTITION BY user_id ORDER BY order_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW);
```
**Why:** FIRST_VALUE() and LAST_VALUE() are window functions. LAST_VALUE needs explicit frame to work correctly.

---

### Q39: Complex CTE: Multi-Step Analytics
```sql
-- Full analytics pipeline: per user -> per cohort -> compare cohorts.
WITH user_stats AS (
    SELECT user_id,
        DATE_TRUNC('month', MIN(order_date)) AS cohort_month,
        COUNT(*) AS total_orders,
        SUM(total_amount) AS total_spent,
        AVG(total_amount) AS avg_order_value
    FROM orders
    GROUP BY user_id
),
cohort_stats AS (
    SELECT cohort_month,
        COUNT(*) AS cohort_size,
        ROUND(AVG(total_orders), 1) AS avg_orders,
        ROUND(AVG(total_spent), 2) AS avg_lifetime_value
    FROM user_stats
    GROUP BY cohort_month
)
SELECT *,
    ROUND(avg_lifetime_value / avg_orders, 2) AS avg_order_value,
    RANK() OVER (ORDER BY avg_lifetime_value DESC) AS cohort_rank
FROM cohort_stats
ORDER BY cohort_month;
```
**Why:** Multi-CTE pipelines are how real analytics queries are built. Each CTE is one logical step.

---

### Q40: Dynamic SQL: Pivot with Unknown Columns
```sql
-- When you don't know the categories ahead of time, use dynamic SQL.
-- PostgreSQL example using format():
DO $$
DECLARE
    cat TEXT;
    cols TEXT := '';
BEGIN
    FOR cat IN SELECT DISTINCT category FROM products ORDER BY category
    LOOP
        cols := cols || FORMAT(
            'SUM(CASE WHEN p.category = %L THEN oi.quantity ELSE 0 END) AS %I,',
            cat, LOWER(REPLACE(cat, ' ', '_'))
        );
    END LOOP;
    -- Execute the dynamic query
    RAISE NOTICE '%', cols;
END $$;
```
**Why:** Dynamic SQL is needed when the pivot columns aren't known at compile time. Common in reporting.

---

## Real-World Analytics (10 Problems)

### Q41: Churn Detection
```sql
-- Identify users who haven't ordered in 30+ days (churn risk).
WITH last_order AS (
    SELECT user_id, MAX(order_date) AS last_order_date
    FROM orders
    GROUP BY user_id
)
SELECT u.user_id, u.name, u.email,
    lo.last_order_date,
    EXTRACT(DAY FROM CURRENT_DATE - lo.last_order_date) AS days_inactive
FROM users u
JOIN last_order lo ON u.user_id = lo.user_id
WHERE CURRENT_DATE - lo.last_order_date > INTERVAL '30 days'
ORDER BY days_inactive DESC;
```

### Q42: Revenue Attribution
```sql
-- Attribute revenue to the first-touch acquisition channel (simplified).
WITH first_channel AS (
    SELECT user_id, MIN(order_date) AS first_order_date
    FROM orders GROUP BY user_id
)
SELECT
    DATE_TRUNC('month', fc.first_order_date) AS acquisition_month,
    COUNT(DISTINCT o.user_id) AS new_users,
    SUM(o.total_amount) AS attributed_revenue
FROM first_channel fc
JOIN orders o ON fc.user_id = o.user_id
GROUP BY acquisition_month
ORDER BY acquisition_month;
```

### Q43: Fraud Detection Pattern
```sql
-- Find suspicious orders: same user, multiple orders within 5 minutes, high value.
WITH order_gaps AS (
    SELECT user_id, order_id, order_date, total_amount,
        LAG(order_date) OVER (PARTITION BY user_id ORDER BY order_date) AS prev_order_time,
        LAG(total_amount) OVER (PARTITION BY user_id ORDER BY order_date) AS prev_amount
    FROM orders
)
SELECT user_id, order_id, order_date, total_amount,
    EXTRACT(EPOCH FROM order_date - prev_order_time) / 60 AS minutes_since_last
FROM order_gaps
WHERE EXTRACT(EPOCH FROM order_date - prev_order_time) / 60 < 5
  AND total_amount > 500
  AND prev_amount > 500
ORDER BY user_id, order_date;
```

### Q44: Customer Segmentation (RFM)
```sql
-- RFM segmentation: Recency, Frequency, Monetary.
WITH rfm AS (
    SELECT user_id,
        EXTRACT(DAY FROM CURRENT_DATE - MAX(order_date)) AS recency,
        COUNT(*) AS frequency,
        SUM(total_amount) AS monetary
    FROM orders
    GROUP BY user_id
)
SELECT user_id, recency, frequency, monetary,
    NTILE(5) OVER (ORDER BY recency DESC) AS r_score,
    NTILE(5) OVER (ORDER BY frequency) AS f_score,
    NTILE(5) OVER (ORDER BY monetary) AS m_score
FROM rfm
ORDER BY r_score + f_score + m_score DESC;
```

### Q45: Inventory Turnover
```sql
-- Calculate inventory turnover ratio per category.
WITH sales AS (
    SELECT p.category, SUM(oi.quantity) AS units_sold,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category
),
inventory AS (
    SELECT category, SUM(stock) AS total_stock, AVG(price) AS avg_price
    FROM products GROUP BY category
)
SELECT s.category, s.units_sold, i.total_stock,
    ROUND(s.units_sold::DECIMAL / NULLIF(i.total_stock, 0), 2) AS turnover_ratio
FROM sales s
JOIN inventory i ON s.category = i.category
ORDER BY turnover_ratio DESC;
```

### Q46: A/B Test Analysis
```sql
-- Compare conversion rates between control (A) and treatment (B) groups.
WITH experiment AS (
    SELECT user_id,
        CASE WHEN user_id % 2 = 0 THEN 'control' ELSE 'treatment' END AS group_name
    FROM users
),
conversions AS (
    SELECT e.group_name, COUNT(DISTINCT e.user_id) AS total_users,
        COUNT(DISTINCT o.user_id) AS converted_users
    FROM experiment e
    LEFT JOIN orders o ON e.user_id = o.user_id
    GROUP BY e.group_name
)
SELECT group_name, total_users, converted_users,
    ROUND(converted_users::DECIMAL / total_users * 100, 2) AS conversion_rate
FROM conversions;
```

### Q47: Funnel Analysis
```sql
-- E-commerce funnel: view -> cart -> checkout -> purchase.
WITH funnel AS (
    SELECT user_id,
        COUNT(DISTINCT CASE WHEN event = 'view' THEN user_id END) AS views,
        COUNT(DISTINCT CASE WHEN event = 'cart' THEN user_id END) AS carts,
        COUNT(DISTINCT CASE WHEN event = 'checkout' THEN user_id END) AS checkouts,
        COUNT(DISTINCT CASE WHEN event = 'purchase' THEN user_id END) AS purchases
    FROM events
    WHERE event_date >= CURRENT_DATE - INTERVAL '7 days'
    GROUP BY user_id
)
SELECT
    SUM(views) AS total_views,
    SUM(carts) AS total_carts,
    SUM(checkouts) AS total_checkouts,
    SUM(purchases) AS total_purchases,
    ROUND(SUM(carts)::DECIMAL / NULLIF(SUM(views), 0) * 100, 2) AS view_to_cart_pct,
    ROUND(SUM(purchases)::DECIMAL / NULLIF(SUM(carts), 0) * 100, 2) AS cart_to_purchase_pct
FROM funnel;
```

### Q48: Revenue per User Segment
```sql
-- Segment users by signup vintage and compare revenue.
SELECT
    CASE
        WHEN signup_date >= CURRENT_DATE - INTERVAL '30 days' THEN 'new_0_30d'
        WHEN signup_date >= CURRENT_DATE - INTERVAL '90 days' THEN 'mid_31_90d'
        ELSE 'old_90d_plus'
    END AS user_segment,
    COUNT(DISTINCT u.user_id) AS user_count,
    SUM(o.total_amount) AS total_revenue,
    ROUND(AVG(o.total_amount), 2) AS avg_revenue_per_user
FROM users u
LEFT JOIN orders o ON u.user_id = o.user_id
GROUP BY user_segment
ORDER BY total_revenue DESC;
```

### Q49: Anomaly Detection (Z-Score)
```sql
-- Flag orders with unusual amounts (z-score > 2).
WITH stats AS (
    SELECT AVG(total_amount) AS mean_amt, STDDEV(total_amount) AS std_amt
    FROM orders
)
SELECT o.order_id, o.user_id, o.total_amount,
    ROUND((o.total_amount - s.mean_amt) / NULLIF(s.std_amt, 0), 2) AS z_score
FROM orders o, stats s
WHERE ABS((o.total_amount - s.mean_amt) / NULLIF(s.std_amt, 0)) > 2
ORDER BY ABS((o.total_amount - s.mean_amt) / NULLIF(s.std_amt, 0)) DESC;
```

### Q50: Materialized View Pattern
```sql
-- Create a summary table that can be refreshed periodically.
CREATE MATERIALIZED VIEW daily_sales_summary AS
SELECT
    order_date::DATE AS sale_date,
    COUNT(*) AS order_count,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS avg_order_value,
    COUNT(DISTINCT user_id) AS unique_customers
FROM orders
GROUP BY order_date::DATE;

-- Refresh when stale
REFRESH MATERIALIZED VIEW daily_sales_summary;
```
**Why:** Materialized views pre-compute expensive aggregations. Used in production dashboards for fast reads.

---

## Quick Reference: Window Functions

| Function | Use Case | Syntax |
|----------|----------|--------|
| `ROW_NUMBER()` | Unique sequential number | `ROW_NUMBER() OVER (PARTITION BY x ORDER BY y)` |
| `RANK()` | Rank with gaps for ties | `RANK() OVER (ORDER BY y)` |
| `DENSE_RANK()` | Rank without gaps | `DENSE_RANK() OVER (ORDER BY y)` |
| `NTILE(n)` | Divide into n buckets | `NTILE(4) OVER (ORDER BY y)` |
| `LAG(col, n)` | Value from n rows before | `LAG(amount, 1) OVER (ORDER BY date)` |
| `LEAD(col, n)` | Value from n rows after | `LEAD(amount, 1) OVER (ORDER BY date)` |
| `FIRST_VALUE(col)` | First value in window | `FIRST_VALUE(col) OVER w` |
| `LAST_VALUE(col)` | Last value in window | Needs explicit frame clause |
| `SUM() OVER` | Running/cumulative sum | `SUM(col) OVER (ORDER BY date ROWS UNBOUNDED PRECEDING)` |
| `AVG() OVER` | Moving average | `AVG(col) OVER (ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)` |
| `CUME_DIST()` | Cumulative distribution | `CUME_DIST() OVER (ORDER BY y)` |
| `PERCENT_RANK()` | Percentile rank | `PERCENT_RANK() OVER (ORDER BY y)` |

## Quick Reference: Common Patterns

| Pattern | SQL Idiom |
|---------|-----------|
| Top N per group | `ROW_NUMBER() OVER (PARTITION BY x ORDER BY y DESC) <= N` |
| Consecutive rows | `date - ROW_NUMBER() OVER (...) AS grp` |
| Gap and island | Row-number subtraction trick |
| Running total | `SUM() OVER (ORDER BY date ROWS UNBOUNDED PRECEDING)` |
| Pivot | `SUM(CASE WHEN col = val THEN x END)` |
| Unpivot | `UNION ALL` with multiple SELECTs |
| Deduplication | `ROW_NUMBER() OVER (PARTITION BY key ORDER BY version DESC) = 1` |
| Fill missing dates | `generate_series()` + LEFT JOIN + COALESCE |
| Cohort analysis | CTE with DATE_TRUNC on signup + activity dates |
| Hierarchical traversal | Recursive CTE with UNION ALL |
