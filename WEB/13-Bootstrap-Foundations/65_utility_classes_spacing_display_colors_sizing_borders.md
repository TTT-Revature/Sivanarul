# 65. Utility Classes for Spacing, Display, Colors, Sizing, and Borders

## Learning objectives
- Apply Bootstrap 5 **spacing utilities** (`m-*`, `p-*`, logical `s`/`e`, `auto`, and `.gap-*`) using Bootstrap's `rem` `$spacer` scale.
- Control layout and visibility with **display utilities** (`.d-*`, `.d-{bp}-*`, `.d-print-*`).
- Style surfaces, dimensions, and framing rapidly using **color (`text-*`, `bg-*`, `text-bg-*`)**, **sizing (`w-*`, `h-*`, `vh-*`)**, and **border (`border-*`, `rounded-*`)** classes.

---

## 1. Spacing Utilities (`m-*`, `p-*`, and `.gap-*`)

Bootstrap builds margin and padding classes from a simple formula:

```text
Formula:  {property}{sides}-{breakpoint?}-{size}
```

### Properties & Sides
| Property | Meaning | Side | Meaning |
|---|---|---|---|
| `m` | `margin` | `t` / `b` | `top` / `bottom` |
| `p` | `padding` | `s` / `e` | `start` (left in LTR) / `end` (right in LTR) |
| | | `x` / `y` | horizontal (`start` + `end`) / vertical (`top` + `bottom`) |
| | | *(blank)* | all 4 sides |

