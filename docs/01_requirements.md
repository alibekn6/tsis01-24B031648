# Requirements baseline

Task T1. Written before any code was generated. The full list with stable IDs is in [requirements.csv](requirements.csv): 11 FR, 8 NFR, 10 US and 12 AC, split into two iterations.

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
- InfinityFree serves static files and PHP from `htdocs`, has no shell or build step, and blocks outgoing mail from PHP on free accounts, so the site must work as uploaded files with no server-side mail.
- Deadline: 6 December 2026, 23:59 (UTC+5).
- Public repository: no secrets, no private data, including in commit history.
- Automated grading script: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section` markers, `<html lang>` switching, UTF-8, viewport meta, meaningful titles, alt text, no horizontal scroll at 375 px.

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | The AI tool invents achievements, subjects or projects that are not true | High | High | Every fact comes from the content inventory (docs/02); generated text is checked line by line against it |
| RK-02 | Machine translation gives wrong or unnatural Kazakh | Medium | High | The student reviews every Kazakh and Russian string; terminology table kept in AGENTS.md |
| RK-03 | Oversharing personal data in a public site and a public repository | Medium | High | Public/private/omitted classification before writing content; no phone, address, grades or documents |
| RK-04 | InfinityFree HTTPS certificate not issued or mixed content | Medium | High | Issue the free certificate in the control panel, force HTTPS in .htaccess, use only relative or https:// URLs |
| RK-05 | Free AI plan limits run out before the deadline | Medium | Medium | Prompts carry full context (requirements, repo map) so that each exchange produces usable output |
| RK-06 | Layout breaks on small screens or with long Kazakh words | Medium | Medium | Test at 320 / 375 / 768 / 1280 px in every language; `overflow-wrap: anywhere` on long words |
| RK-07 | Contact form used for spam | Low | Low | No server storage; the form only opens the visitor's own mail client |

## Exclusions

- No login or private area (`has_auth: false`); no private photos or documents are published anywhere.
- No blog, CMS, database, comments or analytics.
- No paid custom domain.
- No grades, transcripts, certificates as files, phone number or home address.
- No languages beyond kk, ru and en in this release.

## Backlog and iterations

Priorities use MoSCoW-style levels from requirements.csv (high = must, medium = should, low = could).

| Rank | Item | Requirements | Priority | Iteration | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Page skeleton with semantic sections and data-section markers | FR-02, FR-03, FR-04, FR-10 | high | 1 | planned |
| 2 | Language switcher, dictionary file, html lang, localStorage | FR-01, NFR-02, NFR-07, NFR-08 | high | 1 | planned |
| 3 | Responsive layout and mobile menu | FR-10, NFR-01 | high | 1 | planned |
| 4 | Accessibility basics: skip link, focus, alt text, contrast | NFR-03 | high | 1 | planned |
| 5 | Projects with public links | FR-06, NFR-05 | high | 2 | planned |
| 6 | Contact form with validation in three languages | FR-08 | high | 2 | planned |
| 7 | Activities, plans and privacy sections | FR-05, FR-07, FR-09, NFR-04 | medium | 2 | planned |
| 8 | 404 page | FR-11 | low | 2 | planned |
| 9 | Performance and security pass (.htaccess, HTTPS, headers) | NFR-05, NFR-06 | medium | 2 | planned |
| 10 | Deployment to InfinityFree and hosted tests | Task T8 | high | 2 | planned |

**Iteration 1 (5 December 2026):** structure, language switching, responsive layout and accessibility basics. Goal: a local version that passes the automated marker checks.

**Iteration 2 (5-6 December 2026):** remaining content sections, contact form, 404, security and performance pass, agentic review fixes, deployment and hosted tests.

What changed after each supervision checkpoint is recorded in [08_checkpoints.md](08_checkpoints.md).
