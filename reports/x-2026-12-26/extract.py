import json, glob, os, sys

files = sorted(glob.glob('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-26/*.json'))
out = []
for f in files:
    name = os.path.basename(f)
    with open(f) as fh:
        d = json.load(fh)
    data = d.get('data', [])
    users = {u['id']: u['username'] for u in d.get('includes', {}).get('users', [])}
    meta = d.get('meta', {})
    out.append(f"\n===== {name} (result_count={meta.get('result_count')}) =====")
    for p in data:
        u = users.get(p.get('author_id'), '?')
        m = p.get('public_metrics', {})
        txt = p.get('text', '').replace('\n', ' ')
        out.append(f"[{p.get('created_at')}] @{u} id={p['id']} like={m.get('like_count')} rt={m.get('retweet_count')} reply={m.get('reply_count')} bm={m.get('bookmark_count')} views={m.get('impression_count')}\n  {txt}")

with open('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-26/dump.txt', 'w') as fh:
    fh.write('\n'.join(out))
print('wrote', len(out), 'lines')
