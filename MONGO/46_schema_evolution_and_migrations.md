# 46. Schema Evolution and Migrations

## Learning objectives
- Evolve MongoDB schemas safely as application requirements change.
- Compare **eager batch migrations** vs **lazy (on-read/write) schema versioning**.
- Use the **Expand-and-Contract** pattern for zero-downtime deployments.

## Why schema evolution matters in MongoDB
Even though MongoDB doesn't require rigid `ALTER TABLE` locks, real applications still change over time:
- Renaming a field (`name` → `fullName` or splitting into `firstName` + `lastName`).
- Changing data types (`price: "450"` string → `price: 450.0` numeric).
- Moving embedded fields out to a separate collection when an array grows too big.
- Adding required fields like `currency: "INR"` across existing records.

If you change application code abruptly without a migration strategy, old documents crash new code — and during rolling deployments, older app servers might overwrite new fields!

---

## 1. Eager (Batch) Migration
Best for **small-to-medium collections** or simple uniform backfills where updating existing documents immediately is fast and safe.

### A. Rename a field (`$rename`)
```javascript
db.books.updateMany(
  { bookName: { $exists: true } },
  { $rename: { bookName: "title" } }
)
```

### B. Add a missing default field
```javascript
db.books.updateMany(
  { currency: { $exists: false } },
  { $set: { currency: "INR" } }
)
```

### C. Transform data types or compute fields using Aggregation Pipeline Updates
Notice the square brackets `[...]` inside `updateMany()` — this lets an update read fields from the same document (`$toDouble`, `$split`, `$concat`)!

```javascript
// Convert string prices into double and set schemaVersion: 2
db.books.updateMany(
  { price: { $type: "string" } },
  [
    {
      $set: {
        price: { $toDouble: "$price" },
        schemaVersion: 2
      }
    }
  ]
)
```

**Production tip for huge collections:** Never run one giant `updateMany({})` on 50 million documents at once — it saturates disk I/O and causes secondary replication lag. Instead, migrate in **throttled batches** (e.g., 1,000 docs at a time with short pauses).

---

## 2. Lazy Migration (Schema Versioning Pattern)
For massive collections (millions or billions of documents), updating every row upfront can take hours. **Lazy migration** upgrades documents incrementally as users access or modify them!

### How it works
1. Tag documents with `schemaVersion`:
   ```javascript
   // Old v1 document in database
   { _id: 1, schemaVersion: 1, fullName: "Arun Kumar" }

   // New v2 document shape
   { _id: 2, schemaVersion: 2, firstName: "Priya", lastName: "Nair" }
   ```
2. Your application reads **`schemaVersion`**:
   - If `schemaVersion === 1`: convert `fullName` → `firstName` + `lastName` in memory, and optionally save it back as `schemaVersion: 2`.
   - If `schemaVersion === 2`: use `firstName` + `lastName` directly.
3. All brand-new inserts write `schemaVersion: 2`.
4. Optionally run a low-priority background worker later to upgrade any rarely touched v1 documents.

---

## 3. Zero-Downtime Pattern: Expand and Contract
Suppose Server A (old code) and Server B (new code) run simultaneously during a rolling deployment, and you want to rename `name` → `title` safely:

```mermaid
flowchart LR
    E["1. EXPAND: Dual-write BOTH name and title; code reads title ?? name"] --> B["2. BACKFILL: Batch-copy name -> title on old docs"]
    B --> C["3. CONTRACT: Deploy code using title only; remove name + enforce $jsonSchema"]
```

1. **Expand:** Update application code to write **both** `name` and `title` (`dual-write`), and read `title` with fallback to `name`.
2. **Backfill:** Run a throttled batch migration copying `name` → `title` on historical docs missing `title`.
3. **Contract:** Deploy final code reading/writing only `title`, clean up old `name` fields (`$unset: { name: "" }`), and tighten `$jsonSchema` validation (`strict` + `error`).

---

## Eager vs Lazy Migration Comparison

| Factor | Eager Batch Migration | Lazy (Schema Versioning) |
|---|---|---|
| **When docs upgrade** | All existing docs upgraded right away | On-demand as read/written (+ background sweep) |
| **App code complexity** | Simple once backfill finishes | App must handle both old and new versions temporarily |
| **Database load** | High burst unless carefully throttled | Smooth, spread out over normal traffic |
| **Querying/indexing** | All docs immediately queryable with new fields | Can't cleanly index/query new field until backfill finishes! |

*(Key insight: If you need to **index or query** a newly added/renamed field immediately across all docs, you must backfill first!)*

## Common mistakes
- Forgetting `[...]` brackets around `$set` when referencing another field (`$set: { total: { $multiply: ["$price", "$stock"] } }` without `[...]` writes a literal object instead of running an expression!).
- Dropping or renaming a field in one deploy while older app containers are still reading the old field name.
- Running an unthrottled `updateMany({})` across millions of live production documents during peak traffic.
- Tightening `$jsonSchema` to `strict` before backfilling legacy documents.

## Practical exercise
1. Insert 2 legacy documents with `{ schemaVersion: 1, fullName: "Arun Kumar", price: "450" }` and `{ schemaVersion: 1, fullName: "Priya Nair", price: "520" }`.
2. Run a pipeline `updateMany` (`[...]`) that converts `price` with `$toDouble`, splits `fullName` (`$split`) into `firstName` and `lastName`, and bumps `schemaVersion` to `2`.
3. Verify the migrated documents with `find()`, then remove `fullName` with `$unset` or in the same pipeline!

## Knowledge check
1. Why are pipeline updates (`updateMany(filter, [stages])`) useful during migrations?
2. Why is running a single unthrottled `updateMany({})` on 50 million documents risky in production?
3. Explain the three phases of the **Expand-and-Contract** migration strategy.
4. When is lazy migration NOT enough on its own (requiring an eager backfill)?
5. How does `schemaVersion` help application code coexist with older documents?

## Quick revision
- Use **Eager migrations** (throttled batches + pipeline updates) when new fields must be indexed/queried everywhere right away.
- Use **Schema Versioning + Lazy migrations** for huge collections with zero downtime.
- Use **Expand → Backfill → Contract** for breaking field renames across rolling deploys.
