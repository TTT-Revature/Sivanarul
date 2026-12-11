# 03. Closures

## Learning objectives
- Explain what a **closure** is and how an inner function retains access to its outer lexical scope even after the outer function finishes returning.
- Build practical closure patterns: **private state encapsulation**, **function factories**, and **event/timer callbacks**.
- Avoid common closure traps: **live reference vs. snapshot**, the **`var` loop closure bug**, and unnecessary memory retention.

---

## 1. What Is a Closure?

A **closure** is formed whenever a function remembers and continues to access variables from its outer lexical scope **even after the outer function has returned and popped off the call stack**!

```javascript
function makeCounter(start = 0) {
  let count = start; // Lives inside makeCounter's lexical environment

  return function increment() {
    count += 1;      // Inner function closes over `count`!
    return count;
  };
}

const counterA = makeCounter(0);
const counterB = makeCounter(100);

console.log(counterA()); // 1
console.log(counterA()); // 2
console.log(counterB()); // 101 (completely independent closure state!)
```

```mermaid
flowchart LR
    CallA["makeCounter(0)"] --> EnvA["Closure Env A (count = 2)"]
    CounterA["counterA()"] --> EnvA
    CallB["makeCounter(100)"] --> EnvB["Closure Env B (count = 101)"]
    CounterB["counterB()"] --> EnvB
```

Notice that `makeCounter(0)` finished executing immediately, yet `counterA()` keeps `count` alive across future calls — and each call to `makeCounter()` gets its own **private, independent** closure!

---

## 2. Real-World Closure Use Cases

### 1. Data Privacy & Encapsulation (Module / Factory Pattern)
Expose controlled methods while hiding raw internal state from external tampering:

```javascript
function createWallet(initialBalance) {
  let balance = initialBalance; // Truly private — unreachable outside!

  return {
    deposit(amount) {
      if (amount > 0) balance += amount;
      return balance;
    },
    getBalance() {
      return balance;
    },
  };
}

const wallet = createWallet(500);
wallet.deposit(250);
console.log(wallet.getBalance()); // 750
console.log(wallet.balance);      // undefined (cannot mutate directly!)
```

### 2. Function Factories (Pre-Configured Behavior)
```javascript
function createLogger(prefix) {
  return (message) => console.log(`[${prefix}] ${message}`);
}

const authLog = createLogger("AUTH");
const dbLog = createLogger("DB");

authLog("User signed in");   // [AUTH] User signed in
dbLog("Connected to Atlas"); // [DB] Connected to Atlas
```

### 3. Stateful Event Handlers & Debouncing
```javascript
function setupButtonCounter(buttonId) {
  let clicks = 0; // Remembered across future clicks without polluting global scope!
  document.getElementById(buttonId)?.addEventListener("click", () => {
    clicks++;
    console.log(`Clicked ${clicks} times`);
  });
}
```

---

## 3. Two Classic Closure Pitfalls

### Pitfall 1: Closures Capture **Live Variables**, Not Frozen Snapshots
Because a closure captures a **reference** to the variable binding, if the outer variable mutates later, the closure sees the **updated** value:

```javascript
const tasks = [];

// ❌ BUG with `var`: one shared `i` across all 3 closures!
for (var i = 0; i < 3; i++) {
  tasks.push(() => console.log("var:", i));
}
tasks.forEach((fn) => fn()); // Prints: var: 3, var: 3, var: 3!

// ✅ FIX with `let`: each iteration creates a brand-new `j` binding!
const safeTasks = [];
for (let j = 0; j < 3; j++) {
  safeTasks.push(() => console.log("let:", j));
}
safeTasks.forEach((fn) => fn()); // Prints: let: 0, let: 1, let: 2!
```

### Pitfall 2: Unintentional Memory Retention
As long as a returned function (or active DOM event listener) stays reachable, variables referenced in its closure cannot be garbage-collected. Avoid capturing huge arrays or DOM nodes inside long-lived closures if only a small ID or count is needed (and call `removeEventListener` when cleaning up components).

---

## Common mistakes
- Thinking closures take a static copy of a variable at creation time (closures hold a live binding to the variable!).
- Using `var` in loops that create callbacks/event listeners, causing every callback to observe the final loop counter value.
- Trying to read a private closure variable like `wallet.balance` directly via dot notation (`undefined` — only the returned methods access it!).
- Creating redundant closures inside tight high-frequency loops holding massive temporary objects in scope unnecessarily.

## Practical exercise
1. Build a `createDiscountCalculator(rate)` factory returning a function `apply(price)` that computes `price * (1 - rate)`, and test `tenPercent = createDiscountCalculator(0.1)` and `twentyPercent = createDiscountCalculator(0.2)`.
2. Build `createOnce(fn)` using a boolean `called = false` closure variable so `fn` runs only on the very first call and ignores subsequent calls.
3. Reproduce the `for (var i = 0; i < 3; i++)` closure bug and fix it cleanly with `let`.

## Knowledge check
1. In simple terms, what is a **closure** in JavaScript?
2. Why can `counterA()` still read and increment `count` after `makeCounter()` has already returned?
3. Does calling `makeCounter()` twice share the same `count` variable or create two separate ones?
4. Does a closure capture the *value* of an outer variable at creation time, or a *live reference* to that variable?
5. How do closures enable private state (`balance`) in JavaScript without using classes?

## Quick revision
- A **closure** pairs a function with its enclosing **lexical environment**, keeping outer variables alive after the parent function returns.
- Closures power **private state encapsulation**, **function factories**, and **async/event callbacks**.
- Always use **`let`** (not `var`) in loops creating closures, and remember closures hold **live references** to outer variables.
