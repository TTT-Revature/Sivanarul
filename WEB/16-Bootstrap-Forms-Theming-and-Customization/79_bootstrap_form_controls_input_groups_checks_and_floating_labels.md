# 79. Form Controls, Labels, Input Groups, Checks, Radios, and Floating Labels

## Learning objectives
- Style text inputs, selects, textareas, range sliders, and read-only fields cleanly using Bootstrap 5 **`.form-control`**, **`.form-select`**, and **`.form-label`**.
- Combine inputs with text prefixes, suffixes, and action buttons using **`.input-group`**.
- Build accessible checkboxes, radio buttons, switches (`.form-switch`), and **floating labels (`.form-floating`)** while respecting Bootstrap's CSS selector rules.

---

## 1. Core Form Controls & Accessible Labels

Remember from Module 63: Reboot normalizes form controls so inputs inherit `font-family` and `font-size`. Adding `.form-control` or `.form-select` applies full-width layout (`display: block; width: 100%`), consistent padding, focus rings, and `--bs-*` color mode support:

```html
<div class="mb-3">
  <label for="studentName" class="form-label">Full Name</label>
  <input
    type="text"
    class="form-control"
    id="studentName"
    aria-describedby="nameHelp"
    placeholder="Siva Kumar"
  />
  <div id="nameHelp" class="form-text">Appears on your completion certificate.</div>
</div>

<div class="mb-3">
  <label for="trackSelect" class="form-label">Engineering Track</label>
  <select class="form-select" id="trackSelect">
    <option value="" selected disabled>Choose a track...</option>
    <option value="python">Python &amp; Testing</option>
    <option value="mongodb">MongoDB Architecture</option>
    <option value="bootstrap">Bootstrap 5 UI</option>
  </select>
</div>
```

### Useful Control Variants
| Class / Attribute | Behavior |
|---|---|
| **`.form-control-sm` / `.form-control-lg`** | Compact or larger input/label/select sizing |
| **`readonly` + `.form-control-plaintext`** | Renders a read-only value styled like plain text (no box border) while still submitting with the form |
| **`.form-range`** | Cross-browser range slider (`<input type="range" class="form-range" min="1" max="10">`) |
| **`<datalist>`** | Autocomplete suggestions paired with `<input class="form-control" list="cityList">` |

---

## 2. Input Groups (`.input-group`)

Wrap `.form-control` or `.form-select` alongside `.input-group-text` spans or `.btn` buttons to attach currency symbols, domain suffixes, or search buttons seamlessly:

```html
<!-- Prefix & Suffix Addons -->
<label for="githubHandle" class="form-label">GitHub Profile</label>
<div class="input-group mb-3">
  <span class="input-group-text" id="urlPrefix">https://github.com/</span>
  <input
    type="text"
    class="form-control"
    id="githubHandle"
    aria-describedby="urlPrefix"
    placeholder="username"
  />
</div>

<!-- Button Addon -->
<div class="input-group mb-3">
  <input type="text" class="form-control" placeholder="Promo code" aria-label="Promo code" />
  <button class="btn btn-outline-primary" type="button">Apply</button>
</div>
```
*(Always keep `<label>` **outside** `.input-group`, linked by `for`/`id` — never put `<label>` inside `.input-group` or it collapses inline beside the input!)*

---

## 3. Checks, Radios, and Switches (`.form-check`)

Bootstrap replaces browser-inconsistent native checkboxes and radio circles using `.form-check`, `.form-check-input`, and `.form-check-label`:

