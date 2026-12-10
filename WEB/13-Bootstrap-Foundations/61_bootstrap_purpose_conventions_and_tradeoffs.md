# 61. Bootstrap Purpose, Design Conventions, and Bootstrap vs. Custom CSS Trade-Offs

## Learning objectives
- Explain **what Bootstrap is** and why teams adopt a component-and-utility CSS framework instead of writing every rule from scratch.
- Recognize Bootstrap's core **design conventions** (mobile-first CSS, semantic class naming, utility-first composition, CSS custom properties, and `data-bs-*` JS hooks).
- Evaluate **Bootstrap vs. custom CSS** trade-offs across development speed, bundle size, visual originality, and long-term maintenance.

---

## 1. Why Bootstrap Exists

In Modules 37–60, you built layouts from scratch using CSS selectors, Flexbox, Grid, custom properties, and `@media` queries. On real engineering teams, rebuilding a responsive navbar, modal dialog, dropdown menu, button states, and consistent spacing tokens for every internal dashboard or prototype wastes days of repetitive CSS debugging.

**Bootstrap (v5)** is an open-source **front-end UI toolkit** providing:
1. **Reboot (baseline reset):** Smooths out browser inconsistencies across typography, forms, tables, and `box-sizing: border-box`.
2. **Responsive layout system:** Pre-built containers, breakpoints, Flexbox/Grid helpers, and a 12-column responsive grid.
3. **Ready-to-use accessible components:** Navbars, cards, alerts, badges, modals, accordions, and form controls with tested keyboard focus and ARIA patterns.
4. **Utility API classes:** Single-purpose helper classes (`p-4`, `mb-3`, `d-flex`, `text-bg-primary`, `rounded-3`) for rapid styling directly in HTML.
5. **Vanilla JavaScript plugins:** Interactive behaviors (collapsing navbars, modals, tooltips, tabs) powered by native DOM APIs — **with zero jQuery required**.

---

## 2. Core Bootstrap Design Conventions

Understanding how Bootstrap structures its rules helps you use it cleanly rather than fighting its cascade:

```mermaid
flowchart LR
    Base["1. Reboot & CSS Variables (:root / [data-bs-theme])"] --> Layout["2. Containers & Mobile-First Breakpoints"]
    Layout --> Components["3. Base + Modifier Components (.btn .btn-primary)"]
    Components --> Utilities["4. Single-Purpose Utilities (.p-3 .mt-md-4 .d-none)"]
```

### 1. Base + Modifier Class Pattern
Components separate structural styles from visual variants:
```html
<!-- Base class (.btn) sets padding, font, border-radius, focus ring -->
<!-- Modifier class (.btn-primary / .btn-sm) sets color and size -->
<button type="button" class="btn btn-primary btn-sm">Enroll Now</button>
```
*(Never apply `.btn-primary` alone without `.btn` — just like BEM modifiers, the modifier expects the base class to be present!)*

### 2. Mobile-First by Default
Unprefixed classes apply from `0px` upward (`< 576px` and larger), and breakpoint infixes (`sm`, `md`, `lg`, `xl`, `xxl`) override styles at `@media (min-width: ...)` thresholds.

### 3. Semantic Theme Tokens & CSS Custom Properties
Bootstrap 5.3 exposes CSS variables (`--bs-primary`, `--bs-body-bg`, `--bs-border-color`, `--bs-border-radius`) on `:root` and supports color modes (`data-bs-theme="dark"`) without rewriting Sass.

### 4. Namespaced JavaScript Hooks (`data-bs-*`)
Interactive components bind behavior via **`data-bs-toggle`**, **`data-bs-target`**, and **`data-bs-dismiss`** so HTML remains declarative and avoids colliding with other libraries.

### 5. Utility Classes Carry `!important` by Design
Bootstrap utility classes (like `.p-0`, `.d-none`, `.text-center`) intentionally include `!important` so a utility placed on a component reliably wins over the component's default margin or display property without specificity battles.

---

## 3. Bootstrap vs. Custom CSS Trade-Offs

