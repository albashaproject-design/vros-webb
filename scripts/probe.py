"""HTTP checks: odd input, error pages, leaks, headers, compression, sitemap.

Example: python probe.py http://127.0.0.1:8000/ar/ --page products
Sends GET and HEAD only, except on a local site, where it also sends one POST to a missing page.
Odd input looks like an attack to a live site: it is skipped there unless --owner-approved is given.
"""

import argparse
import gzip
import http.client
import re
import ssl
import sys
import time
from urllib.parse import urljoin, urlsplit

from load import is_local

LEAK = re.compile(
    r"Traceback \(most recent|site-packages|sqlalchemy\.|psycopg|asyncpg\.|SQLSTATE|Fatal error:|"
    r"Stack trace:|at [\w.]+ \(.*\.js:\d+|node_modules|Whoops!|DEBUG = True",
)
results: list[bool] = []


def check(name: str, ok: bool, got: object = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  -> {got}" if got != "" and not ok else ""))


def fetch(url: str, method: str = "GET", headers: dict | None = None, body: bytes | None = None):
    """One request, redirects not followed. Returns status, headers, body, seconds."""
    u, t = urlsplit(url), time.perf_counter()
    if u.scheme == "https":
        ctx = ssl._create_unverified_context() if is_local(url) else ssl.create_default_context()
        c = http.client.HTTPSConnection(u.hostname, u.port, timeout=30, context=ctx)
    else:
        c = http.client.HTTPConnection(u.hostname, u.port, timeout=30)
    try:
        path = (u.path or "/") + (f"?{u.query}" if u.query else "")
        c.request(method, path, body, {"Accept": "text/html", "User-Agent": "vros-webb"} | (headers or {}))
        r = c.getresponse()
        return r.status, r.headers, r.read(), time.perf_counter() - t
    finally:
        c.close()


def main(a) -> int:
    home = a.home
    origin = "{0.scheme}://{0.netloc}".format(urlsplit(home))
    status, head, body, _ = fetch(home)
    html = body.decode("utf8", "replace")
    check("home answers 200", status == 200, f"{status} {head.get('location', '')}")
    check("HEAD works", fetch(home, "HEAD")[0] == 200)

    missing = urljoin(home, "vros-webb-no-such-page")
    status, _, miss, _ = fetch(missing)
    text = miss.decode("utf8", "replace")
    check("missing page is a real 404", status == 404, status)
    check("missing page is a designed page with a link out", "<html" in text.lower() and "href=" in text)
    check("missing page shows nothing technical", not LEAK.search(text), LEAK.search(text))

    pages = [urljoin(home, p) for p in a.page] or [home]
    odd = ["%00", "%ff%fe", "?x=%00", "?page=-1", "?page=abc", "?page=" + "9" * 25, "?q=%00", "?q=%ff"]
    odd += ["?q=" + "a" * 4000, "?q='%22%3Cscript%3E", "?page=1&page=2", "/../../etc/passwd"]
    if not is_local(home) and not a.owner_approved:
        print("SKIP  odd input: not a local site. Test it on a local copy, or ask the owner first.")
        pages = []
    for page in pages:
        bad = []
        for o in odd:
            try:
                s, _, b, sec = fetch(page + o)
            except (OSError, http.client.HTTPException) as e:
                bad.append(f"{o[:20]} {type(e).__name__}")
                continue
            if s >= 500 or LEAK.search(b.decode("utf8", "replace")) or b"\"%3Cscript" in b or b"'\"<script>" in b:
                bad.append(f"{o[:20]} {s}")
            elif sec > 3:
                bad.append(f"{o[:20]} took {sec:.1f}s")
        check(f"odd input is handled: {urlsplit(page).path}", not bad, bad)
    if is_local(home):
        s, _, b, _ = fetch(missing, "POST", {"Content-Type": "application/x-www-form-urlencoded"}, b"a=b")
        check("unexpected POST is refused cleanly", 400 <= s < 500 and not LEAK.search(b.decode("utf8", "replace")), s)

    exposed = []
    for f in (".env", ".git/HEAD", "backup.sql", "db.sqlite3", "config.php.bak", "openapi.json", "docs", "phpinfo.php"):
        s, _, b, _ = fetch(f"{origin}/{f}")
        if s == 200 and b[:400] != miss[:400] and b[:400] != body[:400]:
            exposed.append(f)
    check("private files and API docs are not public", not exposed, exposed)

    for h in ("content-security-policy", "x-content-type-options", "referrer-policy"):
        check(f"header {h}", h in head, "missing")
    csp = head.get("content-security-policy", "")
    check("cannot be framed by other sites", "frame-ancestors" in csp or "x-frame-options" in head, "missing")
    if home.startswith("https:"):
        check("HSTS", "strict-transport-security" in head, "missing")
        if not is_local(home):
            s, h, _, _ = fetch("http" + home[5:])
            check("http goes to https", s in (301, 302, 307, 308) and h.get("location", "").startswith("https:"), s)
    for cookie in head.get_all("set-cookie") or []:
        low = cookie.lower()
        ok = "samesite" in low and "httponly" in low and ("secure" in low or not home.startswith("https:"))
        check(f"cookie {cookie.split('=')[0]} flags", ok, cookie.split(";", 1)[-1])

    css = re.search(r'href="([^"]+\.css[^"]*)"', html)
    for label, url in (("page", home), ("stylesheet", urljoin(home, css[1]) if css else None)):
        if not url:
            continue
        _, h, b, _ = fetch(url, headers={"Accept-Encoding": "gzip, br, zstd"})
        check(
            f"{label} is compressed (a proxy may do it in production)",
            "content-encoding" in h or len(b) < 1500,
            f"{len(b) // 1024} KB sent, {len(gzip.compress(b)) // 1024} KB possible",
        )
        if label == "stylesheet":
            check("stylesheet is cached by browsers", "cache-control" in h or "etag" in h, "no cache headers")

    s, _, b, _ = fetch(f"{origin}/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", b.decode("utf8", "replace"))
    check("sitemap.xml lists pages", s == 200 and bool(urls), s)
    dead = []
    for u in urls[:100]:  # its addresses may name the public domain: check the same path here
        p = urlsplit(u.replace("&amp;", "&"))
        code = fetch(origin + (p.path or "/") + (f"?{p.query}" if p.query else ""))[0]
        if code != 200:
            dead.append(f"{code} {p.path}")
    if urls:
        check(f"sitemap pages open ({min(len(urls), 100)} of {len(urls)} tried)", not dead, dead[:5])
    print(f"\n{sum(results)} of {len(results)} passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("home", help="address of the home page")
    p.add_argument("--page", action="append", default=[], help="page to send odd input to, relative to home; repeatable")
    p.add_argument("--owner-approved", action="store_true", help="the owner agreed to odd input on this live site")
    sys.exit(main(p.parse_args()))
