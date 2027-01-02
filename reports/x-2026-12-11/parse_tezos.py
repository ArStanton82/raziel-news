import json, re

path = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-11/tezos-forum.json'
with open(path) as f:
    txt = f.read()
d = json.loads(txt)
topics = d.get('topic_list', {}).get('topics', [])
for t in topics:
    title = t.get('title', '')
    if re.search(r'stateful|post-quantum|rescue', title, re.I):
        print(t.get('id'), t.get('slug'), '|', title, '|', t.get('created_at'))
