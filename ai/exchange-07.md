---
id: 7
date: 2026-12-05
tool: Claude Code 2.1.337 (headless mode, claude -p)
model: claude-sonnet-5-5
stage: review
---
## Prompt summary
Review: an independent agentic code review before release v1.0, read-only (the agent could not edit files). Context: requirements.csv, AGENTS.md, the content inventory, the design document, all site files, .htaccess and the test script. Four headings (requirements, security and privacy, accessibility, maintainability) plus translation consistency; a fixed output table (ID, heading, severity, finding with location, suggested change), at most 12 findings, and for each one whether it was verified by reading or is a guess about browser or hosting behaviour.

## Exact prompt
Sent on 2026-12-05 23:19:51+0500 (UTC+5) from the repository root.

```text
Act as an independent code reviewer for my personal website (KBTU, Software Engineering, TSIS #01) before release v1.0. Review only; do not edit any file.

Read everything relevant:
- docs/requirements.csv (FR, NFR, AC-01 ... AC-15), AGENTS.md (conventions and acceptance criteria), docs/02_content_privacy.md (allowed facts, omitted details), docs/03_design.md (architecture and decisions D-01 ... D-05)
- src/index.html, src/404.html, src/assets/app.js, src/assets/i18n.js, src/assets/style.css, src/.htaccess
- tests/check_site.py (what is already checked automatically)

Review against four headings and be concrete (file, line or selector, what is wrong, why it matters, how to fix):
1. Requirements: any FR, NFR or AC that the code does not meet or only partly meets; anything the grading rules need (data-testid lang-kk / lang-ru / lang-en, data-testid="menu", data-section markers, <html lang> switching, meta charset, viewport, meaningful title, alt text, no horizontal scroll at 375 px, HTTPS only) that could fail in a real browser.
2. Security and privacy: XSS through the dictionary, the URL (?lang=) or the form; the mailto: construction (header injection through line breaks or extra parameters); the Content-Security-Policy and other headers in .htaccess (too weak, too strict for InfinityFree's anti-bot script, or likely to be ignored); the HTTPS redirect (loops behind a proxy); anything personal that should not be public; secrets.
3. Accessibility: landmarks and heading order, the language buttons (names, state), the mobile menu (focus, aria-expanded, Escape), form labels, error announcement, focus visibility on the dark theme, contrast of borders and text, motion, lang attributes for mixed-language text, touch target sizes.
4. Maintainability: structure of app.js and style.css, duplication between index.html and 404.html, naming, dead code, comments that lie, how hard it is to add a fourth language or a new section.

Also check the translations for consistency: the same term translated differently in different places, Russian or English words left inside Kazakh text, unnatural machine-translation phrasing, and any sentence that claims something not present in docs/02_content_privacy.md.

Output format: a table with columns ID (F-01, F-02, ...), Heading, Severity (high / medium / low), Finding (with file and location), Suggested change. Sort by severity. Then a short list "What is good and should stay". Limit: the 12 most important findings; do not pad the list with style preferences. Say clearly for each finding whether you verified it by reading the code or are guessing about browser or hosting behaviour.
```

## Complete response
Tool calls made by the agent (26 turns):

