# 42. Read Concern and Write Concern

## Learning objectives
- Tune **durability** vs **latency** on writes using **Write Concern** (`w`, `j`, `wtimeout`).
- Tune **consistency** vs **freshness** on reads using **Read Concern** (`local`, `majority`, `linearizable`, `snapshot`).
- Pair Read Concern and Write Concern correctly for financial and mission-critical data.

## Why replica sets need Read and Write Concerns
In a MongoDB replica set (typically 1 Primary + 2 Secondaries), writes arrive at the Primary first and then replicate asynchronously to Secondaries.

This raises two practical questions:
1. **Write Concern:** How many nodes must save my write before MongoDB tells my app *"Success"*?
2. **Read Concern:** How confident must MongoDB be that a document won't later be rolled back before returning it to my reader?

```mermaid
flowchart LR
    App["Application"] -->|"Write (w: 'majority', j: true)"| Prim["Primary Node"]
    Prim -->|"Replicates oplog"| Sec1["Secondary 1"]
    Prim -.->|"Async"| Sec2["Secondary 2"]
```

---

## 1. Write Concern (`w`, `j`, `wtimeout`)
Write Concern controls the acknowledgment guarantee requested from MongoDB on write operations (`insert`, `update`, `delete`).

### Options
```javascript
{ writeConcern: { w: <value>, j: <boolean>, wtimeout: <ms> } }
```

#### `w` (Replication Acknowledgment)
| Value | Meaning | Trade-off |
|---|---|---|
| `w: "majority"` *(default in MongoDB 5.0+)* | Waits for a **majority of voting nodes** (e.g., 2 of 3) to confirm | Safe against primary failover rollback; slightly higher write latency |
| `w: 1` | Waits only for the **Primary** node | Faster writes, but if Primary crashes before replicating, the write can roll back! |
| `w: 0` | Unacknowledged ("fire and forget") | Ultra-fast, returns immediately without waiting or reporting errors (only for non-critical click/telemetry logs) |

#### `j` (Journal Flush)
- `j: true`: Ensures the write is flushed to the on-disk **WiredTiger journal** before acknowledging (survives unexpected power failure on that node).
- `j: false`: Acknowledges as soon as written in RAM/oplog memory (faster, slight risk on sudden node power loss).

#### `wtimeout` (Timeout in milliseconds)
- Example: `{ w: "majority", wtimeout: 5000 }`
- Caps how long the Primary waits for Secondaries to acknowledge before returning a timeout error to the client. *(Note: Even if `wtimeout` fires, the write that already reached the Primary is NOT rolled back — the client just stops waiting.)*

### Example in `mongosh`
```javascript
db.orders.insertOne(
  { _id: 4020, customerId: 101, grandTotal: 990 },
  { writeConcern: { w: "majority", j: true, wtimeout: 5000 } }
)
```

---

## 2. Read Concern (`level`)
Read Concern controls the consistency and isolation level of documents returned by `find()` and `aggregate()`.

| Level | Behaviour | When to Use |
|---|---|---|
| **`local`** *(default for standalone/many reads)* | Returns node's latest data immediately without checking majority commit | Fast general reads; slight risk of reading data that could roll back on crash |
| **`available`** | Like `local` on replica sets; skips shard chunk ownership checks on sharded clusters | Fastest raw read where orphaned sharded docs are acceptable |
| **`majority`** | Returns only data committed by a **majority** of replica set nodes | Important reads — **guaranteed never to roll back**! |
| **`linearizable`** | Waits to verify the Primary is still the true Primary and returns all majority writes completed before the read started | Strictest single-document real-time read (slowest; Primary only) |
| **`snapshot`** | Returns a consistent point-in-time view across collections/shards | Inside **multi-document transactions** (or point-in-time read snapshots) |

### Example in `mongosh`
```javascript
db.orders.find({ customerId: 101 }).readConcern("majority")
```

---

## 3. Why `w: "majority"` + `readConcern: "majority"` Belong Together
Think carefully!
- Even if you **write** with `w: "majority"`, reading with `readConcern: "local"` could still read *another* client's `w: 1` un-replicated write that rolls back moments later!
- Conversely, reading with `readConcern: "majority"` won't see a write immediately unless that write was **replicated to a majority** (`w: "majority"`).

**Rule of thumb for critical data (payments, orders, auth):** Use **both** `w: "majority"` (with `j: true`) and `readConcern: "majority"` (or `"snapshot"` inside transactions).

## Common mistakes
- Using `w: 0` for real user data — silently swallows duplicate-key errors and validation failures!
- Expecting `wtimeout` to undo/roll back a write on timeout (it only stops the client from waiting longer).
- Running `readConcern: "linearizable"` on a collection scan or secondary node (it only works with single-document/primary reads and adds major latency).
- Using `w: 1` for financial writes and losing data during an unexpected Primary failover.

## Practical exercise
1. Insert a document into `db.orders` with `{ writeConcern: { w: "majority", j: true, wtimeout: 5000 } }`.
2. Query `db.orders.find({ _id: 4020 }).readConcern("majority")`.
3. Explain what could happen during a Primary crash if you wrote with `{ w: 1, j: false }` instead of `{ w: "majority", j: true }`.

## Knowledge check
1. In a 3-node replica set, how many nodes must confirm a write when `w: "majority"` is set?
2. What does `j: true` guarantee inside a Write Concern?
3. What happens if `wtimeout` expires before a Secondary confirms?
4. Which Read Concern level guarantees that returned data will never roll back after a failover?
5. Why is `w: 0` unsafe for normal business records?

## Quick revision
- **Write Concern** (`w`, `j`, `wtimeout`) controls write durability across replica set members and disk journals.
- **Read Concern** (`local`, `majority`, `linearizable`, `snapshot`) controls whether reads can see un-replicated data that might roll back.
- Pair `w: "majority"` + `readConcern: "majority"` for durable, rollback-safe workflows.
