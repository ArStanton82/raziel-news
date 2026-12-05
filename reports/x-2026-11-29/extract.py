import json, glob, os, datetime

D = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-11-29"
rows = []
for f in sorted(glob.glob(os.path.join(D, "*.json"))):
    try:
        j = json.load(open(f))
    except Exception as e:
        print("PARSE FAIL", f, e)
        continue
    users = {}
    for u in j.get("includes", {}).get("users", []):
        users[u["id"]] = u["username"]
    data = j.get("data", []) or []
    print("### FILE", os.path.basename(f), "items", len(data), "meta", j.get("meta", {}))
    for p in data:
        ca = p.get("created_at", "")
        rows.append((ca, os.path.basename(f), users.get(p.get("author_id"), "?"), p.get("id"), p.get("text", ""), p.get("public_metrics", {})))

rows.sort(key=lambda r: r[0], reverse=True)
print("\n===== POSTS (desc by created_at) =====")
for ca, f, u, i, t, m in rows:
    if ca < "2026-11-27":
        continue
    tt = " ".join(t.split())
    print(f"[{ca}] {u} | {f} | https://x.com/{u}/status/{i}")
    print("   ", tt[:500])
    print("    METRICS like=%s rt=%s reply=%s imp=%s" % (m.get("like_count"), m.get("retweet_count"), m.get("reply_count"), m.get("impression_count")))
