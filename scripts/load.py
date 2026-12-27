"""Closed-loop load test: N visitors, each asking again as soon as it is answered.

Example: python load.py http://127.0.0.1:8000/ "http://127.0.0.1:8000/products?q=a" -c 1 20 100 -s 8
A 429 means the site's rate limit answered, not that the site failed; a line with 429s is not a
speed measurement: use fewer clients or raise the limit on the test copy.
"""

import argparse
import asyncio
import collections
import ssl
import sys
import time
from urllib.parse import urlsplit


def is_local(url: str) -> bool:
    host = urlsplit(url).hostname or ""
    return host in ("localhost", "127.0.0.1", "::1") or host.endswith((".localhost", ".test"))


def sign_in(context, url: str, cookie: str | None) -> None:
    """Use a test account's session cookie, on a local copy only."""
    if cookie:
        if not is_local(url):
            sys.exit("Refused: --cookie works only on a local copy.")
        name, _, value = cookie.partition("=")
        context.add_cookies([{"name": name, "value": value, "url": url}])


async def visitor(u, path, end, out):
    r = w = None
    tls = None
    if u.scheme == "https":
        tls = ssl.create_default_context()
        if is_local(u.geturl()):  # local certificates are self-signed
            tls.check_hostname, tls.verify_mode = False, ssl.CERT_NONE
    while time.perf_counter() < end:
        t = time.perf_counter()
        try:
            async with asyncio.timeout(60):
                if w is None:
                    port = u.port or (443 if tls else 80)
                    r, w = await asyncio.open_connection(u.hostname, port, ssl=tls)
                w.write(
                    f"GET {path} HTTP/1.1\r\nHost: {u.netloc}\r\nAccept: text/html\r\n"
                    "Accept-Encoding: gzip\r\nUser-Agent: vros-webb\r\n\r\n".encode()
                )
                head = (await r.readuntil(b"\r\n\r\n")).lower()
                status, size = int(head.split(b" ", 2)[1]), 0
                if b"content-length:" in head:
                    size = int(head.split(b"content-length:")[1].split(b"\r\n")[0])
                    await r.readexactly(size)
                elif b"transfer-encoding: chunked" in head:
                    while n := int((await r.readline()).split(b";")[0].strip(), 16):
                        await r.readexactly(n + 2)
                        size += n
                    await r.readexactly(2)
                else:
                    size = len(await r.read())
                    w.close()
                    w = None
                if w and b"connection: close" in head:
                    w.close()
                    w = None
            out.append((time.perf_counter() - t, status, size))
        except Exception as e:  # every failure is a result to report
            out.append((time.perf_counter() - t, type(e).__name__, 0))
            if w:
                w.close()
            w = None
            await asyncio.sleep(0.05)
    if w:
        w.close()


async def main(a) -> int:
    failed = 0
    print(f"{'clients':>7} {'req/s':>8} {'p50 ms':>8} {'p95 ms':>8} {'worst':>8} {'KB':>6}  path / not 200")
    for url in a.url:
        u = urlsplit(url)
        path = (u.path or "/") + (f"?{u.query}" if u.query else "")
        for c in a.clients:
            out, t0 = [], time.perf_counter()
            await asyncio.gather(*(visitor(u, path, t0 + a.seconds, out) for _ in range(c)))
            took, ts = time.perf_counter() - t0, sorted(x[0] * 1000 for x in out)
            bad = collections.Counter(x[1] for x in out if x[1] != 200)
            failed += sum(n for s, n in bad.items() if s != 429)
            print(
                f"{c:>7} {len(out) / took:>8.1f} {ts[len(ts) // 2]:>8.0f} "
                f"{ts[int(len(ts) * 0.95)]:>8.0f} {ts[-1]:>8.0f} {out[-1][2] / 1024:>6.1f}  {path} {dict(bad) or ''}"
            )
    return 1 if failed else 0


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url", nargs="+", help="full address of a page")
    p.add_argument("-c", "--clients", type=int, nargs="+", default=[1, 20, 100])
    p.add_argument("-s", "--seconds", type=float, default=8)
    p.add_argument("--owner-approved", action="store_true", help="the owner agreed to load this host")
    a = p.parse_args()
    if not all(map(is_local, a.url)) and not a.owner_approved:
        sys.exit("Refused: this is not a local site. Load only a local copy, or ask the owner first.")
    sys.exit(asyncio.run(main(a)))
