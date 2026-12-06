# Deployment and launch

Task T8. **Status on 6 December 2026: deployed.** The site was uploaded to InfinityFree on 6 December 2026 at 22:53 (UTC+5) and checked on the host the same evening. The final hosted run passed all 27 checks in Chromium, Firefox and WebKit. What was not checked is listed as open below.

## Hosting platforms (all must use HTTPS)

| Platform | Used for | HTTPS |
| --- | --- | --- |
| InfinityFree (free hosting, free subdomain `alibekkk.freedev.app`) | Public website | Yes: the server presents a valid certificate for `freedev.app` (issuer ZeroSSL, valid until 2 February 2027); `.htaccess` redirects http:// to https:// (test T-23) |
| GitHub (public repository) | Source code, documents, release tag | Yes (github.com is HTTPS only) |

## Public URL

https://alibekkk.freedev.app

## Release tag

`v1.0` on the `main` branch of https://github.com/alibekn6/tsis01-24B031648. The full 40-character commit SHA is the one the tag points to (`git rev-parse v1.0^{commit}`); it is entered in the submission form. It cannot be written inside this file, because the file is part of that commit.

## Launch date

6 December 2026, 22:53 (UTC+5): account created at 22:46, files uploaded to `htdocs/` at 22:53.

## Screenshots

Taken from the hosted site on 6 December 2026: [evidence/hosted-desktop-kk.png](evidence/hosted-desktop-kk.png), [hosted-desktop-ru.png](evidence/hosted-desktop-ru.png), [hosted-desktop-en.png](evidence/hosted-desktop-en.png), [hosted-mobile-kk.png](evidence/hosted-mobile-kk.png), [hosted-404.png](evidence/hosted-404.png).

## Checks on hosted site

What was done:

1. The contents of `src/` (including the hidden `.htaccess`) were uploaded as one archive and unpacked in `htdocs/` with the File Manager.
2. The automated script was run against the hosted address in Chromium: `python3 tests/check_site.py https://alibekkk.freedev.app/ --browsers chromium`. Log: [evidence/runs/run10-hosted-chromium.txt](evidence/runs/run10-hosted-chromium.txt). Result: 24 of 27 checks pass. A second run five minutes later passed 25 of 27 ([evidence/runs/run11-hosted-chromium-second.txt](evidence/runs/run11-hosted-chromium-second.txt)): T-08, a page-load timeout in the first run, passed. Not passed in the first run: T-08: exception: Page.goto: Timeout 10000ms exceeded.; T-11: exception: APIRequestContext.get: Timeout 10000ms exceeded.; T-21: exception: APIRequestContext.get: Timeout 10000ms exceeded..
3. Response headers of the hosted page were read with a script.
4. At about 23:25 I uploaded the files again, because one content block (achievements) had been added after the first upload. A run right after it passed 27 of 27 in Chromium ([evidence/runs/run13-hosted-after-reupload-chromium.txt](evidence/runs/run13-hosted-after-reupload-chromium.txt)).
5. By then DNS had reached my network, so the final run needed no host mapping: `python3 tests/check_site.py https://alibekkk.freedev.app/ --browsers chromium,firefox,webkit --external`. Result: 27 of 27 in Chromium, Firefox and WebKit, including the http to https redirect and all external links ([evidence/runs/run14-hosted-final-three-browsers-external.txt](evidence/runs/run14-hosted-final-three-browsers-external.txt)). This is the version of the site that the release tag describes.

A limitation of the first two runs that I state openly: the subdomain was created 10 minutes before the test, and public DNS resolvers (1.1.1.1, 8.8.8.8) still returned the registry's placeholder address instead of the hosting server. T-11 and T-21 failed in both runs for the same reason: they fetch files with the script's own HTTP client, which resolves the name through the system DNS and timed out on the placeholder address. For the browser I pointed Chromium at the hosting server's address (`--host-resolver-rules`, option `CHROMIUM_ARGS` of the script), so the requests went to the real host with the real host name and certificate. Firefox and WebKit have no such option, so the first two hosted runs were Chromium only.

The table shows the first run, taken minutes after the account was created; in the final run (step 5) every row passed.

| Check | Result on the hosted site, first run |
| --- | --- |
| Languages on desktop and mobile (kk, ru, en, zh) | T-03 PASS, T-04 PASS, T-15 PASS |
| Navigation paths and anchors | T-08 FAIL: exception: Page.goto: Timeout 10000ms exceeded.; T-11 FAIL: exception: APIRequestContext.get: Timeout 10000ms exceeded. |
| Assets load (CSS, JS, favicon), no console errors | T-22 PASS: no console errors, failed requests, error responses or http:// requests on index and 404 |
| Contact form validation and mailto draft | T-12 PASS, T-13 PASS, T-14 PASS |
| http:// redirects to https://, no mixed content | T-23 PASS: http://alibekkk.freedev.app/ -> https://alibekkk.freedev.app/?i=1 |
| Custom 404 page | T-20 PASS: custom 404 in ru with a link to /; missing URL served the custom page |
| Kazakh and Cyrillic characters | T-03 and T-04 compare hand-written Kazakh and Russian strings with the page: PASS |
| Security headers | Present on the hosted page: Content-Security-Policy (`default-src 'self'` ...), `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`; the page works under them with no console errors |

Still open after launch:

- An observed test on a real phone. The test with another person was only a short remote one: a friend opened the public address from his own device at 23:14 and reported on four of the eight tasks (docs/04_testing.md). It also shows that the address already resolved outside my network.
- Lighthouse on the hosted address (NFR-06 was measured only locally).

## Hosting limitations

Known limits of InfinityFree free hosting that affect this site (from InfinityFree's own forum articles, see ai/exchange-01.md), with what I saw on the host:

- A mandatory browser security check answers the first request with a small JavaScript challenge and sets a technical cookie (`__test`). Confirmed: the first response is a script page from the host, then the browser is sent to `/?i=1` and gets the real page. Real browsers pass it without noticing; tools without JavaScript (curl, some link checkers, some search crawlers) do not see the real page. The site itself sets no cookies; the privacy statement mentions the host's cookie.
- The challenge page did not conflict with the site's Content-Security-Policy, because the policy is sent only with the real page.
- PHP `mail()` is restricted and there is no SMTP service, so the contact form opens the visitor's mail client instead of sending from the server (decision D-03).
- No shell access and no build step: only uploaded files are served, which is why the site has no build tooling (decision D-01).
- The free plan does apply the `Header` directives of `.htaccess`: the three security headers arrive with the page.
- A new subdomain is not visible everywhere at once: the host says DNS can take up to 72 hours. On the evening of the launch some resolvers still pointed to the old placeholder.
