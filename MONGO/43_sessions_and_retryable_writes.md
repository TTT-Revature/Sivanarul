# 43. Sessions and Retryable Writes

## Learning objectives
- Understand **Logical Sessions (`ClientSession`)** and causal consistency ("read your own writes").
- Know how **Retryable Writes** prevent duplicate writes during temporary network drops or Primary failovers.
- Identify which write operations support automatic retries and which do not.

---

## 1. What is a MongoDB Session?
A **logical session** (`ClientSession`) gives MongoDB a way to track a sequence of operations performed by a client across requests using a unique **Logical Session ID (`lsid`)**.

Modern MongoDB drivers and `mongosh` create implicit sessions behind the scenes, and you can also start one explicitly:

```javascript
const session = db.getMongo().startSession()
```

### Sessions enable three key features:
1. **Multi-document transactions** (`startTransaction()`).
2. **Retryable writes** (`txnNumber` tracking).
3. **Causal consistency** (ensuring you always read your own recent writes).

---

## 2. Causal Consistency ("Read Your Own Writes")
Suppose your app writes to the Primary, then immediately reads from a Secondary (using `readPreference: "secondaryPreferred"`). Because Secondaries lag by milliseconds, the read might miss the document you *just* inserted!

Enabling **`causalConsistency: true`** on a session passes cluster timestamps (`operationTime`) between requests so MongoDB waits briefly if needed and guarantees:
- You always **read your own writes**.
- Subsequent writes/reads respect true cause-and-effect order.

```javascript
const session = db.getMongo().startSession({ causalConsistency: true })
const sessionDb = session.getDatabase("ecommerce")

sessionDb.books.updateOne({ _id: "T01" }, { $set: { price: 575 } })
// Guaranteed to observe price: 575 even if routed to a Secondary!
printjson(sessionDb.books.findOne({ _id: "T01" }))

session.endSession()
```

---

## 3. Retryable Writes (`retryWrites=true`)

### The Problem Without Retryable Writes
Imagine your app sends:
`db.books.updateOne({ _id: "T01" }, { $inc: { stock: -1 } })`

1. The Primary executes `$inc: { stock: -1 }` cleanly.
2. **Before** the acknowledgment packet reaches your app, the Wi-Fi drops or a Primary election starts!
3. Your app doesn't know if the write happened. If your app blindly retries `$inc: { stock: -1 }`, **stock gets decremented TWICE!**

### How MongoDB Fixes It Safely (Idempotency via Session + `txnNumber`)
When **Retryable Writes** are enabled (`retryWrites=true` — **enabled by default** in modern MongoDB drivers and Atlas connection strings):
1. The driver attaches the session's `lsid` AND a unique monotonic **transaction number (`txnNumber`)** to the write.
2. If a transient network error or failover occurs, the driver automatically retries **once** with the **exact same `(lsid, txnNumber)`**.
3. If the Primary already executed that `(lsid, txnNumber)`, MongoDB looks it up in its session cache, **does NOT execute it a second time**, and simply resends the original success response!

```mermaid
flowchart TD
    Write["Client sends updateOne + (lsid, txnNumber: 5)"] --> Primary["Primary runs $inc once & caches result"]
    Primary -- "Network drops before ACK!" --> Retry["Driver auto-retries with SAME (lsid, txnNumber: 5)"]
    Retry --> Safe["New/Current Primary returns cached ACK (No double decrement!)"]
```

### Connection String Configuration
```text
mongodb+srv://user:pass@cluster.mongodb.net/ecommerce?retryWrites=true&w=majority
```

---

## 4. Which Operations Are Retryable?

| Operation | Retryable? | Notes |
|---|---|---|
| `insertOne()`, `insertMany()` | **Yes** | Single-statement inserts inside a session |
| `updateOne()`, `replaceOne()`, `deleteOne()` | **Yes** | Single-document mutations |
| `findOneAndUpdate()`, `findOneAndReplace()`, `findOneAndDelete()` | **Yes** | Single-document atomic find-and-modify |
| `bulkWrite()` (containing single-doc ops) | **Yes** | Each single-doc op is tracked by statement ID |
| `updateMany()`, `deleteMany()` | **No** | Multi-document non-transactional writes are NOT retryable |
| Unacknowledged writes (`w: 0`) | **No** | Cannot confirm or retry when acknowledgment is disabled |
| Standalone `mongod` (no replica set) | **No** | Requires a replica set or sharded cluster (`oplog`) |

*(Note: MongoDB also enables **`retryReads=true`** by default in modern drivers to automatically retry read queries once on transient socket/failover errors.)*

## Common mistakes
- Thinking `updateMany()` or `deleteMany()` are automatically retried on network drop (they are NOT — wrap them in a multi-document transaction with `withTransaction()` if idempotent retry is critical).
- Manually building a `for` retry loop around `$inc` writes when `retryWrites=false` (causes double increments!).
- Disabling `retryWrites=true` in connection strings by mistake, making apps brittle during routine Atlas maintenance elections.

## Practical exercise
1. Start a causally consistent session in `mongosh` with `startSession({ causalConsistency: true })`, update a book, read it back, and close the session with `endSession()`.
2. Explain in your own words why retrying `{ $inc: { stock: -1 } }` WITHOUT `(lsid, txnNumber)` is dangerous.
3. Check a standard MongoDB Atlas connection string and spot the `retryWrites=true` and `w=majority` query parameters.

## Knowledge check
1. What three MongoDB capabilities depend on a **logical session** (`ClientSession`)?
2. What does `causalConsistency: true` guarantee when reading from secondaries?
3. How does MongoDB avoid applying a retried `$inc` write twice?
4. Name two write methods that are **NOT** eligible for automatic Retryable Writes.
5. Why can't Retryable Writes run with `w: 0` or on a standalone non-replica-set node?

## Quick revision
- **Sessions (`lsid`)** track causal ordering, retryable writes, and multi-document transactions.
- **Retryable writes (`retryWrites=true`)** pair `lsid` + `txnNumber` so single-document writes retry safely **once** without duplicating side effects.
- **Multi-document writes (`updateMany`, `deleteMany`)** and `w: 0` writes are NOT automatically retried.
