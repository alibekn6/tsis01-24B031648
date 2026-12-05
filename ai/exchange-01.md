---
id: 1
date: 2026-12-05
tool: Claude Code 2.1.337 (headless mode, claude -p)
model: claude-sonnet-5-5
stage: planning
---
## Prompt summary
Planning review of the draft requirements before any code was generated. The agent read docs/requirements.csv, docs/01_requirements.md, docs/02_content_privacy.md and AGENTS.md (context engineering: the files themselves plus the four assignment rules copied into the prompt) and checked them for gaps, untestable criteria, missed risks and a test plan. Read-only tools only (Read, Glob, Grep).

## Exact prompt
Sent on 2026-12-05 22:43:44+0500 (UTC+5) from the repository root.

```text
You are my planning partner for a university assignment (KBTU, Software Engineering, TSIS #01): a vibe-coded personal website in Kazakh, Russian and English, hosted on InfinityFree over HTTPS. I have not generated any code yet.

Context. Read these files in the current repository:
- docs/requirements.csv: my draft requirements (FR, NFR, US, AC, with priority and iteration)
- docs/01_requirements.md: audience, goals, scope, constraints, risks, exclusions, backlog
- docs/02_content_privacy.md: content inventory and public/private/omitted classification
- AGENTS.md: conventions for the code

Assignment rules to check the draft against:
1. At least 8 FR and 6 NFR, covering responsiveness, usability, accessibility, privacy, security, performance and maintainability; at least 6 user stories with Given / When / Then acceptance criteria; stable IDs; at least 2 iterations; a prioritized backlog.
2. Required content: home intro with a clear language selector; education (KBTU, major, previous high school); completed subjects with accurate descriptions; hobbies, achievements, extracurricular activities; projects with links only when safe; future plans; contact and a short privacy statement; accessible navigation, meaningful titles, alt text, responsive layout.
3. Automated grading script: data-testid lang-kk / lang-ru / lang-en on every main page (mobile menu button data-testid="menu"); switching language changes <html lang>; data-section markers intro, education, subjects, activities, projects, plans, contact, privacy; meta charset utf-8, viewport meta, meaningful <title>; alt text on every image; no horizontal scroll at 375 px; HTTPS only, no broken links or insecure assets.
4. Testing: at least 12 executed tests covering navigation, three-language switching, responsive layouts, links, forms, accessibility, browser compatibility, error handling and deployed-site checks; every AC must map to at least one test.

Task: review the draft as a planning partner. Do not edit any file.

Reply with:
A. Gaps: requirements or AC that are missing for the rules above (cite the rule number).
B. Problems in existing items: ambiguous or untestable wording, wrong parent links, priority mistakes (cite IDs).
C. Risks I missed.
D. A proposed test list (at least 12 tests) mapped to AC IDs and to the categories of rule 4.
E. Your top 3 recommended changes, in order.

Keep it under 700 words and use tables where they help.
```

## Complete response
Tool calls made by the agent (5 turns):

- Read: docs/requirements.csv
- Read: docs/01_requirements.md
- Read: docs/02_content_privacy.md
- Read: AGENTS.md

Final answer, verbatim (quoted so that its own headings stay inside this section; the only edit is that my home directory path is shortened to `~`):

