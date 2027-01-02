import re

p = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-11-report.md'
txt = open(p).read()
lines = txt.splitlines()

section = None
counts = {}
for ln in lines:
    if ln.startswith('## '):
        section = ln[3:].strip()
        counts[section] = 0
    elif ln.startswith('### ') and section:
        counts[section] += 1

print('sezioni:', counts)
print('totale voci:', sum(counts.values()))

urls = sorted(set(re.findall(r'https?://[^\s»)]+', txt)))
print('URL unici:', len(urls))
for u in urls:
    print(' ', u)

print('x.com links:', [u for u in urls if 'x.com' in u])
print('ultime 3 righe:')
for ln in lines[-3:]:
    print(' ', ln[:160])
