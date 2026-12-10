# 08. `continue` and `break`

## Learning objectives
- Terminate loops and `switch` blocks early using **`break`**.
- Skip the remainder of a single loop pass using **`continue`**.
- Avoid the **`while` + `continue` infinite-loop trap** and use **labeled statements** (or helper functions) cleanly for nested loops.

---

## 1. The `break` Statement

**`break`** exits the **nearest enclosing loop** (or `switch` statement) immediately — skipping all remaining iterations and resuming execution right after the loop's closing `}`:

```javascript
const modules = ["HTML", "CSS", "JavaScript", "Docker", "Kubernetes"];
let foundIndex = -1;

for (let i = 0; i < modules.length; i++) {
  if (modules[i] === "JavaScript") {
    foundIndex = i;
    break; // Stop searching immediately once found!
  }
}

console.log("Found at index:", foundIndex); // 2 (never checks Docker or Kubernetes)
```

### Flow Comparison: `break` vs. `continue`
```text
Loop Iteration Starts
  |
  +---> hits `continue` ---> skips rest of body ---> jumps to NEXT iteration!
  |
  +---> hits `break`    ---> exits loop COMPLETELY ---> jumps AFTER loop `}`!
```

---

## 2. The `continue` Statement

**`continue`** aborts only the **current iteration** — jumping over any remaining code in the loop body and moving on to the next iteration:

```javascript
const scores = [82, -1, 95, null, 74]; // -1 or null = absent student

for (const score of scores) {
  if (score === null || score < 0) {
    continue; // Skip invalid/absent scores and move to the next item
  }
  console.log(`Valid score recorded: ${score}`);
}
```
*(Notice how `continue` serves as a **guard clause inside loops**, keeping the happy-path logic flat instead of wrapping the entire body inside an `if` block!)*

---

## 3. Crucial Trap: `continue` Inside a `while` Loop!

Look closely at how `for` vs. `while` handles `continue`:
- In a **`for` loop**, `continue` jumps to the **update expression (`i++`)**, then checks the condition.
- In a **`while` loop**, `continue` jumps straight back to the **condition check** — skipping anything written below `continue` in the body!

```javascript
// ❌ INFINITE LOOP BUG: `i++` is skipped whenever `i === 2`!
let i = 0;
while (i < 5) {
  if (i === 2) {
    continue; // Jumps straight to `while (i < 5)` with `i` stuck at 2 forever!
  }
  console.log(i);
  i++;
}

// ✅ FIX: Always update the loop counter BEFORE `continue` (or use a `for` loop!)
let j = 0;
while (j < 5) {
  j++;
  if (j === 3) continue;
  console.log(j);
}
```

---

## 4. Breaking Out of Nested Loops (Labels vs. Functions)

By default, `break` and `continue` affect **only the innermost loop** directly containing them. If you need to exit two nested loops at once, you have two clean options:

### Option A: Labeled Statement (`outerLoop:`)
Attach a label name before the outer loop and pass that label to `break` or `continue`:
```javascript
const matrix = [
  [10, 20, 30],
  [40, 99, 60],
  [70, 80, 90],
];

searchGrid: for (let r = 0; r < matrix.length; r++) {
  for (let c = 0; c < matrix[r].length; c++) {
    if (matrix[r][c] === 99) {
      console.log(`Target found at (${r}, ${c})`);
      break searchGrid; // Exits BOTH inner and outer loops cleanly!
    }
  }
}
```

### Option B: Extract a Function + `return` *(Often Most Readable!)*
```javascript
function findTarget(grid, target) {
  for (let r = 0; r < grid.length; r++) {
    for (let c = 0; c < grid[r].length; c++) {
      if (grid[r][c] === target) {
        return { row: r, col: c }; // Immediately exits both loops AND function!
      }
    }
  }
  return null;
}
```

---

## Common mistakes
- Putting `continue` in a `while` loop *before* incrementing the counter (`i++`), freezing the program in an infinite loop.
- Trying to use `break` or `continue` inside Array `.forEach((item) => { ... })` (`SyntaxError: Illegal break statement` — `.forEach` takes a callback function, not a loop block! Use `for...of` whenever you need `break` or `continue`!).
- Assuming `break` inside an inner `for` loop exits the outer `for` loop too without a label or `return`.

## Practical exercise
1. Loop through `const prices = [120, 0, 450, -50, 800]` with `for...of`, using `continue` to skip non-positive entries and `break` if the running total exceeds `500`.
2. Rewrite an infinite `while` loop containing `continue` so the counter updates safely before `continue`.
3. Implement a 2D array search using a labeled `break`, then refactor the same search into a small function using `return`.

## Knowledge check
1. How does `break` behave differently from `continue` inside a loop?
2. Why can `continue` inside a `while` loop easily cause an infinite loop while `continue` inside a `for` loop usually doesn't?
3. Can you use `break` or `continue` inside `array.forEach(...)`? Why or why not?
4. When nesting two `for` loops, which loop does an unlabeled `break` exit?
5. Give two clean ways to stop both nested loops as soon as a target item is found.

## Quick revision
- **`break`** exits the nearest loop (or `switch`) completely; **`continue`** skips to the next iteration.
- In **`while`** loops, update loop variables **before** `continue` to avoid infinite loops; remember `.forEach()` does NOT support `break`/`continue`.
- For nested loops, use a **labeled `break`** or extract a helper function with **`return`**.
