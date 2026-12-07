import json
from collections import Counter
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
f=json.load(open(RAW+'xrep_1207_followers.json'))
u=f.get('data',[])
c=Counter()
for x in u:
    s=x.get('connection_status')
    if isinstance(s,list): s='+'.join(sorted(s))
    c[s]+=1
print('campione follower', len(u), dict(c))
bid=sum(1 for x in u if 'following' in (x.get('connection_status') or []) if True)
print('bidir %', round(bid/len(u)*100,1), bid)
print('meta', f.get('meta'))
m=json.load(open(RAW+'xrep_1207_mentions.json'))
print('mentions', len(m.get('data',[])))
for x in m.get('data',[]):
    if x['created_at']>='2026-11-30T08:00:00.000Z':
        print(x['created_at'], x['id'], x['author_id'], x['conversation_id'], (x.get('referenced_tweets') or [{}])[0].get('id'), '|', x['text'][:90].replace('\n',' '))
u2=json.load(open(RAW+'xrep_1207_tweets.json'))['data']
print('--- click link 3:')
for p in u2:
    o=p.get('organic_metrics') or {}
    if o.get('url_link_clicks'): print(p['created_at'], p['id'], o['url_link_clicks'], p['text'][:80].replace('\n',' '))
