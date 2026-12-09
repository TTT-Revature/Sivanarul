# 31. HTML Document Structure — `<!DOCTYPE>`, `<html>`, `<head>`, `<body>`, `lang`, and Metadata

## Learning objectives
- Build a valid **HTML5** document skeleton from scratch.
- Explain the role of **`<!DOCTYPE html>`**, **`<html>`**, **`<head>`**, **`<body>`**, and the **`lang`** attribute.
- Configure essential page **metadata** (`charset`, `viewport`, `title`, `description`, `link`, `og:*`).

---

## 1. The Complete HTML5 Document Skeleton

Every valid modern web page follows this foundational structure:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BookNest — Python & Database Courses</title>
  <meta name="description" content="Learn Python, SQL, MongoDB, and Web APIs step by step." />
  <link rel="stylesheet" href="css/styles.css" />
</head>
<body>
  <header>
    <h1>Welcome to BookNest Academy</h1>
  </header>
  <main>
    <p>Start building real backend and web projects today.</p>
  </main>
</body>
</html>
```

```mermaid
flowchart TD
    Doc["<!DOCTYPE html> (Standards Mode)"] --> Html["<html lang='en'> (Root Element)"]
    Html --> Head["<head> (Invisible Metadata, Title, CSS Links)"]
    Html --> Body["<body> (Visible Page Content: Headings, Links, Tables)"]
```

---

## 2. Breaking Down Each Structural Tag

### 1. `<!DOCTYPE html>`
- Must be the **very first line** of the file (not an HTML tag — it is a browser instruction).
- Forces the browser into **Standards Mode** so CSS layouts and box models behave consistently across Chrome, Firefox, Edge, and Safari.
- Without it, browsers fall back to legacy **Quirks Mode** (mimicking 1990s browser bugs!).

### 2. `<html lang="en">`
- The **root container** wrapping all other HTML elements on the page.
- **`lang="en"`** declares the primary language of the document (e.g., `"en"`, `"en-IN"`, `"ta"`, `"fr"`):
  - **Accessibility:** Screen readers switch to the correct voice & pronunciation dictionary (`"chat"` sounds completely different in English vs. French!).
  - **Search engines & browsers:** Helps Google index language properly and enables accurate *"Translate this page"* prompts.

### 3. `<head>` (Metadata Container)
Everything inside `<head>` describes **information about the page** rather than drawing content inside the viewport:
- **`<meta charset="UTF-8" />`**: Must appear within the first 1,024 bytes of `<head>`. Ensures Unicode characters (`₹`, `—`, `✅`, emojis, non-Latin scripts) render cleanly instead of garbled symbols (`â‚¹`).
- **`<meta name="viewport" content="width=device-width, initial-scale=1.0" />`**: Tells mobile phones to match CSS pixels to the device's real screen width instead of zooming out to a tiny desktop layout!
- **`<title>`**: Displayed in the browser tab, bookmarks, search engine result headlines, and announced first by screen readers when switching tabs.
- **`<meta name="description" content="...">`**: Short summary snippet often shown below the page title in Google search results.
- **`<link>`**: Connects external stylesheets (`rel="stylesheet"`), favicons (`rel="icon"`), or canonical URLs (`rel="canonical"`).

### 4. `<body>` (Visible Content)
Holds everything rendered on screen or read aloud by assistive tools: headers, navigation, headings, paragraphs, images, tables, forms, and scripts.

---

## 3. Social Sharing Metadata (Open Graph Overview)
When you paste a link into Slack, WhatsApp, or LinkedIn, preview cards read **Open Graph (`og:`)** meta tags inside `<head>`:

```html
<meta property="og:title" content="BookNest Academy — Web & Data Engineering" />
<meta property="og:description" content="Hands-on modules covering Python, SQL, MongoDB, and REST APIs." />
<meta property="og:type" content="website" />
```

## Common mistakes
- Leaving out `<!DOCTYPE html>` (triggers Quirks Mode layout bugs).
- Missing `<meta name="viewport" ...>` — makes sites nearly unreadable on mobile phones.
- Omitting `lang` on `<html>` (fails accessibility audits and confuses screen readers).
- Putting `<p>` or `<h1>` tags inside `<head>`, or forgetting `<title>` altogether.
- Putting `<meta charset="UTF-8">` at the bottom of a huge `<head>` instead of near the very top.

## Practical exercise
1. Create a valid HTML5 page `about.html` with `lang="en"`, `UTF-8`, responsive `viewport`, descriptive `<title>`, and `<meta name="description">`.
2. Inspect the page in Browser DevTools → **Elements** tab and observe how `<html>` splits cleanly into `<head>` and `<body>`.
3. Paste your HTML into the **W3C Markup Validation Service** (`https://validator.w3.org/#validate_by_input`) and confirm zero errors.

## Knowledge check
1. What happens if a page omits `<!DOCTYPE html>`?
2. Why is the `lang` attribute important on `<html>`?
3. What problem does `<meta charset="UTF-8">` prevent?
4. Why is `<meta name="viewport" content="width=device-width, initial-scale=1.0">` critical on smartphones?
5. Where do browser tab titles and CSS stylesheet links live — inside `<head>` or `<body>`?

## Quick revision
- Start every HTML file with `<!DOCTYPE html>` and `<html lang="...">`.
- Place `<meta charset="UTF-8">`, viewport metadata, `<title>`, `<meta name="description">`, and `<link>` resources inside `<head>`.
- Place all visible page elements inside `<body>`.
