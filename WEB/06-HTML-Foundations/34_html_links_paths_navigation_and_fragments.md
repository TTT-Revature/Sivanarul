# 34. Links, Relative and Absolute Paths, Navigation, and Fragment Identifiers

## Learning objectives
- Create accessible hyperlinks with **`<a>`** and meaningful link text.
- Master **absolute**, **root-relative**, and **document-relative** paths (`./`, `../`).
- Structure site navigation with **`<nav>`** and jump to sections via **fragment identifiers (`#id`)**.

---

## 1. The Anchor Element (`<a>`)

Hyperlinks connect web documents together via the **`href`** attribute:

```html
<a href="courses/python.html">Explore the Python &amp; DSA Track</a>
```

### Writing accessible link text
Screen readers often pull up a list of all links on a page out of context:
- ❌ **Bad:** `For our Python syllabus, <a href="python.html">click here</a>.`
- ✅ **Good:** `Read the <a href="python.html">Python &amp; DSA Course Syllabus</a>.`

---

## 2. Absolute vs. Relative Paths

Consider this project layout:
```text
course-site/
├── index.html
├── contact.html
└── courses/
    ├── python.html
    └── mongodb.html
```

| Link Type | Syntax Example | Where It Points | When to Use |
|---|---|---|---|
| **Absolute URL** | `https://docs.python.org/3/` | External domain on the Internet | Linking to external websites |
| **Root-relative** | `/courses/python.html` | Starts from website root `/` | Linking within deployed/local-server sites (`http://localhost:8000`) |
| **Same folder (relative)** | `contact.html` or `./contact.html` | File in the same folder | Linking sibling pages |
| **Subfolder (relative)** | `courses/python.html` | Into child folder `courses/` | From `index.html` into `courses/` |
| **Parent folder (relative)** | `../index.html` | Up one folder (`..`) | From `courses/python.html` back to `index.html` |

*(Warning: Root-relative links like `/courses/python.html` break when opened via `file://`, whereas document-relative links like `courses/python.html` and `../index.html` work in both `file://` and local servers!)*

---

## 3. Special Links and External Tab Security

### Special `href` schemes & attributes
```html
<!-- Email & Phone links -->
<a href="mailto:admissions@booknest.com">Email Admissions</a>
<a href="tel:+919876543210">Call Support</a>

<!-- Prompt file download instead of opening inline -->
<a href="files/syllabus.pdf" download>Download Syllabus (PDF)</a>
```

### Opening external links in a new tab safely
If you use `target="_blank"`, always include `rel="noopener noreferrer"` (modern browsers imply `noopener`, adding it explicitly ensures full compatibility and prevents the newly opened external tab from inspecting `window.opener` or referrer info):

```html
<a href="https://validator.w3.org/" target="_blank" rel="noopener noreferrer">
  Validate HTML on W3C (opens in new tab)
</a>
```

---

## 4. Semantic Navigation (`<nav>`)
Wrap your site's primary navigation menus inside **`<nav>`** with a **`<ul>`** list so screen readers can jump directly to or past site navigation:

```html
<nav aria-label="Main navigation">
  <ul>
    <li><a href="index.html" aria-current="page">Home</a></li>
    <li><a href="courses/python.html">Python Course</a></li>
    <li><a href="courses/mongodb.html">MongoDB Course</a></li>
    <li><a href="contact.html">Contact</a></li>
  </ul>
</nav>
```

- **`aria-label="Main navigation"`:** Distinguishes primary navigation from footer links or breadcrumbs.
- **`aria-current="page"`:** Announces to assistive technology which link matches the currently open page.

---

## 5. Fragment Identifiers (`#section-id`)
Adding `#id` jumps straight to an element with a matching `id="..."` attribute:

### Same-page jump (Table of Contents & Skip Link)
```html
<!-- Skip link at very top of <body> helps keyboard users jump past long nav bars -->
<a href="#main-content">Skip to main content</a>

<nav aria-label="Page sections">
  <a href="#module-1">Module 1</a> |
  <a href="#module-2">Module 2</a>
</nav>

<main id="main-content">
  <section id="module-1">
    <h2>Module 1: Setup</h2>
  </section>
  <section id="module-2">
    <h2>Module 2: Queries</h2>
  </section>
</main>
```

### Cross-page fragment link
Jump straight to Module 2 on another page:
```html
<a href="courses/mongodb.html#module-2">Jump to MongoDB Module 2</a>
```

## Common mistakes
- Writing vague link text like `"click here"` or `"read more"`.
- Forgetting `../` when linking back up from `courses/python.html` to `index.html` (leads to `courses/index.html` → `404`!).
- Linking to an external domain without `https://` (`<a href="github.com">` looks for a relative file named `github.com`!).
- Creating a fragment link `#faq` when the target element lacks `id="faq"`.

## Practical exercise
1. Given `site/pages/faq.html`, write the exact relative `href` to reach:
   - `site/index.html`
   - `site/pages/about.html`
   - `site/assets/guide.pdf`
2. Build a `<nav>` bar with `aria-current="page"` on the active item and a `#main-content` skip link.

## Knowledge check
1. Why is `"Click here"` poor accessibility practice for link text?
2. What does `../` mean inside a relative `href`?
3. What happens if you omit `https://` when linking to an external website?
4. Why do external links with `target="_blank"` include `rel="noopener noreferrer"`?
5. What HTML attribute must the target section have for `<a href="#schedule">` to work?

## Quick revision
- Use descriptive link text inside `<a href="...">`.
- Relative paths navigate from current folder (`./`, `courses/`, `../`); absolute URLs require `https://`.
- Group site menus in `<nav>` with `aria-current="page"`, and jump to `id="..."` targets via `#fragment` identifiers.
