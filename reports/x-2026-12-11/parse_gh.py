import json

with open('/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-11/gh-release.json') as f:
    d = json.load(f)

print('tag:', d.get('tag_name'))
print('published_at:', d.get('published_at'))
print('name:', d.get('name'))
print('html_url:', d.get('html_url'))
print('---BODY---')
print(d.get('body', '')[:3500])
