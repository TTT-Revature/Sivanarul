# 62. Bootstrap 5 Setup via CDN or npm, and CSS/JavaScript Bundle Loading

## Learning objectives
- Install and load **Bootstrap 5** cleanly via **CDN (jsDelivr)** or **npm (`package.json`)**.
- Understand the critical difference between **`bootstrap.bundle.min.js`** (includes Popper) and **`bootstrap.min.js`** (without Popper).
- Place CSS and JavaScript tags in the proper order inside HTML without adding **jQuery**.

---

## 1. Option A: Setup via CDN (Fastest for Static Sites & Prototypes)

Using a **CDN (Content Delivery Network)** such as **jsDelivr** lets you load precompiled, cached Bootstrap CSS and JS with zero build tools (`node_modules`, Vite, or Sass).

### CSS goes in `<head>`
```html
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
  rel="stylesheet"
  integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
  crossorigin="anonymous"
/>
```
- **Why `<head>`?** So the browser applies Bootstrap styles before rendering the page, avoiding an unstyled flash (**FOUC** — Flash of Unstyled Content).
- **Load order matters:** Always place your own `custom.css` **after** `bootstrap.min.css` so your rules win on equal specificity!
- **SRI (`integrity` + `crossorigin`):** Subresource Integrity lets the browser verify the CDN file hasn't been tampered with.

### JavaScript Bundle goes right before `</body>`
```html
<script
  src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
  integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
  crossorigin="anonymous"
></script>
```
- **Why before `</body>`?** So HTML elements parse and render immediately without waiting for JS download/execution (or use `defer` in `<head>`).
- **No jQuery!** Bootstrap 5 is 100% vanilla JavaScript — never add `jquery.min.js` unless another legacy library requires it.

---

## 2. Option B: Setup via `npm` (Production Apps & Sass Customization)

When building with Node.js, Vite, Webpack, or Parcel, install Bootstrap as a project dependency so everything is version-locked and bundled locally:

```powershell
# Initialize project if needed, then install Bootstrap 5.3
npm init -y
npm install bootstrap@5.3
```

### What `node_modules/bootstrap/` contains
```text
node_modules/bootstrap/
├── dist/
│   ├── css/
│   │   ├── bootstrap.min.css         # Precompiled full CSS
│   │   └── bootstrap-grid.min.css    # Grid + Reboot subset only
│   └── js/
│       ├── bootstrap.bundle.min.js   # All BS plugins + Popper
│       └── bootstrap.min.js          # All BS plugins (NO Popper)
└── scss/                             # Source Sass files for custom theming!
```

### Importing in a JS Bundler (e.g., Vite `src/main.js`)
```javascript
// Import precompiled CSS + JS bundle
import 'bootstrap/dist/css/bootstrap.min.css';
import 'bootstrap/dist/js/bootstrap.bundle.min.js';

// Or import only specific interactive plugins for smaller bundles:
// import { Modal, Collapse } from 'bootstrap';
// (Remember to also install @popperjs/core if importing Dropdown/Tooltip/Popover!)
```

### Importing in Sass (`src/scss/styles.scss`)
```scss
// Override Sass variables BEFORE importing Bootstrap
$primary: #1d4ed8;
$border-radius: 0.75rem;

@import "bootstrap/scss/bootstrap";
```

---

## 3. `bootstrap.bundle.min.js` vs. `bootstrap.min.js`

Interactive components that float dynamically beside a button — **Dropdowns**, **Popovers**, and **Tooltips** — rely on a positioning library called **Popper** (`@popperjs/core`).

| Script File | Includes Popper? | When to Use |
|---|---|---|
| **`bootstrap.bundle.min.js`** *(Recommended)* | **Yes** (bundled inside) | Almost all projects — guarantees Dropdowns, Tooltips, and Popovers work out of the box |
| **`bootstrap.min.js`** | **No** | Only if you include Popper separately *before* Bootstrap, OR if your site never uses Dropdowns/Tooltips/Popovers |

```text
Correct separate order (only if NOT using bundle):
  1. popper.min.js
  2. bootstrap.min.js

Preferred single file (bundle):
  1. bootstrap.bundle.min.js   <-- Contains Popper + Bootstrap JS!
```

### When Do You Even Need Bootstrap JavaScript?
- **CSS-only pages** (cards, grids, typography, badges, static navbars, tables): work with **CSS alone** (`bootstrap.min.css`).
- **Interactive components** (mobile hamburger collapse menu, modals, dismissible alerts, dropdowns, tabs, carousels, tooltips): require **JavaScript (`bootstrap.bundle.min.js`)**!

---

## 4. CDN vs. npm Decision Guide

| Factor | CDN (`jsDelivr`) | `npm` + Local Bundle / Sass |
|---|---|---|
| **Setup time** | Instant (2 HTML tags) | Requires Node.js + bundler or Sass compiler |
| **Offline / Air-gapped dev** | Fails without internet unless cached locally | Works 100% offline from `node_modules/` |
| **Customizing Sass `$primary` / trimming unused CSS** | Not possible directly | Full Sass variable & component tree-shaking |
| **Best use case** | Learning labs, static pages, rapid demos | Production web apps, React/Vue/Vite projects |

---

## Common mistakes
- Loading `bootstrap.min.js` *without* Popper and wondering why `<div class="dropdown">` menus refuse to open or throw console errors (`Popper is required`).
- Loading `custom.css` **before** `bootstrap.min.css`, causing Bootstrap's defaults to override your custom brand rules.
- Forgetting `<script src="...bootstrap.bundle.min.js">` completely and noticing the mobile navbar hamburger button or `data-bs-dismiss="alert"` close button does nothing when clicked.
- Adding an outdated Bootstrap 4 jQuery `<script>` alongside Bootstrap 5 (`jquery` + `popper.js@1.x`), adding ~90 KB of dead weight.

## Practical exercise
1. Create a folder `bs-setup-check/` with `index.html`, load Bootstrap 5.3 CSS + `bootstrap.bundle.min.js` via CDN, and add a dismissible alert (`data-bs-dismiss="alert"`).
2. Open DevTools → **Network** tab (`Ctrl + Shift + I`) and verify both `bootstrap.min.css` and `bootstrap.bundle.min.js` return `200 OK` (and zero `jquery` requests exist).
3. Temporarily remove the `<script>` tag and verify static styles still render, while clicking the alert close `×` button stops working. Restore the `<script>` tag afterward!

## Knowledge check
1. Why should `bootstrap.min.css` be placed inside `<head>`, while `bootstrap.bundle.min.js` is placed right before `</body>`?
2. What is the difference between `bootstrap.bundle.min.js` and `bootstrap.min.js`?
3. If you create a `css/custom.css` file, should it appear *before* or *after* `bootstrap.min.css` in `<head>`? Why?
4. Does Bootstrap 5 require jQuery? What JavaScript dependency does it bundle for Dropdowns, Tooltips, and Popovers?
5. When should a team prefer installing Bootstrap via `npm` instead of linking a CDN?

## Quick revision
- Use **CDN** (`<link>` in `<head>` + `bootstrap.bundle.min.js` before `</body>`) for instant setup; use **`npm install bootstrap@5.3`** for production bundling and Sass theming.
- Prefer **`bootstrap.bundle.min.js`** because it includes **Popper** automatically.
- Always load custom overrides **after** Bootstrap CSS, and **never add jQuery** for Bootstrap 5.
