# 01. Arrays in JavaScript

## Learning objectives
- Create, read, and safely check **JavaScript `Array`s** (including `.at(-1)` negative indexing and `Array.isArray()`).
- Distinguish **mutating methods** (`push`, `splice`, `sort`) from **non-mutating / ES2023 copying methods** (`slice`, `toSorted`, `toReversed`, `toSpliced`, `[...arr]`).
- Transform, search, and aggregate data using higher-order array methods (**`map`**, **`filter`**, **`find`**, **`some`**, **`every`**, **`reduce`**).

---

## 1. Creating & Accessing Arrays

An `Array` is an ordered, zero-indexed collection capable of holding mixed or uniform values:

```javascript
// ✅ Preferred: Array literal
const tracks = ["Python", "SQL", "MongoDB", "JavaScript"];

console.log(tracks[0]);           // "Python" (first element)
console.log(tracks.length);       // 4
console.log(tracks.at(-1));       // "JavaScript" (ES2022 negative index!)
console.log(Array.isArray(tracks)); // true (NEVER use `typeof tracks` -> "object")
```

### Watch Out: `new Array(5)` vs. `Array.of(5)`
Passing a single number to `new Array(n)` creates **`n` empty slots** (not an array containing `n`!):
```javascript
console.log(new Array(3));     // [ <3 empty items> ] (length 3, NO values!)
console.log(Array.of(3));      // [ 3 ] ✅
console.log(Array.from("JS")); // [ "J", "S" ] ✅
```

---

## 2. Mutating vs. Non-Mutating Methods

Understanding whether a method modifies the original array **in place** or returns a **brand-new array** prevents accidental state bugs:

| Operation | **Mutates** Original Array | **Non-Mutating** (Returns New Copy) |
|---|---|---|
| **Add / Remove Ends** | `push()`, `pop()`, `unshift()`, `shift()` | `[...arr, item]`, `arr.slice(0, -1)` |
| **Insert / Remove Middle** | `splice(idx, delCount, ...items)` | `toSpliced(idx, delCount, ...items)` *(ES2023)* |
| **Extract Sub-array** | — | `slice(start, end)` |
| **Sort** | `sort(compareFn)` | `toSorted(compareFn)` *(ES2023)* |
| **Reverse** | `reverse()` | `toReversed()` *(ES2023)* |
| **Replace by Index** | `arr[i] = val` | `arr.with(i, val)` *(ES2023)* |

### Classic `.sort()` Gotcha (String Conversion by Default!)
Without a compare callback, `.sort()` converts elements to **strings** and sorts lexicographically:
```javascript
const nums = [10, 2, 100, 25];
console.log([...nums].sort());                 // ❌ [10, 100, 2, 25]
console.log(nums.toSorted((a, b) => a - b));   // ✅ [2, 10, 25, 100] (original `nums` untouched!)
```

---

## 3. Searching & Higher-Order Array Methods

Modern JavaScript expresses loops cleanly through declarative array methods:

```javascript
const courses = [
  { id: 1, title: "Python", fee: 499, active: true },
  { id: 2, title: "MongoDB", fee: 699, active: true },
  { id: 3, title: "Legacy", fee: 299, active: false },
];

// 1. filter(): keep elements matching a predicate (returns new array)
const activeCourses = courses.filter((c) => c.active);

// 2. map(): transform each element 1-to-1 (returns new array of same length)
const titles = activeCourses.map((c) => c.title); // ["Python", "MongoDB"]

// 3. find() & findIndex(): stop at FIRST match (returns element or undefined)
const mongo = courses.find((c) => c.id === 2);

// 4. some() & every(): boolean checks
const hasFree = courses.some((c) => c.fee === 0);     // false
const allPositive = courses.every((c) => c.fee > 0);  // true

// 5. reduce(): fold array into a single value (ALWAYS supply initial value `0`!)
const totalFee = activeCourses.reduce((sum, c) => sum + c.fee, 0); // 1198
```

### Quick Checks & Flattening
- **`includes(val)`**: Checks primitive membership (`["a", "b"].includes("b")` → `true`; uses SameValueZero so even `[NaN].includes(NaN)` is `true`!).
- **`flat(depth)` / `flatMap(fn)`**: Flattens nested sub-arrays (`[[1, 2], [3]].flat()` → `[1, 2, 3]`).

---

## 4. Shallow Copying & Destructuring

```javascript
const [first, , third, ...others] = ["A", "B", "C", "D", "E"];
// first = "A", third = "C", others = ["D", "E"]

// Shallow copy vs. Deep copy
const shallow = [...courses];          // Nested course objects still share references!
const deep = structuredClone(courses); // Completely independent nested objects!
```

---

## Common mistakes
- Calling `nums.sort()` without `(a, b) => a - b` and getting `[10, 2]` sorted as strings (`"10"` before `"2"`).
- Using `arr.sort()` or `arr.reverse()` on shared state without cloning first (mutates the original array — use **`toSorted()`** / **`toReversed()`** or `[...arr].sort(...)`).
- Omitting the initial accumulator value in `.reduce((acc, x) => ..., 0)` (crashes with `TypeError` on empty arrays!).
- Confusing `.slice(1, 3)` (non-mutating slice `[idx 1, idx 2]`) with `.splice(1, 3)` (mutates original array by deleting 3 items starting at index 1!).
- Using `typeof arr === "array"` instead of **`Array.isArray(arr)`**.

## Practical exercise
1. Given `const prices = [120, 45, 9, 300, 45]`, sort ascending without mutating `prices`, filter prices `>= 50`, and compute their sum with `.reduce(..., 0)`.
2. Extract the last item of `["HTML", "CSS", "JS"]` cleanly using `.at(-1)` and insert `"TS"` at index `1` without mutating using `.toSpliced(1, 0, "TS")`.
3. Test `[...nested]` vs `structuredClone(nested)` on `const nested = [{ score: 10 }]` by modifying `copy[0].score = 99` and logging the original.

## Knowledge check
1. What does `new Array(4)` produce, and how does `Array.of(4)` differ?
2. Why does `[10, 5, 20].sort()` return `[10, 20, 5]`, and how do you sort numerically without mutating the original array?
3. Explain the difference between `.slice()` and `.splice()`.
4. When should you use `.find()` instead of `.filter()`, and `.some()` instead of `.every()`?
5. Why should you always pass an initial value (`0`, `[]`, `{}`) as the second argument to `.reduce()`?

## Quick revision
- Prefer array literals `[]`, check with **`Array.isArray()`**, and index from the end cleanly with **`.at(-1)`**.
- Favor non-mutating methods (**`map`**, **`filter`**, **`slice`**, **`toSorted`**, **`toSpliced`**, `[...arr]`) over in-place mutators when preserving original data.
- Always supply a numeric comparator **`(a, b) => a - b`** to `sort()`/`toSorted()` and an initial value to **`reduce()`**.
