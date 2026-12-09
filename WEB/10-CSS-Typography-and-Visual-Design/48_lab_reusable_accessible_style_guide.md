# 48. Lab — Create a Reusable Style Guide with Accessible Text, Links, and Interactive States

## Learning objectives
- Build a standalone **design-token style guide page** (`styleguide.html` + `tokens.css` + `components.css`).
- Verify **WCAG contrast**, **typography hierarchy (`rem`, `ch`, `line-height`)**, **buttons**, **links**, and **reduced motion**.
- Test keyboard accessibility (`Tab`) and contrast compliance in Browser DevTools.

---

## Step 1: Create `styleguide/css/tokens.css`

```css
:root {
  /* Color Palette (WCAG AA compliant on white/surface) */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-border: #cbd5e1;
  --color-text: #0f172a;
  --color-text-muted: #475569;
  --color-brand: #1d4ed8;
  --color-brand-hover: #1e40af;
  --color-focus: #d97706;
  --color-success-bg: #dcfce7;
  --color-success-text: #166534;

  /* Typography */
  --font-sans: system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-mono: ui-monospace, Consolas, monospace;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.25rem;
  --text-xl: 1.75rem;
  --text-2xl: 2.25rem;

  /* Spacing & Shape */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 1rem;
  --space-4: 1.5rem;
  --space-5: 2rem;
  --radius-sm: 6px;
  --radius-md: 12px;
  --shadow-card: 0 4px 12px rgb(15 23 42 / 0.08);
}

[data-theme="dark"] {
  --color-bg: #0f172a;
  --color-surface: #1e293b;
  --color-border: #334155;
  --color-text: #f8fafc;
  --color-text-muted: #cbd5e1;
  --color-brand: #60a5fa;
  --color-brand-hover: #93c5fd;
  --color-success-bg: #14532d;
  --color-success-text: #bbf7d0;
}
```

---

## Step 2: Create `styleguide/css/components.css`

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: var(--font-sans);
  font-size: var(--text-base);
  line-height: 1.6;
  color: var(--color-text);
  background-color: var(--color-bg);
}

.container {
  max-width: 960px;
  margin-inline: auto;
  padding: var(--space-4);
}

h1, h2, h3 {
  line-height: 1.2;
  margin-top: 0;
}
h1 { font-size: var(--text-2xl); }
h2 { font-size: var(--text-xl); margin-bottom: var(--space-3); }
h3 { font-size: var(--text-lg); }

p { max-width: 65ch; }
.muted { font-size: var(--text-sm); color: var(--color-text-muted); }

/* Accessible Links */
a {
  color: var(--color-brand);
  text-underline-offset: 3px;
  transition: color 160ms ease;
}
a:hover {
  color: var(--color-brand-hover);
}
a:focus-visible,
button:focus-visible {
  outline: 3px solid var(--color-focus);
  outline-offset: 3px;
  border-radius: 4px;
}

/* Buttons */
.btn {
  display: inline-block;
  font-family: inherit;
  font-size: var(--text-base);
  font-weight: 600;
  padding: 0.6em 1.25em;
  border-radius: var(--radius-sm);
  border: 2px solid transparent;
  cursor: pointer;
  text-decoration: none;
  transition: background-color 180ms ease, transform 180ms ease;
}

.btn-primary {
  background-color: var(--color-brand);
  color: #ffffff;
}
.btn-primary:hover {
  background-color: var(--color-brand-hover);
  color: #ffffff;
  transform: translateY(-2px);
}
.btn-primary:active { transform: translateY(0); }

.btn-outline {
  background-color: transparent;
  border-color: var(--color-brand);
  color: var(--color-brand);
}
.btn-outline:hover {
  background-color: rgb(37 99 235 / 0.1);
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

/* Cards & Swatches */
.panel {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: var(--space-4);
  margin-bottom: var(--space-4);
  box-shadow: var(--shadow-card);
}

.badge {
  display: inline-block;
  width: fit-content;
  font-size: var(--text-sm);
  font-weight: 600;
  padding: var(--space-1) var(--space-3);
  border-radius: 9999px;
  background-color: var(--color-success-bg);
  color: var(--color-success-text);
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    transition-duration: 0.01ms !important;
  }
}
```

---

## Step 3: Create `styleguide/styleguide.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BookNest UI Style Guide</title>
  <link rel="stylesheet" href="css/tokens.css" />
  <link rel="stylesheet" href="css/components.css" />
</head>
<body>
  <main class="container">
    <h1>BookNest Design Tokens &amp; Style Guide</h1>
    <p class="muted">Reusable typography, accessible contrast, and interactive states.</p>

    <section class="panel">
      <h2>1. Typography Hierarchy</h2>
      <h1>Heading 1 (2.25rem)</h1>
      <h2>Heading 2 (1.75rem)</h2>
      <h3>Heading 3 (1.25rem)</h3>
      <p>Body paragraph limited to 65ch for comfortable reading. Here is an <a href="#buttons">inline accessible link</a> and <code>inline_code()</code>.</p>
      <p class="muted">Muted helper text checked for WCAG AA contrast (&ge; 4.5:1).</p>
    </section>

    <section class="panel" id="buttons">
      <h2>2. Buttons, Badges &amp; Interactive States</h2>
      <p><span class="badge">In Stock</span></p>
      <p>
        <button type="button" class="btn btn-primary">Primary Action</button>
        <button type="button" class="btn btn-outline">Secondary Action</button>
        <button type="button" class="btn btn-primary" disabled>Disabled</button>
      </p>
    </section>
  </main>
</body>
</html>
```

---

## Step 4: Test & Verify in Browser DevTools
1. Serve `styleguide/` with `python -m http.server 8000` and open `http://localhost:8000/styleguide.html`.
2. **Keyboard test:** Press **`Tab`** repeatedly — verify every link and enabled button shows a clear amber `#d97706` focus ring, while disabled buttons are skipped.
3. **Contrast audit:** Open DevTools color picker on `p`, `.muted`, `a`, `.btn-primary`, and `.badge` to confirm all pass **AA (`>= 4.5:1`)**.
4. **Dark-theme token test:** In DevTools **Elements**, add `data-theme="dark"` onto `<html lang="en">` and observe the entire page adapt automatically!
5. **Reduced-motion test:** Open DevTools **Rendering** drawer → enable `prefers-reduced-motion: reduce` and confirm button hover lifts turn off smoothly.

## Quick revision
- Separate raw **`tokens.css`** (palette, type scale, spacing) from **`components.css`** (buttons, panels, links).
- Verify **contrast (`4.5:1`)**, **`Tab` focus visibility**, **`data-theme` overrides**, and **reduced motion** directly in DevTools.
