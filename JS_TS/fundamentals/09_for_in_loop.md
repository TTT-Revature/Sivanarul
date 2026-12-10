# 09. The `for...in` Loop

## Learning objectives
- Iterate over an object's **enumerable property keys** using **`for...in`**.
- Explain why `for...in` traverses **inherited prototype properties** and guard loops safely with **`Object.hasOwn()`**.
- Understand why **`for...in` should NOT be used on Arrays**, and compare **`for...in`**, **`for...of`**, and **`Object.keys()` / `Object.entries()`**.

---

## 1. How `for...in` Works on Objects

`for...in` walks over all **enumerable, string-keyed properties** of an object — assigning each property **name (key)** to your loop variable on every pass:

```javascript
const course = {
  code: "JS-101",
  title: "JavaScript Fundamentals",
  modules: 9,
};

for (const key in course) {
  console.log(`${key} => ${course[key]}`);
}
// Output:
// code => JS-101
// title => JavaScript Fundamentals
// modules => 9
```

*(Note: `for...in` ignores `Symbol`-keyed properties and non-enumerable built-in properties like `toString`.)*

---

## 2. Prototype Inheritance & `Object.hasOwn()`

A crucial detail about `for...in`: it visits **both the object's own properties AND any enumerable properties inherited from its prototype chain**!

```javascript
const baseCourse = { academy: "BookNest", active: true };

// `jsCourse` inherits from `baseCourse`
const jsCourse = Object.create(baseCourse);
jsCourse.title = "JS Basics";

for (const key in jsCourse) {
  console.log("All enumerable keys:", key);
}
// Logs: "title", PLUS inherited "academy" and "active"!

// ✅ Filter strictly to the object's OWN properties with Object.hasOwn() (ES2022+)
for (const key in jsCourse) {
  if (Object.hasOwn(jsCourse, key)) {
    console.log("Own key only:", key); // Logs ONLY "title"
  }
}
```
*(In older Node/browsers before ES2022, developers wrote `Object.prototype.hasOwnProperty.call(obj, key)` — `Object.hasOwn(obj, key)` is the modern concise standard!)*

---

## 3. Why You Should NOT Use `for...in` on Arrays!

JavaScript arrays are technically objects whose indices (`"0"`, `"1"`, `"2"`) are enumerable string keys. Using `for...in` on an array causes four classic pitfalls:

```javascript
const scores = [85, 92, 78];
scores.bonusNote = "Extra credit"; // Non-index custom property on the array

// ❌ AVOID for...in on arrays!
for (const index in scores) {
  console.log(index, typeof index, scores[index]);
}
// Output:
// "0" "string" 85      <-- index is a STRING, so index + 1 === "01", not 1!
// "1" "string" 92
// "2" "string" 78
// "bonusNote" "string" "Extra credit"  <-- Picks up extra properties!
```

### Summary of Array `for...in` Pitfalls
1. Keys come back as **strings (`"0"`, `"1"`)**, not numbers (`index + 1` becomes `"01"`!).
2. It visits **custom properties or inherited `Array.prototype` extensions**, not just numeric elements.
3. It skips empty sparse holes inconsistently and follows object-property ordering rules (integer keys sorted ascending first, then insertion order) rather than guaranteed positional array iteration.

**Rule of thumb:** Always iterate arrays with **`for...of`**, classic **`for (let i = 0; ...)`**, or array methods (`.forEach()`, `.map()`, `.filter()`).

---

## 4. `for...in` vs. `for...of` vs. `Object.keys()` / `Object.entries()`

| Construct | Iterates Over | Includes Inherited Keys? | Best Used For |
|---|---|---|---|
| **`for (const key in obj)`** | **Enumerable string keys** | **Yes** (guard with `Object.hasOwn`) | Inspecting objects including prototype properties (or guarded object keys) |
| **`for (const val of iter)`** | **Values** (`[Symbol.iterator]`) | No | **Arrays, Strings, Sets, Maps, NodeLists** |
| **`for (const k of Object.keys(obj))`** | **Own enumerable keys** | No (own properties only!) | Walking an object's own keys cleanly without `hasOwn` boilerplate |
| **`for (const [k, v] of Object.entries(obj))`** | **Own `[key, value]` pairs** | No (own properties only!) | Cleanest modern way to read both keys and values of plain objects! |

```javascript
const config = { host: "localhost", port: 8000, tls: false };

// Cleanest modern alternative when you only need own key-value pairs:
for (const [key, value] of Object.entries(config)) {
  console.log(`${key} = ${value}`);
}
```

---

## Common mistakes
- Confusing **`for...in`** (loops over object **keys/property names**) with **`for...of`** (loops over iterable **values**).
- Using `for (const i in myArray)` and doing `i + 1`, getting `"01"` instead of `1`, or breaking when a library adds properties to `Array.prototype`.
- Assuming `for...in` visits only properties defined directly on the object without checking `Object.hasOwn(obj, key)`.
- Writing `obj.key` instead of **`obj[key]`** inside `for (const key in obj)` (`obj.key` looks up a literal property named `"key"`, NOT the variable `key`!).

## Practical exercise
1. Create a base object `defaults = { retries: 3, timeout: 5000 }` and `reqConfig = Object.create(defaults)` with `reqConfig.url = "/api/books"`. Loop with `for...in` first without `Object.hasOwn()`, then with `Object.hasOwn(reqConfig, key)`, and compare outputs.
2. Attach `arr.label = "test"` onto `const arr = [10, 20, 30]` and compare `for (const k in arr)` against `for (const v of arr)`.
3. Rewrite a `for...in` + `Object.hasOwn()` loop cleanly using `for (const [k, v] of Object.entries(obj))`.

## Knowledge check
1. Does `for...in` assign property **keys** or property **values** to your loop variable?
2. Why can `for...in` unexpectedly return properties that weren't assigned directly on the object itself?
3. How does `Object.hasOwn(obj, key)` guard a `for...in` loop safely?
4. Give three reasons why `for...in` should be avoided when looping over Arrays.
5. Compare `for...in`, `for...of`, and `Object.entries(obj)` — which should you choose for an array vs. a plain key-value config object?

## Quick revision
- **`for...in`** iterates **enumerable string keys** (including inherited prototype keys) — guard with **`Object.hasOwn(obj, key)`** and access values via **`obj[key]`**.
- **Never use `for...in` on Arrays**; use **`for...of`** or classic `for` loops instead.
- For plain objects' own properties, **`for (const [k, v] of Object.entries(obj))`** is often cleaner and safer than `for...in`.
