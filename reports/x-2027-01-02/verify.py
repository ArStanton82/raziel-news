import json, glob, re

ids = {}
for path in glob.glob('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2027-01-02/*.json'):
    try: data = json.load(open(path))
    except Exception: continue
    users = {u['id']: u['username'] for u in (data.get('includes', {}) or {}).get('users', [])}
    for p in data.get('data') or []:
        ids[p['id']] = (users.get(p.get('author_id'), '?'), p.get('public_metrics', {}))

txt = open('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2027-01-02-report.md').read()
urls = re.findall(r'https://x\.com/([A-Za-z0-9_]+)/status/(\d+)', txt)
print('x.com links:', len(urls))
for un, i in urls:
    if i not in ids:
        print('MISSING', un, i)
    elif ids[i][0].lower() != un.lower():
        print('USER MISMATCH', un, i, ids[i][0])
    else:
        print('OK', un, i, ids[i][1])

blocks = re.split(r'^### ', txt, flags=re.M)[1:]
print('entries:', len(blocks))
for b in blocks:
    head = b.split('\n')[0]
    m = re.search(r'\*\*Metriche\*\*: (.*)', b)
    print('-', head[:70], '|', (m.group(1)[:80] if m else 'NO METRICS'))
print('LAST:', txt.strip().splitlines()[-1])
