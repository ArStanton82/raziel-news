import json
d=json.load(open('/root/.hermes/profiles/raziel-news/cache/scratch/followers.json'))
print(d.get('meta'))
f=d.get('data',[])
print('campione', len(f))
from collections import Counter
c=Counter(tuple(sorted(x.get('connection_status',[]))) for x in f)
print(c)
bi=sum(1 for x in f if 'following' in x.get('connection_status',[]))
print('bidirezionali', bi, 'su', len(f), '=', round(100*bi/len(f),1),'%')
