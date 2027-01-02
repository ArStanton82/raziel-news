import json

base = '/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-25/'
cs = json.load(open(base + 'gh-commits.json'))
print('--- hermes-agent commits')
for c in cs:
    msg = (c['commit']['message'] or '').split('\n')[0]
    print(c['sha'][:10], '|', c['commit']['committer']['date'], '|', msg[:160])
print('--- hermes-official-plugins commits')
for c in json.load(open(base + 'gh-plugins.json')):
    msg = (c['commit']['message'] or '').split('\n')[0]
    print(c['sha'][:10], '|', c['commit']['committer']['date'], '|', msg[:160], '| files:', len(c.get('files', []) or []))
