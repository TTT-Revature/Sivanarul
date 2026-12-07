# 26. Common Schema Anti-Patterns

## Learning objectives
- Identify common MongoDB schema mistakes before they cause production slowdowns.
- Understand **why** each anti-pattern hurts performance, storage, or scalability.
- Refactor anti-patterns into clean MongoDB designs.

---

## Anti-Pattern 1: Unbounded Arrays
Pushing unlimited elements into an array inside one document (comments on a viral post, server logs, follower lists, all orders of a loyal customer).

```javascript
// ❌ Anti-pattern: comments array grows forever
{
  _id: "POST-1",
  title: "Launch Announcement",
  comments: [ /* 50,000+ comment objects... */ ]
}
```

**Why it hurts:**
- Eventually hits the **16 MB BSON document limit** and rejects new writes.
- Every `$push` rewrites and moves larger documents on disk and updates multikey indexes repeatedly.

**✅ Fix:** Store children in a separate collection with `parentId` (**One-to-Squillions**) or use the **Subset / Bucket** pattern.

```javascript
// ✅ Better: comments collection with indexed postId
{ _id: ObjectId("..."), postId: "POST-1", user: "Arun", text: "Congrats!", createdAt: new Date() }
```

---

## Anti-Pattern 2: Unnecessary Normalized Collections (SQL Thinking)
Breaking every sub-entity into its own separate collection even when data is always read together and small (`users`, `user_addresses`, `user_phones`, `user_preferences`).

```javascript
// ❌ Anti-pattern: 4 collections for 1 user profile
// Requires multiple queries or 3 $lookup stages just to render a profile page!
```

**Why it hurts:** Wastes latency and complexity on joins (`$lookup`) when MongoDB is built to hold related structured data together.

**✅ Fix:** Embed 1:1 and 1:Few sub-objects directly inside the parent document.

---

## Anti-Pattern 3: Bloated Documents (Keeping Cold Heavy Data with Hot Fields)
Storing massive text fields, audit trails, or base64-encoded files inside frequently queried catalog documents.

```javascript
// ❌ Anti-pattern: catalog listing loads megabytes of raw HTML/PDF data
{
  _id: "T01",
  title: "Python Programming",
  price: 450,
  fullBookPreviewBase64: "JVBERi0xLjQKJcOkw7zDtsOf..." // 8 MB!
}
```

**Why it hurts:**
- Wastes WiredTiger RAM cache because huge cold documents push active working-set records out of memory.
- Slows network transfers when projections are forgotten.

**✅ Fix:** Move large binary files to object storage (S3) or **GridFS**, and split rarely accessed heavy metadata into a separate `book_contents` collection (**Subset / Separation pattern**).

---

## Anti-Pattern 4: Dynamic Keys (Attribute Names as Data)
Using dates, product sizes, or user IDs as field keys instead of field values:

```javascript
// ❌ Anti-pattern: field names change on every date or metric
{
  _id: "T01",
  salesByDate: {
    "2026-12-01": 14,
    "2026-12-02": 22,
    "2026-12-03": 9
  }
}
```

**Why it hurts:**
- Impossible to create one standard index across unknown dynamic date keys.
- Difficult to query ranges (e.g., "all sales in December").

**✅ Fix:** Use structured objects or the **Attribute / Bucket pattern**:

```javascript
// ✅ Better: consistent, indexable keys
{
  bookId: "T01",
  date: ISODate("2026-12-01T00:00:00Z"),
  unitsSold: 14
}
```

---

## Anti-Pattern 5: Indexing Mistakes (Zero Indexes OR Over-Indexing)
- **Zero indexes:** Every query forces a full `COLLSCAN` (slow as data grows).
- **Too many indexes:** Creating an index on every single field slows down every `insert`, `update`, and `delete` because MongoDB must update every index tree, and burns RAM.

**✅ Fix:** Index only fields actually used by frequent queries and sorts (following the **ESR rule**: Equality, Sort, Range), and monitor unused indexes.

---

## Anti-Pattern 6: Unanchored Case-Insensitive Regex Queries
Running `{ email: { $regex: "^arun", $options: "i" } }` on millions of documents instead of exact indexed lookups.

**Why it hurts:** Case-insensitive regex generally cannot seek directly to a single B-Tree prefix range and scans far more index entries.

**✅ Fix:** Store a normalized lowercase field (e.g., `emailLower: "arun@example.com"`), create a standard index on it, or configure a **case-insensitive collation index**.

---

## Anti-Pattern 7: Massive Number of Collections
Creating thousands of nearly identical collections (e.g., `orders_user_1`, `orders_user_2`, ..., `orders_user_50000`).

**Why it hurts:** Each collection opens file descriptors, metadata structures, and indexes — hurting memory, backups, and cluster stability.

**✅ Fix:** Use **one** `orders` collection with an indexed `userId` field.

---

## Quick Checklist to Spot Anti-Patterns

| Symptom | Likely Anti-Pattern | Recommended Fix |
|---|---|---|
| Documents nearing 16 MB | Unbounded arrays / bloated binaries | Parent referencing, Subset, or Bucket pattern |
| Every page needs 4 `$lookup` joins | Over-splitting like SQL | Embed 1:1 and 1:Few fields |
| Can't index or query across dates/specs | Dynamic keys (`"2026-12-01": ...`) | Attribute pattern (`{ k, v }`) or structured docs |
| Slow writes & huge index RAM | Over-indexing every field | Keep only indexes matching actual query patterns |
| Thousands of collections in `show collections` | One collection per tenant/user | Merge into one collection with indexed `tenantId` |

## Practical exercise
Refactor each flawed document below into a clean MongoDB design:
1. `{ _id: "U1", name: "Arun", loginTimestamps: [ /* 200,000 dates */ ] }`
2. `{ _id: "ITEM1", pricesByCurrency: { "USD": 10, "INR": 840, "EUR": 9.2 } }` (if you need to index/query across arbitrary currencies)
3. `{ _id: "B1", title: "SQL Guide", highResCoverPngBytes: "<6 MB binary>" }`
4. Separate collections named `logs_2026_12_01`, `logs_2026_12_02`, ..., `logs_2026_12_31` when you could query by date.

## Knowledge check
1. Why are unbounded arrays dangerous in MongoDB?
2. Why does storing huge blobs in hot documents slow down queries that don't even project those blobs?
3. What is the problem with dynamic field names like `"2026-12-03": 15`?
4. How does over-indexing affect write throughput?
5. Why should you avoid creating a separate collection per customer or user?

## Quick revision
- Avoid **unbounded arrays**, **SQL over-splitting**, **bloated docs**, **dynamic keys**, **over-indexing**, and **collection sprawl**.
- Design around **real query patterns**, **bounded document sizes**, and **RAM working-set efficiency**.
