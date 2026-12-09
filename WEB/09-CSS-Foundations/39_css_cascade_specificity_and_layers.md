# 39. CSS Cascade, Inheritance, Specificity, Source Order, and Cascade Layers

## Learning objectives
- Predict exactly which CSS rule wins when multiple rules target the same element.
- Calculate **CSS specificity** `(IDs, Classes/Attrs/Pseudo-classes, Elements)`.
- Understand **inheritance**, **source order**, and modern **`@layer` (Cascade Layers)**.

---

## 1. What Is the Cascade?
When multiple stylesheets and CSS rules target the same element (`<h1 id="hero" class="title">`), the browser uses the **Cascade algorithm** in priority order to decide the winner:

```mermaid
flowchart TD
    Step1["1. Origin & !important (Browser vs User vs Author)"] --> Step2["2. Cascade Layers (@layer order)"]
    Step2 --> Step3["3. Specificity (IDs > Classes > Elements)"]
    Step3 --> Step4["4. Source Order (Last declared rule wins)"]
```

---

## 2. Specificity (How Selectors Score)
Every selector has a 3-column score **`(A, B, C)`**:
- **`A` — ID selectors:** `#header` (+1 in column A)
- **`B` — Classes, attributes, pseudo-classes:** `.btn`, `[disabled]`, `:hover` (+1 in column B)
- **`C` — Type selectors & pseudo-elements:** `p`, `h1`, `::before` (+1 in column C)
- *(Universal `*` and combinators `>`, `+`, `~`, `:where()` add **`0`** specificity! Inline `style="..."` beats all three columns!)*

### Comparing scores left to right
| Selector | Score `(A, B, C)` | Winner? |
|---|---|---|
| `p` | `(0, 0, 1)` | Lowest |
| `article p` | `(0, 0, 2)` | Beats `p` |
| `.notice` | `(0, 1, 0)` | Beats `0, 0, 12`! (1 class beats 12 tags!) |
| `p.notice:hover` | `(0, 2, 1)` | Beats `.notice` |
| `#main-notice` | `(1, 0, 0)` | Beats `.a.b.c.d.e` (`0, 5, 0`)! |
| `style="..."` (inline) | Overrides A, B, C | Beats `#id` unless `!important` is used |

**Key lesson:** Columns do **not** carry over! `(0, 1, 0)` ALWAYS beats `(0, 0, 20)`.

---

## 3. Source Order
When two rules have the **exact same specificity**, whichever appears **later in the CSS file** (or in a later `<link>` tag) wins:

```css
.btn { background-color: blue; }
.btn { background-color: green; } /* Same specificity (0,1,0) -> green wins! */
```

---

## 4. Inheritance (`inherit`, `initial`, `unset`)
Some CSS properties automatically pass down from parent to child, while others do NOT:

| Inherited by Default | NOT Inherited by Default |
|---|---|
| `color`, `font-family`, `font-size`, `font-weight`, `line-height`, `text-align` | `margin`, `padding`, `border`, `background-color`, `width`, `height`, `display` |

You can set `font-family` and `color` once on `<body>` and every `<p>`, `<li>`, and `<h2>` inherits it cleanly — without inheriting `border` or `padding` into every child!

### Explicit keyword values
- `color: inherit;` — forces a property (like `<button>` or `<a>`) to adopt its parent's value.
- `all: unset;` — resets properties back to inherited (if naturally inherited) or initial default.

---

## 5. Cascade Layers (`@layer`)
Even low-specificity CSS outside a `@layer` beats high-specificity CSS inside a `@layer`! **Cascade Layers** let teams prevent specificity wars cleanly across base resets, third-party frameworks, and custom overrides:

```css
/* Declare explicit layer priority order from lowest to highest */
@layer base, components, utilities;

@layer base {
  #hero-title { color: gray; }  /* High specificity, BUT in low-priority layer! */
}

@layer utilities {
  .text-blue { color: #2563eb; } /* Beats @layer base even with lower specificity! */
}
```

- Unlayered CSS (`p { ... }` outside any `@layer`) has **higher** priority than all `@layer` rules!

---

## 6. Why `!important` Should Be Rare
Adding `!important` jumps out of normal specificity (`color: red !important;`). Overusing it leads to an arms race where every fix needs another `!important`.
Reserve `!important` strictly for tiny utility overrides (`.sr-only`, `.hidden`) or debugging temporarily.

## Common mistakes
- Using `#id` selectors everywhere, forcing future overrides to write `#page #sidebar #card .btn` or `!important`.
- Thinking `.btn-primary` in HTML class attribute order (`class="btn-secondary btn-primary"`) decides which wins — **CSS file source order** decides, NOT the order of class names inside `class="..."`!
- Expecting `<a>` or `<input>` to inherit `font-family` or `color` automatically (browsers set default user-agent link colors/input fonts unless you explicitly write `color: inherit; font: inherit;`).

## Practical exercise
1. Calculate the `(A, B, C)` specificity scores of:
   - `nav ul li a`
   - `.nav-list > .nav-item:hover`
   - `#sidebar .card p::first-line`
2. Open DevTools → **Elements → Styles** on an element and observe crossed-out properties showing why a winning rule overrode a losing rule.
3. Write an `@layer reset, theme;` example where a single `.highlight` class inside `@layer theme` overrides `body p.intro` inside `@layer reset`.

## Knowledge check
1. Which wins: `(0, 1, 0)` or `(0, 0, 15)`? Why?
2. When two selectors share identical specificity, what decides the winner?
3. Does `class="a b"` vs `class="b a"` in HTML change CSS priority?
4. Give three CSS properties that inherit by default and three that do not.
5. In `@layer base, overrides;`, which layer wins even if the other layer has higher selector specificity?

## Quick revision
- Priority order: **`!important` → Unlayered vs `@layer` order → Specificity `(ID, Class, Tag)` → Source Order**.
- Inherited typography/color belongs on `<body>`; borders/spacing do not inherit.
- Keep specificity low (classes + `@layer`) and avoid `#id` chains and `!important`.
