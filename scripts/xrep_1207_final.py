import json, statistics, datetime
from collections import Counter
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
posts=json.load(open(RAW+'xrep_1207_tweets.json'))['data']
CUT='2026-11-30T08:00:00Z'
def kind(p):
    r=p.get('referenced_tweets') or []
    if any(x['type']=='replied_to' for x in r): return 'reply'
    if any(x['type']=='quoted' for x in r): return 'quote'
    if any(x['type']=='retweeted' for x in r): return 'rt'
    return 'orig'
def islink(p): return any('raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))
def imp(p):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    return o.get('impression_count', n.get('impression_count', 0))
w=[p for p in posts if p['created_at']>=CUT]
ed=[p for p in w if kind(p)=='orig' and not islink(p)]
IM=[imp(p) for p in ed]
print('editoriali',len(ed),'somma imp',sum(IM),'mediana',statistics.median(IM),'media',round(statistics.mean(IM),2))
print('reach % attivi',round(statistics.median(IM)/171*100,1),'totali',round(statistics.median(IM)/404*100,1))
print('profilo ed',sum((p.get('organic_metrics') or {}).get('user_profile_clicks',0) for p in ed),'profilo tutti',sum((p.get('organic_metrics') or {}).get('user_profile_clicks',0) for p in w))
print('engagement ed',sum((p.get('non_public_metrics') or {}).get('engagements',0) for p in ed))
print('like ed',sum(p['public_metrics']['like_count'] for p in ed),'book ed',sum(p['public_metrics']['bookmark_count'] for p in ed))
print('link-reply n',sum(1 for p in w if kind(p)=='reply' and islink(p)),'imp mediane link-reply',statistics.median([imp(p) for p in w if kind(p)=='reply' and islink(p)]))
print('per giorno', sorted(Counter(p['created_at'][:10] for p in ed).items()))
print('aperture', [len(p['text']) for p in ed], 'somma>280', sum(1 for p in ed if len(p['text'])>280))
