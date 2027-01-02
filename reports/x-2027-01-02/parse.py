import json, glob, sys, os

for path in sorted(glob.glob('*.json')):
    if path.startswith('out'): continue
    data = json.load(open(path))
    posts = data.get('data') or []
    users = {u['id']: u['username'] for u in (data.get('includes', {}) or {}).get('users', [])}
    print('='*20, path, 'posts=', len(posts))
    for p in posts:
        un = users.get(p.get('author_id'), '?')
        pm = p.get('public_metrics', {})
        urls = []
        for e in (p.get('entities', {}) or {}).get('urls', []):
            urls.append(e.get('expanded_url') or e.get('url'))
        print('---', un, p['id'], p.get('created_at'))
        print('TEXT:', p.get('text', '').replace('\n', ' ')[:700])
        print('METRICS:', pm)
        if urls: print('URLS:', urls)
