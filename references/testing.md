# Full testing

Every item ends in one of four states: **pass, fail, not checked, does not apply**. Never drop one silently.

## Safety

- Use a disposable copy with its own database and invented data for anything that writes, attacks or loads the site.
- On a live site, only open pages.
- Stop and delete only what this test started.

## Tools in this skill

They need Python 3.11 or later with Playwright, and a browser. Paths are relative to this skill's folder. Ask before installing anything.

```
python scripts/design.py --self-test
python scripts/design.py http://127.0.0.1:8000/ --width 390
python scripts/design.py http://127.0.0.1:8000/ --width 1280
python scripts/sweep.py  http://127.0.0.1:8000/ --axe path/to/axe.min.js
python scripts/probe.py  http://127.0.0.1:8000/
python scripts/load.py   http://127.0.0.1:8000/ "http://127.0.0.1:8000/products?q=a"
python scripts/design.py http://127.0.0.1:8000/admin --cookie "session=VALUE"
```

| Script | What it finds |
|---|---|
| `sweep.py` | opens every page at seven widths and in dark mode: broken links and pictures, script errors, sideways scrolling, small text and touch targets, slow or jumping pages |
| `probe.py` | strange input, error pages, leaks, exposed files, headers, cookies, compression, site map |
| `load.py` | speed with 1, 20 and 100 visitors at once; it refuses a site that is not local |
| `design.py` | gradients, glass effects, type, colours, corners, contrast and filler text |

**Signed-in pages** (the dashboard) are not checked unless you pass `--cookie` to `sweep.py` and `design.py` with the session of a test account. It works only on a local copy. Run both with and without it, once per role.

Accessibility rules in `sweep.py` need the separate `axe-core` file. Without it, mark accessibility as mostly not checked. Use `127.0.0.1` rather than `localhost` when timing.

A clean result counts only from a tool that has caught a planted fault.

Test crowding on a real running server. A framework's built-in test client may run each request alone and hide a freeze. A test for a fault must fail on the old code first; if it passes there, it proves nothing. If a test run prints no result, treat it as failed.

## The checklist

**1. Faults.** Every page, link and button works. Every form is tried with good and bad input. The same record matches in the list, its page, the dashboard and search. An edit appears at once. Try three browsers.

**2. Speed.** Home page, search and long lists with thousands of records. Pictures are not larger than shown. Compare 1, 20 and 100 visitors, and state the computer and the data with every number.

**3. Loading.** Freeze the database: the visitor gets an answer within seconds. Turn off scripts: the main content still appears. A failed load says so and can be retried. Video plays on a phone.

**4. Freezing.** Click repeatedly, paste 100,000 characters, open a large table, use a slow connection, and stay in the site for 30 page changes.

**5. Use.** Count the taps for the visitor's main task and the administrator's daily task. An error keeps what was typed. Back returns to the same place and filters. Deleting asks first and names what goes. Search handles spelling variants and local digits.

**6. Look.** Do all of [design.md](design.md), in every language and theme, with the longest real names. Fixed bars do not cover the content.

**7. Error answers.** Not found, not signed in, not allowed, conflict, too large, wrong type, too many attempts, server error, database down, application down. Each gives a clear page with nothing technical, and the site recovers by itself.

**8. Phones and tablets.** Turn the screen while a menu is open. Use touch. Check on real phones that the keyboard does not cover the field. A small window or an emulator is only partial proof.

**9. Accessibility.** Finish the main task with the keyboard alone, with visible focus. Check labels, heading order, alternative text, contrast, 400% zoom, reduced motion, and a real screen reader if possible.

**10. Data.** Save every kind of field and read it back from the database. Two editors change one record. Three identical submissions arrive together. Leaving an unsaved form warns. Totals match a hand calculation. Exports have the right number of rows and readable letters. Check a record near midnight.

**11. Stability.** Run for ten minutes under light load: memory stays level and the log stays clean. Deploy a new version while people browse, then a broken version: does it return to the last good one?

**12. Security.** Do all of section 10 in [infrastructure.md](infrastructure.md), and try each rule in sections 1 and 2 by hand.

**13. Not AI-made.** Record the 18 checks of [design.md](design.md) one by one.

## Testing the tests

Break one important rule on purpose in the copy (a permission, a price, a limit). A test must fail. If none does, write that test, then undo the break.

## Report

1. The verdict in one or two sentences.
2. Faults, worst first: what the visitor suffers, how to repeat it, and whether it is fixed.
3. One line per section with its counts of the four states.
4. What was not checked, and why.

Fix, then run the **same** check again. A fix without a repeated check is not done.
