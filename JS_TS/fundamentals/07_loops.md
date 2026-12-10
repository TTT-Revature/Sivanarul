# 07. Loops in JavaScript

## Learning objectives
- Write and trace JavaScript's core looping constructs: **`for`**, **`while`**, **`do...while`**, and **`for...of`**.
- Choose the cleanest loop for counter-based iteration, unknown-length conditions, guaranteed single-run menus, and iterable collections.
- Avoid **infinite loops**, off-by-one boundary errors, and `var` loop scoping bugs.

---

## 1. The Standard `for` Loop

Best when you know the **exact count or index range** upfront:

```javascript
// Syntax: for (initialization; condition; update)
for (let i = 0; i < 5; i++) {
  console.log(`Lab #${i + 1}`);
}
```
### Step-by-Step Execution Order
```text
1. Initialization (let i = 0)  --> runs ONCE before loop starts
2. Condition (i < 5)           --> checked BEFORE each pass (stops if false)
3. Loop Body ({ ... })         --> runs if condition was true
4. Update (i++)                --> runs AFTER body, then repeats step 2!
```
*(Always declare the counter with **`let`**, not `var` or `const` — `const` throws `TypeError` on `i++`, and `var` leaks outside the loop!)*

### Iterating Backwards or Stepping by N
```javascript
const tracks = ["Python", "SQL", "MongoDB", "Bootstrap"];
for (let i = tracks.length - 1; i >= 0; i--) {
  console.log(tracks[i]);
}
```

---

## 2. The `while` Loop

Best when you **don't know ahead of time** how many iterations are needed — repeat as long as a condition remains truthy:

```javascript
let retries = 0;
let connected = false;

while (!connected && retries < 3) {
  retries++;
  console.log(`Connection attempt ${retries}...`);
  if (retries === 2) connected = true;
}
```
- Condition is checked **before** entering the body — if initially false, the `while` body runs **0 times**.

---

## 3. The `do...while` Loop

Similar to `while`, except the condition is checked **after** the body runs — guaranteeing the body executes **at least once**:

```javascript
let attempts = 0;
let validInput;

do {
  attempts++;
  validInput = attempts >= 1; // Simulated prompt / retry check
  console.log(`Executed attempt #${attempts}`);
} while (!validInput);
```
*(Useful for interactive CLI prompts, retry loops, or menu loops that must run at least once before evaluating whether to repeat.)*

---

## 4. The `for...of` Loop (ES6+ Iterables)

The cleanest way to iterate **directly over values** in arrays, strings, `Set`, `Map`, or DOM `NodeList` collections without manual index bookkeeping:

```javascript
const courses = ["Python", "MongoDB", "JavaScript"];

for (const course of courses) {
  console.log(course);
}

// Also works on strings (character by character), Sets, and Maps!
for (const char of "JS") {
  console.log(char); // "J", then "S"
}

// Need both index AND value cleanly? Use .entries()!
for (const [index, course] of courses.entries()) {
  console.log(`${index}: ${course}`);
}
```
*(Since `course` is a fresh block-scoped binding per iteration, you CAN safely use **`const`** inside `for...of`!)*

---

## 5. Nested Loops & Preventing Infinite Loops

### Nested Loops
An inner loop completes all its iterations for **each single step** of the outer loop (watch time complexity $O(n \times m)$ on large datasets!):
```javascript
for (let row = 1; row <= 3; row++) {
  for (let col = 1; col <= 2; col++) {
    console.log(`(${row}, ${col})`);
  }
}
```

### Preventing Infinite Loops
An infinite loop freezes your browser tab or terminal if the condition never turns false:
- Ensure every `while` / `do...while` modifies variables tested by its condition (`count++`, `retries--`).
- Ensure `for` loop steps move toward the termination bound (`i++` with `<`, or `i--` with `>=`, never `i--` when checking `i < 10`!).

---

## Common mistakes
- Writing an off-by-one bug `for (let i = 0; i <= arr.length; i++)` (visits `arr[arr.length]`, which is `undefined`! Always use `< arr.length`).
- Using `const i = 0` inside a classic `for` header (`const` cannot increment with `i++` — use `let` in `for (let i = ...)`, and `const` in `for (const item of arr)`!).
- Using `for...of` on a plain object `{ a: 1, b: 2 }` (`TypeError: obj is not iterable` — use `Object.entries(obj)` with `for...of`, or `for...in` covered in Lesson 09!).
- Modifying an array's length (`.push()` / `.splice()`) inside a loop without accounting for shifted indices.

## Practical exercise
1. Print the sum of even numbers between `1` and `20` using a classic `for` loop.
2. Simulate a `while` backoff loop that doubles `delayMs` (`100` → `200` → `400` → `800`) until `delayMs >= 1000`.
3. Iterate over `const scores = [88, 95, 72]` using `for...of` with `.entries()` to print `"1. 88"`, `"2. 95"`, `"3. 72"`.

## Knowledge check
1. In what exact order do the four parts of a `for (init; cond; update) { body }` loop execute?
2. What is the key difference between a `while` loop and a `do...while` loop?
3. Why does `for (const x of arr)` work with `const`, whereas `for (const i = 0; i < 5; i++)` throws a `TypeError`?
4. How can you access both the element index and value inside a `for...of` loop?
5. What happens if you try to run `for (const item of { name: "JS" })` directly?

## Quick revision
- Use **`for`** when counting indices (`let i = 0; i < arr.length; i++`).
- Use **`while`** when iterating an unknown number of times, and **`do...while`** when the body must execute at least once.
- Use **`for...of`** (`const item of iterable`) as the clean modern default for arrays, strings, Maps, and Sets.
