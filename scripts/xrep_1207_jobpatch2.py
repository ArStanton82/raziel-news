import json
p='/root/.hermes/profiles/raziel-news/cron/jobs.json'
d=json.load(open(p))
for j in d['jobs']:
    if j['name']=='x-draft-mattutino':
        j['prompt']=j['prompt'].replace('BOZZA 08:15 <domani>','BOZZA 20:15 <domani>')
        print('ok', j['prompt'].count('BOZZA 20:15'))
json.dump(d, open(p,'w'), ensure_ascii=False, indent=2)
