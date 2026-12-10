# 83. Override Strategies, Utility Reuse, and Avoiding Unnecessary CSS/JavaScript

## Learning objectives
- Apply clean, maintainable **CSS override strategies** (component variables, load order, low specificity) without editing vendor files or resorting to `!important` chains.
- Maximize **Bootstrap utility reuse** and extend Bootstrap's **Utilities API** instead of writing redundant custom classes.
- Keep production bundles fast by avoiding **unnecessary CSS partials and unused JavaScript**.

---

## 1. Safe CSS Override Strategies (Best to Worst)

Never edit `node_modules/bootstrap/` or a local `bootstrap.min.css` directly — your changes disappear on the next security update! Choose overrides in this order of cleanliness:

| Rank | Strategy | Example | Maintainability |
|---|---|---|---|
| **1 (Best)** | **Use built-in utilities & `--bs-*` CSS variables** | `.card { --bs-card-border-radius: 1rem; }` | Zero specificity battles; upgrades cleanly |
| **2 (Best for npm)** | **Override Sass variables before import** | `$card-border-radius: 1rem;` | Cleanest single CSS output with zero override bloat |
| **3 (Good)** | **Targeted `custom.css` loaded AFTER Bootstrap** | `.course-card { border-left: 4px solid var(--bs-primary); }` | Clean when kept small and modular |
| **4 (Avoid)** | **Specificity escalation or `!important` overrides** | `body #main .card.course-card { padding: 20px !important; }` | Fragile, hard to debug, breaks utilities! |

### Cascade Layers (`@layer`) Tip for Bootstrap + Custom CSS
If you load Bootstrap inside a CSS cascade layer (`@import "bootstrap.min.css" layer(bootstrap);` in supported pipelines), unlayered custom styles cleanly beat Bootstrap rules without inflating selector specificity! When using standard `<link>` tags, simply keep `custom.css` **after** `bootstrap.min.css` and match or slightly refine selector specificity.

---

## 2. Utility Reuse vs. Custom Wrapper CSS

Before writing a custom `.feature-box` class in CSS, check whether Bootstrap's existing utilities already solve it:

```html
<!-- ❌ Redundant custom CSS needed: .info-banner { padding: 1rem; border-radius: 0.75rem; ... } -->
<div class="info-banner">...</div>

<!-- ✅ Composed cleanly with zero extra CSS bytes! -->
<div class="p-3 p-md-4 bg-body-tertiary border border-primary-subtle rounded-4 d-flex gap-3 align-items-center">
  ...
</div>
```

### Extending the Utilities API in Sass (When Needed)
Need a utility Bootstrap doesn't ship by default (like `cursor-pointer` or responsive `w-lg-50`)? Extend `$utilities` in Sass instead of hand-writing one-off media queries:

```scss
@import "bootstrap/scss/functions";
@import "bootstrap/scss/variables";
@import "bootstrap/scss/variables-dark";
@import "bootstrap/scss/maps";
@import "bootstrap/scss/mixins";
@import "bootstrap/scss/utilities";

// Enable responsive sizing (w-md-50, w-lg-75) + add cursor utility cleanly!
$utilities: map-merge(
  $utilities,
  (
    "width": map-merge(
      map-get($utilities, "width"),
      (responsive: true)
    ),
    "cursor": (
      property: cursor,
      class: cursor,
      values: auto pointer not-allowed
    )
  )
);

@import "bootstrap/scss/utilities/api";
```

---

## 3. Avoiding Unnecessary CSS & JavaScript

Shipping the entire precompiled `bootstrap.min.css` (~230 KB minified) + `bootstrap.bundle.min.js` (~80 KB minified) on a simple page that only uses Grid, Cards, and Collapse wastes network bandwidth and parse time.

### A. Trim CSS via Selective Sass Imports
When compiling with Sass, import **only** the components your project actually renders (skipping `carousel`, `offcanvas`, `placeholders`, `spinners`, `accordion` if unused!).

### B. Trim JavaScript — Or Skip It Entirely!
| Page Need | What to Load |
|---|---|
| **Static marketing / blog / catalog (no collapse, dropdown, modal, tooltip)** | **Zero Bootstrap JS!** Load CSS only. |
| **Static + basic mobile menu only (using bundler like Vite)** | Import only the single plugin: `import Collapse from 'bootstrap/js/dist/collapse';` |
| **Interactive Dropdowns/Tooltips/Popovers** | Load `bootstrap.bundle.min.js` (or import `@popperjs/core` + specific ESM plugins) |

### C. Prefer Native HTML/CSS Over JS Plugins Where Appropriate
- Use `<details>` + `<summary>` for simple native disclosures if you don't need animated Bootstrap Accordions.
- Use CSS `:focus-visible` and `position: sticky` (`.sticky-top`) instead of scroll listeners.
- Never add **jQuery** or legacy third-party animation plugins when Bootstrap 5's CSS transitions and vanilla JS handle everything natively!

### D. Be Careful With PurgeCSS
If you run PurgeCSS to strip unused CSS selectors in production, **safelist dynamic JS classes** added at runtime by Bootstrap (such as `.show`, `.collapsing`, `.fade`, `.active`, `.modal-backdrop`, `.offcanvas-backdrop`, `.was-validated`), or modals and collapses will lose their styles!

---

## Common mistakes
- Editing `bootstrap.min.css` directly in `vendor/` or `node_modules/`.
- Writing `.my-btn { margin-bottom: 12px !important; }` instead of using `.mb-3` or setting `--bs-*` variables.
- Loading `bootstrap.bundle.min.js` on a purely static page that uses zero interactive components (or conversely loading full JS + jQuery out of habit).
- Running PurgeCSS on HTML templates without safelisting runtime-toggled classes (`.show`, `.collapsing`, `.was-validated`, `.modal-open`).

## Practical exercise
1. Audit an existing page from Module 14 or 15: remove any custom CSS classes that duplicate Bootstrap utilities (e.g., custom `.flex-center`, `.mt-20`, `.card-shadow`) and replace them with `.d-flex .justify-content-center .align-items-center`, `.mt-3`, and `.shadow-sm`.
2. Inspect DevTools **Coverage** drawer (`Ctrl + Shift + P` → `Show Coverage`) on a CDN Bootstrap page to see what percentage of `bootstrap.min.css` and `bootstrap.bundle.min.js` is unused — and describe how selective Sass/ESM imports reduce that waste.
3. Write a 5-line Sass `$utilities` `map-merge` snippet enabling `responsive: true` on `"width"`.

## Knowledge check
1. Why is overriding `--bs-*` component CSS variables cleaner than writing high-specificity overrides in `custom.css`?
2. How does extending `$utilities` in Sass differ from manually writing `@media (min-width: 992px)` rules for custom helper classes?
3. When can a Bootstrap 5 page omit `bootstrap.bundle.min.js` completely?
4. How do you import **only** Bootstrap's Modal plugin in a Vite/ESM bundle instead of shipping all JS components?
5. Which runtime classes must be safelisted if using PurgeCSS on a Bootstrap 5 project?

## Quick revision
- Override via **CSS `--bs-*` variables** or **Sass overrides** first, keeping any `custom.css` **after** Bootstrap with low specificity and zero `!important` hacks.
- Reuse built-in **utilities** (and extend `$utilities` in Sass when custom responsive helpers are needed).
- Trim unused **Sass partials** and **ESM JS plugins** (or omit JS entirely on static pages), and never load **jQuery**.
