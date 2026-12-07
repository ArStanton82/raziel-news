import json, statistics, datetime
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'xrep_1207_tweets.json')); posts=d['data']
print('n post', len(posts))
print('newest', posts[0]['created_at'], 'oldest', posts[-1]['created_at'])
CUT='2026-11-30T08:00:00Z'
def kind(p):
    r=p.get('referenced_tweets') or []
    if any(x['type']=='replied_to' for x in r): return 'reply'
    if any(x['type']=='quoted' for x in r): return 'quote'
    return 'orig'
def islink(p):
    return any('raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))
from collections import Counter
print(Counter(kind(p) for p in posts))
w=[p for p in posts if p['created_at']>=CUT]
print('in finestra', len(w), Counter(kind(p) for p in w))
orig=[p for p in w if kind(p)=='orig']
print('editoriali', len(orig), 'con media', sum(1 for p in orig if p.get('attachments')), 'con link corpo', sum(1 for p in orig if islink(p)))
for p in sorted(orig,key=lambda x:x['created_at']):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    print(p['created_at'], p['id'], 'imp', o.get('impression_count', n.get('impression_count')), 'media', bool(p.get('attachments')), 'reply', p['public_metrics'].get('reply_count'), 'like', p['public_metrics'].get('like_count'), 'book', o.get('bookmark_count', p['public_metrics'].get('bookmark_count')), 'link', islink(p), 'len', len(p.get('note_tweet',{}).get('text') or p['text']))
