# 77. JavaScript Data Attributes, Component Initialization, Events, and Popper Dependencies

## Learning objectives
- Configure Bootstrap 5 components declaratively via **`data-bs-*`** HTML attributes (including kebab-case option mapping).
- Initialize, reuse, and clean up components safely in vanilla JavaScript using **`getOrCreateInstance()`**, **`getInstance()`**, and **`.dispose()`**.
- Hook into Bootstrap's **pre/post lifecycle events** (`show.bs.*`, `shown.bs.*`, `event.relatedTarget`, `event.preventDefault()`) and identify which components depend on **Popper**.

---

## 1. The Declarative Data API (`data-bs-*`)

Most Bootstrap components work with **zero custom JavaScript** using namespaced `data-bs-*` attributes (namespaced with `bs-` in Bootstrap 5 to avoid collisions with other libraries):

| Attribute | Purpose | Example |
|---|---|---|
| **`data-bs-toggle`** | Declares which plugin controls the trigger | `data-bs-toggle="modal"`, `"collapse"`, `"dropdown"`, `"tab"`, `"offcanvas"`, `"tooltip"` |
| **`data-bs-target`** | CSS selector pointing to the target element | `data-bs-target="#enrollModal"` |
| **`data-bs-dismiss`** | Closes the nearest enclosing component | `data-bs-dismiss="alert"`, `"modal"`, `"offcanvas"` |
| **`data-bs-parent`** | Links accordion collapses so opening one closes siblings | `data-bs-parent="#faqAccordion"` |
| **`data-bs-no-jquery`** | Placed on `<body>` if global jQuery exists and you want Bootstrap to ignore it | `<body data-bs-no-jquery>` |

### Passing Component Options via `data-bs-*`
Any JavaScript plugin option can be passed in HTML by converting `camelCase` names into `kebab-case` prefixed with `data-bs-`:
- JS option `backdrop: 'static'` → `data-bs-backdrop="static"`
- JS option `customClass: 'wide-tip'` → `data-bs-custom-class="wide-tip"`
- JS option `scroll: true` → `data-bs-scroll="true"`

---

## 2. Programmatic Initialization & `getOrCreateInstance()`

Sometimes you need JavaScript control — opening a modal after an API request succeeds, populating dynamic content, or enabling opt-in **Tooltips** and **Popovers**.

### Why Tooltips and Popovers Are Opt-In
Unlike modals or dropdowns, **Tooltips and Popovers are NOT auto-initialized by `data-bs-*` alone** (initializing thousands of hover listeners on large tables would hurt performance). You enable them explicitly in vanilla JS:

```javascript
// Initialize every tooltip on the page safely
document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach((el) => {
  bootstrap.Tooltip.getOrCreateInstance(el);
});

// Initialize every popover on the page safely
document.querySelectorAll('[data-bs-toggle="popover"]').forEach((el) => {
  bootstrap.Popover.getOrCreateInstance(el);
});
```

### `new bootstrap.Modal()` vs. `getOrCreateInstance()`
Calling `new bootstrap.Modal(el)` twice on the same element throws away or duplicates options. Always prefer **`getOrCreateInstance(el, options)`**:

```javascript
const modalEl = document.getElementById('enrollModal');

// ✅ Safe: returns existing instance if already created, otherwise creates one
const enrollModal = bootstrap.Modal.getOrCreateInstance(modalEl, {
  backdrop: 'static',
});
enrollModal.show();

// Check for an existing instance without creating one:
const existing = bootstrap.Modal.getInstance(modalEl);

// Clean up event listeners & stored data if removing element from the DOM:
// existing?.dispose();
```

### Common Instance Methods Across Components
- **`.show()` / `.hide()` / `.toggle()`** — open, close, or toggle Modal, Offcanvas, Collapse, Dropdown, Tooltip, Popover.
- **`.update()`** — recalculates Popper positioning (useful on Dropdowns/Tooltips if dynamic content resizes the trigger).
- **`.dispose()`** — destroys the plugin instance and detaches DOM listeners (essential in SPAs when unmounting views).

---

## 3. Component Lifecycle Events (`show.bs.*` vs. `shown.bs.*`)

Every interactive Bootstrap component dispatches paired custom DOM events directly on the **component element** (not the trigger button!):

```text
Action triggered (e.g., modal.show())
  |
  +--> 1. show.bs.modal      (Fires IMMEDIATELY before CSS transition; cancelable via e.preventDefault()!)
  |
  v
CSS Fade / Slide Transition runs (~150ms–300ms)
  |
  +--> 2. shown.bs.modal     (Fires AFTER visible & transitions complete; safe to call .focus()!)
  |
  v
User clicks Close / presses Esc
  |
  +--> 3. hide.bs.modal      (Fires immediately before closing; cancelable via e.preventDefault()!)
  |
  v
CSS Transition completes
  |
  +--> 4. hidden.bs.modal    (Fires AFTER completely hidden & backdrop removed)
```

