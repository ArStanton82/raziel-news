import json

d = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-27/"
with open(d + "gh-releases.json") as f:
    rel = json.load(f)
print("=== RELEASES ===")
for r in rel:
    print(r.get("tag_name"), "|", r.get("name"), "|", r.get("published_at"), "|", r.get("html_url"), "| prerelease=", r.get("prerelease"))

with open(d + "gh-commits.json") as f:
    cm = json.load(f)
print("\n=== COMMITS ===")
for c in cm:
    msg = (c["commit"]["message"] or "").split("\n")[0]
    print(c["created_at"] if "created_at" in c else c["commit"]["author"]["date"], "|", c["sha"][:40], "|", msg[:130])
    print("   https://github.com/NousResearch/hermes-agent/commit/" + c["sha"])
