# 73. Buttons, Button Groups, Badges, Alerts, and Progress Indicators

## Learning objectives
- Build accessible **buttons** and **button groups** across semantic elements (`<button>`, `<a>`, `<input>`), sizes, outlines, and toggle states.
- Display inline metadata and feedback banners cleanly using **badges** and **dismissible alerts**.
- Structure **Bootstrap 5.3 progress indicators** with proper `role="progressbar"` and `aria-*` attributes on the outer `.progress` container.

---

## 1. Buttons (`.btn`)

Bootstrap's `.btn` class styles actions consistently across `<button>`, `<a>`, and `<input>` elements while preserving clear `:focus-visible` outlines.

### Variants & Sizes
```html
<!-- Solid theme buttons -->
<button type="button" class="btn btn-primary">Enroll Now</button>
<button type="button" class="btn btn-secondary">Save Draft</button>
<button type="button" class="btn btn-success">Mark Complete</button>
<button type="button" class="btn btn-danger">Delete Track</button>

<!-- Outline variants & sizing -->
<a href="#syllabus" class="btn btn-outline-primary btn-lg">Download Syllabus</a>
<button type="button" class="btn btn-outline-dark btn-sm">Preview</button>
```

### Accessible Disabled States (`<button>` vs. `<a>`)
- **`<button disabled>`**: Natively prevents clicks and removes the element from keyboard `Tab` order.
- **`<a class="btn btn-primary disabled">`**: Anchor links do **not** support the HTML `disabled` attribute! Bootstrap styles `.disabled` with `pointer-events: none`, **but keyboard users can still `Tab` to it** unless you also add `aria-disabled="true"` and `tabindex="-1"`:

```html
<button type="button" class="btn btn-primary" disabled>Enrollment Closed</button>

<a href="#" class="btn btn-secondary disabled" tabindex="-1" aria-disabled="true">
  Syllabus Coming Soon
</a>
```

### Toggle Buttons (`data-bs-toggle="button"`)
```html
<button type="button" class="btn btn-outline-primary" data-bs-toggle="button" aria-pressed="false">
  Bookmark Course
</button>
```
Clicking toggles `.active` and flips `aria-pressed="true"` automatically.

---

## 2. Button Groups (`.btn-group` & `.btn-toolbar`)

Group related actions horizontally (or vertically) with merged borders and rounded outer corners:

```html
<!-- Always label groups with aria-label for screen readers -->
<div class="btn-group" role="group" aria-label="Course view options">
  <button type="button" class="btn btn-outline-primary active" aria-current="true">Modules</button>
  <button type="button" class="btn btn-outline-primary">Resources</button>
  <button type="button" class="btn btn-outline-primary">Notes</button>
</div>
```

### Radio/Checkbox Toggle Button Groups (`.btn-check`)
Pair visually hidden radio inputs with `<label class="btn ...">` so users pick one option with native keyboard arrow support:
```html
<div class="btn-group" role="group" aria-label="Track difficulty filter">
  <input type="radio" class="btn-check" name="level" id="lvl-all" autocomplete="off" checked />
  <label class="btn btn-outline-dark" for="lvl-all">All</label>

  <input type="radio" class="btn-check" name="level" id="lvl-beg" autocomplete="off" />
  <label class="btn btn-outline-dark" for="lvl-beg">Beginner</label>

  <input type="radio" class="btn-check" name="level" id="lvl-adv" autocomplete="off" />
  <label class="btn btn-outline-dark" for="lvl-adv">Advanced</label>
</div>
```
- Combine multiple `.btn-group` containers inside `<div class="btn-toolbar gap-2" role="toolbar" aria-label="...">` for editor or dashboard toolbars.
- Use `.btn-group-sm`, `.btn-group-lg`, or `.btn-group-vertical` when vertical stacking fits better.

---

## 3. Badges (`.badge`)

Badges scale proportionally to their parent element's `font-size` (using `em` units) and work cleanly with Bootstrap 5.3 `.text-bg-*` contrast helpers:

```html
<h2>Python Engineering <span class="badge text-bg-primary rounded-pill">v3.12</span></h2>

<!-- Screen-reader context for numeric counts inside buttons -->
<button type="button" class="btn btn-outline-dark">
  Assignments <span class="badge text-bg-danger ms-1">4</span>
  <span class="visually-hidden">unread assignments</span>
</button>
```
*(Why `.visually-hidden`? Without `"unread assignments"`, a screen reader announces `"Assignments 4"`, which lacks context!)*

---

## 4. Alerts (`.alert`)

