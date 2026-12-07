import json
d=json.load(open('/root/.hermes/profiles/raziel-news/x-queue/2026-12-05.json'))
for dr in d['drafts']:
    if dr.get('published_tweet_id')=='2129188092405755978':
        print(json.dumps(dr,indent=1,ensure_ascii=False))
