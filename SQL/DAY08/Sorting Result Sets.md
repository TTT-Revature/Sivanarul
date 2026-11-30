# Sorting Result Sets with ORDER BY

## 1. Why Sort?

Without an `ORDER BY` clause, SQL databases make **no guarantee** about the sequence of returned rows. The order could change between executions depending on internal storage, indexes, and query plans. Always sort explicitly when order matters.

---

## 2. Basic Syntax

```sql
SELECT column1, column2
FROM table_name
ORDER BY sort_column [ASC | DESC];
```

- **`ASC`** (Ascending): Smallest → Largest, A → Z, Oldest → Newest. This is the **default** when direction is omitted.
- **`DESC`** (Descending): Largest → Smallest, Z → A, Newest → Oldest.

```sql
-- Sort employees by salary, highest first
SELECT first_name, last_name, salary
FROM employees
ORDER BY salary DESC;

-- Sort products A to Z
SELECT product_name, price
FROM products
ORDER BY product_name ASC;
```

---

## 3. Multi-Column Sorting

You can sort by multiple columns. The database applies sort keys from left to right—the second column only breaks ties in the first:

```sql
-- Sort by department (A-Z), then within each department sort by salary (high to low)
SELECT first_name, last_name, department, salary
FROM employees
ORDER BY department ASC, salary DESC;

-- Sort by country, then city, then customer name
SELECT customer_id, full_name, city, country
FROM customers
ORDER BY country ASC, city ASC, full_name ASC;
```

---

## 4. Sorting by Column Position Number

You can reference columns by their position in the `SELECT` list (1-based):

```sql
SELECT first_name, last_name, salary, department
FROM employees
ORDER BY 4 ASC, 3 DESC;
-- Sorts by: department ASC, then salary DESC
```

**Caution**: This style is brittle. If you rearrange `SELECT` columns, the sort order silently changes. Only use in ad-hoc queries, never in application code.

---

## 5. Sorting by Computed Expressions or Aliases

```sql
-- Sort by a calculated column using the alias
SELECT
    product_name,
    unit_price,
    stock_qty,
    unit_price * stock_qty AS inventory_value
FROM products
ORDER BY inventory_value DESC;

-- Sort by expression directly
SELECT first_name, last_name, hire_date
FROM employees
ORDER BY EXTRACT(YEAR FROM hire_date) ASC,
         EXTRACT(MONTH FROM hire_date) ASC;
```

---

## 6. Handling NULL Values in Sorting

By default, different databases treat NULLs differently in sorting:

```sql
-- PostgreSQL: Put NULLs last when sorting ascending
SELECT * FROM employees
ORDER BY manager_id ASC NULLS LAST;

-- PostgreSQL: Put NULLs first when sorting descending
SELECT * FROM employees
ORDER BY manager_id DESC NULLS FIRST;
```

---

## 7. Limiting Rows: LIMIT and OFFSET

`LIMIT` controls how many rows are returned. `OFFSET` skips that many rows from the start—used for **pagination**:

```sql
-- Top 5 highest-paid employees
SELECT first_name, salary
FROM employees
ORDER BY salary DESC
LIMIT 5;

-- Page 3 of results (10 rows per page)
SELECT product_id, product_name, price
FROM products
ORDER BY product_name ASC
LIMIT 10 OFFSET 20;  -- Skip 20 rows, show rows 21-30
```

---

## 8. Practical Examples

```sql
-- Latest 10 orders
SELECT order_id, customer_id, total_amount, created_at
FROM orders
ORDER BY created_at DESC
LIMIT 10;

-- Alphabetical leaderboard for a game, excluding unranked players
SELECT username, score, level
FROM game_players
WHERE score IS NOT NULL
ORDER BY score DESC, level DESC, username ASC
LIMIT 100;
```
