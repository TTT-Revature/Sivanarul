# 35. `$sort`, `$limit` and `$skip` Stages

## Learning objectives
- Sort, limit, and paginate results inside an aggregation pipeline.
- Understand why **stage order matters** in `aggregate()` (unlike `find()`).
- Know MongoDB's `$sort` + `$limit` Top-N optimization and the 100 MB memory limit (`allowDiskUse`).

---

## 1. Overview of Stages

| Stage | Syntax | Purpose |
|---|---|---|
| **`$sort`** | `{ $sort: { field: -1 } }` | Orders documents (`1` ascending, `-1` descending) |
| **`$limit`** | `{ $limit: 5 }` | Passes at most the first `N` documents forward |
| **`$skip`** | `{ $skip: 10 }` | Discards the first `N` documents and forwards the rest |

---

## 2. Stage Order Matters in Pipelines!
Remember from Module 16: with `db.books.find().limit(3).sort({ price: -1 })`, MongoDB *always* sorts before limiting.

Inside **`aggregate()`**, however, stages execute **strictly in the order you write them**!

### Pattern A: Global Top 3 Most Expensive Books (`$sort` → `$limit`)
```javascript
db.books.aggregate([
  { $sort: { price: -1 } },
  { $limit: 3 },
  { $project: { _id: 0, title: 1, price: 1 } }
])
```
Reads all books → sorts by `price` descending → returns the **3 highest-priced books overall**.

### Pattern B: Limit first, then sort (`$limit` → `$sort`) — Usually NOT what you want!
```javascript
db.books.aggregate([
  { $limit: 3 },
  { $sort: { price: -1 } },
  { $project: { _id: 0, title: 1, price: 1 } }
])
```
Picks the first 3 documents encountered in storage order and sorts *only those 3*!

---

## 3. Sorting After `$group`
A very common workflow is grouping first, then finding the **Top-N groups**:

```javascript
// Top 2 categories by total inventory value
db.books.aggregate([
  {
    $group: {
      _id: "$category",
      totalValue: { $sum: { $multiply: ["$price", "$stock"] } },
      bookCount: { $sum: 1 }
    }
  },
  { $sort: { totalValue: -1, _id: 1 } },  // _id: 1 breaks ties consistently
  { $limit: 2 }
])
```

**Best practice:** Always include a unique tie-breaker field (such as `_id: 1`) when sorting before `$skip` and `$limit` so pagination never jumps inconsistently when two documents have identical prices or totals!

---

## 4. Pagination Inside Aggregation (`$sort` → `$skip` → `$limit`)

```javascript
// Page 2 (3 books per page), sorted alphabetically by title
db.books.aggregate([
  { $match: { stock: { $gt: 0 } } },
  { $sort: { title: 1, _id: 1 } },
  { $skip: 3 },
  { $limit: 3 },
  { $project: { _id: 0, title: 1, price: 1, stock: 1 } }
])
```

*(Need both total count AND the current page in one query? Use `$facet`, covered in Module 38!)*

---

## 5. `$sort` Memory Limit & Optimization

### 1. `$sort` + `$limit` Top-N Coalescing
When `$limit` immediately follows `$sort`, MongoDB automatically optimizes memory by maintaining only a **Top-N priority buffer** in RAM instead of sorting millions of documents fully!

### 2. The 100 MB Blocking Sort Limit (`allowDiskUse`)
An in-memory blocking `$sort` (when no index supports the sort) is capped at **100 MB of RAM**. If sorting huge datasets fails with an out-of-memory error:

```javascript
db.books.aggregate(
  [
    { $group: { _id: "$author", totalStock: { $sum: "$stock" } } },
    { $sort: { totalStock: -1 } }
  ],
  { allowDiskUse: true }
)
```

*(Note: Better yet, put `$match` and index-backed `$sort` at the very start of the pipeline whenever possible so the sort finishes directly via an index!)*

---

## Common mistakes
- Putting `$limit` before `$sort` when trying to find the Top-N highest or lowest records.
- Using `$skip` + `$limit` after `$sort` without a unique tie-breaker (like `_id: 1`), causing duplicate or skipped rows across pages on tied values.
- Sorting before `$group` unless you specifically rely on `$first` / `$last` accumulators inside `$group`.

## Practical exercise
1. Find the **top 3 cheapest in-stock books** using `$match`, `$sort`, `$limit`, and `$project`.
2. Group books by `category`, sort by `avgPrice` descending, and return only the **2nd highest** category (`$skip: 1` + `$limit: 1`).
3. Write a paginated pipeline showing Page 2 (2 items per page) of `"Programming"` books sorted by `price: -1, _id: 1`.

## Knowledge check
1. How does the execution order of `$sort` and `$limit` differ between `find()` and `aggregate()`?
2. Why should you add `_id: 1` as a second sort key before `$skip` and `$limit`?
3. What optimization happens automatically when `$limit` immediately follows `$sort`?
4. What is the default RAM limit for an in-memory blocking `$sort` stage?
5. What option allows large aggregation sorts to spill temporary files to disk?

## Quick revision
- Pipeline stages run in strict array order: put `$sort` **before** `$skip` and `$limit` for Top-N and pagination.
- Include `_id` as a tie-breaker in `$sort` for deterministic pages.
- Use `{ allowDiskUse: true }` (or an index-backed leading `$sort`) for large sorts exceeding 100 MB.
