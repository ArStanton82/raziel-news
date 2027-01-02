import json, glob, os, sys

d = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-27"
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    name = os.path.basename(f)
    try:
        with open(f) as fh:
            j = json.load(fh)
    except Exception as e:
        print("=== %s BROKEN %s" % (name, e))
        continue
    data = j.get("data") or []
    users = {}
    for u in ((j.get("includes") or {}).get("users") or []):
        users[u["id"]] = u["username"]
    print("\n=== %s  (n=%d) ===" % (name, len(data)))
    for p in data:
        au = users.get(p.get("author_id"), "?")
        pm = p.get("public_metrics") or {}
        txt = " ".join((p.get("text") or "").split())
        print("- %s | %s | %s | like=%s rt=%s imp=%s" % (
            p.get("created_at"), au, p["id"], pm.get("like_count"), pm.get("retweet_count"), pm.get("impression_count")))
        print("  %s" % txt[:900])
