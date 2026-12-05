# Deployment and launch

Task T8. **Status on 5 December 2026: not deployed yet.** The site is finished and tested locally; the items marked TODO are filled in after the upload. Nothing below is reported as done unless it says so.

## Hosting platforms (all must use HTTPS)

| Platform | Used for | HTTPS |
| --- | --- | --- |
| InfinityFree (free hosting, free subdomain) | Public website | TODO: confirm that the free subdomain has its SSL certificate active (InfinityFree's forum says free subdomains get SSL by default); `.htaccess` redirects http:// to https:// |
| GitHub (public repository) | Source code, documents, release tag | Yes (github.com is HTTPS only) |

## Public URL

TODO: `https://<subdomain>` (also goes into `submission.json`, `submission/04_Demo.txt` and the form).

## Release tag

`v1.0`; commit SHA: TODO (`git rev-parse v1.0`, the full 40 characters go into the form).

## Launch date

TODO.

## Screenshots

TODO after upload: `docs/evidence/hosted-desktop-kk.png`, `hosted-desktop-ru.png`, `hosted-desktop-en.png`, `hosted-mobile-kk.png`, `hosted-mobile-ru.png`, `hosted-mobile-en.png`, `hosted-404.png`, `hosted-https.png`.

## Checks on hosted site

Planned procedure (the same automated script as for the local version, plus manual checks on a phone):

1. Upload the contents of `src/` (including the hidden `.htaccess`) to `htdocs/` with the File Manager.
2. Check in the control panel that the SSL certificate of the subdomain is active (request it there if it is not) and wait until `https://` opens without a warning.
3. Run `python3 tests/check_site.py https://<subdomain>/ --browsers chromium,firefox,webkit --external --json docs/evidence/hosted-results.json`.
4. Open the site on a real phone; check KK / RU / EN, the menu, every section, Kazakh letters, the contact form and a wrong URL (404 page).
5. Open `http://<subdomain>/` and confirm the redirect to `https://`.
6. Record results as hosted tests in `docs/tests.csv` (category `deployed`).

| Check | Result |
| --- | --- |
| Three languages on desktop and mobile | TODO |
| Navigation paths and anchors | TODO |
| Assets load (CSS, JS, favicon), no console errors | TODO |
| Contact form validation and mailto draft | TODO |
| http:// redirects to https://, no mixed content | TODO |
| Custom 404 page | TODO |
| Kazakh and Cyrillic characters | TODO |

## Hosting limitations

Known limits of InfinityFree free hosting that affect this site (from InfinityFree's own forum articles, see ai/exchange-01.md):

- A mandatory browser security check answers the first request with a small JavaScript challenge and sets a technical cookie (`__test`). Real browsers pass it without noticing; tools without JavaScript (curl, some link checkers, some search crawlers) do not see the real page. The site itself sets no cookies; the privacy statement mentions the host's cookie.
- PHP `mail()` is restricted and there is no SMTP service, so the contact form opens the visitor's mail client instead of sending from the server (decision D-03).
- No shell access and no build step: only uploaded files are served, which is why the site has no build tooling (decision D-01).
- Whether the free plan applies the `Header` directives of `.htaccess` (Content-Security-Policy and others) is TODO: to be checked in the response headers after upload.
