# Learning from mistakes

A mistake is finished only when it cannot come back silently.

## After every fault or correction from the owner

1. Write what happened and what it did to a person using the site.
2. Find the real cause. "I forgot" is not a cause: what allowed it?
3. Choose the strongest guard that fits: a constraint, then an automated test, then an automated check, then a written rule.
4. Search for the same mistake elsewhere in the project.
5. Add an entry to the project's `LESSONS.md`:

```
## <short title> (<date>)
Happened: <what a person saw>
Cause: <the real reason>
Guard: <test, constraint or rule, and where it is>
```

A correction of taste or wording from the owner is also a lesson: record it as their preference and stop undoing it.

Read `LESSONS.md` at the start of each phase. Merge repeated entries and delete those that a test now covers completely.

## Lessons this skill starts with

| Lesson | Guard |
|---|---|
| Two people edit one record and the last save wins silently | version number and a conflict message |
| Saving a form clears a value whose option was hidden from the list | send only changed fields; always show the current value |
| A double click creates two orders | unique request number in the database |
| Opening a second database connection inside a request freezes the site under load | one connection per request; test with many visitors |
| Waiting requests take every worker, and 100 visitors freeze a site that passed all its tests | wait for a connection without holding a worker; load a real server |
| The visitor sees "booked", then the save fails | commit before answering; test a failure at commit |
| The checks report a clean dashboard they never opened | run them signed in, once per role |
| A migration meant for the test database runs on another one | print the target before running |
| New code goes live before the column it needs | write the order of migration and deployment in the plan |
| Times appear in UTC to the owner | one shared function for display |
| A list is fast with 10 rows and unusable with 2,000 | sample data with realistic volume |
| A scanner's time limit skips the largest file and reports "clean" | plant a fault first |
| An accessibility tool misses weak contrast on numbers | measure it separately and look |
| After a restart, visitors briefly see default texts | load saved settings before serving |
| A backup job stops and nobody notices | alert when a backup is missing |
| A deployment succeeds but the old files are still served | compare the live files with the version |

## Improving this skill

When a lesson would help **every** project, propose it to the owner as a change to this skill:

- Remove names, addresses, numbers and anything private first.
- Put it in the file for its area. Replace or sharpen an old rule before adding a new one.
- Keep `SKILL.md` short: details belong in the reference files.
- Try the changed skill on a small project before publishing it.

Never change or publish the skill without the owner's yes.