*(Bootstrap 5 replaced Bootstrap 4's `ml-*`/`mr-*` with logical **`ms-*` (`margin-start`)** and **`me-*` (`margin-end`)** so RTL languages flip automatically!)*

### Size Scale (`$spacer = 1rem = 16px`)
| Scale | CSS Value | Common Use |
|---|---|---|
| `0` | `0` | Reset unwanted Reboot bottom margin (`mb-0`) |
| `1` | `0.25rem` (`4px`) | Tight badge/icon spacing |
| `2` | `0.5rem` (`8px`) | Compact inner button/label gaps |
| `3` | `1rem` (`16px`) | Standard paragraph/card margin (`mb-3`, `p-3`) |
| `4` | `1.5rem` (`24px`) | Comfortable card/panel padding (`p-4`) |
| `5` | `3rem` (`48px`) | Generous hero/section vertical spacing (`py-5`) |
| `auto` | `auto` | Center block (`mx-auto`) or push flex items apart (`ms-auto`) |

### Flexbox & Grid Gap (`.gap-*`)
Instead of putting margins on individual flex children, apply **`.gap-{0..5}`** (or `.row-gap-*` / `.column-gap-*`) directly on the `.d-flex` or `.d-grid` parent:
```html
<div class="d-flex flex-wrap gap-3">
  <a href="#" class="btn btn-primary">Enroll</a>
  <a href="#" class="btn btn-outline-secondary">Syllabus</a>
</div>
```

---

## 2. Display Utilities (`.d-*`)

Toggle any element's CSS `display` property directly in HTML — including responsive breakpoint variants (`.d-{bp}-{value}`):

| Class | CSS Applied | Typical Use |
|---|---|---|
| `.d-none` | `display: none !important;` | Hide element completely (responsive toggling with `.d-md-block`) |
| `.d-block` | `display: block !important;` | Make `<a>` or `<span>` span full block line |
| `.d-inline` / `.d-inline-block` | `inline` / `inline-block` | Keep elements inline or allow vertical padding on links |
| `.d-flex` / `.d-inline-flex` | `flex` / `inline-flex` | Turn element into a Flexbox container (pair with `gap-*`, `justify-content-*`, `align-items-*`) |
| `.d-grid` | `grid` | Turn element into a CSS Grid container (pair with `gap-*`) |
| `.d-print-none` / `.d-print-block` | `@media print` display | Hide navbars/buttons when printing a page (`Ctrl + P`) |

```html
<!-- Center a navbar logo on left, push nav links right via ms-auto -->
<div class="d-flex align-items-center p-3 border-bottom">
  <span class="fw-bold">BookNest</span>
  <nav class="ms-auto d-flex gap-3">
    <a href="#tracks">Tracks</a>
    <a href="#pricing">Pricing</a>
  </nav>
</div>
```

---

## 3. Color Utilities (`text-*`, `bg-*`, `text-bg-*`)

Bootstrap 5.3 uses semantic color tokens backed by `--bs-*` CSS variables:

| Utility Pattern | Examples | Notes |
|---|---|---|
| **Foreground Text** | `.text-primary`, `.text-success`, `.text-danger`, `.text-dark`, `.text-light`, `.text-body-secondary` | Sets text `color` only (check background contrast!) |
| **Background Fill** | `.bg-primary`, `.bg-dark`, `.bg-light`, `.bg-white`, `.bg-body-tertiary`, `.bg-transparent` | Sets `background-color` only — you must ensure readable text color! |
| **Subtle Tints (v5.3)** | `.bg-primary-subtle .text-primary-emphasis`, `.bg-success-subtle .text-success-emphasis` | Soft tinted surface paired with dark readable text |
| **Contrast Pair Helpers** | `.text-bg-primary`, `.text-bg-dark`, `.text-bg-warning`, `.text-bg-success` | Sets **both** background color AND an accessible contrasting foreground color automatically! |
| **Opacity Modifiers** | `.bg-opacity-75`, `.bg-opacity-25`, `.text-opacity-75` | Adjusts alpha channel without fading child elements like `opacity` would |

### Why `.text-bg-*` Prevents Contrast Bugs
```html
<!-- ❌ Risky: dark text on .bg-dark is unreadable! -->
<span class="badge bg-dark">New</span>

<!-- ✅ Safe: .text-bg-dark sets BOTH dark bg AND light text automatically -->
<span class="badge text-bg-dark">New</span>

<!-- ✅ Subtle status callout with strong readable emphasis text -->
<div class="p-3 bg-primary-subtle text-primary-emphasis border border-primary-subtle rounded-3">
  Enrollment opens Monday at 10:00 AM IST.
</div>
```

---

## 4. Sizing Utilities (`w-*`, `h-*`, `mw-*`, `vh-*`)

Size elements relative to their **parent container** (`%`) or the **browser viewport** (`vw`/`vh`):

| Category | Classes | CSS Equivalent |
|---|---|---|
| **Relative Width** | `.w-25`, `.w-50`, `.w-75`, `.w-100`, `.w-auto` | `width: 25%` / `50%` / `75%` / `100%` / `auto` |
| **Relative Height** | `.h-25`, `.h-50`, `.h-75`, `.h-100`, `.h-auto` | `height: 25%` / `50%` / `75%` / `100%` / `auto` *(parent needs defined height)* |
| **Max Constraints** | `.mw-100`, `.mh-100` | `max-width: 100%`, `max-height: 100%` (keeps images from overflowing!) |
| **Viewport Sizing** | `.vw-100`, `.vh-100`, `.min-vw-100`, `.min-vh-100` | `width: 100vw`, `height: 100vh`, `min-height: 100vh` |

*(Note: Unlike spacing and display utilities, built-in `w-*` and `h-*` sizing utilities are **not** responsive by default in precompiled Bootstrap 5 CSS — classes like `w-md-50` do not exist unless enabled in Sass!)*

```html
<!-- Sticky-footer layout using d-flex + flex-column + min-vh-100 + mt-auto -->
<body class="d-flex flex-column min-vh-100">
  <header class="p-3 border-bottom">Header</header>
  <main class="container py-4">Main content</main>
  <footer class="mt-auto py-3 bg-body-tertiary text-center">Footer</footer>
</body>
```

---

## 5. Border and Radius Utilities (`border-*`, `rounded-*`)

Add hairline dividers, accent outlines, widths, and corner radii without touching CSS:

| Category | Classes | Result |
|---|---|---|
| **Add Borders** | `.border`, `.border-top`, `.border-end`, `.border-bottom`, `.border-start` | `1px solid var(--bs-border-color)` |
| **Remove Borders** | `.border-0`, `.border-top-0`, `.border-end-0`, `.border-bottom-0`, `.border-start-0` | Strips border on specific sides |
| **Border Color** | `.border-primary`, `.border-success`, `.border-danger`, `.border-dark`, `.border-secondary-subtle` | Colors the border cleanly |
| **Border Width** | `.border-1`, `.border-2`, `.border-3`, `.border-4`, `.border-5` | Thickness from `1px` to `5px` |
| **Border Radius** | `.rounded`, `.rounded-0` .. `.rounded-5` | Sharp (`0`) up to large card rounding (`rounded-4`, `rounded-5`) |
| **Shapes & Sides** | `.rounded-circle`, `.rounded-pill`, `.rounded-top`, `.rounded-bottom-0` | Circular avatars (`50%`), pill badges (`50rem`), directional rounding |

```html
<!-- Accent feature card built purely from utility classes -->
<article class="p-4 bg-white border border-primary border-2 rounded-4">
  <span class="badge text-bg-primary rounded-pill mb-2">Popular</span>
  <h2 class="h4 mb-2">Full-Stack Web Track</h2>
  <p class="text-body-secondary mb-0">HTML5, CSS Grid, Bootstrap 5, and REST APIs.</p>
</article>
```

---

## Common mistakes
- Using Bootstrap 4 directional names (`ml-3`, `pr-2`, `text-left`) instead of Bootstrap 5 logical names (**`ms-3`**, **`pe-2`**, **`text-start`**).
- Pairing `.bg-primary` or `.bg-dark` without adding `.text-white`/`.text-light` — prefer **`.text-bg-primary`** / **`.text-bg-dark`** so contrast stays accessible automatically.
- Setting `.h-100` on a child whose parent has `height: auto` (nothing stretches unless the parent is a flex/grid stretch container or has an explicit/min height).
- Putting `.border-primary` *without* `.border` first (`border-primary` sets `border-color` only, whereas `.border` sets `border-width` and `border-style: solid`!).

## Practical exercise
1. Build a sticky-footer profile card page using **zero custom CSS**: apply `.d-flex .flex-column .min-vh-100` on `<body>`, `.mt-auto` on `<footer>`, and a centered `.w-75 .mx-auto .p-4 .border .border-2 .border-primary .rounded-4` card.
2. Add three pill badges using `.text-bg-success .rounded-pill`, `.bg-warning-subtle .text-warning-emphasis .rounded-pill`, and `.text-bg-dark .rounded-pill`.
3. Add `.d-print-none` to `<header>` and open Print Preview (`Ctrl + P`) to verify the header hides cleanly on paper.

## Knowledge check
1. What CSS values do Bootstrap's spacing scale sizes `0`, `1`, `2`, `3`, `4`, and `5` correspond to?
2. Why did Bootstrap 5 replace `ml-*` and `mr-*` with `ms-*` and `me-*`?
3. What advantage does `.text-bg-primary` have over `.bg-primary` alone?
4. Why does `<div class="border-danger p-3">` show **no border** unless you also add `.border`?
5. How do `.vh-100` and `.min-vh-100` differ when page content grows taller than the screen?

## Quick revision
- **Spacing (`m`/`p` + `t/b/s/e/x/y` + `0..5`/`auto`)** and **`.gap-*`** follow a `1rem` `$spacer` scale with RTL-friendly `s`/`e` sides.
- **Display (`.d-*`, `.d-{bp}-*`, `.d-print-*`)** controls layout mode and responsive visibility.
- **Colors (`.text-bg-*`, `.bg-*-subtle`)**, **Sizing (`.w-*`, `.mw-100`, `.min-vh-100`)**, and **Borders (`.border`, `.border-{color}`, `.rounded-*`)** build polished UIs directly in HTML.
