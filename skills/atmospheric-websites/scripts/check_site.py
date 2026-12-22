#!/usr/bin/env python3
"""Check a site layout at 12 widths, plus the search-engine basics.

python3 check_site.py URL [URL ...] [--order "#map > .ad > #results"] [--below 850] [--shots FOLDER]
Exit code 1 if errors are found. Needs playwright and Chrome/Chromium.
"""
import argparse, os, re, shutil, sys, urllib.request
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright

WIDTHS = [360, 390, 430, 560, 600, 768, 850, 900, 1200, 1366, 1600, 1920]

# An element inside a scrolling or clipping parent does not widen the page, so it is not reported.
PAGE_JS = """() => {
  const vw = document.documentElement.clientWidth, name = e => e.tagName.toLowerCase() +
    (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\\s+/)[0] : '');
  const clipped = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement)
    if (getComputedStyle(p).overflowX !== 'visible') return true; return false; };
  const shown = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const all = [...document.body.querySelectorAll('*')].filter(shown);
  return {
    overflow: document.documentElement.scrollWidth - vw,
    wide: all.filter(e => e.getBoundingClientRect().right > vw + 1 && !clipped(e)).slice(0, 4).map(name),
    broken: [...document.images].filter(i => i.complete && !i.naturalWidth && i.getAttribute('src')).map(i => i.getAttribute('src').slice(0, 90)),
    small: all.filter(e => e.matches('button,[role=button],select,input:not([type=checkbox]):not([type=radio]):not([type=hidden])'))
      .filter(e => e.getBoundingClientRect().height < 44).map(e => name(e) + ' ' + Math.round(e.getBoundingClientRect().height) + 'px'),
  };
}"""
ORDER_JS = """sels => sels.map(s => { const e = document.querySelector(s); if (!e) return [s, 'missing'];
  const r = e.getBoundingClientRect(); return [s, r.height ? Math.round(r.top + scrollY) : 'hidden']; })"""


class Head(HTMLParser):
    """What a search engine sees in the raw HTML, before scripts run."""
    def __init__(self):
        super().__init__(); self.meta, self.links, self.h1, self.noalt, self.lang = {}, set(), 0, 0, ''
        self.title, self.text, self.skip, self.in_title = '', '', 0, False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang') or ''
        elif tag == 'meta': self.meta[(a.get('name') or a.get('property') or ('charset' if 'charset' in a else '')).lower()] = a.get('content') or a.get('charset') or ''
        elif tag == 'link': self.links.add((a.get('rel') or '').lower())
        elif tag == 'h1': self.h1 += 1
        elif tag == 'img' and 'alt' not in a: self.noalt += 1
        elif tag == 'title': self.in_title = True
        elif tag in ('script', 'style'): self.skip += 1
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        elif tag in ('script', 'style'): self.skip = max(0, self.skip - 1)
    def handle_data(self, d):
        if self.in_title: self.title += d
        elif not self.skip: self.text += d


def check_html(url):
    h = Head(); h.feed(urllib.request.urlopen(url, timeout=20).read().decode('utf-8', 'replace'))
    words = len(re.findall(r'\w+', h.text))
    tests = [(h.title.strip(), 'no <title>'), (h.meta.get('description'), 'no description'), (h.lang, 'no lang on <html>'),
             ('charset' in h.meta, 'no meta charset'), (h.meta.get('viewport'), 'no viewport'), ('canonical' in h.links, 'no canonical'),
             (h.meta.get('og:title') and h.meta.get('og:image'), 'no og:title or og:image'),
             (h.h1 == 1, f'h1 count in raw HTML: {h.h1}, expected one'), (words >= 50, f'only {words} words in raw HTML'),
             (not h.noalt, f'images without alt: {h.noalt}')]
    return [msg for ok, msg in tests if not ok]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('urls', nargs='+')
    ap.add_argument('--order', help='top-to-bottom block order on narrow screens, separated by " > "')
    ap.add_argument('--below', type=int, default=850, help='check the order up to this width')
    ap.add_argument('--shots', help='folder for the 390, 1366 and 1920 screenshots'); ap.add_argument('--wait', type=int, default=1200)
    a = ap.parse_args(); errors = 0
    # Write child selectors without spaces around ">": "ul>li"
    order = [s.strip() for s in a.order.split(' > ')] if a.order else []
    if a.shots: os.makedirs(a.shots, exist_ok=True)
    chrome = shutil.which('google-chrome') or shutil.which('chromium')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, args=['--no-sandbox'])
        for n, url in enumerate(a.urls):
            print(f'\n== {url}')
            for w in WIDTHS:
                bad, notes = [], []
                pg = b.new_page(viewport={'width': w, 'height': 900})
                pg.on('pageerror', lambda e: bad.append(f'JS error: {str(e)[:140]}'))
                pg.on('response', lambda r: r.status >= 400 and bad.append(f'{r.status}: {r.url[:110]}'))
                pg.on('requestfailed', lambda r: 'ERR_ABORTED' not in (r.failure or '') and notes.append(f'failed to load: {r.url[:110]}'))
                pg.goto(url, wait_until='load'); pg.wait_for_timeout(a.wait)
                r = pg.evaluate(PAGE_JS)
                if r['overflow'] > 1: bad.append(f"horizontal scroll +{r['overflow']}px: {', '.join(r['wide']) or 'source not found'}")
                bad += [f'broken image: {s}' for s in r['broken']]
                if w <= 430 and r['small']: notes.append(f"under 44px, too small to tap ({len(r['small'])}): {', '.join(r['small'][:5])}")
                if order and w <= a.below:
                    pos = pg.evaluate(ORDER_JS, order)
                    bad += [f'block not found: {s}' for s, y in pos if y == 'missing']
                    seen = [(s, y) for s, y in pos if isinstance(y, int)]
                    bad += [f'order: {s2} is above {s1}' for (s1, y1), (s2, y2) in zip(seen, seen[1:]) if y2 < y1]
                if a.shots and w in (390, 1366, 1920): pg.screenshot(path=f'{a.shots}/{n}_{w}.png', full_page=True)
                pg.close(); errors += len(bad)
                print(f"{w:>5}  {'OK' if not bad else 'ERRORS'}")
                for m in dict.fromkeys(bad): print('       ✗', m)
                for m in dict.fromkeys(notes): print('       !', m)
            seo = check_html(url)
            print('Search:', 'OK' if not seo else '; '.join(seo))
        b.close()
    print(f'\nLayout errors: {errors}. Look at the screenshots yourself anyway.')
    sys.exit(1 if errors else 0)


if __name__ == '__main__': main()
