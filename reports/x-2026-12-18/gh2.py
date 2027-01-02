import json
c = json.load(open('/tmp/pc.json'))
print("COMMIT", c['sha'][:10], c['commit']['author']['date'], (c['commit']['message'] or '').split('\n')[0])
for f in c.get('files', []):
    print(" file:", f.get('filename'), f.get('status'), f.get('additions'), f.get('deletions'))
    p = f.get('patch')
    if p:
        print(p[:3000])
l = json.load(open('/tmp/lpc.json'))
print("LP contents:", [x['name'] for x in l] if isinstance(l, list) else l)
