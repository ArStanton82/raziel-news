import json, glob, os
d = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-18'
want = {'2133687973107405202','2133679235982131546','2133787112063500458','2133791916009648467','2133799088894492813','2133761035853046002','2133776597874536488','2133701906803667197','2133740530655768833','2133740577615212839','2133596843540087032','2133691675704967644','2133681810194223367','2133677094198505576'}
for f in glob.glob(os.path.join(d, '*.json')):
    j = json.load(open(f))
    users = {u['id']: u['username'] for u in (j.get('includes', {}) or {}).get('users', [])}
    for p in j.get('data') or []:
        if p.get('id') in want:
            print('---', p['id'], '@' + users.get(p.get('author_id'), '?'), p.get('created_at'))
            print('TEXT:', (p.get('text') or '').replace('\n', ' '))
            print('METRICS:', json.dumps(p.get('public_metrics')))
            ents = p.get('entities') or {}
            for u in ents.get('urls', []):
                print('URL:', u.get('expanded_url'), '|', u.get('display_url'))
            for m in (p.get('attachments') or {}).get('media_keys', []) or []:
                print('MEDIA:', m)
            want.discard(p['id'])
print('MISSING', want)
