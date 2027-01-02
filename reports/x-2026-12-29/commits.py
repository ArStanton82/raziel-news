import json

p = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-29/commits.json"
d = json.load(open(p, encoding="utf-8"))
print("commits:", len(d))
for c in d:
    msg = c["commit"]["message"].split("\n")[0]
    print(c["sha"][:12], "|", c["commit"]["committer"]["date"], "|", msg[:110])
