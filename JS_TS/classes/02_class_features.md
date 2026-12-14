# 02. Class Features

## Learning objectives
- Declare **public instance fields** and **arrow method fields** directly in a class body, and understand their memory and `super` tradeoffs vs. prototype methods.
- Enforce true runtime encapsulation with **private fields (`#field`)**, **private methods (`#helper()`)**, and **brand checks (`#field in obj`)**.
- Implement class-level helpers and setup using **`static` properties/methods**, **`static {}` initialization blocks**, **`get`/`set` accessors**, and **computed member names**.

---

## 1. Public Class Fields & Arrow Method Fields

Modern JavaScript (ES2022+) allows declaring **public instance properties directly in the class body**, without assigning everything inside `constructor()`:

```javascript
class Ticket {
  status = "open";       // Public instance field (fresh per instance!)
  tags = [];             // Safe: each Ticket gets its OWN array!

  constructor(title) {
    this.title = title;
  }

  // Arrow class field: locks `this` permanently to this Ticket instance!
  close = () => {
    this.status = "closed";
    return `${this.title} -> ${this.status}`;
  };
}

const t1 = new Ticket("Fix login");
const detachedClose = t1.close;
console.log(detachedClose()); // "Fix login -> closed" (`this` stays bound!)
```

### Prototype Method vs. Arrow Field
| Aspect | Prototype Method (`close() {}`) | Arrow Field (`close = () => {}`) |
|---|---|---|
| **Memory** | Shared once on `Ticket.prototype` | **New function created per instance** |
| **`this` when detached** | `undefined` unless `.bind()` is used | **Always bound** to the instance (ideal for event callbacks) |
| **Subclass `super.close()`** | Works seamlessly | **Not on prototype** — `super.close()` fails! |

---

## 2. True Privacy: `#` Private Fields & Private Methods

Historically, developers prefixed properties with `_balance` as a *polite convention* — nothing stopped external code from reading or mutating `obj._balance`. Prefixing a member with **`#`** enforces **hard runtime privacy** inside the class:

```javascript
class BankAccount {
  #balance = 0; // MUST be declared in the class body first!
  #transactions = [];

  constructor(owner, initialDeposit = 0) {
    this.owner = owner;
    if (initialDeposit > 0) this.deposit(initialDeposit);
  }

  #record(type, amount) {
    this.#transactions.push({ type, amount });
  }

  deposit(amount) {
    if (amount <= 0) throw new RangeError("Deposit must be positive");
    this.#balance += amount;
    this.#record("CREDIT", amount);
  }

  get balance() {
    return this.#balance;
  }

  // Brand check: safely verify if `other` is a genuine BankAccount instance
  static isAccount(other) {
    return #balance in other;
  }
}

const acc = new BankAccount("Siva", 1000);
acc.deposit(500);
console.log(acc.balance);                 // 1500
console.log(BankAccount.isAccount(acc));  // true
console.log(BankAccount.isAccount({}));   // false

// acc.#balance;        // ❌ SyntaxError: Private field '#balance' must be declared in an enclosing class
// console.log(acc["#balance"]); // undefined (not a string key!)
```
*(Key rule: Every `#privateField` must be declared directly inside the class body — you cannot invent a new `this.#x = 1` dynamically inside `constructor()` without declaring `#x;` above.)*

---

## 3. `static` Members & `static {}` Initialization Blocks

**`static`** properties and methods belong to the **class constructor itself**, not to instances — ideal for factory constructors, constants, and utilities:

```javascript
class Course {
  static platform = "BookNest";
  static #nextId = 100;
  static defaultCurrency;

  // Static initialization block (ES2022+): runs ONCE when the class is evaluated!
  static {
    const envCurrency = "INR";
    Course.defaultCurrency = envCurrency;
  }

  constructor(title) {
    this.id = ++Course.#nextId;
    this.title = title;
  }

  static fromJSON(jsonStr) {
    const data = JSON.parse(jsonStr);
    return new Course(data.title);
  }
}

const c1 = Course.fromJSON('{"title":"Async JS"}');
console.log(c1.id, c1.title, Course.defaultCurrency); // 101 "Async JS" "INR"
// c1.fromJSON(...); // ❌ TypeError: c1.fromJSON is not a function (call on `Course`, not `c1`!)
```

