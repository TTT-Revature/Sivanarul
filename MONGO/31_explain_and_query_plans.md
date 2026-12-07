# 31. `explain()` and Query Plans

## Learning objectives
- Inspect how MongoDB executes a query using `.explain()`.
- Understand the three verbosity levels (`queryPlanner`, `executionStats`, `allPlansExecution`).
- Read execution stages (`COLLSCAN`, `IXSCAN`, `FETCH`, `SORT`, `PROJECTION_COVERED`) and scan metrics.

## Why use `explain()`?
A query that returns 3 documents in 1 millisecond on 10 rows might scan 10 million rows in production unless it uses the right index. `.explain()` shows you **exactly** what MongoDB's query planner chose and how much work it actually did.

```javascript
db.books.find({ category: "Programming" }).explain("executionStats")
```

---

## 1. The Three Verbosity Modes

| Mode | Executes Query? | What It Shows |
|---|---|---|
| `"queryPlanner"` *(default)* | No | Winning plan + rejected candidate plans |
| `"executionStats"` | Yes (winning plan) | Timing, keys examined, docs examined, rows returned |
| `"allPlansExecution"` | Yes (trials all candidate plans) | Execution stats for winning AND rejected plans |

**Daily tuning rule:** Start with `"executionStats"` whenever debugging slow queries.

---

## 2. Key Execution Stages to Recognize

Reading the `winningPlan` / `executionStages` tree from bottom (inner `inputStage`) up to top:

```mermaid
flowchart BT
    IX["IXSCAN: Reads matching keys from index"] --> FET["FETCH: Loads full documents from collection"]
    FET --> SRT["SORT: In-memory sort if index didn't sort"]
```

### Healthy vs Warning Stages
- **`COLLSCAN`** ❌ Full collection scan — reads every document in the collection. Fine on tiny lookup tables; dangerous on large collections.
- **`IXSCAN`** ✅ Index scan — navigates the B-Tree index directly.
- **`FETCH`** ℹ️ Retrieves full documents matching the index pointers.
- **`PROJECTION_COVERED`** ⚡ Best possible! No `FETCH` stage needed (`totalDocsExamined: 0`) — query answered 100% from index memory.
- **`SORT`** ❌ Blocking in-memory sort. Watch out: MongoDB caps in-memory sorts at **100 MB** (unless `allowDiskUse(true)` is set or an index provides the sort order!).
- **`SORT_MERGE` / `IXSCAN` sort** ✅ Index already returned records in sorted order, eliminating the `SORT` stage.

---

## 3. Reading `executionStats` Metrics

Look at these four critical numbers inside `explain("executionStats").executionStats`:

```javascript
{
  "executionSuccess": true,
  "nReturned": 3,
  "executionTimeMillis": 1,
  "totalKeysExamined": 3,
  "totalDocsExamined": 3
}
```

### What the numbers tell you
- **`nReturned`**: Documents returned to the client (`3`).
- **`totalKeysExamined`**: Index entries inspected (`3`).
- **`totalDocsExamined`**: Collection documents read from disk/cache (`3`).
- **`executionTimeMillis`**: Total query time in milliseconds.

### Evaluating query efficiency
1. **Ideal indexed query:** `nReturned == totalKeysExamined == totalDocsExamined` (examined only the exact documents returned).
2. **Covered query:** `totalDocsExamined == 0` and `totalKeysExamined == nReturned` (zero document reads!).
3. **Poor index selectivity / missing index:** `nReturned: 5`, `totalDocsExamined: 100000` (scanned 100k docs to return 5 — missing or wrong index!).

---

## 4. Concrete Before-and-After Example

### Before indexing `price`
```javascript
db.books.find({ price: { $gt: 500 } }).explain("executionStats")
```
You will see:
- `stage: "COLLSCAN"`
- `totalKeysExamined: 0`
- `totalDocsExamined: 11` (all documents in the collection scanned!)

### After `db.books.createIndex({ price: 1 })`
```javascript
db.books.find({ price: { $gt: 500 } }).explain("executionStats")
```
Now you will see:
- `inputStage.stage: "IXSCAN"` -> `stage: "FETCH"`
- `totalKeysExamined` equals matching keys only
- `totalDocsExamined` equals matching docs only!

### Testing a Covered Query (`totalDocsExamined: 0`)
```javascript
db.books.find(
  { price: { $gt: 500 } },
  { _id: 0, price: 1 }    // _id MUST be excluded since _id is not in { price: 1 }!
).explain("executionStats")
```
Now `totalDocsExamined` drops to **`0`** (`PROJECTION_COVERED`)!

---

## 5. Using `explain()` with Aggregations
You can explain an aggregation pipeline too:

```javascript
db.books.explain("executionStats").aggregate([
  { $match: { category: "Programming" } },
  { $sort: { price: -1 } }
])
```

## 6. How MongoDB's Plan Cache Works
When multiple indexes could answer a query:
1. MongoDB runs a quick trial race across candidate plans (`allPlansExecution`).
2. The winner (fewest work units / highest productivity) is saved in the **plan cache** for that query shape.
3. Subsequent queries reuse the cached winning plan until indexes change or significant writes trigger re-evaluation.

## Common mistakes
- Running `.explain()` without `"executionStats"` and wondering why `executionTimeMillis` and `totalDocsExamined` aren't shown.
- Checking only `executionTimeMillis` on tiny dev data (0 ms `COLLSCAN` on 10 docs hides a disaster on 10 million docs — always check `COLLSCAN` and the ratio of `totalDocsExamined` to `nReturned`!).
- Forgetting `_id: 0` when testing a covered query.

## Practical exercise
1. Run `.explain("executionStats")` on `db.books.find({ stock: { $gt: 5 } })` without an index on `stock` and note `stage` and `totalDocsExamined`.
2. Create an index `{ stock: 1 }` and re-run `.explain("executionStats")`. Compare `totalKeysExamined` and `totalDocsExamined`.
3. Project `{ _id: 0, stock: 1 }` on that query and verify `totalDocsExamined: 0`.
4. Run `db.books.find({ category: "Programming" }).sort({ price: -1 }).explain("executionStats")` with and without an index `{ category: 1, price: -1 }` and observe whether a `SORT` stage appears.

## Knowledge check
1. Which `.explain()` mode reports actual `totalKeysExamined` and `totalDocsExamined`?
2. What is the difference between `COLLSCAN` and `IXSCAN`?
3. Why is a `SORT` stage risky on large datasets?
4. What does `totalDocsExamined: 0` indicate?
5. Why shouldn't you trust `executionTimeMillis: 0` on a 10-document test collection as proof a query is tuned?

## Quick revision
- Always inspect slow queries with `.explain("executionStats")`.
- Aim for `IXSCAN`, avoid `COLLSCAN` and in-memory `SORT` on large datasets.
- Watch the ratio between `nReturned`, `totalKeysExamined`, and `totalDocsExamined`.
