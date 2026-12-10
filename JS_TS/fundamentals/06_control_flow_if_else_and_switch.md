# 06. Control Flow — `if-else` and `switch`

## Learning objectives
- Branch execution cleanly using **`if`**, **`else if`**, **`else`**, and the conditional **ternary operator (`? :`)**.
- Predict JavaScript **truthy and falsy** evaluation inside conditions (especially `0`, `""`, `[]`, `{}`).
- Write bug-free **`switch`** statements using strict `===` matching, `break`, intentional `case` grouping, `default`, and `{}` block scoping inside `case` clauses.

---

## 1. Conditional Branching (`if`, `else if`, `else`)

`if` executes a block when its condition evaluates to **truthy**, and `else if` / `else` handle mutually exclusive fallback branches:

```javascript
const score = 84;
let grade;

if (score >= 90) {
  grade = "A";
} else if (score >= 75) {
  grade = "B";
} else if (score >= 50) {
  grade = "C";
} else {
  grade = "Needs Review";
}
console.log(grade); // "B"
```

### Guard Clauses (Early Returns)
Inside functions, prefer **early returns** instead of deeply nested `if-else` pyramids:
```javascript
function enrollStudent(student) {
  if (!student) return "Missing student";
  if (!student.verified) return "Verify email first";

  return `Enrolled ${student.name}`;
}
```

### Ternary Operator (`condition ? exprIfTrue : exprIfFalse`)
Great for simple conditional values — avoid nesting multiple ternaries:
```javascript
const label = itemsLeft === 1 ? "1 book left" : `${itemsLeft} books left`;
```

---

## 2. Truthy and Falsy Values in Conditions

JavaScript converts any condition inside `if (...)` to a boolean. Only **8 values** are **falsy** — **everything else is truthy**!

| All Falsy Values (`Boolean(v) === false`) | Common Surprises That Are **Truthy**! |
|---|---|
| `false`, `0`, `-0`, `0n`, `""` (empty string), `null`, `undefined`, `NaN` | `"0"`, `"false"`, `" "` (space), **`[]` (empty array)**, **`{}` (empty object)** |

```javascript
const items = [];
// ❌ BUG: Empty array `[]` is TRUTHY!
if (items) {
  console.log("Always runs even when items is empty!");
}

// ✅ FIX: Check .length explicitly
if (items.length > 0) {
  console.log("Has items!");
}
```

---

## 3. The `switch` Statement

`switch` compares one expression against multiple `case` values using **strict equality (`===`)**:

```javascript
const role = "mentor";

switch (role) {
  case "admin":
    console.log("Full system access");
    break;
  case "mentor":
  case "instructor": // Intentional fall-through grouping!
    console.log("Can grade labs and view rosters");
    break;
  case "student":
    console.log("Can view courses and submit labs");
    break;
  default:
    console.log("Guest access");
}
```

### Important `switch` Rules & Traps
1. **Strict `===` comparison:** If `const code = "2";`, `case 2:` will **NOT** match (`"2" === 2` is `false`!).
2. **Missing `break` causes accidental fall-through:** Without `break;` (or `return;`), execution keeps sliding straight into the next `case` block regardless of whether it matches!
3. **Wrap `case` blocks in `{}` if declaring `let` or `const`:** A `switch` shares one single `{ ... }` block across all its cases — declaring `const msg = ...` in two cases without braces throws `SyntaxError: Identifier 'msg' has already been declared`!
   ```javascript
   switch (action) {
     case "create": {
       const msg = "Created item";
       console.log(msg);
       break;
     }
     case "delete": {
       const msg = "Deleted item"; // ✅ Safe inside its own {} block!
       console.log(msg);
       break;
     }
   }
   ```

---

## 4. `if-else` vs. `switch` vs. Lookup Object

| Choose | When |
|---|---|
| **`if / else if`** | Checking ranges (`score >= 80`), multiple variables (`isPaid && isActive`), or complex boolean conditions |
| **`switch`** | Matching **one single variable** against several discrete constants (`status === "pending" \| "paid" \| "failed"`) |
| **Object / `Map` lookup** | Simple key-to-value mapping (`const fees = { basic: 500, pro: 1200 };`) — cleaner and shorter than a 10-case `switch`! |

---

## Common mistakes
- Checking `if (arr)` expecting an empty array `[]` to be falsy (`[]` and `{}` are **truthy**!).
- Forgetting `break;` inside a `switch` case and running the next case's code unintentionally.
- Declaring `const x` in two different `case` clauses of the same `switch` without wrapping each case in `{ ... }`.
- Writing assignment `=` instead of comparison `===` (`if (role = "admin")` assigns `"admin"` and is always truthy!).

## Practical exercise
1. Write a function `getDiscount(tier)` using `switch` supporting `"gold"`, `"silver"`, `"bronze"`, and `default`, grouping `"vip"` and `"gold"` intentionally without duplicating the discount line.
2. Refactor a 3-level nested `if` authentication check into clean guard clauses (`if (!user) return ...`).
3. Test `Boolean([])`, `Boolean({})`, `Boolean("0")`, `Boolean(0)`, and `Boolean("")` in Node.js to confirm truthy vs. falsy behavior.

## Knowledge check
1. List all **8 falsy values** in JavaScript.
2. Does `if ([])` run its `if` block or `else` block? Why?
3. Does `switch` compare values using loose `==` or strict `===` equality?
4. What happens if you omit `break` at the end of a `switch` case? When is that useful intentionally?
5. Why does declaring `const result = 1;` in `case 1:` and `const result = 2;` in `case 2:` throw a `SyntaxError` unless wrapped in `{}`?

## Quick revision
- Only `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, and `NaN` are **falsy** (`[]` and `{}` are truthy!).
- Use **`if / else if`** for ranges and compound logic; prefer early `return` guard clauses over deep nesting.
- **`switch`** uses **`===`**, requires **`break`** to stop fall-through, and needs **`{}`** around `case` blocks that declare `let`/`const`.
