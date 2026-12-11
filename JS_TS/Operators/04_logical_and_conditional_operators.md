# 04. Logical and Conditional Operators

## Learning objectives
- Combine boolean conditions with **`&&`** (AND), **`||`** (OR), and **`!`** (NOT), and understand **short-circuit value return** in JavaScript.
- Use the **Nullish Coalescing Operator (`??`)** cleanly to handle `null`/`undefined` defaults without breaking `0`, `""`, or `false`.
- Write clean **conditional (ternary) expressions (`? :`)** and pair **`?.` (optional chaining)** safely with **`??`**.

---

## 1. Logical Operators (`!`, `&&`, `||`)

### A. Logical NOT (`!`) & Double-Bang (`!!`)
`!` flips truthiness to its opposite boolean (`!true` → `false`, `!0` → `true`). Writing `!!value` (or `Boolean(value)`) converts any value explicitly into `true` or `false`.

### B. Short-Circuiting & Returning Operands (Crucial JS Rule!)
Unlike some languages where `&&` and `||` always return `true` or `false`, in JavaScript **`&&` and `||` return the actual operand value that decided the result**:

| Operator | Evaluation Rule | Example | Result |
|---|---|---|---|
| **`a && b`** | Evaluates `a`. If `a` is **falsy**, short-circuits & returns `a`. Otherwise returns `b`. | `"Book" && 42` / `0 && 42` | `42` / `0` |
| **`a || b`** | Evaluates `a`. If `a` is **truthy**, short-circuits & returns `a`. Otherwise returns `b`. | `"Book" || "Default"` / `"" || "Default"` | `"Book"` / `"Default"` |

```javascript
// Short-circuit side effects: right side ONLY runs if left side allows it!
const isLoggedIn = false;
isLoggedIn && console.log("Welcome!"); // Never logs because left is falsy

// Precedence order: `!` (highest) > `&&` > `||` (lowest)
console.log(true || false && false); // true (`&&` runs before `||`!)
```

---

## 2. Nullish Coalescing Operator (`??`) — ES2020

Because `||` falls back on **any falsy value**, using `||` for defaults breaks legitimate `0`, `""`, or `false` values! **`??`** only falls back when the left side is strictly **`null` or `undefined`**:

```javascript
const discount = 0;
const retries = null;
const customTitle = "";

console.log(discount || 10);       // ❌ 10 (overwrote 0% discount!)
console.log(discount ?? 10);       // ✅ 0  (preserves 0!)
console.log(customTitle ?? "Untitled"); // ✅ "" (preserves empty string!)
console.log(retries ?? 3);         // ✅ 3  (null triggers fallback!)
```

### Mandatory Parentheses Rule with `??`
JavaScript forbids mixing `??` directly with `&&` or `||` without explicit parentheses (`SyntaxError`) so precedence is never ambiguous:
```javascript
// const x = a || b ?? c;   // ❌ SyntaxError!
const x = (a || b) ?? c;    // ✅ Parentheses make intent clear
```

### Pairing Optional Chaining (`?.`) with `??`
Real-world API responses often have nested optional fields:
```javascript
const user = { profile: { city: "Chennai" } };
const city = user?.profile?.city ?? "Unknown City";
```
`?.` stops safely with `undefined` if `user` or `profile` is nullish (instead of crashing with `TypeError`), and `??` supplies `"Unknown City"`.

---

## 3. The Conditional (Ternary) Operator (`? :`)

The ternary operator is JavaScript's only 3-operand operator — ideal for choosing between two values inline as an **expression**:

```javascript
// Syntax: condition ? valueIfTruthy : valueIfFalsy
const spotsLeft = 3;
const badgeText = spotsLeft > 0 ? `${spotsLeft} seats open` : "Waitlist";

// Works directly inside template literals (where `if/else` statements cannot go!)
console.log(`Cohort status: ${spotsLeft > 0 ? "Open" : "Closed"}`);
```

### Ternary vs. `if...else` Readability Rules
- **Use `? :`** for short, single-level value selection (`const fee = isMember ? 0 : 499;`).
- **Avoid nested ternaries** (`a ? b : c ? d : e`) — they become unreadable quickly. Use `if / else if / else` or a small function with early `return`s instead!
- **Avoid side effects inside ternaries** (don't write `ok ? save() : logError()` as a substitute for `if (ok) { ... } else { ... }`).

---

## Common mistakes
- Expecting `"hello" && "world"` to return `true` (it returns `"world"`, the second operand!).
- Using `||` for numeric or boolean defaults (`const count = inputCount || 1;`), accidentally replacing `0` with `1` instead of using **`??`**.
- Writing `a && b ?? c` without parentheses (`SyntaxError`).
- Nesting 3 ternary operators inside one expression instead of writing a readable `if / else if / else` block.

## Practical exercise
1. Predict, then check in Node.js: `"" || "Guest"`, `"" ?? "Guest"`, `0 || 50`, `0 ?? 50`, `false && "OK"`, and `"A" && "B"`.
2. Write an expression safely reading `order?.customer?.discount ?? 0` for `order = {}` and `order = { customer: { discount: 0 } }`.
3. Convert a 4-line `if / else` assignment (`let label; if (score >= 50) label = "Pass"; else label = "Retry";`) into one clean `const label = ...` ternary expression.

## Knowledge check
1. What values do `"JS" && 100` and `null || "Fallback"` return in JavaScript?
2. Which has higher precedence: `&&` or `||`?
3. What problem does `??` solve compared to `||`?
4. Why does `const res = a || b ?? c;` throw a `SyntaxError`?
5. When should you prefer an `if...else` statement over the ternary `? :` operator?

## Quick revision
- **`&&`** and **`||`** short-circuit and return the **deciding operand value** (not necessarily a boolean); `!` and `!!` convert to boolean.
- Prefer **`??`** (paired with `?.`) over `||` for default values so `0`, `""`, and `false` are never overwritten.
- Use **ternary (`cond ? a : b`)** for clean, single-level conditional expressions, and `if / else` for multi-branch or statement logic.
