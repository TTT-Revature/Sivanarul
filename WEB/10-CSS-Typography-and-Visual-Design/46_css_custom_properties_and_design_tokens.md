# 46. CSS Custom Properties and Reusable Design Tokens

## Learning objectives
- Define and consume **CSS Custom Properties** (`--token-name`, `var(--token-name)`).
- Organize reusable **color, typography, and spacing design tokens** inside `:root`.
- Build dynamic **themes** (such as Dark Mode) by overriding token values without rewriting component CSS.

---

## 1. What Are CSS Custom Properties (Variables)?
**CSS Custom Properties** let you store a value in one named token and reuse it across your entire stylesheet — and because they live at runtime in the browser, they follow the CSS Cascade and can even be overridden per media query or theme class!

```css
/* Declare tokens globally on :root (matches <html>) */
:root {
  --color-primary: #2563eb;
  --color-primary-hover: #1d4ed8;
}

/* Consume tokens with var() */
.btn-primary {
  background-color: var(--color-primary);
  color: #ffffff;
}

.btn-primary:hover {
  background-color: var(--color-primary-hover);
}
```

### Fallback values inside `var()`
Provide a safe fallback if a custom property isn't defined:
```css
color: var(--text-accent, #1e293b);
```

---

## 2. Designing a Clean Token System (Colors, Spacing, Typography)

Organize tokens clearly by category inside `:root` so nobody guesses magic hex numbers or random pixel gaps (`13px`, `17px`, `22px`):

```css
:root {
  /* 1. Brand & Surface Color Tokens */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-border: #e2e8f0;
  --color-text: #0f172a;
  --color-text-muted: #475569;
  --color-brand: #2563eb;
  --color-brand-hover: #1d4ed8;
  --color-danger: #dc2626;

  /* 2. Typography Tokens */
  --font-sans: system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-mono: ui-monospace, Consolas, monospace;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.25rem;
  --text-xl: 1.75rem;

  /* 3. Spacing Scale (consistent 4px / 0.25rem rhythm) */
  --space-1: 0.25rem;  /* 4px */
  --space-2: 0.5rem;   /* 8px */
  --space-3: 1rem;     /* 16px */
  --space-4: 1.5rem;   /* 24px */
  --space-5: 2rem;     /* 32px */

  /* 4. Radii & Shadows */
  --radius-sm: 6px;
  --radius-md: 12px;
  --shadow-sm: 0 2px 8px rgb(15 23 42 / 0.08);
}
```

Now every component reads like self-documenting English:

```css
body {
  font-family: var(--font-sans);
  font-size: var(--text-base);
  color: var(--color-text);
  background-color: var(--color-bg);
}

.card {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: var(--space-4);
  box-shadow: var(--shadow-sm);
}
```

---

## 3. Easy Theme Switching & Dark Mode with Tokens!
Because custom properties inherit down the DOM and follow the Cascade, switching themes only overrides **token values** — zero changes to `.card` or `.btn`!

```css
/* Automatic Dark Mode respecting OS preference */
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg: #0f172a;
    --color-surface: #1e293b;
    --color-border: #334155;
    --color-text: #f8fafc;
    --color-text-muted: #cbd5e1;
  }
}

/* Or explicit toggle via <html data-theme="dark"> */
[data-theme="dark"] {
  --color-bg: #0f172a;
  --color-surface: #1e293b;
  --color-text: #f8fafc;
}
```

---

## 4. Scoping Custom Properties to Components
You can also override a token locally on one section or card variant:

```css
.card {
  --card-accent: var(--color-brand);
  border-top: 4px solid var(--card-accent);
}

.card-warning {
  --card-accent: #d97706; /* Only this card's top border turns amber! */
}
```

## Common mistakes
- Forgetting the leading double hyphen `--` when declaring (`color-brand: #2563eb` instead of `--color-brand: #2563eb`).
- Trying to use CSS `var()` inside `@media (min-width: var(--bp-md))` (media query breakpoints cannot consume `var()`!).
- Giving variables literal color names like `--blue: #ef4444` when `--color-brand` or `--color-danger` is meant (semantic names survive theme changes cleanly!).

## Practical exercise
1. Convert raw hex colors, font sizes, and padding inside `course-site/css/styles.css` into reusable `:root` design tokens (`--color-*`, `--space-*`, `--text-*`, `--radius-*`).
2. Add a `[data-theme="dark"]` block overriding only `--color-bg`, `--color-surface`, `--color-border`, and `--color-text`, and test toggling `data-theme="dark"` on `<html>` in DevTools Elements!

## Knowledge check
1. How do you declare and read a CSS custom property?
2. Why is `:root` normally used to hold global design tokens?
3. What does the second argument inside `var(--accent, #2563eb)` do?
4. Why are semantic token names (`--color-surface`, `--color-danger`) better than literal names (`--white`, `--red`)?
5. Can CSS custom properties be used inside `@media (...)` conditions?

## Quick revision
- Define reusable **color, spacing, typography, and radius tokens** in `:root` using `--token-name` and `var(--token-name)`.
- Override tokens locally (`.card-warning`) or globally (`@media (prefers-color-scheme: dark)` / `[data-theme="dark"]`) for instant theming.
