# 69. Gutters, Nested Grids, Offsets, Ordering, and Alignment Utilities

## Learning objectives
- Control horizontal, vertical, and responsive spacing between grid columns using **`gx-*`**, **`gy-*`**, and **`g-*`** gutter utilities.
- Nest a fresh 12-column **`.row`** inside an existing column and shift or center columns with **`.offset-*`**.
- Reorder columns responsively (**`.order-*`**) while preserving accessible DOM order, and align rows/columns along both axes (**`.align-items-*`**, **`.justify-content-*`**).

---

## 1. Gutters (`gx-*`, `gy-*`, `g-*`)

**Gutters** are the padding gaps between columns (`--bs-gutter-x`) and vertical spacing between wrapped rows (`--bs-gutter-y`). Default horizontal gutter is `1.5rem` (`gx-4`), while vertical gutter defaults to `0` unless you set `gy-*` or `g-*`!

| Class | Controls | Scale (`0`–`5`) |
|---|---|---|
| **`gx-{0..5}`** (or `gx-{bp}-{0..5}`) | Horizontal space between side-by-side columns | `0` (`0`), `1` (`0.25rem`), `2` (`0.5rem`), `3` (`1rem`), `4` (`1.5rem`), `5` (`3rem`) |
| **`gy-{0..5}`** (or `gy-{bp}-{0..5}`) | Vertical space between wrapped rows (crucial on mobile stacking!) | Same `0`–`5` `$spacer` scale |
| **`g-{0..5}`** (or `g-{bp}-{0..5}`) | Both horizontal AND vertical gutters simultaneously | Same `0`–`5` scale (`g-0` removes gutters completely!) |

```html
<!-- Tight vertical gap on mobile, generous gaps on large screens -->
<div class="container">
  <div class="row g-3 g-lg-4">
    <div class="col-12 col-md-6"><div class="p-3 border rounded">Card 1</div></div>
    <div class="col-12 col-md-6"><div class="p-3 border rounded">Card 2</div></div>
    <div class="col-12 col-md-6"><div class="p-3 border rounded">Card 3</div></div>
    <div class="col-12 col-md-6"><div class="p-3 border rounded">Card 4</div></div>
  </div>
</div>
```
*(Important: When using large horizontal gutters like `.gx-5` inside `.container-fluid` without extra wrapper padding, add `.overflow-hidden` to `.container-fluid` or `.px-4` so negative row margins never trigger horizontal scrollbars!)*

---

## 2. Nested Grids

Every `.row` you place **inside an existing `.col-*`** starts a brand-new **12-column coordinate system** scaled to that parent column's width:

```html
<div class="container">
  <div class="row g-4">
    <div class="col-12 col-lg-8">
      <div class="p-3 border rounded bg-light">
        <h2 class="h5">Featured Track (8/12 outer)</h2>

        <!-- Nested Grid: resets back to 12 fresh inner columns! -->
        <div class="row g-3 mt-1">
          <div class="col-12 col-sm-6">
            <div class="p-3 bg-white border rounded">Inner Half (6/12)</div>
          </div>
          <div class="col-12 col-sm-6">
            <div class="p-3 bg-white border rounded">Inner Half (6/12)</div>
          </div>
        </div>
      </div>
    </div>

    <div class="col-12 col-lg-4">
      <div class="p-3 border rounded bg-light h-100">Sidebar (4/12 outer)</div>
    </div>
  </div>
</div>
```

---

## 3. Column Offsets (`.offset-*`)

Offsets push a column rightward by adding `margin-left` (`margin-inline-start`) equal to `N` columns (`0`–`11`):

```html
<div class="container">
  <!-- Center a 6-column login card on md+ screens: 3 empty + 6 card + 3 empty = 12 -->
  <div class="row">
    <div class="col-12 col-md-6 offset-md-3">
      <div class="p-4 border rounded-3 bg-white">Centered Enrollment Card</div>
    </div>
  </div>

  <!-- Resetting an offset at a larger breakpoint using .offset-lg-0 -->
  <div class="row mt-3">
    <div class="col-sm-5 col-md-6">Left</div>
    <div class="col-sm-5 offset-sm-2 col-md-6 offset-md-0">Right (offset cleared at md!)</div>
  </div>
</div>
```

---

## 4. Column Ordering (`.order-*`) & Accessibility

Bootstrap provides `.order-{0..5}`, `.order-first` (`order: -1`), and `.order-last` (`order: 6`), plus responsive infixes (`.order-lg-1`, `.order-lg-2`):

