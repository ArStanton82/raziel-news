import json, sys
sys.path.insert(0, '/root/.hermes/profiles/raziel-news/workspace/raziel-news/scripts')
import x_post_guard as g
d=json.load(open('/root/.hermes/profiles/raziel-news/x-queue/2026-12-05.json'))
for dr in d['drafts']:
    if dr.get('media_id'):
        p,a=g.controlla(dr, [])
        print('bozza', dr['id'], 'len', len(dr['text']), '-> blocchi', p, '| avvisi', a)
t=json.load(open('/root/.hermes/profiles/raziel-news/x-queue/2026-12-07.json'))
for dr in t['drafts']:
    p,a=g.controlla(dr, [])
    print('oggi', dr['id'], 'len', len(dr['text']), '-> blocchi', p, '| avvisi', a)
