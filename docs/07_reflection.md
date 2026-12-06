# Reflection (400-600 words)

Written on 6 December 2026, the day of the launch.

## From first prompt to launch

I started with documents, not code: requirements with IDs, a content inventory and a design with wireframes. The first AI exchange was only a review of those requirements, and it already changed the plan: it found that the grader's markers were in no requirement, that "one click" language switching conflicted with buttons hidden in a mobile menu, and that InfinityFree sets its own anti-bot cookie, which my privacy text would have denied.

The initial prompt for the code pointed the agent to these files and listed nine hard requirements. The first output was usable at once, and it also showed a risk I had not expected: it called me a "Software Engineering student". The agent had not invented this. One row of my own inventory draft said it, while another row said that the major was still to be confirmed. The agent repeats whatever the context says, including my mistakes, so I removed the claim from the site and from the inventory.

After seeing the first version I changed the design completely, from a warm "notebook" page to a dark style inspired by Linear. Because content, structure and presentation were separate, and because I listed every attribute that must not change, the redesign replaced one stylesheet and the tests gave the same result before and after.

The most useful exchanges were the narrow ones. For debugging I gave exact numbers (scrollWidth 358 at 320 px with 200% text); the agent's arithmetic reproduced exactly 358, which convinced me that the cause was right. For refactoring I named four problems; the agent disagreed with two of them, and it was right both times.

## What I verified

The agent was never allowed to run commands, so nothing counts as working until I ran it. I ran the 27 automated checks in Chromium, Firefox and WebKit after every change, compared screenshots pixel by pixel after the refactoring, recalculated the contrast ratios, tested the site under its real security headers with a small local server, and reproduced each review finding with a script before fixing it. Checking InfinityFree's own forum corrected me: I had assumed manual certificate renewal, which is not true for free subdomains.

Two tests were reported as FAIL until 6 December, while my personal content was placeholders; with the real facts all 27 checks pass. I had no achievements or study plans ready, so I removed those blocks instead of letting the AI fill them.

## Remaining limitations

- The site went live 66 minutes before the deadline: on the host I confirmed HTTPS, the redirect, the 404 page and the security headers in Chromium only, because DNS for the new subdomain had not propagated.
- No other person has tested it, and no supervision checkpoint took place.
- Without JavaScript only the English text is shown.
- The contact form depends on a mail client on the visitor's device.
- There is only a dark theme, and the header takes two rows on tablets.
- The Kazakh and Russian texts were drafted with AI and still need my careful native reading; the optional Chinese version is an AI translation that no Chinese speaker has read.

## Next improvement

First the open items above: a three-browser hosted run and the user test. After that I would generate three static language versions (`/kk/`, `/ru/`, `/en/`) from the same dictionary with a small build script, so that search engines and visitors without JavaScript get every language, and add `hreflang` links between them.

What I take from this work: the AI was fast at producing code and good at finding problems, but every important result needed my own measurement. Exchanges with files, constraints and numbers gave answers I could check; the review's guesses about hosting stay on my list.
