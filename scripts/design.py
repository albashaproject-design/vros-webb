"""Measure the signs of a generic, machine-made design: gradients, glass, too many sizes, colours and corners.

Example: python design.py http://127.0.0.1:8000/ http://127.0.0.1:8000/feedback
         python design.py http://127.0.0.1:8000/ --click "[data-product]"
         python design.py --self-test
Only opens pages (GET). A number over its limit is a question for the eye, not a verdict: look at the page too.
"""

import argparse
import sys

from playwright.sync_api import sync_playwright

from load import sign_in

# What is measured -> the most a consistent site needs on one page.
LIMITS = {
    "gradients": 1,
    "glass (backdrop-filter)": 0,
    "font families": 2,
    "font sizes": 8,
    "text colours": 8,
    "corner radii": 5,
    "shadows": 3,
    "looks of the main button": 3,
    "endless animations": 0,
    "transition: all": 0,
    "text under 12px": 0,
    "letter-spacing on Arabic": 0,  # it pulls joined letters apart
    "lines over 85 characters": 0,
    "emoji used as icons": 0,
    "filler text": 0,
    "weak contrast": 0,  # axe skips text made only of digits, such as a price
}
LOOK = r"""() => {
  const out = {}, add = (k, v, e) => { const m = out[k] ||= {}; m[v] ||= name(e) };
  const name = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + e.classList[0] : '');
  const rgba = c => { const n = (c.match(/[\d.]+/g) || []).map(Number); return n.length < 3 || !c.startsWith('rgb') ? null : [n[0], n[1], n[2], n[3] ?? 1] };
  const light = c => { const [r, g, b] = c.map(v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b };
  // null when the background is a picture, a gradient or see-through: judge those by eye
  const behind = e => { for (let p = e; p; p = p.parentElement) { const s = getComputedStyle(p), c = rgba(s.backgroundColor);
    if (s.backgroundImage !== 'none' || !c) return null; if (c[3] === 1) return c; if (c[3] > 0) return null } return [255, 255, 255, 1] };
  const contrast = (c, b) => { const [x, y] = [light(c.slice(0, 3).map((v, i) => v * c[3] + b[i] * (1 - c[3]))), light(b.slice(0, 3))].sort((m, n) => n - m); return (x + .05) / (y + .05) };
  const seen = e => e.checkVisibility({visibilityProperty: true}) && e.getBoundingClientRect().width > 1 && !e.closest('.skip-link');
  for (const e of document.querySelectorAll('body, body *')) {
    if (!seen(e) || (e.closest('svg') && e.tagName !== 'svg')) continue;
    for (const pseudo of ['', '::before', '::after']) {
      const s = getComputedStyle(e, pseudo || null);
      if (pseudo && s.content === 'none') continue;
      const at = name(e) + pseudo;
      if (s.backgroundImage.includes('gradient')) add('gradients', at, e);
      if ((s.backdropFilter || 'none') !== 'none') add('glass (backdrop-filter)', at, e);
      if (s.boxShadow !== 'none') add('shadows', s.boxShadow, e);
      if (s.animationName !== 'none' && s.animationIterationCount.includes('infinite')) add('endless animations', at, e);
    }
    const s = getComputedStyle(e), r = e.getBoundingClientRect(), px = parseFloat(s.fontSize);
    const corner = s.borderTopLeftRadius;
    if (corner !== '0px') add('corner radii', corner.endsWith('%') || parseFloat(corner) >= Math.min(r.width, r.height) / 2 ? 'round' : corner, e);
    if (s.transitionProperty === 'all' && parseFloat(s.transitionDuration) > 0) add('transition: all', name(e), e);
    if (e.matches('button, a[class*=btn], a[class*=button], [type=submit]') && s.backgroundColor !== 'rgba(0, 0, 0, 0)' && r.height >= 36 && r.width > 60)
      add('looks of the main button', [s.backgroundColor, corner].join(' '), e);
    const text = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data.trim()).join(' ').trim();
    if (!text) continue;
    add('font families', s.fontFamily.split(',')[0].replace(/["']/g, ''), e);
    add('font sizes', Math.round(px * 10) / 10 + 'px', e);
    add('text colours', s.color, e);
    if (px < 12) add('text under 12px', name(e), e);
    if (/[\u0600-\u06ff]/.test(text) && s.letterSpacing !== 'normal' && parseFloat(s.letterSpacing)) add('letter-spacing on Arabic', name(e) + ' ' + s.letterSpacing, e);
    const ink = rgba(s.color), back = behind(e), need = px >= 24 || (px >= 18.66 && +s.fontWeight >= 700) ? 3 : 4.5;
    if (ink && back && !e.closest(':disabled') && contrast(ink, back) < need) add('weak contrast', `${name(e)} ${contrast(ink, back).toFixed(1)}:1 "${text.slice(0, 20)}"`, e);
    // about 0.5em per character
    if (text.length > 85 && r.width / (px * 0.5) > 85) add('lines over 85 characters', name(e), e);
    if (/^\p{Extended_Pictographic}/u.test(text) && !/^[\u00a9\u00ae\u2122]/.test(text)) add('emoji used as icons', name(e) + ' ' + text.slice(0, 4), e);
    if (/lorem ipsum|your (text|company) here|نص تجريبي|هذا النص هو مثال/i.test(text)) add('filler text', name(e), e);
  }
  return out }"""