```html
<div class="container">
  <div class="row g-4">
    <!-- DOM Order 1: Main Catalog appears FIRST for screen readers & Tab, stays below or beside visually -->
    <main class="col-12 col-lg-9 order-1 order-lg-2">
      <div class="p-4 border rounded">Course Cards (Main Content)</div>
    </main>

    <!-- DOM Order 2: Filter Sidebar moves to the left visually on lg+ -->
    <aside class="col-12 col-lg-3 order-2 order-lg-1">
      <div class="p-4 border rounded">Filter Sidebar</div>
    </aside>
  </div>
</div>
```

### Accessibility Warning for `.order-*`
Just like CSS `order` (Module 53), `.order-*` changes **visual placement only** — keyboard **`Tab`** navigation and screen readers still follow the **HTML DOM order**! Never reorder interactive form inputs or navigation menus chaotically across rows.

---

## 5. Grid Alignment Utilities (`align-items-*`, `align-self-*`, `justify-content-*`)

Because `.row` is a Flex container, Flexbox alignment classes work directly on `.row` and `.col-*`:

| Axis | Applied On | Classes |
|---|---|---|
| **Vertical (Cross Axis)** | `.row` | `.align-items-start`, `.align-items-center`, `.align-items-end`, `.align-items-stretch` *(default)* |
| **Vertical (Single Col)** | `.col-*` | `.align-self-start`, `.align-self-center`, `.align-self-end` |
| **Horizontal (Main Axis)** | `.row` | `.justify-content-start`, `.justify-content-center`, `.justify-content-end`, `.justify-content-between`, `.justify-content-around`, `.justify-content-evenly` |

```html
<!-- Vertically & horizontally centered 2-column hero -->
<div class="container">
  <div class="row align-items-center justify-content-between g-4 py-4">
    <div class="col-12 col-md-6">
      <h1 class="fw-bold">Full-Stack Engineering</h1>
      <p class="mb-0">Aligned cleanly along the vertical center of the row.</p>
    </div>
    <div class="col-12 col-md-5 text-md-end">
      <a href="#catalog" class="btn btn-primary btn-lg">Browse Courses</a>
    </div>
  </div>
</div>
```

---

## Common mistakes
- Forgetting `gy-*` (or `g-*`) when columns stack vertically on phones — leaves top/bottom card borders touching with `0px` vertical gap!
- Forgetting `.offset-lg-0` when an earlier `.offset-md-2` is no longer needed on wide screens (causing columns to wrap prematurely!).
- Overusing `.order-*` to jumble interactive buttons/inputs out of keyboard `Tab` order.
- Putting `align-items-center` on `.row` when you wanted **equal-height cards** (equal-height cards rely on the default `align-items-stretch` + `.h-100` on `.card`!).

## Practical exercise
1. Build a 4-card grid using `.row-cols-1 .row-cols-md-2 .g-2 .g-md-4` and inspect Computed padding/margins on `.row` and `.col` in DevTools as you resize across `768px`.
2. Center a 6-column form card using `.col-12 .col-md-6 .offset-md-3`, then also compare centering it with `.row .justify-content-center` + `.col-12 .col-md-6`.
3. Build a layout where `<main>` sits first in DOM (`order-1 order-lg-2`) and `<aside>` sits second (`order-2 order-lg-1`), and test pressing `Tab` across links on desktop to observe DOM vs. visual order.

## Knowledge check
1. What is the difference between `gx-4`, `gy-4`, and `g-4` on a Bootstrap `.row`?
2. When nesting a `.row` inside a `.col-lg-8`, how many columns does the inner nested grid have?
3. Give two ways to center a single `.col-md-6` block inside a 12-column `.row`.
4. Why must `.order-*` be used carefully on interactive elements like buttons and form fields?
5. Why should you avoid adding `.align-items-center` to a `.row` of cards that are meant to match each other's height?

## Quick revision
- Use **`g-*`**, **`gx-*`**, and **`gy-*`** (especially `gy-*` for mobile stacking) to control grid gutters without breaking column widths.
- **Nested `.row`s** inside a `.col-*` create fresh 12-column grids; **`.offset-*`** shifts columns right (`offset-{bp}-0` resets).
- Align rows with **`.align-items-*`** / **`.justify-content-*`**, and keep **`.order-*`** aligned with logical keyboard `Tab` flow.
