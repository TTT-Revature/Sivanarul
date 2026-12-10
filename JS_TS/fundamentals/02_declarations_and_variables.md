# 02. Declarations and Variables

## Learning objectives
- Distinguish between **declaring**, **initializing**, and **reassigning** variables in JavaScript.
- Choose correctly between **`const`**, **`let`**, and legacy **`var`**.
- Understand how `const` protects the **binding** (reference) while still allowing internal mutation of objects and arrays, and follow clean JavaScript naming conventions.

---

## 1. Declaration, Initialization, and Assignment

```javascript
let courseName;          // 1. Declaration only (value is automatically `undefined`)
courseName = "Python";   // 2. Assignment / Initialization
courseName = "JS & TS";  // 3. Reassignment

const maxStudents = 50;  // Declared AND initialized in one step (mandatory for const!)
```
- **`const`** **must** be initialized at the time of declaration (`const tax;` alone throws `SyntaxError: Missing initializer in const declaration`).

---

## 2. `const` vs. `let` vs. `var`

| Keyword | Reassignable? | Redeclarable (same scope)? | Scope | Recommendation |
|---|---|---|---|---|
| **`const`** | **No** (`TypeError`) | **No** (`SyntaxError`) | Block `{}` | **Default choice** for everything unless reassignment is needed |
| **`let`** | **Yes** | **No** (`SyntaxError`) | Block `{}` | Use for loop counters, accumulators, or values that change |
| **`var`** | **Yes** | **Yes** (silently overwrites!) | Function (or Global) | **Avoid** in modern JS (causes hoisting/scope bugs) |

```javascript
const apiUrl = "https://api.booknest.com";
// apiUrl = "http://localhost"; // ❌ TypeError: Assignment to constant variable.

let attempts = 0;
attempts += 1;                  // ✅ Allowed with let
// let attempts = 5;            // ❌ SyntaxError: Identifier 'attempts' already declared
```

---

## 3. Crucial Rule: `const` Means Constant Binding, Not Immutable Value!

A common beginner misconception is thinking `const` freezes objects or arrays forever. In fact, `const` prevents **reassigning the variable to a brand-new reference**, while properties/elements *inside* an object or array can still be modified:

```javascript
const tracks = ["Python", "SQL"];
tracks.push("JavaScript");     // ✅ Works! Same array reference, mutated contents
// tracks = ["Go"];            // ❌ TypeError: Cannot reassign const variable

const student = { name: "Arun", active: true };
student.active = false;        // ✅ Works! Property updated inside the object
// student = {};               // ❌ TypeError: Cannot reassign const variable
```
*(If you truly need shallow immutability on an object, use `Object.freeze(student)`!)*

---

## 4. Identifier Naming Rules & Conventions

### Hard Syntax Rules
- Valid characters: letters (`a–z`, `A–Z`), digits (`0–9`), underscore (`_`), and dollar sign (`$`).
- **Cannot start with a digit** (`1stUser` is invalid; `user1` is valid).
- **Cannot be a reserved keyword** (`let`, `const`, `return`, `class`, `switch`, `for`, `if`, `function`).
- **Case-sensitive** (`totalAmount` ≠ `totalamount`).

### Community Style Conventions
| Style | Used For | Examples |
|---|---|---|
| **`camelCase`** | Variables, functions, object properties | `totalPrice`, `isLoggedIn`, `getCourseById` |
| **`PascalCase`** | Classes and constructor functions | `CourseCatalog`, `OrderService` |
| **`UPPER_SNAKE_CASE`** | Fixed global/config constants known upfront | `MAX_RETRIES`, `DEFAULT_TIMEOUT_MS` |
| **`is` / `has` / `can` prefix** | Boolean variables | `isValid`, `hasDiscount`, `canEdit` |

---

## Common mistakes
- Writing `const count;` without an initial value (`SyntaxError`).
- Using `let` everywhere out of habit when `const` communicates clearly that a binding won't be reassigned.
- Assuming `const user = { role: "guest" }; user.role = "admin";` will throw an error (it succeeds because only the object binding is `const`).
- Assigning to an undeclared name (`score = 100;`) in non-strict mode, accidentally polluting `window` / `globalThis`.

## Practical exercise
1. Declare `const siteName = "BookNest"` and `let visitorCount = 1`, increment `visitorCount`, and observe the exact `TypeError` when trying to reassign `siteName`.
2. Create `const cart = ["Book A"]`, push `"Book B"` cleanly, then test `Object.freeze(cart)` in `"use strict"` mode to see how freezing differs from `const`.
3. Fix invalid variable names: `2ndPlace`, `user-name`, `let`, and `Total_Items` into idiomatic JavaScript identifiers.

## Knowledge check
1. What is the difference between variable **declaration**, **initialization**, and **reassignment**?
2. Why does `const x;` fail with a `SyntaxError`?
3. Why can you call `.push()` on a `const` array or change a property on a `const` object without getting an error?
4. Compare `let`, `const`, and `var` on reassignment and redeclaration in the same scope.
5. Which naming convention (`camelCase`, `PascalCase`, `UPPER_SNAKE_CASE`) does JavaScript use for normal variables vs. classes?

## Quick revision
- Default to **`const`**, use **`let`** only when the binding must be reassigned, and avoid **`var`**.
- **`const`** locks the variable reference — objects/arrays inside can still mutate unless frozen (`Object.freeze`).
- Name variables in descriptive **`camelCase`** (and classes in **`PascalCase`**).