---

## 4. Computed Names, Accessors & Member Cheat Sheet

Classes also support **`get` / `set` accessors** and **computed property/method names** (`[expr]`):

```javascript
const summaryKey = "toLabel";

class Tag {
  #name;
  constructor(name) {
    this.#name = name.trim();
  }
  get name() {
    return this.#name;
  }
  // Customize Object.prototype.toString.call(tag) output:
  get [Symbol.toStringTag]() {
    return "Tag";
  }
  [summaryKey]() {
    return `#${this.#name}`;
  }
}

const t = new Tag("  es2022  ");
console.log(t.toLabel());               // "#es2022"
console.log(Object.prototype.toString.call(t)); // "[object Tag]"
```

| Syntax | Belongs To | Accessible Outside? | Shared Across Instances? |
|---|---|---|---|
| `title = "JS"` | Instance | Yes | Value initialized per instance |
| `#secret = 42` | Instance | **No (Class only)** | Private slot per instance |
| `save() {}` | `Class.prototype` | Yes | **Yes** (single shared function) |
| `onSave = () => {}` | Instance | Yes | No (new bound arrow per instance) |
| `get prop()` / `set prop(v)` | `Class.prototype` | Yes | **Yes** (accessor descriptor) |
| `static util() {}` | Class constructor | Yes (`Class.util()`) | Class-level |
| `static #cache = new Map()` | Class constructor | **No (Class only)** | Class-level |

---

## Common mistakes
- Calling a `static` method on an instance (`const c = new Course("JS"); c.fromJSON(...)`) -> **`TypeError: c.fromJSON is not a function`**; static members live on **`Course`**, not `c`.
- Assigning `this.#count = 0` inside `constructor()` without declaring **`#count;`** at the top of the class body (`SyntaxError`).
- Confusing `_internal` (naming convention only — still publicly editable) with **`#internal`** (true runtime privacy).
- Using arrow fields (`fn = () => {}`) for every class method by habit, wasting per-instance memory and preventing subclass `super.fn()` calls.
- Trying to access a private field via bracket syntax (`obj["#balance"]`) — `#balance` is not a string property on the object.

## Practical exercise
1. Build a `Counter` class with `#value = 0`, public `increment()`, `get value()`, and an arrow field `reset = () => { this.#value = 0; }`. Pass `counter.reset` as a standalone function reference and confirm `this` remains bound.
2. Add a `static fromRange(start, end)` factory method and a `static { ... }` block to a `Range` class, and verify `Range.fromRange` works while `instance.fromRange` does not.
3. Add a `static isCounter(obj)` method using `#value in obj` brand checking and test it with both a `Counter` instance and a fake `{ value: 0 }` object.

## Knowledge check
1. How does `#field` privacy differ from prefixing a property with `_field`?
2. Why must every `#privateField` be declared inside the class body before being assigned in `constructor()`?
3. What is the difference between a regular prototype method (`save() {}`) and an arrow field (`save = () => {}`) in memory usage and `this` binding?
4. Where do `static` properties and methods live, and why are `static { ... }` blocks useful?
5. How does `#field in obj` perform a safer type check than inspecting public properties like `"balance" in obj`?

## Quick revision
- Use **public fields (`x = 1`)** for clean default instance state and **arrow fields (`fn = () => {}`)** selectively when a method must stay bound as a callback.
- Use **`#field`** and **`#method()`** for true runtime privacy and **`#field in obj`** for reliable brand checks.
- Use **`static`** members and **`static { ... }`** blocks for class-wide constants, factories, and one-time initialization.
