# 05. Literals

## Learning objectives
- Recognize what a **literal** is (a fixed value written directly into source code) across every JavaScript data type.
- Write clean **numeric**, **string**, **template**, **boolean**, **`null`**, **array**, **object**, and **regular expression** literals.
- Leverage ES6+ literal features cleanly (**template literal interpolation**, **numeric separators `_`**, **shorthand object properties**, and **trailing commas**).

---

## 1. What Is a Literal?

A **literal** is a notation that represents a fixed value directly in code — as opposed to a variable name, function call, or computed expression:

```javascript
const count = 42;          // 42 is an integer literal
const title = "BookNest";  // "BookNest" is a string literal
const active = true;       // true is a boolean literal
```

---

## 2. Numeric & BigInt Literals

JavaScript supports four number bases plus readable underscore separators (`_`):

```javascript
const decimal = 1_000_000;  // Numeric separator makes 1000000 easy to read!
const floatNum = 99.95;
const scientific = 2.5e6;   // 2,500,000

const hex = 0xff;           // Hexadecimal (255) — prefix 0x
const binary = 0b1010;      // Binary (10) — prefix 0b
const octal = 0o755;        // Octal (493) — prefix 0o

const hugeId = 9_007_199_254_740_993n; // BigInt literal ends with `n`
```
*(Watch out: never write a leading zero on plain decimals like `010` — in strict mode legacy octal `010` throws a `SyntaxError`; always use `0o10`!)*

---

## 3. String & Template Literals

### Single (`'...'`) and Double (`"..."`) Quotes
Functionally identical in JavaScript — pick one consistently (often via Prettier) and escape matching inner quotes or newlines (`\n`, `\t`, `\'`, `\\`):
```javascript
const greeting = "It's sunny";
const quote = 'He said, "Learn JavaScript!"';
const multi = "Line 1\nLine 2";
```

### Template Literals (Backticks `` `...` ``)
Template literals support **multi-line strings** natively and **interpolation** (`${expression}`):
```javascript
const student = "Siva";
const score = 92;

const message = `Student: ${student}
Score: ${score} / 100
Status: ${score >= 50 ? "Passed" : "Review"}`;
```
*(Remember: backticks are `` ` `` below `Esc`, NOT single quotes `'`! Writing `'Hello ${name}'` prints literal `${name}` instead of interpolating!)*

---

## 4. Boolean & `null` Literals

- **Boolean literals:** `true` and `false` (lowercase!).
- **Null literal:** `null` (lowercase — represents intentional absence of any object value).

---

## 5. Array Literals (`[...]`)

An array literal creates an ordered list enclosed in square brackets:

```javascript
const tracks = ["Python", "SQL", "MongoDB"];
const mixed = [1, "JS", true, { active: true }];

// Avoid accidental "holes" (sparse arrays) from extra commas inside!
const sparse = ["A", , "C"]; // index 1 is an empty slot (`undefined`)
const trailingOk = [
  "A",
  "B", // Trailing comma at the end is valid & keeps Git diffs clean!
];
```

---

## 6. Object Literals (`{...}`)

An object literal stores key-value pairs inside curly braces:

```javascript
const courseId = 14;
const dynamicKey = "rating";

const course = {
  id: courseId,
  courseId,                // Shorthand property when variable matches key name!
  title: "Bootstrap Grid",
  "max-students": 40,      // Keys with hyphens/spaces MUST be quoted
  [dynamicKey]: 4.9,       // Computed property key evaluated at runtime
  summary() {              // Shorthand method syntax
    return `${this.title} (${this.rating}★)`;
  },                       // Trailing comma allowed and recommended
};
```

*(Note: Returning an object literal directly from a concise arrow function requires wrapping it in parentheses `() => ({ id: 1 })`, otherwise `{` is parsed as a function body block!)*

---

## 7. Regular Expression Literals (`/pattern/flags`)

Pattern matching directly in syntax without calling `new RegExp(...)`:
```javascript
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const digitsGlobal = /\d+/g;
console.log(digitsGlobal.test("Module 05")); // true
```

---

## Common mistakes
- Using single/double quotes `'Hello ${user}'` instead of backticks `` `Hello ${user}` `` for string interpolation.
- Writing `const getUser = () => { name: "Siva" };` in an arrow function — without parentheses `({ name: "Siva" })`, JS parses `{` as a block and returns `undefined`!
- Placing a leading `0` on a decimal (`075`) thinking it pads zeroes (triggers octal/strict-mode errors).
- Leaving accidental double commas `[1, , 3]` inside an array literal, creating sparse empty slots.

## Practical exercise
1. Build a template literal invoice summary combining `const item`, `const price = 1_500`, and an interpolated `${price * 1.18}` calculation across multiple lines.
2. Create an object literal `book` using shorthand property syntax (`title`), a quoted key (`"isbn-13"`), a computed key (`[tagName]`), and a shorthand method `describe()`.
3. Write an arrow function `makePoint = (x, y) => ({ x, y })` and verify what happens if you remove the outer `(...)` around `{ x, y }`.

## Knowledge check
1. Name six types of literals supported in JavaScript.
2. How do numeric separators (`_`) and `BigInt` (`n`) literals look in JavaScript?
3. Why does `'Hello ${name}'` fail to interpolate, and what syntax fixes it?
4. When must an object literal property key be wrapped in quotes?
5. Why does `const makeObj = () => { a: 1 };` NOT return an object, and how do you fix it?

## Quick revision
- **Literals** express fixed values directly: numbers (`1_000`, `0xff`, `10n`), strings, **backtick template literals (`` `${}` ``)**, booleans, `null`, arrays (`[]`), objects (`{}`), and regexes (`/abc/i`).
- Modern object literals support **property shorthand**, **computed keys `[expr]`**, **method shorthand**, and clean **trailing commas**.
- Wrap returned object literals in arrow functions with parentheses: **`() => ({ ... })`**.
