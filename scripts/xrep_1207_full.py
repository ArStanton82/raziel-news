import json, statistics, datetime
from collections import Counter
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'xrep_1207_tweets.json')); posts=d['data']
CUT='2026-11-30T08:00:00Z'
W=datetime.datetime(2026,11,30,8,0)
def dt(p): return datetime.datetime.strptime(p['created_at'],'%Y-%m-%dT%H:%M:%S.%fZ')
def kind(p):
    r=p.get('referenced_tweets') or []
    if any(x['type']=='replied_to' for x in r): return 'reply'
    if any(x['type']=='quoted' for x in r): return 'quote'
    if any(x['type']=='retweeted' for x in r): return 'rt'
    return 'orig'
def islink(p):
    return any('raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))
def imp(p):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    return o.get('impression_count', n.get('impression_count', 0))
w=[p for p in posts if p['created_at']>=CUT]
print('LETTURA 100:', dict(Counter(kind(p) for p in posts)))
print('FINESTRA', len(w), dict(Counter(kind(p) for p in w)))
rep=[p for p in w if kind(p)=='reply']
selfrep=[p for p in rep if any(r['id'] in {q['id'] for q in w} for r in p.get('referenced_tweets') or [])]
extrep=[p for p in rep if p not in selfrep]
linkrep=[p for p in rep if islink(p)]
print('risposte a noi stessi (thread/link):', len(selfrep), 'link in coda:', len(linkrep), 'risposte a terzi:', len(extrep))
ed=[p for p in w if kind(p)=='orig' and not islink(p)]
print('editoriali:', len(ed), 'con media:', sum(1 for p in ed if p.get('attachments')), 'senza media:', sum(1 for p in ed if not p.get('attachments')))
IM=[imp(p) for p in ed]
print('impressioni:', IM, 'mediana', statistics.median(IM), 'media', round(statistics.mean(IM),1))
print('reach su attivi 171:', round(statistics.median(IM)/171*100,1), '% su totali 404:', round(statistics.median(IM)/404*100,1),'%')
print('like', sum(p['public_metrics']['like_count'] for p in ed), 'bookmark', sum(p['public_metrics']['bookmark_count'] for p in ed),
      'url_link_clicks ed', sum((p.get('organic_metrics') or {}).get('url_link_clicks',0) for p in ed),
      'url_link_clicks tutti', sum((p.get('organic_metrics') or {}).get('url_link_clicks',0) for p in w),
      'profilo ed', sum((p.get('organic_metrics') or {}).get('user_profile_clicks',0) for p in ed))
print('promoted presenti:', sum(1 for p in w if p.get('promoted_metrics')))
# risposte umane: reply_count meno i nostri pezzi di thread
ids={p['id'] for p in ed}
ours=Counter()
for p in rep:
    for r in p.get('referenced_tweets') or []:
        ours[r['id']]+=1
tot_rc=sum(p['public_metrics']['reply_count'] for p in ed)
print('reply_count totale editoriali', tot_rc, 'nostri pezzi', sum(ours[i] for i in ids))
for p in sorted(ed,key=lambda x:x['created_at']):
    print(p['created_at'], p['id'], 'rc', p['public_metrics']['reply_count'], 'nostri', ours[p['id']], 'umani', p['public_metrics']['reply_count']-ours[p['id']], 'imp', imp(p), 'book', p['public_metrics']['bookmark_count'], 'like', p['public_metrics']['like_count'], 'len', len(p['text']), 'domanda_thread?')
# domande nei thread: ultimo pezzo self-reply
def thread_of(root):
    seq=[]; cur=root
    while True:
        nxt=[p for p in rep if any(r['id']==cur for r in p.get('referenced_tweets') or [])]
        if not nxt: break
        cur=nxt[0]['id']; seq.append(nxt[0])
        if islink(nxt[0]): break
    return seq
for p in sorted(ed,key=lambda x:x['created_at']):
    th=thread_of(p['id'])
    body=[x for x in th if not islink(x)]
    print(' THREAD', p['id'], 'pezzi', len(body), 'ultimo:', repr((body[-1]['text'][-60:]) if body else None), 'domanda:', bool(body and body[-1]['text'].rstrip().endswith('?')))
# slot
m=[p for p in ed if 18<=dt(p).hour<22]
g=[p for p in ed if 11<=dt(p).hour<15]
print('slot 20:15 n', len(m), m and statistics.median([imp(x) for x in m]))
print('slot 13:15 n', len(g), g and statistics.median([imp(x) for x in g]))
# apertura
print('aperture >280:', sum(1 for p in ed if len(p['text'])>280), 'su', len(ed))
