# 72. Lab — Build a Responsive Course Catalog with Navigation, Cards, and a Multi-Column Layout

## Learning objectives
- Build a complete **BookNest Responsive Course Catalog** (`catalog-lab/`) using Bootstrap 5.3's **12-column grid**, **`row-cols-*`**, **gutters**, **offsets/ordering**, **responsive images (`.img-fluid`)**, **`.table-responsive`**, **typography**, and **Flex utilities**.
- Compose a multi-column **sidebar + catalog grid** alongside a responsive **navbar** and equal-height **course cards** without writing custom CSS or loading jQuery.
- Verify responsive transitions across **extra small (`360px`)**, **medium (`768px`)**, **large (`992px`)**, and **extra large (`1200px`)** viewports in Browser DevTools.

---

## Project Folder Structure
Create a folder named `catalog-lab/` with one offline-safe preview SVG and the HTML catalog page:

```text
catalog-lab/
├── assets/
│   └── track-cover.svg     # Local SVG graphic to verify .img-fluid scaling
└── index.html              # Responsive Course Catalog built with Bootstrap 5.3
```

---

## Step 1: Create `catalog-lab/assets/track-cover.svg`

Create a lightweight vector image so `.img-fluid` scales cleanly without broken external URLs:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 420" role="img" aria-label="BookNest Engineering Preview">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f172a" />
      <stop offset="100%" stop-color="#1d4ed8" />
    </linearGradient>
  </defs>
  <rect width="800" height="420" rx="20" fill="url(#bg)" />
  <rect x="56" y="64" width="688" height="292" rx="14" fill="#ffffff" fill-opacity="0.12" stroke="#93c5fd" stroke-width="2" />
  <text x="92" y="160" fill="#ffffff" font-family="system-ui, sans-serif" font-size="38" font-weight="700">BookNest Full-Stack Tracks</text>
  <text x="92" y="216" fill="#dbeafe" font-family="system-ui, sans-serif" font-size="24">Python • SQL &amp; MongoDB • Bootstrap 5 Grid</text>
  <rect x="92" y="258" width="180" height="44" rx="22" fill="#38bdf8" />
  <text x="128" y="287" fill="#0f172a" font-family="system-ui, sans-serif" font-size="20" font-weight="700">60+ Labs</text>
