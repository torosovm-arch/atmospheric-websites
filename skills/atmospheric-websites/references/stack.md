# Technical foundation

## Choosing
| Case | Foundation |
|---|---|
| Showcase, portfolio | Static hosting, for example Cloudflare Pages |
| Posts, sign-in, votes | Functions and a database, for example Workers + D1 + R2 |
| Data location rules, long-lived connections | Your own server: Linux, Node, SQLite or PostgreSQL, nginx |

The default is plain HTML, CSS and JS with no build step. Use a framework when going without one is harder. Plans and limits change: check the official page before quoting a number.

## Data
- Store time in UTC. Work out the change of day on the server, in the site's time zone.
- A price or limit is one constant on the server.
- Money is whole cents, entries are only ever added, and a repeated event doesn't charge twice.
- A unique seat or ticket is protected by a unique constraint in the database, not by checking "is it free" before writing.
- A schema change is a separate migration that is safe to run again.
- Back up before a migration or deletion. Try restoring from a backup at least once.
- Deleting or exporting a person's data covers every table and outside service.

## Images
- Compress in the browser before upload, then check size and type on the server.
- Re-encoding removes the location where a photo was taken. Handle rotation.
- "Compress" means fewer kilobytes, not a cropped picture.
- On the page: separate files with dimensions, and `loading="lazy"` below the first screen.

## Admin panel
A site where people post needs one from the first version: reports, removed items with restore, blocks, a log, email and payment status. Keep it out of search indexes.

## Security
- The server checks permissions and data. It learns who is acting from the session, never from an ID in the request. Test with a second user.
- SQL only with parameters. Never insert user text as HTML.
- An emailed code allows a few attempts, expires quickly and is stored only as a hash.
- Set limits on sign-in, registration, posting and email.
- Submitting twice doesn't create a duplicate: protect both the button and the server.
- Mark something as sent only after it succeeds.
- A captcha may fail to load: show the reason and don't lock people out.
- Headers: Content-Security-Policy, HSTS, `X-Content-Type-Options: nosniff`, Referrer-Policy.
- Secrets live in the host's secret storage, not in code or chat. Replace an exposed key.
- Payments: a restricted key, webhook signature checks, handling of repeated deliveries.
- An empty `catch` hides a failure: log the reason.

Go through the OWASP Top 10 before adding sign-in or payments.

## Legal
Privacy and Terms describe what the site really does. A site with user posts needs rules and a way to report. Minors, data of EU residents and payouts are reasons to see a lawyer. Don't copy other people's code, drawings or text; respect font and library licenses.
