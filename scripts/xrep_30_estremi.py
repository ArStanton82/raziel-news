import json, statistics
d=json.load(open('/root/.hermes/profiles/raziel-news/cache/scratch/tweets_raw.json'))
def imp(p):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    return o.get('impression_count', n.get('impression_count', 0))
w=[p for p in d['data'] if p['created_at']>='2026-11-23T07:00:00Z']
ed=[p for p in w if not p.get('referenced_tweets') and not any('raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))]
s=sorted(ed,key=imp)
print('PEGGIORI')
for p in s[:3]: print(imp(p), p['created_at'][:16], repr(p['text'])[:260])
print('MIGLIORI')
for p in s[-3:]: print(imp(p), p['created_at'][:16], repr(p['text'])[:300])
m=[p for p in ed if p['created_at'][11:16]<'10:00' and p['created_at'][:10]!='2026-11-30']
print('mattutino senza oggi n',len(m),'mediana',statistics.median([imp(p) for p in m]))
print('PAUSA?', __import__('pathlib').Path('/root/.hermes/profiles/raziel-news/x-queue/PAUSA').exists())
# quali mattutini erano esterni
for p in sorted(ed,key=lambda x:x['created_at']):
    print(p['created_at'][:16], imp(p))
