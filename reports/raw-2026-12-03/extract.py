import json, glob, os, datetime

d = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    name = os.path.basename(f)
    try:
        data = json.load(open(f))
    except Exception as e:
        print("=== %s  PARSE ERROR %s" % (name, e))
        continue
    posts = data.get("data") or []
    users = {u["id"]: u["username"] for u in (data.get("includes", {}).get("users") or [])}
    print("=== %s  n=%d" % (name, len(posts)))
    for p in posts:
        u = users.get(p.get("author_id"), "?")
        m = p.get("public_metrics") or {}
        print("  %s | %s | %s" % (p.get("created_at"), u, p.get("id")))
        print("    L=%s RT=%s I=%s" % (m.get("like_count"), m.get("retweet_count"), m.get("impression_count")))
        t = (p.get("text") or "").replace("\n", " ")
        print("    " + t[:700])