```html
<!-- Radios -->
<fieldset class="mb-3">
  <legend class="col-form-label pt-0 fw-semibold">Study Mode</legend>
  <div class="form-check">
    <input class="form-check-input" type="radio" name="studyMode" id="modeSelf" value="self" checked />
    <label class="form-check-label" for="modeSelf">Self-Paced Labs</label>
  </div>
  <div class="form-check">
    <input class="form-check-input" type="radio" name="studyMode" id="modeLive" value="live" />
    <label class="form-check-label" for="modeLive">Live Mentor Cohort</label>
  </div>
</fieldset>

<!-- Toggle Switch -->
<div class="form-check form-switch mb-3">
  <input class="form-check-input" type="checkbox" role="switch" id="emailUpdates" checked />
  <label class="form-check-label" for="emailUpdates">Send weekly lab reminders</label>
</div>
```
- **Inline layout:** Add `.form-check-inline` to `.form-check` elements to line options horizontally.
- **Accessible grouping:** Wrap related radio buttons inside `<fieldset>` + `<legend>` so screen readers announce the group question alongside each radio choice!
- **Toggle pill buttons:** Remember `.btn-check` + `<label class="btn btn-outline-primary">` from Module 73 when button-style toggles fit better than checkboxes.

---

## 4. Floating Labels (`.form-floating`)

Floating labels sit inside the input box like a placeholder and smoothly animate upward when focused or filled:

```html
<div class="form-floating mb-3">
  <input
    type="email"
    class="form-control"
    id="floatingEmail"
    placeholder="name@example.com"
    required
  />
  <label for="floatingEmail">Email address</label>
</div>

<div class="form-floating mb-3">
  <select class="form-select" id="floatingTrack" aria-label="Select engineering track">
    <option selected value="py">Python &amp; Testing</option>
    <option value="db">MongoDB Architecture</option>
  </select>
  <label for="floatingTrack">Selected Track</label>
</div>
```

### Two Strict Rules for `.form-floating`
1. **A `placeholder` attribute is REQUIRED** on every `<input>` and `<textarea>` inside `.form-floating` (even if hidden behind the label!). Bootstrap detects whether the box is empty using the CSS `:placeholder-shown` pseudo-class — without `placeholder="..."`, the label floats permanently or overlaps typed text!
2. **`<input>` / `<select>` / `<textarea>` MUST come BEFORE `<label>`** in HTML source order (Bootstrap uses the CSS adjacent sibling combinator `~ label`!).

---

## Common mistakes
- Putting `<label>` *before* `<input>` inside `.form-floating`, or omitting `placeholder="..."` — breaks the floating label CSS selector completely!
- Relying on `placeholder="Full Name"` *instead* of a real `<label for="...">` (placeholders vanish when typing and fail accessibility audits!).
- Nesting `<label>` inside `.input-group` instead of placing `<label>` cleanly above `.input-group`.
- Putting checkboxes or radios inside `<input class="form-control">` (use `.form-check-input`, never `.form-control`, on checkboxes/radios!).

## Practical exercise
1. Build a profile form containing a `.form-floating` email field, an `.input-group` GitHub handle (`@` prefix), a `.form-select` track selector, and a `.form-switch` notification toggle.
2. Temporarily delete `placeholder="name@example.com"` from the `.form-floating` `<input>` and observe what breaks in the label animation — then restore it.
3. Verify clicking every `<label>` focuses or toggles its matching input cleanly (`for` matches `id`).

## Knowledge check
1. Why must every `<input>` inside `.form-floating` still carry a `placeholder` attribute even though the `<label>` covers it visually?
2. In `.form-floating`, which element comes first in HTML: `<input>` or `<label>`? Why?
3. What ARIA attribute connects `<div class="form-text">` helper text to an `<input>` for screen readers?
4. Why should `<label>` sit *outside* `.input-group` rather than inside it?
5. Why should related radio buttons be wrapped in `<fieldset>` with a `<legend>`?

## Quick revision
- Use **`.form-control`**, **`.form-select`**, and **`.form-label`** (with matching `for`/`id` + `aria-describedby` help text) for clean inputs.
- Use **`.input-group`** for attached prefixes/buttons and **`.form-check`** / **`.form-switch`** for accessible checks and radios.
- For **`.form-floating`**, always place **`<input placeholder="...">` BEFORE `<label>`**.
