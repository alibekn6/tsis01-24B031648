# AI workflow and agentic review

Task T7. Eight AI exchanges are preserved in [ai/](../ai/) with the exact prompt, the complete final response, what I used, the problems I found, my changes and the verification sources. Tool: Claude Code 2.1.337 in headless mode (`claude -p`), model claude-sonnet-5-5, on 5 and 6 December 2026.

| # | Stage | What I asked for | Result |
| --- | --- | --- | --- |
| 01 | planning | Review of the draft requirements against the assignment rules | 5 new requirement items, 13 rewordings, 3 new risks |
| 02 | implementation | First version of the site from requirements, inventory, design and wireframes (the initial prompt) | 7 files; one unconfirmed claim (copied from my own inventory draft) removed by me |
| 03 | testing | A Playwright test script that traces to AC-01 ... AC-15 | tests/check_site.py, 26 checks |
| 04 | implementation | Visual redesign in a dark Linear-inspired style, behaviour unchanged | New style.css; tests unchanged (24/26) |
| 05 | debugging | Root cause and fix of the header overflow with enlarged text (D-03) | CSS fix, regression check T-27, a second defect predicted |
| 06 | refactoring | app.js in named parts, missing-key warning, no visible change | Pixel-identical screenshots, tests unchanged |
| 07 | review | Independent review: requirements, security, accessibility, maintainability, translations | 12 findings, decided below |
| 08 | implementation | Simplified Chinese as an optional fourth language: dictionary, button, language list | 92 keys in `zh`, one button in two pages, one line in app.js; tests extended by me, 27/27 |

## Context given to the agent

I did not rely on short prompts. Every exchange named the files to read and carried the constraints that matter for that step:

- **Requirements:** `docs/requirements.csv` (stable IDs) and, in exchange 01, the assignment rules copied into the prompt.
- **Repository map and conventions:** `AGENTS.md` (scope, commands, conventions, acceptance criteria) and the exact list of files the agent may create or must not touch.
- **Allowed facts:** `docs/02_content_privacy.md` as the only source of personal content, with the instruction to leave a visible `TODO:` instead of inventing anything.
- **Design:** `docs/03_design.md` and the two wireframes; for the redesign, an explicit design direction and a list of attributes that must not change.
- **Evidence for debugging:** exact steps, expected and actual values, measurements and a screenshot.
- **Limits on the agent:** read-only tools for planning and review (Read, Glob, Grep); Read, Write and Edit for the other stages; no shell in any exchange, so every result was run and checked by me.
- **Output format:** each prompt said what the reply must contain (tables, IDs, what was verified and what was guessed).

## Review findings

