import json, glob, os

base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-16"
files = sorted(glob.glob(os.path.join(base, "*.json")))
for f in files:
    name = os.path.basename(f)
    try:
        with open(f) as fh:
            j = json.load(fh)
    except Exception as e:
        print("=== %s: ERRORE %s" % (name, e))
        continue
    data = j.get("data") or []
    users = {}
    for u in (j.get("includes") or {}).get("users") or []:
        users[u["id"]] = u["username"]
    meta = j.get("meta") or {}
    print("=== %s  count=%d  meta=%s" % (name, len(data), json.dumps(meta)))
    for p in data:
        un = users.get(p.get("author_id"), "?")
        m = p.get("public_metrics") or {}
        txt = " ".join(p.get("text", "").split())
        print("  - %s | @%s | id=%s | %s" % (p.get("created_at"), un, p.get("id"), txt[:420]))
        print("    metrics: like=%s rt=%s reply=%s quote=%s bookmark=%s view=%s" % (
            m.get("like_count"), m.get("retweet_count"), m.get("reply_count"),
            m.get("quote_count"), m.get("bookmark_count"), m.get("impression_count")))
