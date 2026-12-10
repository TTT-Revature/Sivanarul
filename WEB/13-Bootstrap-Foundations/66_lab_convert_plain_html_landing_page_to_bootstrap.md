# 66. Lab — Convert a Plain HTML Landing Page to Bootstrap 5 Without Adding jQuery

## Learning objectives
- Convert a **plain, unstyled semantic HTML5 landing page** into a responsive **Bootstrap 5.3** page without writing custom CSS or adding **jQuery**.
- Apply Bootstrap's **starter structure**, **viewport metadata**, **Reboot**, **containers**, **breakpoints**, and **utility classes** (`spacing`, `display`, `colors`, `sizing`, `borders`).
- Load **`bootstrap.bundle.min.js`** for interactive components (`navbar` collapse + dismissible `alert` via `data-bs-*`) and verify zero jQuery dependencies in Browser DevTools.

---

## Project Folder Structure
Create a local working folder named `bootstrap-landing-lab/` containing two files so you can compare "before" and "after" side by side:

```text
bootstrap-landing-lab/
├── plain-index.html      # Step 1: Unstyled semantic HTML5 landing page
└── index.html            # Step 2: Converted Bootstrap 5 landing page (NO jQuery!)
```

---

## Step 1: Create the Plain HTML Landing Page (`plain-index.html`)

First, inspect the raw semantic HTML5 page with **zero CSS** and **zero JavaScript**:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>BookNest Academy — Plain HTML</title>
  </head>
  <body>
    <header>
      <a href="#">BookNest Academy</a>
      <nav aria-label="Main navigation">
        <ul>
          <li><a href="#tracks">Tracks</a></li>
          <li><a href="#highlights">Highlights</a></li>
          <li><a href="#enroll">Enroll</a></li>
        </ul>
      </nav>
    </header>

    <main>
      <section aria-label="Announcement">
        <p><strong>New Cohort:</strong> Fall Full-Stack Engineering admissions are now open.</p>
      </section>

      <section id="hero">
        <p>Bootcamp &amp; Self-Paced Labs</p>
        <h1>Master Python, Databases, and Modern Web UI</h1>
        <p>Build real production projects step by step — from command-line systems and MongoDB schemas to responsive front-end interfaces.</p>
        <p>
          <a href="#enroll">Start Learning</a>
          <a href="#tracks">Browse Tracks</a>
        </p>
      </section>

      <section id="tracks">
        <h2>Core Engineering Tracks</h2>
        <div>
          <article>
            <span>01 — Backend</span>
            <h3>Python &amp; Testing</h3>
            <p>Clean syntax, OOP architecture, unit testing with pytest, and async tasks.</p>
            <a href="#enroll">Explore Track</a>
          </article>

          <article>
            <span>02 — Data</span>
            <h3>SQL &amp; MongoDB</h3>
            <p>Relational joins, document schema patterns, indexing strategies, aggregation pipelines, and multi-document ACID transactions.</p>
            <a href="#enroll">Explore Track</a>
          </article>

          <article>
            <span>03 — Frontend</span>
            <h3>HTML, CSS &amp; Bootstrap 5</h3>
            <p>Semantic markup, Flexbox, CSS Grid, Reboot, and mobile-first utility design.</p>
            <a href="#enroll">Explore Track</a>
          </article>
        </div>
      </section>

      <section id="highlights">
        <h2>Why Engineers Choose BookNest</h2>
        <div>
          <div>
            <h3>Hands-On Labs</h3>
            <p>Every module finishes with a practical project tested in DevTools.</p>
          </div>
          <div>
            <h3>Zero Legacy Baggage</h3>
            <p>Modern HTML5, Flexbox, Grid, and vanilla JS — no jQuery required.</p>
          </div>
        </div>
      </section>

      <section id="enroll">
        <h2>Ready to Begin?</h2>
        <p>Join our next cohort and receive full lab guides, code reviews, and capstone feedback.</p>
        <a href="#hero">Request Syllabus</a>
      </section>
    </main>

    <footer>
      <p>&copy; 2026 BookNest Academy. Built with semantic HTML.</p>
    </footer>
  </body>
