import json
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'xrep_1207_tweets.json')); posts=d['data']
for p in posts:
    if p['id']=='2128712217965039689':
        print(json.dumps(p,indent=1)[:1500])
# chiavi metriche disponibili
ks=set()
for p in posts:
    for m in ('non_public_metrics','organic_metrics','promoted_metrics'):
        if p.get(m): ks.add((m,tuple(sorted(p[m].keys()))))
for k in sorted(ks): print(k)
print('promoted presenti:', sum(1 for p in posts if p.get('promoted_metrics')))
