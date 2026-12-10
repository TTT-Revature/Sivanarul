# 64. Containers, Breakpoints, and Mobile-First Responsive Utilities

## Learning objectives
- Master Bootstrap 5's **six mobile-first breakpoints** (`xs` through `xxl`) and underlying `@media (min-width: ...)` rules.
- Choose accurately between **`.container`**, **`.container-{breakpoint}`**, and **`.container-fluid`**.
- Combine **breakpoint infixes** (`sm`, `md`, `lg`, `xl`, `xxl`) inside utility classes to adapt visibility, layout direction, alignment, and spacing across viewports.

---

## 1. Bootstrap 5 Breakpoints (Mobile-First!)

Bootstrap defines **six default responsive tiers** driven by `@media (min-width: ...)` queries. Notice there is **no infix** for extra-small (`xs`) — unprefixed classes apply from `0px` upward!

| Breakpoint Tier | Class Infix | Viewport Width | Typical Device Category |
|---|---|---|---|
| **Extra small** | *(none)* | `< 576px` | Portrait phones (`360px`, `390px`) |
| **Small** | `sm` | `>= 576px` | Landscape phones |
| **Medium** | `md` | `>= 768px` | Tablets (`iPad` portrait) |
| **Large** | `lg` | `>= 992px` | Laptops & small desktops |
| **Extra large** | `xl` | `>= 1200px` | Standard desktop monitors |
| **Extra extra large** | `xxl` | `>= 1400px` | Wide monitors |

### How Mobile-First Cascade Works
Because Bootstrap uses **`min-width`** (upward inheritance), setting a style at `md` (`>= 768px`) automatically keeps applying at `lg`, `xl`, and `xxl` unless you override it at a higher tier:

```text
0px -------- 576px (sm) ---- 768px (md) ---- 992px (lg) ---- 1200px (xl) ---- 1400px (xxl)
|  base rules  |               |               |
|  .p-3        |               |               |
|  .flex-column|               |--> .p-md-5    |
|              |               |--> .flex-md-row (stays row at lg, xl, xxl!)
```

---

## 2. Containers: `.container`, `.container-{breakpoint}`, and `.container-fluid`

Containers center your content horizontally, cap line lengths on wide monitors, and add clean left/right gutter padding (`--bs-gutter-x: 1.5rem`, meaning `0.75rem` on each side).

### Max-Width Across All Breakpoints (Bootstrap 5.3)

| Container Class | `< 576px` | `>= 576px` (`sm`) | `>= 768px` (`md`) | `>= 992px` (`lg`) | `>= 1200px` (`xl`) | `>= 1400px` (`xxl`) |
|---|---|---|---|---|---|---|
| **`.container`** | `100%` | `540px` | `720px` | `960px` | `1140px` | `1320px` |
| **`.container-sm`** | `100%` | `540px` | `720px` | `960px` | `1140px` | `1320px` |
| **`.container-md`** | `100%` | `100%` | `720px` | `960px` | `1140px` | `1320px` |
| **`.container-lg`** | `100%` | `100%` | `100%` | `960px` | `1140px` | `1320px` |
| **`.container-xl`** | `100%` | `100%` | `100%` | `100%` | `1140px` | `1320px` |
| **`.container-xxl`** | `100%` | `100%` | `100%` | `100%` | `100%` | `1320px` |
| **`.container-fluid`** | `100%` | `100%` | `100%` | `100%` | `100%` | `100%` |

### When to Choose Each Container
1. **`.container`**: Default choice for landing pages, articles, and centered sections — snaps cleanly to fixed readable widths at each tier.
2. **`.container-fluid`**: Edge-to-edge full width on every screen (ideal for full-bleed admin dashboards, maps, or wrapping a full-width background section with an inner `.container`).
3. **`.container-lg` / `.container-xl`**: Keeps full width on phones and tablets where screen space is scarce, then locks into a centered max-width only on desktop screens (`>= 992px` or `>= 1200px`).

### Full-Bleed Background + Centered Content Pattern
```html
<!-- Dark header stretches 100% edge-to-edge, while content aligns neatly inside .container -->
<section class="bg-dark text-light py-5">
  <div class="container">
    <h1>BookNest Engineering</h1>
    <p class="mb-0">Full-width background band with cleanly aligned inner content.</p>
  </div>
</section>
```

---

## 3. Mobile-First Responsive Utilities