Alerts display contextual status feedback (`alert-primary`, `alert-success`, `alert-warning`, `alert-danger`, `alert-info`):

```html
<div class="alert alert-warning alert-dismissible fade show" role="alert">
  <h3 class="alert-heading h5">Deadline Reminder</h3>
  <p class="mb-0">
    Submit your REST API lab by Friday. Check the <a href="#rubric" class="alert-link">grading rubric</a>.
  </p>
  <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
</div>
```
- **`.alert-link`** matches link color cleanly to the alert palette for WCAG contrast.
- **`data-bs-dismiss="alert"`** on `.btn-close` removes the alert smoothly from the DOM using Bootstrap's vanilla JS plugin.
- **Note on `role="alert"`:** Only place `role="alert"` on dynamic status notifications injected or shown on error/success; static decorative tips can omit `role="alert"` so screen readers aren't interrupted unnecessarily on page load.

---

## 5. Progress Indicators (`.progress` & `.progress-bar`)

**Important Bootstrap 5.3 update:** Starting in Bootstrap 5.3, **`role="progressbar"` and `aria-*` attributes belong on the outer `.progress` wrapper**, while the inner `.progress-bar` handles only visual width, color, and label!

```html
<div
  class="progress"
  role="progressbar"
  aria-label="Python track completion"
  aria-valuenow="65"
  aria-valuemin="0"
  aria-valuemax="100"
  style="height: 22px;"
>
  <div class="progress-bar bg-success progress-bar-striped" style="width: 65%;">
    65%
  </div>
</div>
```

### Stacked Multi-Segment Progress Bars (`.progress-stacked`)
```html
<div class="progress-stacked">
  <div class="progress" role="progressbar" aria-label="Completed modules" aria-valuenow="50" aria-valuemin="0" aria-valuemax="100" style="width: 50%">
    <div class="progress-bar bg-primary">50% Done</div>
  </div>
  <div class="progress" role="progressbar" aria-label="In progress modules" aria-valuenow="25" aria-valuemin="0" aria-valuemax="100" style="width: 25%">
    <div class="progress-bar bg-info text-dark">25% Active</div>
  </div>
</div>
```
*(Add `.progress-bar-animated` sparingly — respect `prefers-reduced-motion`, which Bootstrap disables automatically when the user sets reduced motion!)*

---

## Common mistakes
- Putting `disabled` on `<a class="btn btn-primary" disabled>` — invalid HTML! Use `.disabled`, `aria-disabled="true"`, and `tabindex="-1"`, or use a real `<button disabled>`.
- Placing `role="progressbar"` and `aria-valuenow` on the inner `.progress-bar` instead of the outer `.progress` wrapper in Bootstrap 5.3.
- Using `<a href="#">` without `role="button"` for non-navigation JS actions (always prefer `<button type="button">` for actions and `<a>` strictly for links!).
- Forgetting `aria-label` on `.btn-group`, `.progress`, and icon-only `.btn-close` controls.

## Practical exercise
1. Create a course header toolbar with a `.btn-group` filter (`All`, `Active`, `Completed`) using `.btn-check` radio inputs and a `"Notifications"` button carrying a `.badge` with `.visually-hidden` text.
2. Add a dismissible `.alert-success` banner containing an `.alert-link` and test closing it via mouse and keyboard (`Tab` to `×` + `Enter`).
3. Build a Bootstrap 5.3 `.progress` bar set to `70%` with proper `aria-valuenow="70"` on `.progress` and inspect how screen readers or DevTools Accessibility tree read its role and value.

## Knowledge check
1. How do you properly disable an `<a class="btn ...">` link for both mouse and keyboard users?
2. Why should `.visually-hidden` text accompany numeric notification `.badge` counts inside buttons?
3. What does `.alert-link` do inside a Bootstrap `.alert` component?
4. In Bootstrap 5.3, which element receives `role="progressbar"` and `aria-valuenow` — `.progress` or `.progress-bar`?
5. When should you choose `<button type="button" class="btn ...">` instead of `<a class="btn ...">`?

## Quick revision
- Use **`.btn`** + variants (`.btn-primary`, `.btn-outline-*`), **`.btn-group`**, and **`.btn-check`** for clean interactive actions.
- Use **`.badge`** (with `.text-bg-*` and `.visually-hidden` context) and **`.alert`** (with `.alert-link` and `data-bs-dismiss="alert"`).
- On Bootstrap 5.3 **`.progress`**, put **`role="progressbar"`** and **`aria-valuenow/min/max`** on the outer `.progress` container.
