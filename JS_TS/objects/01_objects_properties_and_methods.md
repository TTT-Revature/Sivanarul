# 01. Objects with Properties and Methods

## Learning objectives
- Create JavaScript objects cleanly using **object literals**, **property shorthand**, and **computed property names**.
- Read, update, check, and delete properties safely with **dot (`.`) vs. bracket (`[...]`) notation**, **`Object.hasOwn()`**, **optional chaining (`?.`)**, and **nullish coalescing (`??`)**.
- Define **object methods** using ES6 shorthand, understand **`this`** binding inside methods, and copy/destructure objects without shallow-clone bugs.

---

## 1. Creating Objects & Defining Properties

An **object** is a collection of **`key: value`** pairs. Property keys are strings (or `Symbol`s), and values can be primitives, arrays, nested objects, or functions (**methods**).

```mermaid
flowchart LR
    Obj["Object (book)"] --> Props["Data Properties (title, price, author)"]
    Obj --> Methods["Methods (applyDiscount(), describe())"]
    Methods -->|"Uses 'this' to read/update"| Props
```

```javascript
const dynamicField = "isbn";
const title = "Clean JavaScript";
const price = 500;

const book = {
  title,                   // ES6 shorthand for `title: title`
  price,                   // ES6 shorthand for `price: price`
  "in-stock": true,        // Quotes needed for keys with hyphens/spaces
  [dynamicField]: "978-1", // Computed property name -> `isbn: "978-1"`
  author: {
    name: "A. Kumar",
    country: "India",
  },
};

console.log(book.title);      // "Clean JavaScript"
console.log(book.isbn);       // "978-1"
console.log(book["in-stock"]); // true
```

---

## 2. Dot vs. Bracket Notation & Safe Property Access

| Operation | Dot Notation (`obj.prop`) | Bracket Notation (`obj[expr]`) |
|---|---|---|
| **Valid keys** | Valid identifiers (`title`, `user_1`) | **Any string** (`"in-stock"`, `"1st"`), variables, or `Symbol`s |
| **Dynamic key lookup** | Not supported (`obj.key` looks up literal `"key"`) | Supported (`obj[keyName]`) |
| **Readability** | Cleaner & preferred for fixed property names | Required for dynamic or special-character keys |

### Updating, Checking, Deleting, and Optional Chaining
```javascript
const profile = {
  username: "siva_dev",
  points: 0,
  settings: { theme: "dark" },
};

// 1. Add & update properties (even on a `const` object — `const` locks the binding, not properties!)
profile.points = 120;
profile.role = "mentor";

// 2. Remove a property
delete profile.role;

// 3. Check existence safely (avoid `if (profile.points)` because `0` is falsy!)
console.log(Object.hasOwn(profile, "points")); // true (own property only, ES2022+)
console.log("toString" in profile);            // true (checks prototype chain too!)

// 4. Optional chaining (?.) + nullish coalescing (??)
const city = profile.address?.city ?? "Remote";
console.log(city); // "Remote" (no TypeError even though `address` is undefined!)
```

---

## 3. Object Methods & `this`

When a function is stored as a property on an object, it is called a **method**. Inside a regular method, **`this`** refers to the **object before the dot** at call time:

```javascript
const cartItem = {
  name: "JS Handbook",
  price: 400,
  qty: 2,

  // ES6 method shorthand (preferred!)
  subtotal() {
    return this.price * this.qty;
  },

  applyCoupon(percent) {
    this.price = this.price * (1 - percent / 100);
    return this.subtotal();
  },
};

console.log(cartItem.subtotal());       // 800
console.log(cartItem.applyCoupon(25));  // 600
```

