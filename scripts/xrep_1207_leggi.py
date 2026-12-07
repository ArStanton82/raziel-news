import json
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
m=json.load(open(RAW+'xrep_1207_mentions.json'))
for x in m['data']:
    if x['id'] in ('2127615295363625440','2128835689466708228'): print(x['created_at'], x['author_id'], '\n', x['text'], '\n---')
d={p['id']:p for p in json.load(open(RAW+'xrep_1207_tweets.json'))['data']}
for pid in ('2127376153539125583','2128463355014721940','2128931396370460916','2129293761758810217','2129656161053954524'):
    print(pid, '\n', d[pid]['text'], '\n===')
