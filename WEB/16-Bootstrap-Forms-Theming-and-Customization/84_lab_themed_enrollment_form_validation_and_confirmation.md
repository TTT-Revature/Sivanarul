# 84. Lab — Build a Themed Enrollment Form with Clear Validation and a Confirmation Dialog

## Learning objectives
- Build a **themed BookNest Enrollment Form** (`enrollment-lab/`) combining custom **`--bs-*` theme overrides (`css/theme.css`)** and a working **Light / Dark Color Mode (`data-bs-theme`)** toggle.
- Combine **floating labels**, **input groups (`.has-validation`)**, **selects**, **accessible fieldsets/radios**, **switches**, and **opt-in Tooltips**.
- Wire **accessible client-side validation** (`novalidate`, `.needs-validation`, error summary `role="alert"`, `aria-invalid`, `aria-describedby`, auto-focus) leading into a **Confirmation Modal Dialog** and an accessible **Success Toast** (`aria-live="polite"`).

---

## Project Folder Structure
Create a folder named `enrollment-lab/` with two files:

```text
enrollment-lab/
├── css/
│   └── theme.css      # Brand --bs-* CSS variable overrides + Light/Dark styling
└── index.html         # Themed enrollment form, validation, confirmation modal & toast
```

---

## Step 1: Create `enrollment-lab/css/theme.css`

Keep overrides minimal, clean, and variable-driven (no `!important` chains, no edited vendor files!):

```css
/* Loaded AFTER bootstrap.min.css */
:root {
  --bs-border-radius: 0.6rem;
  --bs-border-radius-lg: 1rem;
  --bs-primary: #1d4ed8;
  --bs-primary-rgb: 29, 78, 216;
  --bs-link-color: #1d4ed8;
  --bs-link-hover-color: #1e40af;
}

[data-bs-theme="dark"] {
  --bs-primary: #60a5fa;
  --bs-primary-rgb: 96, 165, 250;
  --bs-body-bg: #0f172a;
  --bs-tertiary-bg: #1e293b;
  --bs-border-color: #334155;
}

.btn-primary {
  --bs-btn-bg: #1d4ed8;
  --bs-btn-border-color: #1d4ed8;
  --bs-btn-hover-bg: #1e40af;
  --bs-btn-hover-border-color: #1e40af;
  --bs-btn-active-bg: #1e3a8a;
  --bs-btn-active-border-color: #1e3a8a;
}

.brand-accent-bar {
  border-top: 5px solid var(--bs-primary);
}
```

---

## Step 2: Create `enrollment-lab/index.html`

