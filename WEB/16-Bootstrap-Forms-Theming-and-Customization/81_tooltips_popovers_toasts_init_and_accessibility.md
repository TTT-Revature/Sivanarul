# 81. Tooltips, Popovers, and Toasts: Initialization and Accessibility Limitations

## Learning objectives
- Initialize **Tooltips**, **Popovers**, and **Toasts** safely in Bootstrap 5 using `getOrCreateInstance()` and `bootstrap.bundle.min.js`.
- Understand the **accessibility limitations** of hover tooltips, interactive popovers, and auto-hiding toasts — and apply accessible workarounds.
- Configure **ARIA live regions** (`aria-live`, `aria-atomic`, `role="status"` / `role="alert"`) properly so Toasts announce cleanly to assistive tools.

---

## 1. Tooltips (`bootstrap.Tooltip`)

Tooltips show short, plain-text hints when hovering or focusing an element. Because they depend on **Popper** and are **opt-in**, you must load `bootstrap.bundle.min.js` and initialize them in JS:

```html
<button
  type="button"
  class="btn btn-outline-secondary"
  data-bs-toggle="tooltip"
  data-bs-placement="top"
  data-bs-title="Save progress locally before submitting"
>
  Draft Info
</button>

<script>
  document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach((el) => {
    bootstrap.Tooltip.getOrCreateInstance(el);
  });
</script>
```

### Accessibility Limitations of Tooltips
1. **Touch devices have no hover:** Mobile users cannot hover — default `hover focus` triggers miss touch users unless attached to focusable/tappable elements or replaced with visible helper text (`.form-text`).
2. **Never put essential info or HTML links inside tooltips:** Tooltips disappear on blur/mouse-out and aren't meant for interactive links (`<a>` or `<button>`) or critical form validation errors.
3. **Never place tooltips directly on `disabled` buttons:** Browsers block mouse/focus events on `disabled` elements! Wrap a disabled button in a focusable `<span>`:
   ```html
   <span class="d-inline-block" tabindex="0" data-bs-toggle="tooltip" data-bs-title="Complete Step 1 first">
     <button class="btn btn-primary" type="button" disabled>Continue</button>
   </span>
   ```

---

## 2. Popovers (`bootstrap.Popover`)

Popovers display richer titled overlays (`data-bs-title` + `data-bs-content`) on click or focus, also powered by **Popper** and opt-in JS:

```html
<button
  type="button"
  class="btn btn-outline-info"
  data-bs-toggle="popover"
  data-bs-trigger="focus"
  data-bs-title="Cohort Billing Policy"
  data-bs-content="Full refund available within 7 days of cohort launch."
>
  Refund Policy
</button>

<script>
  document.querySelectorAll('[data-bs-toggle="popover"]').forEach((el) => {
    bootstrap.Popover.getOrCreateInstance(el);
  });
</script>
```

### Accessibility Limitations of Popovers
- **Dismiss-on-next-click (`data-bs-trigger="focus"`):** Ensures clicking anywhere else (or tabbing away) closes the popover without leaving orphaned overlays on screen! Note: use `<a>` with `tabindex="0"` or `<button type="button">` for cross-browser `focus` trigger compatibility (Safari doesn't always focus `<button>` on click without `tabindex="0"`).
- **Avoid interactive forms inside Popovers:** Popper appends popovers to `<body>` by default — far away in the DOM from the trigger button — so keyboard users pressing `Tab` won't naturally step into links inside the popover! Use a **Modal** or **Collapse** panel whenever users must interact with buttons or inputs inside the overlay!

---

## 3. Toasts (`bootstrap.Toast`)

Toasts mimic lightweight push notifications ("Saved!", "Seat Confirmed") floating in a corner `.toast-container`:

```html
<!-- 1. Live Region Container MUST exist in the DOM BEFORE showing a toast! -->
<div class="toast-container position-fixed bottom-0 end-0 p-3">
  <div
    id="enrollToast"
    class="toast"
    role="status"
    aria-live="polite"
    aria-atomic="true"
  >
    <div class="toast-header">
      <strong class="me-auto">BookNest Academy</strong>
      <small>Just now</small>
      <button type="button" class="btn-close" data-bs-dismiss="toast" aria-label="Close notification"></button>
    </div>
    <div class="toast-body">
      Enrollment request submitted! Check your inbox for confirmation.
    </div>
  </div>
</div>
```

```javascript
const toastEl = document.getElementById('enrollToast');
const toast = bootstrap.Toast.getOrCreateInstance(toastEl, {
  autohide: true,
  delay: 5000,
});
toast.show();
```

### Accessibility Rules & Limitations for Toasts
1. **Pre-existing DOM Container:** Screen readers watch live regions **only after they exist in the DOM**. Always render `<div class="toast-container">` (or the `.toast` element itself) on initial page load before calling `.show()`!
2. **`polite` vs. `assertive`:**
   - Use **`role="status"` + `aria-live="polite"`** for routine confirmations ("Saved") so the screen reader finishes its current sentence first.
   - Use **`role="alert"` + `aria-live="assertive"`** only for urgent failure alerts ("Session expiring!").
   - Always add **`aria-atomic="true"`** so the whole toast message is announced together rather than fragments.
3. **Timing Limitation (`autohide`):** Screen-reader and cognitive-accessibility users may need more than 5 seconds to read or reach a button inside a toast! If a toast contains an action link ("Undo") or critical error, set **`data-bs-autohide="false"`** (or `autohide: false`) so it stays visible until explicitly dismissed!

---

## Common mistakes
- Forgetting to run `bootstrap.Tooltip.getOrCreateInstance` / `bootstrap.Popover.getOrCreateInstance` and expecting `data-bs-toggle="tooltip"` to work automatically.
- Putting interactive links/buttons inside a Tooltip or Popover instead of using a **Modal** or **Collapse** panel.
- Dynamically creating both the `aria-live` wrapper and the `.toast` simultaneously in JavaScript on button click (screen readers frequently miss newly injected live regions!).
- Setting `autohide: true` with a tiny `delay: 1500` on an important error or "Undo" toast (violates WCAG timing guidelines).

## Practical exercise
1. Add one enabled Tooltip button, one disabled button wrapped in `<span tabindex="0">` with a Tooltip, and one `data-bs-trigger="focus"` Popover; test all three using only `Tab` and `Shift+Tab`.
2. Mount a `.toast-container` in HTML with `role="status"`, `aria-live="polite"`, and `aria-atomic="true"`, and trigger `bootstrap.Toast.getOrCreateInstance(el).show()` on button click.
3. Test toggling `autohide: false` on a toast containing a follow-up instruction and verify pressing `Tab` reaches its `.btn-close` button cleanly.

## Knowledge check
1. Why are Tooltips and Popovers problematic for touchscreens and disabled `<button>` elements, and how do you attach a tooltip to a disabled button?
2. Why should you prefer a Modal or Collapse panel over a Popover when displaying interactive form inputs?
3. Why must a Toast's `aria-live` container already exist in the DOM before `.show()` is called?
4. When should a Toast use `role="status"` + `aria-live="polite"` vs. `role="alert"` + `aria-live="assertive"`?
5. Why should action-bearing or critical Toasts set `autohide: false`?

## Quick revision
- **Tooltips & Popovers** require Popper (`bootstrap.bundle.min.js`) and opt-in `getOrCreateInstance()` initialization; keep them non-essential and non-interactive.
- **Toasts** use `bootstrap.Toast.getOrCreateInstance(el).show()` inside a **pre-rendered** `aria-live` + `aria-atomic="true"` container.
- Set **`autohide: false`** whenever users need time to read critical errors or click an action inside a toast.
