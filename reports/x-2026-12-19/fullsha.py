#!/usr/bin/env python3
import json, os
d = os.path.dirname(os.path.abspath(__file__))
want = ['68f6f3b', 'd1b0914', '9b2e5d0', 'd9a4469', '53007fb', '76b76ff', '9fa5872']
for fn in ('gh-agent.json', 'gh-plugins.json'):
    with open(os.path.join(d, fn)) as fh:
        c = json.load(fh)
    for x in c:
        if x['sha'][:7] in want:
            print(x['sha'], '|', x['commit']['message'].splitlines()[0][:120])
