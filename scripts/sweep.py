"""Open every page of a site in a real browser at several widths and list what is wrong.

Example: python sweep.py http://127.0.0.1:8000/ar/ http://127.0.0.1:8000/en/ --axe axe.min.js
Only opens pages (GET). Finds pages by following links from the given addresses.
"""

import argparse
import collections
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urldefrag, urlsplit

from playwright.sync_api import Error, sync_playwright

from load import sign_in

SKIP = re.compile(r"log-?out|sign-?out|delete|remove|unsubscribe", re.I)  # links that may change something
FILE = re.compile(r"\.(pdf|zip|docx?|xlsx?|jpe?g|png|webp|avif|svg|mp4|xml|csv)$", re.I)
WATCH = """() => { window.__lcp = window.__cls = window.__long = 0;
  const on = (type, f) => { try { new PerformanceObserver(l => l.getEntries().forEach(f)).observe({type, buffered: true}) } catch {} };
  on('largest-contentful-paint', e => __lcp = e.startTime);
  on('layout-shift', e => { if (!e.hadRecentInput) __cls += e.value });
  on('longtask', e => __long = Math.max(__long, e.duration)); }"""
LOOK = """() => {
  const W = document.documentElement.clientWidth, out = [], add = (k, d) => out.push([k, d]);
  const name = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + e.classList[0] : '');
  const seen = e => e.checkVisibility ? e.checkVisibility({opacityProperty: true, visibilityProperty: true}) : !!e.offsetParent;
  const clipped = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement)
    { const s = getComputedStyle(p); if (s.overflowX !== 'visible' || ['absolute', 'fixed'].includes(s.position)) return true } return false };
  if (document.documentElement.scrollWidth > W + 1) add('sideways scroll', (document.documentElement.scrollWidth - W) + 'px');
  for (const e of document.querySelectorAll('body *')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (!r.width || !r.height || !seen(e)) continue;
    if (r.width > 2 && (r.right > W + 1 || r.left < -1) && !['absolute', 'fixed'].includes(s.position) && !clipped(e)) add('outside the screen', name(e));
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim());
    if (own && parseFloat(s.fontSize) < 12) add('text under 12px', name(e) + ' ' + s.fontSize);
    if (W < 800 && e.matches('a[href],button,select,input:not([type=hidden])') && s.display !== 'inline'
        && (r.width < 24 || r.height < 24) && !e.labels?.length) add('touch target under 24px', name(e));
  }
  for (const i of document.images) {
    if (!i.hasAttribute('alt')) add('image without alt', i.currentSrc || i.src);
    if (i.complete && !i.naturalWidth && (i.currentSrc || i.src)) add('broken image', i.currentSrc || i.src);
    const need = i.clientWidth * devicePixelRatio;
    if (seen(i) && need && i.naturalWidth > 600 && i.naturalWidth > need * 2.5) add('image much larger than shown', `${i.naturalWidth}px for ${Math.round(need)}px ${i.currentSrc}`);
  }
  const root = document.documentElement, h1 = document.querySelectorAll('h1').length;
  if (h1 !== 1) add('h1 count is not 1', String(h1));
  if (!root.lang) add('no lang on <html>', ''); if (!document.title) add('no title', '');
  if (/^(ar|ckb|ku|fa|ur|he)/.test(root.lang) && getComputedStyle(root).direction !== 'rtl') add('language needs dir=rtl', root.lang);
  if (!document.body.innerText.trim()) add('blank page', '');
  return out }"""


