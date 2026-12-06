# Content, privacy and ethics

Task T2. This file is the single source of facts for the website. A fact that is not listed here must not appear on the site. Status on 6 December 2026: the personal facts below were entered by the student on that day. One kind of content was not provided and is therefore left out of the site instead of being invented: study plans (part of C-12).

## Content inventory (kk, ru, en)

Every text item exists in the three required languages in `src/assets/i18n.js` (same key in `kk`, `ru`, `en`). Since 6 December 2026 the same keys also exist in Simplified Chinese (`zh`), an optional fourth language: it was translated from the English text by the AI agent (ai/exchange-08.md), I checked the key set, the facts and the layout with the tests, but the wording has not been reviewed by a Chinese speaker. The English text is written first, the Russian and Kazakh versions are translated with AI help and then reviewed by the student.

| # | Item | Section | kk | ru | en | Source | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | Full name: Anuarbek Alibek | intro | yes | yes | yes | Student | Student |
| C-02 | Role line: Information Systems, 3rd year, KBTU, Almaty; self-description in the student's own words: "engineer building tools that help large companies run better" (an earlier draft of this row said "Software Engineering student" before the major was confirmed, see ai/exchange-02.md) | intro | yes | yes | yes | Student | Student |
| C-03 | Short introduction paragraph | intro | yes | yes | yes | Written by the student with AI help | Student |
| C-04 | University: Kazakh-British Technical University (KBTU), admitted 2024 (ID prefix 24B) | education | yes | yes | yes | Student | Student |
| C-05 | Major: Information Systems; year of study: 3rd year (fall 2026) | education | yes | yes | yes | Student, 6 December 2026 | Student |
| C-06 | Previous high school (name and city only): Specialized School No. 178, Almaty | education | yes | yes | yes | Student, 6 December 2026 | Student |
| C-07 | Subjects with one-sentence descriptions: Programming Principles 2 (Python), Object-Oriented Programming and Design (Java), Algorithms and Data Structures (C++), Computer Networks, DevOps (shown with its term, fall 2026), AI-Driven Software Engineering, Introduction to Machine Learning, Blockchain | subjects | yes | yes | yes | Course repositories on github.com/alibekn6 (pp2, OOP, ads25, networks, devops); Introduction to Machine Learning and Blockchain added by the student on 6 December 2026 | Student |
| C-08 | Extracurricular: nFactorial Incubator 2025 (confirmed by the student); system architecture work outside classes | activities | yes | yes | yes | Student; repositories nfactorial25hw, flashcards-master | Student |
| C-09 | Achievement: alongside the studies, work as an engineer at a startup, building products that make large organizations more efficient (the employer is not named) | activities | yes | yes | yes | Student, 6 December 2026 | Student |
| C-10 | Technical interests: computer science in depth, infrastructure and system design (how processors and memory work, algorithms). Hobbies: skiing, hybrid athlete training, marathon running. Other interests: defence technology, air defence, Formula 1, aerodynamics, aerospace engineering | activities | yes | yes | yes | Student, 6 December 2026 | Student |
| C-11 | Projects: booking-service, devsecops-pipeline, pg-10m-loadtest, chaat (client + API), sezinis-algo, micrograd-notes (list confirmed by the student) | projects | yes | yes | yes | Public repositories on github.com/alibekn6, descriptions taken from each README/description | Student |
| C-12 | Goal, in the student's own words: to solve world-scale problems through engineering (building tools for large companies is current work, stated in the intro, not a plan). Study plans: not provided for v1.0, left out | plans | yes | yes | yes | Student, 6 December 2026 | Student |
| C-13 | Contact: GitHub profile link, the public email address al_anuarbek@kbtu.kz and a contact form that opens the visitor's mail client | contact | yes | yes | yes | Student, 6 December 2026 | Student |
| C-14 | Privacy statement | privacy | yes | yes | yes | Written for this site | Student |
| C-15 | Navigation labels, buttons, form labels, validation messages, page titles, meta descriptions, 404 text | all | yes | yes | yes | Written for this site | Student |
| C-16 | Portrait photo: none; a monogram "AA" made in CSS is used instead | intro | label in 3 languages | | | Own CSS | Student |
| C-17 | Icons: none from icon packs; simple inline SVG drawn for this site | all | aria-hidden | | | Own SVG | Student |
| C-18 | Fonts: system font stack, no web fonts downloaded | all | - | - | - | Operating system fonts | - |

