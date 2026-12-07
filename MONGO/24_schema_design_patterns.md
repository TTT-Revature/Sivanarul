# 24. Schema Design Patterns

## Learning objectives
- Recognize proven MongoDB schema design patterns for performance and maintainability.
- Apply patterns like **Attribute**, **Extended Reference**, **Subset**, **Computed**, **Bucket**, **Polymorphic**, and **Schema Versioning**.
- Identify which pattern solves a specific bottleneck.

## Why use schema design patterns?
MongoDB schemas are flexible, so good design means tailoring document structure to **query patterns**, **RAM efficiency**, and **document size limits**. Below are the 7 core patterns used in production MongoDB systems.

---

## 1. Attribute Pattern
**Problem:** Documents have many different optional attributes (e.g., clothes have `size` and `color`; books have `isbn` and `pages`; laptops have `ram` and `cpu`). Creating a separate index for every possible field explodes index count.

**Solution:** Store variable attributes as an array of `{ k, v }` (key-value) objects and create **one** compound index on `{ "specs.k": 1, "specs.v": 1 }`:

```javascript
{
  _id: "PROD-101",
  name: "Running Shoes",
  specs: [
    { k: "color", v: "Black" },
    { k: "size", v: 42 },
    { k: "brand", v: "Stride" }
  ]
}

// Single index covers searches on any attribute
db.products.createIndex({ "specs.k": 1, "specs.v": 1 })
db.products.find({ specs: { $elemMatch: { k: "size", v: 42 } } })
```

---

## 2. Extended Reference Pattern
**Problem:** Joining two collections via `$lookup` on every read (for example, showing customer name on every order row) slows down read-heavy APIs.

**Solution:** Reference the full record by `_id`, and copy **only the few frequently read fields** directly into the referencing document:

```javascript
// orders collection
{
  _id: 4001,
  customer: {
    _id: ObjectId("6750a1b2c3d4e5f607080901"),
    name: "Arun",
    phone: "9876543210"
  },
  grandTotal: 570
}
```

- Copy only fields that rarely change (`name`) — leave fast-changing fields (`accountBalance`) in the source collection.

---

## 3. Subset Pattern
**Problem:** A document includes a large list (like 5,000 product reviews or 200 image URLs), bloating the working set in RAM even though the UI only displays the latest 5 on page load.

**Solution:** Keep only the **most recent/relevant subset** in the main document, and move the full history to a separate collection:

```javascript
// books collection (fast to load, small in RAM)
{
  _id: "T01",
  title: "Python Programming",
  latestReviews: [
    { user: "Arun", rating: 5, comment: "Clear examples" },
    { user: "Priya", rating: 4, comment: "Helpful" }
  ]
}

// all_reviews collection (stores all 5,000 reviews for "View all reviews")
{ bookId: "T01", user: "Kavin", rating: 2, comment: "Needs more exercises" }
```

---

## 4. Computed Pattern
**Problem:** Thousands of users load a page that needs a sum, average, or count (such as total views, total copies sold, or average rating). Running `$group` aggregations on every page view wastes CPU.

**Solution:** Store the pre-computed result in the document and update it incrementally with `$inc` or periodically in a background job:

```javascript
{
  _id: "T01",
  title: "Python Programming",
  totalSold: 1480,
  reviewCount: 320,
  averageRating: 4.6
}

// Increment cheaply when a sale happens
db.books.updateOne({ _id: "T01" }, { $inc: { totalSold: 1 } })
```

---

## 5. Bucket Pattern
**Problem:** IoT sensors, analytics trackers, or logs insert millions of tiny documents per hour, creating huge indexes and slowing range scans.

**Solution:** Group readings into fixed-size or time-window "buckets" (for instance, one document per sensor per hour):

```javascript
{
  sensorId: "TEMP-01",
  bucketStart: ISODate("2026-12-03T10:00:00Z"),
  count: 3,
  readings: [
    { ts: ISODate("2026-12-03T10:01:00Z"), value: 24.5 },
    { ts: ISODate("2026-12-03T10:02:00Z"), value: 24.7 },
    { ts: ISODate("2026-12-03T10:03:00Z"), value: 24.6 }
  ]
}
```

This shrinks index size dramatically and pre-aggregates data cleanly per time window.

---

## 6. Polymorphic Pattern
**Problem:** Similar entities share 80% of their fields (like `PhysicalBook`, `EBook`, and `Audiobook`) and are displayed in the same search/catalog view.

**Solution:** Store them together in **one** collection using a `format` / `type` discriminator field for the variant-specific fields:

```javascript
// Both stored in catalog collection
{ _id: "B1", type: "physical", title: "Python Guide", price: 450, weightGrams: 520 }
{ _id: "B2", type: "ebook", title: "MongoDB Guide", price: 299, fileSizeMB: 12, format: "PDF" }
```

---

## 7. Schema Versioning Pattern
**Problem:** Application requirements evolve, and you need to add/rename fields without taking the database offline to migrate millions of documents at once.

**Solution:** Include a `schemaVersion` field so your application code can read both old and new document shapes seamlessly while lazily upgrading documents on write:

```javascript
// v1 document
{ _id: 1, schemaVersion: 1, name: "Arun Kumar" }

// v2 document
{ _id: 2, schemaVersion: 2, firstName: "Priya", lastName: "Nair" }
```

---

## Pattern Quick-Reference Table

| Pattern | Problem Solved | Main Trade-off |
|---|---|---|
| **Attribute** | Unpredictable / sparse dynamic fields | Slightly more complex `$elemMatch` queries |
| **Extended Reference** | Eliminates `$lookup` on hot reads | Must sync copied fields if they ever change |
| **Subset** | Prevents document bloat & RAM pressure | "View all" still queries secondary collection |
| **Computed** | Avoids expensive real-time aggregations | Must maintain totals on write or schedule |
| **Bucket** | Reduces document & index explosion on streams | Slightly more complex array push/rollover logic |
| **Polymorphic** | Queries diverse subtypes in one collection | Application code handles variant fields |
| **Schema Versioning** | Zero-downtime schema evolution | Code temporarily supports 2+ versions |

## Practical exercise
Pick the best pattern for each scenario and sketch one document:
1. A store selling electronics, clothing, and furniture where each category has completely different filter specs.
2. A bookstore showing total copies sold and average star rating on every search card.
3. A weather station recording temperature every 5 seconds.
4. A product page showing only the 3 most recent reviews while keeping 10,000 older reviews available via "Load more".

## Knowledge check
1. How does the Attribute pattern reduce the number of indexes needed?
2. Which fields are safest to duplicate in the Extended Reference pattern?
3. How does the Subset pattern protect RAM usage?
4. Why does the Bucket pattern help time-series workloads?
5. What problem does `schemaVersion` solve during deployments?

## Quick revision
- **Attribute:** `{ k, v }` array + 1 compound index for dynamic specs.
- **Extended Reference:** Duplicate a few stable display fields to skip `$lookup`.
- **Subset:** Keep hot recent items in main doc, archive rest elsewhere.
- **Computed:** Pre-calculate sums/counts/averages.
- **Bucket:** Group stream events into bounded time/count documents.
- **Polymorphic:** Mix related subtypes in one collection with a `type` field.
- **Schema Versioning:** Tag documents with `schemaVersion` for smooth upgrades.