### Watch Out: Arrow Functions & Detached Methods
1. **Never use arrow functions as object methods that need `this`**: arrow functions do **not** bind their own `this` — they inherit `this` lexically from the outer scope!
2. **Passing a method as a callback detaches `this`**:
```javascript
const logger = {
  prefix: "[BookNest]",
  logName() {
    console.log(this?.prefix);
  },
};

const detached = logger.logName;
// detached(); // `this` is undefined (strict) or global -> loses `logger`!

// Fix: bind `this` or wrap in an arrow callback
const boundLog = logger.logName.bind(logger);
boundLog(); // "[BookNest]"
```

---

## 4. Inspecting, Destructuring & Copying Objects

```javascript
const course = {
  id: "JS-201",
  title: "Objects & Methods",
  meta: { level: "Intermediate" },
};

// 1. Inspecting keys, values, and entries (own enumerable properties only)
console.log(Object.keys(course));    // ["id", "title", "meta"]
console.log(Object.values(course));  // ["JS-201", "Objects & Methods", { level: "Intermediate" }]
console.log(Object.entries(course)); // [["id", "JS-201"], ...]

// 2. Destructuring with renaming & default values
const { title: courseName, duration = "4h" } = course;
console.log(courseName, duration); // "Objects & Methods" "4h"

// 3. Shallow copy vs. Deep copy
const shallow = { ...course, title: "Updated" }; // Nested `meta` is STILL shared!
const deep = structuredClone(course);            // Nested `meta` is completely independent!

deep.meta.level = "Advanced";
console.log(course.meta.level); // "Intermediate" (untouched!)
```
*(Tip: Use `Object.freeze(config)` when you want shallow runtime immutability so accidental property edits fail silently or throw `TypeError` in strict mode.)*

---

## Common mistakes
- Writing `obj.keyName` when `keyName` is a variable (`const keyName = "price"`) — use **`obj[keyName]`** instead, otherwise JS looks for a literal property named `"keyName"`.
- Defining a method with an arrow function (`greet: () => this.name`) — `this` will **not** point to the object; always use **method shorthand (`greet() {}`)**.
- Passing `user.save` directly to `setTimeout(user.save, 500)` or a click listener without `.bind(user)` or `() => user.save()`, losing `this`.
- Checking if a property exists using `if (obj.count)` when `count` can be `0`, `""`, or `false` — use **`Object.hasOwn(obj, "count")`**!
- Assuming `{ ...obj }` or `Object.assign({}, obj)` clones nested objects deeply — nested objects still share references; use **`structuredClone(obj)`** for deep cloning.

## Practical exercise
1. Build a `student` object with `name`, a computed property `[fieldName]: value`, a nested `address` object, and safely read `student.guardian?.phone ?? "Not provided"`.
2. Add a `bankAccount` object with `owner`, `balance`, and methods `deposit(amount)` and `withdraw(amount)` using ES6 method shorthand and `this`, then test passing `bankAccount.deposit` detached vs. `.bind(bankAccount)`.
3. Clone a nested object `{ name: "Pack", tags: ["js", "ts"] }` with spread `{ ...orig }` vs. `structuredClone(orig)`, push a new tag to each copy, and observe which one mutates `orig.tags`.

## Knowledge check
1. When must you use **bracket notation (`obj[key]`)** instead of dot notation (`obj.key`)?
2. Why does `const obj = { a: 1 }; obj.a = 2;` succeed even though `obj` was declared with `const`?
3. Why should you avoid arrow functions when defining object methods that reference `this`?
4. How does `Object.hasOwn(obj, key)` differ from the `key in obj` operator?
5. What happens to nested objects when you copy an object with `{ ...obj }`, and how do you avoid shared references?

## Quick revision
- Use **object literals** with shorthand (`{ title }`), **computed keys** (`[k]: v`), and **bracket notation** for dynamic or special-character keys.
- Write methods with **ES6 shorthand (`method() {}`)** so `this` binds to the receiver object, and watch for detached callbacks (`.bind()`).
- Read nested paths safely with **`?.`** and **`??`**, check own properties with **`Object.hasOwn()`**, and deep-clone nested data with **`structuredClone()`**.
