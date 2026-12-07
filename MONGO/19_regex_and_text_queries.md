# 19. Regex and Text Queries

## Learning objectives
- Match partial strings and patterns using `$regex`.
- Configure and run full-text searches using text indexes and `$text`.
- Understand when to choose regex vs text search.

## Pattern matching with `$regex`
Regular expressions let you search for substrings, prefixes, suffixes, and flexible patterns inside string fields.

### Two equivalent syntaxes
1. **JavaScript regex literal** (quick in `mongosh`):
```javascript
db.books.find({ title: /python/i })
```

2. **`$regex` operator** (clean and recommended in application code and drivers):
```javascript
db.books.find({
  title: { $regex: "python", $options: "i" }
})
```

Common `$options`:
- `i` → case-insensitive (`"Python"`, `"python"`, `"PYTHON"` all match)
- `m` → multiline matching (`^` and `$` match start/end of lines)

### Useful regex patterns
```javascript
// Starts with "Python" (case-sensitive)
db.books.find({ title: { $regex: "^Python" } })

// Ends with "Guide" (case-insensitive)
db.books.find({ title: { $regex: "Guide$", $options: "i" } })

// Contains "Data" anywhere
db.books.find({ title: { $regex: "Data", $options: "i" } })

// Starts with either "Python" or "Mongo"
db.books.find({ title: { $regex: "^(Python|Mongo)" } })
```

### Regex performance tip
- A **case-sensitive prefix** regex like `{ title: /^Python/ }` can efficiently scan an index on `title`.
- Unanchored (`/^.*python/` or `/python/`) or case-insensitive (`/i`) regex queries usually scan every index entry or document and become slow on very large collections.

## Full-text search with `$text`
For searching keywords across words and sentences (with stemming and relevance scoring), MongoDB uses **text indexes** and `$text`.

### Step 1: Create a text index (required!)
`$text` does **not** work unless the collection has a text index:

```javascript
db.books.createIndex({
  title: "text",
  category: "text",
  tags: "text"
})
```

*(Rule: A collection can have **at most one** text index, though that single index can cover multiple fields.)*

### Step 2: Search with `$text` and `$search`

```javascript
// Match books containing "python" OR "database" (case-insensitive, stemmed)
db.books.find({
  $text: { $search: "python database" }
})
```

### Exact phrase search
Wrap the phrase inside escaped double quotes `\"...\"`:

```javascript
db.books.find({
  $text: { $search: "\"Python Programming\"" }
})
```

### Exclude words with `-`
Find books matching `"python"` that do **not** contain `"beginner"`:

```javascript
db.books.find({
  $text: { $search: "python -beginner" }
})
```

### Relevance scoring with `$meta: "textScore"`
Rank the best matches first:

```javascript
db.books.find(
  { $text: { $search: "python programming" } },
  { _id: 0, title: 1, category: 1, score: { $meta: "textScore" } }
).sort({ score: { $meta: "textScore" } })
```

## Regex vs Text Search

| Feature | `$regex` | `$text` |
|---|---|---|
| Index required? | No | **Yes** (must create a text index first) |
| Partial word / character pattern | Yes (`"Pyt"` matches `"Python"`) | No (matches whole words / stems) |
| Language stemming (`"run"` ↔ `"running"`) | No | Yes |
| Relevance ranking (`textScore`) | No | Yes |
| Large-text performance | Slower unless prefix-anchored | Fast via inverted text index |

## Common mistakes
- Running `db.books.find({ $text: { $search: "python" } })` without creating a text index first (throws `text index required for $text query`).
- Trying to create a second text index on the same collection (drop the old one first if changing fields).
- Using unanchored `/i` regex on millions of rows instead of a text index or Atlas Search.
- Expecting `$text: { $search: "pyt" }` to match `"Python"` — `$text` matches words/stems, whereas `$regex` matches substrings.

## Practical exercise
1. Find all books whose `title` starts with `"The"` using `$regex`.
2. Find all books containing `"guide"` anywhere in `title` (case-insensitive).
3. Create a text index on `title` and `category` in `db.books`.
4. Search for `"database"` or `"python"` using `$text`.
5. Search for `"python"` while excluding `"guide"` (`"python -guide"`).
6. Sort `$text` results by `{ $meta: "textScore" }`.

## Knowledge check
1. What does `$options: "i"` do in `$regex`?
2. Which regex anchor matches the start of a string?
3. What must exist before `$text` queries can run?
4. How many text indexes can a single collection have?
5. How do you search for an exact phrase inside `$search`?

## Quick revision
- Use `$regex` for character/prefix/suffix patterns (`^`, `$`, `$options: "i"`).
- Create a `text` index first to use `$text` + `$search`.
- Use `\"phrase\"` for exact phrases, `-word` to exclude terms, and `$meta: "textScore"` to rank results.
