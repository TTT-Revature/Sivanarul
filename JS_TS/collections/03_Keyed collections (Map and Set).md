# 03. Keyed Collections (`Map` and `Set`)

## Learning objectives
- Understand what **keyed collections** (`Map`, `Set`, `WeakMap`, `WeakSet`) are and how they differ from indexed collections (`Array`) and plain objects (`{}`).
- Store, retrieve, iterate, and convert arbitrary key-value pairs using **`Map`** (including non-string keys, `.size`, and insertion-order iteration).
- Deduplicate data, check membership cleanly, and perform set operations using **`Set`**, and know when **`WeakMap` / `WeakSet`** prevent memory leaks.

---

## 1. What Are Keyed Collections?

Unlike **indexed collections** (`Array`, `TypedArray`), which access items by sequential numeric indices (`0, 1, 2...`), **keyed collections** organize entries by **keys** or **unique values** — while still preserving **insertion order** when you iterate over `Map` and `Set`:

```mermaid
flowchart LR
    KC["Keyed Collections (Keys or Unique Values)"] --> Map["Map (Any-type key -> value pairs)"]
    KC --> Set["Set (Unique values, fast .has() checks)"]
    KC --> Weak["WeakMap & WeakSet (Object-only, GC-friendly)"]
```

*(JavaScript provides four built-in keyed collections: **`Map`**, **`Set`**, **`WeakMap`**, and **`WeakSet`**.)*

---

## 2. `Map` — Flexible Key-Value Collections

A **`Map`** stores key-value pairs where **keys can be of any type** (objects, functions, numbers, booleans, or even `NaN`), unlike plain `{}` objects which coerce keys to strings or `Symbol`s.

```javascript
const scores = new Map();

// .set() accepts ANY key type and is chainable!
const student = { id: 101, name: "Ananya" };
scores
  .set("math", 95)
  .set(42, "Number key")
  .set("42", "String key")
  .set(student, 98)
  .set(NaN, "Not-a-number key");

console.log(scores.size);         // 5 (`42` and `"42"` stay distinct!)
console.log(scores.get(student)); // 98
console.log(scores.get(NaN));     // "Not-a-number key" (SameValueZero matching!)
console.log(scores.has("math"));  // true

scores.delete("42");
console.log(scores.size);         // 4
```

### Iterating & Converting a `Map`
`Map` is directly iterable with `for...of` and remembers the exact order keys were inserted:

```javascript
const catalog = new Map([
  ["PY-101", "Python Basics"],
  ["JS-102", "JavaScript Collections"],
  ["DB-103", "MongoDB"],
]);

// 1. Default iteration yields [key, value] pairs in insertion order
for (const [code, title] of catalog) {
  console.log(`${code}: ${title}`);
}

// 2. Also available: catalog.keys(), catalog.values(), catalog.entries()
console.log([...catalog.keys()]); // ["PY-101", "JS-102", "DB-103"]

// 3. Careful with .forEach(): value comes FIRST, key comes SECOND!
catalog.forEach((title, code) => {
  console.log(`${code} -> ${title}`);
});

// 4. Converting between Plain Object <-> Map <-> Array
const configObj = { host: "localhost", port: 8000 };
const configMap = new Map(Object.entries(configObj)); // Object -> Map
const backToObj = Object.fromEntries(configMap);      // Map -> Object (string/symbol keys)
const pairsArray = [...configMap];                    // [["host", "localhost"], ["port", 8000]]
```

