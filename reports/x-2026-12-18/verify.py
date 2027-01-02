import json, glob, os, re

rep = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-18-report.md'
d = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-18'

posts = {}
for f in glob.glob(os.path.join(d, '*.json')):
    j = json.load(open(f))
    users = {u['id']: u['username'] for u in (j.get('includes', {}) or {}).get('users', [])}
    for p in j.get('data') or []:
        posts[p['id']] = dict(user=users.get(p.get('author_id'), '?'), text=p.get('text') or '',
                              metrics=p.get('public_metrics') or {}, created=p.get('created_at') or '', file=os.path.basename(f))

txt = open(rep).read()
blocks = re.split(r'\n(?=### )', txt)
print('blocks:', len(blocks) - 1)
prob = 0
for b in blocks[1:]:
    title = b.split('\n', 1)[0][:70]
    acct = re.search(r'\*\*Account\*\*: @(\S+)', b)
    data = re.search(r'\*\*Data\*\*: (\d{4}-\d{2}-\d{2})', b)
    met = re.search(r'\*\*Metriche\*\*: (.+)', b)
    linkline = [l for l in b.split('\n') if l.startswith('- **Link**:')]
    if not linkline:
        print('NO LINK LINE:', title); prob += 1; continue
    xlinks = re.findall(r'https://x\.com/([A-Za-z0-9_]+)/status/(\d+)', linkline[0])
    if not xlinks:
        print(f'[web] {title} | data={data.group(1) if data else "?"} | met={met.group(1)[:40] if met else "?"}')
        continue
    print(f'[X] {title}')
    for user, pid in xlinks:
        if pid not in posts:
            print('  !! ID NOT FOUND', pid); prob += 1
            continue
        p = posts[pid]
        m = p['metrics']
        okuser = (user == p['user'])
        print(f'  id={pid} user={user} (json {p["user"]}) user_ok={okuser} created={p["created"]} file={p["file"]}')
        if acct and acct.group(1).lower() != user.lower():
            print('  !! ACCOUNT mismatch', acct.group(1), user); prob += 1
        if data:
            cd = p['created'][:10]
            if cd != data.group(1):
                print(f'  !! DATA mismatch report={data.group(1)} created={cd}'); prob += 1
        if met:
            line = met.group(1)
            for k, mk in (('likes', 'like_count'), ('reposts', 'retweet_count'), ('replies', 'reply_count'), ('views', 'impression_count'), ('bookmarks', 'bookmark_count')):
                mm = re.search(rf'{k}=(\d+)', line)
                if mm and int(mm.group(1)) != m.get(mk):
                    print(f'  !! METRICS mismatch {k}: report={mm.group(1)} json={m.get(mk)}'); prob += 1
print('PROBLEMS:', prob)
