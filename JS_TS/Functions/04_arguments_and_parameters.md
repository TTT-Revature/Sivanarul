# 04. Arguments and Parameters

## Learning objectives
- Distinguish **parameters** (function signature placeholders) from **arguments** (values supplied at call time).
- Use **default parameters**, **rest parameters (`...args`)**, and **destructured options objects** (`{ a, b = 1 } = {}`) cleanly.
- Understand why **`...rest`** replaces the legacy **`arguments`** object, and how **value vs. reference sharing** affects passed objects/arrays.

---

## 1. Parameters vs. Arguments (and Mismatched Counts)

- **Parameters:** Variable names listed inside the function definition (`(title, price)`).
- **Arguments:** Actual values passed when invoking the function (`("JS Guide", 499)`).

Unlike strongly typed languages, JavaScript **does NOT throw an error** if you pass too few or too many arguments:
```javascript
function enroll(student, track) {
  console.log(student, track);
}

enroll("Arun");                     // "Arun" undefined (missing parameter -> undefined)
enroll("Arun", "Python", "Extra");  // "Arun" "Python" ("Extra" ignored unless captured)
```

---

## 2. Default Parameters (ES6+)

Assign fallback values directly in the parameter list — evaluated **only** when the argument is **omitted or explicitly `undefined`**:

```javascript
function calculateTotal(price, taxRate = 0.18, discount = 0) {
  return price * (1 + taxRate) - discount;
}

console.log(calculateTotal(1000));             // 1180 (uses defaults 0.18 and 0)
console.log(calculateTotal(1000, undefined, 100)); // 1080 (undefined triggers default!)
console.log(calculateTotal(1000, 0, 50));      // 950  (0 is NOT undefined -> keeps 0!)
```
*(Important distinction: passing `null` does **NOT** trigger a default parameter — only `undefined` or omission triggers it! Also, later defaults can reference earlier parameters: `function box(w, h = w) {}`.)*

---

## 3. Rest Parameters (`...args`) vs. Legacy `arguments`

When a function accepts **any number of arguments**, collect trailing arguments into a real array using **rest syntax (`...name`)**:

```javascript
function sumScores(studentName, ...scores) {
  let total = 0;
  for (const s of scores) total += s; // `scores` is a real Array!
  return `${studentName}: ${total}`;
}

console.log(sumScores("Siva", 85, 90, 95)); // "Siva: 270"
```

### Rest (`...args`) vs. Legacy `arguments` Object
| Feature | Rest Parameter (`...args`) | Legacy `arguments` Object |
|---|---|---|
| **Type** | **Real `Array`** (supports `.map()`, `.filter()`, `.reduce()`) | **Array-like object** (must convert via `Array.from(arguments)`) |
| **Works in Arrow Functions?** | **Yes** | **No** (`ReferenceError` inside arrow functions!) |
| **Captures remaining args only?** | **Yes** (after named params; must be **last** param!) | Captures *all* passed args |

*(Note: Never confuse **rest parameters** in a function definition `function f(...nums)` with **spread syntax** at a call site `f(...myArray)` — rest **collects** items into an array; spread **expands** an array into individual arguments!)*

---

## 4. Destructured Parameters (The Options Object Pattern)

When a function takes 3+ optional settings, passing positional booleans (`createCourse("JS", true, false, 10)`) is error-prone. Pass a **destructured object** with defaults instead:

```javascript
function createCard({ title, level = "Beginner", isPublished = false } = {}) {
  return `${title} [${level}] - ${isPublished ? "Live" : "Draft"}`;
}

console.log(createCard({ title: "Functions", isPublished: true }));
// "Functions [Beginner] - Live"

console.log(createCard()); // Safe because of `= {}` fallback!
```
*(Without `= {}` at the end, calling `createCard()` with zero arguments throws `TypeError: Cannot destructure property 'title' of 'undefined'`!)*

---

## 5. Passing Primitives vs. Objects/Arrays

- **Primitives (`number`, `string`, `boolean`)**: Passed **by value** — reassigning the parameter inside the function never alters the caller's variable.
- **Objects & Arrays**: Passed by **copy of reference** — **mutating** a property or pushing to a passed array inside the function **changes the caller's original object/array**!

```javascript
function addTag(course, tag) {
  course.tags.push(tag); // Mutates caller's object!
}

const myCourse = { name: "JS", tags: ["core"] };
addTag(myCourse, "functions");
console.log(myCourse.tags); // ["core", "functions"]
```
*(When you want pure functions without side effects, clone first with `{ ...course, tags: [...course.tags, tag] }`.)*

---

## Common mistakes
- Putting a rest parameter anywhere other than the **very last position** (`function bad(...a, b)` throws `SyntaxError`).
- Passing `null` expecting a default parameter `name = "Guest"` to activate (`null` keeps `null`; only `undefined` activates defaults).
- Trying to read `arguments` inside an arrow function (`() => arguments`) or calling `arguments.map(...)` directly.
- Omitting `= {}` on destructured object parameters (`function init({ port = 8000 })`), causing crashes when called as `init()`.

## Practical exercise
1. Write `logItems(header = "List", ...items)` that accepts a default header and any number of items, returning `"<header>: <count> items"`.
2. Test `function greet(name = "Guest") { return name; }` with `greet()`, `greet(undefined)`, `greet("")`, and `greet(null)` to see which trigger `"Guest"`.
3. Write a pure version of `enrollTag(course, tag)` that returns a *new* object without mutating the original `course.tags` array.

## Knowledge check
1. What value does an omitted function parameter receive if no default value is specified?
2. Which values trigger an ES6 default parameter — `undefined`, `null`, `0`, or `""`?
3. Give three reasons why rest parameters (`...args`) are preferred over the legacy `arguments` object.
4. Why should destructured object parameters usually include `= {}` at the end?
5. If a function mutates `arr.push(99)` on an array parameter, does the caller's original array change? What if it reassigns `arr = [99]` instead?

## Quick revision
- Use **default parameters** (`param = fallback`), **rest parameters (`...args`)** instead of `arguments`, and **destructured options objects (`{ a = 1 } = {}`)** for clean APIs.
- Default values run **only on `undefined`**, and `...rest` must be the **last** parameter.
- Remember objects/arrays share **references** when passed — clone before modifying to avoid unintended side effects.
