import json
d=json.load(open('/root/.hermes/profiles/raziel-news/cache/scratch/mentions.json'))
print(d.get('meta'))
for x in d.get('data',[]):
    print(x['created_at'], x['id'], x.get('author_id'), repr(x['text'])[:120], x.get('referenced_tweets'))
