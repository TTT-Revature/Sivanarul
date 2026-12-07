# 32. Index Selection and Performance Tuning

## Learning objectives
- Design optimal compound indexes using the **ESR Rule (Equality, Sort, Range)**.
- Build **covered queries** and evaluate **selectivity**.
- Audit existing indexes (`$indexStats`), detect slow queries (Profiler), and avoid common tuning traps.

---

## 1. The ESR Rule (Equality → Sort → Range)
The **ESR Rule** is the most important guideline for choosing the order of fields in a MongoDB compound index:

```mermaid
flowchart LR
    E["1. EQUALITY (Exact matches: =, $eq)"] --> S["2. SORT (ORDER BY fields)"]
    S --> R["3. RANGE (Inequalities: $gt, $lt, $gte, $in)"]
```

### Why this exact order?
1. **Equality first (`=`)**: Narrows down the B-Tree immediately to exact matching slices.
2. **Sort second (`sort()`)**: Within those exact equality matches, keys are already pre-sorted in the B-Tree — avoiding a costly 100 MB in-memory `SORT` stage!
3. **Range last (`$gt`, `$lt`, `$gte`, `$lte`)**: Range scans inspect a slice of keys. Putting range *before* sort forces MongoDB to re-sort across multiple range buckets in RAM!

### Real example on `db.books`
Suppose your app runs:

```javascript
db.books.find({
  category: "Programming",   // Equality
  price: { $lt: 700 }        // Range
}).sort({ stock: -1 })       // Sort
```

Applying **E → S → R**:
- **E (Equality):** `category`
- **S (Sort):** `stock`
- **R (Range):** `price`

Best index:
```javascript
db.books.createIndex({ category: 1, stock: -1, price: 1 })
```

*(What if `$in` is used? A small `$in` acts like multiple equality lookups when paired carefully, though large `$in` arrays behave closer to range scans — verify with `explain("executionStats")`!)*

---

## 2. Selectivity and Cardinality
**Selectivity** measures how effectively a field narrows down results:
- **High selectivity (great for leading index keys):** `email`, `isbn`, `orderNo`, `userId` — each value matches only 1 or a few documents.
- **Low selectivity (poor standalone index):** `available: true` or `gender` — matches ~50%–90% of the whole collection!

For example, if 90% of books have `available: true`, indexing `{ available: 1 }` alone barely helps; combining it in a compound index or using a partial index (`stock > 0`) is much better.

---

## 3. Covered Queries (Zero Document Reads)
A **covered query** finishes completely inside the index without reading any document from the collection (`totalDocsExamined: 0`):

```javascript
db.books.createIndex({ category: 1, title: 1, price: 1 })

// Covered! All filter, sort, and projected fields live in the index, and _id is excluded
db.books.find(
  { category: "Programming" },
  { _id: 0, title: 1, price: 1 }
).sort({ title: 1 }).explain("executionStats")
```

Requirements for a covered query:
1. Every field in the query filter, sort, and projection is inside the index.
2. `_id: 0` is explicitly set (unless `_id` is part of the index).
3. None of the indexed fields are arrays (not a multikey index) or nested subdocument checks requiring document fetch.

---

## 4. Finding Unused and Slow Operations

### A. Find unused indexes with `$indexStats`
Unused indexes waste RAM and slow down every insert and update. Inspect usage counts:

```javascript
db.books.aggregate([{ $indexStats: {} }])
```

Look at `accesses.ops`: if an index shows `0` operations across normal production traffic (after ruling out monthly reporting jobs!), consider dropping it.

### B. Catch slow queries with the Database Profiler
Log any query slower than `100 ms`:

```javascript
// 0 = off, 1 = slow queries only, 2 = all operations
db.setProfilingLevel(1, { slowms: 100 })

// Inspect captured slow queries in system.profile
db.system.profile.find().sort({ ts: -1 }).limit(5)

// Turn off when done debugging (level 0 or back to default)
db.setProfilingLevel(0)
```

### C. Temporarily testing a specific index with `hint()`
Force MongoDB to try an index during benchmarking:

```javascript
db.books.find({ category: "Programming", price: { $lt: 700 } })
  .hint({ category: 1, price: -1 })
  .explain("executionStats")
```

*(Use `hint()` for diagnosis — avoid hardcoding `hint()` permanently in application code unless strictly necessary, because it bypasses MongoDB's adaptive optimizer.)*

---

## 5. Practical Performance Tuning Checklist

| Check | Target Goal |
|---|---|
| Does every frequent query have a supporting index? | Eliminate `COLLSCAN` on large collections |
| Do compound indexes follow **E → S → R**? | Avoid in-memory `SORT` stages |
| Does `nReturned ≈ totalDocsExamined`? | High index selectivity; low wasted reads |
| Are unused/redundant indexes dropped? | Faster writes & smaller index RAM footprint |
| Do hot indexes + working set fit in RAM? | Prevent slow disk I/O thrashing |
| Are `$ne`, `$nin`, and unanchored `$regex` minimized? | Avoid wide index/collection scans |

## Common mistakes
- Putting Range before Sort in a compound index (`{ category: 1, price: 1, stock: -1 }` instead of `{ category: 1, stock: -1, price: 1 }`).
- Leaving dozens of unused trial indexes behind after development.
- Leaving `setProfilingLevel(2)` turned on in busy production systems (adds heavy logging overhead).
- Using `$ne` or `$nin` on huge collections expecting fast index lookups (negations usually scan most entries).

## Practical exercise
1. Write down the ESR order and create the optimal index for:
   `db.books.find({ category: "Database", stock: { $gte: 5 } }).sort({ price: -1 })`
2. Verify with `.explain("executionStats")` that `stage` has no in-memory `SORT`.
3. Modify the projection to `{ _id: 0, title: 1, price: 1 }` and test adding `title` to make it a **covered query** (`totalDocsExamined: 0`).
4. Run `db.books.aggregate([{ $indexStats: {} }])` and inspect `accesses.ops` for each index.

## Knowledge check
1. What does **ESR** stand for in compound index design?
2. Why should **Sort** come before **Range** in a compound index?
3. What makes a query a **covered query**, and why is `_id: 0` usually needed?
4. How do you discover indexes that are never used in production?
5. Why should you avoid putting a standalone index on a low-cardinality boolean field?

## Quick revision
- Order compound indexes as **Equality → Sort → Range (ESR)**.
- Prefer high-selectivity fields, drop unused indexes via `$indexStats`, and keep hot working sets in RAM.
- Use `.explain("executionStats")` and the Database Profiler (`slowms`) to verify every optimization with real numbers.
