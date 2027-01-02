import json, re

raw = open("reports/x-2026-12-07/gh-commits.json", encoding="utf-8").read()
d = json.loads(raw)
for c in d[:14]:
    msg = c["commit"]["message"].split("\n")[0]
    print(c["sha"], c["commit"]["author"]["date"], msg)
