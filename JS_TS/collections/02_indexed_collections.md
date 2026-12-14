# 02. Indexed Collections

## Learning objectives
- Understand what **indexed collections** are in JavaScript (ordered by non-negative integer indices `0, 1, 2...`) and how they differ from keyed collections (`Map`, `Set`, objects).
- Explain **sparse arrays**, dynamic `.length` truncation/expansion, and how holes behave across loops vs. array methods.
- Convert **array-like objects** (`NodeList`, `arguments`, strings) cleanly using **`Array.from()`** and understand **TypedArrays** (`ArrayBuffer` + typed views) for binary data.

---

## 1. What Are Indexed Collections?

An **indexed collection** stores elements sequentially accessed by numeric zero-based indices (`collection[0]`, `collection[1]`).

```mermaid
flowchart LR
    IC["Indexed Collections (Ordered by 0, 1, 2...)"] --> Arr["Array (Flexible, mixed types, dynamic length)"]
    IC --> Like["Array-Like Objects (NodeList, arguments, String — .length + [i])"]
    IC --> Typed["TypedArrays (Uint8Array, Int32Array, Float64Array — Fixed binary buffers)"]
```

*(Contrast with **Keyed Collections** like `Map` and `Set`, which organize entries by hash/key or unique membership rather than integer slot offsets.)*

---

## 2. Dynamic `.length` and Sparse Arrays (`Array` Internals)

Unlike fixed-size arrays in C or Java, standard JS `Array`s have a writable `.length` property equal to `(highest integer index + 1)`:

```javascript
const items = ["A", "B", "C", "D"];

// 1. Truncating via .length permanently deletes trailing elements!
items.length = 2;
console.log(items); // ["A", "B"]

// 2. Assigning far past the end creates a SPARSE ARRAY with "empty holes"!
const sparse = ["x"];
sparse[4] = "z";
console.log(sparse);        // ["x", <3 empty items>, "z"]
console.log(sparse.length); // 5
console.log(1 in sparse);   // false (slot 1 does NOT exist!)
```

### How Loops vs. Array Methods Treat Sparse Holes
| Construct | Behavior on Empty Holes (`sparse[1]`) |
|---|---|
| `for (let i = 0; i < arr.length; i++)` | Visits hole and reads `undefined` |
| `for (const v of arr)` | Visits hole and yields `undefined` |
| `.forEach()`, `.map()`, `.filter()` | **SKIPS empty holes completely!** (`sparse.map(...)` keeps holes empty!) |

**Best practice:** Always create dense arrays (no empty holes) — use `.fill(0)` or `Array.from()` when initializing fixed sizes!

---

## 3. Array-Like Objects & `Array.from()`

Many Web and JS APIs return **array-like objects** — objects that have numeric keys (`0`, `1`) and a `.length` property, **but do NOT inherit `Array.prototype` methods** like `.map()` or `.filter()`:
- Browser DOM collections: `document.querySelectorAll("li")` (`NodeList`), `document.forms` (`HTMLCollection`)
- Legacy `arguments` inside regular functions
- Primitive strings: `"hello"` (`"hello"[0] === "h"`, `"hello".length === 5`)

### Converting & Generating with `Array.from()`
```javascript
// 1. Convert DOM NodeList to a real Array
const links = Array.from(document.querySelectorAll("nav a"));
const hrefs = links.map((a) => a.getAttribute("href"));

// 2. Convert + transform in one single pass (optional 2nd mapFn argument!)
const codes = Array.from("ABC", (ch) => ch.charCodeAt(0)); // [65, 66, 67]

// 3. Clean way to generate numeric ranges [1, 2, 3, 4, 5] without empty holes!
const range = Array.from({ length: 5 }, (_, index) => index + 1);
console.log(range); // [1, 2, 3, 4, 5]
```

---

## 4. TypedArrays (Binary Indexed Collections)

When processing raw binary data — canvas pixels, audio samples, WebSockets, FileReader buffers, or WebGL geometry — flexible boxed JS `Array`s consume too much memory. **TypedArrays** provide fast, contiguous, fixed-length views over raw memory (`ArrayBuffer`):

