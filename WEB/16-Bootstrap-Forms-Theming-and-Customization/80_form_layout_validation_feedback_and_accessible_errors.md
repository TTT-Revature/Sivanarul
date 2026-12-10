# 80. Form Layout, Validation Feedback, and Accessible Error Messaging

## Learning objectives
- Structure responsive multi-column, horizontal, and inline forms using Bootstrap 5's **Grid (`row`, `col-*`, `g-3`)** and **`.col-form-label`**.
- Implement client-side (`.needs-validation` + `.was-validated`) and server-side (`.is-invalid` / `.is-valid`) validation feedback, including **`.has-validation`** on input groups.
- Deliver **accessible error messaging** with `aria-invalid`, `aria-describedby`, error summary alerts (`role="alert"`), and focus management.

---

## 1. Responsive Form Layouts

Bootstrap 5 replaced legacy `.form-group` and `.form-row` classes (from Bootstrap 4) with standard **spacing utilities (`mb-3`)** and the **12-column Grid (`.row` + `.col-*` + `.g-*`)**:

### A. Multi-Column Grid Form
```html
<form class="row g-3">
  <div class="col-12 col-md-6">
    <label for="firstName" class="form-label">First name</label>
    <input type="text" class="form-control" id="firstName" required />
  </div>
  <div class="col-12 col-md-6">
    <label for="lastName" class="form-label">Last name</label>
    <input type="text" class="form-control" id="lastName" required />
  </div>
  <div class="col-12 col-md-8">
    <label for="city" class="form-label">City</label>
    <input type="text" class="form-control" id="city" />
  </div>
  <div class="col-12 col-md-4">
    <label for="pinCode" class="form-label">Postal Code</label>
    <input type="text" class="form-control" id="pinCode" />
  </div>
</form>
```

### B. Horizontal Label-Beside-Input Form (`.col-form-label`)
Use **`.col-form-label`** on `<label>` inside a `.row` so the label aligns vertically with the center of the input box:
```html
<div class="row mb-3">
  <label for="horizEmail" class="col-sm-3 col-form-label">Work Email</label>
  <div class="col-sm-9">
    <input type="email" class="form-control" id="horizEmail" />
  </div>
</div>
```

### C. Compact Inline Filter Bar (`.row-cols-lg-auto`)
```html
<form class="row row-cols-lg-auto g-3 align-items-center">
  <div class="col-12">
    <label class="visually-hidden" for="inlineSearch">Course keyword</label>
    <input type="search" class="form-control" id="inlineSearch" placeholder="Search courses..." />
  </div>
  <div class="col-12">
    <button type="submit" class="btn btn-primary">Filter</button>
  </div>
</form>
```

---

## 2. Bootstrap Validation Feedback (`.was-validated` vs. `.is-invalid`)

Bootstrap supports two clean validation modes:

| Mode | Trigger Mechanism | When to Use |
|---|---|---|
| **Browser Constraint Validation** | `novalidate` + `.needs-validation` + JS adding `.was-validated` | Instant client-side HTML5 checks (`required`, `type="email"`, `minlength`, `pattern`) with branded Bootstrap UI instead of ugly browser popups |
| **Server-Side / Custom JS Validation** | Apply `.is-invalid` or `.is-valid` directly on individual controls | Backend errors ("Email already registered") or custom JS rules |

### Important: `.has-validation` for Input Groups!
Inside `.input-group`, adding `.invalid-feedback` breaks the right-side rounded border unless the `.input-group` includes **`.has-validation`**:

```html
<form class="needs-validation" novalidate>
  <div class="mb-3">
    <label for="username" class="form-label">Student Handle</label>
    <div class="input-group has-validation">
      <span class="input-group-text">@</span>
      <input
        type="text"
        class="form-control"
        id="username"
        aria-describedby="usernameError"
        required
      />
      <div id="usernameError" class="invalid-feedback">
        Choose a student handle (cannot be blank).
      </div>
    </div>
  </div>
  <button class="btn btn-primary" type="submit">Create Account</button>
</form>
```

