import json
base = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-25/'
cs = json.load(open(base + 'gh-commits.json'))
want = ['5436459f76','a52207f553','10fe0dafb5','2b3c112b2d','09d19b2c11','bb0cef574d','4995029f53']
for c in cs:
    if c['sha'][:10] in want:
        print(c['sha'], '|', c['html_url'], '|', (c['commit']['message'] or '').split('\n')[0])
