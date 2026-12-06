#!/usr/bin/env python3
"""Automated checks for the static trilingual site (KBTU TSIS #01).

Usage:
  python3 tests/check_site.py BASE_URL [--browsers chromium,firefox,webkit]
                              [--json results.json] [--external]

Needs only Python 3 and Playwright (sync API). One function per check; every
check returns (ok, actual). A check that raises an exception is reported as FAIL.
"""
import argparse
import json
import os
import re
import sys
from contextlib import contextmanager
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.sync_api import sync_playwright

LANGS = ["kk", "ru", "en", "zh"]  # kk, ru, en are required; zh is the optional fourth language
LANG_LIST = ", ".join(LANGS)
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
SUBJECTS_EN = ["Programming Principles 2", "Object-Oriented Programming and Design",
               "Algorithms and Data Structures", "Computer Networks", "DevOps",
               "AI-Driven Software Engineering", "Introduction to Machine Learning",
               "Blockchain"]  # inventory item C-07
TITLE_WORD = {"kk": "ҚБТУ", "ru": "КБТУ", "en": "KBTU", "zh": "信息系统"}
SAMPLES = {  # selector -> expected visible text, written by hand (not read from i18n.js)
    "kk": {"#education h2": "Білім", '.section-nav a[href="#education"]': "Білім",
           "#contact-form .submit": "Хат жобасын дайындау", "#privacy h2": "Құпиялылық",
           ".skip-link": "Негізгі мазмұнға өту"},
    "ru": {"#education h2": "Образование", '.section-nav a[href="#education"]': "Образование",
           "#contact-form .submit": "Подготовить черновик письма", "#privacy h2": "Приватность",
           ".skip-link": "Перейти к содержимому"},
    "en": {"#education h2": "Education", '.section-nav a[href="#education"]': "Education",
           "#contact-form .submit": "Prepare email draft", "#privacy h2": "Privacy",
           ".skip-link": "Skip to content"},
    "zh": {"#education h2": "教育", '.section-nav a[href="#education"]': "教育",
           "#contact-form .submit": "生成邮件草稿", "#privacy h2": "隐私",
           ".skip-link": "跳到正文"},
}
PRIVACY_WORDS = {  # regexes, case-insensitive: storage, own cookies, trackers, host cookie, omitted details
    "en": ["localStorage", "language", "no cookies", "trackers", "anti-bot", "InfinityFree",
           "not published", "grades", "phone", "address", "documents", "photos"],
    "ru": ["localStorage", "язык", "не устанавливает", "трекер", "от ботов", "InfinityFree",
           "не публикуются", "оценки", "телефона", "адрес", "документы", "фотографии"],
    "kk": ["localStorage", "тіл", "cookie", "орнатпайды", "трекер", "боттардан", "InfinityFree",
           "жарияланбаған", "бағалар", "телефон", "мекенжай", "құжаттар", "фотосуреттер"],
    "zh": ["localStorage", "语言", "不设置自己的cookie", "跟踪器", "反机器人", "InfinityFree",
           "不予公布", "成绩", "电话", "地址", "证件", "照片"],
}
FIELDS = [("name", "form.errorName"), ("email", "form.errorEmail"), ("message", "form.errorMessage")]
CYRILLIC = re.compile("[А-Яа-яЁёӘәҒғҚқҢңӨөҰұҮүҺһІі]")
CJK = re.compile("[\u4e00-\u9fff]")
SCRIPT = {"kk": CYRILLIC, "ru": CYRILLIC, "zh": CJK}  # letters a translated text must contain
LANG_BUTTON = '[data-testid="lang-{}"]'

MARKERS_JS = """() => {
  const cs = document.querySelector('meta[charset]'), vp = document.querySelector('meta[name="viewport"]');
  const desc = document.querySelector('meta[name="description"]');
  const imgs = [...document.querySelectorAll('img')];
  const btns = [...document.querySelectorAll('[data-testid^="lang-"]')];
  return {charset: cs ? cs.getAttribute('charset') : null, viewport: vp ? vp.getAttribute('content') : null,
    desc: desc ? desc.getAttribute('content') : null, title: document.title.trim(),
    buttons: btns.map(b => b.dataset.testid), hidden: btns.filter(b => !b.getClientRects().length).length,
    imgs: imgs.length, badImgs: imgs.filter(i => !(i.getAttribute('alt') || '').trim()).length,
    sections: [...document.querySelectorAll('[data-section]')].map(e => e.getAttribute('data-section')),
    menu: !!document.querySelector('[data-testid="menu"]')};
}"""
TEXT_NODES_JS = """() => {
  const out = [], walker = document.createTreeWalker(document.querySelector('main'), NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const text = walker.currentNode.textContent.trim(), el = walker.currentNode.parentElement;
    if (!text || !el.getClientRects().length || getComputedStyle(el).visibility === 'hidden') continue;
    out.push({text: text, translated: !!el.closest('[data-i18n]')});
  }
  return out;
}"""
SCROLL_JS = """() => {
  const iw = window.innerWidth;
  const over = [...document.querySelectorAll('body *')].find(e => {
    const r = e.getBoundingClientRect(); return r.width > 0 && r.right > iw + 1; });
  return {iw: iw, sw: document.documentElement.scrollWidth, bw: document.body.scrollWidth,
    offender: over ? over.tagName.toLowerCase() + '.' + over.className : '',
    buttons: [...document.querySelectorAll('.lang-switch button')].map(b => {
      const r = b.getBoundingClientRect(); return {shown: b.getClientRects().length > 0, left: r.left, right: r.right}; })};
}"""
FOCUS_JS = """() => {
  const el = document.activeElement, cs = getComputedStyle(el);
  return {tag: el.tagName.toLowerCase(), cls: el.className || '', id: el.id || '',
    label: (el.innerText || el.getAttribute('aria-label') || el.name || '').trim().slice(0, 25),
    outline: cs.outlineStyle, width: parseFloat(cs.outlineWidth) || 0, shadow: cs.boxShadow,
    top: el.getBoundingClientRect().top};
}"""
FOCUSABLE_COUNT_JS = """() => [...document.querySelectorAll(
  'a[href], button:not([disabled]), input, textarea, select')].filter(
  e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden').length"""