| TypedArray View | Element Type | Range | Bytes per Element |
|---|---|---|---|
| `Int8Array` | Signed 8-bit integer | `-128` to `127` | 1 |
| `Uint8Array` | Unsigned 8-bit integer | `0` to `255` | 1 |
| `Uint8ClampedArray` | Clamped unsigned 8-bit (`RGBA` canvas!) | `0` to `255` (clamps overflow) | 1 |
| `Int32Array` | Signed 32-bit integer | `-2,147,483,648` to `2,147,483,647` | 4 |
| `Float64Array` | 64-bit IEEE-754 float | Standard JS `number` | 8 |

```javascript
// Allocate a 16-byte buffer and view it as 4x 32-bit integers (4 * 4 = 16 bytes)
const buffer = new ArrayBuffer(16);
const ints = new Int32Array(buffer);
ints[0] = 42;
ints[1] = 100;

// Clamped vs. wrapping overflow example:
const regular = new Uint8Array([300]);        // Wraps modulo 256 -> 44!
const clamped = new Uint8ClampedArray([300]); // Clamps cleanly -> 255!
console.log(regular[0], clamped[0]);          // 44, 255

// Array.isArray() returns FALSE for TypedArrays!
console.log(Array.isArray(ints));             // false
console.log(ArrayBuffer.isView(ints));        // true ✅
```
TypedArrays share many familiar methods (`.map()`, `.filter()`, `.slice()`, `.at()`, `for...of`), **except** methods that change length (`push`, `pop`, `splice`, `shift`) do not exist because buffer size is fixed!

---

## 5. Choosing the Right Indexed Collection

| Need | Best Choice | Why |
|---|---|---|
| General lists, JSON payloads, UI state | **`Array`** | Dynamic length, rich ES2023 helpers, mixed or object values |
| DOM `NodeList` / `HTMLCollection` | Convert with **`Array.from()`** or `[...list]` | Gains `.map()`, `.filter()`, `.reduce()` |
| Pixels, binary files, network packets, audio | **`TypedArray`** (`Uint8Array`, `Float32Array`) | Compact fixed-width binary storage & high throughput |

---

## Common mistakes
- Calling `document.querySelectorAll("button").filter(...)` directly (`TypeError: ...filter is not a function` — convert with `Array.from(...)` or `[...nodeList]` first!).
- Running `new Array(5).map((_, i) => i)` expecting `[0, 1, 2, 3, 4]` — `.map()` **skips empty holes**, leaving `[ <5 empty items> ]`! Always use `Array.from({ length: 5 }, (_, i) => i)`.
- Shrinking `arr.length = 0` or `arr.length = 2` unintentionally and losing array items silently.
- Calling `Array.isArray(new Uint8Array(4))` expecting `true` (TypedArrays are NOT `Array` instances; check `ArrayBuffer.isView(x)`).

## Practical exercise
1. Create `const a = []; a[3] = "end";` and compare running `for (const v of a) console.log(v)` vs. `a.forEach(v => console.log(v))`.
2. Generate `[10, 20, 30, 40, 50]` cleanly in one expression using `Array.from({ length: 5 }, ...)`, and contrast it with why `new Array(5).map(...)` fails.
3. Allocate `const bytes = new Uint8Array(4)` and a `Uint8ClampedArray([ -10, 300 ])`, inspecting what values get stored in each element.

## Knowledge check
1. What are the three main kinds of **indexed collections** in JavaScript?
2. What happens when you assign `arr[5] = "hi"` on an empty array `const arr = []`, and how does `.map()` treat indices `0` through `4`?
3. Why can't you call `.map()` directly on an `HTMLCollection` or `arguments` object, and how do you convert them cleanly?
4. Why does `new Array(5).map((_, i) => i)` NOT produce `[0, 1, 2, 3, 4]`?
5. How do **TypedArrays** (`Uint8Array`, `Int32Array`) differ from standard `Array`s in memory layout, mutating methods (`push`/`pop`), and `Array.isArray()`?

## Quick revision
- **Indexed collections** organize values by numeric indices `0, 1, 2...` (`Array`, array-like objects, and `TypedArray`s).
- Avoid **sparse holes** (`new Array(n)` or out-of-bounds assignments); generate dense arrays with **`Array.from({ length: n }, mapFn)`**.
- Use **`Array.from()`** to turn DOM collections into real arrays, and **`TypedArray`s** (`ArrayBuffer.isView()`) for fixed-length binary/numeric buffers.