No certificates, diplomas or other documents are published. No photograph or information about another person is used, so no permissions were needed (see below).

## Public / private / omitted

| Personal detail | Class | Reason |
| --- | --- | --- |
| Full name | public | Needed to identify the site owner |
| University, major, year of study | public | Required content |
| City (Almaty) | public | Only the city, already on the public GitHub profile |
| Previous high school name and city | public | Required content; no class, address or years |
| Hobbies and interests | public | General topics only (sports, fields of interest); no places, clubs or schedules |
| Completed subjects | public | Required content; names and descriptions only |
| Grades, GPA, transcripts | omitted | Explicitly forbidden; not needed |
| Student ID 24B031648 | private (not on the site) | Appears only in the repository name, as the course requires; not shown on the website |
| Phone number | omitted | Forbidden; the contact form replaces it |
| Home address | omitted | Forbidden |
| University email al_anuarbek@kbtu.kz | public | Chosen by the student as the contact address; it is the recipient of the contact form and is shown in the Contact section |
| Personal email (private mailbox) | omitted | Not needed; the university address is used instead |
| Date of birth, ID documents, IIN | omitted | Not needed; high risk |
| Photos of the student | omitted in v1.0 | No portrait chosen; a monogram is used |
| Photos or names of other people (classmates, family) | omitted | No permission needed because nobody else appears |
| Hosting and GitHub passwords, FTP credentials | private | Never in the repository; stored only in the student's password manager |

## Permissions

The site mentions no other person by name and shows no photograph of anyone, so no permission was required. Project links point only to the student's own public repositories. If a team project is added later, the teammates must agree in writing (a message is enough) before their names appear.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | What could go wrong | Control |
| --- | --- | --- |
| Oversharing | The public site and the public repository together reveal more than intended (address, phone, schedule, ID numbers) | Classification table above; grep of `src/` for digits that look like phone numbers or IDs before each release; commit history checked before making the repository public |
| Copyright | Copying a template, photo, icon set or text from another site or person | Own CSS and SVG, system fonts, no stock photos; every reused item would be listed in LICENSES.md; the design references (karpathy.ai, mihaileric.com, lexfridman.com, and linear.app for the visual style) were studied for structure and style only, nothing was copied |
| False claims | AI-generated text invents achievements, skills, grades or "years of experience" | Every sentence is checked against this inventory; AGENTS.md forbids inventing facts; the agentic review (docs/05) is asked to look for unsupported claims |
| Bias in generated text | AI text uses inflated self-praise, stereotypes or reads unnaturally in Kazakh or Russian (machine-translation tone, wrong gender agreement) | The student rewrites the intro in their own words and reviews all Kazakh and Russian strings; neutral, factual tone |
| Account security | Someone takes over the hosting, GitHub or email account and defaces the site | Unique passwords, two-factor authentication on GitHub and email, FTP password not stored in the repository, HTTPS only, source backed up in GitHub |

## Contact method

The Contact section offers:

1. A link to the public GitHub profile (https://github.com/alibekn6).
2. A contact form (name, email, message) validated in the current language. On submit it opens the visitor's own mail client with the message prefilled; nothing is stored on the server, so no visitor data is kept. The site sets no cookies of its own; the privacy statement mentions that InfinityFree itself sets an anti-bot cookie.
3. The public email address al_anuarbek@kbtu.kz (the university address, chosen by the student on 6 December 2026). It is visible as text, so it can be collected by spam bots; this is accepted because it is not the private mailbox.

No phone number, messenger number or address is given.
