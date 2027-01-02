import json
cm = json.load(open('/tmp/cm.json'))
for c in cm:
    if c['sha'][:10] in ('5b65d74cc6','e74fcb0b91','6e1207a889','d4eb52cf30','c084d9b5ab','364f658202'):
        print('###', c['sha'][:10], c['commit']['author']['date'])
        print(c['commit']['message'][:700])
