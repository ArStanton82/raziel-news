import json, statistics
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'tweets_raw.json'))
posts=d['data']; CUT='2026-11-23T07:00:00Z'
def ts(p): return p['created_at']
def imp(p):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    return o.get('impression_count', n.get('impression_count', 0))
w=[p for p in posts if ts(p)>=CUT]
orig=[p for p in w if not p.get('referenced_tweets')]
ed=[]
for p in orig:
    u=[x for x in p.get('entities',{}).get('urls',[]) if not x.get('media_key') and 'raziel.news' in x.get('expanded_url','')]
    if not u: ed.append(p)
print('editoriali', len(ed))
morn=[p for p in ed if p['created_at'][11:16] < '10:00']
day=[p for p in ed if p['created_at'][11:16] >= '10:00']
print('mattutino n',len(morn),'mediana',statistics.median([imp(p) for p in morn]) if morn else None, [imp(p) for p in morn])
print('giornata n',len(day),'mediana',statistics.median([imp(p) for p in day]), [imp(p) for p in day])
print('tutti n',len(ed),'mediana',statistics.median([imp(p) for p in ed]))
# età in giorni
import datetime
now=datetime.datetime(2026,11,30,9,0)
for p in sorted(ed,key=lambda x:ts(x)):
    t=datetime.datetime.strptime(p['created_at'],'%Y-%m-%dT%H:%M:%S.000Z')
    print(p['created_at'][:16], f'età {(now-t).total_seconds()/86400:.1f}g', imp(p))
# escluso post di oggi
old=[p for p in ed if p['created_at'][:10]!='2026-11-30']
print('senza oggi n',len(old),'mediana',statistics.median([imp(p) for p in old]))
