import json
from collections import Counter
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'xrep_1207_tweets.json')); posts=d['data']
CUT='2026-11-30T08:00:00Z'
w=[p for p in posts if p['created_at']>=CUT]
def kind(p):
    r=p.get('referenced_tweets') or []
    if any(x['type']=='replied_to' for x in r): return 'reply'
    if any(x['type']=='quoted' for x in r): return 'quote'
    return 'orig'
for p in sorted(w,key=lambda x:x['created_at']):
    r=p.get('referenced_tweets') or []
    ref=r[0]['id'] if r else ''
    own = ref in {q['id'] for q in w}
    nt=p.get('note_tweet') or {}
    print(p['created_at'], p['id'], kind(p), 'ref', ref, 'self' if own else 'ext', 'txtlen', len(p['text']), 'nt', len(nt.get('text','')), '|', (nt.get('text') or p['text'])[:70].replace('\n',' '))
