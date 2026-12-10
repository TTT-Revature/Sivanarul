# 78. Lab — Assemble an Accessible Course Detail Page and Test Component Keyboard Behavior

## Learning objectives
- Assemble a complete, accessible **BookNest Course Detail Page** combining **Navbar**, **Offcanvas**, **Breadcrumbs**, **Cards**, **Badges**, **Alerts**, **Progress**, **Button Groups**, **Dropdowns**, **Tabs**, **List Groups**, **Accordions**, **Pagination**, **Tooltips**, and **Modals**.
- Wire opt-in **Tooltips** and dynamic **Modal** triggers using **`bootstrap.Tooltip.getOrCreateInstance()`**, **`show.bs.modal`**, and **`shown.bs.modal`** with zero jQuery.
- Systematically test every interactive component using **keyboard-only navigation** (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Arrow` keys, and `Esc`) and DevTools Accessibility checks.

---

## Project Folder Structure
Create a folder named `course-detail-lab/` with one complete file:

```text
course-detail-lab/
└── index.html
```

---

## Step 1: Create `course-detail-lab/index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Python &amp; Data Engineering — BookNest Academy</title>
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      rel="stylesheet"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous"
    />
  </head>
  <body class="d-flex flex-column min-vh-100 bg-body-tertiary">
    <!-- Skip Link for Keyboard Users -->
    <a class="visually-hidden-focusable position-absolute top-0 start-0 m-2 p-2 bg-dark text-white rounded" href="#main-content">
      Skip to main content
    </a>

    <!-- 1. Responsive Navbar + Offcanvas Trigger -->
    <header class="sticky-top bg-white border-bottom">
      <nav class="navbar navbar-expand-lg container" aria-label="Primary navigation">
        <a class="navbar-brand fw-bold" href="#">BookNest Academy</a>

        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#courseNavbar"
          aria-controls="courseNavbar"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="courseNavbar">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0">
            <li class="nav-item"><a class="nav-link" href="#">Catalog</a></li>
            <li class="nav-item"><a class="nav-link active" aria-current="page" href="#">Python Track</a></li>
            <li class="nav-item"><a class="nav-link" href="#curriculum">Curriculum</a></li>
          </ul>
          <div class="d-flex gap-2">
            <button
              class="btn btn-outline-secondary"
              type="button"
              data-bs-toggle="offcanvas"
              data-bs-target="#quickIndexDrawer"
              aria-controls="quickIndexDrawer"
            >
              Module Index
            </button>
            <button
              class="btn btn-primary"
              type="button"
              data-bs-toggle="modal"
              data-bs-target="#enrollModal"
              data-plan="Full Cohort Access"
            >
              Enroll Now
            </button>
          </div>
        </div>
      </nav>
    </header>

    <main id="main-content" class="container py-4">
      <!-- 2. Accessible Breadcrumb -->
      <nav aria-label="breadcrumb">
        <ol class="breadcrumb">
          <li class="breadcrumb-item"><a href="#">Home</a></li>
          <li class="breadcrumb-item"><a href="#">Engineering Tracks</a></li>
          <li class="breadcrumb-item active" aria-current="page">Python &amp; Data Engineering</li>
        </ol>
      </nav>

      <!-- 3. Dismissible Alert -->
      <div class="alert alert-info alert-dismissible fade show" role="alert">
        <strong>Mentor Office Hours:</strong> Live debugging sessions run Wednesdays at 2:00 PM IST.
        <a href="#faq-tab" class="alert-link">Check session rules</a>.
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close alert"></button>
      </div>

      <!-- 4. Course Header Card (Badges, Progress, Button Group, Dropdown, Tooltip) -->
      <section class="card border-0 shadow-sm mb-4" aria-labelledby="course-title">
        <div class="card-body p-4">
          <div class="d-flex flex-column flex-lg-row justify-content-between align-items-start gap-3 mb-3">
            <div>
              <div class="d-flex flex-wrap gap-2 mb-2">
                <span class="badge text-bg-primary rounded-pill">Module 01–46</span>
                <span class="badge text-bg-success rounded-pill">WCAG Tested</span>
              </div>
              <h1 id="course-title" class="h2 fw-bold mb-1">Python &amp; Data Engineering</h1>
              <p class="text-body-secondary mb-0">
                Core Python, OOP architecture, unit testing, SQL, and MongoDB aggregation pipelines.
              </p>
            </div>

            <!-- Button Group + Dropdown + Opt-in Tooltip -->
            <div class="btn-toolbar gap-2" role="toolbar" aria-label="Course actions">
              <div class="btn-group" role="group" aria-label="Bookmark and share">
                <button
                  type="button"
                  class="btn btn-outline-primary"
                  data-bs-toggle="button"
                  aria-pressed="false"
                >
                  Bookmark
                </button>
                <button
                  type="button"
                  class="btn btn-outline-secondary"
                  data-bs-toggle="tooltip"
                  data-bs-placement="top"
                  data-bs-title="Estimated 6 weeks at 8 hrs/week"
                >
                  Duration Info
                </button>
              </div>

              <div class="dropdown">
                <button
                  class="btn btn-dark dropdown-toggle"
                  type="button"
                  data-bs-toggle="dropdown"
                  aria-expanded="false"
                >
                  Resources
                </button>
                <ul class="dropdown-menu dropdown-menu-end">
                  <li><h2 class="dropdown-header fs-6">Downloads</h2></li>
                  <li><a class="dropdown-item" href="#syllabus">Syllabus PDF</a></li>
                  <li><a class="dropdown-item" href="#starter">Lab Starter Repo</a></li>
                  <li><hr class="dropdown-divider" /></li>
                  <li>
                    <button
                      type="button"
                      class="dropdown-item"
                      data-bs-toggle="modal"
                      data-bs-target="#enrollModal"
                      data-plan="Self-Paced Audit"
                    >
                      Audit Track Free
                    </button>
                  </li>
                </ul>
              </div>
            </div>
          </div>

          <!-- Bootstrap 5.3 Progress Bar (role & aria-* on .progress wrapper!) -->
          <div class="mt-3">
            <div class="d-flex justify-content-between small mb-1">
              <span class="fw-semibold">Track Completion</span>
              <span>65% (26 / 40 labs)</span>
            </div>
            <div
              class="progress"
              role="progressbar"
              aria-label="Course track completion"
              aria-valuenow="65"
              aria-valuemin="0"
              aria-valuemax="100"
            >
              <div class="progress-bar bg-success" style="width: 65%">65%</div>
            </div>
          </div>
        </div>
      </section>

      <!-- 5. Interactive Nav Tabs (Overview / Curriculum / FAQ) -->
      <section class="card border-0 shadow-sm" id="curriculum" aria-label="Course details">
        <div class="card-header bg-white pt-3 pb-0">
          <ul class="nav nav-tabs card-header-tabs" id="courseDetailTabs" role="tablist">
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
                Curriculum
              </button>
            </li>
            <li class="nav-item" role="presentation">
              <button
                class="nav-link"
                id="faq-tab"
                data-bs-toggle="tab"
                data-bs-target="#faq-pane"
                type="button"
                role="tab"
                aria-controls="faq-pane"
                aria-selected="false"
              >
                FAQ
              </button>
            </li>
          </ul>
        </div>

        <div class="card-body p-4">
          <div class="tab-content" id="courseDetailTabsContent">
            <!-- Tab 1: Overview + List Group -->
            <div
              class="tab-pane fade show active"
              id="overview-pane"
              role="tabpanel"
              aria-labelledby="overview-tab"
              tabindex="0"
            >
              <h2 class="h4 fw-bold mb-3">What You Will Build</h2>
              <div class="list-group mb-4">
                <a href="#syllabus" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
                  <span>1. BookStore CLI Capstone (Layered Python Packages)</span>
                  <span class="badge text-bg-success rounded-pill">Completed</span>
                </a>
                <a href="#syllabus" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
                  <span>2. MongoDB Schema Modeling &amp; ESR Indexing</span>
                  <span class="badge text-bg-primary rounded-pill">In Progress</span>
                </a>
                <button type="button" class="list-group-item list-group-item-action" disabled aria-disabled="true">
                  3. Production Deployment Audit (Unlocks Week 6)
                </button>
              </div>
              <button
                type="button"
                class="btn btn-primary"
                data-bs-toggle="modal"
                data-bs-target="#enrollModal"
                data-plan="Mentored Track"
              >
                Reserve Mentored Seat
              </button>
            </div>

            <!-- Tab 2: Curriculum Accordion + Pagination -->
            <div
              class="tab-pane fade"
              id="syllabus-pane"
              role="tabpanel"
              aria-labelledby="syllabus-tab"
              tabindex="0"
            >
              <h2 class="h4 fw-bold mb-3">Weekly Modules</h2>
              <div class="accordion mb-4" id="curriculumAccordion">
                <div class="accordion-item">
                  <h3 class="accordion-header" id="modHeading1">
                    <button
                      class="accordion-button"
                      type="button"
                      data-bs-toggle="collapse"
                      data-bs-target="#modCollapse1"
                      aria-expanded="true"
                      aria-controls="modCollapse1"
                    >
                      Week 1: Core Python, Packaging, and pytest
                    </button>
                  </h3>
                  <div
                    id="modCollapse1"
                    class="accordion-collapse collapse show"
                    aria-labelledby="modHeading1"
                    data-bs-parent="#curriculumAccordion"
                  >
                    <div class="accordion-body">
                      Covers virtual environments, PEP 8, exception testing, and modular repositories.
                    </div>
                  </div>
                </div>

                <div class="accordion-item">
                  <h3 class="accordion-header" id="modHeading2">
                    <button
                      class="accordion-button collapsed"
                      type="button"
                      data-bs-toggle="collapse"
                      data-bs-target="#modCollapse2"
                      aria-expanded="false"
                      aria-controls="modCollapse2"
                    >
                      Week 2: MongoDB Aggregation &amp; Transactions
                    </button>
                  </h3>
                  <div
                    id="modCollapse2"
                    class="accordion-collapse collapse"
                    aria-labelledby="modHeading2"
                    data-bs-parent="#curriculumAccordion"
                  >
                    <div class="accordion-body">
                      Covers <code>$match</code>, <code>$group</code>, <code>$lookup</code>, ACID sessions, and schema validation.
                    </div>
                  </div>
                </div>
              </div>

              <nav aria-label="Curriculum module pages">
                <ul class="pagination justify-content-center mb-0">
                  <li class="page-item disabled">
                    <a class="page-link" href="#" tabindex="-1" aria-disabled="true">Previous</a>
                  </li>
                  <li class="page-item active" aria-current="page">
                    <a class="page-link" href="#curriculum">1</a>
                  </li>
                  <li class="page-item"><a class="page-link" href="#curriculum">2</a></li>
                  <li class="page-item"><a class="page-link" href="#curriculum">3</a></li>
                  <li class="page-item"><a class="page-link" href="#curriculum">Next</a></li>
                </ul>
              </nav>
            </div>

            <!-- Tab 3: FAQ Collapse -->
            <div
              class="tab-pane fade"
              id="faq-pane"
              role="tabpanel"
              aria-labelledby="faq-tab"
              tabindex="0"
            >
              <h2 class="h4 fw-bold mb-3">Frequently Asked Questions</h2>
              <p>Click below to reveal session prerequisites:</p>
              <button
                class="btn btn-outline-primary mb-3"
                type="button"
                data-bs-toggle="collapse"
                data-bs-target="#faqPolicyCollapse"
                aria-expanded="false"
                aria-controls="faqPolicyCollapse"
              >
                Toggle Prerequisites &amp; Grading Policy
              </button>
              <div class="collapse" id="faqPolicyCollapse">
                <div class="card card-body bg-body-tertiary">
                  All labs require passing keyboard navigation checks and 0 console errors with zero jQuery dependencies.
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- 6. Offcanvas Quick Index Drawer (Direct child of <body>!) -->
    <div
      class="offcanvas offcanvas-end"
      tabindex="-1"
      id="quickIndexDrawer"
      aria-labelledby="quickIndexDrawerLabel"
    >
      <div class="offcanvas-header border-bottom">
        <h2 class="offcanvas-title h5" id="quickIndexDrawerLabel">Quick Module Index</h2>
        <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close index"></button>
      </div>
      <div class="offcanvas-body">
        <p class="text-body-secondary">Use keyboard Tab or Esc to test drawer focus management.</p>
        <div class="list-group list-group-flush">
          <a href="#course-title" class="list-group-item list-group-item-action">Course Header &amp; Progress</a>
          <a href="#curriculum" class="list-group-item list-group-item-action">Interactive Tabs &amp; Accordion</a>
        </div>
      </div>
    </div>

    <!-- 7. Shared Enrollment Modal (Direct child of <body>!) -->
    <div
      class="modal fade"
      id="enrollModal"
      tabindex="-1"
      aria-labelledby="enrollModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog modal-dialog-centered">
        <form class="modal-content" id="enrollForm">
          <div class="modal-header">
            <h2 class="modal-title fs-5" id="enrollModalLabel">Enroll in Python Track</h2>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close modal"></button>
          </div>
          <div class="modal-body">
            <p class="text-body-secondary small mb-3">
              Selected Option: <strong id="selectedPlanName">Full Cohort Access</strong>
            </p>
            <label for="enrollEmail" class="form-label">Student Email</label>
            <input
              type="email"
              class="form-control"
              id="enrollEmail"
              placeholder="siva@booknest.com"
              required
            />
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
            <button type="submit" class="btn btn-primary">Confirm Enrollment</button>
          </div>
        </form>
      </div>
    </div>

    <footer class="mt-auto py-3 bg-white border-top text-center small text-body-secondary">
      &copy; 2026 BookNest Academy — Accessible Bootstrap 5.3 Lab
    </footer>

    <!-- Bootstrap 5.3 Vanilla JS Bundle (Includes Popper, ZERO jQuery) -->
    <script
      src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
      integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
      crossorigin="anonymous"
    ></script>

    <!-- Custom Vanilla JS: Opt-in Tooltips + Modal Lifecycle Events -->
    <script>
      // 1. Initialize opt-in tooltips safely via getOrCreateInstance
      document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach((el) => {
        bootstrap.Tooltip.getOrCreateInstance(el);
      });

      // 2. Populate shared modal dynamically & focus email input once visible
      const enrollModalEl = document.getElementById('enrollModal');
      const selectedPlanEl = document.getElementById('selectedPlanName');
      const enrollEmailEl = document.getElementById('enrollEmail');
      const enrollFormEl = document.getElementById('enrollForm');

      enrollModalEl.addEventListener('show.bs.modal', (event) => {
        const triggerBtn = event.relatedTarget;
        const plan = triggerBtn?.getAttribute('data-plan') ?? 'Standard Access';
        selectedPlanEl.textContent = plan;
        console.log('[Event] show.bs.modal — plan:', plan);
      });

      enrollModalEl.addEventListener('shown.bs.modal', () => {
        enrollEmailEl.focus();
        console.log('[Event] shown.bs.modal — focus moved to email input');
      });

      enrollModalEl.addEventListener('hidden.bs.modal', () => {
        console.log('[Event] hidden.bs.modal — focus restored to:', document.activeElement);
      });

      enrollFormEl.addEventListener('submit', (event) => {
        event.preventDefault();
        bootstrap.Modal.getOrCreateInstance(enrollModalEl).hide();
      });
    </script>
  </body>
</html>
```

---

## Step 2: Run the Keyboard Accessibility Test Protocol

Serve `course-detail-lab/` with `python -m http.server 8000` and **put your mouse aside** — complete every check using only your keyboard:

1. **Skip Link & Top Navbar (`Tab` / `Enter`):**
   - Press `Tab` once from the browser address bar → verify `"Skip to main content"` appears cleanly; press `Tab` again to enter Navbar links.
   - At `360px` mobile width, `Tab` to `.navbar-toggler` and press `Enter` → verify menu expands and `aria-expanded` becomes `"true"`.
2. **Button Group, Tooltip & Dropdown (`Tab` / `Space` / `ArrowDown` / `Esc`):**
   - `Tab` to `"Bookmark"` and press `Space` → check `aria-pressed="true"` in DevTools.
   - `Tab` to `"Duration Info"` → verify the Popper-positioned Tooltip appears on keyboard focus (`trigger` defaults include `focus`)!
   - `Tab` to `"Resources"`, press `Enter` → press `ArrowDown` / `ArrowUp` through `"Syllabus PDF"`, `"Lab Starter Repo"`, and `"Audit Track Free"`, then press `Esc` to close and restore focus to `"Resources"`.
3. **Nav Tabs (`Tab` + `ArrowRight` / `ArrowLeft`):**
   - `Tab` onto the active `"Overview"` tab button (`role="tab"`).
   - Press **`ArrowRight`** → focus moves to `"Curriculum"` and activates `#syllabus-pane` automatically!
   - Press **`Tab`** once → focus moves directly into the active `.tab-pane` (`tabindex="0"`), then into the Accordion buttons!
4. **Accordion & Collapse (`Enter` / `Space`):**
   - Inside `"Curriculum"`, press `Enter` on `"Week 2: MongoDB Aggregation & Transactions"` → Week 2 expands while Week 1 collapses (`data-bs-parent`).
5. **Offcanvas Focus & `Esc` Check:**
   - `Tab` to `"Module Index"` and press `Enter` → Offcanvas slides open (`document.activeElement` moves inside).
   - Press `Tab` through its links, then press **`Esc`** → drawer closes and focus returns to `"Module Index"`!
6. **Modal Focus Trap & Lifecycle Event Check (`F12` → Console):**
   - Open the modal from `"Enroll Now"` (`data-plan="Full Cohort Access"`), then close with **`Esc`**.
   - Open it again from `"Reserve Mentored Seat"` (`data-plan="Mentored Track"`).
   - Confirm in Console:
     - `show.bs.modal` updates the plan name from `event.relatedTarget`.
     - `shown.bs.modal` places focus directly inside `#enrollEmail`.
     - Pressing `Tab` cycles **strictly inside the modal** (focus trap!).
     - Pressing `Esc` closes the modal and `hidden.bs.modal` logs that focus returned cleanly to the exact triggering button!

---

## Lab Questions to Answer
1. Why did `"Resources"` dropdown (`ArrowUp`/`ArrowDown`) and `"Duration Info"` tooltip fail if `bootstrap.bundle.min.js` were replaced with `bootstrap.min.js` alone?
2. Which keyboard keys switch between Bootstrap `role="tab"` buttons, and why do `.tab-pane` containers carry `tabindex="0"`?
3. Why did we move focus to `#enrollEmail` inside **`shown.bs.modal`** instead of using HTML `autofocus` or calling `.focus()` inside `show.bs.modal`?
4. Look at DevTools **Elements** when you click `"Skip to main content"` or press `Esc` on the modal: what happens to `document.activeElement` when a modal or offcanvas closes?

## Quick revision
- Combining Bootstrap 5.3's components with **unique `<nav aria-label>`**, **`.progress` `role="progressbar"`**, **`tabindex="-1"` on modals/offcanvas**, and **`tabindex="0"` on `.tab-pane`** ensures full WCAG keyboard accessibility.
- Use **`bootstrap.Tooltip.getOrCreateInstance()`** for opt-in Popper components and **`show.bs.*` / `shown.bs.*`** events for dynamic content and focus control.
- Always test **`Tab`**, **`Arrow` keys**, **`Enter`/`Space`**, **`Esc` dismissal**, and **focus restoration** with your mouse unplugged!
