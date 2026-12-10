# 76. Dropdowns, Accordions, Tabs, and Modal Dialogs

## Learning objectives
- Build keyboard-navigable **dropdown menus** powered by Bootstrap + Popper positioning.
- Structure expandable FAQs and curriculum panels with **accordions** (single-open vs. always-open).
- Implement accessible multi-panel views using **nav tabs** (`tablist`, `tab`, `tabpanel`) and **modal dialogs** with focus trapping and `Esc` dismissal.

---

## 1. Dropdowns (`.dropdown`)

Dropdowns present contextual menu actions or links on click (never hover-only!) and support keyboard navigation out of the box (`Enter`/`Space` to open, `ArrowDown`/`ArrowUp` to move between items, `Esc` to close):

```html
<div class="dropdown">
  <button
    class="btn btn-outline-primary dropdown-toggle"
    type="button"
    data-bs-toggle="dropdown"
    aria-expanded="false"
  >
    Course Actions
  </button>
  <ul class="dropdown-menu dropdown-menu-end">
    <li><h6 class="dropdown-header">Downloads</h6></li>
    <li><a class="dropdown-item" href="#pdf">Syllabus PDF</a></li>
    <li><a class="dropdown-item" href="#starter">Starter ZIP</a></li>
    <li><hr class="dropdown-divider" /></li>
    <li><button type="button" class="dropdown-item text-danger">Unenroll</button></li>
  </ul>
</div>
```
- **Directions & alignment:** Use `.dropup`, `.dropend`, `.dropstart` on the wrapper, or `.dropdown-menu-end` to right-align the menu edge (prevents right-edge clipping inside navbars!).
- **Popper requirement:** Dropdown positioning relies on **Popper**, which is bundled inside `bootstrap.bundle.min.js`.

---

## 2. Accordions (`.accordion`)

Accordions organize FAQs or course syllabus weeks vertically, toggling content smoothly via Bootstrap's Collapse plugin:

```html
<div class="accordion" id="faqAccordion">
  <div class="accordion-item">
    <h2 class="accordion-header" id="faqHeadingOne">
      <button
        class="accordion-button"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#faqCollapseOne"
        aria-expanded="true"
        aria-controls="faqCollapseOne"
      >
        Do I need jQuery for Bootstrap 5?
      </button>
    </h2>
    <div
      id="faqCollapseOne"
      class="accordion-collapse collapse show"
      aria-labelledby="faqHeadingOne"
      data-bs-parent="#faqAccordion"
    >
      <div class="accordion-body">
        No. Bootstrap 5 runs strictly on vanilla JavaScript.
      </div>
    </div>
  </div>

  <div class="accordion-item">
    <h2 class="accordion-header" id="faqHeadingTwo">
      <button
        class="accordion-button collapsed"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#faqCollapseTwo"
        aria-expanded="false"
        aria-controls="faqCollapseTwo"
      >
        Can multiple panels stay open simultaneously?
      </button>
    </h2>
    <div
      id="faqCollapseTwo"
      class="accordion-collapse collapse"
      aria-labelledby="faqHeadingTwo"
      data-bs-parent="#faqAccordion"
    >
      <div class="accordion-body">
        Yes — simply omit <code>data-bs-parent</code> from each <code>.accordion-collapse</code> element.
      </div>
    </div>
  </div>
</div>
```

### Key Accordion Details
- **Initial closed state:** Closed items MUST start with **`.collapsed`** on `.accordion-button`, **`aria-expanded="false"`**, and no `.show` on `.accordion-collapse`.
- **Single-open vs. Multi-open:** Keep `data-bs-parent="#faqAccordion"` to close other panels automatically when one opens; omit `data-bs-parent` to allow multiple panels open at once.
- **Borderless mode:** Add `.accordion-flush` on `.accordion` to integrate cleanly inside cards or sidebars.

---

## 3. Nav Tabs & Pills (`.nav-tabs` / `.nav-pills`)

JavaScript-driven tabs switch overlapping content panels cleanly inside one section using standard WAI-ARIA `tablist` / `tab` / `tabpanel` roles:

```html
<ul class="nav nav-tabs mb-3" id="courseTabs" role="tablist">
  <li class="nav-item" role="presentation">
    <button
      class="nav-link active"
      id="overview-tab"
      data-bs-toggle="tab"
      data-bs-target="#overview-pane"
      type="button"
      role="tab"
      aria-controls="overview-pane"
      aria-selected="true"
    >
      Overview
    </button>
  </li>
  <li class="nav-item" role="presentation">
    <button
      class="nav-link"
      id="syllabus-tab"
      data-bs-toggle="tab"
      data-bs-target="#syllabus-pane"
      type="button"
      role="tab"
      aria-controls="syllabus-pane"
      aria-selected="false"
    >
      Syllabus
    </button>
  </li>
</ul>

<div class="tab-content" id="courseTabsContent">
  <div class="tab-pane fade show active" id="overview-pane" role="tabpanel" aria-labelledby="overview-tab" tabindex="0">
    <p>Course summary and prerequisites.</p>
  </div>
  <div class="tab-pane fade" id="syllabus-pane" role="tabpanel" aria-labelledby="syllabus-tab" tabindex="0">
    <p>Detailed module breakdown.</p>
  </div>
</div>
```

