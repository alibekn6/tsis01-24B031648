# Sources and licenses

Everything published on the website (`src/`) was written for this project: no third-party photo, icon set, font, CSS framework or JavaScript library is included.

| Item | Source | Owner | License |
| --- | --- | --- | --- |
| HTML, CSS and JavaScript in `src/` | Generated with Claude Code from my prompts (see `ai/`), reviewed and edited by me | Anuarbek Alibek | All rights reserved (personal website content) |
| Text in `src/assets/i18n.js` (kk, ru, en, zh) | Written by me with AI help; kk, ru and en reviewed by me, zh translated by the AI agent (ai/exchange-08.md) and not reviewed by a Chinese speaker | Anuarbek Alibek | All rights reserved |
| Monogram "AA" (CSS) and `src/assets/favicon.svg` | Made for this site | Anuarbek Alibek | All rights reserved |
| Fonts | System font stacks (system sans-serif, with Inter only if it is already installed on the visitor's device; system monospace); nothing is downloaded | Operating system vendors | Used through the visitor's own system, not redistributed |
| Photos | None | - | - |
| Visual style | Inspired by the design language of linear.app (dark surfaces, hairline borders, indigo accent); no logo, text, illustration, font file or code of Linear is used | Style idea only: Linear (linear.app); all CSS written for this site | Not applicable (no material reused) |
| Project descriptions | Taken from my own public repositories on github.com/alibekn6 | Anuarbek Alibek | Same as each repository |

Tools used during development (not shipped to visitors):

| Tool | Used for | Owner | License |
| --- | --- | --- | --- |
| Mermaid 11 (npm `mermaid`) | Rendering `docs/diagrams/*.mmd` to PNG | Knut Sveidqvist and contributors | MIT |
| Playwright for Python | Automated browser tests (`tests/check_site.py`) and screenshots | Microsoft | Apache-2.0 |
| Claude Code (model claude-sonnet-5-5) | AI coding assistant | Anthropic | Commercial service (used within the included plan) |
| InfinityFree | Free hosting and subdomain | InfinityFree | Free hosting terms of service |
