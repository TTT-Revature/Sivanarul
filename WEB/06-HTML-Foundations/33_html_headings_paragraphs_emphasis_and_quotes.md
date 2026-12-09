# 33. Headings, Paragraphs, Emphasis, Quotations, and Document Hierarchy

## Learning objectives
- Build a meaningful **document outline** using **`<h1>`–`<h6>`**.
- Use **`<p>`**, **`<br>`**, and whitespace properly.
- Distinguish semantic emphasis (**`<strong>`**, **`<em>`**, **`<mark>`**) from stylistic tags (**`<b>`**, **`<i>`**) and mark up **quotations** (**`<blockquote>`**, **`<q>`**, **`<cite>`**).

---

## 1. Headings (`<h1>`–`<h6>`) and Meaningful Document Hierarchy

HTML offers six heading levels from **`<h1>`** (highest/most important) down to **`<h6>`** (lowest).

**Critical rule:** Headings exist to create a **logical document outline**, NOT to pick font sizes! Screen-reader users press `H` or list all headings to scan a page just like reading a textbook's Table of Contents.

```text
<h1> Full-Stack Data Engineering Course
  <h2> Module 1: Python Fundamentals
    <h3> Variables & Data Types
    <h3> Control Flow
  <h2> Module 2: MongoDB Databases
    <h3> Schema Design
    <h3> Aggregation Pipeline
```

### Three golden rules for headings
1. **One `<h1>` per page** describing the page's primary topic.
2. **Never skip heading levels** (`<h1>` → `<h2>` → `<h3>` ✅; jumping `<h1>` → `<h4>` ❌ just because `<h4>` looks smaller — use CSS `font-size` instead!).
3. **Never use `<p class="big-bold">` instead of a real `<h2>`** for section titles.

---

## 2. Paragraphs (`<p>`) and Whitespace Collapsing

HTML collapses consecutive spaces, tabs, and line breaks inside regular text into a **single space**:

```html
<p>
  This sentence spans
  three lines     in source code,
  but renders as one smooth paragraph.
</p>
```

- Use **`<p>`** for distinct blocks of prose.
- Use **`<br>`** ONLY when a line break is part of the content itself (postal addresses or poetry lines):
  ```html
  <p>
    BookNest Store<br />
    42 Anna Salai<br />
    Chennai 600002
  </p>
  ```
- **Never** stack `<br><br><br>` to create vertical gaps — use CSS `margin`!

---

## 3. Semantic Emphasis vs. Stylistic Offset

| Tag | Semantic Meaning | Screen Reader / Purpose | Example |
|---|---|---|---|
| **`<strong>`** | **Strong importance, urgency, or warning** | Read with emphasis | `<strong>Warning:</strong> Do not share your API key.` |
| **`<em>`** | **Verbal stress emphasis** (changes sentence meaning!) | Read with vocal stress | `You <em>must</em> back up before dropping the DB.` |
| **`<b>`** | Stylistic bold offset **without** extra importance | Visual highlight only (product names, keywords) | `Buy <b>Python Programming</b> today.` |
| **`<i>`** | Alternate voice, foreign phrase, technical term, thoughts | Visual italics only | `The term <i>idempotent</i> means repeatable.` |
| **`<mark>`** | Relevant search highlight | Highlighted snippet | `Results for <mark>MongoDB</mark>` |
| **`<small>`** | Side comments / fine print / legal notices | Lower visual prominence | `<small>&copy; 2026 BookNest. All rights reserved.</small>` |
| **`<code>`** | Inline code identifier | Monospace snippet | `Run <code>db.books.find()</code>.` |

### Why `<em>` vs `<i>` matters
Notice how `<em>` changes meaning:
- *"I never said **she** stole my code."* (someone else did)
- *"I never said she **stole** my code."* (maybe she borrowed it)

---

## 4. Quotations (`<blockquote>`, `<q>`, `<cite>`)

### A. Block Quotations (`<blockquote>`)
Used for extended multi-line quotes pulled from another source (optional `cite` URL attributes document the origin URL):

```html
<figure>
  <blockquote cite="https://www.w3.org/WAI/">
    <p>The power of the Web is in its universality. Access by everyone regardless of disability is an essential aspect.</p>
  </blockquote>
  <figcaption>— Tim Berners-Lee, <cite>W3C Web Accessibility Initiative</cite></figcaption>
</figure>
```

### B. Short Inline Quotations (`<q>`)
Used inside a sentence — browsers automatically wrap `<q>` in localized quotation marks (`“...”`):

```html
<p>As Codd stated, <q>data independence shields applications from physical storage changes</q>.</p>
```

### C. Title of a Work (`<cite>`)
Represents the **title of a creative work** (a book, paper, movie, or website — not normally a person's name):

```html
<p>Recommended reading: <cite>Designing Data-Intensive Applications</cite>.</p>
```

## Common mistakes
- Choosing `<h3>` or `<h5>` solely because its default browser font size looks nicer under `<h1>` (breaks accessibility tree; style with CSS!).
- Typing literal quotation marks around `<q>` (`"<q>hello</q>"` produces double quotes `""hello""`!).
- Using `<br><br>` instead of separate `<p>` tags or CSS spacing.
- Wrapping every bold word in `<strong>` when only visual bolding (`<b>` or CSS `font-weight`) was intended.

## Practical exercise
1. Convert a flat outline (`Big Title`, `Module 1`, `Lesson 1.1`, `Lesson 1.2`, `Module 2`) into a clean `<h1>`–`<h3>` HTML outline with zero skipped levels.
2. Write a short book review paragraph using `<cite>` for the book title, `<strong>` for a critical warning (e.g., prerequisites), `<q>` for a short inline quote, and `<blockquote>` for a multi-line excerpt.

## Knowledge check
1. Why should heading tags never be skipped (e.g., `<h1>` directly to `<h4>`)?
2. How does HTML treat multiple spaces and newlines inside a `<p>` tag?
3. When should you use `<br>` vs a new `<p>` or CSS `margin`?
4. What is the semantic difference between `<strong>` and `<b>`?
5. What does `<cite>` represent in HTML5?

## Quick revision
- Use **`<h1>`–`<h6>`** in strict sequential order to define document structure (`1` `<h1>` per page).
- Use **`<p>`** for paragraphs; use **`<br>`** only for addresses/poetry.
- Prefer semantic **`<strong>`** (importance), **`<em>`** (stress), **`<blockquote>`**, **`<q>`**, and **`<cite>`** over purely visual tags.
