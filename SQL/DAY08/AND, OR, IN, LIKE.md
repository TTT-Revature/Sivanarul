# Logical Operators: AND, OR, IN, LIKE

## 1. Overview

SQL provides four key logical operators for building filter conditions in `WHERE`, `HAVING`, and `JOIN ON` clauses:

| Operator | Type | Purpose |
|:---|:---|:---|
| `AND` | Logical combinator | All conditions must be true |
| `OR` | Logical combinator | At least one condition must be true |
| `IN` | Set membership | Value must be in a list |
| `LIKE` | Pattern matching | String must match a pattern |

---

## 2. AND Operator

Returns rows where **all** specified conditions are simultaneously true.

```sql
-- Employee must be in IT AND earning over 60K AND currently active
SELECT first_name, last_name, department, salary, status
FROM employees
WHERE department = 'IT'
  AND salary > 60000
  AND status = 'ACTIVE';

-- Product must have price between 100-500 AND stock > 0
SELECT product_name, price, stock_qty
FROM products
WHERE price BETWEEN 100 AND 500
  AND stock_qty > 0;
```

---

## 3. OR Operator

Returns rows where **at least one** of the conditions is true.

```sql
-- Customer from India OR from USA
SELECT full_name, country
FROM customers
WHERE country = 'India' OR country = 'USA';

-- Orders that are PENDING or PROCESSING
SELECT order_id, status, total_amount
FROM orders
WHERE status = 'PENDING' OR status = 'PROCESSING';
```

---

## 4. Combining AND with OR (Operator Precedence)

`AND` has **higher precedence** than `OR` — it binds tighter. Always use parentheses to avoid subtle bugs:

```sql
-- ❌ Bug: 'AND' binds first, so this means:
-- (category = 'Electronics' AND price < 500) OR category = 'Books'
WHERE category = 'Electronics' AND price < 500 OR category = 'Books'

-- ✅ Correct with parentheses
WHERE (category = 'Electronics' OR category = 'Books') AND price < 500
```

---

## 5. IN Operator

Checks whether a value is a member of a specified list. Far cleaner than multiple `OR` conditions.

```sql
-- Equivalent to: status = 'PENDING' OR status = 'SHIPPED' OR status = 'DELIVERED'
SELECT order_id, status
FROM orders
WHERE status IN ('PENDING', 'SHIPPED', 'DELIVERED');

-- NOT IN: Excludes the listed values
SELECT product_name, category
FROM products
WHERE category NOT IN ('Discontinued', 'Draft', 'Archived');

-- IN with a subquery (dynamic set)
SELECT * FROM employees
WHERE department_id IN (
    SELECT department_id
    FROM departments
    WHERE location = 'Chennai'
);
```

---

## 6. LIKE Operator (Pattern Matching)

`LIKE` matches string values against a pattern using wildcards:
- `%` → any sequence of characters (including empty)
- `_` → exactly one character

```sql
-- Starts with 'App'
SELECT * FROM products WHERE product_name LIKE 'App%';
-- Matches: Apple, Application, Apparel

-- Ends with '.com'
SELECT * FROM companies WHERE website LIKE '%.com';

-- Contains 'phone' anywhere
SELECT * FROM products WHERE product_name LIKE '%phone%';
-- Matches: iPhone, Smartphone, Phone Case

-- 4-letter first name
SELECT * FROM employees WHERE first_name LIKE '____';

-- NOT LIKE: Exclude the pattern
SELECT * FROM users WHERE email NOT LIKE '%@spam.com';
```

---

## 7. Real-World Query: Combining All Four

```sql
-- Active premium customers from specific cities who made purchases this year
-- and whose names suggest they are individuals (not companies)
SELECT
    c.customer_id,
    c.full_name,
    c.city,
    COUNT(o.order_id) AS total_orders,
    SUM(o.total_amount) AS lifetime_value
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE c.city IN ('Mumbai', 'Delhi', 'Bangalore', 'Chennai')
  AND c.tier IN ('PREMIUM', 'VIP')
  AND c.full_name NOT LIKE '% Ltd%'
  AND c.full_name NOT LIKE '% Pvt%'
  AND o.order_date >= '2026-01-01'
  AND o.status NOT IN ('CANCELLED', 'REFUNDED')
GROUP BY c.customer_id, c.full_name, c.city
HAVING SUM(o.total_amount) > 5000
ORDER BY lifetime_value DESC;
```

---

## 8. Summary Table

| Operator | True When... | Example |
|:---|:---|:---|
| `AND` | ALL conditions are true | `dept = 'IT' AND salary > 50000` |
| `OR` | ANY condition is true | `dept = 'IT' OR dept = 'HR'` |
| `IN (...)` | Value is in the list | `status IN ('A', 'B')` |
| `NOT IN (...)` | Value is NOT in the list | `status NOT IN ('C', 'D')` |
| `LIKE 'X%'` | Starts with X | `name LIKE 'Jo%'` |
| `LIKE '%X'` | Ends with X | `email LIKE '%@gmail.com'` |
| `LIKE '%X%'` | Contains X | `name LIKE '%ali%'` |
