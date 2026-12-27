# Security, encryption, backups and infrastructure

Security starts in the first phase, not before launch. Copy each rule that applies into `PROJECT.md` as a requirement, with a test that fails when it is broken.

## 1. The minimum that is never postponed

- **Permissions** are checked on the server for every route and every record. Hiding a button protects nothing.
- **Another person's data:** changing an ID in a link or a form must be refused, for reading and for writing.
- **Extra fields:** a form that also sends `role=admin` or `price=0` must not change them. Accept a named list of fields.
- **Prices, totals and discounts** are calculated on the server.
- **Queries** use parameters. Output is escaped. Exported spreadsheets neutralise cells that start with `=`, `+`, `-` or `@`.
- **Forms that write** have cross-site request protection.
- **Attempt limits** for sign-in, codes, resets and public forms are stored centrally, hold under parallel requests, trust only the real proxy's address header, and count IPv6 by network, not by single address.
- **Uploads:** check the real content, limit size and dimensions, rename the file, and store it where it cannot run.
- **Links that the server opens** must not reach private or metadata addresses, also after a redirect.
- **Errors** show no paths, queries or stack traces.
- **A missing secret in production stops the start.** The app must never fall back to a development value.

## 2. Accounts and sessions

- Hash passwords with a current password-hashing algorithm (Argon2id, or bcrypt or scrypt where that is the platform's standard).
- Two-step sign-in is required for administrators. A code works once.
- Existing, missing and locked accounts give the same answer in about the same time.
- Sessions can be ended from the server, with an idle limit and an absolute limit. Signing out kills a copied cookie.
- A password reset ends old sessions and any unfinished two-step setup.
- Cookies are `Secure`, `HttpOnly` and `SameSite`. Private pages are not cached.

## 3. Encryption

- **In transit:** HTTPS everywhere with automatic renewal, and a redirect from HTTP. Add HSTS once HTTPS is proven on every subdomain it covers.
- **At rest:** use the host's disk encryption where it exists, and encrypt the most sensitive fields in the application with a maintained library. Never invent an algorithm.
- Encrypted fields cannot be searched normally. Decide this before the tables are built: a keyed hash allows exact matching.
- **Keys** live outside the code, the database and its backups. Support rotation: new data uses the new key and old data stays readable.
- Keep a second copy of the keys in the owner's password manager. **Losing the keys loses the data**, so confirm this with the owner before storing real data.

## 4. Secrets

- Keep them in environment variables or a secret store, with an example file that holds names only.
- Scan the whole git history and block commits that contain secrets.
- A leaked secret is replaced, not just deleted.
- Give each service only the secrets it needs: a public site must not hold the admin's keys.

## 5. Database protection

- The application does not connect as the database owner. Use a separate login with the least rights for each part.
- Consider row-level security when several customers share tables.
- The database port is never open to the internet.
- Set limits for connections, statements and locks, so one slow query cannot freeze the site.

## 6. Server and network

- Open only the web ports. Check from outside the server: container ports can bypass a host firewall.
- Server access by key only, limited to known addresses or a private network. Keep a tested way back in before changing access.
- Put administration panels behind a private network when few people use them.
- Containers run as an ordinary user, with memory limits, health checks and pinned images.
- Apply security updates on a schedule. Take a backup first and check the site afterwards.
- Restart the server once before launch, and confirm that everything returns by itself.

## 7. Backups

Take the targets from the interview: how much data may be lost, and how long the site may be down.

- Keep at least three copies, on two kinds of storage, with one away from the server and out of reach of its passwords.
- Encrypt them. Keep the backup password somewhere other than the server.
- Include uploaded files and configuration, not only the database.
- **A backup counts only after a restore.** Restore into a separate place, compare record counts and open a real page. Repeat on a schedule.
- Alert when a backup did **not** happen. Silence is not success.
- Take a fresh backup before every migration and system update.

## 8. Watching

- Check the site from outside at a regular interval.
- Alert the owner on their phone for: site down, backup missing, disk filling, repeated failed sign-ins and a new administrator.
- Send a test alert and have the owner confirm that it arrived.
- Logs record who did what, without passwords, tokens or full personal data.

## 9. If something goes wrong

Write a one-page plan before launch: who decides, how to isolate the site **while keeping the evidence**, how to replace secrets, how to restore, and whom the law requires you to tell.

## 10. Proving it

On a disposable copy only:

1. Scan secrets, code, dependencies and images. Confirm that the scanner reached real pages and that no time limit made it skip large files.
2. Plant one known fault. Trust a clean result only from a tool that finds it.
3. Try by hand what scanners miss: another user's record, a wrong role, changed prices, double payment, broken resets and old sessions.
4. A finding counts when you made it happen. Write the failing test, fix it, and run the test again.

No launch with an open critical or high finding. List the lower ones for the owner with their real effect. Never call a site "fully secure": say what was tested, and what was not.
