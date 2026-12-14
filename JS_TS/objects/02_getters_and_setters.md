# 02. Getters and Setters (`get` and `set` Methods)

## Learning objectives
- Define **accessor properties** (`get` and `set`) in object literals and ES6 `class`es to compute derived values and validate assignments seamlessly.
- Distinguish **data properties** from **accessor properties**, including read-only (`get`-only) and dynamic accessors via **`Object.defineProperty()`**.
- Prevent **infinite recursion crashes**, understand how `{ ...obj }` and `JSON.stringify()` interact with getters, and choose cleanly between **`get`/`set`** and **regular methods**.

---

## 1. What Are Getters and Setters?

JavaScript objects support two kinds of properties:
- **Data properties**: store a plain value directly (`title: "JS"`).
- **Accessor properties**: execute a **`get`** function when read (`obj.prop`) and a **`set`** function when assigned (`obj.prop = value`), using **normal property syntax (no `()`!)**.

```mermaid
flowchart LR
    Read["Reading: obj.fullName"] -->|"Invokes automatically"| Get["get fullName() { ... }"]
    Write["Writing: obj.fullName = 'A B'"] -->|"Invokes automatically"| Set["set fullName(val) { ... }"]
```

```javascript
const user = {
  firstName: "Ananya",
  lastName: "Rao",

  // Getter: looks like a property, runs like a function!
  get fullName() {
    return `${this.firstName} ${this.lastName}`;
  },

  // Setter: intercepts assignment and updates underlying fields
  set fullName(value) {
    const parts = String(value).trim().split(/\s+/);
    if (parts.length < 2) {
      throw new Error("Please provide both first and last name");
    }
    [this.firstName, this.lastName] = parts;
  },
};

console.log(user.fullName);     // "Ananya Rao" (Notice: NO parentheses!)
user.fullName = "Karthik Nair"; // Triggers `set fullName("Karthik Nair")`
console.log(user.firstName);    // "Karthik"
console.log(user.lastName);     // "Nair"
```

---

## 2. Validation & Avoiding the Infinite Recursion Trap

### Crucial Pitfall: Never Assign `this.prop` Inside `set prop()`!
If a getter or setter accesses **its own property name** on `this`, it triggers itself recursively until JavaScript crashes with `RangeError: Maximum call stack size exceeded`:

```javascript
const broken = {
  set age(val) {
    // ❌ BUG: `this.age = val` calls `set age(val)` again endlessly!
    this.age = val;
  },
};
```

### The Fix: Separate Backing Storage (`_prop` in Objects, `#prop` in Classes)
In object literals, store raw state under a separate backing key (commonly prefixed with `_`). In modern ES6 `class`es, use a **truly private `#field`** so outside code can only go through your getter/setter:

```javascript
class Product {
  #price; // Private backing field (inaccessible outside the class!)

  constructor(name, price) {
    this.name = name;
    this.price = price; // Calls `set price(price)` automatically!
  }

  get price() {
    return this.#price;
  }

  set price(value) {
    if (typeof value !== "number" || value < 0) {
      throw new RangeError("Price must be a non-negative number");
    }
    this.#price = value;
  }

  // Read-only computed getter (no `set formattedPrice`!)
  get formattedPrice() {
    return `₹${this.#price.toFixed(2)}`;
  }
}

const book = new Product("TypeScript Guide", 499);
console.log(book.formattedPrice); // "₹499.00"
book.price = 550;                 // Validated via setter ✅
// book.price = -10;              // ❌ Throws RangeError
```

---

## 3. Read-Only, Write-Only & `Object.defineProperty()`

- **Read-only property (`get` without `set`)**: reading returns the computed value; assigning to it is ignored in sloppy mode and throws a **`TypeError`** in strict mode / ES Modules (`book.formattedPrice = "₹0"` fails!).
- **Write-only property (`set` without `get`)**: assigning runs the setter; reading returns `undefined` (rare, occasionally used for audit sinks or normalized inputs).

### Adding Accessors Dynamically with `Object.defineProperty()`
You can attach a getter/setter to an existing object (or inspect descriptors with `Object.getOwnPropertyDescriptor()`):

```javascript
const order = { _qty: 2, unitPrice: 300 };

Object.defineProperty(order, "total", {
  get() {
    return this._qty * this.unitPrice;
  },
  enumerable: true,   // Appears in Object.keys() and JSON.stringify()
  configurable: true, // Can be deleted or redefined later
});