KEYS_USED_JS = """() => {
  const keys = [];
  document.querySelectorAll('[data-i18n]').forEach(e => keys.push(e.getAttribute('data-i18n')));
  document.querySelectorAll('[data-i18n-attr]').forEach(e => e.getAttribute('data-i18n-attr').split(';')
    .forEach(p => keys.push(p.split(':')[1].trim())));
  return keys;
}"""


# ---------- helpers ----------

class PageLog:
    """Collects console errors, page errors, failed and bad requests of one page."""
    def __init__(self, page):
        self.errors, self.failed, self.bad, self.requests = [], [], [], []
        page.on("console", self.on_console)
        page.on("pageerror", lambda e: self.errors.append("pageerror: " + str(e)))
        page.on("requestfailed", lambda r: self.failed.append(r.url))
        page.on("request", lambda r: self.requests.append(r.url))
        page.on("response", lambda r: self.bad.append("%s %s" % (r.status, r.url)) if r.status >= 400 else None)

    def on_console(self, msg):
        if msg.type == "error":
            self.errors.append("console: " + msg.text[:120])


class Env:
    def __init__(self, base, browsers, launch_errors, external):
        self.base, self.browsers, self.launch_errors, self.external = base, browsers, launch_errors, external
        self.browser = list(browsers.values())[0]
        self.browser_name = list(browsers.keys())[0]

    def url(self, path="", lang=None):
        url = urljoin(self.base, path)
        return url + "?lang=" + lang if lang else url

    def is_local(self):
        return urlsplit(self.base).hostname in ("localhost", "127.0.0.1", "::1")


@contextmanager
def open_page(browser, url=None, width=1280, height=800, locale="en-US", init_script=None, bypass_csp=False):
    """New isolated context + page at a given viewport; loads url when given."""
    context = browser.new_context(viewport={"width": width, "height": height}, locale=locale,
                                  reduced_motion="reduce", bypass_csp=bypass_csp)
    context.set_default_timeout(10000)
    if init_script:
        context.add_init_script(init_script)
    page = context.new_page()
    log = PageLog(page)
    try:
        if url:
            page.goto(url, wait_until="load")
            wait_for_site(page)
        yield page, log
    finally:
        context.close()


def wait_for_site(page):
    # The host's anti-bot page may reload once before the real page appears.
    page.wait_for_selector(LANG_BUTTON.format("en"), state="attached", timeout=20000)


def html_lang(page):
    return page.evaluate("document.documentElement.lang")


def i18n(page):
    return page.evaluate("window.I18N")


def verdict(problems, ok_text):
    return (not problems, "; ".join(problems[:6]) + (" (+%d more)" % (len(problems) - 6) if len(problems) > 6 else "")
            if problems else ok_text)


def marker_problems(page, is_index):
    m = page.evaluate(MARKERS_JS)
    problems = []
    if (m["charset"] or "").lower() != "utf-8":
        problems.append("meta charset=%r" % m["charset"])
    if not m["viewport"] or "width=device-width" not in m["viewport"]:
        problems.append("viewport meta=%r" % m["viewport"])
    if not m["title"]:
        problems.append("empty title")
    if not (m["desc"] or "").strip():
        problems.append("empty meta description")
    if m["buttons"] != ["lang-" + l for l in LANGS] or m["hidden"]:
        problems.append("language buttons=%s hidden=%d" % (m["buttons"], m["hidden"]))
    if m["badImgs"]:
        problems.append("%d of %d img without alt" % (m["badImgs"], m["imgs"]))
    if is_index and m["sections"] != SECTIONS:
        problems.append("data-section=%s" % m["sections"])
    if is_index and not m["menu"]:
        problems.append("no data-testid=menu")
    return problems, m


