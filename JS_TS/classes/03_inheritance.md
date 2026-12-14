# 03. Inheritance (`extends` and `super`)

## Learning objectives
- Extend an existing class using **`extends`** and trace how method lookup walks the **prototype chain** (`Child.prototype -> Parent.prototype -> Object.prototype`).
- Initialize base state with **`super(...)`**, override parent methods cleanly, and invoke parent behavior with **`super.method()`**.
- Understand critical inheritance constraints (**calling `super()` before `this`**, **non-inherited `#private` fields**, **static inheritance**, and **composition vs. inheritance**).

---

## 1. Extending a Base Class (`extends`)

The **`extends`** keyword lets a **subclass (child)** inherit all prototype methods, getters/setters, and `static` members from a **superclass (parent)**:

```mermaid
flowchart BT
    Inst["ebook (instance)"] -->|"[[Prototype]]"| Sub["EBook.prototype (download, describe)"]
    Sub -->|"[[Prototype]]"| Base["Book.prototype (describe, applyDiscount)"]
    Base -->|"[[Prototype]]"| Obj["Object.prototype (toString, hasOwnProperty)"]
```

```javascript
class Book {
  constructor(title, price) {
    this.title = title;
    this.price = price;
  }

  describe() {
    return `${this.title} - ₹${this.price}`;
  }

  static comparePrice(a, b) {
    return a.price - b.price;
  }
}

class EBook extends Book {
  constructor(title, price, fileSizeMB) {
    super(title, price); // MUST be called BEFORE accessing `this`!
    this.fileSizeMB = fileSizeMB;
  }

  // Override parent method and reuse it via `super.describe()`
  describe() {
    return `${super.describe()} [PDF/EPUB, ${this.fileSizeMB}MB]`;
  }
}

const pdf = new EBook("Clean JS", 399, 12);
console.log(pdf.describe());             // "Clean JS - ₹399 [PDF/EPUB, 12MB]"
console.log(pdf instanceof EBook);       // true
console.log(pdf instanceof Book);        // true (inherits up the chain!)
console.log(EBook.comparePrice(pdf, new Book("Print", 599))); // -200 (static inherited!)
```

---

## 2. Rules for `super()` in Constructors

When writing a subclass with `extends`, keep these three rules in mind:

1. **`super(...)` MUST come before `this`:** Inside a derived `constructor()`, `this` does not exist until `super()` initializes the parent class. Reading or assigning `this.prop` before `super()` throws a **`ReferenceError`**.
2. **Omitting `constructor()`:** If your subclass doesn't need extra constructor parameters, omit `constructor()` completely — JavaScript implicitly runs `constructor(...args) { super(...args); }`.
3. **Initialization order:** Parent fields & parent `constructor` run first -> then subclass public/private fields initialize -> then the remaining lines of the subclass `constructor` execute.

```javascript
class AudioBook extends Book {
  // No constructor needed if no extra setup — inherits (title, price) automatically!
  format = "MP3";
}

const audio = new AudioBook("JS Audio", 299);
console.log(audio.title, audio.format); // "JS Audio" "MP3"
```

---

## 3. Private Fields, Built-In Subclasses & `super` Limitations

### Private `#fields` Are NOT Inherited
A subclass **cannot** access `#private` fields or `#private` methods declared on the parent class — `#` privacy belongs strictly to the lexical body of the declaring class. Expose controlled `get`ters or helper methods on the parent when subclasses need access.

### Extending Built-In Classes (`Error`, `Array`, `Map`)
Because ES6 `class extends` properly wires internal construction, you can cleanly subclass built-ins like `Error` (as seen in `Exceptions/01_try_catch_throw.md`) or `Array`:

```javascript
class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

const err = new ValidationError("email", "Invalid email format");
console.log(err instanceof ValidationError, err instanceof Error); // true true
```

---

## 4. Inheritance vs. Composition (Design Rule)

While `extends` models an **"is-a"** relationship (`EBook` *is a* `Book`, `ValidationError` *is an* `Error`), deep multi-level inheritance chains (`A -> B -> C -> D`) quickly become brittle — changing the base class breaks subclasses unexpectedly (**fragile base class problem**).

Prefer **composition** (**"has-a"**) when combining independent capabilities:

```javascript
// ✅ Composition: Order HAS a taxPolicy and a notifier (easy to swap & test!)
class FlatTax {
  compute(amount) {
    return amount * 0.18;
  }
}

class Order {
  constructor(amount, taxPolicy) {
    this.amount = amount;
    this.taxPolicy = taxPolicy;
  }

  total() {
    return this.amount + this.taxPolicy.compute(this.amount);
  }
}

const order = new Order(1000, new FlatTax());
console.log(order.total()); // 1180
```

| Use **Inheritance (`extends`)** When... | Use **Composition ("has-a")** When... |
|---|---|
| Modeling a true **"is-a"** subtype (1–2 levels deep) | Combining multiple independent behaviors (`logger`, `storage`, `taxPolicy`) |
| Extending built-ins like `Error`, `HTMLElement`, `EventTarget` | Behavior needs to be swapped dynamically at runtime |

---

## Common mistakes
- Accessing `this.x = ...` inside a subclass `constructor()` **before** calling `super(...)` — throws **`ReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor`**.
- Writing a subclass `constructor()` and forgetting to call `super()` altogether (same `ReferenceError`!).
- Trying to read a parent class's `#privateField` directly inside a subclass (`SyntaxError` — private fields are never inherited).
- Defining a parent method as an arrow field (`describe = () => {}`) and calling `super.describe()` in a subclass — throws **`TypeError`** because arrow fields live on each instance, not on `Parent.prototype`!
- Building deep 4–5 level `extends` hierarchies instead of composing small, focused helper objects.

## Practical exercise
1. Create a base class `Account` (`owner`, `balance`, `deposit(amt)`) and a subclass `SavingsAccount extends Account` adding `interestRate` and an `addInterest()` method using `super` or `this.deposit(...)`.
2. Override a `summary()` method in `SavingsAccount` that extends `super.summary()` with the interest rate, and verify `instanceof SavingsAccount` and `instanceof Account`.
3. Intentionally place `this.rate = 0.05;` above `super(owner, balance)` in a quick test to observe the exact `ReferenceError`, then fix it.

## Knowledge check
1. What does `extends` configure behind the scenes between `Child.prototype`, `Parent.prototype`, and static methods?
2. Why does JavaScript throw a `ReferenceError` if you reference `this` before `super()` in a subclass constructor?
3. If a subclass does not define a `constructor()`, how are arguments passed to the parent class?
4. Can a subclass directly read a `#privateField` defined in its parent class? Why or why not?
5. Explain the difference between **"is-a" (`extends`)** and **"has-a" (composition)**, and when composition is the safer design.

## Quick revision
- Use **`class Child extends Parent`** to inherit prototype and `static` members, and always call **`super(...)`** before using **`this`** in a subclass constructor.
- Override methods cleanly and delegate shared logic back up with **`super.method()`**; check hierarchy membership via **`instanceof`**.
- Keep inheritance shallow (1–2 levels) for true **"is-a"** types, and prefer **composition** when assembling reusable behaviors.
