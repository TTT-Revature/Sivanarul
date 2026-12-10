# 67. Container, Row, and Column Structure; the 12-Column Grid

## Learning objectives
- Structure Bootstrap layouts accurately using the mandatory **`.container` → `.row` → `.col-*`** hierarchy.
- Understand how Bootstrap's **12-column Flexbox grid** splits rows into fractional widths (`1` through `12`) and wraps overflowing columns cleanly.
- Explain why `.row` uses negative horizontal margins and why content belongs **inside** columns, never directly inside `.row`.

---

## 1. The Mandatory `.container` → `.row` → `.col` Hierarchy

Bootstrap's grid relies on a strict 3-layer relationship powered by Flexbox (`display: flex; flex-wrap: wrap`):

```mermaid
flowchart TD
    Container[".container (Centers page + adds outer padding)"] --> Row[".row (display: flex; flex-wrap: wrap; negative margins)"]
    Row --> Col1[".col-md-8 (Horizontal gutter padding + width)"]
    Row --> Col2[".col-md-4 (Horizontal gutter padding + width)"]
    Col1 --> Content["Your Cards, Text, Tables, Forms"]
```

```html
<div class="container">
  <div class="row">
    <main class="col-8">
      <div class="p-3 border bg-light">Main Content (8 / 12 columns)</div>
    </main>
    <aside class="col-4">
      <div class="p-3 border bg-light">Sidebar (4 / 12 columns)</div>
    </aside>
  </div>
</div>
```

### How `.row` and `.col` Gutter Math Works
1. **`.container`** adds left/right padding (`0.75rem`, i.e., half of `--bs-gutter-x: 1.5rem`).
2. **`.row`** applies **negative left/right margins** (`-0.75rem`) to pull columns outward so edges line up with the container.
3. Each **`.col-*`** adds **padding** (`0.75rem` left & right) so adjacent columns have a clean `1.5rem` (`24px`) gutter between them — while outer columns align flush with the container edge!

```text
Container edge                                       Container edge
|<-- 0.75rem -->                                     <-- 0.75rem -->|
|   .row pulls -0.75rem outward on both sides!                      |
|   [ 0.75rem |  Col 1 Content  | 0.75rem ][ 0.75rem | Col 2 | ... ]|
              ^                 ^<--- 1.5rem gutter --->^
              Flush with container edge!
```

**Golden Rule:** Only **columns (`.col*`)** may be immediate children of `.row`, and all visible content (cards, headings, nested rows) belongs **inside** a column!

---

## 2. The 12-Column Grid System

Every `.row` divides its horizontal width into **12 equal tracks**. Why `12`? Because `12` divides cleanly by `2`, `3`, `4`, and `6` (`6+6`, `4+4+4`, `3+3+3+3`, `2×6`, `8+4`, `9+3`)!

```html
<div class="container">
  <!-- 3 equal columns: 4 + 4 + 4 = 12 -->
  <div class="row mb-3">
    <div class="col-4"><div class="p-3 border">.col-4 (33.33%)</div></div>
    <div class="col-4"><div class="p-3 border">.col-4 (33.33%)</div></div>
    <div class="col-4"><div class="p-3 border">.col-4 (33.33%)</div></div>
  </div>

  <!-- Asymmetric layout: 3 + 6 + 3 = 12 -->
  <div class="row">
    <div class="col-3"><div class="p-3 border">Nav (25%)</div></div>
    <div class="col-6"><div class="p-3 border">Article (50%)</div></div>
    <div class="col-3"><div class="p-3 border">Notes (25%)</div></div>
  </div>
</div>
```

### Column Wrapping (> 12 Columns)
Because `.row` uses `flex-wrap: wrap`, if columns in a single `.row` total **more than 12**, the extra column wraps cleanly onto the next line as a whole unit:

```html
<div class="row">
  <div class="col-9">9 columns</div>
  <!-- 9 + 4 = 13 (> 12) -> .col-4 wraps to a new line automatically! -->
  <div class="col-4">Wraps onto line 2 (occupies 4 columns)</div>
  <div class="col-6">Sits beside it on line 2 (4 + 6 = 10 <= 12)</div>
</div>
```

---

## 3. When to Use Bootstrap Grid vs. Plain Flex Utilities

| Use **`.row` + `.col-*`** (12-Column Grid) When | Use **`.d-flex` + `.gap-*`** (Flex Utilities) When |
|---|---|
| Aligning multi-column page shells, dashboards, and proportional splits (`8/4`, `3/6/3`) | Aligning items inside a navbar, button group, card footer, or small badge row |
| Columns must match strict 12-track proportions across sections | Items should simply hug their content width and spread apart (`.justify-content-between`) |

---

## Common mistakes
- Putting `<div class="row">` directly on the page **without** a `.container` or `.container-fluid` ancestor — `.row`'s negative left/right margins push text past the browser edge, causing a horizontal scrollbar!
- Placing a `<div class="card">` directly as a child of `.row` *alongside* `.col-*` instead of wrapping the card inside `<div class="col-*">`.
- Adding `padding` or `margin` directly onto `.col-*` elements to adjust spacing between columns (breaks Bootstrap's `12`-column percentage math and gutter cancellation — style an inner `<div>` or use `.gx-*` / `.gy-*` instead!).
- Putting `<div class="row">` inside `<div class="row">` directly without an intervening `.col-*` wrapper.

## Practical exercise
1. Build a 12-column grid cheat-sheet page with rows totaling `12` (`6+6`, `4+4+4`, `3+6+3`, `8+4`) inside a `.container`.
2. Add a row containing `.col-7`, `.col-6`, and `.col-4` and observe how `.col-6` wraps onto line 2 while `.col-4` shares line 2 with it (`6 + 4 = 10`).
3. Temporarily remove `.container` around a `.row` and check DevTools for horizontal overflow (`document.documentElement.scrollWidth > window.innerWidth`). Restore `.container` immediately!

## Knowledge check
1. Why must every `.row` live inside a `.container` (or `.container-fluid`), and why do columns sit inside `.row`?
2. How does Bootstrap make outer column edges line up cleanly with `.container` padding while preserving gutters between columns?
3. Why is `12` used as the standard column count in Bootstrap's grid?
4. What happens visually if a `.row` contains `.col-8` followed by `.col-6`?
5. Why shouldn't you add custom horizontal `margin` directly onto `.col-4` elements?

## Quick revision
- Always nest **`.container` → `.row` → `.col-*`**, keeping actual UI content inside columns.
- `.row` creates a wrapping Flexbox grid of **12 proportional columns**; totals `> 12` wrap cleanly onto the next line.
- Never apply custom horizontal margins directly on `.col-*` elements or omit `.container` around `.row`.
