# 60. Lab — Build a Responsive Course Dashboard and Test Narrow, Medium, and Wide Viewports

## Learning objectives
- Build a complete **BookNest Course Dashboard** combining **CSS Grid (`grid-template-areas`, `auto-fit`, `minmax`)**, **Flexbox**, **custom tokens**, **`clamp()`**, **mobile-first media queries**, and **`@container` queries**.
- Test and verify layout behavior across **narrow (`360px`)**, **medium (`768px`)**, and **wide (`1280px`)** viewports.

---

## Step 1: Create `dashboard-lab/index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BookNest Student Dashboard</title>
  <link rel="stylesheet" href="dashboard.css" />
</head>
<body>
  <div class="dashboard-shell">
    <header class="dash-header">
      <a href="#" class="brand">BookNest Dashboard</a>
      <nav aria-label="User actions" class="header-actions">
        <a href="#courses">Courses</a>
        <a href="#schedule">Schedule</a>
        <span class="avatar" aria-label="Student Siva">SK</span>
      </nav>
    </header>

    <aside class="dash-sidebar" aria-label="Track navigation">
      <h2>Learning Paths</h2>
      <ul class="sidebar-nav">
        <li><a href="#" aria-current="page">Overview</a></li>
        <li><a href="#courses">Active Modules</a></li>
        <li><a href="#schedule">Upcoming Labs</a></li>
      </ul>

      <div class="card-slot">
        <article class="promo-card">
          <div class="promo-badge">Tip</div>
          <div class="promo-body">
            <h3>Capstone Review</h3>
            <p>Refactor BookStore into layered packages before Friday.</p>
          </div>
        </article>
      </div>
    </aside>

    <main class="dash-main" id="courses">
      <h1>Welcome back, Siva</h1>

      <!-- 1. KPI Summary Strip -->
      <section class="kpi-grid" aria-label="Progress metrics">
        <div class="kpi-card">
          <span class="kpi-label">Completed Modules</span>
          <strong class="kpi-value">46 / 60</strong>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Active Streak</span>
          <strong class="kpi-value">14 Days</strong>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">MongoDB Labs</span>
          <strong class="kpi-value">92%</strong>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">Capstone Status</span>
          <strong class="kpi-value">Ready</strong>
        </div>
      </section>

      <!-- 2. Container-Responsive Featured Card -->
      <section class="card-slot" aria-label="Featured course">
        <article class="promo-card">
          <div class="promo-badge">Featured</div>
          <div class="promo-body">
            <h3>CSS Grid &amp; Responsive Design</h3>
            <p>Notice how this same card switches horizontally in wide main content, while staying vertical inside the narrow sidebar!</p>
          </div>
        </article>
      </section>

      <!-- 3. Scroll-Safe Timetable -->
      <section class="table-panel" id="schedule">
        <h2>Module Schedule</h2>
        <div class="table-scroll">
          <table>
            <caption>Active Engineering Modules</caption>
            <thead>
              <tr>
                <th scope="col">Module</th>
                <th scope="col">Track</th>
                <th scope="col">Status</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">Python &amp; DSA</th>
                <td>Core &amp; Trees</td>
                <td>Completed</td>
              </tr>
              <tr>
                <th scope="row">MongoDB</th>
                <td>Indexing &amp; Aggregation</td>
                <td>Completed</td>
              </tr>
              <tr>
                <th scope="row">Web &amp; CSS</th>
                <td>Grid &amp; Responsive UI</td>
                <td>In Progress</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </main>

    <footer class="dash-footer">
      <p>&copy; 2026 BookNest Academy</p>
    </footer>
  </div>
</body>
</html>
```

---

## Step 2: Create `dashboard-lab/dashboard.css`

```css
:root {
  --bg: #f1f5f9;
  --surface: #ffffff;
  --border: #cbd5e1;
  --text: #0f172a;
  --muted: #475569;
  --brand: #1d4ed8;
  --brand-soft: #dbeafe;
  --radius: 12px;
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: system-ui, -apple-system, sans-serif;
  line-height: 1.5;
  color: var(--text);
  background-color: var(--bg);
}

/* 1. Mobile-First Outer Grid Shell */
.dashboard-shell {
  min-height: 100dvh;
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  grid-template-areas:
    "header"
    "main"
    "sidebar"
    "footer";
  gap: 1rem;
  padding: 1rem;
  max-width: 1360px;
  margin-inline: auto;
}

.dash-header  { grid-area: header; }
.dash-sidebar { grid-area: sidebar; }
.dash-main    { grid-area: main; min-width: 0; }
.dash-footer  { grid-area: footer; }

/* 2. Header using Flexbox inside Grid Area */
.dash-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  background-color: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem 1.25rem;
}