console.log(order.total); // 600
order._qty = 3;
console.log(order.total); // 900 (Always stays in sync!)
```
*(Note: A single property descriptor cannot mix data keys (`value`, `writable`) with accessor keys (`get`, `set`) — doing so throws `TypeError: Invalid property descriptor`.)*

---

## 4. `get` / `set` Accessors vs. Regular Methods

| Criterion | Accessor (`get` / `set`) | Regular Method (`fn()`) |
|---|---|---|
| **Syntax** | `obj.fullName` / `obj.age = 25` | `obj.getFullName()` / `obj.setAge(25)` |
| **Arguments** | Getter takes **0**; Setter takes **exactly 1** | **0 or more** parameters |
| **Best suited for** | Lightweight derived fields, input validation, lazy aliases | Expensive calculations, async work (`Promise`), multi-arg updates, side effects / I/O |
| **Spread `{ ...obj }`** | Evaluates getter once and copies a **static value** (drops getter!) | Copies the function reference |
| **`JSON.stringify()`** | Included on object literals; **omitted on `class` getters** (non-enumerable!) | Always omitted (functions aren't JSON) |

### Watch Out: Spread Copying & `class` Serialization
```javascript
const src = {
  n: 5,
  get doubled() {
    return this.n * 2;
  },
};

// 1. Spread evaluates `src.doubled` ONCE and turns it into a plain data property!
const copy = { ...src };
copy.n = 10;
console.log(copy.doubled); // 10 (NOT 20 — `copy.doubled` is no longer a getter!)

// 2. Class getters live on the prototype and are NON-enumerable:
const item = new Product("JS Notes", 250);
console.log(JSON.stringify(item)); // `{"name":"JS Notes"}` (`price` and `formattedPrice` omitted!)
```
*(To serialize class getters into JSON, implement a custom `toJSON()` method returning `{ name: this.name, price: this.price }`.)*

---

## Common mistakes
- Calling a getter with parentheses like `user.fullName()` — getters are accessed as properties (`user.fullName`); calling `()` throws **`TypeError: user.fullName is not a function`**.
- Writing `this.age = val` inside `set age(val)` instead of `this._age = val` or `this.#age = val`, triggering **`RangeError: Maximum call stack size exceeded`**.
- Putting heavy loops, network requests, or unexpected mutations inside a `get` accessor (callers expect reading `obj.prop` to be fast, synchronous, and side-effect-free).
- Copying an object containing getters via `{ ...obj }` or `Object.assign({}, obj)` and expecting the getter logic to survive in the clone (only the snapshot value is copied!).
- Expecting `JSON.stringify(classInstance)` or `Object.keys(classInstance)` to include `class` `get` properties (they are non-enumerable on the prototype unless exposed via `toJSON()`).

## Practical exercise
1. Create a `rectangle` object literal with `width`, `height`, a read-only `get area()`, and a `get perimeter()` that update automatically whenever `width` or `height` changes.
2. Write a `class Temperature` storing `#celsius` privately, with `get celsius()`, `set celsius(c)` (rejecting anything below `-273.15` absolute zero with a `RangeError`), and `get fahrenheit()` / `set fahrenheit(f)` converting cleanly in both directions.
3. Spread an object literal containing a `get` property into `{ ...orig }`, mutate the backing field on the clone, and verify why the cloned property stopped recomputing.

## Knowledge check
1. How does accessing a `get` property differ in syntax from calling a normal object method?
2. Why does writing `this.score = val` inside `set score(val)` crash with a stack overflow, and how do `_score` or `#score` fix it?
3. What happens when you try to assign a value to a property that defines only a `get` accessor (no `set`) in strict mode?
4. When should you prefer a regular method (`calculateReport()`) over a `get` accessor (`get report()`)?
5. Why are getters on an ES6 `class` missing from `JSON.stringify(instance)`, and what happens to getters when you spread an object literal `{ ...obj }`?

## Quick revision
- Use **`get prop()`** and **`set prop(val)`** to expose computed properties and validated assignments behind clean property syntax (`obj.prop`).
- Always store backing data in a separate **`#privateField`** (classes) or **`_prop`** (objects) — never read/assign the accessor's own name on `this`.
- Prefer **regular methods** for expensive, multi-argument, side-effecting, or async operations, and remember that `{ ...obj }` flattens getters into static values.
