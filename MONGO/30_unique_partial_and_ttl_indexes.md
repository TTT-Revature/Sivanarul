# 30. Unique, Partial and TTL Indexes

## Learning objectives
- Enforce data uniqueness across collections with **unique indexes**.
- Save RAM and handle optional unique fields with **partial indexes**.
- Automatically expire temporary documents using **TTL (Time-To-Live) indexes**.

---

## 1. Unique Indexes
A **unique index** rejects any insert or update that would produce duplicate values for the indexed field(s), throwing an `E11000 duplicate key error`.

### Single-field unique index
```javascript
db.users.createIndex({ email: 1 }, { unique: true })
```

Now inserting two users with `"arun@example.com"` fails on the second insert.

### Compound unique index
Enforce that a **combination** of fields is unique (for example, a student can enroll in a course only once):

```javascript
db.enrollments.createIndex({ studentId: 1, courseId: 1 }, { unique: true })
```

### The `null` pitfall with unique indexes!
If you create a plain `{ unique: true }` index on an optional field like `phone`:
- User 1 has no `phone` field → MongoDB indexes it as `null`.
- User 2 also has no `phone` field → MongoDB tries to index a **second `null`** and rejects it with `E11000`!

To allow many documents without `phone` while keeping actual phone numbers unique, combine **`unique`** with a **partial index** (or `sparse`).

---

## 2. Partial Indexes
A **partial index** only indexes documents that satisfy a specified filter (`partialFilterExpression`). Documents that do not match the filter are left out of the index completely.

### Benefits of partial indexes
- Smaller index size → fits in RAM much more easily.
- Faster writes for documents that don't match the filter.
- Solves the optional-unique `null` pitfall cleanly!

### Example 1: Index only in-stock books
Suppose 80% of catalog items are archived/out of stock, and your store app only queries books where `stock > 0`:

```javascript
db.books.createIndex(
  { category: 1, price: 1 },
  { partialFilterExpression: { stock: { $gt: 0 } } }
)
```

- **Important rule:** MongoDB only uses a partial index if your query's filter **guarantees** every matching result is already inside `partialFilterExpression`:
  - `db.books.find({ category: "Programming", stock: { $gt: 0 } })` → **Uses partial index!**
  - `db.books.find({ category: "Programming" })` → **Cannot use partial index** (might miss out-of-stock books!).

### Example 2: Unique + Partial (Recommended over `sparse`)
Enforce unique `phone` only for documents where `phone` actually exists as a string:

```javascript
db.users.createIndex(
  { phone: 1 },
  {
    unique: true,
    partialFilterExpression: { phone: { $type: "string" } }
  }
)
```

Now multiple users with missing or `null` phones insert cleanly, while duplicate real phone strings are blocked!

*(Note: MongoDB also has `{ sparse: true }`, which skips documents missing the field, but `partialFilterExpression` is far more expressive and preferred in modern MongoDB.)*

---

## 3. TTL (Time-To-Live) Indexes
A **TTL index** automatically deletes documents after a set amount of time — ideal for login sessions, OTP codes, verification tokens, and temporary logs.

### Pattern A: Fixed lifetime (`expireAfterSeconds > 0`)
Delete `sessions` automatically 1 hour (`3600` seconds) after `createdAt`:

```javascript
db.sessions.createIndex(
  { createdAt: 1 },
  { expireAfterSeconds: 3600 }
)

db.sessions.insertOne({
  userId: 101,
  token: "abc-xyz-123",
  createdAt: new Date()   // MUST be a BSON Date!
})
```

### Pattern B: Dynamic per-document expiration (`expireAfterSeconds: 0`)
Each document specifies its own exact future `expiresAt` date:

```javascript
db.otp_codes.createIndex(
  { expiresAt: 1 },
  { expireAfterSeconds: 0 }
)

// Expire 5 minutes from now
db.otp_codes.insertOne({
  phone: "9876543210",
  code: "482910",
  expiresAt: new Date(Date.now() + 5 * 60 * 1000)
})
```

### Important TTL rules
1. Must be a **single-field** index (compound indexes cannot be TTL indexes).
2. The indexed field must be a **BSON `Date`** (strings like `"2026-12-04"` or timestamps as numbers will never expire!).
3. The background TTL thread runs roughly **once every 60 seconds**, so expiration is not exact to the second.
4. Cannot be combined with `unique: true` or used on `_id` or capped collections.

---

## Index Options Summary

| Index Option | Purpose | Key Requirement |
|---|---|---|
| `{ unique: true }` | Rejects duplicate values | No existing duplicates in collection |
| `{ partialFilterExpression: {...} }` | Indexes subset of docs | Query filter must imply the partial filter |
| `{ expireAfterSeconds: N }` | Auto-deletes expired docs | Single-field BSON `Date` field |

## Common mistakes
- Creating a unique index on an optional field without `partialFilterExpression`, causing `E11000` errors on missing/`null` fields.
- Storing `createdAt` as an ISO string (`"2026-12-04"`) instead of `new Date()` in a TTL collection — documents never get deleted.
- Expecting TTL to delete a document at the exact millisecond it expires (the monitor checks ~every 60 seconds).
- Querying without the partial filter condition and wondering why `explain()` shows `COLLSCAN`.

## Practical exercise
1. Create a unique partial index on `users.phone` for strings (`{ $type: "string" }`), insert two users without `phone`, then test inserting two users with the same `phone`.
2. Create a partial index on `books` for `stock > 0`, and check whether `find({ price: { $lt: 500 } })` vs `find({ price: { $lt: 500 }, stock: { $gt: 0 } })` uses it.
3. Create a TTL index on `db.sessions` with `expireAfterSeconds: 60`, insert a document with `createdAt: new Date()`, and inspect it after ~1–2 minutes.

## Knowledge check
1. What error code does MongoDB return when a unique index violation happens?
2. Why does a plain unique index fail on two documents missing the indexed field?
3. When will MongoDB refuse to use a partial index for a query?
4. What BSON type is strictly required for a TTL index field?
5. How can different documents in the same TTL collection have different expiration lifetimes?

## Quick revision
- **Unique:** Enforces distinct keys (single or compound).
- **Partial:** Indexes only matching documents — smaller indexes and cleaner unique optional fields.
- **TTL:** Single-field `Date` index that auto-purges expired docs via a background job (~60s interval).
