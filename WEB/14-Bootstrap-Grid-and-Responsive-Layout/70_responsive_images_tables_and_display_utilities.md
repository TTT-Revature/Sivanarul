# 70. Responsive Images, Tables, and Display Utilities

## Learning objectives
- Prevent horizontal overflow and distortion across viewports using **`.img-fluid`**, **`.img-thumbnail`**, and **`.figure`** helpers.
- Style accessible HTML tables using Bootstrap's opt-in **`.table`** modifiers and **`.table-responsive{-bp}`** wrappers.
- Combine **display utilities** (`.d-*`, `.d-{bp}-*`, `.d-print-*`) with grids, images, and tables for clean responsive page layout.

---

## 1. Responsive Images (`.img-fluid`)

A large `1600×900` image inside a narrow `360px` mobile column overflows the page horizontally unless constrained. Bootstrap's **`.img-fluid`** sets `max-width: 100%; height: auto;` so images scale down proportionally inside any container or column while never stretching wider than their natural resolution!

```html
<!-- Scales cleanly inside any .col-* or .card -->
<img
  src="assets/dashboard-preview.png"
  class="img-fluid rounded-3 border"
  width="1200"
  height="675"
  alt="BookNest responsive dashboard preview"
/>
```
*(Always keep `width` and `height` HTML attributes alongside `.img-fluid` so browsers reserve the exact aspect ratio before the image finishes downloading — preventing Cumulative Layout Shift!)*

### Image Styling & Alignment Patterns
| Class / Pattern | Purpose |
|---|---|
| **`.img-fluid`** | `max-width: 100%; height: auto;` — responsive scaling inside columns |
| **`.img-thumbnail`** | Adds `1px` border, `0.25rem` padding, and slight corner rounding (`max-width: 100%; height: auto;` included!) |
| **`.rounded` / `.rounded-circle`** | Soft corners or circular avatars (`width="48" height="48"` square images) |
| **`.mx-auto .d-block`** | Centers a fixed-width image horizontally (`<img>` is `inline` by default, so `.d-block` is required for `mx-auto`!) |
| **`.figure` / `.figure-img` / `.figure-caption`** | Semantic `<figure>` + `<figcaption>` pairing with clean muted captions |

```html
<figure class="figure">
  <img src="assets/architecture.png" class="figure-img img-fluid rounded-3" alt="Layered service diagram" />
  <figcaption class="figure-caption text-end">Figure 1: BookNest layered package architecture.</figcaption>
</figure>
```

---

## 2. Tables (`.table` & `.table-responsive`)

Remember from Module 63: **Reboot** deliberately strips table styling back to minimal defaults so third-party widgets (date pickers, calendars) aren't broken. Bootstrap table styles are strictly **opt-in** via `.table`:

```html
<div class="table-responsive-md">
  <table class="table table-striped table-hover align-middle mb-0">
    <caption class="caption-top fw-semibold">Weekly Live Mentor Schedule (IST)</caption>
    <thead class="table-dark">
      <tr>
        <th scope="col">Day</th>
        <th scope="col">Engineering Track</th>
        <th scope="col">Topics Covered</th>
        <th scope="col">Time</th>
      </tr>
    </thead>
    <tbody class="table-group-divider">
      <tr>
        <th scope="row">Monday</th>
        <td>Python &amp; Testing</td>
        <td>OOP, pytest fixtures, exceptions</td>
        <td>10:00 AM – 01:00 PM</td>
      </tr>
      <tr class="table-primary">
        <th scope="row">Wednesday</th>
        <td>MongoDB Architecture</td>
        <td>ESR indexing, aggregation, ACID</td>
        <td>02:00 PM – 05:00 PM</td>
      </tr>
      <tr>
        <th scope="row">Friday</th>
        <td>Bootstrap &amp; Responsive UI</td>
        <td>12-column grid, Flex utilities, ARIA</td>
        <td>03:00 PM – 05:00 PM</td>
      </tr>
    </tbody>
  </table>
</div>
```