</html>
```

Open `plain-index.html` in your browser first — notice the default `8px` `body` margin, `Times New Roman` font, full-bleed unpadded text, stacked `<ul>` bullet links, and unstyled `<article>` blocks.

---

## Step 2: Plan the Plain HTML → Bootstrap 5 Conversion

Keep the semantic HTML structure intact (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`) and apply Bootstrap 5 foundations:

| Landing Page Section | Plain HTML Issue | Bootstrap 5 Solution (Zero Custom CSS & Zero jQuery!) |
|---|---|---|
| **Document & Reset** | Browser `8px` margin, Times serif, inconsistent headings | Bootstrap 5 CSS CDN (`Reboot` + `--bs-*` variables) + `<meta name="viewport">` |
| **Header & Nav** | Bullet list `<ul>` stacked awkwardly | `.navbar .navbar-expand-md` + `.container` + `data-bs-toggle="collapse"` mobile menu |
| **Announcement** | Plain `<p>` that cannot close | `.alert .alert-info .alert-dismissible` + `data-bs-dismiss="alert"` |
| **Hero Banner** | Full-edge unstyled text | `.bg-dark .text-light .py-5` outer band + inner `.container`, `.display-5`, `.btn`, `.rounded-pill` |
| **3 Track Cards** | Vertical unframed `<article>` blocks | `.d-flex .flex-column .flex-md-row .gap-4` + `.w-100 .p-4 .border .rounded-4` + `.mt-auto` CTAs |
| **Highlights Strip** | Plain stacked `<div>`s | `.bg-body-tertiary .py-5` + `.border-start .border-primary .border-4 .ps-3` |
| **CTA Box** | Plain text at bottom | `.p-4 .p-md-5 .text-bg-primary .rounded-4` + responsive `.d-flex .flex-column .flex-md-row` |
| **Sticky Footer** | Floats mid-screen if short content | `body` with `.d-flex .flex-column .min-vh-100` + `footer` with `.mt-auto` |

---

## Step 3: Create the Converted Bootstrap 5 Page (`index.html`)