- Glob: {"pattern": "{docs,src,tests}/**/*"}
- Glob: {"pattern": "src/.*"}
- Read: docs/requirements.csv
- Read: AGENTS.md
- Read: docs/02_content_privacy.md
- Read: docs/03_design.md
- Read: src/index.html
- Read: src/404.html
- Read: src/assets/app.js
- Read: src/assets/i18n.js
- Read: src/assets/style.css
- Read: src/.htaccess
- Read: tests/check_site.py
- Grep: {"pattern": "[A-Za-z0-9._%+-]+@(?!example\\.com)[A-Za-z0-9-]+\\.[A-Za-z]{2,}", "output_mode": "count"}
- Grep: {"pattern": "[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\\.(me|com|ru|kz|org|net|io)\\b", "output_mode": "content", "-o": true, "head_limit": 80}
- Grep: {"pattern": "~[A-Za-z0-9._-]+", "output_mode": "count"}
- Grep: {"pattern": "(?i)(password|passwd|ftp://|api[_-]?key|secret[_-]?key|BEGIN [A-Z ]*PRIVATE KEY|sk-ant-|ghp_[A-Za-z0-9]{20})[\"']?\\s*[:=]\\s*\\S+", "output_mode":
- Glob: {"pattern": "*"}
- Grep: {"pattern": "(?i)[private]|[private]|~[A-Za-z0-9._-]+|24B\\d{6}|\\+7[\\d ()-]{9,}", "output_mode": "content", "-o": true, "glob": "{docs,ai,submission,src,t
- Grep: {"pattern": "> \\d+ [+-]\\d{4}", "path": ".git/logs/HEAD", "output_mode": "content", "head_limit": 3}
- Grep: {"pattern": "TODO|v=\\d|404|InfinityFree|https://", "path": "README.md", "output_mode": "content"}
- Grep: {"pattern": "T-(08|20|25|27)", "path": "docs/evidence/runs/run6-after-refactor-three-browsers.txt", "out
- Grep: {"pattern": "\"(email|userEmail|emailAddress|organization\\w*|account\\w*)\"\\s*:|userEmail|email address is", "path": "~
- Grep: {"pattern": "^.{0,300}", "path": "docs/evidence/ai-raw/exchange-01.jsonl", "output_mode": "content", "-o
- Grep: {"pattern": "\"(mcp_servers|plugins|skills|memory_paths|cwd|apiKeySource)\":.{0,200}", "path": "docs/evi

Final answer, verbatim (quoted so that its own headings stay inside this section; the only edit is that my home directory path is shortened to `~`):

> I've read the site code and tests; now I'm checking the repository for personal data before writing up the findings.
>
> **Verdict: not ready for v1.0.** F-01 and F-02 block the release. I only read files and ran no code or browser, and I edited nothing. In the Finding column, **[Read]** means verified in the files, **[Guess]** means browser, hosting or screen-reader behaviour I haven't tested, and **[Judgement]** means a language opinion.
>
> | ID | Heading | Severity | Finding | Suggested change |
> |---|---|---|---|---|
> | F-01 | Requirements | high | **[Read]** Required content is missing. Major, year and school (`index.html:78-86`), achievements and hobbies (`:131-133`), plans (`:182-184`) and email (`:193`) are still TODO. `app.js:5` sends drafts to `TODO-public-email@example.com`, which is also shown as the fallback address. FR-03, FR-05, FR-07, FR-08 and AC-04 are unmet or partly met, and the AC-08 draft cannot reach you. The latest run log I checked (run6) fails T-08 and T-25. The website URL in `README.md:17` is also TODO, so I have no evidence for AC-12 or AC-14 on the real host. | Add confirmed facts to `docs/02_content_privacy.md` first, then to HTML and all three dictionaries. Set a real public address and remove `contact.emailTodo`. Deploy and run the checks against the HTTPS URL. |
> | F-02 | Requirements / content | high | **[Read]** "DevOps (fall 2026)" (`index.html:115`, `i18n.js:46,149,252`): the term is not in C-07. FR-04 and the inventory say *completed* subjects, and a fall 2026 course may still be in progress today (5 December). C-07, C-08 and C-11 are also still marked **TO CONFIRM** but are published. | Confirm each item. Remove DevOps if it isn't completed, or record the term in the inventory and change the requirement to allow current courses. Then clear the TO CONFIRM marks. |
> | F-03 | Security / hosting | medium | **[Guess]** `.htaccess:13` sets `script-src 'self'`. If InfinityFree's anti-bot page gets this header, its inline script is blocked and visitors never reach the site. Separately, T-27 injects an inline `<style>` (`check_site.py:513`), which `style-src 'self'` should block, so it may fail on the hosted site although it passes locally. The HTTPS redirect (`:5-7`) also depends on what the proxy reports. | Test early, in a fresh private window: first visit, response headers, `http://` redirect without a loop, and the full check run. If the challenge is blocked, adjust the CSP only as far as needed. For T-27, create that context with `bypass_csp=True`. |
> | F-04 | Maintainability | medium | **[Read]** `app.js:334-339`: `.js` is added first, which hides the mobile nav. If `i18n.js` fails to load, or a language is listed in `CONFIG.languages` without a dictionary, `t()` (`:66`) throws. `initMobileMenu` then never runs, so there is no mobile navigation, while the form's submit button is already enabled. This is the easiest mistake to make when adding a fourth language. | Guard with `(window.I18N && window.I18N[lang]) \|\| {}`, or return early before adding `.js`. Initialise the menu before translation. Document the steps for a new language: config, buttons in both HTML files, dictionary and test lists. |
> | F-05 | Accessibility | medium | **[Read, ratios calculated]** Input borders use `--line` (`style.css:22,695`), about 1.2:1 against the page; the field fill barely differs from the page either. WCAG 2.1 AA 1.4.11 asks for 3:1. The pressed language button's background (`:231-235`) is also faint, about 1.3:1, though its text colour changes too. | Give inputs their own border token, e.g. `rgba(255,255,255,0.38)`. Give the pressed button a stronger border or an accent underline. |
> | F-06 | Accessibility | medium | **[Read]** The mobile menu (`app.js:144-176`) closes only on its button, a link, Escape or a resize. Tabbing past "Privacy" moves focus into `main` while the panel (`style.css:329-340`) stays open over the page. **[Guess]** The focused element can be hidden behind it. | Close on `focusout` when focus leaves both the button and the nav, and on an outside click. |
> | F-07 | Requirements (AC-08) | medium | **[Read]** A 1500-character Kazakh or Russian message (`index.html:210`) becomes about 9,000 encoded characters in the `mailto:` URL. **[Guess]** Some mail clients and operating systems truncate or ignore links that long. The note still says a draft was prepared, and the fallback link is the same long URL. | Test with a long Cyrillic message. Lower `maxlength` to what works, or offer "copy message" and a short plain `mailto:` link. Word the note as "should have opened". |
> | F-08 | Requirements (form) | medium | **[Read]** `draftUrl` is built only on submit (`app.js:274`). After editing a valid field or switching language, the fallback link keeps the old text, and the old-language subject and labels. A visitor could send an outdated message. | Clear `draftUrl` and re-render on any `input` event and on language change. |
> | F-09 | Requirements (FR-12) | medium | **[Read]** `404.html:17-27` has no `data-testid="menu"`, navigation or `data-section`. FR-12 says every page carries them, while AC-13 requires sections only on `index.html`. `03_design.md` says 404 has the "same header", which is not true. **[Guess]** A grader that checks every page could fail it. | Check the grading rule. Either add the menu with `/#section` links, or narrow FR-12 and correct the design doc. |
> | F-10 | Translations | low | **[Judgement]** `nav.activities` "Белсенділік" / "Активности" reads like a calque (`i18n.js:14,117`). In `ru` `subjects.devops.text` (`:150`), "например об автоматизации" lacks a comma and reads as the course topic rather than example tools. `kk` "Docker бейнелері" (`:62`) is a literal rendering of "images". **[Read]** The `ru` title says "личная страница" where `kk` and `en` say student (`:107`). `form.name` is "full name" in `kk` and "name" elsewhere (`:80`). | Have a native reader check these. Options: "Деятельность"; "…программ, например автоматизации и контейнерах" rephrased as "инструментах, таких как средства автоматизации и контейнеры"; "Docker образдары"; "Аты". |
> | F-11 | Privacy | low | **[Read]** `docs/evidence/ai-raw/*.jsonl` publishes local paths such as `~/.claude/plugins/...` and your installed tool and plugin list. My searches found no secrets or private email address there, but they were pattern searches, not a full read. | Replace home paths and trim the `init` records, noting that they were redacted, if the course allows it. Git history keeps the old copies. |
> | F-12 | Security | low | **[Read]** `.htaccess` sends no `Strict-Transport-Security`, so each `http://` visit relies on the redirect. | After HTTPS is confirmed working, add HSTS with a short `max-age` (e.g. 86400) and raise it later. |
>
> **Checked, with no finding in the code**
> - **`?lang=` and stored language:** both are checked against a fixed list.
> - **XSS:** I found no `innerHTML`; dictionary and user text go through `textContent` or attributes set from the dictionary.
> - **`mailto:` injection:** subject and body are encoded and the recipient is constant, so line breaks or `&` cannot add headers or parameters.
> - **Form errors:** they are linked with `aria-describedby`, and focus moves to the first invalid field. **[Guess]** If focus is already on that field when you press Enter, a screen reader may announce nothing.
>
> ## What is good and should stay
> - A single translation dictionary with matching keys in the files I read, and one language-change channel in `app.js`.
> - Safe `localStorage` handling with a clear fallback order.
> - Skip link, `main` focus target, visible `:focus-visible`, and `aria-pressed` and `aria-expanded` states.
> - Escape closes the menu and returns focus to its button.
> - Reduced-motion, forced-colours and print rules; content stays visible without JavaScript.
> - No third-party scripts, fonts or trackers; external links have `rel="noopener noreferrer"`.
> - The form stays disabled without JavaScript.
> - The loud TODO styling and the checks that fail while placeholders remain.

The machine log of this exchange (every message, tool call and tool result; local machine details removed) is in [docs/evidence/ai-raw/exchange-07.jsonl](../docs/evidence/ai-raw/exchange-07.jsonl).

## Output used
All 12 findings were checked by me and decided one by one; the decisions, reasons and evidence are in docs/05_ai_review.md (R-01 ... R-12):
- accepted: F-01, F-02 (content still TODO or TO CONFIRM: release blockers), F-03 (test T-27 needs `bypass_csp`; the site must be tested under its real headers), F-04 (missing dictionary breaks the mobile menu), F-05 (field borders 1.2:1), F-06 (menu stays open when focus leaves), F-08 (stale draft), F-11 (local paths and plugin list in the published raw logs);
- corrected: F-07 (long mailto: URL: I changed the fallback link instead of limiting the message or adding a copy button), F-10 (translation remarks: two Russian changes taken, the rest left for my own native-speaker review);
- rejected: F-09 (menu button on the 404 page), F-12 (HSTS header).

## Problems found
- Several findings were marked [Guess] by the agent itself. I reproduced what could be reproduced locally with scripts/verify_review.py (a Playwright script) before changing anything: F-04 (with i18n.js blocked: page error, menu button dead, submit enabled), F-06 (aria-expanded stays true after tabbing out), F-07 (9401-character mailto: URL for a 1500-letter Kazakh message), F-08 (old message and Russian subject still in the link after editing and switching to English), F-05 (hairline border 1.18:1; 0.38 alpha gives 3.49:1).
- F-06 was partly wrong: the agent guessed that the focused element is hidden behind the panel; in my run the next focused element was below the panel (458 px against 426 px). The panel still stayed open over the page, so the fix was made anyway.
- F-03's main worry (the host's anti-bot page blocked by my CSP) cannot be tested before deployment. What I could test: a local server that sends the same headers as .htaccess (tests/serve_local.py); the site works under its own CSP in three browsers. The hosted check stays open in docs/06_deployment.md.
- F-09 misread the grading rule: the guide asks for `data-testid="menu"` only "if they [the language buttons] sit in a mobile menu". On 404.html they are always in the header. The inconsistency it found between FR-12 and the design document was real, and I fixed the wording.
- F-12 (HSTS) is good general advice, but I do not control the certificate here: on a free InfinityFree subdomain HTTPS is provided and renewed by the host. An HSTS header is remembered by visitors' browsers and cannot be taken back, so if the host's certificate ever lapses, returning visitors are locked out instead of seeing a warning. For a course site on a free subdomain the redirect is enough; I rejected it for v1.0.

## Changes made
Commit "Apply the agentic review: dictionary guard, menu focus handling, field contrast, fresh mail drafts, redacted logs (AI exchange 07)":
- app.js: return before adding the `js` class when `window.I18N` is missing; menu closes on focusout and on a click outside the header; the fallback link is the plain address and the full draft URL is kept in `data-draft-url`; the draft is cleared on input and rebuilt on language change.
- style.css: `--field-border` (3.49:1) for inputs and the pressed language button.
- i18n.js (ru): "Активности" changed to "Деятельность"; the DevOps description reworded.
- tests: T-14 reads `data-draft-url`; T-27 uses `bypass_csp`; new tests/serve_local.py serves src/ with the .htaccess headers and the custom 404.
- docs: FR-12 narrowed, 404 description corrected, raw AI logs redacted (model, tools, messages and results kept; local plugin list and paths removed).

## Verification sources
- scripts/verify_review.py before and after the fixes (results quoted above and in docs/05_ai_review.md).
- tests/check_site.py against tests/serve_local.py (real CSP headers, real 404 status) in Chromium, Firefox and WebKit with `--external`: docs/evidence/runs/run7-after-review-three-browsers-csp-external.txt, 25 of 27 pass, the two failures are the open content TODOs.
- TSIS #01 Submission Guide, "Website rules for automated checks", for F-09.
- WCAG 2.1 SC 1.4.11 Non-text Contrast (https://www.w3.org/TR/WCAG21/#non-text-contrast) for F-05.
- InfinityFree forum: "Browser Security System - Features and Limitations" for F-03; "How to renew free ssl certificate?" (https://forum.infinityfree.com/t/how-to-renew-free-ssl-certificate/111643) for F-12: free subdomains get SSL by default and it is renewed by the host (to be confirmed in the control panel when the account exists).