def main(a) -> int:
    starts = [urldefrag(u)[0] for u in a.start]
    site = {urlsplit(u).netloc for u in starts}
    found = collections.defaultdict(list)
    note = lambda kind, what, where: found[(kind, str(what)[:150])].append(where)  # noqa: E731
    with sync_playwright() as p:
        engine = getattr(p, a.browser) if a.browser in ("firefox", "webkit") else p.chromium
        b = engine.launch(channel=a.browser if a.browser in ("msedge", "chrome") else None)
        axe = Path(a.axe).read_text(encoding="utf8") if a.axe else None

        # 1. find the pages
        c = b.new_context(ignore_https_errors=all(h.startswith(("localhost", "127.")) for h in site))
        sign_in(c, starts[0], a.cookie)
        g, pages, queue, links, per = c.new_page(), [], list(starts), {}, collections.Counter()
        left_out, tried = 0, set()
        while queue:
            url = queue.pop(0)
            group = url.rstrip("/").rsplit("/", 1)[0]
            if url in tried:
                continue
            if len(pages) >= a.max_pages or (per[group] >= a.per_folder and url not in starts):
                left_out += 1
                continue
            tried.add(url)
            try:
                r = g.goto(url, wait_until="domcontentloaded")
            except Error as e:
                note("page does not open", e.message.splitlines()[0], url)
                continue
            if r and r.status >= 400:
                note("broken link", f"{r.status} {unquote(url)}", links.get(url, "start"))
                continue
            if "html" not in (r.headers.get("content-type", "") if r else ""):
                continue
            pages.append(url)
            per[group] += 1
            for href in g.eval_on_selector_all("a[href]", "x => x.map(e => e.href)"):
                href = urldefrag(href)[0]
                if not href.startswith("http") or href in links or SKIP.search(href):
                    continue
                links[href] = url
                u = urlsplit(href)
                if u.netloc in site and not u.query and not FILE.search(u.path):
                    queue.append(href)
        # 2. every other link only has to answer
        rest = [h for h in links if h not in tried and (urlsplit(h).netloc in site or a.external)]
        for href in rest[: a.max_links]:
            try:
                s = c.request.get(href, timeout=20000).status
            except Error as e:
                s = e.message.splitlines()[0]
            if s != 429 and (not isinstance(s, int) or s >= 400):
                note("broken link", f"{s} {unquote(href)}", links[href])
        c.close()

        # 3. look at each page
        views = [(w, "light") for w in a.widths] + ([] if a.no_dark else [(390, "dark")])
        for w, scheme in views:
            c = b.new_context(
                viewport={"width": w, "height": 844}, color_scheme=scheme, bypass_csp=True,
                reduced_motion="reduce", ignore_https_errors=all(h.startswith(("localhost", "127.")) for h in site),
            )
            c.add_init_script(f"({WATCH})()")
            sign_in(c, starts[0], a.cookie)
            g, errors, sent = c.new_page(), [], []
            g.on("console", lambda m: errors.append(("console error", m.text)) if m.type == "error" and "Failed to load resource" not in m.text else None)
            g.on("pageerror", lambda e: errors.append(("JavaScript error", e)))
            g.on("response", lambda r: errors.append(("failed request", f"{r.status} {r.url}")) if r.status >= 400 else None)
            g.on("request", lambda r: sent.append(r.url) if r.method == "GET" and r.url.startswith("http") else None)
            for url in pages:
                errors.clear()
                sent.clear()
                where = f"{unquote(urlsplit(url).path)} @{w}{' dark' if scheme == 'dark' else ''}"
                try:
                    g.goto(url, wait_until="load")
                    # wake lazy pictures up, then give them a moment
                    g.evaluate("""async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 30)) } scrollTo(0, 0) }""")
                    try:
                        g.wait_for_load_state("networkidle", timeout=5000)
                    except Error:
                        pass  # pages with a live connection never go idle
                    for kind, what in g.evaluate(LOOK):
                        note(kind, what, where)
                    lcp, cls, long = g.evaluate("[window.__lcp, window.__cls, window.__long]")
                    size = g.evaluate("performance.getEntriesByType('resource').concat(performance.getEntriesByType('navigation')).reduce((n, e) => n + (e.transferSize || 0), 0)")
                    if axe:
                        g.evaluate(axe)
                        for v in g.evaluate("axe.run(document, {iframes: false}).then(r => r.violations.flatMap(v => v.nodes.map(n => [v.impact, v.id, n.target.join(' ')])))"):
                            note(f"accessibility: {v[0]}", f"{v[1]} {v[2]}", where)
                except Error as e:
                    note("page check failed", e.message.splitlines()[0], where)
                    continue
                if lcp > 2500:
                    note("slow main content (over 2.5 s)", "", f"{where} {lcp / 1000:.1f}s")
                if cls > 0.1:
                    note("content jumps while loading", "", f"{where} {cls:.2f}")
                if long > 200:
                    note("page froze over 200 ms", "", f"{where} {long:.0f}ms")
                if size > 2_000_000:
                    note("page heavier than 2 MB", "", f"{where} {size / 1e6:.1f}MB")
                for u, n in collections.Counter(sent).items():
                    if n > 1 and u != url:
                        note("requested more than once", u, where)
                for kind, what in errors:
                    note(kind, what, where)
            c.close()
        b.close()

    for (kind, what), where in sorted(found.items()):
        print(f"{kind}: {what}\n    {len(where)}x, e.g. {', '.join(where[:3])}")
    print(f"\n{a.browser}: {len(pages)} pages x {len(views)} views, {len(links)} links, {len(found)} kinds of finding")
    if left_out:
        print(f"NOT opened: {left_out} links past --max-pages or --per-folder")
    if len(rest) > a.max_links:
        print(f"NOT tried: {len(rest) - a.max_links} links past --max-links")
    if not a.external:
        print("NOT tried: links to other sites (--external)")
    if not axe:
        print("NOT run: accessibility rules (--axe)")
    if a.browser in ("firefox", "webkit"):
        print("NOT measured: freezes and jumps, which only Chromium browsers report")
    if not pages:
        print("No page opened: nothing was checked")
    return 1 if found or not pages else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("start", nargs="+", help="home page address, one per language")
    p.add_argument("--browser", default="msedge", choices=["msedge", "chrome", "chromium", "firefox", "webkit"])
    p.add_argument("--widths", type=int, nargs="+", default=[1440, 1280, 1024, 820, 390, 375, 320])
    p.add_argument("--axe", help="path to axe.min.js")
    p.add_argument("--cookie", metavar="NAME=VALUE", help="session of a test account, to check signed-in pages of a local copy")
    p.add_argument("--external", action="store_true", help="also request links to other sites")
    p.add_argument("--no-dark", action="store_true")
    p.add_argument("--max-pages", type=int, default=60)
    p.add_argument("--per-folder", type=int, default=12, help="pages of one kind, such as /products/*")
    p.add_argument("--max-links", type=int, default=300)
    sys.exit(main(p.parse_args()))