def switching_problems(browser, url):
    """KK -> RU -> EN without reloading; shared by T-03 and the browser check."""
    problems, titles, descs = [], set(), set()
    with open_page(browser, url) as (page, log):
        page.evaluate("window.__noReload = true")
        for lang in LANGS:
            page.click(LANG_BUTTON.format(lang))
            title, desc = page.title(), page.get_attribute('meta[name="description"]', "content")
            titles.add(title)
            descs.add(desc)
            if html_lang(page) != lang:
                problems.append("%s: html lang=%s" % (lang, html_lang(page)))
            if TITLE_WORD[lang] not in title or TITLE_WORD[lang] not in desc:
                problems.append("%s: title/description not translated (%r)" % (lang, title))
            if page.get_attribute(LANG_BUTTON.format(lang), "aria-pressed") != "true":
                problems.append("%s: button not marked pressed" % lang)
            for selector, want in SAMPLES[lang].items():
                got = page.text_content(selector).strip()
                if got != want:
                    problems.append("%s: %s is %r, expected %r" % (lang, selector, got, want))
        if len(titles) != len(LANGS) or len(descs) != len(LANGS):
            problems.append("titles/descriptions not distinct")
        if not page.evaluate("window.__noReload === true"):
            problems.append("page reloaded on switch")
    return problems


def scroll_problems(browser, env, width):
    problems = []
    for lang in LANGS:
        with open_page(browser, env.url("", lang), width, 700) as (page, log):
            m = page.evaluate(SCROLL_JS)
            if m["sw"] > m["iw"] or m["bw"] > m["iw"]:
                problems.append("%dpx %s: scrollWidth %d > %d (%s)" % (width, lang, m["sw"], m["iw"], m["offender"]))
            for b in m["buttons"]:
                if not b["shown"] or b["left"] < 0 or b["right"] > m["iw"]:
                    problems.append("%dpx %s: language button hidden or cut off" % (width, lang))
                    break
    return problems


# ---------- checks (each returns (ok, actual)) ----------

def check_markers_index(env):
    with open_page(env.browser, env.url()) as (page, log):
        problems, m = marker_problems(page, True)
    return verdict(problems, "charset, viewport, title, %d language buttons, menu, %d img with alt, 8 sections in order" % (len(LANGS), m["imgs"]))


def check_markers_404(env):
    with open_page(env.browser, env.url("404.html")) as (page, log):
        problems, m = marker_problems(page, False)
    return verdict(problems, "charset, viewport, title %r, %d language buttons, %d img with alt" % (m["title"], len(LANGS), m["imgs"]))


def check_switching(env):
    return verdict(switching_problems(env.browser, env.url()), LANG_LIST.upper() + ": html lang, title, description and samples change")


def check_no_english_leftovers(env):
    problems = []
    for lang in [l for l in LANGS if l != "en"]:
        with open_page(env.browser, env.url("", lang)) as (page, log):
            texts, dictionary = page.evaluate(TEXT_NODES_JS), i18n(page)
        english, current = set(dictionary["en"].values()), set(dictionary[lang].values())
        for node in texts:
            text = node["text"]
            if text in english and text not in current:
                problems.append("%s: still English: %r" % (lang, text[:50]))
            elif not node["translated"] and re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{3,}", text):
                problems.append("%s: hard-coded English-looking text: %r" % (lang, text[:50]))
    return verdict(problems, "no English fallback text visible in kk, ru or zh")


def check_persistence(env):
    problems = []
    with open_page(env.browser, env.url()) as (page, log):
        page.click(LANG_BUTTON.format("ru"))
        page.reload()
        wait_for_site(page)
        if html_lang(page) != "ru" or TITLE_WORD["ru"] not in page.title():
            problems.append("reload lost RU (lang=%s)" % html_lang(page))
        if page.evaluate("localStorage.getItem('lang')") != "ru":
            problems.append("localStorage lang is not ru")
        second = page.context.new_page()
        second.goto(env.url())
        wait_for_site(second)
        if html_lang(second) != "ru":
            problems.append("new tab opened in %s" % html_lang(second))
    with open_page(env.browser, env.url("", "kk")) as (page, log):
        page.click(LANG_BUTTON.format("en"))
        page.reload()
        wait_for_site(page)
        if html_lang(page) != "en":
            problems.append("?lang=kk then EN, reload gave %s" % html_lang(page))
    return verdict(problems, "RU survives reload and a new tab; EN chosen after ?lang=kk survives reload")


def lang_at_start(env, query, locale, stored):
    init = "localStorage.setItem('lang', %s)" % json.dumps(stored) if stored is not None else None
    with open_page(env.browser, env.url("", query), locale=locale, init_script=init) as (page, log):
        return html_lang(page)


def check_initial_order(env):
    cases = [  # (?lang=, browser locale, stored value, expected)
        ("ru", "en-US", "kk", "ru"), (None, "en-US", "kk", "kk"), (None, "ru-RU", None, "ru"),
        (None, "de-DE", None, "en"), ("xx", "en-US", "ru", "ru"), ("kk", "ru-RU", "en", "kk"),
        (None, "zh-CN", None, "zh"), ("zh", "ru-RU", "kk", "zh"),
    ]
    problems = []
    for query, locale, stored, want in cases:
        got = lang_at_start(env, query, locale, stored)
        if got != want:
            problems.append("query=%s locale=%s stored=%s -> %s (want %s)" % (query, locale, stored, got, want))
    return verdict(problems, "?lang= > stored > browser language > en (%d cases)" % len(cases))


