# 82. Theme Customization with CSS Variables, Sass Variables, and Color Modes

## Learning objectives
- Customize Bootstrap 5.3 runtime styles using **root and component-scoped `--bs-*` CSS custom properties** without recompiling Sass.
- Override **Sass variables and maps** in the exact required Bootstrap 5.3 import order (`functions` → overrides → `variables` + `variables-dark` → `maps` → `mixins`).
- Switch or extend **Color Modes (`data-bs-theme="light"` / `"dark"` / custom)** globally or per component.

---

## 1. Customizing via CSS Variables (`--bs-*`) — Zero Build Tools

Bootstrap 5.3 exposes hundreds of CSS custom properties at `:root` and inside individual components (`.btn`, `.card`, `.navbar`, `.form-control`). You can load a small `css/theme.css` **after** `bootstrap.min.css` and customize fonts, radii, and component tokens directly:

```css
/* css/theme.css — loaded AFTER bootstrap.min.css */
:root {
  --bs-font-sans-serif: "Inter", system-ui, -apple-system, sans-serif;
  --bs-border-radius: 0.5rem;
  --bs-border-radius-lg: 0.9rem;
  --bs-primary: #1d4ed8;
  --bs-primary-rgb: 29, 78, 216;
  --bs-link-color: #1d4ed8;
  --bs-link-hover-color: #1e40af;
}

/* Component-scoped CSS variables: cleanest way to retheme buttons! */
.btn-primary {
  --bs-btn-bg: #1d4ed8;
  --bs-btn-border-color: #1d4ed8;
  --bs-btn-hover-bg: #1e40af;
  --bs-btn-hover-border-color: #1e40af;
  --bs-btn-active-bg: #1e3a8a;
  --bs-btn-active-border-color: #1e3a8a;
}
```

### Why Updating `--bs-primary` Alone Isn't Always Enough
At compile time, Bootstrap's Sass generates static hover/active hex shades inside `.btn-primary` (`--bs-btn-bg: #0d6efd`, `--bs-btn-hover-bg: #0b5ed7`), and utilities like `.bg-primary` rely on `--bs-primary-rgb`.
- **Quick runtime tweak (CDN):** Override **both** `--bs-primary` + `--bs-primary-rgb` **and** component variables (`--bs-btn-bg`, `--bs-btn-hover-bg`).
- **Complete deep retheming (npm):** Compile Bootstrap from **Sass source** so every shade, focus ring, subtle tint, and contrast rule recalculates automatically!

---

## 2. Customizing via Sass Variables & Maps (Full Control)

When using `npm install bootstrap@5.3` + Vite/Sass, **import order** is critical because variables must be set *before* Bootstrap computes dependent maps and dark mode variants:

```scss
// src/scss/custom.scss

// 1. Load Sass helper functions FIRST (color mixing, tint/shade, contrast)
@import "bootstrap/scss/functions";

// 2. Override default Bootstrap Sass variables BEFORE importing variables
$primary: #1d4ed8;
$secondary: #475569;
$border-radius: 0.5rem;
$enable-shadows: true;

// 3. Load Bootstrap's default variables AND dark-mode variables (mandatory in v5.3!)
@import "bootstrap/scss/variables";
@import "bootstrap/scss/variables-dark";

// 4. Optional: customize Sass maps (e.g., add a custom brand color to $theme-colors)
$theme-colors: map-merge($theme-colors, (
  "accent": #d97706
));

// 5. Load remaining required core + chosen components
@import "bootstrap/scss/maps";
@import "bootstrap/scss/mixins";
@import "bootstrap/scss/root";
@import "bootstrap/scss/utilities";
@import "bootstrap/scss/reboot";
@import "bootstrap/scss/type";
@import "bootstrap/scss/containers";
@import "bootstrap/scss/grid";
@import "bootstrap/scss/forms";
@import "bootstrap/scss/buttons";
@import "bootstrap/scss/card";
@import "bootstrap/scss/modal";
@import "bootstrap/scss/utilities/api";
```
*(Because `accent` was merged into `$theme-colors`, Bootstrap automatically generates `.btn-accent`, `.bg-accent`, `.text-accent`, and `.text-bg-accent`!)*

---

## 3. Color Modes (`data-bs-theme`)