Most Bootstrap layout, spacing, display, and alignment utilities accept an optional **`-{breakpoint}-`** infix right before the value:

```text
Pattern:  .{property}-{breakpoint}-{value}

Examples:
  .d-none .d-md-block          -> Hidden on mobile; becomes block at >= 768px
  .flex-column .flex-lg-row    -> Stacks vertically on phones/tablets; horizontal row at >= 992px
  .text-center .text-md-start  -> Centered on phones; left-aligned on >= 768px
  .p-3 .p-md-5                 -> Compact 1rem padding on phones; spacious 3rem padding at >= 768px
```

### Common Responsive Utility Recipes

#### 1. Show/Hide by Screen Size
```html
<!-- Mobile-only CTA button -->
<a href="#enroll" class="btn btn-primary d-block d-md-none">Enroll Now</a>

<!-- Desktop-only inline track badge -->
<span class="badge text-bg-info d-none d-lg-inline-block">Updated for 2026</span>
```

#### 2. Stack on Mobile, Side-by-Side on Tablet/Desktop
```html
<div class="d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-center gap-3">
  <div>
    <h2 class="mb-1">Python Engineering Track</h2>
    <p class="mb-0 text-body-secondary">Syntax, OOP, pytest, and async concurrency.</p>
  </div>
  <a href="#syllabus" class="btn btn-outline-primary">View Syllabus</a>
</div>
```

#### 3. Responsive Spacing & Gap
```html
<section class="py-4 py-lg-5">
  <div class="container">
    <div class="d-flex flex-column flex-md-row gap-3 gap-lg-4">
      <div class="p-3 p-md-4 border rounded-3 w-100">Module A</div>
      <div class="p-3 p-md-4 border rounded-3 w-100">Module B</div>
    </div>
  </div>
</section>
```

---

## Common mistakes
- Writing `.d-xs-none` or `.mt-xs-3` — **there is NO `xs` infix** in Bootstrap 5! Use `.d-none` and `.mt-3` for extra-small/all screens.
- Writing `.d-md-none` thinking it hides *only* on `md` tablets — because Bootstrap is mobile-first (`min-width`), `.d-md-none` hides on `md`, `lg`, `xl`, AND `xxl`! To show again on `lg+`, write `.d-md-none .d-lg-block`.
- Nesting `.container` directly inside another `.container` (doubles horizontal padding and restricts inner width unintentionally).
- Adding `padding-left: 0` inside custom CSS on `.container` without remembering Bootstrap expects its horizontal gutter padding on phones so text never touches screen edges.

## Practical exercise
1. Create a test page with three stacked boxes: `.container`, `.container-lg`, and `.container-fluid`, each with `.border .p-3 .mb-3`.
2. Open DevTools Device Toolbar (`Ctrl + Shift + M`) and resize smoothly from `360px` → `600px` → `800px` → `1024px` → `1440px`, inspecting Computed `max-width` on each container at every tier.
3. Build a banner using `.d-flex .flex-column .flex-md-row .text-center .text-md-start` plus a side badge using `.d-none .d-md-inline-block` and verify the transitions at exactly `767px` vs `768px`.

## Knowledge check
1. List Bootstrap 5's six breakpoint tiers and their `min-width` pixel thresholds.
2. Why is there no `xs` breakpoint infix (like `.d-xs-block`) in Bootstrap 5?
3. How do `.container`, `.container-lg`, and `.container-fluid` behave differently at `768px` (`md`)?
4. What does `class="d-none d-md-flex d-xl-none"` do across mobile, tablet/laptop, and extra-large desktop screens?
5. Why should you place a full-bleed background class (`bg-dark`) on an outer `<section>` and put `.container` *inside* it rather than putting `bg-dark` on `.container`?

## Quick revision
- Bootstrap 5 breakpoints are **mobile-first (`min-width`)**: unprefixed (`0px+`), `sm` (`576px`), `md` (`768px`), `lg` (`992px`), `xl` (`1200px`), `xxl` (`1400px`).
- Use **`.container`** for stepped max-widths (`540px` to `1320px`), **`.container-{bp}`** to stay `100%` wide until a threshold, and **`.container-fluid`** for always `100%` width.
- Apply **`-{bp}-` infixes** on utilities (`.d-md-flex`, `.p-lg-5`, `.text-md-start`) so layouts adapt cleanly with zero custom media queries.
