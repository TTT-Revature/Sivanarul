# 20. Cursors, Batching and Iteration

## Learning objectives
- Understand what a MongoDB cursor is and why `find()` does not immediately return all data at once.
- Control batch sizes and iterate over cursors in `mongosh`.
- Avoid common cursor mistakes such as exhausting cursors or loading huge collections into RAM.

## What is a cursor?
When you run `db.books.find()`, MongoDB does **not** send every matching document over the network immediately. Instead, it returns a **cursor** — a pointer to the result set on the server that lets the client fetch documents gradually in batches.

```text
Client (mongosh)                 MongoDB Server
      |                                 |
      |--- db.books.find() ------------>|
      |<-- Cursor ID + Batch 1 ---------|
      |                                 |
      |--- getMore (when needed) ------>|
      |<-- Batch 2 ---------------------|
```

Why cursors matter:
- Prevents crashing memory when a query matches millions of rows.
- Allows your program to start processing results immediately after the first batch arrives.

## Automatic iteration in `mongosh`
In `mongosh`, running `db.books.find()` without storing it automatically prints the **first 20 documents**.
If more than 20 exist, `mongosh` prompts:

```text
Type "it" for more
```

Typing `it` fetches and prints the next 20 documents.

If you assign `find()` to a variable, `mongosh` does **not** auto-iterate — you hold the cursor itself:

```javascript
const cursor = db.books.find({ category: "Programming" });
```

## Batching with `batchSize()`
MongoDB transfers results in network batches (typically up to 101 documents or 1 MB in the initial batch, and up to 16 MB in subsequent batches).

You can override how many documents the server returns per batch:

```javascript
// Fetch 3 documents per network batch from the server
const cursor = db.books.find().batchSize(3);
```

## Iterating through a cursor

### 1. `hasNext()` and `next()`
Manually pull one document at a time:

```javascript
const cursor = db.books.find().sort({ price: 1 });

while (cursor.hasNext()) {
  const book = cursor.next();
  print(`${book.title} -> Rs.${book.price}`);
}
```

### 2. `forEach()`
Run a callback function on every matching document:

```javascript
db.books.find({ category: "Programming" }).forEach(book => {
  print(`${book.title} (Stock: ${book.stock})`);
});
```

### 3. `map()`
Transform each document into a new value and return an array:

```javascript
const titles = db.books.find().map(book => book.title);
printjson(titles);
```

### 4. `toArray()`
Exhausts the entire cursor and loads **all** documents into a JavaScript array in memory:

```javascript
const allBooks = db.books.find({ stock: { $gt: 0 } }).toArray();
print("Count:", allBooks.length);
```

**Warning**: Only call `toArray()` when you are sure the result set is small (or paired with `limit()`). Calling `toArray()` on millions of rows can run your application out of memory.

## Cursor lifecycle and important rules

1. **Modifiers must come before iteration**:
   Chain `.sort()`, `.skip()`, `.limit()`, and `.batchSize()` **before** calling `.toArray()`, `.forEach()`, or `.next()`.
   ```javascript
   // Valid
   db.books.find().sort({ price: -1 }).limit(3).toArray()

   // Invalid: toArray() returns a plain JS Array, which has no .sort() Mongo cursor method
   // db.books.find().toArray().sort({ price: -1 })
   ```

2. **Cursors exhaust after one pass**:
   Once you iterate through a cursor to the end, `cursor.hasNext()` becomes `false` and `cursor.isClosed()` becomes `true`. To read the results again, run `find()` again.

3. **Idle cursor timeout**:
   Open cursors on the server automatically expire after **10 minutes** of inactivity to free server resources.

4. **Manual cleanup**:
   If you stop reading early and want to release server resources immediately:
   ```javascript
   cursor.close();
   ```

## Comparison

| Method | Return / Behaviour | Safe for huge result sets? |
|---|---|---|
| `while (cursor.hasNext())` | Streams document by document | **Yes** |
| `cursor.forEach(fn)` | Streams each document to callback | **Yes** |
| `cursor.batchSize(n)` | Sets documents fetched per server trip | **Yes** |
| `cursor.toArray()` | Loads all documents into RAM as an array | No (unless limited) |
| `cursor.map(fn)` | Transforms all documents into an array | No (unless limited) |

## Common mistakes
- Calling `toArray()` on an unbounded query over a massive collection.
- Trying to loop over the same `cursor` variable twice after it has already been exhausted.
- Typing `it` after saving the cursor in `const c = db.books.find()` (when stored in a variable, iterate `c` directly instead).
- Chaining `.limit()` after `.forEach()` or `.toArray()` (those execute the cursor immediately).

## Practical exercise
1. Store `const cursor = db.books.find().sort({ price: 1 })` in a variable and inspect `cursor.hasNext()`.
2. Iterate over `cursor` using a `while (cursor.hasNext())` loop and print each book's `title` and `price`.
3. Try running the `while` loop a second time on the same `cursor` variable and observe what happens.
4. Use `forEach()` to print `"<title> is out of stock"` for any book with `stock: 0`.
5. Use `map()` with `.limit(3)` to extract an array of just 3 book titles.
6. Use `batchSize(2)` on a `find()` query and iterate with `forEach()`.

## Knowledge check
1. Why does `db.books.find()` return a cursor instead of an array by default?
2. How many documents does `mongosh` display automatically before asking you to type `it`?
3. What does `cursor.toArray()` do, and when can it be dangerous?
4. Can you iterate through an exhausted cursor a second time?
5. Why do cursor methods like `.sort()` and `.limit()` need to be called before `.forEach()`?

## Quick revision
- `find()` returns a cursor that streams documents in server batches.
- Iterate safely with `hasNext()` / `next()` or `forEach()`, or use `batchSize(n)` to tune batch trips.
- `toArray()` and `map()` materialize everything into RAM — keep them bounded.
- Cursors are single-pass and expire after inactivity.