def check_bad_storage(env):
    problems = []
    for locale, want in [("ru-RU", "ru"), ("de-DE", "en")]:
        got = lang_at_start(env, None, locale, "xx")
        if got != want:
            problems.append("unknown stored value, locale %s -> %s (want %s)" % (locale, got, want))
    blocked = ("Storage.prototype.getItem = function () { throw new Error('blocked'); };"
               "Storage.prototype.setItem = function () { throw new Error('blocked'); };")
    for locale, want in [("ru-RU", "ru"), ("en-US", "en")]:
        with open_page(env.browser, env.url(), locale=locale, init_script=blocked) as (page, log):
            if html_lang(page) != want:
                problems.append("blocked storage, locale %s -> %s (want %s)" % (locale, html_lang(page), want))
            for lang in LANGS:
                page.click(LANG_BUTTON.format(lang))
                if html_lang(page) != lang:
                    problems.append("blocked storage: button %s does not work" % lang)
            if log.errors:
                problems.append("blocked storage errors: %s" % log.errors[:2])
    return verdict(problems, "unknown value and blocked localStorage fall back to browser language or en; buttons work")


def check_education_nav(env):
    problems = []
    for width in (1280, 800, 375):
        for lang in LANGS:
            with open_page(env.browser, env.url("", lang), width, 800) as (page, log):
                if width < 720:
                    page.click('[data-testid="menu"]')
                page.click('.section-nav a[href="#education"]')
                page.wait_for_timeout(300)
                r = page.evaluate("""() => {
                  const h = document.querySelector('#education h2').getBoundingClientRect();
                  const header = document.querySelector('.site-header').getBoundingClientRect();
                  return {top: h.top, bottom: h.bottom, header: header.bottom, vh: innerHeight}; }""")
                if r["top"] < r["header"] - 1 or r["bottom"] > r["vh"]:
                    problems.append("%dpx %s: h2 at %d-%d, header ends %d" % (width, lang, r["top"], r["bottom"], r["header"]))
                if width == 1280 and lang == "en":
                    text = page.inner_text("#education")
                    if "KBTU" not in text:
                        problems.append("Education section does not name KBTU")
                    if "TODO" in text:
                        problems.append("major, year of study and previous school are still TODO")
    return verdict(problems, "Education h2 below the sticky header at 1280, 800 and 375 px in " + LANG_LIST)


def check_subjects(env):
    problems = []
    for lang in LANGS:
        with open_page(env.browser, env.url("", lang)) as (page, log):
            cards = page.evaluate("""() => [...document.querySelectorAll('#subjects .card')].map(c => ({
              name: c.querySelector('h3').textContent.trim(), text: c.querySelector('p').textContent.trim()}))""")
        if len(cards) != len(SUBJECTS_EN):
            problems.append("%s: %d subjects, expected %d" % (lang, len(cards), len(SUBJECTS_EN)))
        for card, en_name in zip(cards, SUBJECTS_EN):
            if lang == "en" and en_name not in card["name"]:
                problems.append("en: %r is not %r" % (card["name"], en_name))
            if lang != "en" and (not SCRIPT[lang].search(card["name"]) or not SCRIPT[lang].search(card["text"])):
                problems.append("%s: %r not translated" % (lang, en_name))
            stop, shortest = ("。", 12) if lang == "zh" else (".", 20)  # Chinese needs fewer characters
            if len(card["text"]) < shortest or not card["text"].endswith(stop):
                problems.append("%s: %r has no proper description" % (lang, en_name))
            elif re.search(r"[.!?]\s+\S|。.", card["text"]):
                problems.append("%s: %r has more than one sentence" % (lang, en_name))
    return verdict(problems, "%d subjects with name and one-sentence description in %s, nothing extra" % (len(SUBJECTS_EN), LANG_LIST))


def check_project_links(env):
    problems = []
    with open_page(env.browser, env.url()) as (page, log):
        links = page.evaluate("""() => [...document.querySelectorAll('a[href^="http"]')].map(a => ({
          href: a.href, target: a.target, rel: a.rel, inProjects: !!a.closest('#projects')}))""")
        projects = [l for l in links if l["inProjects"]]
        if len(projects) < 6:
            problems.append("only %d project links" % len(projects))
        for link in links:
            rel = link["rel"].split()
            if not link["href"].startswith("https://"):
                problems.append("not https: " + link["href"])
            if link["target"] != "_blank" or "noopener" not in rel or "noreferrer" not in rel:
                problems.append("target/rel wrong: %s (%s, %s)" % (link["href"], link["target"], link["rel"]))
        note = "external requests not run (use --external)"
        if env.external:
            for href in sorted({l["href"] for l in links}):
                try:
                    status = page.context.request.get(href, timeout=20000).status
                    if status >= 400:
                        problems.append("%d %s" % (status, href))
                except Exception as exc:
                    problems.append("request failed %s: %s" % (href, str(exc)[:60]))
            note = "all answered < 400"
    return verdict(problems, "%d https links with target=_blank and noopener noreferrer; %s" % (len(links), note))


