#!/usr/bin/env python3
"""Site update archive: a new name every time, no secrets or settings.

python3 pack_update.py SITE_FOLDER mysite-v1.4.zip public src [migrations ...]
"""
import fnmatch, re, sys, zipfile
from pathlib import Path

SKIP_DIRS = {'node_modules', '.wrangler', '.git', '__pycache__'}
SKIP = ['wrangler*.toml', 'wrangler*.json*', '.dev.vars*', '.env*', '*.env', 'ADMIN_PASSWORD*', '*.sqlite*', '*.db*', '*.pem', '*.key', '.DS_Store']
# Live Stripe, Resend and Brevo keys that slipped into the code
KEYS = re.compile(rb'(?:sk|rk)_live_\w{10,}|whsec_\w{20,}|\bre_\w{8,}_\w{16,}|xkeysib-\w{20,}')


def main():
    if len(sys.argv) < 4: sys.exit(__doc__)
    root, out, parts = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    if out.exists(): sys.exit(f'{out} already exists. Give the archive a new number: with the same name it is easy to install the old version.')
    if not re.search(r'\d', out.stem): sys.exit('The archive name needs a version number, for example mysite-v1.4.zip')
    files, skipped = [], []
    for part in parts:
        src = root / part
        if not src.exists(): sys.exit(f'{src} not found')
        for f in sorted([src] if src.is_file() else (x for x in src.rglob('*') if x.is_file())):
            rel = f.relative_to(root)
            if SKIP_DIRS & set(rel.parts) or any(fnmatch.fnmatch(f.name, s) for s in SKIP): skipped.append(rel); continue
            if KEYS.search(f.read_bytes()): sys.exit(f'{rel} seems to contain a live secret key. Move it to secret storage and pack again.')
            files.append((f, rel))
    if not files: sys.exit('The archive is empty')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f, rel in files: z.write(f, rel.as_posix())
    print(f'{out}: {len(files)} files, {out.stat().st_size / 1024:.0f} KB')
    if skipped: print('Left out:', ', '.join(sorted({str(s) for s in skipped if not SKIP_DIRS & set(s.parts)})) or 'service folders')


if __name__ == '__main__': main()
