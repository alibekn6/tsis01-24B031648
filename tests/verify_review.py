"""Reproduces the review findings F-04 ... F-08 in a browser. usage: python -I scripts/verify_review.py URL"""
import sys
from playwright.sync_api import sync_playwright
url = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    # F-04: i18n.js fails to load on a phone
    c = b.new_context(viewport={'width': 375, 'height': 812}); pg = c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:80]))
    pg.route('**/i18n.js*', lambda r: r.abort()); pg.goto(url)
    if pg.is_visible('[data-testid="menu"]'):
        pg.click('[data-testid="menu"]'); pg.wait_for_timeout(200)
    print('F-04 i18n.js blocked: page errors', errs, '| menu button visible:', pg.is_visible('[data-testid="menu"]'), '| menu aria-expanded:', pg.get_attribute('[data-testid="menu"]', 'aria-expanded'),
          '| nav links visible:', pg.is_visible('#section-nav'), '| submit disabled:', pg.is_disabled('#contact-form [type=submit]'))
    c.close()
    # F-06: Tab past the last menu link
    c = b.new_context(viewport={'width': 375, 'height': 812}); pg = c.new_page(); pg.goto(url + '?lang=en')
    pg.click('[data-testid="menu"]'); pg.focus('#section-nav a[href="#privacy"]'); pg.keyboard.press('Tab'); pg.wait_for_timeout(200)
    info = pg.evaluate("""() => { const a=document.activeElement, r=a.getBoundingClientRect(), n=document.getElementById('section-nav').getBoundingClientRect();
        return {focused:a.getAttribute('href')||a.tagName, focusTop:Math.round(r.top), navBottom:Math.round(n.bottom), expanded:document.querySelector('[data-testid=menu]').getAttribute('aria-expanded')} }""")
    print('F-06 after Tab past the menu:', info, '-> focused element covered by the open panel' if info['expanded'] == 'true' and info['focusTop'] < info['navBottom'] else '')
    c.close()
    # F-07 / F-08: long message and stale draft link
    c = b.new_context(viewport={'width': 1280, 'height': 800}); pg = c.new_page(); pg.goto(url + '?lang=ru')
    pg.evaluate("window.navigation && navigation.addEventListener('navigate', e => { if (e.destination.url.startsWith('mailto:')) e.preventDefault(); })")
    pg.fill('#name', 'Тест'); pg.fill('#email', 'a@b.kz'); pg.fill('#message', 'Қ' * 1500)
    pg.click('#contact-form [type=submit]'); pg.wait_for_timeout(200)
    href = pg.get_attribute('#form-note-address', 'href'); draft = pg.get_attribute('#contact-form', 'data-draft-url') or href
    print('F-07 fallback link:', href[:40], '(length %d)' % len(href), '| draft URL length with a 1500-letter Kazakh message:', len(draft))
    pg.fill('#message', 'new text'); pg.click('[data-testid="lang-en"]'); pg.wait_for_timeout(200)
    href2 = pg.get_attribute('#contact-form', 'data-draft-url') or ''
    print('F-08 after editing the message and switching to EN: note visible:', pg.is_visible('#form-note'), '| link still holds the old message:', '%D2%9A' in href2, '| subject still Russian:', '%D0%A1%D0%BE%D0%BE' in href2 or 'D0' in href2.split('&body')[0])
    c.close(); b.close()
def lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
def over(alpha, bg): return tuple((alpha * 1 + (1 - alpha) * v) for v in bg)
def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)
bg = tuple(int('08090a'[i:i+2], 16) / 255 for i in (0, 2, 4))
for alpha in (0.08, 0.16, 0.38, 0.45):
    print(f'F-05 border rgba(255,255,255,{alpha}) on #08090a: {cr(over(alpha, bg), bg):.2f}:1')
