# 25. Denormalization Trade-offs

## Learning objectives
- Understand what **denormalization** means in MongoDB.
- Weigh the performance benefits against storage, write amplification, and consistency risks.
- Recognize when duplicated data is actually a *feature* (historical snapshots) vs a liability.

## Normalization vs Denormalization

- **Normalized data:** Each fact lives in **one single place** (e.g., customer name in `customers`, book price in `books`). Reading combined data requires multiple queries or `$lookup`.
- **Denormalized data:** Selected fields are **copied / embedded** where they are read, trading extra storage and update effort for blazing-fast single-query reads.

```mermaid
flowchart LR
    Norm["Normalized: 1 source of truth, slower joins on read"] --- Trade["Design Trade-off"]
    Trade --- Denorm["Denormalized: Faster reads, extra sync work on write"]
```

---

## Benefits of Denormalization

### 1. Single-query read speed
Instead of joining `orders` → `order_items` → `books` → `customers`, an order document holds everything needed to display a receipt in one read:

```javascript
db.orders.findOne({ _id: 4001 })
```

### 2. Lower CPU & network overhead
Fewer `$lookup` operations mean lower query latency and less cross-shard traffic in distributed clusters.

### 3. Single-document atomicity
Updating an embedded field inside one document is always atomic without needing multi-document transactions.

---

## Costs and Risks of Denormalization

### 1. Write amplification & data inconsistency
Suppose a book's `title` is duplicated inside 50,000 `reviews` documents. If the book's title is corrected:
- Normalized: update **1 document** in `books`.
- Denormalized: must run `updateMany()` across **50,000 documents** in `reviews` — and if that batch fails halfway, some reviews show the old title while others show the new title.

```javascript
// Write amplification when duplicated fields change
db.books.updateOne({ _id: "T01" }, { $set: { title: "Python Programming (2nd Ed)" } })
db.reviews.updateMany({ bookId: "T01" }, { $set: { bookTitle: "Python Programming (2nd Ed)" } })
```

### 2. Increased storage and RAM pressure
Duplicating long strings or nested objects across millions of documents consumes more disk space and reduces how many active documents fit inside MongoDB's WiredTiger memory cache.

### 3. Larger payloads
Fetching duplicated fields when you don't need them wastes network bandwidth (unless filtered out with projection).

---

## Special Case: Intentional Snapshots (When Duplication Is Mandatory!)
Sometimes **not** normalizing is essential for business correctness, not just performance!

Look at an **e-commerce order**:
If `Python Programming` costs `Rs. 450` today when Arun buys it, and next month the store raises the price to `Rs. 550`, Arun's past order receipt **must still show `Rs. 450`**!

```javascript
// Good denormalization: historical snapshot at order time
{
  _id: 4001,
  orderDate: ISODate("2026-12-01T10:30:00Z"),
  items: [
    {
      bookId: "T01",
      title: "Python Programming",  // price & title snapshot when purchased
      unitPrice: 450,
      qty: 1
    }
  ]
}
```

If `orders` only referenced `books.price` dynamically, past invoices would silently change whenever catalog prices changed!

---

## When to Denormalize vs Keep Normalized

| Scenario | Recommended Choice | Why |
|---|---|---|
| **Read-to-write ratio is very high (e.g., 100:1)** | Denormalize | Massive read speedup outweighs rare sync writes |
| **Field changes constantly (e.g., live inventory `stock`)** | **Keep normalized** | Syncing thousands of copies per second causes heavy contention |
| **Historical snapshot needed (order price, tax rate)** | **Denormalize** | Past records must preserve the value at that moment |
| **Field rarely changes (`authorName`, `category`)** | Denormalize selectively | Rare updates make `updateMany` acceptable |
| **Strict real-time consistency everywhere on writes** | Keep normalized | Single source of truth prevents drift |

## Handling sync when denormalized data changes
If you duplicate a slowly changing field (like `authorName`), use one of these strategies:
1. **Synchronous `updateMany()`** for small collections.
2. **Background worker / Change Streams** to propagate updates asynchronously when thousands of documents are affected.
3. **Immutable / snapshot semantics** where older documents intentionally keep the historical value.

## Common mistakes
- Denormalizing fast-changing values like `stock` or `accountBalance` across multiple collections.
- Denormalizing huge arrays/objects without checking the read-to-write ratio.
- Updating the source document and forgetting any mechanism to update duplicated copies.

## Practical exercise
1. A bookstore displays `bookTitle` and `authorName` on every order history screen, while `books.stock` changes every few seconds. Decide which fields should be denormalized into `orders` and which must stay normalized in `books`.
2. Write the two update queries needed if `"John Smith"` updates his display name to `"J. Smith"` when `authorName` is denormalized in `books`.
3. Explain why storing `unitPrice` inside `orders.items` prevents billing corruption when book prices increase later.

## Knowledge check
1. What is the main performance benefit of denormalization?
2. What does "write amplification" mean?
3. Why should live `stock` counts never be duplicated across orders or carts?
4. Give one example where duplicating data is required for business correctness even in SQL or NoSQL.
5. How can Change Streams help with denormalized schemas?

## Quick revision
- Denormalization speeds up reads at the cost of extra storage and write synchronization.
- Duplicate **stable** or **historical snapshot** fields; keep **frequently changing** state normalized.
- Always design around your application's read/write ratio and consistency requirements.
