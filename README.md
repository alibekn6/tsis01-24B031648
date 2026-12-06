# TSIS #01 personal website

## Student

| | |
| --- | --- |
| Full name | Anuarbek Alibek |
| Student ID | 24B031648 |
| Group | Thu, 14 - 17 |
| Course | Software Engineering (KBTU), TSIS #01 |
| AI coding assistant | Claude Code (Anthropic) |

## Links

| What | Link |
| --- | --- |
| Website (HTTPS) | https://alibekkk.freedev.app |
| Repository | https://github.com/alibekn6/tsis01-24B031648 |
| Release | tag `v1.0` |

## Scope

A static personal website in Kazakh, Russian and English, with Simplified Chinese as an optional fourth language (AI translation, not reviewed by a Chinese speaker): introduction, education (KBTU and previous school), subjects, activities and hobbies, projects, career plan, contact and privacy statement. It runs on InfinityFree free hosting over HTTPS, with no login, database, cookies or analytics. Details: [docs/01_requirements.md](docs/01_requirements.md).

## How to run

```sh
python3 -m http.server 8080 --directory src     # then open http://localhost:8080/
python3 tests/check_site.py http://localhost:8080/
```

To publish, upload the contents of `src/` to `htdocs/` on InfinityFree (File Manager or FTP). See [docs/06_deployment.md](docs/06_deployment.md).

## Repository map

| Path | Contents |
| --- | --- |
| `src/` | Website files as uploaded to `htdocs` (`index.html`, `404.html`, `assets/`) |
| `src/assets/i18n.js` | All text in kk, ru, en and zh |
| `src/assets/app.js` | Language switching, mobile menu, contact form validation |
| `src/assets/style.css` | Styles |
| `tests/check_site.py` | Automated browser checks (Playwright) |
| `docs/01_requirements.md` ... `08_checkpoints.md` | Tasks T1-T8: requirements, privacy, design, testing, AI review, deployment, reflection, checkpoints |
| `docs/requirements.csv`, `docs/tests.csv` | Requirements and test results (traceability) |
| `docs/diagrams/` | Mermaid sources, sitemap, wireframes |
| `docs/evidence/` | Screenshots, initial prompt, first output, test logs |
| `ai/` | AI exchanges with exact prompts and complete responses |
| `submission/` | 01_Report.pdf, 02_Source.txt, 03_AI_Evidence.pdf, 04_Demo.txt, 05_presentation.pptx |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
