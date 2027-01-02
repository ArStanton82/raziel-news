import json
with open("/tmp/rel.json") as f:
    rels = json.load(f)
for r in rels[:4]:
    print("TAG:", r.get("tag_name"), "| name:", r.get("name"), "| published:", r.get("published_at"), "| prerelease:", r.get("prerelease"))
    print("URL:", r.get("html_url"))
    body = r.get("body") or ""
    print("BODY:", " ".join(body.split())[:1200])
    print("---")
