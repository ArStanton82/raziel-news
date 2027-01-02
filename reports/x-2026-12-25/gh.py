import json

d = json.load(open('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-25/gh-latest.json'))
print('LATEST tag=', d.get('tag_name'), 'name=', d.get('name'), 'published=', d.get('published_at'), 'url=', d.get('html_url'))
print('BODY:', (d.get('body') or '')[:2500])
print('---')

rs = json.load(open('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-25/gh-releases.json'))
for r in rs[:6]:
    print('REL', r.get('tag_name'), '|', r.get('name'), '|', r.get('published_at'), '| prerelease=', r.get('prerelease'), '|', r.get('html_url'))
print('---')

c = json.load(open('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-25/gh-ch3.json'))
print('CH3 full_name=', c.get('full_name'), 'desc=', c.get('description'), 'stars=', c.get('stargazers_count'), 'created=', c.get('created_at'), 'pushed=', c.get('pushed_at'), 'archived=', c.get('archived'), 'msg=', c.get('message'))
