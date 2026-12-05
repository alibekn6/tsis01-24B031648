# First usable output

- Exact initial prompt: [../initial-prompt.txt](../initial-prompt.txt) (AI exchange 02, sent 5 December 2026, Claude Code headless, model claude-sonnet-5-5).
- The generated files, unchanged, are the commit tagged `v0-first-output` ("Generate the first version of the site from the initial prompt (AI exchange 02)"; view it with `git show v0-first-output --stat`): `src/index.html`, `src/404.html`, `src/assets/style.css`, `src/assets/app.js`, `src/assets/i18n.js`, `src/assets/favicon.svg`, `src/.htaccess`.
- Screenshots of that commit, served locally with `python3 -m http.server`:
  - `first-desktop-kk.png`: desktop 1280 px, Kazakh, top of the page
  - `first-mobile-ru.png`: mobile 375 px, Russian, top of the page
  - `first-desktop-en.png`: desktop 1280 px, English, full page
- Why it counts as usable: it opened without console errors, the three language buttons changed the text, `<html lang>` and the title, and at 375 px `scrollWidth` was equal to `clientWidth` (no horizontal scroll). The run log is in the notes of [ai/exchange-02.md](../../../ai/exchange-02.md).
