# Design

Task T3. Editable sources are in [diagrams/](diagrams/): Mermaid (`.mmd`) for the sitemap and UML, SVG for the wireframes. Rendered PNG copies are in `diagrams/rendered/` and in 01_Report.pdf.

## Sitemap and wireframes

- Sitemap: [diagrams/sitemap.mmd](diagrams/sitemap.mmd). One main page (`index.html`) with eight anchored sections in a fixed order, plus `404.html`. The language selector is on both pages.
- Desktop wireframe: [diagrams/wireframe-desktop.svg](diagrams/wireframe-desktop.svg). Sticky header with name, section anchors and KK / RU / EN buttons; one centred content column (max 880 px); subject and project cards in 2-3 columns.
- Mobile wireframe: [diagrams/wireframe-mobile.svg](diagrams/wireframe-mobile.svg). Header with name, the three language buttons (always visible, one tap) and a menu button (`data-testid="menu"`); the opened menu holds the section links; cards in one column.

## UML diagrams

| Diagram | Type | Source |
| --- | --- | --- |
| Use cases of visitors, teacher, recruiter and owner | Use case (Mermaid flowchart notation) | [diagrams/use-case.mmd](diagrams/use-case.mmd) |
| Switching the language | Sequence | [diagrams/sequence-language.mmd](diagrams/sequence-language.mmd) |
| Files and modules of the static site | Component | [diagrams/components.mmd](diagrams/components.mmd) |

## Architecture and page structure

A static site with no server-side code, so it runs unchanged on InfinityFree, on a local `python3 -m http.server` and from GitHub.

| File | Responsibility |
| --- | --- |
| `index.html` | Semantic structure: `header` (name, `nav`, language buttons, menu button), `main` with eight `section` elements (`data-section` = intro, education, subjects, activities, projects, plans, contact, privacy), `footer`. Every text node has a `data-i18n` key; the English text inside is the fallback when JavaScript is off |
| `404.html` | Header with the name and the three language buttons (no section menu, because the page has no sections), a short message, a link home and the footer |
| `assets/i18n.js` | Content: `window.I18N = { kk: {...}, ru: {...}, en: {...} }` with identical keys, including page titles, meta descriptions, alt texts and validation messages |
| `assets/app.js` | Behaviour in named parts inside one file: `CONFIG` (recipient, languages, storage key), `languageSwitcher` (owns the current language, notifies listeners with `onChange`), `initMobileMenu`, `initContactForm` (validation and mailto: draft; re-renders on language change), `initSectionReveal` (fade-in on scroll) and `initHeaderOffset` (keeps the CSS variable `--header-offset` equal to the real header height) |
| `assets/style.css` | Presentation: CSS custom properties (colours, fonts, spacing), mobile-first layout, breakpoints 720 px and 1024 px, `prefers-reduced-motion`, print and forced-colours rules |
| `.htaccess` | Redirect HTTP to HTTPS, `ErrorDocument 404 /404.html`, basic security headers |

All file names are lowercase (the host is case-sensitive), `404.html` uses root-relative asset paths (`/assets/...`) so it works for nested missing URLs, and CSS/JS links carry a version query (`?v=1`) so that visitors do not keep an old cached copy after an upload.

Content (i18n.js), structure (HTML) and presentation (CSS) are separate files, so a text change never touches layout code.

## Visual design

The first generated version had a warm "notebook" look (off-white paper, serif headings, teal accent; screenshots in `evidence/first-output/`). In iteration 2 it was replaced by a dark style inspired by Linear's design language (AI exchange 04):

- Near-black background `#08090a` with slightly lighter surfaces, hairline borders `rgba(255,255,255,0.08)`, one indigo accent (`#5e6ad2` for the button, `#828fff` for links).
- One system sans-serif stack for all text (Inter only if the visitor already has it; nothing is downloaded), tight heading tracking, monospace only for small labels and tags.
- Sticky translucent header with blur, hero with a pill, large name, short lead and two buttons, bordered panels and cards, pills for technology tags.
- Measured contrast (WCAG formula): text 18.7:1, secondary text 6.1:1 (5.6:1 on cards), links 6.9:1, error text 7.9:1, white on the button 4.7:1.
- While content was missing, every TODO placeholder was an amber dashed pill that could not be overlooked; the style was deleted together with the last placeholder on 6 December 2026.