def measure(page) -> dict:
    return page.evaluate(LOOK)


def report(found: dict) -> int:
    over = 0
    for kind, limit in LIMITS.items():
        values = found.get(kind, {})
        bad = len(values) > limit
        over += bad
        print(f"  {'OVER' if bad else 'ok  '} {kind}: {len(values)} (limit {limit})")
        if bad:
            print("       " + "; ".join(f"{v} [{at}]" if at not in v else v for v, at in list(values.items())[:12]))
    return over


def self_test(page) -> int:
    """A page with every fault must be caught, and a plain page must pass."""
    many = "".join(f'<p style="font-size:{13 + i}px;color:rgb({i * 9},0,0);border-radius:{i + 1}px;box-shadow:0 {i}px 2px red;font-family:F{i}">x</p>'
                   f'<button style="width:90px;height:40px;background:rgb(0,{i * 9},9)">b</button>' for i in range(12))
    page.set_content("<style>@keyframes a{to{opacity:0}}</style>" + many +
                     '<div style="background:linear-gradient(red,blue)">x</div><div style="background:linear-gradient(red,tan)" id=b>x</div>'
                     '<div style="backdrop-filter:blur(2px);animation:a 1s infinite;transition:all 1s;font-size:9px">🚀 lorem ipsum</div>'
                     '<p style="letter-spacing:2px">عربي</p>' + f'<p style="width:1200px;font-size:14px">{"word " * 60}</p>'
                     '<p style="background:#3a281e;color:#7f5b24;font-size:40px">90-95</p>')
    found = measure(page)
    missed = [k for k, limit in LIMITS.items() if len(found.get(k, {})) <= limit]
    page.set_content('<h1>عنوان</h1><p>نص قصير</p><button style="height:40px;width:90px">زر</button>')
    false = [k for k, limit in LIMITS.items() if len(measure(page).get(k, {})) > limit]
    print(f"missed: {missed}  false alarms: {false}")
    return 1 if missed or false else 0


def main(a) -> int:
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=None if a.browser == "chromium" else a.browser)
        page = browser.new_page(viewport={"width": a.width, "height": 844}, ignore_https_errors=False)
        if a.self_test:
            return self_test(page)
        over = 0
        for url in a.url:
            sign_in(page.context, url, a.cookie)
            answer = page.goto(url, wait_until="load")
            page.wait_for_timeout(1000)
            if a.click:
                page.locator(a.click).first.click()
                page.wait_for_timeout(700)
            print(f"{url} @{a.width} ({answer.status})")
            over += report(measure(page))
        print(f"\n{len(a.url)} pages, {over} measures over their limit")
        return 1 if over else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url", nargs="*")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--click", metavar="CSS", help="click this first, to measure a dialog or an open menu")
    p.add_argument("--cookie", metavar="NAME=VALUE", help="session of a test account, to check signed-in pages of a local copy")
    p.add_argument("--browser", default="msedge", choices=["msedge", "chrome", "chromium"])
    p.add_argument("--self-test", action="store_true", help="prove the checks catch planted faults")
    a = p.parse_args()
    if not a.url and not a.self_test:
        p.error("give at least one address, or --self-test")
    sys.exit(main(a))
