#!/usr/bin/env python3
"""Архив обновления сайта: новое имя каждый раз, без секретов и настроек.

python3 pack_update.py ПАПКА_САЙТА имя-v1.4.zip public src [migrations ...]
"""
import fnmatch, re, sys, zipfile
from pathlib import Path

SKIP_DIRS = {'node_modules', '.wrangler', '.git', '__pycache__'}
SKIP = ['wrangler*.toml', 'wrangler*.json*', '.dev.vars*', '.env*', '*.env', 'ADMIN_PASSWORD*', '*.sqlite*', '*.db*', '*.pem', '*.key', '.DS_Store']
# Живые ключи Stripe, Resend и Brevo, попавшие в код
KEYS = re.compile(rb'(?:sk|rk)_live_\w{10,}|whsec_\w{20,}|\bre_\w{8,}_\w{16,}|xkeysib-\w{20,}')


def main():
    if len(sys.argv) < 4: sys.exit(__doc__)
    root, out, parts = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    if out.exists(): sys.exit(f'{out} уже есть. Дайте архиву новый номер: по одинаковому имени легко поставить старую версию.')
    if not re.search(r'\d', out.stem): sys.exit('В имени архива нужен номер версии, например mysite-v1.4.zip')
    files, skipped = [], []
    for part in parts:
        src = root / part
        if not src.exists(): sys.exit(f'Нет {src}')
        for f in sorted([src] if src.is_file() else (x for x in src.rglob('*') if x.is_file())):
            rel = f.relative_to(root)
            if SKIP_DIRS & set(rel.parts) or any(fnmatch.fnmatch(f.name, s) for s in SKIP): skipped.append(rel); continue
            if KEYS.search(f.read_bytes()): sys.exit(f'В {rel} похоже на живой секретный ключ. Уберите его в секреты и соберите снова.')
            files.append((f, rel))
    if not files: sys.exit('Архив пуст')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f, rel in files: z.write(f, rel.as_posix())
    print(f'{out}: файлов {len(files)}, {out.stat().st_size / 1024:.0f} КБ')
    if skipped: print('Не вошли:', ', '.join(sorted({str(s) for s in skipped if not SKIP_DIRS & set(s.parts)})) or 'служебные папки')


if __name__ == '__main__': main()
