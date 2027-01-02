import json
r = json.load(open('rel.json'))
print('RELEASE:', r.get('tag_name'), r.get('published_at'), r.get('html_url'))
print('NAME:', r.get('name'))
print(r.get('body', '')[:5000])
print('='*40)
p = json.load(open('pr180614.json'))
for k in ('number','title','state','merged_at','created_at','html_url'):
    print(k, ':', p.get(k))
print('BODY:', (p.get('body') or '')[:800])
