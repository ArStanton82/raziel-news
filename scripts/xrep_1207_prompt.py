import json
p='/root/.hermes/profiles/raziel-news/cron/jobs.json'
d=json.load(open(p))
for j in d['jobs']:
    if j['name'].startswith('x-draft'):
        print('#####', j['name'])
        print(j['prompt'][j['prompt'].find('FORMATO')-200:j['prompt'].find('FORMATO')+1200])
