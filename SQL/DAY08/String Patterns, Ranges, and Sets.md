# String Patterns, Ranges, and Sets

## 1. Overview

SQL provides powerful tools to filter rows based on:
- **String Patterns** – partial string matching using `LIKE` and `ILIKE`
- **Ranges** – bounded comparisons using `BETWEEN`
- **Sets** – membership checks using `IN` / `NOT IN`

---

## 2. String Patterns with LIKE

### Wildcard Characters
| Wildcard | Meaning |
|:---|:---|
| `%` | Any sequence of zero or more characters |
| `_` | Exactly one character |

```sql
-- Names starting with 'Jo'
SELECT * FROM employees WHERE first_name LIKE 'Jo%';
-- Matches: John, Joanna, Joseph, Jo

-- Names ending with 'son'
SELECT * FROM customers WHERE last_name LIKE '%son';
-- Matches: Johnson, Jackson, Anderson

-- Email containing 'gmail'
SELECT * FROM users WHERE email LIKE '%gmail%';

-- Exactly 3-character department codes
SELECT * FROM departments WHERE dept_code LIKE '___';

-- Second character is 'a'
SELECT * FROM employees WHERE first_name LIKE '_a%';
-- Matches: Sarah, Tamara, Lana
```

---

## 3. Case-Insensitive Pattern Matching: ILIKE (PostgreSQL)

`ILIKE` works exactly like `LIKE` but ignores letter case:

```sql
-- Finds 'alice', 'ALICE', 'Alice', 'aLiCe'
SELECT * FROM users WHERE username ILIKE 'alice';

-- All products whose names include 'phone' regardless of case
SELECT * FROM products WHERE product_name ILIKE '%phone%';
```

**MySQL Note**: By default, MySQL string comparisons are case-insensitive for most collations. Use `LIKE BINARY` for case-sensitive matching in MySQL.

---

## 4. Escaping Wildcards

If you need to search for a literal `%` or `_` character (not as wildcards), use `ESCAPE`:

```sql
-- Find rows where description literally contains '100%'
SELECT * FROM offers WHERE description LIKE '100\%' ESCAPE '';
```

---

## 5. Ranges with BETWEEN

`BETWEEN low AND high` is **inclusive** — it includes both boundary values.

```sql
-- Numeric range
SELECT * FROM products
WHERE price BETWEEN 50.00 AND 150.00;
-- Equivalent to: WHERE price >= 50.00 AND price <= 150.00

-- Date range
SELECT order_id, order_date, total
FROM orders
WHERE order_date BETWEEN '2026-01-01' AND '2026-06-30';

-- String range (alphabetical)
SELECT * FROM employees
WHERE last_name BETWEEN 'Adams' AND 'Brown';
-- Returns employees with last names from 'Adams' up to (and including) 'Brown'

-- NOT BETWEEN
SELECT * FROM products
WHERE stock_quantity NOT BETWEEN 1 AND 50;
-- Returns products with stock_quantity < 1 OR > 50
```

---

## 6. Sets with IN

`IN (...)` checks whether a column value is a member of a provided list.

```sql
-- Specific departments
SELECT * FROM employees
WHERE department IN ('Engineering', 'Product', 'Design');
-- Equivalent to: WHERE department = 'Engineering' OR department = 'Product' OR ...

-- Specific order statuses
SELECT order_id, status FROM orders
WHERE status IN ('PENDING', 'PROCESSING');

-- NOT IN: Exclude specific values
SELECT * FROM products
WHERE category NOT IN ('Discontinued', 'Draft');

-- IN with a subquery (dynamic set)
SELECT * FROM orders
WHERE customer_id IN (
    SELECT customer_id FROM customers
    WHERE country = 'India'
);
```

---

## 7. Regular Expressions (Advanced Pattern Matching)

For complex patterns beyond `LIKE`, most databases support regex:

```sql
-- PostgreSQL: Regex operator ~
SELECT * FROM employees WHERE email ~ '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$';

-- MySQL: REGEXP
SELECT * FROM employees WHERE phone_number REGEXP '^\+1-[0-9]{3}-[0-9]{3}-[0-9]{4}$';

-- Case-insensitive regex in PostgreSQL
SELECT * FROM products WHERE product_name ~* 'phone|tablet|laptop';
```

---

## 8. Combining Pattern, Range, and Set Filters

```sql
-- Products starting with 'Samsung', priced 200-800, in specific categories
SELECT product_id, product_name, price, category
FROM products
WHERE product_name LIKE 'Samsung%'
  AND price BETWEEN 200.00 AND 800.00
  AND category IN ('Smartphone', 'Tablet', 'Laptop')
ORDER BY price ASC;
```