Notice that **only** Bootstrap's CSS `<link>` and `bootstrap.bundle.min.js` `<script>` are included — **no jQuery `<script>` and no external `custom.css` file**!

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>BookNest Academy — Bootstrap 5 Landing Page</title>
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      rel="stylesheet"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous"
    />
  </head>
  <body class="d-flex flex-column min-vh-100">
    <!-- 1. Responsive Navbar (Collapse toggle runs on vanilla BS5 JS, zero jQuery) -->
    <header class="border-bottom bg-body-tertiary">
      <nav class="navbar navbar-expand-md container" aria-label="Main navigation">
        <a class="navbar-brand fw-bold" href="#">BookNest Academy</a>

        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#mainNav"
          aria-controls="mainNav"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="mainNav">
          <ul class="navbar-nav ms-auto mb-2 mb-md-0 gap-md-2">
            <li class="nav-item">
              <a class="nav-link active" aria-current="page" href="#hero">Home</a>
            </li>
            <li class="nav-item">
              <a class="nav-link" href="#tracks">Tracks</a>
            </li>
            <li class="nav-item">
              <a class="nav-link" href="#highlights">Highlights</a>
            </li>
            <li class="nav-item">
              <a class="btn btn-primary ms-md-2" href="#enroll">Enroll</a>
            </li>
          </ul>
        </div>
      </nav>
    </header>

    <main>
      <!-- 2. Dismissible Alert (Interactive via bootstrap.bundle.min.js without jQuery) -->
      <div class="alert alert-info alert-dismissible fade show rounded-0 border-0 border-bottom mb-0" role="alert">
        <div class="container d-flex justify-content-between align-items-center">
          <span><strong>New Cohort:</strong> Fall Full-Stack Engineering admissions are now open.</span>
          <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close announcement"></button>
        </div>
      </div>

      <!-- 3. Full-Bleed Hero Section with Centered .container -->
      <section id="hero" class="bg-dark text-light py-5">
        <div class="container py-md-4">
          <span class="badge text-bg-primary rounded-pill mb-3 px-3 py-2">
            Bootcamp &amp; Self-Paced Labs
          </span>
          <h1 class="display-5 fw-bold mb-3">Master Python, Databases, and Modern Web UI</h1>
          <p class="lead text-light opacity-75 mb-4 mw-100">
            Build real production projects step by step — from command-line systems and MongoDB schemas to responsive front-end interfaces.
          </p>
          <div class="d-flex flex-column flex-sm-row gap-3">
            <a href="#enroll" class="btn btn-primary btn-lg px-4">Start Learning</a>
            <a href="#tracks" class="btn btn-outline-light btn-lg px-4">Browse Tracks</a>
          </div>
        </div>
      </section>

      <!-- 4. Core Tracks (Mobile stacked, Medium+ side-by-side equal cards via Flexbox utilities) -->
      <section id="tracks" class="py-5">
        <div class="container">
          <div class="d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-end mb-4 gap-2">
            <div>
              <h2 class="fw-bold mb-1">Core Engineering Tracks</h2>
              <p class="text-body-secondary mb-0">Mobile-first cards built with Bootstrap containers, spacing, borders, and flex utilities.</p>
            </div>
            <span class="badge bg-primary-subtle text-primary-emphasis border border-primary-subtle rounded-pill d-none d-lg-inline-block px-3 py-2">
              Updated for Bootstrap 5.3
            </span>
          </div>

          <div class="d-flex flex-column flex-md-row gap-4">
            <article class="w-100 d-flex flex-column p-4 bg-white border rounded-4">
              <span class="badge text-bg-dark rounded-pill align-self-start mb-3">01 — Backend</span>
              <h3 class="h5 fw-bold mb-2">Python &amp; Testing</h3>
              <p class="text-body-secondary mb-4">
                Clean syntax, OOP architecture, unit testing with pytest, and async tasks.
              </p>
              <a href="#enroll" class="btn btn-outline-primary mt-auto align-self-start">Explore Track</a>
            </article>

            <article class="w-100 d-flex flex-column p-4 bg-white border border-primary border-2 rounded-4">
              <span class="badge text-bg-primary rounded-pill align-self-start mb-3">02 — Data</span>
              <h3 class="h5 fw-bold mb-2">SQL &amp; MongoDB</h3>
              <p class="text-body-secondary mb-4">
                Relational joins, document schema patterns, indexing strategies, aggregation pipelines, and multi-document ACID transactions.
              </p>
              <a href="#enroll" class="btn btn-primary mt-auto align-self-start">Explore Track</a>
            </article>

            <article class="w-100 d-flex flex-column p-4 bg-white border rounded-4">
              <span class="badge text-bg-success rounded-pill align-self-start mb-3">03 — Frontend</span>
              <h3 class="h5 fw-bold mb-2">HTML, CSS &amp; Bootstrap 5</h3>
              <p class="text-body-secondary mb-4">
                Semantic markup, Flexbox, CSS Grid, Reboot, and mobile-first utility design.
              </p>
              <a href="#enroll" class="btn btn-outline-primary mt-auto align-self-start">Explore Track</a>
            </article>
          </div>
        </div>
      </section>

      <!-- 5. Highlights Strip (Accent left border utilities) -->
      <section id="highlights" class="bg-body-tertiary border-top border-bottom py-5">
        <div class="container">
          <h2 class="fw-bold mb-4">Why Engineers Choose BookNest</h2>
          <div class="d-flex flex-column flex-md-row gap-4">
            <div class="w-100 border-start border-primary border-4 ps-3">
              <h3 class="h5 fw-semibold mb-1">Hands-On Labs</h3>
              <p class="text-body-secondary mb-0">Every module finishes with a practical project tested in Browser DevTools.</p>
            </div>
            <div class="w-100 border-start border-success border-4 ps-3">
              <h3 class="h5 fw-semibold mb-1">Zero Legacy Baggage</h3>
              <p class="text-body-secondary mb-0">Modern HTML5, Flexbox, Grid, and vanilla JS — no jQuery required.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- 6. Call-to-Action Banner -->
      <section id="enroll" class="py-5">
        <div class="container">
          <div class="p-4 p-md-5 text-bg-primary rounded-4 d-flex flex-column flex-lg-row align-items-start align-items-lg-center justify-content-between gap-4">
            <div>
              <h2 class="fw-bold mb-2">Ready to Begin?</h2>
              <p class="mb-0 opacity-75">
                Join our next cohort and receive full lab guides, code reviews, and capstone feedback.
              </p>
            </div>
            <a href="#hero" class="btn btn-light btn-lg fw-semibold px-4 flex-shrink-0">Request Syllabus</a>
          </div>
        </div>
      </section>
    </main>

    <!-- 7. Sticky Footer (.mt-auto inside .min-vh-100 flex body) -->
    <footer class="mt-auto py-4 bg-dark text-light border-top">
      <div class="container d-flex flex-column flex-sm-row justify-content-between align-items-center gap-2">
        <p class="mb-0 small">&copy; 2026 BookNest Academy. Built with Bootstrap 5.3.</p>
        <a href="#hero" class="link-light small text-decoration-none">Back to top &uarr;</a>
      </div>
    </footer>

    <!-- Bootstrap 5.3 Vanilla JS Bundle (Includes Popper, ZERO jQuery) -->
    <script
      src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
      integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
      crossorigin="anonymous"
    ></script>
  </body>
