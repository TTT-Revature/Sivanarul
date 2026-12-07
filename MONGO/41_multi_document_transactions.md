# 41. Multi-Document Transactions

## Learning objectives
- Know when multi-document ACID transactions are necessary.
- Start, commit, and abort transactions using sessions in `mongosh`.
- Understand transaction limits, `withTransaction()`, and replica set requirements.

## When do you need multi-document transactions?
Single-document atomicity handles updates inside one document. However, some workflows **must** update two or more separate documents together as one all-or-nothing unit:
- Transferring money from Account A to Account B (debit A + credit B).
- Placing an order in `orders` while simultaneously deducting stock in `books` (when both must succeed or both fail together).

```mermaid
flowchart TD
    Start["session.startTransaction()"] --> Op1["1. Deduct stock in books"]
    Op1 --> Op2["2. Insert invoice in orders"]
    Op2 -->|Both succeed| Commit["session.commitTransaction()"]
    Op2 -->|Any error / insufficient stock| Abort["session.abortTransaction() -> Full Rollback"]
```

---

## Prerequisite: Replica Set or Sharded Cluster
Multi-document transactions require MongoDB's oplog and distributed coordination:
- ✅ Works on **MongoDB Atlas** clusters (even M0 free tier) and local **replica sets**.
- ❌ Does **not** work on a standalone `mongod` instance started without `--replSet`.

---

## 1. Manual Transaction Lifecycle (`startTransaction` / `commit` / `abort`)

Always obtain collection references from **`session.getDatabase(...)`** (or pass `{ session }` to every read/write), otherwise operations execute **outside** the transaction!

### Example: Atomic Bookstore Checkout
```javascript
const session = db.getMongo().startSession()
const txDb = session.getDatabase("ecommerce")

session.startTransaction({
  readConcern: { level: "snapshot" },
  writeConcern: { w: "majority" }
})

try {
  // 1. Check and reduce stock inside the transaction
  const bookUpdate = txDb.books.updateOne(
    { _id: "T01", stock: { $gte: 2 } },
    { $inc: { stock: -2 } }
  )

  if (bookUpdate.matchedCount === 0) {
    throw new Error("Insufficient stock for T01!")
  }

  // 2. Insert the order inside the SAME transaction
  txDb.orders.insertOne({
    _id: 4010,
    customerId: 101,
    status: "COMPLETED",
    grandTotal: 1100,
    items: [{ code: "T01", qty: 2, unitPrice: 550 }]
  })

  // 3. Commit atomically
  session.commitTransaction()
  print("Transaction committed successfully!")
} catch (err) {
  // Roll back BOTH operations if anything fails
  session.abortTransaction()
  print("Transaction aborted:", err.message)
} finally {
  session.endSession()
}
```

### What happens on `abortTransaction()`?
Even though `txDb.books.updateOne(...)` ran first, aborting rolls back the stock change completely — `books` and `orders` stay 100% consistent!

---

## 2. Recommended in Application Code: `withTransaction()`
In drivers (PyMongo, Node.js, Java) and `mongosh`, `session.withTransaction()` is recommended because it **automatically retries** on transient network/conflict errors (`TransientTransactionError` and `UnknownTransactionCommitResult`):

```javascript
const session = db.getMongo().startSession()

try {
  session.withTransaction(() => {
    const txDb = session.getDatabase("ecommerce")

    const res = txDb.books.updateOne(
      { _id: "T01", stock: { $gte: 1 } },
      { $inc: { stock: -1 } }
    )
    if (res.matchedCount === 0) {
      throw new Error("Out of stock")
    }

    txDb.orders.insertOne({
      _id: 4011,
      customerId: 101,
      status: "COMPLETED",
      grandTotal: 550
    })
  })
} finally {
  session.endSession()
}
```

---

## 3. Rules, Locks, and Performance Limits
1. **60-second runtime limit:** By default, a transaction automatically aborts if it stays open longer than **60 seconds** (`transactionLifetimeLimitSeconds`). Never wait for user input or slow external HTTP APIs inside a transaction!
2. **Write conflict errors:** If two concurrent transactions modify the same document, one receives a `WriteConflict` transient error and rolls back so it can retry cleanly.
3. **Keep transactions small:** Updating 100,000 documents in a single transaction bloats WiredTiger memory cache and oplog entries — break bulk migrations into batches outside transactions.
4. **Do not treat transactions as an excuse for bad schema design:** In SQL you need transactions constantly because everything is normalized. In MongoDB, still model data cleanly using embedding first, and save multi-document transactions for genuinely separate entities.

## Common mistakes
- Writing `db.books.updateOne(...)` instead of `txDb.books.updateOne(...)` (using `db` instead of `session.getDatabase(...)` runs the write *outside* the transaction!).
- Forgetting `session.endSession()` in a `finally` block, leaking open sessions on the server.
- Trying to run transactions on a single un-replicated local `mongod` node (throws `Transaction numbers are only allowed on a replica set member or mongos`).
- Calling an external payment gateway API *inside* an open database transaction (holding locks while waiting on slow HTTP responses).

## Practical exercise
1. Run the `withTransaction()` checkout example above against `ecommerce.books` and `ecommerce.orders`.
2. Intentionally trigger a failure (for example, check `stock >= 9999` or throw an error right after `books.updateOne`) and verify `books.stock` did **not** decrease after `abortTransaction()`.
3. Measure how to safely clean up the session using `try ... finally { session.endSession() }`.

## Knowledge check
1. Which MongoDB deployment topologies support multi-document transactions?
2. Why should you use `session.getDatabase(...)` (or pass `{ session }`) on every operation inside a transaction?
3. What advantage does `session.withTransaction()` have over manually calling `startTransaction()` and `commitTransaction()`?
4. What is the default lifetime limit for an open MongoDB transaction?
5. Why should you never wait for slow external API calls inside a transaction?

## Quick revision
- Multi-document transactions bring full ACID guarantees across multiple documents, collections, and shards.
- Require a **replica set** or **sharded cluster**.
- Always pass the session to every operation, keep transactions short (< 60s), and prefer `withTransaction()` for automatic transient retries.