def check_internal_links(env):
    problems, checked = [], set()
    for path in ["", "404.html"]:
        with open_page(env.browser, env.url(path)) as (page, log):
            hrefs = page.evaluate("[...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))")
            ids = set(page.evaluate("[...document.querySelectorAll('[id]')].map(e => e.id)"))
            for href in hrefs:
                if href.startswith("#"):
                    if href[1:] not in ids:
                        problems.append("%s: anchor %s has no target" % (path or "index", href))
                elif href.startswith(("http://", "https://", "/", "../")) or not href.startswith("mailto:"):
                    target = urljoin(env.url(path), href).split("#")[0]
                    if urlsplit(target).netloc != urlsplit(env.base).netloc or target in checked:
                        continue
                    checked.add(target)
                    status = page.context.request.get(target).status
                    if status >= 400:
                        problems.append("%d %s" % (status, target))
    return verdict(problems, "all anchors have targets; %d internal links answer < 400" % len(checked))


def fill_and_submit(page, name, email, message):
    page.fill("#name", name)
    page.fill("#email", email)
    page.fill("#message", message)
    page.click("#contact-form .submit")


def field_state(page, field_id):
    error = page.locator("#%s-error" % field_id)
    shown = error.is_visible()
    return shown, error.inner_text().strip() if shown else "", page.get_attribute("#" + field_id, "aria-invalid")


def check_form_errors(env):
    cases = [("blank name", "   ", "a@b.co", "Hi", ["name"]), ("invalid email", "Aru", "aru@", "Hi", ["email"]),
             ("empty message", "Aru", "a@b.co", "  ", ["message"]), ("all empty", "", "", "", ["name", "email", "message"])]
    problems = []
    for lang in LANGS:
        with open_page(env.browser, env.url("", lang)) as (page, log):
            texts, start = i18n(page)[lang], page.url
            for label, name, email, message, bad in cases:
                fill_and_submit(page, name, email, message)
                for field_id, key in FIELDS:
                    shown, text, aria = field_state(page, field_id)
                    if field_id in bad and (not shown or text != texts[key] or aria != "true"):
                        problems.append("%s/%s: %s error shown=%s text=%r aria-invalid=%s" % (lang, label, field_id, shown, text[:25], aria))
                    if field_id not in bad and (shown or aria == "true"):
                        problems.append("%s/%s: error on valid field %s" % (lang, label, field_id))
                if page.url != start or page.is_visible("#form-note"):
                    problems.append("%s/%s: form was sent or navigated" % (lang, label))
    return verdict(problems, "4 invalid cases x %d languages: visible error next to the wrong field, aria-invalid, nothing sent" % len(LANGS))


def check_form_rerender(env):
    problems = []
    with open_page(env.browser, env.url("", "en")) as (page, log):
        texts = i18n(page)
        fill_and_submit(page, "", "", "")
        for lang in LANGS:
            page.click(LANG_BUTTON.format(lang))
            for field_id, key in FIELDS:
                shown, text, aria = field_state(page, field_id)
                if not shown or text != texts[lang][key] or aria != "true":
                    problems.append("%s: %s error is %r" % (lang, field_id, text[:30]))
        page.fill("#name", "Aru")
        shown, text, aria = field_state(page, "name")
        if shown or aria == "true":
            problems.append("name error stays after a valid input")
    return verdict(problems, "errors re-render in %s when the language changes; fixing a field clears its error" % LANG_LIST)


def check_mailto(env):
    name, email = "Әсел Ғабитұлы & Co", "asel@example.com"
    message = "Сәлем! Қалайсыз?\nә ғ қ ң ө ұ ү һ і & R&D = 100% #1"
    # Best effort: stop the mailto navigation in Chromium so no mail client is started.
    block = ("if (window.navigation) navigation.addEventListener('navigate', e => {"
             " if (e.destination.url.startsWith('mailto:')) { window.__mailto = e.destination.url; e.preventDefault(); } });")
    problems = []
    with open_page(env.browser, env.url("", "kk"), init_script=block) as (page, log):
        texts = i18n(page)["kk"]
        fill_and_submit(page, name, email, message)
        page.wait_for_timeout(300)
        # app.js stores the draft URL it navigates to on the form (the fallback link is the plain address).
        url = page.get_attribute("#contact-form", "data-draft-url") or ""
        note = page.inner_text("#form-note-text").strip() if page.is_visible("#form-note") else ""
        shown_address = page.inner_text("#form-note-address").strip()
    parts = urlsplit(url)
    params = parse_qs(parts.query, keep_blank_values=True)
    body, subject = params.get("body", [""])[0], params.get("subject", [""])[0]
    if parts.scheme != "mailto" or not parts.path:
        problems.append("not a mailto: URL (%r)" % url[:40])
    if sorted(params) != ["body", "subject"] or len(parts.query.split("&")) != 2:
        problems.append("query is not exactly subject+body: %s" % sorted(params))
    if not url.isascii() or "%26" not in parts.query:
        problems.append("URL not percent-encoded (non-ASCII or raw ampersand)")
    if subject != texts["form.subject"] + ": " + name:
        problems.append("subject=%r" % subject)
    if message.replace("\n", "\r\n") not in body or email not in body:
        problems.append("body does not contain message and email: %r" % body[:60])
    if note != texts["form.note"] or "@" not in shown_address:
        problems.append("note=%r address=%r" % (note[:30], shown_address))
    return verdict(problems, "mailto: URL with encoded Kazakh letters and &, note shown in kk, address shown")