Only the general style was taken as inspiration; no Linear logo, text, illustration, font file or code is used.

## Navigation

- Header links jump to the section anchors (`#education`, `#subjects`, ...) and stay visible (sticky header) on desktop.
- Below 720 px the section links move into a menu opened by the menu button (`aria-expanded`, `aria-controls`); it closes after a link is chosen or Escape is pressed. The KK / RU / EN buttons stay in the header at every width (change after AI exchange 01: one click on every screen).
- A skip link ("Skip to content") is the first focusable element.
- The current language button has `aria-pressed="true"`, so the visitor always sees where they are.
- 404 page: name and language buttons in the header, message, link back to `/`. It has no menu button: the language buttons are not inside a menu, so the `data-testid="menu"` marker is needed only on `index.html`.

## Language switching

1. On load, `app.js` picks the language in this order: `?lang=` in the URL, `localStorage.lang`, the first browser language that is kk, ru, en or zh, otherwise `en`.
2. `setLang(code)` copies `I18N[code][key]` into every `[data-i18n]` element with `textContent`, and into attributes listed in `data-i18n-attr` (for example `alt`, `aria-label`, `placeholder`, `content`).
3. It sets `<html lang>`, `document.title` and the meta description, marks the pressed button with `aria-pressed`, and saves the code in `localStorage`.
4. Validation messages of the contact form are read from the same dictionary at the moment they are shown, so they follow the current language.

Sequence: [diagrams/sequence-language.mmd](diagrams/sequence-language.mmd).

## Storage

- No database, no server-side storage, and the site sets no cookies (InfinityFree's own anti-bot cookie is outside the site's code and is disclosed in the privacy statement).
- `localStorage` key `lang` holds only `kk`, `ru` or `en`. Any other value is ignored.
- Contact form data stays in the visitor's browser and goes only into the `mailto:` link the visitor sends from their own mail client.
- Source of truth for the code: the Git repository on GitHub; the hosted copy can always be restored from tag `v1.0`.

## Design decisions and trade-offs

| ID | Decision | Alternatives considered | Why | Trade-off accepted |
| --- | --- | --- | --- | --- |
| D-01 | Plain HTML, CSS and vanilla JavaScript, no framework or build step | React or Vue with Vite; Tailwind CSS | InfinityFree serves uploaded files only; `src/` is uploaded as is; very small page weight (NFR-06); nothing to update or patch | More manual work for repeated markup (cards are written by hand); no component reuse |
| D-02 | One page with client-side translation from a single dictionary (`i18n.js` + `data-i18n` keys) | Three copies of every page (`/kk/`, `/ru/`, `/en/`); PHP that picks the language on the server | One source of truth for structure; switching is instant and keeps the scroll position; a missing key is easy to find automatically | Search engines and visitors without JavaScript see only the English fallback; the dictionary must be kept in sync by hand |
| D-03 | Contact form validated in the browser that opens a `mailto:` link | PHP form on InfinityFree with a database; third-party form service | No visitor data stored on the server, nothing to leak, no spam inbox, no third-party tracking; works on free hosting | Needs a mail client on the visitor's device; one public email address has to be published |
| D-04 | One long page with anchors instead of several pages | Separate pages per section | Simple navigation, one place to test the language buttons, fewer files to upload | Long scroll on phones (reduced with the menu and compact cards) |
| D-05 | Dark theme only, system fonts only | Light and dark themes through `prefers-color-scheme`; self-hosted Inter font files | One palette to test for contrast in three languages; zero font downloads keeps the whole site small (72 KB for all files of src/ on 5 December) and avoids licensing files | Visitors who prefer a light page do not get one (print styles switch to black on white); typography differs slightly between operating systems |

## Reused components

No third-party component, library, font, icon set or photo is reused: CSS, JavaScript and the few SVG shapes are written for this site, and fonts are the system font stack. The design references from the lecture (karpathy.ai, mihaileric.com, lexfridman.com) were studied for structure and tone, and linear.app for the visual style (dark surfaces, hairline borders, tight headings); nothing was copied from any of them. See [LICENSES.md](../LICENSES.md).
