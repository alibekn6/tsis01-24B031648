---
id: 5
date: 2026-12-05
tool: Claude Code 2.1.337 (headless mode, claude -p)
model: claude-sonnet-5-5
stage: debugging
---
## Prompt summary
Debugging: a layout defect I found by hand (D-03). At 320 px with text enlarged to 200% the page scrolled sideways (scrollWidth 358, clientWidth 320) and the site name in the header wrapped letter by letter. I gave the exact steps, expected and actual values, the screenshot, the files and rules to read, the constraints (CSS only, no change at normal text size, language buttons stay visible) and asked for the root cause first, the smallest fix, and a regression check T-27 in tests/check_site.py.

## Exact prompt
Sent on 2026-12-05 23:13:57+0500 (UTC+5) from the repository root.

```text
Help me debug a layout defect in my personal website (src/). Find the root cause first, then make the smallest fix.

Defect D-03 (found by me in manual exploratory testing, not by the automated script):
- Steps: open src/index.html in Chromium at a 320 px wide viewport, Kazakh language (?lang=kk), with the root font size doubled (the same effect as the browser setting "text size 200%"; I reproduced it by injecting html{font-size:200%}).
- Expected (NFR-01, NFR-03, WCAG 2.1 SC 1.4.4 Resize text and 1.4.10 Reflow): the page still fits the width, no horizontal scrolling, the header stays usable.
- Actual: document.documentElement.scrollWidth = 358 while clientWidth = 320, so the page scrolls sideways. In the header the site name "Anuarbek Alibek" is squeezed into a column about one character wide and wraps letter by letter (15 lines, the header becomes about 520 px tall), the KK / RU / EN control keeps its full width, and the menu button is pushed partly outside the right edge. Screenshot: docs/evidence/defects/d03-before-320px-200pct.png
- At the normal text size the same 320 px viewport is fine (automated check T-15 passes), so the problem only appears when text is enlarged.

Context. Read:
- src/assets/style.css (the header rules: .site-header, .header-inner, .site-name, .lang-switch, the menu button, and the mobile rules)
- src/index.html (header markup; do not change ids or data attributes)
- AGENTS.md (conventions: KK / RU / EN must stay visible in the header at every width; mobile-first; no inline styles)
- tests/check_site.py, function for T-15 (so that you can add a regression check in the same style)

Constraints:
- Fix it in CSS only if possible; do not touch app.js or i18n.js; keep every id and data attribute; the three language buttons and the menu button must stay visible and at least 44 px tall on touch screens.
- The fix must not change the look at normal text size at 320, 375, 768 and 1280 px.
- Add one regression check T-27 to tests/check_site.py (AC-09, category responsive): at 320 px with html{font-size:200%} in kk, ru and en, scrollWidth must not exceed clientWidth, the site name must stay on at most two lines, and the three language buttons and the menu button must be inside the viewport. Register it wherever the other checks are registered.

Reply with:
1. Root cause: which CSS rules interact to produce the letter-by-letter wrap and the overflow (quote the selectors and declarations).
2. The fix: what you changed and why this is the smallest change.
3. What I should re-test by hand.
Do not run any commands.
```

## Complete response
Tool calls made by the agent (8 turns):

- Read: src/assets/style.css
- Read: src/index.html
- Read: AGENTS.md
- Read: tests/check_site.py
- Edit: src/assets/style.css (replace 51 -> 533 characters)
- Edit: tests/check_site.py (replace 20 -> 1563 characters)
- Edit: tests/check_site.py (replace 67 -> 122 characters)

Final answer, verbatim (quoted so that its own headings stay inside this section; the only edit is that my home directory path is shortened to `~`):

