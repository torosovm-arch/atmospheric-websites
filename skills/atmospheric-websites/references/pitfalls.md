# Common mistakes

Symptom → usual cause → protection.

## Layout
- A secondary block sits above the main one on a phone → no order set → give every block its place.
- A label is clipped at 560–900 px → only phone and desktop were checked → 12 widths.
- The last tab is off screen → the menu scrolls invisibly → wrap to a second line.
- Hiding a block breaks the grid → it relied on element order → fixed columns.
- A list is empty on a phone → its height collapsed to zero → check that the content is visible.

## Updates
- "I installed it and nothing changed" → the old archive was installed → a new number for every build; check the version before blaming the cache.
- The site lost its database after unpacking → the update overwrote the settings → keep them out of the archive.
- A command can't find the files → an extra nested folder → put the right folders at the top of the archive.

## Logic
- Duplicates → the button stays active while sending → lock it and protect the server.
- The code didn't arrive and can't be requested again → it was recorded before sending → roll back on failure.
- Emails silently don't go out → a swallowed error → a log and a status in the admin panel.
- One feature was removed and its neighbor vanished → shared code → run through every section.
- An image breaks only when coming from the home page → a relative path → paths from the root.
- The price differs between page and checkout → it is written in several places → one source.
- A draft disappears after sign-in → the page reloaded → save unfinished input.
- An "irreversible" action can be undone → only the page forbids it → check on the server.

## Search, DNS, speed
- "H1 missing" in a report → a script draws everything → put the basics in the raw HTML.
- Strange characters instead of a dash → encoding → `charset` first.
- Email lands in spam → two SPF records or no DKIM → one SPF with every sender.
- Blurry text in 3D → resolution was lowered → never below the screen's own.
- The device heats up at rest → full frame rate for no reason → redraw less often.

## Communication
- "I already asked for this" → a request was treated as a one-off → remember it as a rule.
- "Squeeze the code to the minimum" → readability is worth more than a few KB → remove duplicates, keep it clear.
- Someone else's advice as a package → take what applies and explain the rest.
