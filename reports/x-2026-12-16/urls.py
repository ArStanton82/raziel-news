import json
base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-16/"
ids = {"2133079743381815653", "2133079755176210818", "2133023678766129623", "2133053351936090461", "2133044180519899608", "2133020652739449276", "2133044080540270635", "2132939600171814996"}
for fn in ["core-HermesWatcher.json", "kw-hermes.json", "kw-venice.json", "core-Teknium.json"]:
    j = json.load(open(base + fn))
    for p in j.get("data", []):
        if p["id"] in ids:
            urls = [u.get("expanded_url") or u.get("unwound_url") for u in (p.get("entities", {}).get("urls") or [])]
            print(fn, p["id"], p["created_at"], "->", urls)
