import sys
sys.path.insert(0,'/root/.hermes/profiles/raziel-news/workspace/raziel-news/scripts')
import x_follow_back as f
c=f.candidati(); visti={x['id'] for x in c}
print('candidati', len(c))
e=f.da_like(visti)
print('da_like', len(e), [(x['id'],x['motivo']) for x in e][:10])
if e:
    st=f.stato_relazione([x['id'] for x in e])
    print('non seguiti', [x['id'] for x in e if 'following' not in st.get(x['id'],[])])
r=f.xurl('/2/users/1397653619172954118/tweets?max_results=20&exclude=replies,retweets&tweet.fields=created_at')
print('recenti', len(r.get('data') or []), [t['created_at'] for t in (r.get('data') or [])][:5])
if r.get('data'):
    lk=f.xurl('/2/tweets/%s/liking_users?max_results=100&user.fields=public_metrics' % r['data'][0]['id'])
    print('liking', json if False else len(lk.get('data') or []))
