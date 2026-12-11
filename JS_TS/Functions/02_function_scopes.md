# 02. Function Scopes

## Learning objectives
- Explain how every function call creates an isolated **function scope** for local variables and parameters.
- Trace **lexical (static) scope** and the **scope chain** across nested functions.
- Distinguish **function scope (`var`)** from **block scope (`let` / `const`)** inside functions, and understand **variable shadowing** and independent **call-stack frames**.

---

## 1. Local Function Scope

Every function creates its own private scope boundary. Variables declared inside a function (with `var`, `let`, or `const`) — as well as its parameters — exist only inside that function and cannot be read from outside:

```javascript
function computeTotal(price) {
  const taxRate = 0.18;
  const total = price + price * taxRate;
  return total;
}

console.log(computeTotal(100)); // 118
// console.log(taxRate);        // ❌ ReferenceError: taxRate is not defined
// console.log(price);          // ❌ ReferenceError: price is not defined
```

---

## 2. Lexical (Static) Scope & the Scope Chain

JavaScript uses **lexical (static) scope**: which outer variables a function can access is determined by **where the function was written in source code**, NOT where it gets called from!

```mermaid
flowchart BT
    Inner["inner() local scope (c = 3)"] -->|"looks outward"| Outer["outer() function scope (b = 2)"]
    Outer -->|"looks outward"| Global["Global / Module scope (a = 1)"]
```

```javascript
const appName = "BookNest";

function outer() {
  const track = "JavaScript";

  function inner() {
    const lesson = "Scopes";
    // Searches: inner -> outer -> global/module
    console.log(`${appName} | ${track} | ${lesson}`);
  }

  inner();
}

outer(); // "BookNest | JavaScript | Scopes"
```

### Static Lookup Proof (Written Place vs. Call Place)
```javascript
const label = "Global";

function printLabel() {
  console.log(label); // Always looks in printLabel's lexical parent (Global)!
}

function wrapper() {
  const label = "Inside Wrapper";
  printLabel();       // Called inside wrapper(), STILL prints "Global"!
}

wrapper(); // "Global"
```

---

## 3. `var` vs. `let` / `const` Inside a Function

Inside a function body:
- **`let` and `const`** obey **block scope** (`{}` inside `if`, `for`, `while`, `try/catch`).
- **`var`** ignores `{}` blocks and belongs to the **entire enclosing function**!

```javascript
function inspectScopes(flag) {
  if (flag) {
    var leaked = "I am function-scoped";
    let blocked = "I stay inside the if block";
  }

  console.log(leaked);  // ✅ "I am function-scoped"
  // console.log(blocked); // ❌ ReferenceError: blocked is not defined
}

inspectScopes(true);
```

---

## 4. Variable Shadowing & Independent Call Frames

### Shadowing
When an inner function declares a variable or parameter with the same name as an outer variable, the inner binding **shadows** the outer one inside the inner scope without modifying the outer variable:

```javascript
let status = "idle";

function runTask(status) { // Parameter `status` shadows outer `status`
  console.log("Inside:", status);
}

runTask("running");    // Inside: running
console.log(status);   // Outside: idle (unchanged!)
```

### Independent Scope Per Function Call
Each time a function is invoked (including recursive calls), JavaScript creates a **fresh local scope frame** on the call stack — separate calls never overwrite each other's local variables:

```javascript
function countdown(n) {
  if (n <= 0) return;
  console.log("Before:", n);
  countdown(n - 1);
  console.log("After:", n); // Each call remembers its own `n`!
}
countdown(3);
// Before: 3 -> Before: 2 -> Before: 1 -> After: 1 -> After: 2 -> After: 3
```

---

## Common mistakes
- Assuming a function called inside another function (`wrapper()` calling `printLabel()`) inherits `wrapper`'s local `const` variables — JavaScript uses **lexical** (definition-site) scope, not dynamic (call-site) scope!
- Accidentally shadowing an outer variable you actually meant to reassign (`const total = 0` inside an `if` or helper instead of `total += x`).
- Assigning `result = 42` inside a function *without* `let`/`const` in non-strict mode, accidentally creating a global variable instead of a function-scoped variable!
- Using `var` inside a loop inside a function expecting each iteration to stay block-scoped.

## Practical exercise
1. Create a 3-level nested function (`level1` → `level2` → `level3`) and trace which variables each inner function can read vs. which outer functions fail to read inner variables.
2. Predict the output of `printLabel()` called inside `wrapper()` (from Section 2), then run it in Node.js to confirm lexical scoping.
3. Write a function containing an `if (true)` block declaring both `var a = 1` and `let b = 2`, then log both right after the `if` block to observe `var` escaping into function scope.

## Knowledge check
1. Can outer code access a `var`, `let`, or `const` variable declared inside a function?
2. What does **lexical (static) scope** mean when resolving variables inside a function?
3. How does the **scope chain** resolve a variable name that isn't found in the current function?
4. Inside a function, how does `var` inside an `if` block behave differently from `let` or `const`?
5. What happens to outer `let count = 10` if an inner function declares `let count = 99`?

## Quick revision
- Every function call creates an isolated **local scope** for its parameters and variables.
- **Lexical scope** means inner functions search outward along the **scope chain** based on **where the function was written**, not where it was called.
- Inside functions, prefer **`const`/`let`** (block-scoped) over **`var`** (function-scoped), and watch out for accidental **shadowing** or missing declaration keywords.