> The numbers explain the 358 px exactly, so I'm making the fix now.
>
> I fixed D-03 in CSS and added T-27. I ran nothing, so neither the fix nor the test is verified yet.
>
> ## 1. Root cause
>
> Below 720 px the header is a single grid row:
>
> ```css
> .header-inner { grid-template-columns: minmax(0, 1fr) auto auto; column-gap: 0.5rem; padding: 0 0.75rem; }
> .lang-switch button { min-width: 2.125rem; padding: 0 0.375rem; }
> .menu-button { width: 2.75rem; height: 2.75rem; }
> body { overflow-wrap: break-word; }
> ```
>
> These sizes are in `rem`, so they double with the text while the viewport stays at 320 px:
>
> | At 200% | Width |
> |---|---|
> | Available (320 − 2 × 24 padding) | 272 px |
> | Language control (3 × 68, plus gaps, padding and border) | 214 px |
> | Menu button | 88 px |
> | Two column gaps | 32 px |
> | **Needed before the name gets any space** | **334 px** |
>
> - **Overflow:** the two `auto` columns don't shrink here, so they run 62 px past the available space. The right edge lands at 24 + 334 = **358 px**, which matches your `scrollWidth`.
> - **Letter-by-letter wrap:** `minmax(0, 1fr)` lets the name column shrink to zero. The inherited `overflow-wrap: break-word` then breaks the name between any two letters.
>
> Changing only the name column wouldn't be enough: the language control, one gap and the menu button need 318 px, still more than 272. The controls have to be able to wrap.
>
> ## 2. The fix
>
> All of it is inside the existing `@media (max-width: 719.98px)` block in `src/assets/style.css`:
>
> ```css
> .header-inner { display: flex; flex-wrap: wrap; }
> .site-name    { flex: 1 1 0; }
> .menu-button  { margin-left: auto; }
> .section-nav  { flex-basis: 100%; }
> ```
>
> At 200% I expect the name on the first row, KK / RU / EN on the second and the menu button on the third, aligned right. At normal size everything should still fit on one row, with the name taking the free space as before.
>
> **Why this is the smallest change I'd choose:** it changes only how the mobile header places its items, with no new sizes, markup or JavaScript. A breakpoint in `em` wouldn't respond to your `html{font-size:200%}` reproduction, whereas flex wrapping reacts to the actual content width. Rules for 720 px and up are untouched.
>
> **T-27** is `check_text_200` in `tests/check_site.py`, registered in `CHECKS` (AC-09, responsive). It checks all three languages for horizontal overflow, a name on at most two lines, and all four buttons inside the viewport.
>
> ## Two things this does not fix
>
> - **Open menu at 200% (likely still a defect):** `max-height: calc(100vh - var(--header-offset))` assumes a one-row header of about 114 px at this text size. The wrapped header will be much taller, so the bottom of the open menu will probably fall below the screen, with the last links hard or impossible to reach. `scroll-margin-top` uses the same variable, so section headings may also hide under the sticky header. I'd log this as a separate defect (D-04) and fix it next.
> - **44 px touch height:** the language buttons have `min-height: 2rem`, which is **32 px at normal text size**, and I found no touch-specific rule. They only reach 64 px at 200%. Making them 44 px would change the normal look, which you ruled out, so you need to decide which requirement wins.
>
> ## 3. What to re-test by hand
>
> 1. Run `python3 tests/check_site.py http://localhost:8080/`, especially T-15, T-16, T-08 and T-27. Hard-reload when viewing by hand, because the stylesheet link still says `?v=2`. Bump it before you upload.
> 2. **Your D-03 steps** in kk, ru and en, then save an "after" screenshot. Also try the real browser text-size setting.
> 3. **Normal size at 320, 375, 768 and 1280 px:** compare before and after. 320 px is the tightest: with a wider fallback font, the menu button could wrap where the name used to.
> 4. **Menu at 320 px**, at normal size and 200%: open it, scroll to the last link, close it with Escape.
> 5. **JavaScript off at 320 px:** the section links should sit on their own row under the header.
> 6. **`404.html`:** it shares the stylesheet, and I didn't open it.
> 7. **The rest of the page at 200%:** my 358 px calculation accounts for the header overflow, but a smaller overflow further down could have been hidden behind it. T-27 would catch that.
>
> I didn't update anything in `docs/`, so add D-03 and T-27 to your records there.

The machine log of this exchange (every message, tool call and tool result; local machine details removed) is in [docs/evidence/ai-raw/exchange-05.jsonl](../docs/evidence/ai-raw/exchange-05.jsonl).

## Output used
- The root-cause analysis: the mobile header was a grid `minmax(0, 1fr) auto auto` whose rem-sized controls need 334 px at 200% while only 272 px are available; the name column shrinks to zero and `overflow-wrap: break-word` breaks the name between letters. The calculated right edge (24 + 334 = 358 px) matches my measurement exactly.
- The CSS fix (flex with wrapping in the mobile media query) and the new check T-27 (`check_text_200`), both kept unchanged.
- The warning about a second defect (open menu taller than the screen at 200%), which I confirmed and fixed myself as D-04.
- The remark that the language buttons are only 32 px tall on touch screens, fixed as D-05.

## Problems found
- The agent verified nothing (no commands allowed), so I tested the fix myself. Before the fix T-27 fails (scrollWidth 358 > 320, name on 14 lines, menu button outside the viewport); after the fix it passes in Chromium, Firefox and WebKit, and T-15 and T-16 still pass.
- The fix alone left the defect the agent predicted: with 200% text the opened menu ended at 722 px in a 640 px viewport, because `max-height` used a fixed `--header-offset`. The agent only described this; it did not fix it.
- My prompt asked for 44 px touch targets, but the agent kept 32 px language buttons because I had also forbidden changes at normal size. The two constraints conflicted; I decided that the touch target wins on touch screens.

## Changes made
Commit "Fix header overflow with enlarged text (D-03), menu height (D-04) and touch targets (D-05)":
- style.css: the agent's flex-wrap fix for the mobile header (D-03).
- tests/check_site.py: regression check T-27 written by the agent.
- app.js: my own fix for D-04, `initHeaderOffset()` keeps the CSS variable `--header-offset` equal to the real header height (ResizeObserver), so the menu panel and the anchor offset follow a wrapped header. After it the opened menu ends at 639.5 px in a 640 px viewport and scrolls inside.
- style.css: my own fix for D-05, language buttons are 44 px tall on `pointer: coarse` devices (measured 34x44 px).
- index.html, 404.html: asset version `?v=3`.

## Verification sources
- tests/check_site.py in three browsers after the changes: docs/evidence/runs/run5-after-d03-d04-three-browsers.txt (25 of 27 pass; T-08 and T-25 are the open content TODOs).
- T-27 run against the old CSS (git stash) to prove that the check really detects the defect: FAIL with scrollWidth 358.
- Screenshots docs/evidence/defects/d03-before-320px-200pct.png, d03-after-320px-200pct.png, d04-after-menu-200pct.png.
- WCAG 2.1 SC 1.4.4 Resize text and SC 1.4.10 Reflow (https://www.w3.org/TR/WCAG21/) for the expected behaviour.
- The root cause was checked by arithmetic against the browser: the agent's 24 + 334 = 358 px equals the measured scrollWidth, and the name column measured about one character wide.
