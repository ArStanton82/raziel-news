import json, glob, os

files = sorted(glob.glob("/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-28/*.json"))
for f in files:
    base = os.path.basename(f)
    d = json.load(open(f))
    for p in (d.get("data") or []):
        ents = (p.get("entities") or {}).get("urls") or []
        if ents:
            exp = [e.get("expanded_url") for e in ents]
            print(base, p["id"], p["created_at"], exp)