### Practical Pattern: Dynamic Modal Content + Input Focus
Suppose three different course buttons open **one shared `#enrollModal`**, passing `data-course="Python"` or `data-course="MongoDB"`:

```javascript
const enrollModalEl = document.getElementById('enrollModal');
const courseTitleEl = document.getElementById('selectedCourseName');
const emailInputEl = document.getElementById('studentEmail');

// 1. Before opening: read event.relatedTarget (the clicked button!)
enrollModalEl.addEventListener('show.bs.modal', (event) => {
  const triggerBtn = event.relatedTarget;
  const courseName = triggerBtn?.getAttribute('data-course') ?? 'General Track';
  courseTitleEl.textContent = courseName;

  // Example validation guard: prevent opening if track is marked locked
  if (triggerBtn?.dataset.locked === 'true') {
    event.preventDefault(); // Stops the modal from opening!
  }
});

// 2. After fully visible: move focus smoothly to the email input
enrollModalEl.addEventListener('shown.bs.modal', () => {
  emailInputEl.focus();
});
```
*(Modals with `data-bs-backdrop="static"` also fire **`hidePrevented.bs.modal`** when a user clicks outside the dialog while dismissal is blocked!)*

---

## 4. Popper Dependencies Matrix

Bootstrap 5 uses **Popper** (`@popperjs/core`) strictly for floating positioned components that flip/align near viewport edges:

| Component | Uses Popper? | Works with `bootstrap.min.js` alone? |
|---|---|---|
| **Dropdown** | **Yes** | No (requires Popper or `bootstrap.bundle.min.js`) |
| **Tooltip** | **Yes** | No (requires Popper or `bootstrap.bundle.min.js`) |
| **Popover** | **Yes** | No (requires Popper or `bootstrap.bundle.min.js`) |
| **Modal** | No | Yes |
| **Offcanvas** | No | Yes |
| **Collapse / Accordion** | No | Yes |
| **Tabs / Alert / Carousel** | No | Yes |

Always load **`bootstrap.bundle.min.js`** unless your bundler explicitly manages `@popperjs/core` as a peer dependency — it bundles Popper automatically with zero jQuery!

---

## Common mistakes
- Adding `data-bs-toggle="tooltip"` in HTML and wondering why hovering shows only the browser's plain `title` popup (forgetting the opt-in JS loop `bootstrap.Tooltip.getOrCreateInstance(el)`!).
- Calling `emailInput.focus()` inside `show.bs.modal` instead of **`shown.bs.modal`** (while CSS transitions are still running and `aria-hidden` hasn't cleared yet, `.focus()` silently fails in many browsers!).
- Calling `new bootstrap.Modal(el)` inside every click handler instead of **`bootstrap.Modal.getOrCreateInstance(el)`**.
- Attaching `show.bs.modal` listeners to the `<button>` instead of the `<div class="modal">` element where Bootstrap dispatches the event.

## Practical exercise
1. Add two buttons (`data-bs-toggle="modal"`, `data-bs-target="#enrollModal"`, `data-course="Python"` and `data-course="MongoDB"`) sharing one modal, and update the modal title via `event.relatedTarget` inside `show.bs.modal`.
2. Focus an `<input>` automatically inside `shown.bs.modal` and verify in Console that `show.bs.modal` always logs before `shown.bs.modal`.
3. Enable opt-in Tooltips using `bootstrap.Tooltip.getOrCreateInstance` and test switching `bootstrap.bundle.min.js` temporarily to `bootstrap.min.js` (without Popper) to observe the Popper dependency error in Console — then restore `bootstrap.bundle.min.js`.

## Knowledge check
1. Which three Bootstrap 5 components require **Popper** (`@popperjs/core`), and how does `bootstrap.bundle.min.js` handle them?
2. Why are Bootstrap **Tooltips** and **Popovers** opt-in (requiring explicit JS initialization) unlike Dropdowns or Modals?
3. What advantage does `bootstrap.Modal.getOrCreateInstance(el)` have over calling `new bootstrap.Modal(el)` repeatedly?
4. What is the difference between `show.bs.modal` and `shown.bs.modal`, and where should `input.focus()` or `event.preventDefault()` live?
5. How do you access the specific trigger button that opened a shared Bootstrap modal inside a `show.bs.modal` listener?

## Quick revision
- Use **`data-bs-*`** attributes for declarative behavior and **`getOrCreateInstance()`** for safe, duplicate-free vanilla JS initialization.
- Listen to **`show.bs.*`** (before transition; cancelable via `preventDefault()`, carries `event.relatedTarget`) and **`shown.bs.*`** (after transition; ideal for `.focus()`).
- **Dropdowns, Tooltips, and Popovers** require **Popper** (included automatically in **`bootstrap.bundle.min.js`**).
