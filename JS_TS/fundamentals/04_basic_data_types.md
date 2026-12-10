# 04. Basic Data Types

## Learning objectives
- Identify JavaScript's **7 primitive data types** and distinguish them from **objects** (reference types).
- Inspect types accurately using **`typeof`** (including well-known quirks like `typeof null` and `Array.isArray()`).
- Handle special numeric values (`NaN`, `Infinity`), primitive **immutability**, and **strict equality (`===`) vs. loose equality (`==`)**.

---

## 1. JavaScript's 7 Primitive Types + Object Type

JavaScript is **dynamically typed** — variables hold values of any type without type annotations, and values themselves carry types.

| Category | Type | Example Values | `typeof` Result |
|---|---|---|---|
| **Primitive** | `string` | `"BookNest"`, `'JS'`, `` `Hi` `` | `"string"` |
| **Primitive** | `number` | `42`, `3.14`, `-0`, `NaN`, `Infinity` | `"number"` |
| **Primitive** | `bigint` | `9007199254740993n` | `"bigint"` |
| **Primitive** | `boolean` | `true`, `false` | `"boolean"` |
| **Primitive** | `undefined` | `undefined` (uninitialized variable) | `"undefined"` |
| **Primitive** | `symbol` | `Symbol("id")` (unique property key) | `"symbol"` |
| **Primitive** | `null` | `null` (intentional empty value) | **`"object"`** *(legacy quirk!)* |
| **Non-Primitive** | `object` | `{ a: 1 }`, `[1, 2]`, `new Date()` | `"object"` |
| **Callable Object** | `function` | `function() {}`, `() => {}` | `"function"` |

---

## 2. Key Details for Everyday Types

### A. `number` & `NaN`
JavaScript uses a single 64-bit IEEE-754 floating-point `number` type for both integers and decimals:
- Beware floating-point rounding: `0.1 + 0.2 === 0.30000000000000004`.
- Safe integer range is up to `Number.MAX_SAFE_INTEGER` (`9007199254740991`); use **`BigInt`** (`...n`) for larger integers!
- **`NaN` ("Not-a-Number")** happens on invalid math like `Number("abc")` or `0 / 0`. Crucially, **`NaN === NaN` is `false`**! Always check with **`Number.isNaN(val)`**:
  ```javascript
  const parsed = Number("hello"); // NaN
  console.log(parsed === NaN);        // false!
  console.log(Number.isNaN(parsed));  // true ✅
  ```

### B. `undefined` vs. `null`
- **`undefined`**: Default value assigned by JavaScript when a variable is declared without a value, a function omits `return`, or an object property is missing.
- **`null`**: Value explicitly set by **the developer** to mean *"intentionally empty / no object here"*.

### C. Inspecting Arrays & `null` Safely
Because `typeof null === "object"` (a famous 1995 bug never removed for backward compatibility) and `typeof [1, 2] === "object"`:
```javascript
const empty = null;
const scores = [10, 20, 30];

console.log(empty === null);          // true ✅ (check null with === null!)
console.log(Array.isArray(scores));   // true ✅ (check arrays with Array.isArray!)
```

---

## 3. Primitives (Copy by Value) vs. Objects (Copy by Reference)

- **Primitives are immutable and copied by value:**
  ```javascript
  let a = 10;
  let b = a; // Copies the value 10
  b = 20;
  console.log(a); // Still 10!
  ```
- **Objects/Arrays are mutable and copied by reference:**
  ```javascript
  const user1 = { name: "Arun" };
  const user2 = user1; // Both point to the SAME object in memory!
  user2.name = "Priya";
  console.log(user1.name); // "Priya" (mutated via user2!)
  ```

---

## 4. Strict Equality (`===`) vs. Loose Equality (`==`)

- **`==` (Loose equality)** performs **implicit type coercion** (`"5" == 5` is `true`, `"" == 0` is `true`, `null == undefined` is `true`), creating subtle bugs.
- **`===` (Strict equality)** compares **both type and value without coercion** (`"5" === 5` is `false`). **Always default to `===` and `!==`!**

---

## Common mistakes
- Testing `typeof x === "null"` (always `false` — `typeof null` returns `"object"`; check `x === null`!).
- Testing `typeof arr === "array"` (returns `"object"` — use `Array.isArray(arr)`!).
- Checking `val === NaN` instead of `Number.isNaN(val)` (and note global `isNaN("abc")` coerces strings first, whereas `Number.isNaN("abc")` accurately returns `false` because `"abc"` is a string, not `NaN`!).
- Mixing `number` and `bigint` in `+` (`10 + 5n` throws `TypeError: Cannot mix BigInt and other types`).

## Practical exercise
1. Run `typeof` on `"hi"`, `42`, `42n`, `true`, `undefined`, `Symbol()`, `null`, `{}`, `[1, 2]`, and `() => {}` in Node.js and record every output.
2. Demonstrate the difference between copying a primitive (`let x = 5; let y = x;`) vs. copying an object reference (`const o1 = { n: 1 }; const o2 = o1;`).
3. Compare `isNaN("hello")` vs. `Number.isNaN("hello")` and `Number.isNaN(Number("hello"))`.

## Knowledge check
1. List all **7 primitive data types** in JavaScript.
2. What do `typeof null` and `typeof [1, 2, 3]` return, and how do you accurately check for `null` and arrays?
3. What is the difference between `undefined` and `null`?
4. Why does `NaN === NaN` evaluate to `false`, and what method reliably detects `NaN`?
5. Why should you prefer `===` over `==` in JavaScript?

## Quick revision
- JavaScript has **7 primitives** (`string`, `number`, `bigint`, `boolean`, `undefined`, `symbol`, `null`) plus **`object`** (which includes arrays and functions).
- Check `null` with **`=== null`**, arrays with **`Array.isArray()`**, `NaN` with **`Number.isNaN()`**, and equality with **`===`**.
- Primitives copy **by value**; objects copy **by reference**.
