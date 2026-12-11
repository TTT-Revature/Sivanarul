# 01. Assignment Operators

## Learning objectives
- Assign and update variables cleanly using **`=`** and **compound arithmetic assignment operators** (`+=`, `-=`, `*=`, `/=`, `%=`, `**=`).
- Use modern ES2021 **logical assignment operators** (**`&&=`**, **`||=`**, **`??=`**) safely, especially distinguishing `||=` from `??=`.
- Recognize assignment **right-to-left associativity**, chaining pitfalls, and concise **destructuring assignment**.

---

## 1. Basic Assignment (`=`) and Chaining

The `=` operator evaluates the **right-hand expression** and stores its result in the **left-hand variable** (never confuse `=` assignment with `===` equality check!):

```javascript
const baseFee = 500;
let total = baseFee + 90; // Evaluates 590, then assigns to `total`
```

### Right-to-Left Associativity & Chained Assignment Trap
Assignment evaluates **right-to-left** and returns the assigned value:
```javascript
let a, b;
a = b = 10; // b = 10 evaluates to 10, then a = 10

// ❌ DANGEROUS TRAP: `let x = y = 10;` without declaring `y`!
function testLeak() {
  let x = y = 10; // `y` is NOT declared by `let` -> leaks global variable (or ReferenceError in strict mode)!
}
```
Always declare every variable explicitly on its own line (`const x = 10; const y = 10;`).

---

## 2. Compound Arithmetic & String Assignments

Compound operators perform an operation on the variable's current value and store the result back in one step:

| Operator | Equivalent To | Example (`let n = 10`) | Result |
|---|---|---|---|
| `+=` | `n = n + x` | `n += 5` | `15` |
| `-=` | `n = n - x` | `n -= 3` | `7` |
| `*=` | `n = n * x` | `n *= 2` | `20` |
| `/=` | `n = n / x` | `n /= 4` | `2.5` |
| `%=` | `n = n % x` | `n %= 3` | `1` |
| `**=` | `n = n ** x` | `n **= 2` | `100` |

### Watch Out: `+=` with Strings!
When either side is a string, `+=` performs **string concatenation**, not numeric math:
```javascript
let msg = "Module ";
msg += 14; // "Module 14"

let price = "100";
price += 50; // "10050" (NOT 150!)
```

---

## 3. Logical Assignment Operators (`&&=`, `||=`, `??=`) — ES2021

Modern JavaScript combines logical operators with `=`, **short-circuiting** so the assignment happens *only* when needed (avoiding unnecessary property writes or setter calls!):

| Operator | Assigns Right Side When Left Is... | Equivalent To | Safe For `0`, `""`, `false`? |
|---|---|---|---|
| **`a &&= b`** | **Truthy** | `a && (a = b)` | Updates only if `a` is truthy |
| **`a ||= b`** | **Falsy** (`false`, `0`, `""`, `null`, `undefined`, `NaN`) | `a || (a = b)` | **No!** Overwrites `0`, `""`, `false` |
| **`a ??= b`** | **Nullish** (`null` or `undefined` ONLY) | `a ?? (a = b)` | **Yes!** Preserves `0`, `""`, `false` |

```javascript
const config = { retries: 0, title: "" };

// ❌ BUG with ||= : overwrites valid 0!
config.retries ||= 3; // retries becomes 3!

// ✅ SAFE with ??= : keeps 0 and "", only fills missing (null/undefined) keys!
const settings = { timeout: 0, theme: undefined };
settings.timeout ??= 5000; // Remains 0!
settings.theme ??= "light"; // Becomes "light"

let user = { name: "Siva", loggedIn: true };
user.loggedIn &&= "Active Member"; // Left is truthy -> updates to "Active Member"
```

---

## 4. Destructuring Assignment (Array & Object)

Destructuring lets you unpack values from arrays or objects directly into variables in a single assignment:

```javascript
// Swap two variables cleanly without a temporary variable
let first = "Python";
let second = "JavaScript";
[first, second] = [second, first]; // first = "JavaScript", second = "Python"

// Object destructuring with default values
const course = { title: "Operators", lessons: 4 };
const { title, lessons, level = "Beginner" } = course;
console.log(title, level); // "Operators" "Beginner"
```

---

## 5. Bitwise Compound Assignments (Quick Reference)
JavaScript also provides bitwise assignment operators (`&=`, `|=`, `^=`, `<<=`, `>>=`, `>>>=`) for low-level binary flag manipulation (such as permission bitmasks `flags |= READ_MASK`).

---

## Common mistakes
- Writing `if (status = "paid")` instead of `===` (assigns `"paid"` and always evaluates truthy!).
- Writing `let a = b = 0;` expecting both `a` and `b` to be block-scoped `let` variables (`b` becomes an accidental global or throws `ReferenceError` in strict mode!).
- Using `count ||= 10` when `0` is a valid count (`0` is falsy, so `||=` overwrites it — use **`??=`** instead!).
- Trying to use `+=` or `=` on a `const` variable (`TypeError: Assignment to constant variable`).

## Practical exercise
1. Start with `let score = 10;` and trace `score += 5; score *= 2; score %= 7; score **= 3;` by hand before running in Node.js.
2. Compare `opts.limit ||= 20` vs `opts.limit ??= 20` when `opts = { limit: 0 }` and explain the output.
3. Swap `let left = 100, right = 200;` in one line using array destructuring assignment `[left, right] = [right, left]`.

## Knowledge check
1. Why is `let x = y = 5;` unsafe in JavaScript?
2. What happens when you run `let count = "25"; count += 5;`?
3. What is the key difference between `||=` and `??=`?
4. When does `x &&= y` perform the assignment to `x`?
5. Why does `const n = 5; n += 1;` throw a `TypeError`?

## Quick revision
- Use `=` and compound assignments (`+=`, `-=`, `*=`, `/=`, `%=`, `**=`) on `let` bindings (watch out for string concatenation with `+=`).
- Prefer **`??=`** over `||=` when setting default values so `0`, `""`, and `false` are preserved.
- Destructuring assignment (`[a, b] = [b, a]`, `const { name = "Guest" } = obj`) unpacks values concisely.
