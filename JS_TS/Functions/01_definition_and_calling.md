# 01. Function Definition and Calling

## Learning objectives
- Define reusable logic using **function declarations** and **function expressions** (anonymous and named).
- Invoke functions accurately with `()`, distinguish **passing a function reference** from **calling it**, and control output with **`return`**.
- Understand **first-class functions**, **IIFEs**, and **hoisting differences** between declarations and expressions.

---

## 1. Two Primary Ways to Define Functions

### A. Function Declaration (`function name() {}`)
```javascript
// Can be called BEFORE its definition because function declarations are hoisted!
console.log(greet("Siva")); // "Hello, Siva!"

function greet(name) {
  return `Hello, ${name}!`;
}
```

### B. Function Expression (`const fn = function() {}`)
Here, a function is created as a value and assigned to a variable (`const` or `let`). Unlike declarations, function expressions follow **variable TDZ rules** and cannot be called before their assignment line:

```javascript
// Anonymous function expression
const square = function (n) {
  return n * n;
};
console.log(square(6)); // 36

// Named function expression (helpful name in stack traces & recursion!)
const factorial = function calc(n) {
  return n <= 1 ? 1 : n * calc(n - 1);
};
```

---

## 2. Calling Functions & the `return` Statement

### Calling (`fn()`) vs. Referencing (`fn`)
Adding parentheses `(...)` **executes** the function immediately; omitting `()` passes the **function value itself** as a callback:

```javascript
function notify() {
  console.log("Lab saved!");
}

notify();                   // Executes NOW -> prints "Lab saved!"
setTimeout(notify, 1000);   // Passes reference -> executes AFTER 1000ms ✅
// setTimeout(notify(), 1000); // ❌ BUG: calls notify() NOW and passes `undefined`!
```

### How `return` Works
- `return value;` immediately exits the function and hands `value` back to the caller.
- If a function has no `return` statement (or uses bare `return;`), JavaScript automatically returns **`undefined`**.
- **ASI reminder:** Never put a newline between `return` and a returned `{ ... }` object literal — JavaScript inserts `;` after `return` and returns `undefined`!

---

## 3. Functions Are First-Class Values

In JavaScript, functions are regular callable objects — you can:
1. Store them in variables, arrays, or object properties (**methods**).
2. Pass them as arguments into other functions (**callbacks**, like `arr.map(fn)`).
3. Return them from other functions (**higher-order functions**).

```javascript
const calculator = {
  add(a, b) {        // Method shorthand on an object
    return a + b;
  },
};
console.log(calculator.add(4, 5)); // 9

function applyTwice(fn, value) {
  return fn(fn(value));
}
console.log(applyTwice((x) => x + 3, 10)); // 16
```

---

## 4. Immediately Invoked Function Expressions (IIFE)

Wrapping a function expression in parentheses and immediately invoking it with `()` executes setup code once while keeping helper variables out of the global scope:

```javascript
(function () {
  const tempToken = "init-42";
  console.log("Bootstrapped with:", tempToken);
})();
```
*(In modern ES Modules, every file already has module scope, so IIFEs are rarely needed except for inline async initialization like `(async () => { ... })();`.)*

---

## Common mistakes
- Writing `button.addEventListener("click", handleSave())` instead of `handleSave` — adding `()` calls `handleSave` immediately on page load instead of waiting for a click!
- Forgetting `return` inside a calculation function, leaving callers receiving `undefined`.
- Calling a `const fn = function() {}` expression above its initialization line (`ReferenceError` due to TDZ).
- Writing `return` followed by a line break before an object literal `{ ... }` (ASI returns `undefined`).

## Practical exercise
1. Write both a function declaration `toCelsius(f)` and a function expression `toFahrenheit` (`const toFahrenheit = function(c) { ... }`), and test calling each before and after its definition line.
2. Create a `runStep(label, taskFn)` higher-order function that logs `label`, runs `taskFn()`, and returns its result — verify why passing `taskFn` without `()` matters.
3. Write an early-return function `getTicketPrice(age)` returning `0` for `age < 5`, `100` for `age < 18`, and `200` otherwise.

## Knowledge check
1. How does hoisting differ between a `function` declaration and a `const` function expression?
2. What is the difference between passing `myFunc` vs. `myFunc()` into `setTimeout(..., 500)`?
3. What value does a JavaScript function return if no `return` statement executes?
4. Give two reasons why functions in JavaScript are described as "first-class values."
5. What is an IIFE, and why are IIFEs used far less often in modern ES modules?

## Quick revision
- **Function declarations** (`function f() {}`) hoist completely; **function expressions** (`const f = function() {}`) obey variable TDZ rules.
- Invoke with **`fn()`**; pass callback references **without `()`**.
- Functions return **`undefined`** unless **`return <value>`** executes, and can be stored, passed, and returned like any value.
