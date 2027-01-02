import json, glob, os

d = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-27"
want = {"2137081077009445252", "2137081088828952751", "2136990492479181294", "2136990504265130285",
        "2137035770871636243", "2136643825137250413"}
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    with open(f) as fh:
        j = json.load(fh)
    for p in (j.get("data") or []):
        if p["id"] in want:
            print(os.path.basename(f), p["id"], p.get("created_at"), json.dumps(p.get("public_metrics")))
            print("   TEXT:", " ".join(p["text"].split()))
