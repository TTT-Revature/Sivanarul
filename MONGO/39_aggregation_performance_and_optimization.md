# 39. Aggregation Performance and Optimization

## Learning objectives
- Optimize aggregation pipelines so they use indexes and minimize RAM/CPU usage.
- Know what MongoDB's query optimizer rewrites automatically vs what you must design.
- Diagnose slow pipelines using `.explain("executionStats")` and understand `allowDiskUse`.

---

## 1. Place `$match` and `$sort` at the Beginning
Only stages at the **very start** of a pipeline (before any `$group`, `$unwind`, or computed `$project`) can use collection B-Tree indexes (`IXSCAN`).

```javascript
// ❌ Bad: Groups ALL 10 million orders first, then filters 1 year!
db.orders.aggregate([
  { $group: { _id: "$customerId", total: { $sum: "$grandTotal" } } },
  { $match: { orderYear: 2026 } } // Also impossible if orderYear was dropped by $group!
])

// ✅ Good: Uses index on { status: 1, orderDate: -1 } immediately
db.orders.aggregate([
  { $match: { status: "COMPLETED", orderDate: { $gte: ISODate("2026-01-01") } } },
  { $group: { _id: "$customerId", total: { $sum: "$grandTotal" } } }
])
```

And follow the **ESR rule** (`Equality → Sort → Range`) for leading `$match` + `$sort` stages just like in regular `find()` queries!

---

## 2. Drop Unneeded Fields Early (`$project` / `$unset`)
Before heavy stages (`$sort`, `$group`, `$unwind`, `$facet`), discard large arrays or long description text you don't need downstream:

```javascript
db.books.aggregate([
  { $match: { category: "Programming" } },
  { $project: { title: 1, price: 1, stock: 1 } }, // Cuts memory footprint drastically!
  { $sort: { price: -1 } }
])
```

---

## 3. Filter Before `$unwind` and `$lookup`
Both `$unwind` (multiplying rows by array size) and `$lookup` (joining another collection) amplify work if fed unfiltered documents:

```javascript
// ✅ Good: $match shrinks document count BEFORE $unwind and $lookup
db.orders.aggregate([
  { $match: { status: "COMPLETED", customerId: 101 } },
  { $unwind: "$items" },
  {
    $lookup: {
      from: "books",
      localField: "items.code",
      foreignField: "_id",
      as: "bookInfo"
    }
  }
])
```

And inside `$lookup`:
- Always **index `foreignField`** in the `from` collection.
- Use `pipeline` inside `$lookup` with `$match` and `$project` when only a subset of fields/rows is needed.

---

## 4. Automatic Pipeline Optimizations by MongoDB
MongoDB's aggregation planner automatically rewrites certain stage combinations under the hood:

1. **`$sort` + `$limit` Coalescing:** Uses a bounded Top-N heap in RAM instead of sorting all documents.
2. **`$match` Pushdown:** If a `$match` appears right after `$project` or `$addFields` on an unmodified field, MongoDB pushes the filter *before* the projection so an index can be used.
3. **`$match` + `$match` Merging:** Combines consecutive `$match` stages into one `$and` filter.
4. **Projection Pushdown (Early Dependency Filtering):** Scans only fields referenced anywhere in the pipeline, allowing **covered queries** if all needed fields live in an index!

*(Note: Once `$group`, `$unwind`, or `$facet` runs, MongoDB generally cannot push `$match` or `$sort` indexes back across that boundary automatically — put them upfront yourself!)*

---

## 5. Inspecting Pipelines with `explain("executionStats")`
Always verify index usage and stage costs:

```javascript
db.books.explain("executionStats").aggregate([
  { $match: { category: "Programming" } },
  { $sort: { price: -1 } },
  { $limit: 5 }
])
```

Check `stages[0].$cursor.executionStats` in the output:
- Look for `IXSCAN` (not `COLLSCAN`) on large collections.
- Verify `totalDocsExamined` is close to `nReturned`.
- Look for `SORT` stages — can an ESR index eliminate the in-memory sort?

---

## 6. Handling the 100 MB Stage Memory Limit
Individual blocking stages (`$group`, `$sort`, `$bucket`, `$setWindowFields`) are limited to **100 MB of RAM** per stage by default.

Options when processing huge datasets:
1. **Use an index** for leading `$sort` (index scans do NOT count toward the 100 MB sort buffer!).
2. **Filter aggressively with `$match`** and shrink documents with `$project` before `$group`.
3. **Pass `{ allowDiskUse: true }`** so MongoDB spills temporary sort/group buffers to disk when needed:

```javascript
db.orders.aggregate(
  [
    { $group: { _id: "$customerId", total: { $sum: "$grandTotal" } } },
    { $sort: { total: -1 } }
  ],
  { allowDiskUse: true }
)
```

---

## 7. Pre-Compute Heavy Reports (`$merge` / Computed Pattern)
If a dashboard runs an expensive multi-million-document aggregation every 2 seconds:
- Run the pipeline periodically in the background and write results into a summary collection with **`$merge`**, OR
- Update counters incrementally via the **Computed pattern** (`$inc`).

---

## Optimization Summary Checklist

| Rule | Why It Works |
|---|---|
| Put `$match` + `$sort` first | Enables index scans (`IXSCAN`) & index-backed sorting |
| Shrink docs early with `$project` | Reduces RAM per document across `$sort`/`$group` |
| `$match` before `$unwind` & `$lookup` | Prevents exploding or joining irrelevant docs |
| Index `foreignField` in `$lookup` | Prevents `COLLSCAN` per left-hand document |
| Pair `$sort` with `$limit` | Enables Top-N memory coalescing |
| Check `.explain("executionStats")` | Proves index usage instead of guessing |
| Pre-aggregate with `$merge` | Turns slow real-time scans into instant reads |

## Common mistakes
- Putting `$unwind` or `$group` before `$match`, forcing MongoDB to read the entire collection.
- Joining huge collections with `$lookup` while `foreignField` has no index.
- Ignoring `.explain()` because test data only has 10–20 documents.
- Relying on `allowDiskUse: true` as a substitute for missing indexes (disk spills work, but indexes are 10x–100x faster).

## Practical exercise
1. Run `db.books.explain("executionStats").aggregate([{ $match: { category: "Programming" } }, { $sort: { price: -1 } }])` before and after creating `{ category: 1, price: -1 }`. Compare `COLLSCAN` vs `IXSCAN` and check if `SORT` disappears.
2. Take a pipeline that runs `[$unwind: "$tags", $match: { category: "Programming" }, $group: ...]` and refactor it to filter on `category` *before* `$unwind`.
3. Benchmark a `$lookup` query with `.explain("executionStats")` before and after indexing `foreignField`.

## Knowledge check
1. Why can't a `$match` placed *after* `$group` normally use a collection index?
2. What does `$sort` + `$limit` coalescing optimize?
3. What happens if a `$group` stage exceeds 100 MB of RAM without `allowDiskUse: true`?
4. How do you check whether an aggregation pipeline used `IXSCAN` or `COLLSCAN`?
5. When should you switch from running an aggregation on every user request to `$merge` or the Computed pattern?

## Quick revision
- Put `$match` + index-backed `$sort` at the very start of every pipeline.
- Filter and project early before `$unwind`, `$lookup`, `$group`, and `$facet`.
- Verify with `explain("executionStats")` and index every `$lookup` `foreignField`.