> # Review of the draft (no files edited)
>
> Rule 1's counts pass (11 FR, 8 NFR, 10 US, 12 AC, 2 iterations). The main weaknesses are testability and two hosting/contact assumptions.
>
> ## A. Gaps
>
> | Rule | Missing | Suggested addition |
> |---|---|---|
> | 3 | `data-testid` and `data-section` appear in the docs and AGENTS.md, but in no FR or AC | FR + AC listing all markers |
> | 3 | No AC for charset, viewport, meaningful title per language, or alt text | One page-quality AC |
> | 3 | No AC for HTTPS only, no broken links, no insecure assets (AC-06 covers project links only) | AC under a new visitor story |
> | 2 | "Links only when safe": FR-06 expects a repository link for each project | Define "safe" (public, own, no secrets or others' data); otherwise show no link |
> | 2 | FR-02, FR-05, FR-07, FR-10 have no story or AC | Add at least section-content and desktop-navigation AC |
> | 2 | Intro AC doesn't require a clear language selector | AC: selector visible on first view, current language indicated |
> | 1, 4 | No AC for security, performance or maintainability (not strictly required, but otherwise hard to evidence) | One measurable AC each |
> | 4 | Undefined behaviour: first-visit language, invalid or blocked `localStorage`, JavaScript off | Add to FR-01 with an error-handling AC |
>
> ## B. Problems in existing items
>
> | IDs | Problem | Fix |
> |---|---|---|
> | FR-08, AC-08, C-13 | A `mailto:` form needs a recipient, but the email is TODO. Publishing it exposes it to scrapers. | Decide on a dedicated public address now |
> | AC-08 | The site can't verify that a mail client opened or anything was sent | "A `mailto:` URL with encoded fields is triggered; the message says a draft was prepared, with a fallback" |
> | AC-07 | Empty or invalid message not covered | Cover all three fields |
> | NFR-02, AC-09 | "One click" conflicts with a language button inside the mobile menu | Keep KK/RU/EN always visible in the header |
> | US-02, FR-01 | Persistence is in the story and NFR-04, not in the parent FR | Add it to FR-01 |
> | AC-01, AC-02 | "All text" fails on names, GitHub, Java, etc. | List exceptions; include meta description |
> | AC-04, FR-03 | "Moves to" is vague; year of study isn't checked | "Heading is in the viewport"; add year |
> | AC-05 | Doesn't test accuracy | "Matches inventory C-07" |
> | NFR-01, AC-09 | 320–1920 px claimed, only 375 px accepted | Add 320, 768, 1920 |
> | NFR-06, NFR-08 | "4G" and "current" browsers are undefined | Name a throttling profile and browser versions |
> | FR-05, FR-07 | Medium, but required by rules 2 and 3 | High |
> | FR-09, AC-11, backlog 7 | FR high, story/AC and backlog medium | Make all high |
> | NFR-05, backlog 9 | High in CSV, medium in backlog | High |
> | US-08, AC-10, NFR-03 | Medium/iteration 2 under a high/iteration 1 parent | Align |
> | NFR-05, AGENTS.md | `noopener` vs `noopener noreferrer` | Use the latter |
> | 02_content_privacy | Says the docs/05 review "looked for" claims, although no code exists yet | Use future tense until done |
>
> US-07 and US-08 having NFR parents is reasonable.
>
> ## C. Missed risks
>
> | Risk | Mitigation |
> |---|---|
> | InfinityFree's free tier typically serves a JavaScript anti-bot check that sets a cookie. This may break "no cookies" claims, link checkers or the grader. | Deploy a stub today; reword NFR-04, FR-09, AC-11 to separate site and host behaviour |
> | Subdomain or SSL setup takes hours, close to the 6 Dec deadline | Set up today |
> | TODO facts (major, school, achievements, hobbies, plans) and TO CONFIRM items block content | Resolve before generation |
> | 404 page assets break on nested URLs | Use root-relative paths |
> | Filename case works on macOS but fails on the host | Lowercase names |
> | Cached old JS or translations after upload | Version query on assets |
>
> ## D. Proposed tests
>
> | Test | Check | AC | Category |
> |---|---|---|---|
> | T-01 | KK translates text, title, meta, `lang` | 01 | Language |
> | T-02 | KK→RU→EN without reload | 02 | Language |
> | T-03 | RU persists after reload/reopen | 03 | Language |
> | T-04 | Education link and facts | 04 | Navigation |
> | T-05 | Subjects match inventory in three languages | 05 | Content, language |
> | T-06 | Project links: HTTPS, new tab, no 404 | 06 | Links |
> | T-07 | Empty/invalid fields, each language | 07 | Forms, errors |
> | T-08 | Valid input with Kazakh letters, `&`, line breaks | 08 | Forms |
> | T-09 | 320/375/768/1920 px, mobile menu | 09 | Responsive |
> | T-10 | Keyboard, skip link, focus | 10 | Accessibility |
> | T-11 | Privacy text compared with observed storage | 11 | Privacy, language |
> | T-12 | Hosted nested missing URL | 12 | Errors, deployed |
> | T-13 | Chrome, Firefox, Safari, iOS: switching and glyphs | 01, 02, 09 | Compatibility |
> | T-14 | Hosted HTTPS redirect, mixed content, all links | 06 + new | Deployed, links |
> | T-15 | Markers, meta, alt, contrast | new | Accessibility |
>
> ## E. Top 3 changes
>
> 1. **De-risk hosting and contact today:** deploy a stub over HTTPS, observe cookies and grader behaviour, and choose the contact address.
> 2. **Add the missing AC** for grader markers, page metadata, HTTPS/links and language fallback; keep language buttons always visible.
> 3. **Close content TODOs and align priorities**, making all required content high.

The machine log of this exchange (every message, tool call and tool result; local machine details removed) is in [docs/evidence/ai-raw/exchange-01.jsonl](../docs/evidence/ai-raw/exchange-01.jsonl).

## Output used
- Section A (gaps): added FR-12 (grader markers and metadata), US-11, AC-13 (markers, meta, alt text on both pages), AC-14 (HTTPS redirect, no broken links, no http:// assets) and AC-15 (first-visit language and blocked localStorage).
- Section B (problems): reworded FR-01, AC-01 (proper names stay untranslated), AC-04 (heading in viewport, year of study), AC-05 (matches inventory C-07), AC-07 (all three fields), AC-08 (the site can only open a mailto: draft, not confirm sending), AC-09 (320/375/768 px), NFR-05 (`noopener noreferrer`), NFR-06 (measurable Lighthouse target), NFR-08 (named browsers); raised FR-05, FR-07, US-08, US-09, AC-10, AC-11 to high; fixed the future tense in docs/02.
- NFR-02 conflict: the KK / RU / EN buttons now stay in the header at every width; only section links go into the mobile menu (docs/03, AGENTS.md, mobile wireframe).
- Section C (risks): added RK-08 (InfinityFree anti-bot cookie), RK-09 (hosting setup time), RK-10 (TODO facts); lowercase file names, root-relative paths in 404.html and `?v=` cache busting went into AGENTS.md and docs/03.
- Section D: the test list was used as the starting point for docs/tests.csv.

## Problems found
- The advice "deploy a stub today" could not be followed on 5 December: the work was kept local until the student creates the InfinityFree account. Recorded as risk RK-09 instead.
- The claim about InfinityFree's JavaScript anti-bot check was stated as "typically"; it had to be verified against InfinityFree's own documentation before it went into the privacy statement.
- T-08 in the proposed test list checks that the mail client opened, which the site cannot observe; the test was narrowed to "a correct mailto: URL is produced".
- The answer did not notice that US-07 has an NFR parent while the template example uses FR parents; it said this was reasonable, and it was kept.

## Changes made
Commit "Apply planning review: new markers/HTTPS criteria, priorities, always-visible language buttons" changed docs/requirements.csv, docs/01_requirements.md, docs/02_content_privacy.md, docs/03_design.md, docs/diagrams/wireframe-mobile.svg and AGENTS.md.

## Verification sources
- TSIS #01 Submission Guide (website rules for automated checks, file formats) and the Lesson 14 slides (tasks T1 and T6), compared line by line with the reworded criteria.
- InfinityFree forum, staff article "Browser Security System - Features and Limitations" (https://forum.infinityfree.com/t/browser-security-system-features-and-limitations/49353): the check is mandatory on free accounts, sets a test cookie (`__test`) and blocks clients that cannot run JavaScript. This confirmed the agent's claim, so RK-08 was added.
- InfinityFree forum, "Sending email from your website (PHP mail)" (https://forum.infinityfree.com/t/sending-email-from-your-website-php-mail/49242): PHP mail() is severely restricted on free hosting and no SMTP service is offered, which supports design decision D-03 (mailto: form).
- WCAG 2.1 (https://www.w3.org/TR/WCAG21/), success criteria 1.1.1, 1.4.3, 2.1.1, 2.4.1 and 2.4.7, for the wording of NFR-03 and AC-10.
