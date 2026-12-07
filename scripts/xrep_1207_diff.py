import json
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
tw={p['id']:p for p in json.load(open(RAW+'xrep_1207_tweets.json'))['data']}
d=json.load(open('/root/.hermes/profiles/raziel-news/x-queue/2026-12-05.json'))
for dr in d['drafts']:
    pid=dr.get('published_tweet_id')
    if pid and pid in tw:
        print('=== QUEUE', len(dr['text']))
        print(dr['text'])
        print('=== PUBBLICATO', len(tw[pid]['text']))
        print(tw[pid]['text'])
        print()
