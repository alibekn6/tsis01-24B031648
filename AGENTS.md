# Agent instructions

Instructions for any AI coding agent (and for the student) working in this repository.

## Scope

A static personal website in Kazakh, Russian and English (required) plus Simplified Chinese (optional fourth language) of a KBTU student, built for TSIS #01. Requirements and acceptance criteria are in `docs/requirements.csv`; the content that may be published is listed in `docs/02_content_privacy.md`.

- Website files live in `src/` exactly as they are uploaded to InfinityFree `htdocs/`.
- Plain HTML, CSS and vanilla JavaScript. No framework, no package manager, no build step.
- No login, no database, no analytics, no cookies, no third-party scripts or fonts.

## Commands

```sh
# serve the site locally (any static server works)
python3 -m http.server 8080 --directory src
# open http://localhost:8080/

# run the automated checks (needs Python with Playwright installed)
python3 tests/check_site.py http://localhost:8080/
python3 tests/check_site.py https://<subdomain>/      # after upload
```

Deploy: upload the contents of `src/` (not the folder itself) to `htdocs/` through the InfinityFree File Manager or FTP.

## Conventions

- `src/index.html` holds the structure only. Every visible string has a `data-i18n="key"` attribute; the English text inside the tag is the no-JavaScript fallback.
- All translations live in `src/assets/i18n.js`, one object per language (`kk`, `ru`, `en`, `zh`) with the same keys. A key missing in one language is a bug.
- Attribute translations use `data-i18n-attr="attr:key"` (for example `aria-label:nav.menu`).
- Language order everywhere: KK, RU, EN, ZH. Buttons carry `data-testid="lang-kk"`, `lang-ru`, `lang-en`, `lang-zh`; the mobile menu button carries `data-testid="menu"`.
- Content blocks carry `data-section` = intro, education, subjects, activities, projects, plans, contact, privacy.
- Switching language sets `<html lang>`, `document.title` and the meta description, and stores the code in `localStorage` key `lang`.
- Never insert user input or dictionary text with `innerHTML`; use `textContent`.
- All URLs are relative or `https://`. External links use `target="_blank" rel="noopener noreferrer"`.
- File names are lowercase. `404.html` uses root-relative paths (`/assets/...`). CSS and JS links carry `?v=<release>`.
- The KK / RU / EN / ZH buttons stay visible in the header at every screen width; only the section links go into the mobile menu.
- CSS: custom properties in `:root`, mobile-first, breakpoints at 720 px and 1024 px, no fixed widths over 100%.
- Proper names that are the same in every language (repository names, technology tags such as Python, the monogram "AA") may stay without a `data-i18n` key.
- Images need `alt` text in every language (`data-i18n-attr="alt:..."`).
- Terminology: KBTU = ҚБТУ (kk) = КБТУ (ru); "Kazakh-British Technical University" = "Қазақстан-Британ техникалық университеті" = "Казахстанско-Британский технический университет".
- Never invent facts about the student. If a fact is not in `docs/02_content_privacy.md`, leave a visible `TODO` and report it.
- Commit messages: imperative mood, one change per commit, English.

## Acceptance criteria

The site is acceptable when all of AC-01 ... AC-15 in `docs/requirements.csv` pass, and in particular:

1. The three language buttons work on every main page, and `<html lang>` follows them.
2. All eight `data-section` blocks exist and have text in every language.
3. No horizontal scrolling at 375 px; the language buttons stay visible and the menu button opens the section links.
4. Every image has alt text; every page has `<meta charset="utf-8">`, a viewport meta tag and a meaningful title.
5. No broken links, no missing files, no `http://` assets.
6. `tests/check_site.py` reports no failures.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
