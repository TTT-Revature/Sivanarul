# 01. Syntax and Comments

## Learning objectives
- Understand core **JavaScript syntax rules**: case sensitivity, statements vs. expressions, curly-brace `{}` blocks, semicolons, and **Automatic Semicolon Insertion (ASI)**.
- Recognize what `"use strict"` enables and why modern modules run in strict mode by default.
- Write clean **single-line (`//`)**, **multi-line (`/* ... */`)**, and **JSDoc (`/** ... */`)** comments effectively.

---

## 1. Core JavaScript Syntax Rules

JavaScript syntax defines the grammar rules the JS engine (V8 in Chrome/Node.js, SpiderMonkey in Firefox) expects when parsing source code:

```javascript
// Statements perform actions; expressions evaluate to values
const courseTitle = "JavaScript Fundamentals";
const moduleCount = 5 + 4; // 5 + 4 is an expression producing 9

if (moduleCount > 0) {
  console.log(courseTitle);
}
```

### Key Syntax Rules
1. **Case-sensitive:** `userName`, `username`, and `USERNAME` are three completely distinct identifiers (`Console.log` throws a `ReferenceError` because the built-in global is `console`).
2. **Code blocks use `{}` (unlike Python indentation!):** Indentation (conventionally **2 spaces** in JS/TS) improves readability, while curly braces `{ ... }` actually define block boundaries for `if`, loops, and functions.
3. **Whitespace & line breaks:** Extra spaces and blank lines outside strings/keywords are ignored, letting you format long method chains cleanly across lines.

---

## 2. Semicolons and Automatic Semicolon Insertion (ASI)

JavaScript statements are terminated by semicolons `;`. If you omit `;`, the parser tries to insert them automatically (**ASI**) at line breaks — **most of the time**, but ASI has dangerous traps!

### Trap 1: `return` Followed by a Line Break
```javascript
// ❌ BUG: ASI inserts a semicolon right after `return`!
function getBook() {
  return
  {
    title: "Clean JS"
  };
}
console.log(getBook()); // undefined (NOT the object!)

// ✅ FIX: Put the opening brace on the SAME line as `return`
function getBookFixed() {
  return {
    title: "Clean JS"
  };
}
```

### Trap 2: Lines Starting with `[` or `(` Without a Previous Semicolon
```javascript
// ❌ BUG without semicolons: JS reads this as `const a = 1[1, 2].forEach(...)`!
const a = 1
[1, 2].forEach((n) => console.log(n)) // TypeError!

// ✅ FIX: Terminate statements consistently with semicolons
const b = 1;
[1, 2].forEach((n) => console.log(n));
```
**Best practice:** Always use explicit semicolons `;` consistently (or configure Prettier/ESLint across your project).

---

## 3. Strict Mode (`"use strict";`)

Adding `"use strict";` at the top of a script (or function) opts into stricter parsing so silent JavaScript mistakes throw immediate errors instead of hiding bugs:
- Assigning to an undeclared variable throws a **`ReferenceError`** instead of silently creating a global variable.
- Duplicate parameter names (`function sum(a, a) {}`) throw a **`SyntaxError`**.
- Note: **ES Modules (`import`/`export`) and `class` bodies automatically run in strict mode** without writing `"use strict";`.

---

## 4. Comments in JavaScript

Comments are ignored during execution and help teammates understand **why** code exists:

### 1. Single-Line Comments (`//`)
```javascript
// Retry failed API requests up to 3 times
const maxRetries = 3;
const port = 8000; // Local dev server port (inline comment)
```

### 2. Multi-Line / Block Comments (`/* ... */`)
```javascript
/*
  Calculate late-fee penalty only when an invoice
  is more than 7 days past its due date.
*/
const gracePeriodDays = 7;
```
*(Important: Block comments CANNOT be nested! Placing `/*` inside another `/* ... */` ends at the first `*/` and causes a `SyntaxError`.)*

### 3. JSDoc Comments (`/** ... */`)
Editors like VS Code read JSDoc comments to display parameter hints and return types:
```javascript
/**
 * Formats a course price in INR.
 * @param {number} amount - Base fee in rupees.
 * @returns {string} Formatted currency string.
 */
function formatFee(amount) {
  return `₹${amount.toFixed(2)}`;
}
```

---

## Common mistakes
- Putting a newline right after `return` before `{ ... }` (ASI returns `undefined`!).
- Using `#` for comments (Python uses `#`; JavaScript uses `//` and `/* ... */` — `#` is reserved for private class fields like `#balance`!).
- Nesting `/* outer /* inner */ outer */` block comments (causes a syntax error after the first `*/`).
- Writing noisy comments that restate obvious syntax (`i++; // increment i`) instead of explaining non-obvious business constraints.

## Practical exercise
1. Run `node` in your terminal (or Browser Console) and test `getBook()` with a newline after `return` vs. `{` on the same line to see ASI return `undefined`.
2. Enable `"use strict";` in a test snippet and try `x = 10;` without `let`/`const`/`var` — observe the `ReferenceError` that non-strict mode would have hidden.
3. Write a function documented with a JSDoc `/** ... */` block and hover over a call to it in VS Code to preview IntelliSense hints.

## Knowledge check
1. Are curly braces `{}` or indentation responsible for defining code blocks in JavaScript?
2. What is **Automatic Semicolon Insertion (ASI)**, and why does `return` followed by a newline + `{` break?
3. What syntax does JavaScript use for single-line, multi-line, and documentation comments?
4. Name two errors `"use strict";` catches that sloppy mode silently ignores.
5. Can you nest a `/* ... */` block comment inside another `/* ... */` block comment?

## Quick revision
- JavaScript is **case-sensitive**, uses **`{}`** for blocks, and recommends consistent **semicolons `;`** to avoid ASI traps.
- Use **`"use strict";`** (automatic in ES modules) to catch accidental globals and silent errors early.
- Use **`//`** for single-line comments, **`/* ... */`** for multi-line blocks, and **`/** ... */`** for JSDoc.
