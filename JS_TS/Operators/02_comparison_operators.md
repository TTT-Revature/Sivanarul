# 02. Comparison Operators

## Learning objectives
- Compare values accurately using **strict equality (`===`, `!==`)** and understand why **loose equality (`==`, `!=`)** causes coercion bugs.
- Apply **relational operators (`<`, `>`, `<=`, `>=`)** across numbers, lexicographical strings, and mixed types.
- Handle JavaScript comparison edge cases: **`NaN`**, **`+0` vs. `-0`**, **`Object.is()`**, and **object/array reference comparisons**.

---

## 1. Strict Equality (`===`, `!==`) vs. Loose Equality (`==`, `!=`)

Every comparison operator evaluates to a boolean (`true` or `false`):

| Operator | Name | Coerces Types? | Examples |
|---|---|---|---|
| **`===`** | Strict Equal | **No** (types MUST match) | `5 === 5` (`true`), `"5" === 5` (`false`) |
| **`!==`** | Strict Not Equal | **No** | `"5" !== 5` (`true`) |
| **`==`** | Loose Equal | **Yes** (implicit conversion!) | `"5" == 5` (`true`), `"" == 0` (`true`), `null == undefined` (`true`) |
| **`!=`** | Loose Not Equal | **Yes** | `false != 0` (`false`) |

### Famous Loose Equality (`==`) Traps
```javascript
console.log(0 == "");          // true! ("" converts to 0)
console.log(0 == "0");         // true!
console.log("" == "0");        // false! (both are strings -> non-transitive!)
console.log(false == "false"); // false! (false -> 0, "false" -> NaN)
console.log(null == 0);        // false! (special spec rule)
console.log([1] == 1);         // true! ([1].toString() -> "1" -> 1)
```
**Rule of thumb:** Always default to **`===`** and **`!==`**! The *only* common intentional `==` idiom is checking `value == null` as shorthand for `value === null || value === undefined`.

---

## 2. Relational Operators (`<`, `>`, `<=`, `>=`)

### A. Numeric Comparisons
Work as expected mathematically (`10 > 2` → `true`, `5 <= 5` → `true`).

### B. String Comparisons (Lexicographical / UTF-16 Order!)
When **both** operands are strings, JavaScript compares character-by-character by **UTF-16 code unit** (NOT numerical value and NOT locale dictionary order!):
```javascript
console.log("apple" < "banana"); // true ('a' 97 < 'b' 98)
console.log("Zebra" < "apple");  // true! Uppercase 'Z' (90) < lowercase 'a' (97)!
console.log("10" < "2");         // true! Compares first character '1' (49) < '2' (50)!
```
*(For user-facing alphabetical sorting ignoring case/accents, use `a.localeCompare(b)`; for numeric comparisons on string inputs, convert with `Number(input)` first!)*

### C. Mixed String & Number Relational Comparisons
When comparing a number and a string with `<` / `>`, JavaScript converts the string to a number:
```javascript
console.log("10" > 2);   // true ("10" -> 10 > 2)
console.log("abc" < 10); // false ("abc" -> NaN, and any comparison with NaN is false!)
```

---

## 3. Special Edge Cases (`NaN`, `-0`, `Object.is`, and References)

### 1. `NaN` Is Not Equal to Anything (Including Itself!)
```javascript
console.log(NaN === NaN);        // false
console.log(NaN < 10);           // false
console.log(NaN >= 10);          // false
console.log(Number.isNaN(NaN));  // true ✅
```

### 2. `+0` vs. `-0` and `Object.is()`
Standard `===` treats `+0 === -0` as `true` and `NaN === NaN` as `false`. ES6's **`Object.is(a, b)`** behaves like `===` except it fixes those two edge cases:
```javascript
console.log(+0 === -0);          // true
console.log(Object.is(+0, -0));  // false
console.log(Object.is(NaN, NaN)); // true
```

### 3. Comparing Objects and Arrays (By Reference, NOT Contents!)
Two distinct objects or arrays with identical contents are **NOT** equal with `===` or `==` because JavaScript compares memory references:
```javascript
console.log([1, 2] === [1, 2]); // false! Two separate arrays in memory
console.log({ a: 1 } === { a: 1 }); // false!

const refA = { a: 1 };
const refB = refA;
console.log(refA === refB); // true (same object reference)
```

---

## Common mistakes
- Comparing form `<input>` strings directly like `inputVal < "9"` (`"10" < "9"` evaluates `true` lexicographically — parse with `Number(inputVal)` first!).
- Writing `a < b < c` (chaining relational comparisons like Python `1 < x < 10`!): in JS, `1 < 5 < 3` evaluates `(1 < 5)` → `true`, then `true < 3` → `1 < 3` → `true`!! Always write **`x > 1 && x < 10`**!
- Expecting `[1, 2] === [1, 2]` or `{ id: 1 } === { id: 1 }` to be `true`.
- Using `==` and accidentally letting `"" == 0` or `false == 0` pass validation checks.

## Practical exercise
1. Predict, then test in Node.js: `"2" > "12"`, `"2" > 12`, `0 == ""`, `0 === ""`, `null == undefined`, and `null === undefined`.
2. Test `5 < 3 < 2` in Node.js (`5 < 3` is `false`, then `false < 2` becomes `0 < 2` which is `true`!) and rewrite it safely with `&&`.
3. Compare `Object.is(NaN, NaN)` vs `NaN === NaN` and `Object.is(+0, -0)` vs `+0 === -0`.

## Knowledge check
1. Why is `===` strongly recommended over `==` in JavaScript?
2. Why does `"10" < "2"` return `true` while `"10" < 2` returns `false`?
3. Why does chaining `1 < x < 10` fail in JavaScript (unlike Python), and how should you write it instead?
4. Why does `{ name: "JS" } === { name: "JS" }` evaluate to `false`?
5. In what two exact situations does `Object.is(a, b)` differ from `a === b`?

## Quick revision
- Default to **strict equality (`===`, `!==`)** to avoid `==` type-coercion traps.
- String `<`/`>` uses **UTF-16 code order**; convert numeric strings with `Number()` before comparing numerically, and never chain `a < b < c` (use `&&`).
- Objects/arrays compare by **reference**, `NaN` fails all `<`/`>`/`===` checks (use `Number.isNaN()`), and `Object.is()` distinguishes `NaN` and `-0`.
