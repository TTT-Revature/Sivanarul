# Grouping Result Sets with GROUP BY

## 1. What Is GROUP BY?

`GROUP BY` divides the result set into groups of rows that share the same value in one or more specified columns, then applies aggregate functions to each group independently.

```text
Employees Table:
+--------+------------+--------+
| emp_id | department | salary |
+--------+------------+--------+
|   1    | IT         | 72000  |
|   2    | HR         | 55000  |     GROUP BY department
|   3    | IT         | 68000  |  ───────────────────────>
|   4    | HR         | 60000  |
|   5    | IT         | 80000  |
+--------+------------+--------+

Result:
+------------+-------+---------------+
| department | count | avg_salary    |
+------------+-------+---------------+
| IT         |   3   | 73333.33      |
| HR         |   2   | 57500.00      |
+------------+-------+---------------+
```

---

## 2. Basic GROUP BY Syntax

```sql
SELECT department, COUNT(*) AS employee_count, AVG(salary) AS avg_salary
FROM employees
GROUP BY department;
```

**Rule**: Every column in `SELECT` that is NOT inside an aggregate function **must appear** in `GROUP BY`.

---

## 3. GROUP BY with Multiple Columns

```sql
-- Count employees by department AND job title
SELECT department, job_title, COUNT(*) AS headcount
FROM employees
GROUP BY department, job_title
ORDER BY department, headcount DESC;
```

---

## 4. HAVING: Filtering Groups

`WHERE` filters individual rows **before** grouping.
`HAVING` filters whole groups **after** aggregation.

```sql
-- Only departments with more than 5 employees
SELECT department, COUNT(*) AS headcount
FROM employees
GROUP BY department
HAVING COUNT(*) > 5;

-- Departments where average salary exceeds 70,000
SELECT department, ROUND(AVG(salary), 2) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 70000;
```

---

## 5. WHERE vs. HAVING: Critical Difference

```sql
-- WHERE: Filters rows first, THEN groups (pre-aggregation)
SELECT department, COUNT(*) AS active_count
FROM employees
WHERE status = 'ACTIVE'          -- Excludes INACTIVE employees from input
GROUP BY department;

-- HAVING: Groups first, THEN filters groups (post-aggregation)
SELECT department, COUNT(*) AS employee_count
FROM employees
GROUP BY department
HAVING COUNT(*) >= 10;           -- Only keeps large departments

-- Combined: Both WHERE and HAVING in one query
SELECT department, ROUND(AVG(salary), 2) AS avg_salary
FROM employees
WHERE status = 'ACTIVE'          -- Filter rows first
GROUP BY department
HAVING AVG(salary) > 60000;     -- Then filter groups
```

---

## 6. Complete Example: Sales Report

```sql
SELECT
    p.category,
    COUNT(DISTINCT o.order_id) AS number_of_orders,
    SUM(oi.quantity) AS total_units_sold,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS total_revenue,
    ROUND(AVG(oi.unit_price), 2) AS avg_unit_price
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.status = 'COMPLETED'
  AND o.order_date BETWEEN '2026-01-01' AND '2026-12-31'
GROUP BY p.category
HAVING SUM(oi.quantity * oi.unit_price) > 10000
ORDER BY total_revenue DESC;
```

---

## 7. The Full SELECT Clause Order

```sql
SELECT   -- 5. Choose what to output
FROM     -- 1. Identify tables
WHERE    -- 2. Filter rows
GROUP BY -- 3. Group rows
HAVING   -- 4. Filter groups
ORDER BY -- 6. Sort final output
LIMIT    -- 7. Cap rows returned
```
