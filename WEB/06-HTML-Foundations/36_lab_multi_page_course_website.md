# 36. Lab — Build and Validate a Multi-Page Course Website with Linked Navigation

## Learning objectives
- Combine everything from Modules 31–35 into a valid, semantic, **multi-page HTML5 course website**.
- Wire relative navigation links across folders (`courses/`, root `index.html`, `contact.html`) and fragment identifiers (`#...`).
- Serve locally and pass **W3C HTML Validation** with zero structural or accessibility errors.

---

## Project Folder Structure
Create a folder named `course-site/` with this layout:

```text
course-site/
├── index.html
├── contact.html
└── courses/
    ├── python.html
    └── mongodb.html
```

---

## Step 1: Create `index.html` (Home Page)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BookNest Academy — Full-Stack Engineering</title>
  <meta name="description" content="Hands-on engineering courses in Python, MongoDB, and Web APIs." />
</head>
<body>
  <a href="#main-content">Skip to main content</a>

  <header>
    <h1>BookNest Academy</h1>
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="index.html" aria-current="page">Home</a></li>
        <li><a href="courses/python.html">Python Track</a></li>
        <li><a href="courses/mongodb.html">MongoDB Track</a></li>
        <li><a href="contact.html">Contact &amp; Schedule</a></li>
      </ul>
    </nav>
  </header>

  <main id="main-content">
    <section id="overview">
      <h2>Program Overview</h2>
      <p>Welcome to <strong>BookNest Academy</strong>. Build real production skills using Python, databases, and modern web standards.</p>
      <blockquote cite="https://www.w3.org/">
        <p>Semantic HTML creates a strong foundation for accessibility, search indexing, and clean styling.</p>
      </blockquote>
    </section>

    <section id="tracks">
      <h2>Available Tracks</h2>
      <dl>
        <dt><a href="courses/python.html">Python &amp; Data Structures</a></dt>
        <dd>Core Python, OOP, testing, concurrency, and algorithmic problem solving.</dd>

        <dt><a href="courses/mongodb.html">MongoDB &amp; Document Modeling</a></dt>
        <dd>CRUD, schema design patterns, indexing, aggregation pipelines, and ACID transactions.</dd>
      </dl>
    </section>
  </main>

  <footer>
    <p><small>&copy; 2026 BookNest Academy. Jump to <a href="#overview">Top Overview</a>.</small></p>
  </footer>
</body>
</html>
```

---

## Step 2: Create `courses/python.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Python Track — BookNest Academy</title>
  <meta name="description" content="Module sequence and prerequisites for the Python Engineering Track." />
</head>
<body>
  <a href="#main-content">Skip to main content</a>

  <header>
    <h1>Python Engineering Track</h1>
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="../index.html">Home</a></li>
        <li><a href="python.html" aria-current="page">Python Track</a></li>
        <li><a href="mongodb.html">MongoDB Track</a></li>
        <li><a href="../contact.html">Contact &amp; Schedule</a></li>
      </ul>
    </nav>
  </header>

  <main id="main-content">
    <section id="learning-path">
      <h2>Step-by-Step Learning Sequence</h2>
      <ol>
        <li>Getting Started &amp; Syntax</li>
        <li>Data Structures &amp; Functions
          <ul>
            <li>Lists, Tuples, Sets, and Dictionaries</li>
            <li>Comprehensions, Lambda, and Decorators</li>
          </ul>
        </li>
        <li>Object-Oriented Design &amp; Unit Testing (<code>pytest</code>)</li>
      </ol>
    </section>

    <section id="capstone-note">
      <h2>Capstone Project</h2>
      <p>Every student builds the <b>BookNest CLI Store</b>. Review the <a href="../contact.html#schedule">live mentoring schedule</a> for review timings.</p>
    </section>
  </main>

  <footer>
    <p><small><a href="../index.html">Return to Home</a></small></p>
  </footer>
</body>
</html>
```

---

## Step 3: Create `courses/mongodb.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MongoDB Track — BookNest Academy</title>
  <meta name="description" content="Learn MongoDB document modeling, indexing, and aggregation pipelines." />
