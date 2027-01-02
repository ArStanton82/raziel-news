#!/usr/bin/env python3
import json, glob, os, re

base = '/root/.hermes/profiles/raziel-news/workspace/raziel-news'
rd = os.path.join(base, 'reports', '2026-12-19-report.md')
xd = os.path.join(base, 'reports', 'x-2026-12-19')

posts = {}
created = {}
for f in glob.glob(os.path.join(xd, 'core-*.json')) + glob.glob(os.path.join(xd, 'kw-*.json')):
    try:
        with open(f) as fh:
            j = json.load(fh)
    except Exception:
        continue
    if not isinstance(j, dict):
        continue
    users = {u['id']: u['username'] for u in (j.get('includes', {}) or {}).get('users', [])}
    for p in (j.get('data') or []):
        posts[p['id']] = posts.get(p['id'], {}) or {}
        pm = p.get('public_metrics') or {}
        posts[p['id']] = {
            'user': users.get(p.get('author_id')),
            'created': p.get('created_at'),
            'likes': pm.get('like_count'), 'rt': pm.get('retweet_count'),
            'views': pm.get('impression_count'), 'replies': pm.get('reply_count'),
            'bm': pm.get('bookmark_count'),
        }

with open(rd, encoding='utf-8') as fh:
    txt = fh.read()

lines = txt.splitlines()
print('lines:', len(lines))
print('last line:', lines[-1][:160])
print('prev line:', lines[-2][:120])

blocks = re.split(r'\n(?=### )', txt)
print('blocks:', len(blocks)-1)
counts = {'Hermes AI': 0, 'Venice.ai / VVV / DIEM': 0, 'Bitcoin & Crypto': 0}
sec = None
bad = 0
for b in blocks[1:]:
    m = re.match(r'### (\d+)\.', b)
    if not m:
        continue
    head = b.splitlines()[0][:80]
    linkm = re.search(r'- \*\*Link\*\*: (.*)', b)
    metm = re.search(r'- \*\*Metriche\*\*: (.*)', b)
    acctm = re.search(r'- \*\*Account\*\*: @(\w+)', b)
    datam = re.search(r'- \*\*Data\*\*: (\d{4}-\d{2}-\d{2})', b)
    ids = re.findall(r'(?:x|twitter)\.com/([A-Za-z0-9_]+)/status/(\d+)', linkm.group(1) if linkm else '')
    if not datam:
        print('NO DATA:', head); bad += 1
    if acctm and not ids:
        print('NO X LINK:', head); bad += 1
    for un, pid in ids:
        if pid not in posts:
            print(f'MISSING ID {pid} in {head}')
            continue
        rec = posts[pid]
        if rec['user'] and rec['user'].lower() != un.lower():
            print(f'USER MISMATCH {pid}: report @{un} json @{rec["user"]}')
            bad += 1
        print(f'OK id={pid} @{rec["user"]} {rec["created"]} likes={rec["likes"]} rt={rec["rt"]} views={rec["views"]} repl={rec["replies"]} bm={rec["bm"]} :: {head[:50]}')
    if metm and acctm:
        print('   METRICS LINE:', metm.group(1)[:120])
print('bad:', bad)
