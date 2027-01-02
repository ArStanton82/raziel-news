#!/usr/bin/env python3
import json, os
d = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(d, 'gh-releases.json')) as fh:
    rel = json.load(fh)
for r in rel[:3]:
    print(r.get('tag_name'), r.get('html_url'), r.get('published_at'))
for fn in ('gh-agent.json', 'gh-plugins.json', 'gh-selfevo.json'):
    with open(os.path.join(d, fn)) as fh:
        c = json.load(fh)
    print('---', fn)
    for x in c[:15]:
        print(x['sha'][:12], x['commit']['author']['date'], x['commit']['message'].splitlines()[0][:90])
