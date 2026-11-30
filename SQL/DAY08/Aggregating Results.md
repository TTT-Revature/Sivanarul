# Aggregating Results with Aggregate Functions

## 1. What Are Aggregate Functions?

Aggregate functions **collapse multiple rows into a single summary value**. They are used in reporting, analytics, and dashboards to calculate totals, averages, counts, and extremes.

```text
Before Aggregation:          After COUNT(*):
+-----------+                +-------+
| salary    |                | count |
+-----------+                +-------+
| 55000     |   COUNT(*)     |   4   |
| 72000     | ----------->   +-------+
| 48000     |
| 91000     |
+-----------+
```

---

## 2. The Five Core Aggregate Functions

| Function | Description | Ignores NULLs? |
|:---|:---|:---|
| `COUNT(*)` | Counts all rows, including NULLs | No |
| `COUNT(column)` | Counts rows where column is NOT NULL | Yes |
| `SUM(column)` | Total sum of numeric values | Yes |
| `AVG(column)` | Arithmetic mean | Yes |
| `MAX(column)` | Maximum value (number, date, or string) | Yes |
| `MIN(column)` | Minimum value | Yes |

---

## 3. COUNT: Counting Rows

```sql
-- Total number of employees
SELECT COUNT(*) AS total_employees FROM employees;

-- Count employees who have a phone number on file (not NULL)
SELECT COUNT(phone_number) AS employees_with_phone FROM employees;

-- Count of distinct departments
SELECT COUNT(DISTINCT department) AS unique_departments FROM employees;
```

---

## 4. SUM: Totalling Values

```sql
-- Total payroll cost
SELECT SUM(salary) AS total_payroll FROM employees;

-- Total revenue from completed orders
SELECT SUM(total_amount) AS total_revenue
FROM orders
WHERE status = 'COMPLETED';
```

---

## 5. AVG: Calculating Averages

```sql
-- Average product price
SELECT AVG(price) AS average_price FROM products;

-- Average salary, rounded to 2 decimal places
SELECT ROUND(AVG(salary), 2) AS avg_salary FROM employees;

-- Note: AVG ignores NULL values automatically
-- Use COALESCE to include NULLs as 0 in average
SELECT AVG(COALESCE(bonus, 0)) AS avg_bonus_incl_no_bonus FROM employees;
```

---

## 6. MAX and MIN: Finding Extremes

```sql
-- Highest and lowest salaries
SELECT MAX(salary) AS highest_salary,
       MIN(salary) AS lowest_salary
FROM employees;

-- Most recent and oldest order dates
SELECT MAX(order_date) AS latest_order,
       MIN(order_date) AS first_ever_order
FROM orders;

-- Alphabetically first and last product names
SELECT MIN(product_name) AS first_alpha,
       MAX(product_name) AS last_alpha
FROM products;
```

---

## 7. Using Multiple Aggregates Together

```sql
-- Payroll summary report
SELECT
    COUNT(*) AS total_employees,
    COUNT(DISTINCT department) AS departments,
    MIN(salary) AS min_salary,
    MAX(salary) AS max_salary,
    ROUND(AVG(salary), 2) AS avg_salary,
    SUM(salary) AS total_payroll
FROM employees
WHERE status = 'ACTIVE';
```

---

## 8. Filtering Before Aggregation with WHERE

`WHERE` runs **before** the aggregate function, so it filters which rows are included:

```sql
-- Average salary only for the IT department
SELECT AVG(salary) AS it_avg_salary
FROM employees
WHERE department = 'IT';
```

---

## 9. Important Rules

1. You **cannot mix** individual (unaggregated) columns with aggregate functions in `SELECT` without a `GROUP BY` clause.
2. `WHERE` cannot filter on aggregate results — use `HAVING` instead (covered in Grouping).
3. All aggregate functions except `COUNT(*)` skip `NULL` values automatically.
