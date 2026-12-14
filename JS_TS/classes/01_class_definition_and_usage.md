# 01. Class Definition and Usage

## Learning objectives
- Define reusable object blueprints using **ES6 `class` declarations** and **class expressions**, and instantiate objects with **`new`** and **`constructor()`**.
- Explain how **`new ClassName()`** builds instances, links them to **`ClassName.prototype`**, and supports **fluent method chaining (`return this`)**.
- Contrast `class` syntax with regular constructor functions (**TDZ / no hoisting**, **strict mode by default**, and requiring **`new`**).

---

## 1. Declaring and Instantiating a Class

A **`class`** is a blueprint for creating multiple objects that share the same structure and behavior. Under the hood, ES6 classes provide cleaner, safer syntax over JavaScript's prototype system.

```mermaid
flowchart LR
    Cls["class Book (Blueprint)"] -->|"new Book(...)"| Inst["Instance { title, price }"]
    Inst -->|"Delegates methods via prototype"| Proto["Book.prototype (describe, applyDiscount)"]
```

```javascript
// 1. Class Declaration (PascalCase by convention!)
class Book {
  constructor(title, price) {
    this.title = title;
    this.price = price;
  }

  // Note: NO `function` keyword and NO commas between class methods!
  describe() {
    return `${this.title} (₹${this.price})`;
  }
}

// Instantiate objects using `new`
const jsBook = new Book("JavaScript Deep Dive", 599);
const tsBook = new Book("TypeScript Basics", 499);

console.log(jsBook.describe());            // "JavaScript Deep Dive (₹599)"
console.log(tsBook.title);                 // "TypeScript Basics"
console.log(jsBook instanceof Book);       // true
console.log(typeof Book);                  // "function" (classes are special constructor functions!)
```

### Class Expressions
Like functions, classes can also be stored inside variables (anonymous or named):
```javascript
const Session = class {
  constructor(user) {
    this.user = user;
  }
  greet() {
    return `Active session: ${this.user}`;
  }
};

console.log(new Session("Ananya").greet()); // "Active session: Ananya"
```

---

## 2. How `constructor()` and `new` Work

When you execute `new Book("JavaScript Deep Dive", 599)`, JavaScript performs four steps automatically:
1. Creates a brand-new empty object `{}`.
2. Links that object's internal prototype (`[[Prototype]]`) to `Book.prototype`.
3. Executes `constructor(...args)` with **`this`** bound to the new object.
4. Returns `this` automatically (unless `constructor` explicitly returns a different object).

*(If you omit `constructor()`, JavaScript provides an empty default `constructor() {}` automatically. A class can only have **one** `constructor`.)*

---

## 3. Instance Methods, Method Chaining & Strict Mode

Methods written inside a class body are stored **once** on `ClassName.prototype` and shared across every instance — saving memory compared to creating duplicate functions inside every object.

```javascript
class Cart {
  constructor() {
    this.items = [];
  }

  add(item) {
    this.items.push(item);
    return this; // Returning `this` enables fluent method chaining!
  }

  count() {
    return this.items.length;
  }
}

const cart = new Cart().add("Notebook").add("Pen");
console.log(cart.count()); // 2
```

### Watch Out: Strict Mode & Detached Methods
Code inside a `class` body **always executes in strict mode**. If you pass a prototype method as a standalone callback without its object, `this` becomes **`undefined`** (throwing a `TypeError` when accessing `this.prop`):

```javascript
class Notifier {
  constructor(prefix) {
    this.prefix = prefix;
  }
  send(msg) {
    return `${this.prefix}: ${msg}`;
  }
}

const alertBox = new Notifier("[INFO]");
const detached = alertBox.send;
// detached("Saved"); // ❌ TypeError: Cannot read properties of undefined (reading 'prefix')

// ✅ Fix: bind `this` or wrap in an arrow function
const boundSend = alertBox.send.bind(alertBox);
console.log(boundSend("Saved")); // "[INFO]: Saved"
```

---

## 4. `class` vs. Function Declarations

| Feature | `function Person() {}` | `class Person {}` |
|---|---|---|
| **Hoisting** | Hoisted (can call before declaration) | **Not hoisted** (TDZ -> `ReferenceError` before definition) |
| **Calling without `new`** | Allowed (runs as plain function) | **Throws `TypeError`** (must use `new`) |
| **Strict mode** | Optional (`"use strict"`) | **Always strict mode** inside class body |
| **Prototype methods enumerable?** | Yes (unless configured otherwise) | **No** (skipped by `for...in` and `Object.keys()`) |

---

## Common mistakes
- Calling `Book("JS", 499)` without **`new`** — throws **`TypeError: Class constructor Book cannot be invoked without 'new'`**.
- Using a `class` above the line where it is declared (`new User()` before `class User {}`) — unlike function declarations, classes stay in the **Temporal Dead Zone (TDZ)** and throw `ReferenceError`.
- Putting commas `,` between methods inside `class { a() {}, b() {} }` (`SyntaxError` — classes are NOT object literals).
- Defining two `constructor()` methods in the same class (`SyntaxError: A class may only have one constructor`).
- Passing `obj.method` directly to `setTimeout(obj.method, 100)` or a DOM click handler without `.bind(obj)` or `() => obj.method()`, losing `this`.

## Practical exercise
1. Create a `Course` class with `constructor(code, title, fee = 0)` and a `summary()` method, instantiate two courses with `new`, and verify `instanceof Course`.
2. Build a `QueryBuilder` class with `.select(field)`, `.limit(n)`, and `.build()` methods using `return this` for method chaining.
3. Test calling `Course("JS", "Intro")` without `new`, and test detaching `course.summary` into a variable and invoking it to observe strict-mode `this` behavior.

## Knowledge check
1. What four steps happen under the hood when you call `new Book("JS", 500)`?
2. Why does `typeof Book` evaluate to `"function"` in JavaScript?
3. What happens if you instantiate a `class` above its declaration line, and why?
4. Why do prototype methods in a `class` save memory compared to creating functions inside a factory object?
5. Why does detaching `const fn = instance.method; fn()` set `this` to `undefined` inside a `class` method?

## Quick revision
- Define blueprints with **`class Name { constructor(...) {} method() {} }`** (no commas between methods) and instantiate strictly with **`new`**.
- Classes are **not hoisted (TDZ)**, run in **strict mode**, store shared methods on **`Name.prototype`**, and check membership with **`instanceof`**.
- Return **`this`** for fluent chaining, and use **`.bind(instance)`** or an arrow wrapper when passing methods as callbacks.
