# The SELECT Statement

## 1. Introduction: The Core of SQL

The `SELECT` statement (Data Query Language - DQL) retrieves rows and columns from one or more database tables. It is the most frequently executed and versatile command in SQL.

---

## 2. Anatomy of a SELECT Query

### Written (Lexical) Syntax Order
```sql
SELECT [DISTINCT] column1, column2, expression AS alias
FROM table_name
WHERE filter_condition
GROUP BY grouping_columns
HAVING group_filter_condition
ORDER BY sort_column [ASC | DESC]
LIMIT n OFFSET m;
```

### Logical Execution Order
The database engine does **NOT** execute clauses in the order they are written. Understanding the actual execution pipeline is essential for writing bug-free queries:

```text
Step 1: FROM & JOIN     --> Locates tables, resolves joins, produces base dataset
Step 2: WHERE           --> Filters rows before grouping
Step 3: GROUP BY        --> Collapses rows into summary groups
Step 4: HAVING          --> Filters groups after aggregation
Step 5: SELECT          --> Evaluates column expressions, applies aliases
Step 6: DISTINCT        --> Eliminates duplicate rows from the output
Step 7: ORDER BY        --> Sorts the final result set
Step 8: LIMIT & OFFSET  --> Truncates the output to the requested window
```

*(Crucial Insight: Because `WHERE` executes before `SELECT`, you CANNOT use column aliases defined in `SELECT` within the `WHERE` clause!)*

---

## 3. Core SELECT Techniques

### A. Selecting Specific Columns vs. `SELECT *`
```sql
-- Avoid in production (retrieves unnecessary payload, breaks when schema changes)
SELECT * FROM employees;

-- Recommended: Select only necessary columns
SELECT employee_id, first_name, last_name, salary 
FROM employees;
```

### B. Column Aliases (`AS`)
Rename output headers for readability and reporting:
```sql
SELECT 
    first_name AS "First Name",
    salary AS annual_base_salary,
    salary / 12.0 AS monthly_salary
FROM employees;
```

### C. Calculated and Computed Columns
Execute mathematical and logical transformations directly within the query:
```sql
SELECT 
    product_name,
    unit_price,
    tax_rate,
    ROUND(unit_price * (1 + tax_rate), 2) AS price_with_tax
FROM products;
```

### D. Eliminating Duplicates with `DISTINCT`
Removes duplicate rows from the final result set:
```sql
-- Returns unique departments
SELECT DISTINCT department 
FROM employees;

-- Multi-column distinct: combination of department and job_title must be unique
SELECT DISTINCT department, job_title 
FROM employees;
```

---

## 4. Key Takeaways

1. `SELECT` retrieves data without modifying underlying tables.
2. The logical processing order begins at `FROM` and ends at `LIMIT`.
3. Never use `SELECT *` in production application code.
4. Use `DISTINCT` to inspect unique attribute sets.
