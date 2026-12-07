# 45. Validation Levels and Actions

## Learning objectives
- Control **which documents** MongoDB validates using **`validationLevel`** (`strict`, `moderate`, `off`).
- Control **how MongoDB responds** when validation fails using **`validationAction`** (`error`, `warn`).
- Roll out strict schema validation safely on live production collections without breaking existing apps.

## Why validation levels and actions matter
Imagine your `books` collection has **500,000 existing documents**, and some older records are missing a `category` or have `price: null`.
If you immediately enable strict validation that blocks every invalid write:
- Existing update scripts touching unrelated fields (like updating `stock` on an old book) suddenly crash!
- Production traffic breaks before you've even found all legacy writers sending bad payloads.

MongoDB solves this with two settings: **`validationLevel`** and **`validationAction`**.

---

## 1. Validation Levels (`validationLevel`)
Controls **which writes** get checked against the validator:

| Level | Checks Inserts? | Checks Updates to Valid Docs? | Checks Updates to Already-Invalid Docs? |
|---|---|---|---|
| **`strict`** *(default)* | ✅ Yes | ✅ Yes | ✅ Yes (must fix doc or update fails) |
| **`moderate`** | ✅ Yes | ✅ Yes | ❌ No (lets legacy invalid docs still be updated) |
| **`off`** | ❌ No | ❌ No | ❌ No (disables validation temporarily) |

### When to use `moderate`
Suppose document `{ _id: "OLD-1", title: "Legacy Book" }` (missing required `price`) already exists in `books`:
- With `validationLevel: "strict"`:
  `db.books.updateOne({ _id: "OLD-1" }, { $set: { title: "Legacy Book (Edited)" } })` → **FAILS** because `price` is still missing!
- With `validationLevel: "moderate"`:
  - That update to `"OLD-1"` **SUCCEEDS** (MongoDB won't break existing partial updates on legacy docs).
  - Any **new** insert missing `price`, or any update that makes a previously *valid* doc invalid, **FAILS**!

```javascript
db.runCommand({
  collMod: "books",
  validationLevel: "moderate"
})
```

---

## 2. Validation Actions (`validationAction`)
Controls **what MongoDB does** when a write fails the schema rule:

| Action | Behaviour on Invalid Write | Best Use Case |
|---|---|---|
| **`error`** *(default)* | Rejects the write with error code `121` (`Document failed validation`) | Production enforcement once writers are clean |
| **`warn`** | **Allows** the write AND records a warning in the MongoDB server log | Auditing / shadow-testing a new schema safely in production |

```javascript
// Log violations without blocking production traffic yet
db.runCommand({
  collMod: "books",
  validationLevel: "strict",
  validationAction: "warn"
})
```

*(Once you check logs, fix buggy app code, and verify warnings drop to zero, switch `validationAction` to `"error"`!)*

---

## 3. Safe Production Rollout Strategy (4-Step Workflow)

```mermaid
flowchart LR
    S1["1. Add validator with warn + moderate"] --> S2["2. Inspect server logs & fix app bugs"]
    S2 --> S3["3. Migrate legacy invalid documents"]
    S3 --> S4["4. Switch to strict + error"]
```

### Example commands across the rollout
```javascript
// Step 1: Safe observation mode
db.runCommand({
  collMod: "books",
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["title", "price", "stock"],
      properties: {
        title: { bsonType: "string" },
        price: { bsonType: ["double", "int", "decimal"], minimum: 1 },
        stock: { bsonType: "int", minimum: 0 }
      }
    }
  },
  validationLevel: "moderate",
  validationAction: "warn"
})

// Step 3: Find any existing documents that do NOT pass the validator!
// ($nor with the schema finds invalid docs directly)
db.books.find({
  $nor: [
    {
      $jsonSchema: {
        bsonType: "object",
        required: ["title", "price", "stock"],
        properties: {
          title: { bsonType: "string" },
          price: { bsonType: ["double", "int", "decimal"], minimum: 1 },
          stock: { bsonType: "int", minimum: 0 }
        }
      }
    }
  ]
})

// Step 4: Enforce strictly once clean
db.runCommand({
  collMod: "books",
  validationLevel: "strict",
  validationAction: "error"
})
```

---

## 4. Temporarily Bypassing Validation (Admin Operations)
Admins running emergency repair scripts can bypass validation for a single command if authorized (`bypassDocumentValidation`):

```javascript
db.books.insertOne(
  { title: "Emergency Archive Placeholder" },
  { bypassDocumentValidation: true }
)
```

## Common mistakes
- Turning on `strict` + `error` immediately on a legacy production collection without checking existing invalid documents first.
- Leaving `validationAction: "warn"` forever and never monitoring server logs or switching to `"error"`.
- Using `validationLevel: "off"` and forgetting to re-enable validation after maintenance.

## Practical exercise
1. Insert a legacy document `{ _id: "LEGACY-1", title: "Old Record" }` (no `price`/`stock`) into a test collection.
2. Apply the `$jsonSchema` rule above with `validationLevel: "moderate"` and `validationAction: "error"`.
3. Try updating `{ _id: "LEGACY-1" }` (`$set: { title: "Updated Old" }`) — verify it **succeeds**. Then try inserting `{ title: "Bad New" }` — verify it **fails**.
4. Switch to `validationLevel: "strict"` and re-test updating `"LEGACY-1"` — verify it now **fails** until `price` and `stock` are added.

## Knowledge check
1. What is the difference between `validationLevel: "strict"` and `validationLevel: "moderate"`?
2. Does `validationLevel: "moderate"` let you insert a brand-new invalid document?
3. What does `validationAction: "warn"` do when an invalid document is inserted?
4. How can you query a collection to find existing documents that currently fail a `$jsonSchema` validator?
5. Why is `warn` + `moderate` recommended before enforcing `strict` + `error` on an existing collection?

## Quick revision
- `validationLevel`: **`strict`** (validates all writes), **`moderate`** (skips re-validating legacy invalid docs on updates), **`off`** (disabled).
- `validationAction`: **`error`** (rejects bad writes) or **`warn`** (logs warnings while allowing writes).
- Roll out safely: `moderate` + `warn` → find & fix invalid docs → `strict` + `error`.
