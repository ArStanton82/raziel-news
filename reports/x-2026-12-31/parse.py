import json, sys, os, glob

d = sys.argv[1] if len(sys.argv) > 1 else "."
files = sys.argv[2:] if len(sys.argv) > 2 else sorted(glob.glob(os.path.join(d, "*.json")))

for f in files:
    try:
        with open(f) as fh:
            j = json.load(fh)
    except Exception as e:
        print("=== %s: ERRORE %s" % (f, e)); continue
    data = j.get("data") or []
    users = {u["id"]: u["username"] for u in (j.get("includes", {}).get("users") or [])}
    print("=== %s: %d post" % (os.path.basename(f), len(data)))
    for p in data:
        un = users.get(p.get("author_id"), "?")
        pm = p.get("public_metrics") or {}
        urls = [u.get("expanded_url") for u in (p.get("entities", {}).get("urls") or [])]
        print("--- @%s | %s | id=%s" % (un, p.get("created_at"), p.get("id")))
        print("TEXT: " + (p.get("text") or "").replace("\n", " "))
        print("METR: like=%s rt=%s rep=%s imp=%s" % (pm.get("like_count"), pm.get("retweet_count"), pm.get("reply_count"), pm.get("impression_count")))
        if urls:
            print("URLS: " + " , ".join([str(x) for x in urls]))
