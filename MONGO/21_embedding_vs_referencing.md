# 21. Embedding vs Referencing

## Learning objectives
- Understand the two core ways to represent related data in MongoDB: **embedding** and **referencing**.
- Compare single-document reads against multi-collection joins (`$lookup`).
- Decide when to embed, when to reference, and when to combine both.

## The core principle in MongoDB
Unlike relational databases that split everything into normalized tables first, MongoDB schema design starts from **how your application reads and writes data**:

> **Rule of thumb:** Data that is accessed together should usually be stored together.

When two pieces of data are related (such as a `book` and its `reviews`, or an `order` and a `customer`), you have two fundamental choices:

```mermaid
flowchart TD
    Q["How are A and B related?"] --> E["Embedding: Store B inside A"]
    Q --> R["Referencing: Store B separately and link by _id"]
```

---

## 1. Embedding (Denormalized Model)
With **embedding**, related data lives inside the same document as an embedded object or an array of subdocuments.

### Example: An order with embedded items
```javascript
{
  _id: 4001,
  customerName: "Arun",
  orderDate: ISODate("2026-12-01T10:30:00Z"),
  items: [
    { code: "T01", title: "Python Programming", qty: 1, price: 450 },
    { code: "B01", title: "Ruled Notebook 200pg", qty: 2, price: 60 }
  ],
  grandTotal: 570
}
```

### Querying embedded data
You get the entire order and all its items in **one single read**:

```javascript
db.orders.findOne({ _id: 4001 })
```

### Advantages of embedding
- **Fast single-query reads:** No extra round-trips or `$lookup` joins needed.
- **Single-document atomicity:** Updating the order and adding an item in one document is atomic by default.
- **Data locality:** Related fields sit together on disk and in memory.

### Disadvantages of embedding
- **16 MB BSON limit:** A single MongoDB document cannot exceed 16 MB. Unbounded growth will eventually fail writes.
- **Duplication:** If shared master data (like a customer's email) is embedded into hundreds of orders, changing it later means updating many documents.
- **Fetching excess data:** Reading the parent also pulls the embedded data unless you apply projections.

---

## 2. Referencing (Normalized Model)
With **referencing**, related entities live in separate collections and link through `_id` references (similar to foreign keys, though MongoDB does not enforce foreign-key constraints automatically).

### Example: `customers` and `orders` linked by `customerId`

`customers` collection:
```javascript
{
  _id: ObjectId("6750a1b2c3d4e5f607080901"),
  name: "Arun",
  email: "arun@example.com",
  city: "Chennai"
}
```

`orders` collection:
```javascript
{
  _id: 4001,
  customerId: ObjectId("6750a1b2c3d4e5f607080901"),
  orderDate: ISODate("2026-12-01T10:30:00Z"),
  grandTotal: 570
}
```

### Querying referenced data
You either run two queries in application code or combine them with `$lookup`:

```javascript
db.orders.aggregate([
  { $match: { _id: 4001 } },
  {
    $lookup: {
      from: "customers",
      localField: "customerId",
      foreignField: "_id",
      as: "customer"
    }
  }
])
```

### Advantages of referencing
- **No 16 MB bottleneck:** Parent documents stay compact even when millions of child documents exist.
- **Single source of truth:** Updating a customer's email updates one document in `customers`, not thousands of orders.
- **Independent access:** Easy to query, paginate, or update child documents directly on their own.

### Disadvantages of referencing
- **Extra work on reads:** Requires a second query or `$lookup` stage.
- **Multi-document writes:** Updating both parent and child together requires multi-document transactions when strict atomicity is needed.

---

## 3. Side-by-Side Comparison

| Factor | Embedding | Referencing |
|---|---|---|
| **Read performance** | Very fast (1 query) | Slower (multiple queries or `$lookup`) |
| **Write & update consistency** | Updates duplicated copies manually | Single place to update |
| **Document size risk** | Can approach 16 MB limit if array grows | Parent size stays stable |
| **Atomicity** | Atomic within one document | Needs transactions across documents |
| **Best suited for** | Owned, bounded, read-together data | Shared, large, unbounded, or independent data |

---

## 4. The Hybrid Approach
In real applications, you rarely pick pure embedding or pure referencing everywhere. You can **reference the full record while embedding a few summary fields** (known as the *Extended Reference* pattern):

```javascript
// Book references full author record, but embeds author.name for fast book listings
{
  _id: "T01",
  title: "Python Programming",
  price: 450,
  author: {
    _id: ObjectId("6750a1b2c3d4e5f607080999"),
    name: "John Smith"
  }
}
```

Now listing books with their author names takes **zero joins**, while the full biography and contact info remain cleanly in `authors`.

## Common mistakes
- Automatically referencing everything just because relational SQL databases do it.
- Embedding an array that grows forever (such as all user activity logs or every order a customer ever places) inside one document.
- Forgetting that MongoDB does not cascade-delete or enforce foreign keys automatically when using references.

## Practical exercise
Decide whether each pair below should be **embedded**, **referenced**, or **hybrid**, and write a sample JSON document for each:
1. A `student` and their 2 emergency contact phone numbers.
2. A `youtube_video` and its 500,000 user comments.
3. An `ecommerce_order` and the customer's shipping address used at checkout.
4. A `blog_post` showing the author's display name on the feed, linked to the full `authors` profile.

## Knowledge check
1. What is the maximum BSON size of a single MongoDB document?
2. Why are reads typically faster with embedding?
3. When can embedding cause update anomalies?
4. Does MongoDB enforce foreign-key constraints on reference fields?
5. Why might an order embed the shipping address even when customers also have an `addresses` array?

## Quick revision
- **Embed** when child data belongs to the parent, stays small/bounded, and is almost always read together.
- **Reference** when data is shared by many documents, grows unboundedly, updates frequently, or needs independent querying.
- **Hybrid** combines an `_id` reference with a few embedded display fields to eliminate joins on hot read paths.
