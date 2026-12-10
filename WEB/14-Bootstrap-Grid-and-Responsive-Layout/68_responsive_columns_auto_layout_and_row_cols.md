# 68. Responsive Column Widths, Auto-Layout Columns, and `row-cols`

## Learning objectives
- Combine **breakpoint infixes** (`sm`, `md`, `lg`, `xl`, `xxl`) on `.col-{bp}-{1..12}` to adapt multi-column grids across phones, tablets, and desktops.
- Use **auto-layout columns** (`.col` for equal splitting and `.col-auto` / `.col-{bp}-auto` for content-sized columns).
- Simplify uniform card grids using **`row-cols-*`** directly on the `.row` parent.

---

## 1. Responsive Column Widths (`.col-{bp}-{n}`)

Unprefixed `.col-*` locks column widths at **every** viewport (`xs` and up). For real websites, combine responsive classes so layouts stack cleanly on phones and spread out on tablets/desktops:

```html
<div class="container">
  <div class="row g-3">
    <!-- Phone: 100% (12 cols default) | Tablet (md): 8 cols | Desktop (lg): 9 cols -->
    <main class="col-12 col-md-8 col-lg-9">
      <div class="p-4 border rounded-3 bg-white">Course Catalog Area</div>
    </main>

    <!-- Phone: 100% | Tablet (md): 4 cols | Desktop (lg): 3 cols -->
    <aside class="col-12 col-md-4 col-lg-3">
      <div class="p-4 border rounded-3 bg-white">Track Filters</div>
    </aside>
  </div>
</div>
```

### Stacking by Default (`col-12` vs. Omitting Base Width)
Because Bootstrap is mobile-first, a column with only `class="col-md-6"` automatically takes `100%` width below `768px`, then switches to `50%` at `md` (`>= 768px`) and stays `50%` at `lg`/`xl`/`xxl`. Writing `col-12 col-md-6` makes the mobile intention extra explicit for teammates!

### Multi-Breakpoint Grid Progression Example
```html
<!-- 1 per row on xs -> 2 per row on sm -> 3 per row on lg -> 4 per row on xxl -->
<div class="row g-4">
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">Course 1</div>
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">Course 2</div>
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">Course 3</div>
  <div class="col-12 col-sm-6 col-lg-4 col-xxl-3">Course 4</div>
</div>
```

---

## 2. Auto-Layout Columns (`.col` & `.col-auto`)

Sometimes you don't want to calculate 12s — Bootstrap's Flexbox grid supports two automatic sizing modes:

### A. Equal-Width Columns (`.col` / `.col-{bp}`)
Using **`.col`** with **no number** divides available space equally among siblings (`flex: 1 0 0%`):
```html
<div class="row g-3 mb-3">
  <div class="col">1 of 3 (equal)</div>
  <div class="col">2 of 3 (equal)</div>
  <div class="col">3 of 3 (equal)</div>
</div>

<!-- Mix one explicit column with equal auto columns! -->
<div class="row g-3">
  <div class="col">Auto-fills remaining left space (3 cols)</div>
  <div class="col-6">Fixed 6 cols (50%)</div>
  <div class="col">Auto-fills remaining right space (3 cols)</div>
</div>
```
*(Responsive `.col-md` stacks at `100%` on `<768px` and splits equally side-by-side at `md+`!)*

### B. Variable Content-Width Columns (`.col-auto` / `.col-{bp}-auto`)
Using **`.col-auto`** shrinks/expands the column strictly to fit its inner text or button width (`width: auto; max-width: 100%`):
```html
<div class="row align-items-center g-3">
  <div class="col-auto">
    <span class="badge text-bg-primary">NEW</span>
  </div>
  <div class="col">
    Full-width stretching search input or course description
  </div>
  <div class="col-auto">
    <button type="button" class="btn btn-dark">Filter</button>
  </div>
</div>
```

---

## 3. Uniform Grids with `.row-cols-*`

Instead of copying `class="col-12 col-sm-6 col-lg-4"` onto 12 separate cards, set the column count **once** on `.row` using **`.row-cols-{1..6}`** or **`.row-cols-{bp}-{1..6}`** and leave every child simply as **`class="col"`**!

```html
<!-- 1 col on mobile | 2 cols at md | 3 cols at lg -->
<div class="row row-cols-1 row-cols-md-2 row-cols-lg-3 g-4">
  <div class="col"><article class="card h-100 p-3">Python Track</article></div>
  <div class="col"><article class="card h-100 p-3">SQL Track</article></div>
  <div class="col"><article class="card h-100 p-3">MongoDB Track</article></div>
  <div class="col"><article class="card h-100 p-3">REST APIs Track</article></div>
  <div class="col"><article class="card h-100 p-3">CSS Grid Track</article></div>
  <div class="col"><article class="card h-100 p-3">Bootstrap 5 Track</article></div>
</div>
```

### Bonus: `.row-cols-auto` and Mixing Overrides
- **`.row-cols-auto`**: Sizes all child `.col` columns strictly to their natural content width.
- **Individual override:** Inside `.row-cols-md-3`, giving one featured card `class="col col-md-8"` lets it override the 1/3 rule cleanly while siblings keep `1/3` width!

---

## Common mistakes
- Putting `class="col-sm-6 col-lg-4"` on 20 cards manually and forgetting one card's `col-lg-4` — use `.row-cols-1 .row-cols-sm-2 .row-cols-lg-3` on `.row` with `.col` children instead!
- Using `.col-xs-6` (invalid in Bootstrap 5 — omit `xs` and write `.col-6`!).
- Expecting 5 equal columns using `col-2.4` (invalid! Use `.row-cols-5` or 5 sibling `.col` elements, which split `100% / 5 = 20%` cleanly without 12-divisibility issues!).
- Forgetting `row-cols-1` on mobile when writing `.row-cols-md-3` alongside `.col` children — without `row-cols-1` (or `col-12`), plain `.col` tries to cram all 6 cards into 1 cramped horizontal row on `360px` phones!

## Practical exercise
1. Build a 5-item metric strip using five `.col` elements (or `.row-cols-1 .row-cols-sm-2 .row-cols-lg-5`) — notice Bootstrap handles 5 equal columns (`20%`) effortlessly even though `12` isn't divisible by `5`!
2. Create a search toolbar row combining `.col-auto` (label), `.col` (stretching `<input>`), and `.col-auto` (Submit button).
3. Refactor a 6-card grid from repeated `.col-12 .col-md-6 .col-xl-4` classes into a single `.row .row-cols-1 .row-cols-md-2 .row-cols-xl-3` container.

## Knowledge check
1. How does `.col` differ from `.col-auto` inside a `.row`?
2. Why does `class="row row-cols-md-3"` with `<div class="col">` children behave poorly on `360px` phones unless you also include `row-cols-1`?
3. How can you create **5 equal columns** in Bootstrap 5 even though 12 does not divide evenly by 5?
4. Write the responsive classes for a main + sidebar split that stacks vertically on phones, becomes `7 / 5` on `md` tablets, and becomes `9 / 3` on `lg` desktops.
5. Can an individual child `.col` override the width set by `.row-cols-3`? How?

## Quick revision
- Combine **`.col-{bp}-{1..12}`** for explicit mobile-first column proportions.
- Use **`.col`** for equal auto-fill splitting (even 5 or 7 columns!) and **`.col-auto`** for content-hugging columns.
- Use **`.row-cols-1 .row-cols-md-2 .row-cols-lg-3`** on `.row` for clean, DRY responsive card grids.