</head>
<body>
  <a href="#main-content">Skip to main content</a>

  <header>
    <h1>MongoDB &amp; Schema Design Track</h1>
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="../index.html">Home</a></li>
        <li><a href="python.html">Python Track</a></li>
        <li><a href="mongodb.html" aria-current="page">MongoDB Track</a></li>
        <li><a href="../contact.html">Contact &amp; Schedule</a></li>
      </ul>
    </nav>
  </header>

  <main id="main-content">
    <section id="topics">
      <h2>Core Topics</h2>
      <p>Remember the modeling principle: <q>Data that is accessed together should be stored together</q>. Watch out for reserved symbols like <code>&lt;</code> and <code>&amp;</code> in JSON docs.</p>
      <ul>
        <li>CRUD &amp; Array Operators (<code>$push</code>, <code>$elemMatch</code>)</li>
        <li>Schema Patterns &amp; Indexing (<strong>ESR Rule</strong>)</li>
        <li>Aggregation Pipelines &amp; Multi-Document Transactions</li>
      </ul>
    </section>
  </main>

  <footer>
    <p><small>Check <a href="https://www.mongodb.com/docs/" target="_blank" rel="noopener noreferrer">Official MongoDB Docs</a> (external site).</small></p>
  </footer>
</body>
</html>
```

---

## Step 4: Create `contact.html` (With Accessible Data Table)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Contact &amp; Schedule — BookNest Academy</title>
  <meta name="description" content="Contact admissions and inspect the weekly live session timetable." />
</head>
<body>
  <a href="#main-content">Skip to main content</a>

  <header>
    <h1>Contact &amp; Live Schedule</h1>
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="courses/python.html">Python Track</a></li>
        <li><a href="courses/mongodb.html">MongoDB Track</a></li>
        <li><a href="contact.html" aria-current="page">Contact &amp; Schedule</a></li>
      </ul>
    </nav>
  </header>

  <main id="main-content">
    <section id="schedule">
      <h2>Weekly Timetable</h2>
      <table>
        <caption>BookNest Academy — Live Mentor Hours</caption>
        <thead>
          <tr>
            <th scope="col">Day</th>
            <th scope="col">Track</th>
            <th scope="col">Time (IST)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Monday</th>
            <td>Python &amp; Testing</td>
            <td>10:00 AM – 01:00 PM</td>
          </tr>
          <tr>
            <th scope="row">Wednesday</th>
            <td>MongoDB Schema &amp; Pipelines</td>
            <td>02:00 PM – 05:00 PM</td>
          </tr>
          <tr>
            <th scope="row">Friday</th>
            <td>Capstone Code Reviews</td>
            <td>03:00 PM – 05:00 PM</td>
          </tr>
        </tbody>
      </table>
    </section>

    <section id="reach-us">
      <h2>Reach Admissions</h2>
      <p>
        BookNest Campus<br />
        42 Anna Salai<br />
        Chennai 600002
      </p>
      <p>Email: <a href="mailto:admissions@booknest.com">admissions@booknest.com</a></p>
    </section>
  </main>
</body>
</html>
```

---

## Step 5: Run Locally and Validate Every Page

1. **Serve locally:**
   ```powershell
   cd course-site
   python -m http.server 8000
   ```
2. **Test navigation & fragments in Browser + DevTools (`F12` → Network):**
   - Open `http://localhost:8000` and click every menu link (`Home`, `Python Track`, `MongoDB Track`, `Contact & Schedule`).
   - Confirm zero `404` requests in Network (especially when jumping back from `courses/python.html` via `../index.html` and `../contact.html#schedule`!).
   - Press **`Tab`** from the top of the page to verify `"Skip to main content"` and all links work via keyboard alone.
3. **Validate markup with W3C Validator:**
   - Open `https://validator.w3.org/#validate_by_input`.
   - Paste each of the 4 HTML files one by one and click **Check**.
   - Verify **zero errors** (check heading order, nested `<ul>` inside `<li>`, `lang="en"`, and `<caption>` + `scope` on the schedule table!).

---

## Lab Questions to Answer
1. Why did `courses/python.html` use `../index.html` while `index.html` used `courses/python.html`?
2. What happened when clicking `<a href="../contact.html#schedule">` from `courses/python.html`?
3. Look at the W3C Validator result: what error does it flag if you move the nested `<ul>` outside its parent `<li>` in `python.html`?
4. How does `aria-current="page"` improve accessibility in `<nav>`?

## Quick revision
- Multi-page static sites rely on clean relative paths (`courses/`, `../`) and consistent `<nav>` links across every page.
- Always test live navigation in DevTools Network (no `404`s) and validate HTML5 semantics using the **W3C Markup Validator**.
