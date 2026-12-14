# 02. The `Math` Object

## Learning objectives
- Use JavaScript's static **`Math`** namespace for constants, rounding (**`round`**, **`floor`**, **`ceil`**, **`trunc`**), powers/roots, and min/max operations.
- Spread arrays cleanly into **`Math.min()`** / **`Math.max()`** and understand edge-case behaviors (`NaN`, empty arguments, large arrays).
- Generate bounded integers accurately with **`Math.random()`** (while knowing when `crypto` is required instead).

---

## 1. What Is the `Math` Object?

**`Math`** is a built-in global object containing static properties and methods for mathematical constants and functions.
- **Not a constructor:** You **cannot** write `new Math()` (`TypeError: Math is not a constructor`). Call properties and methods directly on `Math` (e.g., `Math.PI`, `Math.sqrt(16)`).
- **`number` only:** `Math` methods work on `number` values (they throw `TypeError` if passed a `BigInt` like `10n`).

### Common Constants
| Constant | Approximate Value | Meaning |
|---|---|---|
| `Math.PI` | `3.141592653589793` | Ratio of circumference to diameter ($\pi$) |
| `Math.E` | `2.718281828459045` | Euler's number ($e$) |
| `Math.SQRT2` | `1.4142135623730951` | Square root of `2` |

---

## 2. Rounding Methods (`round`, `floor`, `ceil`, `trunc`)

Understanding how each method treats **negative decimals** prevents subtle math bugs:

| Input `x` | `Math.round(x)` *(nearest)* | `Math.floor(x)` *(down $\to -\infty$)* | `Math.ceil(x)` *(up $\to +\infty$)* | `Math.trunc(x)` *(toward $0$)* |
|---|---|---|---|---|
| `4.7` | `5` | `4` | `5` | `4` |
| `4.2` | `4` | `4` | `5` | `4` |
| `4.5` | `5` | `4` | `5` | `4` |
| **`-4.7`** | `-5` | **`-5`** | `-4` | **`-4`** |
| **`-4.5`** | **`-4`** *(half toward $+\infty$!)* | `-5` | `-4` | `-4` |

*(Notice: **`Math.trunc()`** simply chops off decimals regardless of sign, whereas **`Math.floor()`** always steps downward toward negative infinity!)*

---

## 3. Absolute Value, Sign, Powers, and Roots

```javascript
console.log(Math.abs(-42));     // 42  (distance from zero)
console.log(Math.sign(-15));    // -1  (returns -1, 0, -0, or 1)
console.log(Math.pow(2, 5));    // 32  (modern syntax: 2 ** 5)
console.log(Math.sqrt(49));     // 7   (square root)
console.log(Math.cbrt(27));     // 3   (cube root)
console.log(Math.hypot(3, 4));  // 5   (Pythagorean sqrt(3^2 + 4^2))
```

---

## 4. `Math.min()` and `Math.max()`

`Math.min` and `Math.max` accept any number of **separate numeric arguments** (not an array!):

```javascript
console.log(Math.min(12, 5, 29)); // 5
console.log(Math.max(12, 5, 29)); // 29

// ❌ Passing an array directly returns NaN!
console.log(Math.max([12, 5, 29])); // NaN!

// ✅ Spread the array with `...` for normal-sized arrays:
const scores = [88, 94, 72, 91];
console.log(Math.max(...scores)); // 94
```

### Edge Cases to Know
- **Empty call:** `Math.min()` returns **`Infinity`** and `Math.max()` returns **`-Infinity`** (identity elements).
- **Any `NaN` argument:** Returns `NaN` immediately.
- **Huge arrays (> ~100,000 items):** `Math.max(...hugeArray)` can throw `RangeError: Maximum call stack size exceeded` because `...` passes every item as a stack argument — loop or use `.reduce((a, b) => Math.max(a, b))` for massive arrays!

---

## 5. Random Numbers (`Math.random()`)

`Math.random()` returns a pseudo-random floating-point number in the half-open interval **`[0, 1)`** (`0` inclusive, strictly `< 1`):

### Standard Inclusive Integer Formula (`min` to `max`)
```javascript
function randomInt(min, max) {
  const low = Math.ceil(min);
  const high = Math.floor(max);
  return Math.floor(Math.random() * (high - low + 1)) + low;
}

console.log(randomInt(1, 6)); // Fair dice roll: 1, 2, 3, 4, 5, or 6
```

### Security Warning
`Math.random()` is **NOT cryptographically secure**. Use it for games, shuffling UI demos, or sampling — **never** for passwords, OTPs, session IDs, or API keys (use **`crypto.randomUUID()`** or **`crypto.getRandomValues()`** instead!).

---

## Common mistakes
- Writing `const m = new Math();` (`TypeError: Math is not a constructor`).
- Passing an array directly `Math.max(scores)` without spread `...scores` (returns `NaN`).
- Writing `Math.round(Math.random() * 6)` for a dice roll — gives `0` through `6`, where `0` and `6` appear at **half** the probability of `1–5`! Always use `Math.floor(Math.random() * (max - min + 1)) + min`.
- Using `Math.floor(-3.2)` expecting `-3` instead of `-4` (use `Math.trunc(-3.2)` when you want `-3`).
- Using `Math.random()` to generate authentication tokens or OTPs.

## Practical exercise
1. Compare `Math.floor`, `Math.ceil`, `Math.round`, and `Math.trunc` on `-3.5`, `-3.2`, and `3.5` in Node.js.
2. Given `const prices = [499, 1299, 299, 850]`, find the lowest and highest prices using `Math.min(...prices)` and `Math.max(...prices)`.
3. Implement `rollDice()` using `randomInt(1, 6)`, run it `6000` times in a loop, and confirm each face (`1`–`6`) appears roughly `~1000` times (verifying uniform distribution!).

## Knowledge check
1. Why does `new Math()` throw a `TypeError` in JavaScript?
2. How does `Math.floor(-2.3)` differ from `Math.trunc(-2.3)`?
3. What happens when you run `Math.max([10, 20, 30])` without the `...` spread operator, and when can spreading fail on very large arrays?
4. What exact numeric range does `Math.random()` return?
5. Why shouldn't `Math.random()` be used to generate session tokens or OTP codes?

## Quick revision
- **`Math`** is a static utility object (`Math.PI`, `Math.abs`, `Math.sqrt`, `Math.pow`).
- Know negative rounding: **`Math.floor`** goes toward $-\infty$, **`Math.ceil`** toward $+\infty$, and **`Math.trunc`** drops decimals toward `0`.
- Spread arrays into **`Math.min(...arr)` / `Math.max(...arr)`**, generate fair integers with **`Math.floor(Math.random() * (max - min + 1)) + min`**, and use **`crypto`** for security-sensitive randomness.
