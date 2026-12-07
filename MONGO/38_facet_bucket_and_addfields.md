# 38. `$facet`, `$bucket` and `$addFields`

## Learning objectives
- Add or update computed fields without dropping existing fields using `$addFields`.
- Group numeric/date values into ranges (histograms) with `$bucket` and `$bucketAuto`.
- Run multiple aggregation sub-pipelines in a single query using `$facet`.

---

## 1. `$addFields` (and `$set`) — Extending Documents
Unlike `$project` (which removes any field you omit), `$addFields` **keeps every existing field** and simply adds new fields or overwrites existing ones:

```javascript
db.books.aggregate([
  {
    $addFields: {
      inventoryValue: { $multiply: ["$price", "$stock"] },
      discountedPrice: { $round: [{ $multiply: ["$price", 0.90] }, 2] }
    }
  }
])
```

*(Note: `$set` is an exact alias for `$addFields` introduced in MongoDB 4.2, and `$unset` removes fields cleanly inside pipelines.)*

### `$project` vs `$addFields`

| Feature | `$project` | `$addFields` / `$set` |
|---|---|---|
| Keeps unmentioned fields? | No (when using inclusion `1`) | **Yes** (always keeps all existing fields) |
| Can exclude fields? | Yes (`{ reviews: 0 }`) | No (use `$unset` or `$project`) |
| Best for | Final output shaping | Intermediate calculations |

---

## 2. `$bucket` & `$bucketAuto` — Grouping into Ranges

### `$bucket` (Manual Boundaries)
Categorizes documents into defined numeric or date ranges — ideal for price filters, age brackets, and histograms:

```javascript
db.books.aggregate([
  {
    $bucket: {
      groupBy: "$price",                   // Expression to bucket on
      boundaries: [0, 300, 500, 700],      // Lower-inclusive, upper-exclusive: [0,300), [300,500), [500,700)
      default: "700+",                     // Catches anything >= 700 or missing/non-numeric
      output: {
        count: { $sum: 1 },
        titles: { $push: "$title" },
        avgStock: { $avg: "$stock" }
      }
    }
  }
])
```

**Important rule:** Boundaries must be sorted in ascending order (`[0, 300, 500, 700]`), and each bucket covers `[lower, upper)` (inclusive of lower bound, exclusive of upper bound).

### `$bucketAuto` (Automatic Boundaries)
Let MongoDB automatically pick `buckets` ranges that distribute documents roughly evenly:

```javascript
db.books.aggregate([
  {
    $bucketAuto: {
      groupBy: "$price",
      buckets: 3,
      output: {
        count: { $sum: 1 },
        titles: { $push: "$title" }
      }
    }
  }
])
```

---

## 3. `$facet` — Parallel Sub-Pipelines in One Query
`$facet` lets you run **multiple independent pipelines on the exact same set of incoming documents** inside a single database round-trip.

### Real-world use case: Storefront search + filters + pagination
On an e-commerce page, you typically need **three** things simultaneously:
1. Total matching item count (for "Page 1 of 4")
2. Current page items (`$sort` + `$skip` + `$limit`)
3. Sidebar filter counts (books per category & price ranges)

```javascript
db.books.aggregate([
  // Pre-filter runs ONCE using indexes before $facet splits
  { $match: { stock: { $gt: 0 } } },

  {
    $facet: {
      metadata: [
        { $count: "totalMatches" }
      ],
      paginatedBooks: [
        { $sort: { price: 1, _id: 1 } },
        { $skip: 0 },
        { $limit: 3 },
        { $project: { _id: 0, title: 1, category: 1, price: 1 } }
      ],
      categoryBreakdown: [
        { $group: { _id: "$category", count: { $sum: 1 } } },
        { $sort: { count: -1 } }
      ],
      priceRanges: [
        {
          $bucket: {
            groupBy: "$price",
            boundaries: [0, 300, 500, 800],
            default: "800+",
            output: { count: { $sum: 1 } }
          }
        }
      ]
    }
  }
])
```

### Key `$facet` limitations to know
1. **16 MB output limit:** `$facet` combines *all* sub-pipeline results into a single BSON document, so keep `paginatedBooks` bounded with `$limit`!
2. **Indexes only apply BEFORE `$facet`:** Stages inside individual `$facet` branches cannot directly use collection indexes — always place `$match` before `$facet`.
3. Disallowed inside `$facet`: `$out`, `$merge`, `$geoNear`, `$indexStats`, and nested `$facet`.

## Common mistakes
- Confusing `$addFields` and `$project` (using `$project` mid-pipeline and accidentally dropping fields needed later).
- Writing unsorted boundaries in `$bucket` or omitting `default` when out-of-range values exist (throws an error if a document falls outside `boundaries` without `default`).
- Putting `$facet` before `$match` or forgetting `$limit` inside a `data` facet (risking the 16 MB limit).

## Practical exercise
1. Use `$addFields` to compute `inventoryValue` (`price * stock`) while keeping all original fields.
2. Run `$bucket` on `books.price` with boundaries `[0, 300, 500, 700]` and `default: "Premium"`.
3. Run a `$facet` pipeline returning `totalCount`, `top3Expensive`, and `byCategory` in a single query.

## Knowledge check
1. How does `$addFields` differ from `$project`?
2. Is `boundaries: [0, 300, 500]` inclusive or exclusive at `300` for the first bucket `[0, 300)`?
3. What happens in `$bucket` if a document has `price: 900` and no `default` is defined?
4. Why is `$facet` ideal for search pages with pagination and sidebar filter counts?
5. Why should `$match` always appear *before* `$facet` rather than inside every branch?

## Quick revision
- `$addFields` / `$set`: add/update fields without losing existing ones.
- `$bucket` / `$bucketAuto`: group continuous values into histogram ranges.
- `$facet`: execute multiple sub-pipelines in one query (keep `$match` before it and `$limit` inside it).