def check_no_hscroll(env):
    problems = []
    for width in (320, 375, 768):
        problems += scroll_problems(env.browser, env, width)
    return verdict(problems, "no horizontal scroll and visible %s buttons at 320, 375, 768 px in %d languages" % ("/".join(LANGS).upper(), len(LANGS)))


def check_text_200(env):
    problems = []
    for lang in LANGS:
        # bypass_csp: the hosted site sends style-src 'self', which would block this injected <style>.
        with open_page(env.browser, env.url("", lang), 320, 700, bypass_csp=True) as (page, log):
            page.add_style_tag(content="html{font-size:200%}")
            m = page.evaluate("""() => {
              const range = document.createRange();
              range.selectNodeContents(document.querySelector('.site-name'));
              const root = document.documentElement;
              return {sw: root.scrollWidth, cw: root.clientWidth,
                lines: new Set([...range.getClientRects()].map(r => Math.round(r.top))).size,
                controls: [...document.querySelectorAll('.lang-switch button, [data-testid="menu"]')].map(e => {
                  const r = e.getBoundingClientRect();
                  return {id: e.dataset.testid, inside: r.width > 0 && r.height > 0 && r.left >= 0 && r.top >= 0
                    && r.right <= root.clientWidth && r.bottom <= innerHeight}; })}; }""")
        if m["sw"] > m["cw"]:
            problems.append("%s: scrollWidth %d > %d" % (lang, m["sw"], m["cw"]))
        if m["lines"] > 2:
            problems.append("%s: site name on %d lines" % (lang, m["lines"]))
        outside = [c["id"] for c in m["controls"] if not c["inside"]]
        if len(m["controls"]) != len(LANGS) + 1 or outside:
            problems.append("%s: %d controls, outside the viewport: %s" % (lang, len(m["controls"]), outside))
    return verdict(problems, "320 px with 200%% text in %s: no horizontal scroll, name on <= 2 lines, %d controls in view" % (LANG_LIST, len(LANGS) + 1))


def check_menu(env):
    problems = []
    for width in (320, 375):
        with open_page(env.browser, env.url("", "en"), width, 700) as (page, log):
            button, link = page.locator('[data-testid="menu"]'), page.locator('#section-nav a[href="#education"]')
            is_closed = lambda: not link.is_visible() and button.get_attribute("aria-expanded") == "false"
            if not button.is_visible():
                problems.append("%dpx: menu button not visible" % width)
                continue
            if link.is_visible():
                problems.append("%dpx: links visible while menu is closed" % width)
            button.click()
            count = page.locator("#section-nav a:visible").count()
            if button.get_attribute("aria-expanded") != "true" or count != len(SECTIONS):
                problems.append("%dpx: menu opened with %d links" % (width, count))
            button.click()
            if not is_closed():
                problems.append("%dpx: second click does not close" % width)
            button.click()
            page.keyboard.press("Escape")
            if not is_closed():
                problems.append("%dpx: Escape does not close" % width)
            button.click()
            link.click()
            if not is_closed():
                problems.append("%dpx: choosing a link does not close" % width)
    with open_page(env.browser, env.url("", "en"), 768, 700) as (page, log):
        if page.locator('[data-testid="menu"]').is_visible() or not page.locator('#section-nav a[href="#education"]').is_visible():
            problems.append("768px: expected visible links and no menu button")
    return verdict(problems, "menu button opens/closes section links; Escape and link click close it; 768 px shows links")


def check_skip_link(env):
    problems = []
    with open_page(env.browser, env.url()) as (page, log):
        page.keyboard.press("Tab")
        first = page.evaluate(FOCUS_JS)
        if "skip-link" not in first["cls"] or first["top"] < 0:
            problems.append("first Tab focuses %s.%s (top=%d)" % (first["tag"], first["cls"], first["top"]))
        page.keyboard.press("Enter")
        if not page.url.endswith("#main") or page.evaluate(FOCUS_JS)["id"] != "main":
            problems.append("skip link does not move focus to #main")
    return verdict(problems, "first Tab focuses the visible skip link; Enter moves focus to main")


def check_focus_outline(env):
    problems = []
    with open_page(env.browser, env.url("", "en")) as (page, log):
        total = page.evaluate(FOCUSABLE_COUNT_JS)
        for _ in range(total):
            page.keyboard.press("Tab")
            f = page.evaluate(FOCUS_JS)
            if f["tag"] == "body":
                problems.append("focus left the page early")
                break
            if (f["outline"] == "none" or f["width"] == 0) and f["shadow"] == "none":
                problems.append("no focus outline on %s %r" % (f["tag"], f["label"]))
    return verdict(problems, "all %d links, buttons and fields show a focus outline" % total)


def check_privacy(env):
    problems = []
    for lang in LANGS:
        with open_page(env.browser, env.url("", lang)) as (page, log):
            text = page.inner_text("#privacy")
        missing = [w for w in PRIVACY_WORDS[lang] if not re.search(w, text, re.IGNORECASE)]
        if missing:
            problems.append("%s: missing %s" % (lang, missing))
    return verdict(problems, "privacy text covers localStorage, own cookies, trackers, host cookie, omitted details in %d languages" % len(LANGS))


