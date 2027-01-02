import json, glob, os

d = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-27"
for name in ["core-HermesWatcher.json", "core-venicestats.json", "core-BitcoinMagazine.json", "core-CoinDesk.json"]:
    with open(os.path.join(d, name)) as fh:
        j = json.load(fh)
    users = {u["id"]: u["username"] for u in ((j.get("includes") or {}).get("users") or [])}
    print("===", name)
    for p in (j.get("data") or []):
        au = users.get(p.get("author_id"), "?")
        urls = []
        for k, v in (p.get("entities") or {}).items():
            if isinstance(v, list):
                for e in v:
                    if "expanded_url" in e:
                        urls.append(e["expanded_url"])
        if urls:
            print(p["id"], au, p.get("created_at"), "->", urls)
