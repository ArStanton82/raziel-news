import json, statistics, datetime, glob, os

RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
d=json.load(open(RAW+'tweets_raw.json'))
posts=d['data']
CUT='2026-11-23T07:16:25Z'
def ts(p): return p['created_at']
def imp(p):
    o=p.get('organic_metrics') or {}; n=p.get('non_public_metrics') or {}
    return o.get('impression_count', n.get('impression_count', 0))

window=[p for p in posts if ts(p)>=CUT]
orig=[p for p in window if not p.get('referenced_tweets')]
# editoriali = originali con media o senza URL
ed=[]
for p in orig:
    urls=[u for u in p.get('entities',{}).get('urls',[]) if not u.get('media_key') and 'raziel.news' in u.get('expanded_url','')]
    if urls: continue
    ed.append(p)
print('editoriali totali', len(ed))

# coda: mappa id-> (open_len, thread_len)
qmap={}
for f in glob.glob('/root/.hermes/profiles/raziel-news/x-queue/2026-11-2[3-9].json')+['/root/.hermes/profiles/raziel-news/x-queue/2026-11-30.json']:
    for dr in json.load(open(f))['drafts']:
        qmap[dr.get('published_tweet_id')]=(len(dr.get('text','')), len(dr.get('thread',[])))

def question_in_thread(p):
    tid=p['id']
    # trova le reply nostre a questo id in finestra
    kids=[x for x in window if any(r['id']==tid for r in x.get('referenced_tweets',[]))]
    return any('?' in (k.get('text') or '') for k in kids), len(kids)

rows=[]
for p in sorted(ed,key=lambda x:ts(x)):
    m=p['public_metrics']; n=p.get('non_public_metrics') or {}
    q=qmap.get(p['id'])
    if q:
        open_len, th=q
        qm,_=question_in_thread(p)
        compliant = open_len<280 and th>=1
        kind='pipeline'
    else:
        open_len=len(p.get('text','')); th=0; qm=False; compliant=False; kind='manuale'
    rows.append(dict(id=p['id'],date=ts(p),imp=imp(p),like=m['like_count'],rep=m['reply_count'],
        bm=m.get('bookmark_count',0),urlc=n.get('url_link_clicks',0),prof=n.get('user_profile_clicks',0),
        open_len=open_len,thread=th,q=qm,compliant=compliant,kind=kind,lang=p.get('lang')))

for r in rows:
    print(r['date'][:16], r['id'], 'imp',r['imp'],'rep',r['rep'],'like',r['like'],'bm',r['bm'],'urlc',r['urlc'],'prof',r['prof'],'open',r['open_len'],'thread',r['thread'],'q',r['q'],'compl',r['compliant'],r['kind'],r['lang'])

def med(xs): return statistics.median(xs) if xs else None
allimp=[r['imp'] for r in rows]
print('\nTUTTI n',len(rows),'mediana',med(allimp),'tot',sum(allimp),'max',max(allimp))
comp=[r for r in rows if r['compliant']]
longs=[r for r in rows if r['kind']=='pipeline' and not r['compliant']]
print('COMPLIANT n',len(comp),'mediana',med([r['imp'] for r in comp]),'tot',sum(r['imp'] for r in comp))
print('LUNGHI-SENZA-THREAD n',len(longs),'mediana',med([r['imp'] for r in longs]),'tot',sum(r['imp'] for r in longs))
print('question in compliant thread', sum(1 for r in comp if r['q']), '/', len(comp))
print('like tot',sum(r['like'] for r in rows),'bm tot',sum(r['bm'] for r in rows),'urlc tot',sum(r['urlc'] for r in rows),'prof tot',sum(r['prof'] for r in rows))
print('reply_count tot',sum(r['rep'] for r in rows))
# risposte nostre = thread + link reply (1)
nostre=sum(r['thread']+1 for r in rows if r['kind']=='pipeline')
print('nostre reply interne (thread+link)', nostre, '-> risposte umane', sum(r['rep'] for r in rows)-nostre)
print('url clicks tutti i post finestra', sum((p.get('non_public_metrics') or {}).get('url_link_clicks',0) for p in window))
print('profile clicks tutti', sum((p.get('non_public_metrics') or {}).get('user_profile_clicks',0) for p in window))
print('promoted non vuote', sum(1 for p in window if p.get('promoted_metrics')))
# reach
act=170; tot=399
print('reach mediana su attivi %', round(100*med(allimp)/act,1), 'su totali %', round(100*med(allimp)/tot,1))
print('reach mediana compliant su attivi %', round(100*med([r['imp'] for r in comp])/act,1))
# composizione
print('originali', len(orig), 'link-reply', sum(1 for p in window if p.get('referenced_tweets') and any(u.get('media_key') is None and 'raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))))
print('risposte con testo', sum(1 for p in window if p.get('referenced_tweets') and not any('raziel.news' in u.get('expanded_url','') for u in p.get('entities',{}).get('urls',[]))))
# per giorno
from collections import Counter
print('per giorno', Counter(r['date'][:10] for r in rows))
print('orari', [r['date'][11:16] for r in rows])
