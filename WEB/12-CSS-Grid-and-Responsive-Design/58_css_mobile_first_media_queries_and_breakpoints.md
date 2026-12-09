# 58. Mobile-First Media Queries, Breakpoints, and Viewport Metadata

## Learning objectives
- Understand why **`<meta name="viewport">`** is mandatory for responsive CSS to work on phones.
- Write clean **mobile-first** CSS using **`min-width`** media queries instead of desktop-first `max-width` overrides.
- Choose **content-driven breakpoints** instead of targeting specific phone brands.

---

## 1. Viewport Metadata (Why Mobile Layouts Fail Without It!)
Without `<meta name="viewport">`, mobile browsers pretend to have a `980px`-wide virtual desktop screen and zoom everything out tiny — ignoring your mobile media queries completely!

Always include this inside `<head>` on every HTML page:
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
```
- `width=device-width`: sets CSS viewport width to match the phone's real logical CSS pixels (`360px`, `390px`, etc.).
- `initial-scale=1.0`: sets initial zoom to `100%` without locking user zoom (`never` add `user-scalable=no`, which breaks accessibility!).

---

## 2. Mobile-First (`min-width`) vs. Desktop-First (`max-width`)

### Why Mobile-First is standard
1. **Simpler CSS:** Mobile layout is usually a clean single column (minimal CSS!). You **progressively enhance** with multi-column Grids/sidebars as space grows using `@media (min-width: ...)`.
2. **Less overriding:** Desktop-first writes 3-column rules first and then has to *undo* margins, floats, and widths inside `max-width` media queries!

```css
/* 1. Base styles apply to ALL screens (mobile-first: 1 column!) */
.dashboard-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1rem;
}

/* 2. Medium screens (Tablets / small laptops >= 640px) */
@media (min-width: 640px) {
  .dashboard-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

/* 3. Wide screens (Desktops >= 1024px) */
@media (min-width: 1024px) {
  .dashboard-grid {
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1.5rem;
  }
}
```

### Modern Range Syntax (`@media (width >= 640px)`)
Modern browsers also support clean mathematical comparisons inside media queries:
```css
@media (width >= 768px) {
  /* Same as min-width: 768px */
}
```

---

## 3. Choosing Smart Breakpoints (Content-Driven!)
Don't memorize *"iPhone 15 = 393px"*! New devices appear every year. Add breakpoints **where your actual layout starts feeling cramped or awkward** when dragging the browser window wider!

Common sensible starting tiers:

| Tier | Typical `min-width` | Typical Change |
|---|---|---|
| Base (no query) | `< 640px` | Single-column stack, compact padding, wrapped nav |
| Small / Phablet | `640px` (`40rem`) | 2-column grids, horizontal header nav |
| Medium / Tablet | `768px` (`48rem`) | Sidebar + Main layout appears |
| Large / Desktop | `1024px` (`64rem`) | 3–4 column dashboards, generous padding |
| Extra Large | `1280px` (`80rem`) | Max container caps (`max-width: 1280px`) |

*(Note: Using `em` in media queries like `48em` respects user browser zoom/default font size even better; `px` is also widely used with `min-width`.)*

---

## 4. Other Helpful Media Features
- `@media (prefers-color-scheme: dark)` → Dark Mode
- `@media (prefers-reduced-motion: reduce)` → Disable dizzying transitions
- `@media (hover: hover)` → Apply hover-only overlays only on mouse/trackpad devices (avoiding sticky `:hover` states on touchscreens!)
- `@media print` → Hide navbars/buttons when a user prints a receipt or syllabus (`nav, .btn { display: none; }`).

## Common mistakes
- Forgetting `<meta name="viewport" content="width=device-width, initial-scale=1.0">` in `<head>`.
- Adding `maximum-scale=1.0, user-scalable=no` (prevents low-vision users from pinch-zooming!).
- Mixing `min-width` and `max-width` haphazardly or putting larger `min-width` queries *before* smaller ones (since both match `1200px`, the later source-order rule wins!).
- Creating 8 hyper-specific breakpoints for individual Apple/Samsung screen models instead of letting Flexbox/Grid handle intermediate sizes smoothly.

## Practical exercise
1. Build a 4-card metrics section starting as 1 column on mobile, upgrading to 2 columns at `@media (min-width: 640px)`, and 4 columns at `@media (min-width: 1024px)`.
2. Temporarily remove `<meta name="viewport">` and view the page in DevTools **Device Toolbar (iPhone / Pixel)** to observe how the browser zooms out to `980px`. Restore the tag immediately afterward!
3. Add a `@media print` rule hiding `.site-header` and `.site-footer` and preview Print (`Ctrl + P`).

## Knowledge check
1. Why do mobile media queries fail if `<meta name="viewport" ...>` is missing?
2. Why should you never add `user-scalable=no` to the viewport meta tag?
3. What is the difference between **mobile-first (`min-width`)** and **desktop-first (`max-width`)** CSS?
4. When `@media (min-width: 1024px)` and `@media (min-width: 640px)` both match on a `1280px` screen, why must `1024px` come *after* `640px`?
5. What useful media query prevents `:hover` tooltips from getting stuck on smartphones?

## Quick revision
- Always include `<meta name="viewport" content="width=device-width, initial-scale=1.0" />`.
- Write **mobile-first** base styles, then layer enhancements upward with ordered **`@media (min-width: ...)`** breakpoints.
- Add breakpoints where content needs room — not based on specific phone models.