```html
<!doctype html>
<html lang="en" data-bs-theme="light">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Cohort Enrollment — BookNest Academy</title>
    <!-- 1. Bootstrap 5.3 CSS -->
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      rel="stylesheet"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous"
    />
    <!-- 2. Custom Theme Overrides Loaded AFTER Bootstrap -->
    <link rel="stylesheet" href="css/theme.css" />
  </head>
  <body class="d-flex flex-column min-vh-100 bg-body-tertiary">
    <!-- Top Header with Light/Dark Color Mode Switch -->
    <header class="bg-body border-bottom">
      <div class="container py-3 d-flex justify-content-between align-items-center">
        <span class="fw-bold fs-5">BookNest Academy</span>
        <button type="button" class="btn btn-outline-secondary btn-sm" id="themeToggle" aria-pressed="false">
          Switch to Dark Mode
        </button>
      </div>
    </header>

    <main class="container py-5 flex-grow-1">
      <div class="row justify-content-center">
        <div class="col-12 col-md-10 col-lg-8">
          <div class="card shadow-sm brand-accent-bar">
            <div class="card-body p-4 p-md-5">
              <div class="d-flex justify-content-between align-items-start gap-2 mb-3">
                <div>
                  <h1 class="h2 fw-bold mb-1">Cohort Enrollment</h1>
                  <p class="text-body-secondary mb-0">
                    Complete your details below. Review your summary before confirming your seat.
                  </p>
                </div>
                <button
                  type="button"
                  class="btn btn-outline-info btn-sm flex-shrink-0"
                  data-bs-toggle="tooltip"
                  data-bs-placement="left"
                  data-bs-title="Zero commitment: seats can be switched anytime before Week 2."
                >
                  Policy Hint
                </button>
              </div>

              <!-- Accessible Error Summary Alert (Hidden until invalid submit) -->
              <div id="formErrorSummary" class="alert alert-danger d-none" role="alert">
                <strong>Please fix the highlighted fields:</strong>
                <ul class="mb-0 mt-1" id="formErrorList"></ul>
              </div>

              <form id="enrollForm" class="needs-validation" novalidate>
                <!-- 1. Floating Label Full Name (placeholder required + input before label!) -->
                <div class="form-floating mb-3">
                  <input
                    type="text"
                    class="form-control"
                    id="fullName"
                    placeholder="Siva Kumar"
                    minlength="2"
                    aria-describedby="nameHelp nameError"
                    required
                  />
                  <label for="fullName">Full Name</label>
                  <div id="nameHelp" class="form-text">Printed on your course certificate.</div>
                  <div id="nameError" class="invalid-feedback">
                    Enter your full name (at least 2 characters).
                  </div>
                </div>

                <!-- 2. Input Group Email + .has-validation -->
                <div class="mb-3">
                  <label for="studentEmail" class="form-label">Email Address</label>
                  <div class="input-group has-validation">
                    <span class="input-group-text" id="emailAddon">@</span>
                    <input
                      type="email"
                      class="form-control"
                      id="studentEmail"
                      placeholder="you@booknest.com"
                      aria-describedby="emailAddon emailError"
                      required
                    />
                    <div id="emailError" class="invalid-feedback">
                      Provide a valid email address (for example, name@domain.com).
                    </div>
                  </div>
                </div>

                <!-- 3. Responsive 2-Column Selects -->
                <div class="row g-3 mb-3">
                  <div class="col-12 col-md-7">
                    <label for="trackSelect" class="form-label">Engineering Track</label>
                    <select class="form-select" id="trackSelect" aria-describedby="trackError" required>
                      <option value="" selected disabled>Select a track...</option>
                      <option value="Python &amp; Testing">Python &amp; Testing</option>
                      <option value="MongoDB Architecture">MongoDB Architecture</option>
                      <option value="HTML, CSS &amp; Bootstrap 5">HTML, CSS &amp; Bootstrap 5</option>
                    </select>
                    <div id="trackError" class="invalid-feedback">Choose an engineering track.</div>
                  </div>

                  <div class="col-12 col-md-5">
                    <label for="cohortMonth" class="form-label">Start Cohort</label>
                    <select class="form-select" id="cohortMonth" aria-describedby="cohortError" required>
                      <option value="" selected disabled>Choose month...</option>
                      <option value="January 2027">January 2027</option>
                      <option value="February 2027">February 2027</option>
                    </select>
                    <div id="cohortError" class="invalid-feedback">Select a starting month.</div>
                  </div>
                </div>

                <!-- 4. Accessible Fieldset Radios -->
                <fieldset class="mb-3">
                  <legend class="col-form-label pt-0 fw-semibold">Learning Format</legend>
                  <div class="form-check form-check-inline">
                    <input class="form-check-input" type="radio" name="format" id="formatSelf" value="Self-Paced Labs" checked />
                    <label class="form-check-label" for="formatSelf">Self-Paced Labs</label>
                  </div>
                  <div class="form-check form-check-inline">
                    <input class="form-check-input" type="radio" name="format" id="formatLive" value="Live Mentor Cohort" />
                    <label class="form-check-label" for="formatLive">Live Mentor Cohort</label>
                  </div>
                </fieldset>

                <!-- 5. Required Switch -->
                <div class="form-check form-switch mb-4">
                  <input
                    class="form-check-input"
                    type="checkbox"
                    role="switch"
                    id="agreeTerms"
                    aria-describedby="termsError"
                    required
                  />
                  <label class="form-check-label" for="agreeTerms">
                    I agree to the BookNest Code of Conduct and lab submission guidelines.
                  </label>
                  <div id="termsError" class="invalid-feedback">
                    You must accept the guidelines before enrolling.
                  </div>
                </div>

                <div class="d-flex flex-column flex-sm-row gap-2 justify-content-end">
                  <button type="reset" class="btn btn-outline-secondary" id="resetBtn">Clear Form</button>
                  <button type="submit" class="btn btn-primary px-4">Review &amp; Confirm</button>
                </div>
              </form>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- Confirmation Modal Dialog -->
    <div
      class="modal fade"
      id="confirmModal"
      tabindex="-1"
      aria-labelledby="confirmModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content">
          <div class="modal-header">
            <h2 class="modal-title fs-5" id="confirmModalLabel">Confirm Your Enrollment</h2>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close dialog"></button>
          </div>
          <div class="modal-body">
            <p class="text-body-secondary mb-3">Please verify your details before submitting:</p>
            <dl class="row mb-0">
              <dt class="col-sm-4">Name</dt>
              <dd class="col-sm-8" id="summaryName"></dd>
              <dt class="col-sm-4">Email</dt>
              <dd class="col-sm-8" id="summaryEmail"></dd>
              <dt class="col-sm-4">Track</dt>
              <dd class="col-sm-8" id="summaryTrack"></dd>
              <dt class="col-sm-4">Cohort</dt>
              <dd class="col-sm-8" id="summaryCohort"></dd>
              <dt class="col-sm-4">Format</dt>
              <dd class="col-sm-8 mb-0" id="summaryFormat"></dd>
            </dl>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Edit Details</button>
            <button type="button" class="btn btn-primary" id="finalConfirmBtn">Confirm Enrollment</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Pre-mounted Live Region Toast Container -->
    <div class="toast-container position-fixed bottom-0 end-0 p-3">
      <div
        id="successToast"
        class="toast"
        role="status"
        aria-live="polite"
        aria-atomic="true"
      >
        <div class="toast-header bg-success text-white">
          <strong class="me-auto">Enrollment Confirmed</strong>
          <small>Just now</small>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="toast" aria-label="Close notification"></button>
        </div>
        <div class="toast-body" id="toastMessage">
          Your seat is reserved! Check your email for onboarding instructions.
        </div>
      </div>
    </div>

    <footer class="py-3 bg-body border-top text-center small text-body-secondary">
      &copy; 2026 BookNest Academy — Themed Bootstrap 5.3 Forms Lab
    </footer>

    <!-- Bootstrap 5.3 JS Bundle (Popper included, zero jQuery) -->
    <script
      src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
      integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
      crossorigin="anonymous"
    ></script>

    <script>
      // 1. Opt-in Tooltips
      document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach((el) => {
        bootstrap.Tooltip.getOrCreateInstance(el);
      });

      // 2. Light / Dark Color Mode Switcher
      const themeToggleBtn = document.getElementById('themeToggle');
      themeToggleBtn.addEventListener('click', () => {
        const current = document.documentElement.getAttribute('data-bs-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-bs-theme', next);
        themeToggleBtn.textContent = next === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode';
        themeToggleBtn.setAttribute('aria-pressed', String(next === 'dark'));
      });

      // 3. Accessible Form Validation + Confirmation Modal + Success Toast
      const form = document.getElementById('enrollForm');
      const errorSummary = document.getElementById('formErrorSummary');
      const errorList = document.getElementById('formErrorList');
      const confirmModalEl = document.getElementById('confirmModal');
      const finalConfirmBtn = document.getElementById('finalConfirmBtn');
      const successToastEl = document.getElementById('successToast');

      const confirmModal = bootstrap.Modal.getOrCreateInstance(confirmModalEl);
      const successToast = bootstrap.Toast.getOrCreateInstance(successToastEl, { delay: 6000 });

      const fields = form.querySelectorAll('input, select');

      // Update aria-invalid live as user fixes text inputs, selects, or switches
      fields.forEach((field) => {
        const syncAriaInvalid = () => {
          if (form.classList.contains('was-validated')) {
            if (field.checkValidity()) {
              field.removeAttribute('aria-invalid');
            } else {
              field.setAttribute('aria-invalid', 'true');
            }
          }
        };
        field.addEventListener('input', syncAriaInvalid);
        field.addEventListener('change', syncAriaInvalid);
      });

      form.addEventListener('submit', (event) => {
        event.preventDefault();
        event.stopPropagation();

        errorList.innerHTML = '';

        if (!form.checkValidity()) {
          form.classList.add('was-validated');
          let firstInvalid = null;

          fields.forEach((field) => {
            if (!field.checkValidity()) {
              field.setAttribute('aria-invalid', 'true');
              if (!firstInvalid) firstInvalid = field;
              const label = form.querySelector(`label[for="${field.id}"]`);
              const li = document.createElement('li');
              li.textContent = `${label?.textContent?.trim() || field.id}: ${field.validationMessage}`;
              errorList.appendChild(li);
            } else {
              field.removeAttribute('aria-invalid');
            }
          });

          errorSummary.classList.remove('d-none');
          firstInvalid?.focus();
          return;
        }

        // All valid: hide error summary, populate modal summary, open dialog
        errorSummary.classList.add('d-none');
        form.classList.add('was-validated');

        document.getElementById('summaryName').textContent = document.getElementById('fullName').value.trim();
        document.getElementById('summaryEmail').textContent = document.getElementById('studentEmail').value.trim();
        document.getElementById('summaryTrack').textContent = document.getElementById('trackSelect').value;
        document.getElementById('summaryCohort').textContent = document.getElementById('cohortMonth').value;
        document.getElementById('summaryFormat').textContent =
          form.querySelector('input[name="format"]:checked')?.value ?? 'Self-Paced Labs';

        confirmModal.show();
      });

      // Move focus to confirm button once modal transition finishes
      confirmModalEl.addEventListener('shown.bs.modal', () => {
        finalConfirmBtn.focus();
      });

      // Handle final confirmation inside modal -> trigger accessible Toast
      finalConfirmBtn.addEventListener('click', () => {
        const chosenTrack = document.getElementById('trackSelect').value;
        document.getElementById('toastMessage').textContent =
          `Confirmed seat for ${chosenTrack}! Welcome to BookNest Academy.`;

        confirmModal.hide();
        form.reset();
        form.classList.remove('was-validated');
        fields.forEach((f) => f.removeAttribute('aria-invalid'));
        successToast.show();
      });

      document.getElementById('resetBtn').addEventListener('click', () => {
        form.classList.remove('was-validated');
        errorSummary.classList.add('d-none');
        fields.forEach((f) => f.removeAttribute('aria-invalid'));
      });
    </script>
  </body>
</html>
```