.brand {
  font-weight: 700;
  font-size: 1.15rem;
  color: var(--text);
  text-decoration: none;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.header-actions a {
  text-decoration: none;
  color: var(--muted);
  font-weight: 500;
}

.avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background-color: var(--brand);
  color: #ffffff;
  font-weight: 700;
  font-size: 0.85rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

/* 3. Fluid Heading with clamp() */
h1 {
  margin-top: 0;
  font-size: clamp(1.5rem, 1.1rem + 2vw, 2.25rem);
  line-height: 1.2;
}

/* 4. Sidebar & Panels */
.dash-sidebar,
.table-panel {
  background-color: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem;
}

.sidebar-nav {
  list-style: none;
  padding: 0;
  margin: 0 0 1.25rem;
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.sidebar-nav a {
  display: block;
  padding: 0.5rem 0.75rem;
  border-radius: 8px;
  text-decoration: none;
  color: var(--muted);
}

.sidebar-nav a[aria-current="page"] {
  background-color: var(--brand-soft);
  color: var(--brand);
  font-weight: 600;
}

/* 5. Auto-fit Responsive KPI Grid */
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(170px, 100%), 1fr));
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.kpi-card {
  background-color: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1rem 1.25rem;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.kpi-label {
  font-size: 0.85rem;
  color: var(--muted);
}

.kpi-value {
  font-size: 1.5rem;
  color: var(--brand);
}

/* 6. Container Query Component! */
.card-slot {
  container-type: inline-size;
  margin-bottom: 1.25rem;
}

.promo-card {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  background-color: var(--surface);
  border: 1px solid var(--border);
  border-left: 5px solid var(--brand);
  border-radius: var(--radius);
  padding: 1rem 1.25rem;
}

.promo-badge {
  width: fit-content;
  background-color: var(--brand-soft);
  color: var(--brand);
  font-weight: 700;
  font-size: 0.8rem;
  padding: 0.25rem 0.65rem;
  border-radius: 9999px;
  flex-shrink: 0;
}

.promo-body h3,
.promo-body p {
  margin: 0;
}

@container (min-width: 480px) {
  .promo-card {
    flex-direction: row;
    align-items: center;
  }
}

/* 7. Scrollable Table Wrapper for Mobile */
.table-scroll {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

caption {
  text-align: left;
  font-weight: 600;
  margin-bottom: 0.5rem;
}

th, td {
  border: 1px solid var(--border);
  padding: 0.6rem 0.85rem;
  text-align: left;
}

thead th {
  background-color: #1e293b;
  color: #ffffff;
}

.dash-footer {
  text-align: center;
  color: var(--muted);
  font-size: 0.875rem;
  padding-block: 0.5rem;
}

a:focus-visible {
  outline: 3px solid #d97706;
  outline-offset: 2px;
}

/* 8. Medium / Desktop Grid Shell Breakpoint */
@media (min-width: 768px) {
  .dashboard-shell {
    grid-template-columns: 260px minmax(0, 1fr);
    grid-template-rows: auto 1fr auto;
    grid-template-areas:
      "header  header"
      "sidebar main"
      "footer  footer";
    gap: 1.5rem;
    padding: 1.5rem;
  }
}
```

---

## Step 3: Cross-Viewport Testing Checklist

Serve `dashboard-lab/` with `python -m http.server 8000` and open DevTools Device Toolbar (`Ctrl + Shift + M`):

1. **Narrow Viewport (`360px` phone):**
   - Entire dashboard stacks into **1 clean column** (`header` → `main` → `sidebar` → `footer`).
   - `.kpi-grid` shows 1 or 2 clean cards with zero horizontal page scrollbars.
   - `.promo-card` stays vertical (`flex-direction: column`).
2. **Medium Viewport (`768px` tablet):**
   - `@media (min-width: 768px)` activates the `260px` sidebar + main area shell!
   - KPI cards arrange automatically as **2 columns** (`auto-fit` + `minmax`).
   - Main `.promo-card` (`~450px` wide) stays vertical until its slot reaches `480px`, then switches horizontally!
3. **Wide Viewport (`1280px` desktop):**
   - All **4 KPI cards** align in one single row!
   - Notice the **exact same `.promo-card` class** renders **horizontally** inside `.dash-main` (`> 480px`) and **vertically** inside `.dash-sidebar` (`260px`) simultaneously thanks to `@container`!

## Quick revision
- Combine **CSS Grid (`grid-template-areas`, `auto-fit` + `minmax`)**, **Flexbox**, **`clamp()`**, **`@media (min-width)`**, and **`@container (min-width)`** for truly resilient UIs.
- Always test narrow (`360px`), medium (`768px`), and wide (`1280px`) viewports plus keyboard `Tab` navigation before shipping.