Bootstrap 5.3 natively supports Light Mode, Dark Mode, and custom themes via the **`data-bs-theme`** HTML attribute:

```html
<!-- Global page dark mode -->
<html lang="en" data-bs-theme="dark">

<!-- OR component-scoped dark section inside a light page! -->
<nav class="navbar navbar-expand-lg bg-body-tertiary" data-bs-theme="dark">
  ...
</nav>
```

### Runtime Light / Dark Toggle in Vanilla JS
Always prefer semantic theme-adaptive surface classes (`.bg-body`, `.bg-body-tertiary`, `.text-body`, `.text-body-secondary`) instead of hardcoded `.bg-white` or `.text-dark` so components flip smoothly when `data-bs-theme` changes!

```javascript
const themeToggleBtn = document.getElementById('themeToggle');

// Detect OS preference on load
const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
const initialTheme = localStorage.getItem('bsTheme') || (prefersDark ? 'dark' : 'light');
document.documentElement.setAttribute('data-bs-theme', initialTheme);

themeToggleBtn?.addEventListener('click', () => {
  const current = document.documentElement.getAttribute('data-bs-theme');
  const next = current === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-bs-theme', next);
  localStorage.setItem('bsTheme', next);
});
```

### Custom Color Modes Beyond Light/Dark
```css
/* Works even with CDN! Apply <html data-bs-theme="slate-brand"> or on a section */
[data-bs-theme="slate-brand"] {
  --bs-body-bg: #0f172a;
  --bs-body-color: #f1f5f9;
  --bs-tertiary-bg: #1e293b;
  --bs-border-color: #334155;
  --bs-primary: #38bdf8;
  --bs-primary-rgb: 56, 189, 248;
}
```
*(In Sass, use `@include color-mode(slate-brand) { ... }` to generate scoped color-mode blocks cleanly!)*

---

## Common mistakes
- Putting `$primary: #1d4ed8;` **after** `@import "bootstrap/scss/variables";` — Bootstrap uses `!default`, so overrides placed *after* `variables` are silently ignored!
- Forgetting `@import "bootstrap/scss/variables-dark";` in custom Bootstrap 5.3 Sass builds (breaks dark color mode compilation).
- Changing `--bs-primary` on `:root` and wondering why `.btn-primary` stays Bootstrap blue (`#0d6efd`) — `.btn-primary` sets `--bs-btn-bg` separately unless compiled from Sass or overridden via `.btn-primary { --bs-btn-bg: ... }`.
- Hardcoding `.bg-white` and `.text-dark` on cards while implementing Dark Mode (hardcoded `.bg-white` stays bright white even when `data-bs-theme="dark"` is active; use `.bg-body` / `.bg-body-tertiary` instead!).

## Practical exercise
1. Load Bootstrap 5.3 CDN, attach a `css/theme.css` overriding `--bs-primary`, `--bs-primary-rgb`, `--bs-border-radius`, and `.btn-primary`'s `--bs-btn-*` variables, and verify button hover colors update cleanly.
2. Add a Light/Dark toggle button switching `data-bs-theme` on `<html>`, replacing any `.bg-white` classes with `.bg-body` / `.bg-body-tertiary`, and check contrast in both modes.
3. Sketch the exact 5-step Sass import sequence needed to add a custom `"brand"` color to `$theme-colors`.

## Knowledge check
1. Why do `--bs-primary` overrides alone fail to recolor `.btn-primary` in precompiled Bootstrap 5.3 CSS?
2. What is the exact Sass import order for overriding `$primary` and `$theme-colors` in Bootstrap 5.3?
3. Why does Bootstrap 5.3 require importing `_variables-dark.scss` right after `_variables.scss`?
4. Why should dark-mode-ready cards use `.bg-body` or `.bg-body-tertiary` instead of `.bg-white`?
5. How can you apply `data-bs-theme="dark"` only to a `<nav>` or `<footer>` without turning the whole page dark?

## Quick revision
- Use **`--bs-*` CSS variables** (root + `--bs-btn-*` / `--bs-card-*` component vars) for CDN runtime theming.
- Use **Sass overrides** (`functions` → custom vars → `variables` → `variables-dark` → `maps`) for full compiled design systems.
- Use **`data-bs-theme="light"` / `"dark"`** paired with `.bg-body*` and `.text-body*` classes for seamless multi-theme support.
