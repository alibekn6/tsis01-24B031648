---
id: 8
date: 2026-12-06
tool: Claude Code 2.1.337 (headless mode, claude -p)
model: claude-sonnet-5-5
stage: implementation
---
## Prompt summary
Implementation of an optional feature: Simplified Chinese as a fourth language (the assignment encourages additional languages). I named the files to read, limited the change to three things (a `zh` object with the same 92 keys in i18n.js, a ZH button in index.html and 404.html, "zh" in CONFIG.languages), gave translation rules (which names stay in Latin letters, the Chinese name of the university, one sentence per subject, no added or strengthened facts) and asked for a table of every translation that was a judgement call, layout risks marked as guesses, and the key count with the counting method.

## Exact prompt
Sent on 2026-12-06 22:36:58+0500 (UTC+5) from the repository root.

```text
Task: add Simplified Chinese as an optional fourth language of this site. The assignment encourages additional languages; Kazakh, Russian and English stay the required ones and must not change.

Read first:
- AGENTS.md (conventions; follow them)
- src/assets/i18n.js (the dictionary: 92 keys in each of kk, ru, en)
- src/assets/app.js (CONFIG.languages, initialLang)
- src/index.html and src/404.html (the language buttons in the header)
- docs/02_content_privacy.md (the only allowed facts about me)

Do exactly this, and nothing else:
1. src/assets/i18n.js: add a fourth object `zh` after `en`, with exactly the same 92 keys in the same order. Translate from the English text; use the Russian text to resolve ambiguity. Do not edit the kk, ru or en objects.
2. src/index.html and src/404.html: add a fourth button after EN, in the same form as the other three: `data-testid="lang-zh" data-lang="zh" lang="zh" aria-pressed="false"`, visible label `ZH`.
3. src/assets/app.js: add "zh" to CONFIG.languages. Change nothing else in this file unless the browser-language detection would fail for `zh-CN`, `zh-Hans` or `zh-TW`; if so, explain why before changing it.

Translation rules:
- Simplified Chinese, mainland usage, neutral and factual tone. No self-praise that is not in the English text. Do not add, remove or strengthen any fact.
- Keep in Latin letters: my name "Anuarbek Alibek", KBTU, GitHub, nFactorial Incubator, InfinityFree, localStorage, cookie, repository names, technology names, the example address name@example.com.
- University name: 哈萨克斯坦-英国理工大学 (KBTU). City: 阿拉木图.
- "hybrid athlete training" has no settled Chinese term: translate the meaning and keep "hybrid athlete" in brackets, as the Russian text does.
- plans.career is a short statement line; keep it as short and plain as the English one.
- Every subjects.*.text must stay one sentence that ends with "。".
- Use Chinese punctuation (，。：；（）) inside Chinese text, and no space between Chinese characters and Chinese punctuation.
- Validation messages (form.error*) must be polite and say what to do.

Do not touch: style.css, tests/, docs/, the `?v=` numbers, any id, class, data-i18n key or data-section value.

I will run the tests myself; you cannot run commands. When you finish, reply with:
- what you changed in each file (one line per file);
- a table of every key where the translation was a judgement call (term choice, something that does not map well to Chinese), with the English text, your Chinese text and the reason;
- anything in the layout that the Chinese text or a fourth button might break, as a guess marked as a guess (for example the header at 320 px);
- the number of keys in zh, and how you counted it.
```

## Complete response
Tool calls made by the agent (10 turns):

- Read: AGENTS.md
- Read: src/assets/i18n.js
- Read: src/assets/app.js
- Grep: {"pattern": "data-lang", "path": "src", "output_mode": "content", "-B": 2, "-A": 2}
- Read: docs/02_content_privacy.md
- Edit: src/assets/i18n.js (replace 49 -> 4255 characters)
- Edit: src/assets/app.js (replace 18 -> 24 characters)
- Edit: src/index.html (replace 31 -> 141 characters)
- Edit: src/404.html (replace 31 -> 141 characters)

Final answer, verbatim (quoted so that its own headings stay inside this section; the only edit is that my home directory path is shortened to `~`):