</html>
```

---

## Step 4: Verify in Browser DevTools (Zero jQuery & Responsive Sweep)

1. Serve `bootstrap-landing-lab/` locally:
   ```powershell
   cd bootstrap-landing-lab
   python -m http.server 8000
   ```
2. **Check Network & Zero jQuery (`F12` → Network & Console):**
   - Open `http://localhost:8000` and filter **Network** by JS/CSS: confirm only **`bootstrap.min.css`** and **`bootstrap.bundle.min.js`** load with status **`200 OK`** — zero `jquery` requests!
   - Run these checks in DevTools **Console**:
     ```javascript
     console.log("Standards Mode:", document.compatMode);             // "CSS1Compat"
     console.log("jQuery present:", typeof window.jQuery !== "undefined"); // false
     console.log("Bootstrap JS:", typeof window.bootstrap !== "undefined"); // true
     ```
3. **Test Interactive Vanilla JS Components:**
   - Click the announcement **`×` close button** (`data-bs-dismiss="alert"`) and confirm the banner smoothly dismisses.
   - Resize to **`360px`** in Device Toolbar (`Ctrl + Shift + M`), click the **hamburger navbar toggler** (`data-bs-toggle="collapse"`), and verify the menu opens and closes cleanly without jQuery.
4. **Test Responsive Breakpoints (`360px` → `768px` → `1200px`):**
   - **`360px` (`xs`):** Hero buttons stack vertically (`flex-column`), 3 track cards stack in 1 column, and the `"Updated for Bootstrap 5.3"` badge hides (`.d-none .d-lg-inline-block`).
   - **`768px` (`md`):** `.container` locks to `720px`, navbar expands horizontally (`.navbar-expand-md`), hero buttons sit side by side (`flex-sm-row`), and all 3 track cards align in one row with `.mt-auto` buttons pinned evenly along the bottom!
   - **`1200px` (`xl`):** `.container` expands to `1140px`, the `lg+` badge becomes visible, and the CTA banner aligns horizontally (`.flex-lg-row`).

---

## Lab Questions to Answer
1. Which two interactive features on `index.html` rely on `bootstrap.bundle.min.js`, and how did you prove they work without loading jQuery?
2. Why did we wrap the hero's `.container` *inside* `<section class="bg-dark ...">` rather than putting `bg-dark` directly on `.container`?
3. What happened to the three track cards and their `"Explore Track"` buttons as you widened the viewport from `360px` to `768px`?
4. Why is `w-lg-75` not available in default precompiled `bootstrap.min.css`, whereas `d-lg-inline-block` and `p-md-5` are? *(Hint: check Bootstrap's default responsive utility flags!)*

## Quick revision
- Converting plain HTML to **Bootstrap 5** keeps semantic tags intact while layering **Reboot**, **`.container`**, **mobile-first breakpoints**, and **utility classes** (`spacing`, `display`, `colors`, `sizing`, `borders`).
- Load **`bootstrap.bundle.min.js`** with **`data-bs-*`** attributes for interactive collapse menus, alerts, and dropdowns — **no jQuery needed**.
- Verify **`document.compatMode === "CSS1Compat"`**, **`typeof window.jQuery === "undefined"`**, and responsive sweeps across **`360px`**, **`768px`**, and **`1200px`**.
