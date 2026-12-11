# 03. Arithmetic Operators

## Learning objectives
- Perform binary math with **`+`**, **`-`**, **`*`**, **`/`**, **`%`** (remainder), and **`**`** (exponentiation).
- Understand unary operators (**`+x`**, **`-x`**, and **prefix `++x` vs. postfix `x++`** increment/decrement).
- Handle JavaScript arithmetic edge cases: **`+` string concatenation**, **negative remainders**, **`Infinity`/`NaN`**, **floating-point rounding**, **`BigInt` math**, and **operator precedence**.

---

## 1. Binary Arithmetic Operators

| Operator | Operation | Example | Result |
|---|---|---|---|
| `+` | Addition (or string concatenation!) | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | Division (always floating-point for `number`) | `10 / 4` | `2.5` |
| `%` | Remainder (modulo-like, keeps dividend sign) | `10 % 3` | `1` |
| `**` | Exponentiation (right-associative) | `2 ** 3` | `8` |

### Key JS Behaviors to Remember
1. **`+` concatenates if EITHER operand is a string:**
   ```javascript
   console.log(10 + 5);       // 15 (number + number)
   console.log("10" + 5);     // "105" (string + number -> string!)
   console.log(10 + 5 + "5"); // "155" (left-to-right: 15 + "5" -> "155"!)
   console.log("10" - 5);     // 5 (`-`, `*`, `/`, `%` coerce strings to numbers!)
   ```
2. **Remainder `%` keeps the sign of the left operand (dividend):**
   ```javascript
   console.log(7 % 3);  // 1
   console.log(-7 % 3); // -1 (NOT +2 like Python modulo!)
   ```
3. **Division by zero never throws for `number`:**
   `10 / 0` → `Infinity`, `-10 / 0` → `-Infinity`, `0 / 0` → `NaN`.

---

## 2. Unary Operators (`+x`, `-x`, `++`, `--`)

### Unary Plus (`+`) & Unary Negation (`-`)
- **`+x`** converts `x` into a `number` cleanly (`+"42"` → `42`, `+true` → `1`, `+"abc"` → `NaN`). *(Prefer `Number(x)` when readability matters more!)*
- **`-x`** converts to a `number` and flips its sign (`-"5"` → `-5`).

### Prefix (`++x`, `--x`) vs. Postfix (`x++`, `x--`)
When used on their own line (`count++;`), both add `1`. Inside an expression, the order matters:
```javascript
let a = 5;
const post = a++; // Postfix: returns ORIGINAL value (5), THEN increments `a` to 6
console.log(post, a); // 5, 6

let b = 5;
const pre = ++b;  // Prefix: increments `b` to 6 FIRST, THEN returns updated value (6)
console.log(pre, b);  // 6, 6
```
**Best practice:** Keep `i++` / `i--` on standalone statements or `for` headers rather than burying them inside complex expressions!

---

## 3. Floating-Point Precision, `Math`, and `BigInt`

### Floating-Point Rounding (`0.1 + 0.2`)
Because IEEE-754 binary floats cannot represent `0.1` or `0.2` exactly:
```javascript
console.log(0.1 + 0.2); // 0.30000000000000004
// ✅ For money/prices, store integer cents/paise!
const totalPaise = 10 + 20; // 30 -> ₹0.30
```

### Handy `Math` Methods
- `Math.floor(4.9)` → `4` (rounds down toward $-\infty$)
- `Math.ceil(4.1)` → `5` (rounds up toward $+\infty$)
- `Math.round(4.5)` → `5` (nearest integer)
- `Math.trunc(-4.9)` → `-4` (drops decimal part toward `0`)

### `BigInt` Arithmetic Rules
- `BigInt` division **truncates toward zero** (`5n / 2n === 2n`).
- You **cannot** mix `BigInt` and `number` in arithmetic (`10n + 5` throws `TypeError`; convert explicitly with `10n + BigInt(5)`).
- Unary `+` does **not** work on `BigInt` (`+10n` throws `TypeError`).

---

## 4. Arithmetic Operator Precedence

Highest to lowest priority:
1. Parentheses `(...)`
2. Postfix/Prefix `++`, `--`, Unary `+`, `-`
3. Exponentiation `**` *(right-to-left: `2 ** 3 ** 2` = `2 ** 9` = `512`!)*
4. Multiplication `*`, Division `/`, Remainder `%` *(left-to-right)*
5. Addition `+`, Subtraction `-` *(left-to-right)*

```javascript
console.log(10 + 2 * 3);   // 16 (`*` runs before `+`)
console.log((10 + 2) * 3); // 36 (`()` overrides precedence)
```

---

## Common mistakes
- Reading `<input>` `.value` (`"50"`) and writing `price + 10` expecting `60` — produces `"5010"` because DOM input values are strings! Convert with `Number(price) + 10`.
- Writing `const next = i++;` expecting `next` to hold `i + 1` (postfix returns the old value before incrementing).
- Assuming `-1 % 2 === 1` (in JavaScript `-1 % 2 === -1`; check odd numbers with `n % 2 !== 0` instead of `n % 2 === 1`!).
- Computing money totals in decimal floats (`0.1 + 0.2`) and comparing `total === 0.3` (returns `false`!).

## Practical exercise
1. Evaluate `10 + 20 + "30"` vs `"10" + 20 + 30` in Node.js and explain why the outputs differ.
2. Write an `isOdd(n)` function using `%` and test it with negative numbers (`-3`, `-2`, `-1`, `0`, `3`) to verify `n % 2 !== 0` works cleanly where `n % 2 === 1` fails.
3. Trace `let x = 3; const r = x++ + ++x;` by hand, then verify in Node.js (`3 + 5 = 8`, `x = 5`).

## Knowledge check
1. Why does `"5" + 2` evaluate to `"52"` while `"5" - 2` evaluates to `3`?
2. What is the difference between `++count` (prefix) and `count++` (postfix)?
3. What does `-7 % 3` return in JavaScript, and why is `n % 2 === 1` buggy for checking negative odd integers?
4. What do `10 / 0` and `0 / 0` return in JavaScript?
5. How does `2 ** 3 ** 2` group — left-to-right or right-to-left?

## Quick revision
- Binary `+` adds numbers or concatenates strings; `-`, `*`, `/`, `%`, `**` perform numeric math.
- **Prefix (`++x`)** increments first and returns new value; **postfix (`x++`)** returns old value then increments.
- Keep `Number()` conversions explicit for string inputs, store currency as integer cents/paise, and use `()` whenever mixing precedence levels.
