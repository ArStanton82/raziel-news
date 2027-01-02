import json
r = json.load(open('/tmp/rel.json'))
print("RELEASE", r.get('tag_name'), r.get('published_at'), r.get('name'))
print((r.get('body') or '')[:2500])
lp = json.load(open('/tmp/lp.json'))
print("== LP repo:", lp.get('full_name'), lp.get('description'), lp.get('created_at'), lp.get('pushed_at'), lp.get('stargazers_count'), lp.get('message'))
cm = json.load(open('/tmp/cm.json'))
print("== COMMITS", len(cm))
for c in cm[:30]:
    msg = (c['commit']['message'] or '').split('\n')[0]
    print(c['sha'][:10], c['commit']['author']['date'], msg[:110])
