import json, glob, os

files = sorted(glob.glob('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-25/*.json'))
for f in files:
    name = os.path.basename(f)
    try:
        d = json.load(open(f))
    except Exception as e:
        print('==', name, 'PARSE ERROR', e)
        continue
    meta = d.get('meta', {})
    data = d.get('data', []) or []
    users = {u['id']: u.get('username','?') for u in (d.get('includes', {}) or {}).get('users', [])}
    print('== %s  count=%s  n=%d' % (name, meta.get('result_count'), len(data)))
    for p in data:
        u = users.get(p.get('author_id'), '?')
        pm = p.get('public_metrics', {}) or {}
        print('  [%s] %s | %s' % (p.get('id'), u, p.get('created_at')))
        txt = (p.get('text') or '').replace('\n', ' ')
        print('    TEXT: %s' % txt[:600])
        print('    METR: like=%s rt=%s reply=%s bm=%s views=%s' % (pm.get('like_count'), pm.get('retweet_count'), pm.get('reply_count'), pm.get('bookmark_count'), pm.get('impression_count')))
    print()
