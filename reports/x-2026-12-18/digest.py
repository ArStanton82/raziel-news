#!/usr/bin/env python3
import json, glob, os, sys

d = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(d, '*.json'))):
    base = os.path.basename(f)
    try:
        with open(f) as fh:
            j = json.load(fh)
    except Exception as e:
        print(f"=== {base} PARSE ERROR {e}")
        continue
    data = j.get('data') or []
    users = {u['id']: u['username'] for u in (j.get('includes', {}) or {}).get('users', [])}
    rc = (j.get('meta') or {}).get('result_count')
    print(f"=== {base} rc={rc} n={len(data)}")
    for p in data:
        uid = p.get('author_id')
        un = users.get(uid, f'id:{uid}')
        text = (p.get('text') or '').replace('\n', ' ')
        pm = p.get('public_metrics') or {}
        print(f"  [{p.get('created_at','')}] @{un} id={p.get('id')} likes={pm.get('like_count')} rt={pm.get('retweet_count')} views={pm.get('impression_count')} replies={pm.get('reply_count')}")
        print(f"     {text[:700]}")