### Built-in Tab Accessibility Behavior
- Notice `role="presentation"` on `<li class="nav-item">` so screen readers see a clean list of `tab` controls directly inside `tablist`.
- Once focused inside the tablist, Bootstrap JS automatically supports **`ArrowLeft`** / **`ArrowRight`** (plus `Home`/`End`) to move between tabs, while `Tab` jumps straight into the active `tabindex="0"` `.tab-pane`!

---

## 4. Modal Dialogs (`.modal`)

Modals display focused dialogs (confirmations, enrollment forms, previews) on top of the current page while dimming background content:

```html
<button type="button" class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#enrollModal">
  Open Enrollment Form
</button>

<div class="modal fade" id="enrollModal" tabindex="-1" aria-labelledby="enrollModalLabel" aria-hidden="true">
  <div class="modal-dialog modal-dialog-centered">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title fs-5" id="enrollModalLabel">Enroll in Python Track</h2>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
        <label for="studentEmail" class="form-label">Email address</label>
        <input type="email" class="form-control" id="studentEmail" placeholder="you@example.com" />
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
        <button type="button" class="btn btn-primary">Confirm Seat</button>
      </div>
    </div>
  </div>
</div>
```

### Modal Variants & Critical Accessibility Rules
- **Placement rule:** Place `.modal` elements as direct children of `<body>` (never nested inside elements with `position: fixed`, `overflow: hidden`, or CSS `transform`, which clip the backdrop or trap `z-index`!).
- **Modifiers on `.modal-dialog`:** `.modal-dialog-centered` (vertical center), `.modal-dialog-scrollable` (scrolls long body inside fixed viewport), `.modal-sm` / `.modal-lg` / `.modal-xl` / `.modal-fullscreen-sm-down`.
- **Static backdrop:** Add `data-bs-backdrop="static"` and `data-bs-keyboard="false"` only for mandatory actions where accidental outside clicks shouldn't close the dialog.
- **Built-in focus trap:** Bootstrap traps `Tab` focus inside the open modal, closes on **`Esc`**, and returns focus to the triggering button upon closing! *(Never place `autofocus` inside a modal HTML attribute — use the `shown.bs.modal` JS event instead, covered in Module 77!)*

---

## Common mistakes
- Putting `role="tab"` on `<li>` instead of `<button class="nav-link">` (breaks screen-reader tab state and arrow-key switching).
- Nesting `.modal` inside a `.card` or transformed wrapper — causes the dark backdrop to cover the modal itself!
- Forgetting `.collapsed` and `aria-expanded="false"` on closed `.accordion-button` triggers (makes the +/- chevron icon appear upside down!).
- Using HTML `autofocus` inside a hidden modal instead of focusing on `shown.bs.modal`.

## Practical exercise
1. Create a 2-tab panel (`Overview` and `FAQ`) where the `FAQ` tab contains a 3-item `.accordion` (`data-bs-parent` enabled) and test navigating tabs using `ArrowLeft`/`ArrowRight` and `Tab`.
2. Add a `.dropdown` action menu inside a navbar header using `.dropdown-menu-end` and test `ArrowDown`, `ArrowUp`, and `Esc` keys.
3. Add a `.modal-dialog-centered` confirmation modal and test pressing `Tab` repeatedly while open to confirm focus stays trapped inside the modal until you press `Esc`.

## Knowledge check
1. Which keyboard keys navigate items inside an open Bootstrap `.dropdown-menu`?
2. How do you configure an `.accordion` so multiple items can stay open at the same time?
3. Why do `<li class="nav-item">` elements carry `role="presentation"` inside a `role="tablist"` tab bar?
4. Why should `.modal` markup sit directly under `<body>` rather than inside a `.card` or sidebar?
5. What happens to keyboard focus when a user opens a Bootstrap modal and then closes it with `Esc`?

## Quick revision
- **Dropdowns** use `data-bs-toggle="dropdown"` + Popper positioning and support `ArrowUp/Down` + `Esc` keyboard navigation.
- **Accordions** wrap Collapse items; `data-bs-parent` enforces single-open mode, while omitting it allows multi-open panels.
- **Tabs** use `tablist`/`tab`/`tabpanel` roles with `ArrowLeft`/`ArrowRight` switching; **Modals** trap focus inside `.modal-dialog` and restore focus when dismissed.