### Plain `Object` (`{}`) vs. `Map`
| Feature | Plain `Object` (`{}`) | `Map` |
|---|---|---|
| **Allowed Key Types** | Strings and `Symbol`s only (numbers become strings!) | **Any value** (objects, functions, numbers, `NaN`, strings) |
| **Key Order** | Integer-like keys sorted ascending first, then insertion order | **Strict insertion order** for all keys |
| **Checking Size** | `Object.keys(obj).length` (`O(n)`) | **`map.size`** (built-in `O(1)` property) |
| **Prototype Collisions** | Has inherited keys (`toString`, `constructor`) unless `Object.create(null)` | **Zero inherited key collisions** |
| **Frequent Add / Delete** | Slower when dynamically adding/deleting many keys | **Optimized** for frequent insertions and deletions |
| **JSON Support** | Native `JSON.stringify(obj)` | Must convert first (`Object.fromEntries(map)` or `[...map]`) |

---

## 3. `Set` — Collections of Unique Values

A **`Set`** stores **unique values** of any type in insertion order. Duplicate additions are silently ignored, and membership checks (`.has()`) run in constant average time (much faster than `arr.includes()` on large lists).

```javascript
const tags = new Set(["js", "ts", "js", "node"]);
tags.add("web").add("ts"); // Duplicate "ts" is ignored

console.log(tags.size);        // 4
console.log(tags.has("node")); // true
tags.delete("web");

// Classic array deduplication in one expression:
const rawIds = [10, 20, 10, 30, 20, 40];
const uniqueIds = [...new Set(rawIds)]; // [10, 20, 30, 40]

// Watch out: Objects are compared by REFERENCE, not by contents!
const users = new Set();
users.add({ name: "Arun" });
users.add({ name: "Arun" }); // Separate object reference in memory!
console.log(users.size);     // 2 (NOT 1!)
```

### Equality Rules (`SameValueZero`) & Set Operations
Both `Map` keys and `Set` values compare equality using **`SameValueZero`**:
- Primitives match by value (`NaN` matches `NaN`, and `-0` matches `+0`).
- Objects, arrays, and functions match **only if they share the exact same reference** in memory.

```javascript
const frontend = new Set(["HTML", "CSS", "JavaScript"]);
const backend = new Set(["JavaScript", "Python", "SQL"]);

// Universal Set operations (works in all ES6+ environments):
const union = new Set([...frontend, ...backend]);
const intersection = new Set([...frontend].filter((x) => backend.has(x)));
const difference = new Set([...frontend].filter((x) => !backend.has(x)));

console.log([...union]);        // ["HTML", "CSS", "JavaScript", "Python", "SQL"]
console.log([...intersection]); // ["JavaScript"]
console.log([...difference]);   // ["HTML", "CSS"]

// ES2025 built-in Set methods (modern browsers & Node 22+):
// frontend.union(backend), frontend.intersection(backend), frontend.difference(backend)
```
*(Note: Calling `for (const v of mySet)` iterates values directly. `set.keys()` and `set.values()` return the same values, while `set.entries()` yields `[value, value]` pairs for consistency with `Map`.)*

---

## 4. `WeakMap` and `WeakSet` (Garbage-Collected References)

A regular `Map` or `Set` holds **strong references** to every object inside it — even if the rest of your app drops an object (`node = null`), the `Map` or `Set` keeps it alive in memory, causing a **memory leak**.

**`WeakMap`** and **`WeakSet`** hold **weak references**: once no other references to an object remain, the JavaScript Garbage Collector (GC) reclaims it automatically.

```javascript
// WeakMap: attach cached/private metadata to objects without preventing GC
const renderCounts = new WeakMap();

let cardNode = { id: "book-card-1" };
renderCounts.set(cardNode, 1);
console.log(renderCounts.get(cardNode)); // 1

// Dropping the last strong reference lets GC free `cardNode` AND its WeakMap entry!
cardNode = null;

// WeakSet: track "visited" or "processed" objects without leaking memory
const visited = new WeakSet();
const order = { orderId: 501 };
visited.add(order);
console.log(visited.has(order)); // true

// Primitives are NOT allowed as WeakMap keys or WeakSet values:
// renderCounts.set("card-1", 1); // ❌ TypeError: Invalid value used as weak map key
```

