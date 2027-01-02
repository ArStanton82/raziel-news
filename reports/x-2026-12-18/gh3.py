import json
cm = json.load(open('/tmp/cm.json'))
want = ['5b65d74cc6','e74fcb0b91','6e1207a889','364f658202']
for c in cm:
    if c['sha'][:10] in want:
        print(c['sha'], c['commit']['author']['date'], c['html_url'], (c['commit']['message'] or '').split('\n')[0][:120])
