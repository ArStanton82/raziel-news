import json, glob, statistics
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'tweets_raw.json')); posts=d['data']
CUT='2026-11-23T07:00:00Z'
def imp(p):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    return o.get('impression_count', n.get('impression_count', 0))
w=[p for p in posts if p['created_at']>=CUT]
# composizione dei 100
rep=[p for p in posts if p.get('referenced_tweets') and any(r['type']=='replied_to' for r in p['referenced_tweets'])]
quo=[p for p in posts if p.get('referenced_tweets') and any(r['type']=='quoted' for r in p['referenced_tweets'])]
orig=[p for p in posts if not p.get('referenced_tweets')]
def islink(p):
    return any('raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))
print('100 post: risposte', len(rep), 'di cui nostre link-reply', sum(1 for p in rep if islink(p)), 'quote', len(quo), 'originali', len(orig))
print('originali con media', sum(1 for p in orig if p.get('attachments')))
# finestra
rep_w=[p for p in w if p in rep]; orig_w=[p for p in w if p in orig]
print('finestra: risposte', len(rep_w), 'link-reply', sum(1 for p in rep_w if islink(p)), 'altre risposte', sum(1 for p in rep_w if not islink(p)), 'quote', sum(1 for p in w if p in quo), 'originali', len(orig_w))
ed=[p for p in orig_w if not islink(p)]
print('editoriali', len(ed), 'con media', sum(1 for p in ed if p.get('attachments')))
# thread e domanda dalla coda
qmap={}
for f in glob.glob('/root/.hermes/profiles/raziel-news/x-queue/2026-11-2[3-9].json')+['/root/.hermes/profiles/raziel-news/x-queue/2026-11-30.json']:
    for dr in json.load(open(f))['drafts']:
        qmap[dr.get('published_tweet_id')]=dr
comp=[];lung=[]
for p in ed:
    dr=qmap.get(p['id'])
    if not dr: continue
    th=dr.get('thread',[])
    ok = len(dr['text'])<280 and 1<=len(th)<=3 and '?' in (th[-1] if th else '')
    (comp if ok else lung).append(p)
print('rispettano apertura<280+thread con domanda:', len(comp), 'mediana', statistics.median([imp(p) for p in comp]) if comp else None)
print('non rispettano (lunghi senza thread):', len(lung), 'mediana', statistics.median([imp(p) for p in lung]) if lung else None)
print('aperture lunghe >280:', [len(qmap[p['id']]['text']) for p in ed if p['id'] in qmap and len(qmap[p['id']]['text'])>280])
print('thread con domanda finale:', sum(1 for p in ed if p['id'] in qmap and '?' in (qmap[p['id']].get('thread') or [''])[-1]), 'su', sum(1 for p in ed if p['id'] in qmap))
print('link nel corpo:', sum(1 for p in ed if islink(p)))
print('post senza domanda in thread:', [p['id'] for p in ed if p['id'] in qmap and '?' not in (qmap[p['id']].get('thread') or [''])[-1]])
# età >=3 giorni only
comp_old=[p for p in comp if p['created_at']< '2026-11-27T07:00:00Z']
print('comp con età>=3gg', len(comp_old), [imp(p) for p in comp_old])
print('lung tutti età>=3gg', [imp(p) for p in lung])
