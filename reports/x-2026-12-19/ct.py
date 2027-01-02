#!/usr/bin/env python3
import json, os, re, glob

d = os.path.dirname(os.path.abspath(__file__))
out = []
for f in sorted(glob.glob(os.path.join(d, 'ct-*.htm'))):
    if f.endswith('ct-home.htm'):
        continue
    with open(f, encoding='utf-8', errors='replace') as fh:
        h = fh.read()
    title = ''
    m = re.search(r'<title>([^<]*)</title>', h)
    if m:
        title = m.group(1)
    desc = ''
    m = re.search(r'"description":"((?:[^"\\]|\\.)*)"', h)
    if m:
        desc = m.group(1)[:500]
    body = ''
    for mm in re.finditer(r'"articleBody":"((?:[^"\\]|\\.)*)"', h):
        body = mm.group(1)
        break
    try:
        body = json.loads('"' + body + '"')
    except Exception:
        pass
    out.append(f"=== {os.path.basename(f)} :: {title}\nDESC: {desc}\nBODY: {body[:1800]}\n")
with open(os.path.join(d, 'ct-digest.txt'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(out))
print('ok')
