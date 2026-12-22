# Launch and updates

## Instructions for the owner
One step is one action, each command has its own block, and paths and addresses are real. Say where to type the command, what success looks like and how to recognize the new version.

- The version number is always new: with the same name it is easy to install the old one.
- An update never contains settings or secrets.
- Keep commands for the owner's computer apart from commands for the server.
- To preview a site that has a server, make a separate demo with sample data.

## Domain and email
- The domain is registered to the site's owner. Check availability with the registrar.
- One main address: `www` and non-`www` don't live as two copies.
- Receiving and sending email are different services. One SPF record with every sender, plus DKIM and DMARC.
- The proof is a real message in the inbox and a delivered status in the log.
- Before changing a DNS record, find out where it points.

## Search engines
In the raw HTML, before scripts: `charset` first, `title`, `description`, `canonical`, `lang`, Open Graph with an image, one `h1`, meaningful text, `alt`. Also `robots.txt`, `sitemap.xml` and JSON-LD that fits the content. A hidden pile of keywords is deception.

After deployment:
1. Google — https://search.google.com/search-console: verify the domain, add the full sitemap address, request indexing of the home page.
2. Bing — https://www.bing.com/webmasters: import from Google or verify separately.
3. A local search engine, if the audience uses one.

Expect days to weeks.

## Launch day
- [ ] The gate in SKILL.md is passed
- [ ] The main scenario works on the live domain from a phone
- [ ] Emails arrive, the admin panel opens, a report gets through
- [ ] Payment is tested with a real purchase and refund
- [ ] Privacy and Terms are in place, and data can be deleted as promised
- [ ] Test entries are removed
- [ ] There is a database backup and a known way to restore it
- [ ] HTTPS and one main address
- [ ] Search engines

Any failed item stops the launch. The owner gives the go.

## First people
Start with one narrow audience. Don't publish invented people or posts. Moderate daily in the first weeks, and decide in advance who is responsible.