</svg>
```

---

## Step 2: Create `catalog-lab/index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>BookNest Course Catalog — Responsive Grid Lab</title>
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      rel="stylesheet"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous"
    />
  </head>
  <body class="d-flex flex-column min-vh-100 bg-body-tertiary">
    <!-- 1. Responsive Navigation Bar -->
    <header class="sticky-top bg-white border-bottom">
      <nav class="navbar navbar-expand-lg container" aria-label="Main navigation">
        <a class="navbar-brand fw-bold" href="#">BookNest Catalog</a>

        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#catalogNav"
          aria-controls="catalogNav"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="catalogNav">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0">
            <li class="nav-item"><a class="nav-link active" aria-current="page" href="#">All Courses</a></li>
            <li class="nav-item"><a class="nav-link" href="#tracks">Tracks</a></li>
            <li class="nav-item"><a class="nav-link" href="#comparison">Track Comparison</a></li>
          </ul>
          <form class="d-flex gap-2" role="search">
            <input class="form-control form-control-sm" type="search" placeholder="Search catalog..." aria-label="Search catalog" />
            <button class="btn btn-primary btn-sm flex-shrink-0" type="submit">Find</button>
          </form>
        </div>
      </nav>
    </header>

    <main class="flex-grow-1">
      <!-- 2. Hero Spotlight (2-Column Grid + Display Typography + .img-fluid) -->
      <section class="bg-white border-bottom py-5">
        <div class="container">
          <div class="row align-items-center g-4">
            <div class="col-12 col-lg-7">
              <span class="badge text-bg-primary rounded-pill mb-2">2026 Curriculum</span>
              <h1 class="display-5 fw-bold mb-3">Engineering Course Catalog</h1>
              <p class="lead text-body-secondary mb-4">
                Explore structured hands-on tracks spanning Python systems, relational &amp; NoSQL databases, REST APIs, and responsive UI design.
              </p>
              <div class="d-flex flex-wrap gap-2">
                <a href="#tracks" class="btn btn-primary btn-lg">Browse 6 Tracks</a>
                <a href="#comparison" class="btn btn-outline-secondary btn-lg">Compare Tracks</a>
              </div>
            </div>
            <div class="col-12 col-lg-5">
              <img
                src="assets/track-cover.svg"
                class="img-fluid rounded-4 border shadow-sm mx-auto d-block"
                width="800"
                height="420"
                alt="BookNest Full-Stack Tracks overview banner"
              />
            </div>
          </div>
        </div>
      </section>

      <!-- 3. Multi-Column Sidebar + Course Cards Grid -->
      <section id="tracks" class="py-5">
        <div class="container">
          <!-- Flex Header Row -->
          <div class="d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-end gap-2 mb-4">
            <div>
              <h2 class="h3 fw-bold mb-1">Available Tracks</h2>
              <p class="text-body-secondary mb-0">6 modules arranged with <code>.row-cols-*</code> inside a 9-column main area + 3-column sidebar.</p>
            </div>
            <span class="badge bg-secondary-subtle text-secondary-emphasis border rounded-pill">Showing 6 of 6 tracks</span>
          </div>

          <div class="row g-4">
            <!-- Main Catalog Grid (First in DOM for Tab order, right side on lg+ via order-lg-2) -->
            <div class="col-12 col-lg-9 order-1 order-lg-2">
              <div class="row row-cols-1 row-cols-md-2 row-cols-xl-3 g-4">
                <!-- Card 1 -->
                <div class="col">
                  <article class="card h-100 shadow-sm">
                    <img src="assets/track-cover.svg" class="card-img-top img-fluid" width="800" height="420" alt="Python track banner" />
                    <div class="card-body d-flex flex-column p-4">
                      <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="badge text-bg-primary rounded-pill">Backend</span>
                        <span class="small text-body-secondary">11 Modules</span>
                      </div>
                      <h3 class="h5 card-title fw-bold">Python &amp; Testing</h3>
                      <p class="card-text text-body-secondary mb-4">
                        Core syntax, OOP, pytest suites, and async tasks.
                      </p>
                      <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
                        <span class="small fw-semibold">Beginner</span>
                        <a href="#comparison" class="btn btn-outline-primary btn-sm">Details</a>
                      </div>
                    </div>
                  </article>
                </div>

                <!-- Card 2 (Longer description to test .h-100 & .mt-auto alignment!) -->
                <div class="col">
                  <article class="card h-100 shadow-sm">
                    <img src="assets/track-cover.svg" class="card-img-top img-fluid" width="800" height="420" alt="MongoDB track banner" />
                    <div class="card-body d-flex flex-column p-4">
                      <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="badge text-bg-success rounded-pill">Databases</span>
                        <span class="small text-body-secondary">46 Guides</span>
                      </div>
                      <h3 class="h5 card-title fw-bold">MongoDB Architecture</h3>
                      <p class="card-text text-body-secondary mb-4">
                        Schema modeling patterns, ESR compound indexes, aggregation pipelines, ACID multi-document transactions, and schema evolution.
                      </p>
                      <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
                        <span class="small fw-semibold">Intermediate</span>
                        <a href="#comparison" class="btn btn-outline-primary btn-sm">Details</a>
                      </div>
                    </div>
                  </article>
                </div>

                <!-- Card 3 -->
                <div class="col">
                  <article class="card h-100 shadow-sm">
                    <img src="assets/track-cover.svg" class="card-img-top img-fluid" width="800" height="420" alt="REST APIs track banner" />
                    <div class="card-body d-flex flex-column p-4">
                      <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="badge text-bg-dark rounded-pill">Web APIs</span>
                        <span class="small text-body-secondary">30 Guides</span>
                      </div>
                      <h3 class="h5 card-title fw-bold">HTTP, TLS &amp; REST APIs</h3>
                      <p class="card-text text-body-secondary mb-4">
                        Protocol anatomy, CORS, bearer authentication, and CRUD API testing.
                      </p>
                      <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
                        <span class="small fw-semibold">Intermediate</span>
                        <a href="#comparison" class="btn btn-outline-primary btn-sm">Details</a>
                      </div>
                    </div>
                  </article>
                </div>

                <!-- Card 4 -->
                <div class="col">
                  <article class="card h-100 shadow-sm">
                    <img src="assets/track-cover.svg" class="card-img-top img-fluid" width="800" height="420" alt="HTML and CSS track banner" />
                    <div class="card-body d-flex flex-column p-4">
                      <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="badge text-bg-info rounded-pill">Frontend</span>
                        <span class="small text-body-secondary">24 Guides</span>
                      </div>
                      <h3 class="h5 card-title fw-bold">HTML5 &amp; CSS Systems</h3>
                      <p class="card-text text-body-secondary mb-4">
                        Semantic markup, cascade layers, Flexbox, and CSS Grid layouts.
                      </p>
                      <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
                        <span class="small fw-semibold">Beginner</span>
                        <a href="#comparison" class="btn btn-outline-primary btn-sm">Details</a>
                      </div>
                    </div>
                  </article>
                </div>

                <!-- Card 5 -->
                <div class="col">
                  <article class="card h-100 shadow-sm">
                    <img src="assets/track-cover.svg" class="card-img-top img-fluid" width="800" height="420" alt="Bootstrap 5 track banner" />
                    <div class="card-body d-flex flex-column p-4">
                      <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="badge text-bg-primary rounded-pill">Frontend</span>
                        <span class="small text-body-secondary">18 Guides</span>
                      </div>
                      <h3 class="h5 card-title fw-bold">Bootstrap 5 UI</h3>
                      <p class="card-text text-body-secondary mb-4">
                        12-column grid, gutters, utility API, and accessible vanilla JS plugins.
                      </p>
                      <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
                        <span class="small fw-semibold">Beginner</span>
                        <a href="#comparison" class="btn btn-outline-primary btn-sm">Details</a>
                      </div>
                    </div>
                  </article>
                </div>

                <!-- Card 6 -->
                <div class="col">
                  <article class="card h-100 shadow-sm">
                    <img src="assets/track-cover.svg" class="card-img-top img-fluid" width="800" height="420" alt="DSA track banner" />
                    <div class="card-body d-flex flex-column p-4">
                      <div class="d-flex justify-content-between align-items-center mb-2">
                        <span class="badge text-bg-warning rounded-pill">Core CS</span>
                        <span class="small text-body-secondary">32 Guides</span>
                      </div>
                      <h3 class="h5 card-title fw-bold">DSA &amp; Graph Algorithms</h3>
                      <p class="card-text text-body-secondary mb-4">
                        Complexity analysis, trees, heaps, shortest paths, and union-find.
                      </p>
                      <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
                        <span class="small fw-semibold">Advanced</span>
                        <a href="#comparison" class="btn btn-outline-primary btn-sm">Details</a>
                      </div>
                    </div>
                  </article>
                </div>
              </div>
            </div>

            <!-- Filter Sidebar (Left side visually on lg+ via order-lg-1) -->
            <aside class="col-12 col-lg-3 order-2 order-lg-1" aria-label="Catalog filters">
              <div class="card shadow-sm">
                <div class="card-header bg-white fw-bold">Filter by Track</div>
                <div class="list-group list-group-flush">
                  <a href="#tracks" class="list-group-item list-group-item-action active d-flex justify-content-between align-items-center" aria-current="true">
                    <span>All Tracks</span>
                    <span class="badge text-bg-light rounded-pill">6</span>
                  </a>
                  <a href="#tracks" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
                    <span>Backend &amp; APIs</span>
                    <span class="badge text-bg-secondary rounded-pill">2</span>
                  </a>
                  <a href="#tracks" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
                    <span>Databases &amp; DSA</span>
                    <span class="badge text-bg-secondary rounded-pill">2</span>
                  </a>
                  <a href="#tracks" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
                    <span>Frontend UI</span>
                    <span class="badge text-bg-secondary rounded-pill">2</span>
                  </a>
                </div>
                <div class="card-body border-top">
                  <h3 class="h6 fw-bold">Study Tip</h3>
                  <p class="small text-body-secondary mb-0">
                    Start with Python &amp; SQL before taking MongoDB Architecture and Bootstrap 5.
                  </p>
                </div>
              </div>
            </aside>
          </div>
        </div>
      </section>

      <!-- 4. Scroll-Safe Responsive Comparison Table -->
      <section id="comparison" class="bg-white border-top py-5">
        <div class="container">
          <div class="row justify-content-center">
            <div class="col-12 col-xl-10">
              <h2 class="h3 fw-bold mb-2">Track Comparison Matrix</h2>
              <p class="text-body-secondary mb-4">
                Wrapped in <code>.table-responsive</code> so narrow screens scroll cleanly inside the table box without overflowing the page.
              </p>

              <div class="table-responsive border rounded-3">
                <table class="table table-striped table-hover align-middle mb-0">
                  <thead class="table-dark">
                    <tr>
                      <th scope="col">Track</th>
                      <th scope="col">Focus Area</th>
                      <th scope="col" class="d-none d-md-table-cell">Prerequisites</th>
                      <th scope="col">Difficulty</th>
                      <th scope="col">Capstone</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr>
                      <th scope="row">Python &amp; Testing</th>
                      <td>Backend Core</td>
                      <td class="d-none d-md-table-cell">None</td>
                      <td><span class="badge text-bg-success">Beginner</span></td>
                      <td>BookStore CLI</td>
                    </tr>
                    <tr>
                      <th scope="row">MongoDB Architecture</th>
                      <td>NoSQL &amp; Aggregation</td>
                      <td class="d-none d-md-table-cell">Python &amp; SQL</td>
                      <td><span class="badge text-bg-primary">Intermediate</span></td>
                      <td>E-Commerce Schema</td>
                    </tr>
                    <tr>
                      <th scope="row">Bootstrap 5 UI</th>
                      <td>Grid &amp; Components</td>
                      <td class="d-none d-md-table-cell">HTML5 &amp; CSS Grid</td>
                      <td><span class="badge text-bg-success">Beginner</span></td>
                      <td>Course Catalog</td>
                    </tr>
                    <tr>
                      <th scope="row">DSA &amp; Graphs</th>
                      <td>Algorithms</td>
                      <td class="d-none d-md-table-cell">Python Data Structures</td>
                      <td><span class="badge text-bg-warning">Advanced</span></td>
                      <td>Route Solver</td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- 5. Multi-Column Footer -->
    <footer class="bg-dark text-light py-5 mt-auto">
      <div class="container">
        <div class="row g-4">
          <div class="col-12 col-md-6">
            <h2 class="h5 fw-bold mb-2">BookNest Academy</h2>
            <p class="small text-light opacity-75 mb-0">
              Practical full-stack engineering guides built with modern standards and zero legacy clutter.
            </p>
          </div>
          <div class="col-6 col-md-3">
            <h3 class="h6 fw-semibold mb-2">Tracks</h3>
            <ul class="list-unstyled small mb-0">
              <li class="mb-1"><a href="#tracks" class="link-light text-decoration-none opacity-75">Python &amp; DSA</a></li>
              <li class="mb-1"><a href="#tracks" class="link-light text-decoration-none opacity-75">MongoDB &amp; SQL</a></li>
              <li><a href="#tracks" class="link-light text-decoration-none opacity-75">HTML, CSS &amp; Bootstrap</a></li>
            </ul>
          </div>
          <div class="col-6 col-md-3">
            <h3 class="h6 fw-semibold mb-2">Resources</h3>
            <ul class="list-unstyled small mb-0">
              <li class="mb-1"><a href="#comparison" class="link-light text-decoration-none opacity-75">Track Matrix</a></li>
              <li><a href="#" class="link-light text-decoration-none opacity-75">Back to top &uarr;</a></li>
            </ul>
          </div>
        </div>
      </div>
    </footer>

    <!-- Bootstrap 5.3 JS Bundle (For Navbar Collapse, zero jQuery) -->
    <script
      src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
      integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
      crossorigin="anonymous"
    ></script>
  </body>