---

## 3. Accessible Error Messaging Beyond Color Alone

Turning a border red is **not accessible** on its own (color-blind users and screen readers miss red outlines unless explicit ARIA states, error text, and focus cues exist!).

### Four Rules for Accessible Bootstrap Forms
1. **Link error text with `aria-describedby`:** Put an `id` on `.invalid-feedback` (`id="emailError"`) and reference it from `<input aria-describedby="emailHelp emailError">` so screen readers read the exact error message when the input receives focus.
2. **Set `aria-invalid="true"` dynamically:** CSS `.is-invalid` / `:invalid` changes appearance, while `aria-invalid="true"` announces the invalid state programmatically! Clear it (`removeAttribute('aria-invalid')`) once the user fixes the value.
3. **Never rely on `:invalid` auto-styling without `.was-validated`:** Adding `novalidate` + `.needs-validation` avoids screaming red borders *before* the user finishes typing!
4. **Move focus & summarize errors on failed submit:** On submit failure, reveal an error summary banner (`role="alert"`) or focus the first invalid field (`firstInvalid.focus()`) so keyboard users don't wonder why clicking Submit did nothing.

```javascript
const form = document.querySelector('.needs-validation');
const errorBanner = document.getElementById('formErrorSummary');

form.addEventListener('submit', (event) => {
  const inputs = form.querySelectorAll('input, select, textarea');

  if (!form.checkValidity()) {
    event.preventDefault();
    event.stopPropagation();

    inputs.forEach((field) => {
      if (!field.checkValidity()) {
        field.setAttribute('aria-invalid', 'true');
      } else {
        field.removeAttribute('aria-invalid');
      }
    });

    errorBanner?.classList.remove('d-none');
    form.querySelector(':invalid')?.focus();
  } else {
    errorBanner?.classList.add('d-none');
  }

  form.classList.add('was-validated');
});
```

---

## Common mistakes
- Leaving out `novalidate` when using `.needs-validation` (causes ugly native browser tooltip bubbles to fight Bootstrap's `.invalid-feedback`!).
- Putting `.was-validated` in HTML *on initial page load* (makes every empty required input turn red before the user touches anything!).
- Forgetting `.has-validation` on `.input-group` when nesting `.invalid-feedback` inside it (breaks input-group corner rounding).
- Relying on red `.is-invalid` border color alone without linking descriptive `.invalid-feedback` text via `aria-describedby` and updating `aria-invalid`.

## Practical exercise
1. Build a 2-column registration form (`First name`, `Last name`, `Handle` inside `.input-group.has-validation`, `Email`) using `novalidate` and `.needs-validation`.
2. Add an error summary alert (`role="alert"`, initially `.d-none`) and JS logic that sets `aria-invalid="true"` and focuses the first `:invalid` field on failed submit.
3. Test submitting empty via keyboard (`Tab` to Submit + `Enter`) and confirm focus jumps straight to the first missing field and screen-reader attributes (`aria-invalid`, `aria-describedby`) appear in DevTools Accessibility tree.

## Knowledge check
1. Why do `.needs-validation` forms include the HTML `novalidate` attribute?
2. What visual bug does `.has-validation` prevent inside an `.input-group`?
3. What is the difference between `.was-validated` on `<form>` vs. `.is-invalid` on an individual `<input>`?
4. Why does `<label class="col-sm-3 col-form-label">` look cleaner than `.form-label` in horizontal grid forms?
5. List three things required to make Bootstrap validation errors fully accessible to keyboard and screen-reader users.

## Quick revision
- Lay out forms cleanly using **`.row` + `.col-*` + `.g-3`**, **`.col-form-label`**, and **`.visually-hidden`** for compact inline toolbars.
- Pair **`novalidate` + `.needs-validation`** with JS adding **`.was-validated`** (and **`.has-validation`** on input groups).
- Make errors accessible with **`aria-describedby`**, **`aria-invalid="true"`**, clear **`.invalid-feedback`** text, and **focusing the first invalid field**.
