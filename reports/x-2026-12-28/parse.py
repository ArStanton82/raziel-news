import json, glob, os

files = sorted(glob.glob("/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-28/*.json"))
for f in files:
    base = os.path.basename(f)
    try:
        d = json.load(open(f))
    except Exception as e:
        print("=== %s ERROR %s" % (base, e)); continue
    data = d.get("data") or []
    users = {}
    for u in (d.get("includes") or {}).get("users") or []:
        users[u["id"]] = u["username"]
    print("=== %s  count=%d meta=%s" % (base, len(data), d.get("meta")))
    for p in data:
        m = p.get("public_metrics") or {}
        print("--- id=%s user=@%s date=%s" % (p["id"], users.get(p.get("author_id"), p.get("author_id")), p.get("created_at")))
        print("likes=%s rt=%s replies=%s imp=%s" % (m.get("like_count"), m.get("retweet_count"), m.get("reply_count"), m.get("impression_count")))
        print((p.get("text") or "").replace("\n", " "))
        if p.get("referenced_tweets"):
            print("ref=%s" % p["referenced_tweets"])
