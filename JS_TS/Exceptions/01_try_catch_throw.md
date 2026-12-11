# 01. Exception Handling — `try`, `catch`, `throw`, and `finally`

## Learning objectives
- Intercept runtime errors gracefully using **`try...catch`** and guarantee cleanup with **`finally`**.
- Throw structured errors with **`throw new Error(...)`**, built-in error constructors (`TypeError`, `RangeError`), and **custom `Error` subclasses**.
- Rethrow unexpected errors cleanly and understand why synchronous `try...catch` misses asynchronous callbacks unless paired with **`async/await`**.

---

## 1. How `try...catch` Works

Without exception handling, an unhandled runtime error (such as invalid `JSON.parse`) crashes the entire call stack immediately. Wrapping risky operations in `try...catch` lets your code recover gracefully:

```mermaid
flowchart TD
    Try["try { riskyCode() }"] -->|"No error thrown"| Skip["Skip catch block"]
    Try -->|"Error thrown!"| Catch["catch (err) { handle(err) }"]
    Skip --> Finally["finally { cleanup() } (Always runs)"]
    Catch --> Finally
```

```javascript
function parseConfig(rawJson) {
  try {
    const config = JSON.parse(rawJson);
    return config;
  } catch (err) {
    console.error("Invalid config JSON:", err.message);
    return { port: 8000, mode: "default" }; // Safe fallback
  }
}

console.log(parseConfig("{ bad json }"));
// Logs: Invalid config JSON: Expected property name or '}' in JSON...
// Returns: { port: 8000, mode: "default" }
```

### Inside the Caught `Error` Object
Every standard JavaScript `Error` object provides three core properties:
- **`err.name`**: Constructor name (`"SyntaxError"`, `"TypeError"`, `"RangeError"`, `"Error"`).
- **`err.message`**: Human-readable error description.
- **`err.stack`**: Stack trace showing exact file and line numbers where the error originated.
- **`err.cause`** *(ES2022+)*: Original underlying error when wrapping and rethrowing (`new Error("Load failed", { cause: err })`).

*(Optional catch binding: Since ES2019, if you don't need the error details, you can omit `(err)` and write simply `try { ... } catch { ... }`.)*

---

## 2. The `finally` Block

Code inside **`finally`** **always executes** after `try` (and `catch`, if an error occurred) — even if `try` or `catch` executes a `return` statement! It is ideal for releasing locks, closing database/file handles, or resetting loading spinners:

```javascript
let isLoading = true;

function fetchCourseData() {
  try {
    console.log("Fetching course...");
    return { title: "Exceptions" };
  } catch (err) {
    console.error("Failed:", err.message);
    return null;
  } finally {
    isLoading = false; // Runs EVEN THOUGH `try` returned!
    console.log("Cleanup finished. isLoading =", isLoading);
  }
}
```
*(Critical warning: NEVER put a `return` inside `finally`! A `return` in `finally` silently overrides and discards any return value OR thrown exception from `try`/`catch`!)*

---

## 3. Throwing Custom Errors (`throw`)

Use **`throw`** to signal invalid arguments, broken invariants, or business rule failures immediately. **Always throw an `Error` object (or subclass)** instead of a plain string (`throw "bad"`) so callers get `.name`, `.message`, and `.stack`:

```javascript
function withdraw(balance, amount) {
  if (typeof amount !== "number" || Number.isNaN(amount)) {
    throw new TypeError("Withdrawal amount must be a valid number");
  }
  if (amount <= 0) {
    throw new RangeError("Withdrawal amount must be greater than 0");
  }
  if (amount > balance) {
    throw new Error("Insufficient funds");
  }
  return balance - amount;
}
```

### Common Built-In JavaScript Error Types
| Error Class | When It Occurs / When to Throw |
|---|---|
| **`Error`** | Generic application or business logic error |
| **`TypeError`** | Value has the wrong type (`null.name`, calling non-function, invalid argument type) |
| **`RangeError`** | Numeric value or length out of valid range (`new Array(-1)`, `amount <= 0`) |
| **`SyntaxError`** | Invalid JS code or invalid `JSON.parse()` input *(usually thrown by parser)* |
| **`ReferenceError`** | Reading an undeclared variable or variable in the TDZ |

### Creating a Custom Error Subclass
```javascript
class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

function validateEmail(email) {
  if (!email.includes("@")) {
    throw new ValidationError("email", "Email must contain '@'");
  }
}
```

---

## 4. Rethrowing Unknown Errors & Async Boundaries

### Catch Only What You Can Handle (Rethrow Everything Else!)
Never catch and swallow every error blindly (`catch (err) {}`). Inspect the error type with `instanceof` and **rethrow** bugs you didn't expect:

```javascript
try {
  validateEmail("invalid-email");
} catch (err) {
  if (err instanceof ValidationError) {
    console.warn(`Fix field '${err.field}': ${err.message}`);
  } else {
    throw err; // Rethrow unexpected TypeError / ReferenceError!
  }
}
```

### Important Limitation: Synchronous `try...catch` vs. Async Callbacks
`try...catch` catches errors **synchronously** within the current call stack. It **cannot** catch exceptions thrown inside a future callback like `setTimeout`:

```javascript
// ❌ BUG: `catch` finishes before `setTimeout` runs -> uncaught crash!
try {
  setTimeout(() => {
    throw new Error("Async boom!");
  }, 50);
} catch (err) {
  console.log("Never reached!");
}

// ✅ FIX: Put try/catch INSIDE async/await (or handle Promise rejections with .catch())
async function loadSafely() {
  try {
    const res = await fetch("https://example.com/api/courses");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.json();
  } catch (err) {
    console.error("Async load failed:", err.message);
  }
}
```

---

## Common mistakes
- Writing empty catch blocks `catch (e) {}` that hide real bugs (`ReferenceError`, `TypeError`) silently.
- Throwing raw strings (`throw "Invalid input"`) instead of `throw new Error("Invalid input")`, losing the stack trace and `.message`.
- Returning a value inside `finally { return fallback; }`, silently wiping out errors thrown in `try`.
- Wrapping `setTimeout(...)` or `.then(...)` callbacks in outer `try...catch` instead of using `try...catch` inside `async/await` or `.catch()`.

## Practical exercise
1. Write a `divide(a, b)` function that throws `TypeError` if either argument isn't a finite number and `RangeError` if `b === 0`, then call it inside `try...catch...finally`.
2. Create a custom `InsufficientStockError extends Error` class with an extra `available` property, catch it with `instanceof`, and rethrow any other error type.
3. Test `try { setTimeout(() => { throw new Error("oops"); }, 10); } catch (e) { console.log("caught"); }` vs. an `async` function awaiting a rejected Promise inside `try...catch` to see the difference firsthand.

## Knowledge check
1. What are the three core properties of a standard JavaScript `Error` object?
2. Why should you prefer `throw new Error("...")` over `throw "..."`?
3. Does a `finally` block still run if `try` executes a `return` statement? What happens if `finally` also has a `return`?
4. Why is it dangerous to catch all errors without rethrowing unrecognized error types?
5. Why does outer `try...catch` fail to catch an error thrown inside `setTimeout`, and how does `async/await` solve this?

## Quick revision
- Wrap risky synchronous or `await`ed calls in **`try...catch`** and use **`finally`** (without `return`) for guaranteed cleanup.
- Throw **`Error`**, **`TypeError`**, **`RangeError`**, or custom `Error` subclasses with **`throw`**.
- Handle known errors via **`instanceof`**, **rethrow (`throw err`)** unknown failures, and never swallow exceptions silently.