Neither approach is universally "better" — engineering teams choose based on project constraints:

| Dimension | Bootstrap 5 | Custom CSS (Handcrafted / Design System) |
|---|---|---|
| **Initial Development Speed** | **Very fast:** ship clean prototypes, admin panels, and CRUD apps in hours | **Slower upfront:** you design and test every button, card, and focus state yourself |
| **Visual Uniqueness** | Sites can look "Bootstrap-like" unless customized via Sass/CSS variables | **100% bespoke:** ideal for brand-heavy marketing sites and custom consumer apps |
| **CSS Payload Size** | Full precompiled CSS is ~230 KB minified (~33 KB gzipped); can be trimmed with Sass imports | **Minimal:** ships only the exact rules your site actually uses |
| **HTML Readability** | Markup gets utility-dense (`class="d-flex justify-content-between p-3 border rounded"`) | Semantic, minimal HTML classes (`.course-card`, `.site-header`) |
| **Cross-Browser & Accessibility** | Pre-tested focus rings, ARIA defaults, and contrast helpers out of the box | Your team owns browser QA, keyboard handling, and ARIA state wiring |
| **Maintenance at Scale** | Standardized vocabulary across developers ("everyone knows `.mb-3`") | Requires strict internal naming conventions (BEM, `@layer`, tokens) |

### When to Choose Which?
- **Choose Bootstrap 5** for internal dashboards, admin portals, hackathons, MVP launches, student projects, and teams without a dedicated UI designer.
- **Choose Custom CSS** (or a lighter CSS setup) for flagship marketing pages with highly unique editorial layouts, ultra-strict Core Web Vitals budgets, or custom component libraries built from scratch.
- **Hybrid Approach (Very Common):** Use Bootstrap's Reboot, Grid, and utility classes while customizing `--bs-*` CSS variables or overriding selected components in a secondary `custom.css` loaded **after** Bootstrap.

---

## Common mistakes
- Writing only `<button class="btn-primary">` while forgetting the required base `.btn` class.
- Overriding Bootstrap classes by writing random `!important` rules everywhere instead of loading a clean `custom.css` *after* `bootstrap.min.css` or adjusting `--bs-*` CSS variables.
- Using Bootstrap alongside heavy custom CSS that redefines the exact same class names (`.card`, `.container`, `.badge`), causing unintended visual collisions.
- Copying Bootstrap 3/4 patterns (such as `data-toggle="modal"`, `.ml-auto`, or loading jQuery) into a Bootstrap 5 project.

## Practical exercise
1. Compare a custom CSS card from Module 54 (`flex-lab`) with how Bootstrap expresses the same layout using `.card`, `.p-4`, and `.btn .btn-outline-primary`.
2. List three types of web applications where Bootstrap saves significant engineering time, and two where custom CSS is a stronger fit.
3. Inspect a Bootstrap 5 demo page in DevTools **Elements → Styles** and note how `--bs-*` CSS custom properties appear on `:root` and component selectors.

## Knowledge check
1. What are the five major parts Bootstrap 5 provides out of the box?
2. Why does Bootstrap require writing `class="btn btn-primary"` instead of `class="btn-primary"` alone?
3. Why do Bootstrap utility classes like `.d-none` and `.mt-3` use `!important`?
4. Name two advantages and two drawbacks of using Bootstrap compared to writing custom CSS from scratch.
5. How can you apply custom brand overrides cleanly on top of Bootstrap without editing `bootstrap.min.css` directly?

## Quick revision
- **Bootstrap 5** accelerates responsive, accessible UI development with **Reboot**, **layout containers**, **pre-styled components**, **utility classes**, and **vanilla JS plugins**.
- It follows a **base + modifier** pattern, **mobile-first** rules, **CSS variables (`--bs-*`)**, and **`data-bs-*`** attributes.
- Pick Bootstrap for **speed and consistency**; pick custom CSS for **bespoke branding and minimal payload** — or combine both cleanly with CSS variables and a layered `custom.css`.