def check_404(env):
    problems, note = [], ""
    with open_page(env.browser, env.url("", "ru")) as (page, log):
        response = page.goto(urljoin(env.base, "definitely-missing-page-xq7"))
        page.wait_for_load_state("load")
        custom = page.locator(".notfound").count() > 0 and page.locator(LANG_BUTTON.format("ru")).count() > 0
        if custom:
            wait_for_site(page)
            status = page.evaluate("(performance.getEntriesByType('navigation')[0] || {}).responseStatus || 0") or response.status
            if status != 404:
                problems.append("missing URL answers %d, expected 404" % status)
            note = "missing URL served the custom page"
        elif env.is_local():
            page.goto(urljoin(env.base, "/404.html"))
            wait_for_site(page)
            note = "local server does not map 404: loaded /404.html directly; CHECK THE SERVER MAPPING ON THE HOSTED SITE"
        else:
            problems.append("hosted server does not serve the custom 404 page (ErrorDocument)")
        if not problems:
            texts = i18n(page)["ru"]
            if html_lang(page) != "ru" or page.text_content("h1").strip() != texts["notfound.heading"]:
                problems.append("404 page not in the stored language (lang=%s)" % html_lang(page))
            home = page.locator('main a[href="/"]')
            if home.count() == 0:
                problems.append("no link to / on the 404 page")
            else:
                home.first.click()
                page.wait_for_load_state("load")
                if urlsplit(page.url).path != "/" or page.locator('[data-section="intro"]').count() == 0:
                    problems.append("link did not lead to the home page (%s)" % page.url)
    return verdict(problems, "custom 404 in ru with a link to /; " + note)


def check_no_http_urls(env):
    problems = []
    with open_page(env.browser, env.url()) as (page, log):
        assets = page.evaluate("""() => [...document.querySelectorAll('link[href], script[src]')]
          .map(e => e.href || e.src)""")
        sources = {"index.html": env.url(), "404.html": env.url("404.html")}
        sources.update({urlsplit(a).path: a for a in assets})
        for label, url in sources.items():
            if urlsplit(url).netloc != urlsplit(env.base).netloc:
                problems.append("external asset: " + url)
                continue
            text = page.context.request.get(url).text()
            patterns = [r"""\b(?:src|href|action|poster|srcset)\s*=\s*["']?\s*http://""", r"url\(\s*[\"']?\s*http://",
                        r"""@import\s+["']http://""", r"""["'`]http://(?!www\.w3\.org)"""]
            for pattern in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    problems.append("%s contains an http:// URL (%s)" % (label, pattern[:18]))
    return verdict(problems, "no http:// in src, href, CSS url() or scripts (%d files scanned)" % len(sources))


def check_console_and_requests(env):
    problems = []
    for path in ["", "404.html"]:
        with open_page(env.browser, env.url(path)) as (page, log):
            for lang in LANGS:
                page.click(LANG_BUTTON.format(lang))
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(300)
            base_host = urlsplit(env.base).netloc
            insecure = [u for u in log.requests if u.startswith("http://") and urlsplit(u).netloc != base_host]
            insecure += [u for u in log.requests if u.startswith("http://") and env.base.startswith("https")]
            for kind, items in [("console/page errors", log.errors), ("failed requests", log.failed),
                                ("HTTP >= 400", log.bad), ("insecure requests", insecure)]:
                if items:
                    problems.append("%s: %s %s" % (path or "index", kind, items[:2]))
    return verdict(problems, "no console errors, failed requests, error responses or http:// requests on index and 404")


def check_https_redirect(env):
    if not env.base.startswith("https://"):
        return True, "n/a: BASE_URL is not https; run against the hosted address to test the redirect"
    http_url = "http://" + env.base[len("https://"):]
    with open_page(env.browser) as (page, log):
        page.goto(http_url, wait_until="load")
        wait_for_site(page)
        final = page.url
    return final.startswith("https://"), "%s -> %s" % (http_url, final)


def check_i18n_keys(env):
    problems, used = [], set()
    for path in ["", "404.html"]:
        with open_page(env.browser, env.url(path)) as (page, log):
            dictionary = i18n(page)
            used.update(page.evaluate(KEYS_USED_JS))
    all_keys = set().union(*[set(dictionary[l]) for l in LANGS])
    for lang in LANGS:
        missing = sorted(all_keys - set(dictionary[lang]))
        empty = [k for k, v in dictionary[lang].items() if not str(v).strip()]
        if missing or empty:
            problems.append("%s: missing %s empty %s" % (lang, missing[:4], empty[:4]))
    unknown = sorted(k for k in used if k not in dictionary["en"])
    if unknown:
        problems.append("keys used in HTML but not defined: %s" % unknown[:4])
    return verdict(problems, "%d keys identical in %s; all %d keys used in HTML exist" % (len(all_keys), LANG_LIST, len(used)))


