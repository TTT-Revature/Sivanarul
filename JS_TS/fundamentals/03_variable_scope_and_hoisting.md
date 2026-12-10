# 03. Variable Scope and Hoisting

## Learning objectives
- Differentiate between **global scope**, **function scope (`var`)**, **block scope (`let` / `const`)**, and **lexical scope lookup**.
- Explain how **hoisting** works during JavaScript's compilation/creation phase for `var`, `let`/`const`, function declarations, and function expressions.
- Identify and avoid **Temporal Dead Zone (TDZ)** errors and `var` loop-leak bugs.

---

## 1. Types of Scope in JavaScript

**Scope** determines where a variable is visible and accessible in your program:

### 1. Global Scope
Variables declared outside any function or `{}` block live in global scope (accessible everywhere — minimize globals to prevent naming collisions!).

### 2. Function Scope (`var`)
Variables declared with `var` are scoped to the **nearest enclosing function**, ignoring `if` / `for` `{}` blocks completely!
```javascript
function checkAccess(isAdmin) {
  if (isAdmin) {
    var token = "abc-123"; // Escapes the `if` block!
  }
  console.log(token); // "abc-123" (or undefined if isAdmin was false!)
}
```

### 3. Block Scope (`let` & `const`)
Variables declared with `let` or `const` stay strictly confined inside the nearest **`{ ... }`** block (`if`, `for`, `while`, or standalone `{}`):
```javascript
if (true) {
  const role = "student";
  let level = 2;
}
// console.log(role);  // ❌ ReferenceError: role is not defined
// console.log(level); // ❌ ReferenceError: level is not defined
```

### 4. Lexical Scope & Scope Chain (Shadowing)
Inner blocks can read outer variables (searching outward step by step along the **scope chain**), while outer blocks cannot read inner ones. If an inner scope declares the same name, it **shadows** the outer variable temporarily:
```javascript
const theme = "light";

function renderCard() {
  const theme = "dark"; // Shadows outer `theme` only inside renderCard
  console.log(theme);   // "dark"
}
renderCard();
console.log(theme);     // "light" (outer variable untouched!)
```

---

## 2. How Hoisting Works

Before executing line 1 of a script or function, the JavaScript engine runs a **Creation Phase** that scans and registers declarations in memory before the **Execution Phase** runs statements top-to-bottom. That registration step is commonly called **hoisting**.

```mermaid
flowchart LR
    Code["Source Code"] --> Creation["1. Creation Phase (Registers var=undefined, let/const in TDZ, function declarations)"]
    Creation --> Execution["2. Execution Phase (Runs lines top-to-bottom & assigns values)"]
```

### A. `var` Hoisting (Initialized as `undefined`)
`var` declarations are hoisted to the top of their function/global scope and initialized with **`undefined`** (the assignment stays in place!):
```javascript
console.log(course); // undefined (NOT ReferenceError!)
var course = "JavaScript";
console.log(course); // "JavaScript"
```

### B. `let` / `const` Hoisting & the Temporal Dead Zone (TDZ)
`let` and `const` declarations are **also hoisted** during the creation phase, **but left uninitialized**! The region from the start of their block until the declaration line executes is called the **Temporal Dead Zone (TDZ)** — accessing them in the TDZ throws a **`ReferenceError`**:

```javascript
{
  // --- Start of TDZ for `price` ---
  // console.log(price); // ❌ ReferenceError: Cannot access 'price' before initialization
  // --- End of TDZ ---
  const price = 499;
  console.log(price);    // ✅ 499
}
```
*(Notice why the error says `"Cannot access 'price' before initialization"` instead of `"price is not defined"` — proof that JS knows `price` was hoisted in that block!)*

### C. Function Declarations vs. Function Expressions
- **Function declarations** are hoisted completely (both name AND body), so you can call them before they appear in the file:
  ```javascript
  console.log(add(2, 3)); // ✅ 5
  function add(a, b) {
    return a + b;
  }
  ```
- **Function expressions / arrow functions** stored in `const` or `let` follow **variable TDZ rules** (calling before the line throws `ReferenceError`; with `var`, calling throws `TypeError: fn is not a function` because the variable is `undefined`!).

---

## 3. Classic `var` vs. `let` Loop Closure Bug

Because `var` shares **one single function-scoped variable** across all loop iterations while `let` creates a **fresh binding per iteration**:

```javascript
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log("var i:", i), 10);
}
// Prints: var i: 3, var i: 3, var i: 3 (all callbacks share one i = 3!)

for (let j = 0; j < 3; j++) {
  setTimeout(() => console.log("let j:", j), 10);
}
// Prints: let j: 0, let j: 1, let j: 2 (each iteration gets its own j!)
```

---

## Common mistakes
- Believing `let` and `const` are "not hoisted" — they **are** hoisted into the **TDZ**, which is why reading an outer variable with the same name *above* an inner `let` still throws `ReferenceError`!
- Using `var` inside `if` or `for` blocks and accidentally leaking or overwriting outer variables.
- Calling an arrow function `const greet = () => ...` above its declaration line expecting function-declaration hoisting.

## Practical exercise
1. Write a block `{ ... }` shadowing an outer `const x = 10;`: try logging `x` *before* `const x = 20;` inside the block and read the exact TDZ `ReferenceError` message.
2. Run the `for (var i = 0; ...)` vs `for (let j = 0; ...)` `setTimeout` snippet in Node.js and observe the difference in console output.
3. Compare calling a `function sayHi() {}` declaration before its definition vs. calling `const sayBye = () => {};` before its definition.

## Knowledge check
1. How does **block scope** (`let`/`const`) differ from **function scope** (`var`) inside an `if` statement?
2. What happens when you access a `var` variable before its declaration line vs. accessing a `let`/`const` variable before its declaration line?
3. What is the **Temporal Dead Zone (TDZ)**?
4. Why does `for (var i = 0; i < 3; i++) { setTimeout(() => console.log(i), 0); }` print `3` three times instead of `0, 1, 2`?
5. Are arrow functions assigned to `const` hoisted with their function bodies like `function` declarations?

## Quick revision
- **`let` and `const`** obey **block scope (`{}`)** and enter a **TDZ** before their declaration line (`ReferenceError` if read early).
- **`var`** ignores block boundaries (function-scoped) and hoists with `undefined`, causing subtle leaks and loop bugs.
- **Function declarations** hoist fully; **arrow/function expressions** follow the variable rules of `const`/`let`/`var`.
