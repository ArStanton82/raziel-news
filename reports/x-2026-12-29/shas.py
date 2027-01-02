import json
p = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-29/commits.json"
d = json.load(open(p, encoding="utf-8"))
for c in d:
    print(c["sha"], "|", c["commit"]["author"]["date"], "|", c["commit"]["committer"]["date"], "|", c["commit"]["message"].split("\n")[0][:95])