> Simplified Chinese is added as a fourth language. I couldn't run anything, so none of it is tested.
>
> **Changes per file**
> - `src/assets/i18n.js`: added a `zh` object after `en`, in the same key order. The kk, ru and en objects are untouched.
> - `src/index.html`: added the ZH button after EN, in the same form as the others.
> - `src/404.html`: same ZH button after EN.
> - `src/assets/app.js`: `CONFIG.languages` is now `["kk", "ru", "en", "zh"]`, and nothing else changed.
>
> Browser-language detection already works for `zh-CN`, `zh-Hans` and `zh-TW`. `initialLang()` takes the first two letters of each browser language, so all three give `zh`. That is why I made no other edit.
>
> **Judgement calls**
>
> | Key | English | Chinese | Reason |
> |---|---|---|---|
> | `activities.hobbies` | hybrid athlete training | 混合式运动员训练（hybrid athlete） | No settled term. I translated the words literally and did not explain what it means, so no fact is added. |
> | `education.school` | Specialized School No. 178 | 第178号专业学校 | "Specialized" has no fixed school-type term in Chinese. 专业学校 is the neutral choice, and 专门学校 could read as a special-needs or vocational school. |
> | `nav.label` | Sections | 栏目 | 章节 sounds like book chapters. |
> | `nav.subjects`, `subjects.heading` | Subjects | 课程 | 科目 is also possible. 课程 matches the "course" wording in the descriptions. |
> | `nav.contact`, `contact.heading` | Contact | 联系 (nav), 联系方式 (heading) | The short form fits the menu. The full form reads as a heading. |
> | `intro.monogram` | Monogram with the initials AA | 由首字母AA组成的字母图案 | 字母图案 is a descriptive phrase, because there is no common word for "monogram". |
> | `meta.description` | Personal page of Anuarbek Alibek, an Information Systems student… | …介绍这位…学生… | I used "这位" so I wouldn't have to choose a pronoun. |
> | `activities.extraHeading` | Extracurricular | 课外 | Short, to match the other headings. |
> | `activities.tech` | Engineering: | 工程： | I kept the label literal. Your English says "Engineering", not "engineering technology". |
> | `activities.interests` | Formula 1 | 一级方程式赛车 | This is the usual mainland term. 赛车 is added because 一级方程式 alone is ambiguous. |
> | `projects.booking` | holds / double sales / 10k | 临时保留 / 重复售票 / 1万 | 保留 is the usual word for a ticket hold. 1万 follows Chinese number grouping. |
> | `projects.pg` | 10-million-row | 1000万行 | Chinese counts in 万, so 1000万 is the standard form. |
> | `projects.sezinis` | web app | Web应用 | The Latin "Web" is common in Chinese technical text. |
> | `plans.career` | world-scale problems | 全球规模的问题 | 世界级 would mean "world-class", which is a different meaning. |
> | `form.message` | Message | 消息 | 留言 sounds like a guestbook. |
> | `subjects.ai.text` | to code and review | 代码编写与审查 | 审查 is the usual term for code review. |
>
> **Layout guesses**
> - **Header at 320 px:** this is the most likely problem. The header must show four buttons plus the menu button, and ZH makes the group about one button wider. The header may wrap or push the menu button off-screen. The 375 px check in AC-03 could also fail.
> - **Font:** `style.css` uses a system font stack. If it has no CJK fallback, Chinese will use whatever font the OS picks, and weight and line height may look uneven.
> - **Line breaking:** Chinese has no spaces, so long strings with Latin names can overflow narrow cards. Examples are `projects.devsecops` (HashiCorp, SonarQube, Sonatype Nexus) and the email address in `form.errorEmail`. I can't tell if `overflow-wrap` is set.
> - **Nav labels:** they are shorter in Chinese, so I expect no problem there.
> - **Draft mail:** `app.js` builds the draft subject and body with an ASCII `": "` after the labels. In Chinese that gives "来自个人网站的消息: name" with an ASCII colon. I didn't change it because you limited `app.js` edits.
> - **Tests:** if `tests/check_site.py` hard-codes three buttons or three dictionaries, it may fail on the fourth.
>
> **Key count:** `zh` has 92 keys. I counted the English object by group: 15 meta and nav, 4 intro, 11 education, 17 subjects, 8 activities, 9 projects, 2 plans, 14 contact and form, 6 privacy, 1 footer, 5 notfound. That is 92. `zh` was written line by line against that list, so it matches. I didn't run a script, so a quick check on your side would confirm it.

The machine log of this exchange (every message, tool call and tool result; local machine details removed) is in [docs/evidence/ai-raw/exchange-08.jsonl](../docs/evidence/ai-raw/exchange-08.jsonl).

## Output used
- The whole `zh` dictionary (92 keys), the ZH button in both pages and the one-word change in app.js, all kept as written.
- The explanation why browser-language detection needs no change: `initialLang()` takes the first two letters, so `zh-CN`, `zh-Hans` and `zh-TW` all give `zh`. I confirmed this with a test case (browser locale zh-CN opens the site in Chinese).
- The table of 16 judgement calls, which I keep as the list of places a Chinese speaker should read first (for example 第178号专业学校 for the school, 混合式运动员训练 for hybrid athlete training, 全球规模的问题 for "world-scale problems").

## Problems found
- I cannot verify the main result. The tests confirm the structure (same keys, nothing left in English, one sentence per subject ending with "。", privacy keywords present), not the quality of the Chinese. No Chinese speaker has read the text, and I state this as a limitation in README.md, submission.json and docs/02_content_privacy.md.
- The agent counted the keys by hand, group by group, and said so. A script confirmed it: 92 keys in `zh`, same order as `en`.
- The layout guesses were not confirmed: with five header controls there is no horizontal scroll at 320, 375 and 768 px, also with 200% text (T-15, T-27).
- A real remark I had not thought of: the mail draft joins labels and values with an ASCII ": ", which looks foreign after Chinese labels. It is cosmetic and only inside the visitor's own draft, so I left it.
- The prompt forbade changes to tests/, so the existing script still expected exactly three buttons and three languages and failed T-01 and T-02 until I extended it myself.

## Changes made
Commit "Add Simplified Chinese as an optional fourth language (AI exchange 08)":
- src/assets/i18n.js, src/index.html, src/404.html, src/assets/app.js: the agent's changes, unchanged.
- tests/check_site.py (mine): language list extended to `zh`; hand-written Chinese sample strings and privacy keywords; a CJK check instead of the Cyrillic one for `zh`; the Chinese full stop in the one-sentence rule; two more start-language cases (`zh-CN` browser, `?lang=zh` over a stored choice); the expected number of header controls follows the language list.
- index.html, 404.html: asset version `?v=10`.
- docs: FR-13 in requirements.csv, the exclusion "no other languages" corrected in docs/01_requirements.md, notes in docs/02, docs/03 and docs/04, limitation in submission.json.

## Verification sources
- tests/check_site.py in Chromium, Firefox and WebKit with external links, against the local server with the real security headers: docs/evidence/runs/run9-chinese-three-browsers-csp-external.txt (27 of 27 pass).
- Key parity by script (Node): 92 keys in each of kk, ru, en, zh, identical order in en and zh.
- Screenshots of the Chinese version at 1280 px and 375 px, and of the header at 320 px with five controls (docs/evidence/final-desktop-zh.png, final-mobile-zh.png).
