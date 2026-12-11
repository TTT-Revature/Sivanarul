# 05. Arrow Functions

## Learning objectives
- Write concise **arrow function (`=>`)** syntax across zero, single, multiple parameters, **implicit returns**, and **returned object literals**.
- Explain how **lexical `this`** works inside arrow functions vs. regular `function` expressions.
- Know when to choose arrow functions (callbacks, array pipelines, inside class methods) and when **NOT** to use them (object methods, DOM `this` handlers, constructors).

---

## 1. Arrow Function Syntax Variations

Arrow functions (ES6+) provide a shorter syntax for writing function expressions:

```javascript
// 1. Multiple parameters + implicit single-expression return (no {} or `return`!)
const add = (a, b) => a + b;

// 2. Single parameter (parentheses optional, though many linters keep them)
const double = (n) => n * 2;
const triple = n => n * 3;

// 3. Zero parameters (empty parentheses required)
const getTimestamp = () => Date.now();

// 4. Multi-line block body (requires explicit `return`!)
const gradeScore = (score) => {
  if (score >= 75) return "Distinction";
  return "Pass";
};

// 5. Returning an object literal implicitly (MUST wrap `{ ... }` in parentheses `()`!)
const makeBook = (id, title) => ({ id, title });
console.log(makeBook(1, "Clean JS")); // { id: 1, title: "Clean JS" }
```

### Watch Out: Object Return Trap
Without outer parentheses `({ ... })`, JavaScript treats `{ id, title }` as a **function body block**, returning `undefined` (or throwing a `SyntaxError` for multiple properties)!

---

## 2. Arrow Functions Have Lexical `this` (Crucial!)

This is the single most important difference between regular functions and arrow functions:

| Feature | Regular `function` | Arrow Function `=>` |
|---|---|---|
| **`this` binding** | **Dynamic:** depends on *how* it was called (`obj.fn()`, `new Fn()`, `call()`) | **Lexical:** inherits `this` permanently from the surrounding outer scope where it was defined! |
| **`arguments` object** | Has its own `arguments` | **No `arguments`** (inherits outer or use `...rest`) |
| **Constructable with `new`?** | Yes (`new Person()`) | **No** (`TypeError: Fn is not a constructor`) |
| **Hoisting** | Declarations hoist fully | Never hoisted as declarations (stored in `const`/`let` -> TDZ) |

### Where Lexical `this` Saves You (Callbacks Inside Methods!)
```javascript
const timerService = {
  label: "BookNest Sync",
  start() {
    // ✅ Arrow callback inherits `this` from `start()` -> `this` IS `timerService`!
    setTimeout(() => {
      console.log(`Started: ${this.label}`);
    }, 100);

    // ❌ Regular `function()` callback would rebind `this` to global/undefined!
  },
};
timerService.start(); // "Started: BookNest Sync"
```

---

## 3. When NOT to Use Arrow Functions

Because arrow functions **do not bind their own `this`**, avoid them in these four cases:

1. **Object methods that need `this`:**
   ```javascript
   const course = {
     title: "Arrow Functions",
     // ❌ BAD: `this` comes from outer module/global scope, NOT `course`!
     describeWrong: () => `Course: ${this.title}`,
     // ✅ GOOD: Regular method shorthand binds `this` to `course`
     describeRight() {
       return `Course: ${this.title}`;
     },
   };
   ```
2. **DOM event listeners that read `this` (`this.classList`):** Use a regular `function` OR accept the `event` parameter and use **`event.currentTarget`** with an arrow function (`btn.addEventListener("click", (e) => e.currentTarget.classList.toggle("active"))`)!
3. **Constructor functions (`new`) & prototype methods:** Arrow functions cannot be instantiated with `new` and lack `.prototype`.
4. **Functions relying on `.call()`, `.apply()`, or `.bind()` to swap `this`:** Those methods are ignored on arrow functions because lexical `this` is locked permanently.

---

## 4. Ideal Places for Arrow Functions

- **Array callbacks:** `prices.map((p) => p * 1.18)`, `items.filter((x) => x.inStock)`
- **Promise chains & timers:** `.then((res) => res.json())`, `setTimeout(() => closeToast(), 3000)`
- **Inside class/object methods** when callbacks must preserve the parent object's `this`!

---

## Common mistakes
- Writing `const getUser = () => { name: "Siva" };` without wrapping `({ name: "Siva" })` (returns `undefined`!).
- Writing `{ count: 0, increment: () => { this.count++; } }` as an object method (`this` is NOT the object!).
- Writing `const fn = (a, b) => { a + b };` forgetting `return` inside curly braces `{ ... }` (returns `undefined`!).
- Trying to use `arguments` inside `const sum = () => arguments` instead of `const sum = (...nums) => ...`.

## Practical exercise
1. Rewrite `function multiply(a, b) { return a * b; }` and `function makePair(x, y) { return { x: x, y: y }; }` as concise one-line arrow functions using implicit returns.
2. Create an object `counter = { value: 0, delayedAdd() { setTimeout(() => { this.value += 1; console.log(this.value); }, 50); } }` and compare what happens if you change the `setTimeout` arrow callback into a regular `function ()`!
3. Try reading `arguments` inside an arrow function vs. using `(...args)` rest parameters.

## Knowledge check
1. When must an arrow function use an explicit `return` keyword, and when is return implicit?
2. Why does `const mk = (id) => { id };` fail to return an object, and how do you fix it?
3. What does **"lexical `this`"** mean for arrow functions?
4. Why should you avoid arrow functions as top-level methods on an object literal like `user = { name: "Arun", greet: () => this.name }`?
5. Can an arrow function be invoked with `new` or bind its own `arguments` object?

## Quick revision
- Arrow functions (`=>`) give clean syntax for callbacks and pipelines, supporting **implicit returns** and **`({ ... })`** object returns.
- Arrow functions capture **lexical `this`** from their surrounding scope and have **no `arguments`** or **`new`** constructor behavior.
- Use **arrow functions** for callbacks/array methods; use **regular method syntax (`method() {}`)** on objects and prototypes.