---

## Step 3: Verify Theme, Validation, Modal & Toast in DevTools

Serve `enrollment-lab/` with `python -m http.server 8000` and run these 5 checks:

1. **Theme & Dark Mode (`data-bs-theme`) Audit:**
   - Verify primary buttons and top accent bar adopt `#1d4ed8` (`css/theme.css` overrides Bootstrap's default `#0d6efd`).
   - Click `"Switch to Dark Mode"` and inspect `<html>`: confirm `data-bs-theme="dark"` flips card backgrounds, input surfaces, modal dialog, and contrast cleanly without hardcoded `.bg-white` flashes!
2. **Invalid Submit & Focus Management Check:**
   - Click `"Review & Confirm"` with an empty form.
   - Confirm `#formErrorSummary` (`role="alert"`) displays clear field errors, `.has-validation` keeps `@` input-group corners clean, `#fullName` receives `aria-invalid="true"` AND automatic keyboard focus!
3. **Live Correction Check:**
   - Type `"S"` (invalid `< 2` chars) then `"Siva"` in `#fullName` — verify `aria-invalid` disappears automatically and the floating label stays cleanly positioned above the text.
4. **Confirmation Modal & Toast Check:**
   - Fill all required fields and submit → `#confirmModal` opens and `shown.bs.modal` focuses `"Confirm Enrollment"`.
   - Click `"Confirm Enrollment"` (or press `Enter`) → modal closes cleanly, form resets, and `#successToast` appears with `role="status"` + `aria-live="polite"` + `aria-atomic="true"`.
5. **Zero jQuery & Clean Console Check:**
   - Verify DevTools Console shows **0 errors** and `typeof window.jQuery === "undefined"`.

---

## Lab Questions to Answer
1. Why did `css/theme.css` need to override `.btn-primary` `--bs-btn-*` variables in addition to `--bs-primary` on `:root`?
2. What two things break in `#fullName` if you omit `placeholder="Siva Kumar"` or put `<label>` before `<input>` inside `.form-floating`?
3. Why was `#successToast`'s `.toast-container` rendered directly in HTML on page load rather than created via `document.createElement` after clicking `"Confirm Enrollment"`?
4. How does `aria-describedby` + `aria-invalid="true"` + focusing `firstInvalid` improve form validation for keyboard and screen-reader users compared to red borders alone?

## Quick revision
- Load `css/theme.css` **after** `bootstrap.min.css` to override `--bs-*` tokens and support **`data-bs-theme`** Light/Dark toggling cleanly.
- Combine **`novalidate` + `.needs-validation` + `.has-validation`** with **`aria-invalid`**, **`aria-describedby`**, an alert summary, and focus recovery.
- Chain valid form submission cleanly into a **Confirmation Modal** (`shown.bs.modal` focus) and a **pre-mounted `aria-live` Toast** with zero jQuery.
