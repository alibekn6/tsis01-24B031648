# Testing, security and quality

Task T6. All results are in [tests.csv](tests.csv): 42 executed tests, each with its acceptance criterion, steps, expected and actual result, date, evidence and fix. Every AC-01 ... AC-15 has at least one test. **Status on 6 December 2026: 41 PASS, 1 FAIL.** The FAIL row is T-42, a privacy question in the test with another person. T-37, the complete run on the hosted site, passed in its final run (27 of 27 in three browsers) after two earlier runs that were limited by DNS propagation (24 and 25 of 27). Until 6 December two tests (T-08, T-25) were reported as FAIL because the personal content was still placeholders (defects D-01, D-02); they pass since the real facts were entered. The other rows are the local results plus the hosted redirect test T-23. Hosted run T-37: 24 of 27 checks passed in Chromium on https://alibekkk.freedev.app (details and the DNS limitation in [06_deployment.md](06_deployment.md)). The test with another person was done in a short remote form (below).

## Automated checks

- **Script:** [tests/check_site.py](../tests/check_site.py), 27 checks (T-01 ... T-27) written by the AI agent in exchange 03 and extended in exchange 05, run by me. Python + Playwright, real browsers.
- **Final local run:** Chromium, Firefox and WebKit, with `--external` (every external link requested), against [tests/serve_local.py](../tests/serve_local.py), a small server that sends the same security headers as `.htaccess` and answers unknown URLs with the custom 404 page. Log: [evidence/runs/run12-final-three-browsers-csp-external.txt](evidence/runs/run12-final-three-browsers-csp-external.txt). Result: 27 of 27 pass.
- **Fourth language:** when Simplified Chinese was added (AI exchange 08) I extended the language list of the script to `zh`, with hand-written sample strings and privacy keywords in Chinese and two more start-language cases (`zh-CN` browser, `?lang=zh`). The checks can confirm that every key exists, that nothing stays in English, that the layout holds at 320 px with five header controls and that the form messages switch. They cannot judge the quality of the Chinese wording, and no Chinese speaker has read it.
- **T-23** (http to https redirect) cannot run on a local address. The script prints "n/a"; I do not count that as a pass; the T-23 row in tests.csv comes from the hosted run (http://alibekkk.freedev.app/ -> https://alibekkk.freedev.app/?i=1).
- **Earlier runs** (kept as evidence of the history): run1 first version (24/26), run2 after the redesign (24/26), run3 three browsers with external links, run5 after the header fix (25/27), run6 after the refactoring (25/27), run7 after the review fixes (25/27, the last run with placeholders), run8 with the real content in three languages (27/27), run9 with the fourth language (27/27).
- **Lighthouse** (T-36): version 12, mobile, simulated slow 4G, against the local host-like server: performance 100, accessibility 100, best practices 100, SEO 100; first contentful paint 0.9 s; total size 70 KiB ([evidence/lighthouse-local-mobile.json](evidence/lighthouse-local-mobile.json)). No accessibility, best-practice or SEO audit failed; the remaining performance hints are advisory (unminified CSS and JS, compression and cache lifetime, which depend on the server). This is a local measurement; NFR-06 will be measured again on the hosted site.
- **Scripted spot checks** (T-28 ... T-35): [tests/verify_review.py](../tests/verify_review.py) reproduces the review findings before and after the fixes (missing dictionary, menu focus, stale mail draft, border contrast); a pixel comparison of six screenshots before and after the refactoring; the page with JavaScript disabled; the site under its real Content-Security-Policy.

Coverage by category (tests.csv): navigation 5, language 7, responsive 3, links 2, forms 6, accessibility 7, browser compatibility 2, error handling 5, security 2, deployed 3.

What automation cannot judge, and who checks it instead:

| Not automated | Checked by |
| --- | --- |
| Quality and naturalness of the Kazakh and Russian text | Me (native review) and the second tester, tasks M-2 and M-3 |
| A real mail client opening the draft | Manual test M-7 on a phone and a laptop |
| A real phone (touch, real Safari or Chrome on a small screen) | Manual tests M-1 ... M-8 |
| Hosted behaviour: HTTPS redirect, Apache 404 mapping, response headers, the host's anti-bot check | Hosted run after deployment (docs/06) |

## Manual user testing

**Done on 6 December 2026 with one other person, in a short form.** Tester: a friend (not from the course), on his own device, on the hosted site, about three minutes (23:14-23:16, UTC+5). I sent him the tasks of [evidence/manual-test-sheet.md](evidence/manual-test-sheet.md) as a message and he answered in the chat, so I did not watch him and could not ask follow-up questions. His screenshots are not published because they show his name and email address.

| Task | What the tester reported | Result |
| --- | --- | --- |
| M-1 language switching | KK, RU and EN switch and work | PASS (T-38) |
| M-2, M-3 Kazakh and Russian wording | No mistakes or strange phrases noticed | PASS (T-39) |
| M-4 find the previous school | Not reported | not done |
| M-5 open a project and return | Not reported | not done |
| M-6 mobile menu | Not reported; he reached the Contact section, I do not know how | not done |
| M-7 contact form | Empty form: three Kazakh error messages under the fields, nothing sent. Valid input: the Kazakh note with the fallback address appeared | PASS (T-40, T-41) |
| M-8 privacy | "Nothing special, it stores nothing": right about cookies and tracking, but he did not notice that the language choice is stored | FAIL (T-42) |

What this session does not show: the device and browser (he did not say), the wrong-email case on its own, whether the mail app opened, and tasks M-4 to M-6. It is one quick remote check by a friend, not an observed usability test. What I learned from it: the form errors are understood at once, and the privacy section does not make the one stored item (the language) noticeable.

My own manual checks so far (alone, on a laptop, with screenshots): the three languages on desktop 1280 px and mobile 375 px, the opened mobile menu, form errors, the 404 page, the page without JavaScript, text enlarged to 200%. Screenshots: `evidence/final-*.png`, `evidence/defects/`.

## Defects and corrections

| ID | Found by | Defect | Correction | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| D-01 | T-08 (automated) | Education showed TODO instead of the major, year of study and previous school (AC-04 not met) | Facts entered in docs/02, index.html and i18n.js on 6 December | Fixed | run7 log (FAIL), run8 log (PASS) |
| D-02 | T-25 (automated), reading the first output | TODO placeholders in activities, plans and contact; placeholder recipient address in app.js; the first output also stated a "Software Engineering" major, copied from an unconfirmed row (C-02) of my own inventory draft | The unconfirmed major was removed at once (commit "Remove the unconfirmed major...") and from the inventory. On 6 December: hobbies, interests, career plan and the public email entered; the achievements and study-plan blocks removed because I had no content ready; the achievements block was restored later that evening with one real item, the study-plan block stays out (gap against FR-07, see docs/01) | Fixed, with the content gap stated | ai/exchange-02.md; run8 log |
| D-03 | Me, exploratory test | At 320 px with 200% text the page scrolled sideways (scrollWidth 358 > 320) and the name in the header wrapped letter by letter | AI exchange 05: mobile header changed from a rigid grid to wrapping flex; regression check T-27 added | Fixed | evidence/defects/d03-before..., d03-after...; ai/exchange-05.md |
| D-04 | Predicted by the agent in exchange 05, confirmed by me | With 200% text the opened menu ended at 722 px in a 640 px viewport | Mine: `initHeaderOffset()` keeps `--header-offset` equal to the real header height | Fixed | evidence/defects/d04-after-menu-200pct.png |
| D-05 | Agent remark in exchange 05, measured by me | Language buttons only 34x32 px on touch screens | Mine: 44 px height on `pointer: coarse` | Fixed | ai/exchange-05.md |
| D-06 | Review F-04, reproduced (T-28) | If i18n.js fails to load: script error, dead mobile menu, enabled form | app.js returns before adding the `js` class when the dictionary is missing | Fixed | tests.csv T-28 |
| D-07 | Review F-06, reproduced (T-29) | Mobile menu stayed open when focus moved on | Closes on focusout and on a click outside the header | Fixed | tests.csv T-29 |
| D-08 | Review F-07 and F-08, reproduced (T-30) | Fallback link carried a 9401-character mailto: URL and went stale after edits or a language change | Plain-address fallback link; draft cleared on input, rebuilt on language change | Fixed | tests.csv T-30 |
| D-09 | Redesign answer and review F-05, calculated (T-31) | Form field borders 1.18:1 against the page | `--field-border` 3.49:1 | Fixed | tests.csv T-31 |
| D-10 | Review F-11 | The published raw AI logs listed locally installed plugins, local paths and a search pattern with a fragment of a private mailbox name | Logs redacted by the build script; the old copies are removed from the Git history before the repository is published | Fixed | ai/exchange-07.md |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Topic | What is done | How it was checked |
| --- | --- | --- |
| HTTPS | Only relative and `https://` URLs; `.htaccess` redirects http to https (checks both `%{HTTPS}` and `X-Forwarded-Proto` to avoid a loop behind the host's proxy); external links use `rel="noopener noreferrer"` | T-10, T-21, T-22 locally; redirect confirmed on the host (T-23) |
| Security headers | Content-Security-Policy (`default-src 'self'`, no inline scripts or styles, `frame-ancestors 'none'`), `X-Content-Type-Options: nosniff`, `Referrer-Policy` | T-35: site works under these headers in three browsers; the hosted page arrives with all three headers (docs/06) |
| Input validation | Name, email and message are validated in the browser; text reaches the page only through `textContent`; the mailto: URL is built with `encodeURIComponent` and a constant recipient, so line breaks or `&` cannot add headers | T-12, T-13, T-14 (Kazakh letters, `&`, `%`, `#`, line break); review exchange 07 found no XSS or injection path |
| URL and storage input | `?lang=` and the stored language are accepted only if they are kk, ru or en; storage access is wrapped in try/catch | T-06, T-07 |
| Secrets | None exist in the project: no API keys, no database, no server-side code. Hosting and GitHub passwords are never written to the repository | Search of the repository for local paths, mailbox names and tokens before every commit of logs; review F-11 led to redacted AI logs |
| Authentication | Not used (`has_auth: false`); no private area, so no private content is stored anywhere on the site | - |
| Graceful failure | No JavaScript: English content, working anchors, disabled form (T-34). Dictionary fails to load: same safe mode (T-28). Missing key: old text plus one console warning (T-33). Blocked or invalid localStorage: browser language or English (T-07). Unknown URL: custom 404 with a link home (T-20) | Tests named in the left cell |
| Backup | The Git repository is the source of truth (local clone plus GitHub); the hosted copy is only an upload of `src/` and can be restored from tag `v1.0` at any time | - |
