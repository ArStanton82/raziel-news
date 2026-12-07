import json,glob,statistics
RAW='/root/.hermes/profiles/raziel-news/cache/scratch/'
tw={p['id']:p for p in json.load(open(RAW+'xrep_1207_tweets.json'))['data']}
q={}
for f in ['/root/.hermes/profiles/raziel-news/x-queue/2026-11-30.json']+sorted(glob.glob('/root/.hermes/profiles/raziel-news/x-queue/2026-12-0*.json')):
    for dr in json.load(open(f)).get('drafts',[]):
        if dr.get('published_tweet_id'): q[dr['published_tweet_id']]=dr
def theme(dr):
    s=(dr.get('article','')+' '+dr['id']).lower()
    if 'bitcoin' in s or 'btc' in s: return 'bitcoin'
    if 'venice' in s or 'diem' in s or 'vvv' in s: return 'venice'
    if 'hermes' in s or 'deepseek' in s or 'solverforge' in s or 'catalogo' in s: return 'hermes/ai'
    if 'omarchy' in s or 'asahi' in s or 'tensorfold' in s or 'gpu' in s: return 'macchina/omarchy'
    return 'altro/'+s[:40]
rows=[]
for pid,dr in q.items():
    if pid not in tw: continue
    p=tw[pid]; o=p.get('organic_metrics') or {}
    rows.append((o.get('impression_count',0), p['created_at'], theme(dr), len(dr['text']), dr.get('article'), pid))
rows.sort()
from collections import defaultdict
g=defaultdict(list)
for r in rows: g[r[2]].append(r[0])
for k,v in g.items(): print(k, len(v), v, 'mediana', statistics.median(v))
print('--- estremi')
for r in rows: print(r)
print('media aperture conforme<=256:', sum(1 for r in rows if r[3]<=256), 'non conforme', sum(1 for r in rows if r[3]>256))
conf=[r[0] for r in rows if r[3]<=256]; lun=[r[0] for r in rows if r[3]>256]
print('mediana conformi', statistics.median(conf) if conf else None, 'mediana lunghe', statistics.median(lun))