The review is AI exchange 07 ([ai/exchange-07.md](../ai/exchange-07.md)); the agent's IDs F-01 ... F-12 map to R-01 ... R-12 here. I checked every finding myself before deciding; the reproduction script is [tests/verify_review.py](../tests/verify_review.py). Totals: 8 accepted, 2 corrected, 2 rejected.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Required content (major, year, school, achievements, hobbies, plans, public email) is still TODO; do not release until it is filled in and the hosted checks are run | accepted | True: FR-03, FR-05, FR-07, FR-08 and AC-04 were not met while placeholders remained. On 6 December I entered the major, year, school, hobbies, career plan and public email; I had no achievements or study plans ready, so those two blocks were removed instead of filled; the achievements block returned later that evening with one real item. The hosted checks are still open | T-08 and T-25: FAIL in run7, PASS in run8 (docs/evidence/runs/); defects D-01, D-02 in docs/04_testing.md; open items in docs/06_deployment.md |
| R-02 | "DevOps (fall 2026)" may not be a completed subject; items marked TO CONFIRM are published | accepted | The requirement says completed subjects. On 6 December I confirmed nFactorial 2025 and the project list and added two subjects; DevOps keeps its term in the title so that it is not presented as an older course | docs/02_content_privacy.md (C-07, C-08, C-11); src/index.html subjects section; test T-09 (8 subjects) |
| R-03 | The Content-Security-Policy may block the host's anti-bot page; test T-27 injects an inline style that the policy blocks; the redirect depends on the proxy | accepted | The T-27 part was confirmed: under the real headers the injected style was blocked ("violates ... style-src 'self'"). The anti-bot part cannot be tested before deployment and stays an open hosted check | tests/serve_local.py (new); `bypass_csp=True` in tests/check_site.py; test T-35; hosted check listed in docs/06_deployment.md |
| R-04 | If i18n.js fails to load, `t()` throws: no mobile menu, but the form is enabled | accepted | Reproduced: page error, menu button dead, submit enabled | src/assets/app.js (`if (!window.I18N) return;` before the `js` class); test T-28; defect D-06 |
| R-05 | Input borders are about 1.2:1 against the page; WCAG 1.4.11 needs 3:1; pressed language button is faint | accepted | Calculated 1.18:1 with the WCAG formula; the redesign answer had warned about it too | src/assets/style.css `--field-border` (3.49:1); test T-31; defect D-09 |
| R-06 | The mobile menu stays open when focus leaves it | accepted | Reproduced: `aria-expanded` stayed `true` after Tab. The guess that the focused element is hidden was not confirmed (it was below the panel), but an open panel over the page is still wrong | src/assets/app.js (`focusout` and outside-click handlers); test T-29; defect D-07 |
| R-07 | A long Cyrillic message makes a mailto: URL of about 9,000 characters; lower `maxlength` or add a "copy message" button | corrected | The problem is real (9401 characters measured), but lowering the limit to what every mail client accepts would allow only about 300 Cyrillic letters, and a copy button adds clipboard code. Instead the fallback link is now the plain address (26 characters with the real address) and the note already tells the visitor to write to it if the draft did not open | src/assets/app.js (`noteAddress.href = "mailto:" + recipient`, draft kept in `data-draft-url`); tests T-14, T-30; defect D-08 |
| R-08 | The draft link goes stale after editing a field or switching language; clear it on every input and language change | accepted | Reproduced: old message and Russian subject after switching to English. Applied as suggested for input; on a language change the draft is rebuilt in the new language instead of cleared, so the note stays visible | src/assets/app.js (input listener, `language.onChange`); test T-30 |
| R-09 | 404.html has no `data-testid="menu"`; add the menu with `/#section` links, or narrow FR-12 | rejected | The grading rule asks for the menu marker only "if they [the language buttons] sit in a mobile menu". On 404.html the three buttons are always in the header and the page has no sections, so a menu would be an empty control. Only the documentation mismatch was real and was fixed | Submission Guide, "Website rules for automated checks"; FR-12 reworded in docs/requirements.csv; 404 description corrected in docs/03_design.md; test T-02 passes |
| R-10 | Translation remarks: "Активности" is a calque; Russian DevOps sentence; Kazakh "Docker бейнелері"; Russian title differs from kk and en; `form.name` is "full name" only in Kazakh | corrected | Two remarks were right and applied: "Деятельность" and a reworded DevOps sentence. The others I decided differently: "Аты-жөні" is the usual Kazakh form label for a name; the Russian title avoids a gendered word on purpose; the Kazakh Docker term goes to my own native-speaker review with the manual test (M-2) | src/assets/i18n.js (ru: `nav.activities`, `activities.heading`, `subjects.devops.text`); test T-04 still passes; manual task M-2 |
| R-11 | The published raw AI logs contain local paths and the list of installed plugins | accepted | Confirmed, and I found more than the agent reported: its own search pattern contained a fragment of a private mailbox name | Logs in docs/evidence/ai-raw/ are now redacted (model, tools, messages, results kept); old copies removed from Git history before publishing; defect D-10 |
| R-12 | Add `Strict-Transport-Security` with a short max-age | rejected | On a free InfinityFree subdomain the certificate is issued and renewed by the host, not by me. HSTS is remembered by browsers and cannot be recalled; if the host's certificate lapses, returning visitors would be locked out instead of seeing a warning. The redirect in `.htaccess` is enough for this site | src/.htaccess unchanged; InfinityFree forum "How to renew free ssl certificate?"; redirect test T-23 planned for the hosted run |

What the review confirmed as sound, and I kept: one dictionary with identical keys, `textContent` only, validated `?lang=` and storage values, constant mailto: recipient with encoded fields, skip link and visible focus, reduced-motion and print rules, no third-party scripts or fonts.
