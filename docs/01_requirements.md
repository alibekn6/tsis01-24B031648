# Requirements baseline

Task T1. Written before any code was generated. The full list with stable IDs is in [requirements.csv](requirements.csv): 13 FR, 8 NFR, 11 US and 15 AC, split into two iterations. The first draft (11 FR, 10 US, 12 AC) was reviewed in AI exchange 01 ([ai/exchange-01.md](../ai/exchange-01.md)); FR-12, US-11, AC-13, AC-14 and AC-15 and several rewordings came from that review.

## Target audience

| Audience | What they need from the site |
| --- | --- |
| KBTU teachers (graders) | Find education, subjects, projects and plans quickly; check the three languages |
| Classmates and other students | Compare subjects and projects, find a way to get in touch |
| Recruiters and internship mentors in Kazakhstan | A short professional profile, links to real code, a contact method |
| Kazakh- and Russian-speaking family and friends | Read the same content in their own language |

## User goals

1. Understand who the student is in under a minute (home intro).
2. Read the site in Kazakh, Russian or English and switch at any time.
3. See education, completed subjects, activities, projects and plans.
4. Open real projects on GitHub.
5. Contact the student without the site exposing a phone number or address.
6. Use the site on a phone as easily as on a laptop.

## Scope

In scope:

- A static personal website (HTML, CSS, vanilla JavaScript) with the sections intro, education, subjects, activities, projects, plans, contact and privacy (`data-section` markers), plus a 404 page.
- Full Kazakh, Russian and English versions of all text, navigation labels, buttons, form validation messages, page titles and meta descriptions.
- A contact form with client-side validation in the current language.
- Hosting on InfinityFree with a free subdomain over HTTPS.
- Engineering evidence: requirements, design, UML, tests, AI exchanges, agentic review, deployment and reflection.

## Constraints

- Free tools only: InfinityFree hosting and subdomain, no paid domain, no paid AI subscription.
- AI coding assistant: Claude Code (Anthropic), used inside its included plan limits.
- InfinityFree serves static files and PHP from `htdocs`, has no shell or build step, severely restricts PHP `mail()` on free accounts and offers no SMTP service, and runs a mandatory JavaScript/cookie anti-bot check; the site must work as uploaded files with no server-side mail.
- Deadline: 6 December 2026, 23:59 (UTC+5).
- Public repository: no secrets, no private data, including in commit history.
- Automated grading script: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section` markers, `<html lang>` switching, UTF-8, viewport meta, meaningful titles, alt text, no horizontal scroll at 375 px.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | The AI tool invents achievements, subjects or projects that are not true | High | High | Every fact comes from the content inventory (docs/02); generated text is checked line by line against it |
| RK-02 | Machine translation gives wrong or unnatural Kazakh | Medium | High | The student reviews every Kazakh and Russian string; terminology table kept in AGENTS.md |
| RK-03 | Oversharing personal data in a public site and a public repository | Medium | High | Public/private/omitted classification before writing content; no phone, address, grades or documents |
| RK-04 | InfinityFree HTTPS certificate not active or mixed content | Medium | High | Check the certificate in the control panel right after creating the subdomain, force HTTPS in .htaccess, use only relative or https:// URLs |
| RK-05 | Free AI plan limits run out before the deadline | Medium | Medium | Prompts carry full context (requirements, repo map) so that each exchange produces usable output |
| RK-06 | Layout breaks on small screens or with long Kazakh words | Medium | Medium | Test at 320 / 375 / 768 / 1280 px in every language; `overflow-wrap: anywhere` on long words |
| RK-07 | Contact form used for spam | Low | Low | No server storage; the form only opens the visitor's own mail client |
| RK-08 | InfinityFree free hosting answers the first request with a JavaScript anti-bot check that sets its own cookie; this can confuse link checkers and contradicts a "no cookies" claim | High | Medium | Privacy statement separates the site (no cookies) from the host (anti-bot cookie); hosted tests run in a real browser |
| RK-09 | Account, subdomain or free SSL certificate setup takes hours close to the deadline | Medium | High | Create the account and request the certificate as early as possible; keep the site fully testable locally |
| RK-10 | Facts still marked TODO block the content | High | High | Placeholders were visible TODO markers listed in docs/02. Closed on 6 December 2026: the facts were entered; study plans were not provided and were left out instead of invented |

## Exclusions

- No login or private area (`has_auth: false`); no private photos or documents are published anywhere.
- No blog, CMS, database, comments or analytics.
- No paid custom domain.
- No grades, transcripts, certificates as files, phone number or home address.
- No languages beyond kk, ru, en and the optional zh in this release. (Until 6 December this line excluded every additional language; Chinese was added on that day as FR-13.)

## Backlog and iterations

Priorities use MoSCoW-style levels from requirements.csv (high = must, medium = should, low = could).

| Rank | Item | Requirements | Priority | Iteration | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Page skeleton with semantic sections, data-section markers and metadata | FR-02, FR-03, FR-04, FR-10, FR-12 | high | 1 | done |
| 2 | Language switcher, dictionary file, html lang, localStorage | FR-01, NFR-02, NFR-07, NFR-08 | high | 1 | done |
| 3 | Responsive layout and mobile menu | FR-10, NFR-01 | high | 1 | done |
| 4 | Accessibility basics: skip link, focus, alt text, contrast | NFR-03 | high | 1 | done |
| 5 | Projects with public links (own public repositories only) | FR-06, NFR-05 | high | 2 | done |
| 6 | Contact form with validation in three languages | FR-08 | high | 2 | done |
| 7 | Activities, plans and privacy sections | FR-05, FR-07, FR-09, NFR-04 | high | 2 | done, with one gap: no study plans (FR-07), because none were provided |
| 8 | 404 page | FR-11 | low | 2 | done |
| 9 | Performance and security pass (.htaccess, HTTPS, headers) | NFR-05, NFR-06, AC-14 | high | 2 | done; redirect and headers confirmed on the host, Lighthouse only local |
| 10 | Deployment to InfinityFree and hosted tests | Task T8 | high | 2 | done on 6 December (Chromium only, see docs/06) |
| 11 | Optional fourth language: Simplified Chinese | FR-13 | low | 2 | done (AI translation, AI exchange 08; no review by a Chinese speaker) |

**Iteration 1 (5 December 2026):** structure, language switching, responsive layout and accessibility basics. Goal: a local version that passes the automated marker checks.

**Iteration 2 (5-6 December 2026):** remaining content sections, contact form, 404, security and performance pass, agentic review fixes, deployment and hosted tests.

Changes between the iterations that were not in the first plan: the complete visual redesign in a dark Linear-inspired style (my decision after seeing the first version, AI exchange 04), the fix for enlarged text (D-03 ... D-05) and the nine changes that came out of the agentic review (docs/05_ai_review.md). On 6 December the placeholders were replaced with my real facts, two subjects were added (Introduction to Machine Learning, Blockchain), and the achievements and study-plan blocks were removed because I had nothing ready to put there; the achievements block came back the same evening with one real item, my work as an engineer at a startup. The same day I added Simplified Chinese as an optional fourth language (FR-13), which the assignment encourages; it has no acceptance criterion of its own and is covered by extending the language checks of AC-01, AC-02, AC-05, AC-07, AC-09 and AC-11 to `zh`.

What changed after each supervision checkpoint is recorded in [08_checkpoints.md](08_checkpoints.md).
