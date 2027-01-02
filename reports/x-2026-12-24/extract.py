import json, glob, os

files = sorted(glob.glob("*.json"))
for f in files:
    try:
        d = json.load(open(f))
    except Exception as e:
        print(f"== {f} ERRORE PARSE: {e}")
        continue
    data = d.get("data", []) or []
    users = {u["id"]: u["username"] for u in (d.get("includes", {}) or {}).get("users", [])}
    rc = (d.get("meta", {}) or {}).get("result_count")
    print(f"== {f} count={rc} n={len(data)}")
    for p in data:
        u = users.get(p.get("author_id"), "?")
        m = p.get("public_metrics", {}) or {}
        txt = " ".join(p.get("text", "").split())
        print(f"- @{u} | {p.get('created_at')} | https://x.com/{u}/status/{p.get('id')}")
        print(f"  METRICS like={m.get('like_count')} rt={m.get('retweet_count')} rep={m.get('reply_count')} views={m.get('impression_count')}")
        print(f"  TEXT {txt[:700]}")
