# Atmospheric Websites

A Claude skill from [TorosMediaWorks](https://torosmediaworks.com) for building websites that feel like a place, not a template, and taking them from concept to launch.

[Русская версия](README.ru.md)

## What's inside

- Seven stages: concept, mockup, foundation, code, testing, launch, life after launch.
- References on design, usability, security, search engines and common mistakes.
- `check_site.py` checks the layout at 12 screen widths and the search-engine basics.
- `pack_update.py` packs an update without settings and stops if it finds a live key.

## Install

**Claude on the web or in the app.** Download [atmospheric-websites.skill](https://github.com/torosovm-arch/atmospheric-websites/raw/main/downloads/atmospheric-websites.skill). Open https://claude.ai/plugins → Add → Upload plugin and choose the file. If it isn't accepted, rename `.skill` to `.zip`. Code execution must be turned on.

**Claude Code.**
```
claude plugin marketplace add torosovm-arch/atmospheric-websites
claude plugin install atmospheric-websites@torosmediaworks
```

## Use

Ask, for example: "Build a website for a small bakery that smells of fresh bread from the first screen."

The scripts need Python 3. `check_site.py` also needs Playwright and Chrome or Chromium.

## License

MIT. Use it, change it and share it, keeping the copyright notice.