### Important Constraints of `WeakMap` & `WeakSet`
- **Keys (`WeakMap`) and values (`WeakSet`) must be objects** (or non-registered `Symbol`s in ES2023+) — never strings, numbers, or booleans.
- **Not iterable, no `.size`, and no `.clear()`**: because garbage collection happens unpredictably in the background, JS forbids inspecting all entries at once.
- **Best use cases:** caching computed results for DOM nodes or external objects without mutating them, storing private class/instance data, or marking visited objects in graph/tree traversals.

---

## 5. Choosing the Right Collection

| Need | Best Choice | Why |
|---|---|---|
| Ordered list, index access, `.map()` / `.reduce()` | **`Array`** | Positional indices, rich transformation methods |
| Static key-value records, JSON payloads, config objects | **Plain `Object` (`{}`)** | Literal syntax, native `JSON.stringify()`, destructuring |
| Dynamic keys, non-string keys, frequent add/delete | **`Map`** | Any key type, `.size`, strict insertion order, no prototype conflicts |
| Unique items, array deduplication, fast `.has()` | **`Set`** | Guarantees uniqueness with `O(1)` average lookup |
| Ephemeral object metadata / visited tracking | **`WeakMap` / `WeakSet`** | Prevents memory leaks via automatic garbage collection |

---

## Common mistakes
- Writing `map["key"] = 123` instead of **`map.set("key", 123)`** and **`map.get("key")`** — bracket notation sets a regular property on the `Map` object itself, leaving `map.size === 0` and `map.get("key") === undefined`!
- Expecting `new Set([{ id: 1 }]).has({ id: 1 })` to be `true` — two separate object literals have different memory references (`false`).
- Passing a `Map` or `Set` directly to `JSON.stringify(myMap)` and getting `"{}"` — convert first with `[...mySet]`, `[...myMap]`, or `Object.fromEntries(myMap)`.
- Mixing up the parameter order of **`map.forEach((value, key) => ...)`** (`value` is first, `key` is second — matching `Array.prototype.forEach((val, idx) => ...)`).
- Trying to store primitive values (`"abc"`, `42`) or iterate with `for...of` on a **`WeakMap`** or **`WeakSet`**.

## Practical exercise
1. Create a `Map` tracking book stock counts keyed by **book objects** (`const bookA = { isbn: "111" }`), update one count with `.set()`, inspect `.size`, and verify what happens if you mistakenly use `stockMap["extra"] = 5` instead of `.set()`.
2. Deduplicate `["React", "Vue", "React", "Svelte", "Vue"]` into a clean array using `Set`, then compute the **intersection** and **difference** between `new Set(["JS", "TS", "SQL"])` and `new Set(["TS", "Python"])`.
3. Convert `{ theme: "dark", pageSize: 20 }` into a `Map`, add a new entry, iterate over `[key, value]` with `for...of`, and convert it back into a JSON string via `Object.fromEntries()`.

## Knowledge check
1. Why is `map["a"] = 1` a bug when working with a `Map`, and what methods should you use instead?
2. Give three advantages of **`Map`** over a plain `{}` object when managing dynamic key-value pairs.
3. Why does `new Set([{ x: 1 }, { x: 1 }]).size` equal `2`, while `new Set([NaN, NaN]).size` equals `1`?
4. How do **`WeakMap`** and **`WeakSet`** prevent memory leaks compared to `Map` and `Set`?
5. Why do `WeakMap` and `WeakSet` lack `.size`, `.clear()`, and `for...of` iteration?

## Quick revision
- Use **`Map`** (`set`, `get`, `has`, `delete`, `size`) for dynamic key-value collections with **any key type** and **strict insertion order**.
- Use **`Set`** (`add`, `has`, `delete`, `size`) for **unique values**, fast membership checks, and `[...new Set(arr)]` deduplication.
- Use **`WeakMap`** and **`WeakSet`** for **object-only** metadata or tracking where entries should automatically disappear once the object is garbage-collected.
