import json
d=json.load(open('/root/.hermes/profiles/raziel-news/x-queue/follow-back-log.json'))
tot=0
for k in sorted(d):
    if k>='2026-11-30': print(k, len(d[k])); tot+=len(d[k])
print('tot', tot)
j=json.load(open('/root/.hermes/profiles/raziel-news/cron/jobs.json'))
print('job', len(j['jobs']))
