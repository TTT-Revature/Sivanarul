# 40. ACID Guarantees in MongoDB

## Learning objectives
- Understand what **ACID** (**Atomicity**, **Consistency**, **Isolation**, **Durability**) means in MongoDB.
- Know why **single-document writes** are always ACID out of the box.
- Understand when single-document ACID is enough vs when multi-document transactions are needed.

## What is ACID?
ACID describes four properties that keep database transactions reliable even when concurrent users or server crashes occur:

| Property | Meaning | How MongoDB Guarantees It |
|---|---|---|
| **A — Atomicity** | All-or-nothing execution | Atomic within a single document by default; across multiple docs via multi-document transactions |
| **C — Consistency** | Data follows valid rules & constraints | Unique indexes, `$jsonSchema` validation, WiredTiger storage invariants |
| **I — Isolation** | Concurrent writes don't show partial states | Snapshot isolation in WiredTiger; configurable Read Concerns (`local`, `majority`, `snapshot`) |
| **D — Durability** | Committed data survives restarts/crashes | On-disk WiredTiger journal + Write Concerns (`w: "majority"`, `j: true`) |

---

## 1. Single-Document Atomicity (MongoDB's Superpower)
In MongoDB, **every write operation to a single document is strictly atomic** — even if it modifies multiple top-level fields, nested objects, and arrays at once!

### Example: Deduct stock and push an audit entry atomically
```javascript
db.books.updateOne(
  {
    _id: "T01",
    stock: { $gte: 2 }   // Guard condition evaluated atomically with the update!
  },
  {
    $inc: { stock: -2 },
    $push: {
      stockHistory: { change: -2, reason: "Order #4005", date: new Date() }
    }
  }
)
```

Notice what happens here:
- Another reader will **never** see `stock` decremented without `stockHistory` updated (no partial document state!).
- Two concurrent customers trying to buy the last 2 copies cannot both pass `{ stock: { $gte: 2 } }` — MongoDB takes a document-level lock, so one succeeds (`modifiedCount: 1`) and the second sees insufficient stock (`matchedCount: 0`).

### Why schema design impacts ACID needs
In a relational SQL database, placing an `order` and its `order_items` in separate tables forces you to open a multi-row transaction for every checkout.
In MongoDB, **embedding `items` inside the `orders` document** makes inserting an entire order atomic in **one single-document write** — with zero distributed transaction overhead!

```mermaid
flowchart LR
    SQL["Normalized Design (2+ documents)"] --> MultiTx["Needs Multi-Document Transaction"]
    Embed["Embedded Design (1 document)"] --> SingleDoc["Built-in Single-Document ACID"]
```

---

## 2. How Isolation Works (`WiredTiger`)
MongoDB's default storage engine (**WiredTiger**) uses **document-level concurrency control** and **multi-version concurrency control (MVCC)**:
- Readers do not block writers, and writers do not block readers.
- When you read a document, you see a consistent snapshot — never half-written fields.
- Within a multi-document transaction (`snapshot` read concern), all reads observe a consistent cluster-wide point-in-time snapshot.

---

## 3. How Durability Works (Journal + Replica Set)
1. **WiredTiger Journal:** Writes are recorded sequentially to an on-disk write-ahead journal (flushed very frequently) so if power is lost, MongoDB replays the journal cleanly on restart.
2. **Replica Set Replication (`w: "majority"`):** Writing to a majority of nodes ensures that even if the Primary crashes permanently, the surviving majority elects a new Primary that already has the write.

---

## Single-Document vs Multi-Document ACID

| Aspect | Single-Document Write | Multi-Document Transaction |
|---|---|---|
| **Scope** | One document in one collection | Multiple documents across collections/shards |
| **Setup required** | None (built-in everywhere) | Requires replica set / sharded cluster + `session` |
| **Performance overhead** | Very low (fastest path) | Higher (locks, transaction state, oplog coordination) |
| **Best approach** | Embed related data whenever natural | Use when modifying separate entities together (e.g., bank transfers) |

## Common mistakes
- Assuming MongoDB lacks ACID guarantees because it is a NoSQL database (single-document ACID has been supported for years, and multi-document ACID transactions were added in MongoDB 4.0/4.2).
- Opening a multi-document transaction when a single atomic `updateOne` with `{ stock: { $gte: qty } }` already solves the requirement faster.
- Forgetting `{ w: "majority" }` or disabling journaling in critical workloads, weakening durability on crash.

## Practical exercise
1. Run a single atomic `updateOne` on `db.books` that checks `stock >= 3`, decrements `stock` by `3`, and updates `lastSoldAt: new Date()` together.
2. Run the same command again with a guard condition like `stock >= 999` and inspect `matchedCount` / `modifiedCount`.
3. Identify one operation in the `BookStore` domain that can stay single-document atomic and one that would require a multi-document transaction if stored in separate collections.

## Knowledge check
1. What do the four letters in **ACID** stand for?
2. Can a single `updateOne` modify both a scalar field and an array atomically without an explicit transaction?
3. What happens if two concurrent users try to decrement `stock` with `{ _id: "T01", stock: { $gte: 1 } }` when `stock` is `1`?
4. How does embedding reduce the need for multi-document transactions?
5. What role does the WiredTiger journal play in **Durability**?

## Quick revision
- Single-document writes in MongoDB are always **ACID** (atomic, isolated, consistent, durable).
- Use conditional filter predicates (`{ stock: { $gte: qty } }`) inside `updateOne` / `findOneAndUpdate` for fast atomic guards.
- Design schemas with embedding where natural so most writes stay single-document atomic.
