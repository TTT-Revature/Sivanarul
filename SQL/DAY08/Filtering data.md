# Filtering Data with WHERE

## 1. What Is Filtering?

The `WHERE` clause restricts which rows are returned (or affected) by a SQL query.
It acts as a row-level gate: only rows where the condition evaluates to **TRUE** pass through.

```text
Full Table
+----+----------+------+
| id | name     | dept |
+----+----------+------+
|  1 | Alice    | HR   |
|  2 | Bob      | IT   |   <-- WHERE dept = 'IT'   => only row 2 & 3 pass
|  3 | Charlie  | IT   |
|  4 | Diana    | HR   |
+----+----------+------+
```

---

## 2. Basic Comparison Operators

| Operator | Meaning | Example |
|:---|:---|:---|
| `=` | Equal | `dept = 'IT'` |
| `<>` or `!=` | Not equal | `dept <> 'HR'` |
| `>` | Greater than | `salary > 50000` |
| `<` | Less than | `salary < 30000` |
| `>=` | Greater than or equal | `age >= 18` |
| `<=` | Less than or equal | `score <= 100` |

```sql
-- Employees earning above 60,000
SELECT first_name, last_name, salary
FROM employees
WHERE salary > 60000;

-- Orders placed on or after a specific date
SELECT order_id, customer_id, order_date
FROM orders
WHERE order_date >= '2026-01-01';
```

---

## 3. Filtering on NULL Values

`NULL` represents an **unknown or missing value**. Standard comparison operators (`=`, `<>`) do NOT work with NULL.

```sql
-- WRONG: returns no rows even if phone is NULL
SELECT * FROM employees WHERE phone = NULL;

-- CORRECT
SELECT * FROM employees WHERE phone IS NULL;
SELECT * FROM employees WHERE phone IS NOT NULL;
```

---

## 4. Combining Conditions: AND / OR / NOT

```sql
-- AND: both conditions must be true
SELECT * FROM products
WHERE category = 'Electronics' AND price < 500;

-- OR: at least one condition must be true
SELECT * FROM employees
WHERE department = 'HR' OR department = 'Finance';

-- NOT: inverts the condition
SELECT * FROM orders
WHERE NOT status = 'CANCELLED';
```

**Operator Precedence** (high to low): `NOT` → `AND` → `OR`
Always use parentheses to make intent explicit:
```sql
-- Ambiguous: AND binds first
WHERE category = 'Books' OR category = 'Music' AND price < 20

-- Clear and correct
WHERE (category = 'Books' OR category = 'Music') AND price < 20
```

---

## 5. Range Filter: BETWEEN

```sql
-- Inclusive: includes both boundary values
SELECT product_name, price
FROM products
WHERE price BETWEEN 100 AND 500;

-- Date range
SELECT * FROM orders
WHERE order_date BETWEEN '2026-01-01' AND '2026-12-31';
```

---

## 6. List Filter: IN

```sql
-- Equivalent to: dept = 'HR' OR dept = 'Finance' OR dept = 'Legal'
SELECT * FROM employees
WHERE department IN ('HR', 'Finance', 'Legal');

-- Exclude specific IDs
SELECT * FROM products
WHERE product_id NOT IN (5, 12, 99);
```

---

## 7. Pattern Matching: LIKE

Wildcards:
- `%` → matches zero or more characters
- `_` → matches exactly one character

```sql
-- Names starting with 'Al'
SELECT * FROM customers WHERE first_name LIKE 'Al%';

-- Emails ending with '@gmail.com'
SELECT * FROM users WHERE email LIKE '%@gmail.com';

-- Exactly 5-letter last names
SELECT * FROM employees WHERE last_name LIKE '_____';
```

---

## 8. Real-World Example

```sql
-- Active employees in IT or Engineering, hired in 2025, earning 40K–90K
SELECT employee_id, first_name, last_name, salary, hire_date
FROM employees
WHERE department IN ('IT', 'Engineering')
  AND status = 'ACTIVE'
  AND hire_date BETWEEN '2025-01-01' AND '2025-12-31'
  AND salary BETWEEN 40000 AND 90000
ORDER BY salary DESC;
```

---

## 9. Quick Reference

| Task | SQL |
|:---|:---|
| Exact match | `WHERE col = 'value'` |
| Not equal | `WHERE col <> 'value'` |
| Range | `WHERE col BETWEEN a AND b` |
| List | `WHERE col IN (x, y, z)` |
| Starts with | `WHERE col LIKE 'prefix%'` |
| Missing value | `WHERE col IS NULL` |
| Multiple AND | `WHERE cond1 AND cond2` |
