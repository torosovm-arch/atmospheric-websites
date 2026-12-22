---
name: atmospheric-websites
description: "Build websites with their own atmosphere: concept, design, code, testing, launch, SEO. Use to plan, design, build, redesign, test or launch a website that should feel like a place, not a template."
---

# Websites with their own atmosphere

The method of TorosMediaWorks studio. A website is a place, not a template: from the first screen a visitor feels its world and knows what to do there.

The owner's request outranks this skill. Don't carry a decision made for one project over to another unless the owner says so.

## Principles

- **One strong image per site.** It carries both meaning and navigation. Everything else supports it.
- **The owner's sketch is the standard.** Match its composition, proportions and materials. Swapping real texture for a simplified CSS shape is the most common reason for "that's not it".
- **Every project gets its own face:** fonts, palette, material.
- **Clear without explanations.** If a button needs a caption saying what it is, redesign the button.
- **The phone version is a full site,** not a shrunken copy.
- **Honesty.** No invented reviews, numbers or people. If something wasn't checked, say so.

## Working with the owner

- Reply in the owner's language; write the site in its audience's language.
- Start right away on sensible assumptions. Ask only about what is expensive to redo. Finish with a list: "What I decided myself".
- Show a live preview and screenshots along the way, not only at the end.
- Fix small errors next to your change and mention them. Never silently change behavior the owner has approved.
- Disagree with a reason and an alternative. The final call is the owner's.

## Seven stages

### 1. Concept
Write down in a few lines: who it is for, the one main action, the image, languages, rules, income. Sort the ideas: what the site is pointless without, what can wait, what the first version won't have. Describe the first version in one sentence: "a person does … in under … minutes".

If the date is too close, launch something smaller but real rather than an imitation of something big. Name, voice, sales page: `references/brand.md`.

### 2. Mockup
Do the home page for phone and desktop before any code. If a picture is missing, say which one, what size and where it goes. Look: `references/design.md`. Screens and forms: `references/ux.md`.

### 3. Foundation
Choose the simplest one that can do the job. Options, data, security: `references/stack.md`.

### 4. Code
Make the smallest complete change, readable for the next developer. A price, limit or rule lives in one place. A change covers every language, the emails, the admin panel and the docs.

### 5. Testing
Go through the gate below. For a new site, sign-in, payments or 3D, also use `references/testing.md`.

### 6. Launch
Domain, email, secrets, search engines, launch day: `references/launch.md`.

### 7. After launch
Check the live site by one visible sign of the new version. Watch errors, email and limits. After a week, suggest one change based on where people stop.

## The gate before you hand anything over

The owner should never be the first to find a broken layout.

1. **Layout at 12 widths,** 360–1920 px. Run the site locally, then:
   ```
   python3 scripts/check_site.py http://127.0.0.1:8787/ --order "#main > .promo > #results" --shots /tmp/shots
   ```
   `--order` is the block order on a narrow screen. Needs Python, Playwright and Chrome or Chromium.
2. **Your own eyes** on the 390, 1366 and 1920 px screenshots: clipped labels, holes, overlaps.
3. **The main scenario** from start to finish. Press submit twice. Check the empty state and a single entry.
4. **The neighbors of your change** still work.
5. **Accessibility:** contrast 4.5:1 (large text 3:1), keyboard, visible focus. Buttons and forms have loading, error and disabled states.
6. **Every language** opens, with no untranslated strings.
7. **Tests** pass, and each fixed bug has a new one.
8. **Update archive,** if the site is delivered as one:
   ```
   python3 scripts/pack_update.py SITE_FOLDER mysite-v1.4.zip public src
   ```
   The script won't overwrite an earlier version, leaves settings out and stops if it finds a live key.

To replace a word or a color, steps 1, 2 and 8 are enough.

## How to end your reply

1. What changed for the visitor.
2. What was decided without asking, and what wasn't checked.
3. Full deployment steps: real paths and addresses, one command per block, what success looks like.

## References

- `references/design.md` — image, texture, composition, copy, motion.
- `references/ux.md` — first screen, forms, diagrams, participation, languages.
- `references/stack.md` — architecture, data, images, admin panel, security.
- `references/testing.md` — edge cases and automated checks.
- `references/launch.md` — deployment, domain, email, search engines.
- `references/brand.md` — name, logo, voice, sales page.
- `references/pitfalls.md` — common mistakes: symptom, cause, protection. Open it when something behaves strangely.