### Common Table Classes
| Class | Visual Effect |
|---|---|
| **`.table`** | Required base padding, bottom borders, and full `100%` width |
| **`.table-striped`** / **`.table-striped-columns`** | Zebra striping on alternating rows or columns |
| **`.table-hover`** | Subtle highlight on row hover inside `<tbody>` |
| **`.table-bordered`** / **`.table-borderless`** | Adds borders on all sides or removes all internal borders |
| **`.table-sm`** | Cuts cell padding in half for dense admin dashboards |
| **`.align-middle`** | Vertically centers single-line cells next to multi-line wrapped cells |
| **`.table-primary` / `.table-dark`** | Colors `<thead>`, `<tr>`, or individual `<td>` cells cleanly |
| **`.table-responsive{-sm\|md\|lg\|xl\|xxl}`** | Wraps `<table>` with `overflow-x: auto` below the breakpoint so wide tables scroll horizontally inside the container instead of breaking the whole mobile page! |

---

## 3. Display Utilities Alongside Grids, Images, and Tables

Combine **`.d-*`** and **`.d-{bp}-*`** with grid columns, images, and tables to keep narrow viewports crisp without duplicating content:

```html
<!-- Hide decorative hero illustration on phones, show cleanly at >= 768px -->
<div class="row align-items-center g-4">
  <div class="col-12 col-md-7">
    <h1 class="fw-bold">Responsive Course Catalog</h1>
    <p class="mb-0">Works cleanly across phones, tablets, and wide monitors.</p>
  </div>
  <div class="col-md-5 d-none d-md-block">
    <img src="assets/hero-ui.svg" class="img-fluid rounded-4" alt="Course layout preview" />
  </div>
</div>
```

### Helpful Display Combinations
- **Responsive table columns or badges:** `<th class="d-none d-md-table-cell">Instructor</th>` and `<td class="d-none d-md-table-cell">Arul</td>` hides secondary table columns cleanly on phones while keeping `display: table-cell` at `md+`! *(Notice: NEVER use `.d-md-block` on a `<td>` or `<th>` — table cells MUST restore with **`d-md-table-cell`**, not `d-md-block`!)*
- **Print-clean views:** Add `.d-print-none` on navigation/filters and `.d-none .d-print-block` on a print header when users print timetables or receipts (`Ctrl + P`).

---

## Common mistakes
- Putting `.mx-auto` on an `<img>` without `.d-block` (`<img>` defaults to `inline`, so auto margins have zero effect!).
- Putting `.table-responsive` directly on `<table>` instead of wrapping `<table>` inside `<div class="table-responsive">` (`overflow-x: auto` only works cleanly on a block wrapper around `<table>`).
- Using `.d-none .d-md-block` on `<td>` or `<th>` cells — `display: block` breaks table column alignment! Always use **`.d-none .d-md-table-cell`** for table cells and **`.d-md-table-row`** for `<tr>`.
- Omitting `alt` text on informative images or forgetting `scope="col"` / `scope="row"` on table headers.

## Practical exercise
1. Place a wide `1200×600` image inside a `.col-12 .col-md-4` column first *without* `.img-fluid`, observe horizontal overflow in `360px` DevTools, then add `.img-fluid` and confirm zero overflow.
2. Build a 5-column course timetable inside `<div class="table-responsive">` with `.table .table-striped .table-hover .align-middle`, and hide the 4th column on `< md` phones using `.d-none .d-md-table-cell`.
3. Add a `.figure` block with `.figure-img .img-fluid` and `.figure-caption`.

## Knowledge check
1. What exact CSS properties does Bootstrap's `.img-fluid` apply, and why should you still set HTML `width` and `height` attributes?
2. Why does `class="mx-auto"` fail to center an `<img>` unless `.d-block` is also present?
3. Where must `.table-responsive` be placed relative to `<table class="table">`?
4. Why is `.d-none .d-md-block` wrong for hiding/showing a `<td>` cell, and which display class should you use instead?
5. Name three modifier classes that enhance a base `.table` for readability.

## Quick revision
- **`.img-fluid`** (`max-width: 100%; height: auto`) scales images safely inside grid columns; use **`.mx-auto .d-block`** to center them.
- Opt into table styling with **`.table`** + modifiers (`.table-striped`, `.table-hover`, `.align-middle`) inside a **`<div class="table-responsive">`** wrapper.
- Match element semantics with display utilities (**`.d-md-table-cell`** on `<td>`/`<th>`, **`.d-print-none`** for clean printing).