def check_no_todo(env):
    problems = []
    with open_page(env.browser, env.url("", "en")) as (page, log):
        for section in SECTIONS:
            if "TODO" in page.inner_text('[data-section="%s"]' % section):
                problems.append("TODO left in " + section)
        try:
            recipient = page.evaluate("CONTACT_EMAIL")
        except Exception:
            recipient = ""
        if "TODO" in recipient or "example.com" in recipient:
            problems.append("placeholder recipient %r in app.js" % recipient)
    return verdict(problems, "no TODO placeholders and a real recipient address")


def check_browsers(env):
    problems = ["%s: could not launch (%s)" % (n, e) for n, e in env.launch_errors.items()]
    for name, browser in env.browsers.items():
        problems += ["%s: %s" % (name, p) for p in switching_problems(browser, env.url())]
        problems += ["%s: %s" % (name, p) for p in scroll_problems(browser, env, 375)]
    return verdict(problems, "language switching and 375 px layout OK in: " + ", ".join(env.browsers))


CHECKS = [
    ("T-01", ["AC-13"], "content", check_markers_index),
    ("T-02", ["AC-13"], "content", check_markers_404),
    ("T-03", ["AC-01", "AC-02"], "language", check_switching),
    ("T-04", ["AC-01", "AC-02"], "language", check_no_english_leftovers),
    ("T-05", ["AC-03"], "language", check_persistence),
    ("T-06", ["AC-03", "AC-15"], "language", check_initial_order),
    ("T-07", ["AC-15"], "language", check_bad_storage),
    ("T-08", ["AC-04"], "navigation", check_education_nav),
    ("T-09", ["AC-05"], "content", check_subjects),
    ("T-10", ["AC-06"], "links", check_project_links),
    ("T-11", ["AC-14"], "links", check_internal_links),
    ("T-12", ["AC-07"], "forms", check_form_errors),
    ("T-13", ["AC-07"], "forms", check_form_rerender),
    ("T-14", ["AC-08"], "forms", check_mailto),
    ("T-15", ["AC-09"], "responsive", check_no_hscroll),
    ("T-16", ["AC-09"], "responsive", check_menu),
    ("T-17", ["AC-10"], "accessibility", check_skip_link),
    ("T-18", ["AC-10"], "accessibility", check_focus_outline),
    ("T-19", ["AC-11"], "content", check_privacy),
    ("T-20", ["AC-12"], "error-handling", check_404),
    ("T-21", ["AC-14"], "security", check_no_http_urls),
    ("T-22", ["AC-14"], "deployed", check_console_and_requests),
    ("T-23", ["AC-14"], "deployed", check_https_redirect),
    ("T-24", [], "content", check_i18n_keys),
    ("T-25", [], "content", check_no_todo),
    ("T-26", ["AC-01", "AC-09"], "compatibility", check_browsers),
    ("T-27", ["AC-09"], "responsive", check_text_200),
]


def main():
    parser = argparse.ArgumentParser(description="Automated checks for the personal site.")
    parser.add_argument("base_url")
    parser.add_argument("--browsers", default="chromium")
    parser.add_argument("--json", dest="json_path")
    parser.add_argument("--external", action="store_true", help="also request every external link")
    args = parser.parse_args()
    base = args.base_url if args.base_url.endswith("/") else args.base_url + "/"

    with sync_playwright() as playwright:
        browsers, launch_errors = {}, {}
        for name in [n.strip() for n in args.browsers.split(",") if n.strip()]:
            try:
                # CHROMIUM_ARGS lets a run map the host name to an IP while DNS is still propagating,
                # for example: CHROMIUM_ARGS="--host-resolver-rules=MAP example.com 203.0.113.5"
                extra = os.environ.get("CHROMIUM_ARGS", "").split("|") if name == "chromium" and os.environ.get("CHROMIUM_ARGS") else []
                browsers[name] = getattr(playwright, name).launch(args=extra)
            except Exception as exc:
                launch_errors[name] = str(exc).strip().splitlines()[0][:80]
        if not browsers:
            print("No browser could be launched: %s" % launch_errors)
            return 2
        env = Env(base, browsers, launch_errors, args.external)
        results = []
        for test_id, acs, category, func in CHECKS:
            try:
                ok, actual = func(env)
            except Exception as exc:
                ok, actual = False, "exception: %s" % str(exc).strip().splitlines()[0][:200]
            results.append({"id": test_id, "ac": ",".join(acs) or "-", "category": category,
                            "result": "PASS" if ok else "FAIL", "actual": actual})
        for browser in browsers.values():
            browser.close()

    print("%-5s  %-13s  %-14s  %-6s  %s" % ("ID", "AC", "Category", "Result", "Actual"))
    for r in results:
        print("%-5s  %-13s  %-14s  %-6s  %s" % (r["id"], r["ac"], r["category"], r["result"], r["actual"][:150]))
    failed = [r["id"] for r in results if r["result"] == "FAIL"]
    print("\n%d checks, %d passed, %d failed%s (browsers: %s, base: %s)" % (
        len(results), len(results) - len(failed), len(failed), ": " + ", ".join(failed) if failed else "",
        ", ".join(browsers), base))
    if args.json_path:
        with open(args.json_path, "w", encoding="utf-8") as handle:
            json.dump(results, handle, ensure_ascii=False, indent=2)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
