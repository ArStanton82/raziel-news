import sys
sys.path.insert(0,'/root/.hermes/profiles/raziel-news/workspace/raziel-news/scripts')
import x_follow_back as f
from collections import Counter
c=f.candidati()
print('candidati', len(c), Counter(x['motivo'] for x in c))
print([x['id'] for x in c][:20])
st=f.stato_relazione([x['id'] for x in c[:150]])
nuovi=[x for x in c if 'following' not in st.get(x['id'],[])]
print('non seguiti', len(nuovi), [ (x['id'],x['motivo']) for x in nuovi][:20])