</html>
```

---

## Step 3: Multi-Viewport Verification Checklist

Serve `catalog-lab/` with `python -m http.server 8000` and inspect in DevTools Device Toolbar (`Ctrl + Shift + M`):

1. **Extra Small (`360px` phone):**
   - Navbar collapses behind `.navbar-toggler`; hero image stacks cleanly below hero text with `.img-fluid` (`0px` overflow!).
   - Course cards stack **1 per row** (`.row-cols-1`), filter sidebar stacks below cards (`order-2`), and the `"Prerequisites"` table column hides cleanly via `.d-none .d-md-table-cell`.
2. **Medium (`768px` tablet):**
   - Course cards switch to **2 columns** (`.row-cols-md-2`); notice **Card 2** (longer MongoDB text) and **Card 1** share the **exact same card height** (`.h-100`) and their `"Details"` footers align horizontally (`.mt-auto`)!
   - The `"Prerequisites"` column reappears automatically as a `table-cell`.
3. **Large (`992px`) & Extra Large (`1200px` desktop):**
   - Navbar expands horizontally (`.navbar-expand-lg`).
   - Filter sidebar moves to the **left 3 columns** (`.col-lg-3 .order-lg-1`) while the main grid occupies the **right 9 columns** (`.col-lg-9 .order-lg-2`).
   - At `1200px` (`xl`), the nested `.row-cols-xl-3` displays **3 course cards per row** inside the 9-column main area, and the comparison matrix centers cleanly using `.col-xl-10` inside `.justify-content-center`.
4. **Horizontal Overflow Audit:**
   - Run `document.documentElement.scrollWidth <= window.innerWidth` in DevTools Console at `360px`, `768px`, and `1200px` — must return **`true`** at every width!

---

## Lab Questions to Answer
1. Why did we wrap the 6-card `.row-cols-*` grid inside `<div class="col-12 col-lg-9">` rather than placing `.row-cols-*` directly inside `.row`?
2. Which two classes kept Card 1 and Card 2 equal height and kept their bottom `"Details"` buttons aligned horizontally on `md+` screens?
3. Why does the comparison table use `<th class="d-none d-md-table-cell">` instead of `d-none d-md-block`?
4. What visual change happened to the sidebar and main catalog column when crossing from `991px` to `992px`?

## Quick revision
- Combine **`.container` → `.row` → `.col-*`** with **nested `.row-cols-*`** to build multi-column sidebar + card grids cleanly.
- Use **`.h-100` + `.d-flex .flex-column` + `.mt-auto`** inside cards, **`.img-fluid`** on images, and **`.table-responsive`** around data tables.
- Test across **`360px`**, **`768px`**, **`992px`**, and **`1200px`** verifying zero horizontal page scroll (`scrollWidth <= innerWidth`).
