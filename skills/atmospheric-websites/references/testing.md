# Testing

First build the main scenario from start to finish with a plain look. A flaw in the concept shows up before twenty screens are drawn.

## Edge cases
- nothing; one entry; two; the maximum and one more;
- very long text, emoji, accented letters;
- every page both by direct link and by navigation;
- double click, two tabs, Back, reloading mid-action;
- slow network, an email that didn't go out, an expired session, a silent outside service;
- a second user requesting someone else's data directly;
- 23:59, a new week, a clock change;
- a phone by touch, keyboard only, an ad blocker.

## Automated
- Server: a test for every rule and every fixed bug. The test fails first, then comes the fix.
- Browser: Playwright with a clean database. Find elements by role and label. A console error or a 5xx response is a failure.
- Copy: every language has every key and placeholder, with no `undefined` or `null`.
- If a rule is written in two places, a test compares them.
- Accessibility: axe-core on every screen. By hand: focus, a skip link, a screen reader.
- Press every button at 1280 and 390 px and look for covered ones.
- Layout: `scripts/check_site.py`.

## Matching the sketch
Compare section by section, side by side. An overall similarity score misleads: a whole row out of place may cost only a few points. Judge material and light by eye.

## What you can't check locally
Real payments, email delivery, sign-in through an outside service, a real phone. Say so, and give the owner a short two-minute checklist.

## Reporting a bug
What the person saw → why → what was fixed → how it won't happen again. Data loss, money, security and a broken main scenario stop the launch. Call a guess a guess.
