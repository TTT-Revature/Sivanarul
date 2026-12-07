# 22. One-to-One and One-to-Many Relationships

## Learning objectives
- Model **one-to-one (1:1)** relationships using embedding or referencing.
- Model **one-to-many (1:N)** relationships across three cardinality scales: **one-to-few**, **one-to-many**, and **one-to-squillions**.
- Choose whether references live on the parent or child side.

## 1. One-to-One (1:1) Relationships
In a 1:1 relationship, one entity relates to at most one other entity (for example: a `user` and their `profile`, or a `citizen` and their `passport`).

### Pattern A: Embedding (Default choice for 1:1)
Keep both together in a single document:

```javascript
// users collection
{
  _id: 101,
  username: "arun_k",
  email: "arun@example.com",
  profile: {
    fullName: "Arun Kumar",
    bio: "Backend engineer",
    city: "Chennai"
  }
}
```

**Why embed 1:1?** You fetch user and profile in one query with zero joins.

### Pattern B: Referencing (When separating 1:1 makes sense)
Split into two collections only when:
- One part contains huge blobs or infrequently needed details.
- Security rules restrict access to sensitive fields (such as KYC/government IDs).

```javascript
// users collection
{ _id: 101, username: "arun_k", email: "arun@example.com" }

// user_secrets collection (unique index on userId enforces 1:1)
{
  _id: ObjectId("6750b1111111111111111111"),
  userId: 101,
  passportNumber: "Z9988776",
  verified: true
}
```

To enforce strict 1:1 uniqueness on the reference, create a unique index:

```javascript
db.user_secrets.createIndex({ userId: 1 }, { unique: true })
```

---

## 2. One-to-Many (1:N) Relationships
In MongoDB, **1:N** is not one single design — it depends heavily on *how big "many" can grow*:

```mermaid
flowchart TD
    OneN["One-to-Many Cardinality"] --> Few["1-to-Few (2 to ~20): Embed array in parent"]
    OneN --> Many["1-to-Many (~20 to ~1000): Child IDs in parent"]
    OneN --> Huge["1-to-Squillions (1000s+): Parent ID in child"]
```

### A. One-to-Few — Embed inside the parent
When each parent owns only a small, bounded number of child items (addresses for a customer, line items in a cart):

```javascript
// customers collection
{
  _id: 1,
  name: "Priya",
  addresses: [
    { label: "Home", city: "Chennai", pincode: "600001" },
    { label: "Work", city: "Bengaluru", pincode: "560001" }
  ]
}
```

- **Query:** `db.customers.findOne({ _id: 1 })` returns customer + addresses together.
- **Limit:** Safe only when the array cannot grow indefinitely.

### B. One-to-Many — Array of child references in parent
When a parent references dozens or hundreds of reusable child items (for example, a `kit` or `product` composed of shared `parts`):

```javascript
// parts collection
{ _id: ObjectId("6750c1000000000000000001"), partNo: "P10", name: "SSD 1TB", cost: 4500 }
{ _id: ObjectId("6750c1000000000000000002"), partNo: "P20", name: "RAM 16GB", cost: 3200 }

// products collection
{
  _id: "LAP-01",
  name: "Developer Laptop",
  partIds: [
    ObjectId("6750c1000000000000000001"),
    ObjectId("6750c1000000000000000002")
  ]
}
```

Fetch a product and its parts:

```javascript
const laptop = db.products.findOne({ _id: "LAP-01" })
db.parts.find({ _id: { $in: laptop.partIds } })
```

Or with `$lookup`:

```javascript
db.products.aggregate([
  { $match: { _id: "LAP-01" } },
  {
    $lookup: {
      from: "parts",
      localField: "partIds",
      foreignField: "_id",
      as: "partDetails"
    }
  }
])
```

### C. One-to-Squillions — Parent reference inside each child
When one parent can accumulate **thousands or millions** of children (for example, a server host generating millions of log lines, or a popular book receiving thousands of orders/reviews):

Do **NOT** put an array of millions of IDs inside the parent! Instead, store the **parent's `_id` inside every child document**:

```javascript
// hosts collection (stays tiny and fixed-size)
{ _id: ObjectId("6750d1000000000000000001"), name: "web-prod-01", ip: "10.0.1.12" }

// logs collection (can grow to millions of documents safely)
{
  _id: ObjectId("6750d2000000000000000001"),
  hostId: ObjectId("6750d1000000000000000001"),
  level: "ERROR",
  message: "Connection timeout",
  createdAt: ISODate("2026-12-03T09:15:00Z")
}
```

Query recent errors for a host (create an index on `{ hostId: 1, createdAt: -1 }`):

```javascript
db.logs.find({ hostId: ObjectId("6750d1000000000000000001") })
  .sort({ createdAt: -1 })
  .limit(20)
```

---

## 3. Summary Decision Matrix

| Relationship Scale | Strategy | Reference Direction |
|---|---|---|
| **1:1 (standard)** | Embed object | Embedded inside parent |
| **1:1 (huge/restricted)** | Separate collection + unique index | Child stores unique `parentId` |
| **1:Few (~1–20)** | Embed array | Embedded array inside parent |
| **1:Many (bounded, shared)** | Array of child `_id`s | Parent stores `childIds: [...]` |
| **1:Squillions (unbounded)** | Separate child collection | Child stores `parentId` |

## Common mistakes
- Putting a `logIds: [...]` array inside the `hosts` document (causes unbounded array growth and breaks at 16 MB).
- Splitting simple 1:1 fields (like `user` and `profile`) into two collections unnecessarily.
- Forgetting to index the `parentId` field in the child collection when using parent referencing.

## Practical exercise
1. Create a `customers` document with 2 embedded `addresses` (`Home` and `Office`) in `mongosh`.
2. Create a `books` document and insert 3 `reviews` into a separate `reviews` collection that store `bookId`.
3. Query all reviews for that book sorted by newest first and limit to 2.
4. Explain why `reviews` uses `bookId` inside each review rather than keeping all review IDs inside `books` if a book could receive 100,000 reviews.

## Knowledge check
1. What is the preferred default way to model a 1:1 relationship in MongoDB?
2. How can you enforce 1:1 uniqueness when referencing across two collections?
3. When should you switch from embedding a 1:N array to parent referencing?
4. In `One-to-Squillions`, which document holds the reference ID?
5. Why should `parentId` in the child collection be indexed?

## Quick revision
- **1:1:** Embed by default; reference with a unique index only for large/restricted data.
- **1:Few:** Embed an array in the parent.
- **1:Many (bounded & shared):** Store an array of child IDs on the parent.
- **1:Squillions (unbounded):** Store `parentId` on each child document.
