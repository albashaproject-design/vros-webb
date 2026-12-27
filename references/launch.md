# Launch and updates

## 1. Before asking for the yes

- All earlier gates are closed, or the owner has accepted each open item by name.
- The exact version to publish passed the tests.
- Real content is in place. Test accounts, sample data and filler text are gone.
- Production secrets are set by the owner, are different from the test ones, and have a copy in their password manager.
- A backup was taken and restored successfully.
- Alerts reached the owner's phone.
- Titles, descriptions, sharing pictures, site map and search-engine rules are correct. The test copy is hidden from search engines.
- Privacy and terms pages match what the site really does. Say when the owner needs a lawyer; do not invent legal text as if it were advice.
- The domain, certificate and hosting renew automatically, and the owner knows who pays and when.

Then tell the owner: what will be published, the cost, the expected interruption, what could go wrong, and how to go back. Wait for a clear yes.

## 2. Publish

1. Note the version that is live now: that is the way back.
2. Take a fresh backup.
3. Run the migration first if the new code needs it (see [database.md](database.md)).
4. Publish the version that was tested, not a rebuilt different one.
5. Wait until the health check passes before sending visitors to it.

If the owner presses the button themselves, give one step at a time and name exactly which application to redeploy.

## 3. Check from outside

- Open the site from another network. Confirm that the live files are the new version, not a cached or old one.
- Check HTTPS, the main pages, a phone, and every language.
- Check that private pages, database and control panels are **not** reachable.
- Do the main journey once with the owner's agreement, then remove the test record.
- Read the logs for new errors after a few minutes, and again the next day.

"Deployed" and "checked live" are two different claims. State which one is true.

## 4. If it goes wrong

Go back first, investigate second. Return to the noted version. If the data was changed, decide with the owner between a corrected migration and a restore, and say what a restore would lose. Record the cause in `LESSONS.md`.

## 5. Handover

Give the owner a short page: the site's addresses, what each role can do, how to do daily tasks, where backups are, whom to call, monthly costs, and what to do if the site is down or a password leaks. Put no secret in it.

## 6. After launch

- **Weekly:** alerts, failed sign-ins, and security updates for packages and the server.
- **Monthly:** restore a backup, review who has access, check costs.
- **Each change:** branch, tests, review, the owner's yes, backup, publish, check live.
