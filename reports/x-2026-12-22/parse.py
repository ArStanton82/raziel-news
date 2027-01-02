import json, glob, os

out = []
for f in sorted(glob.glob("*.json")):
    try:
        d = json.load(open(f))
    except Exception as e:
        out.append(f"== {f}: ERRORE {e}")
        continue
    data = d.get("data", []) or []
    users = {u["id"]: u["username"] for u in (d.get("includes", {}) or {}).get("users", [])}
    out.append(f"\n== {f} : {len(data)} post")
    for p in data:
        u = users.get(p.get("author_id"), "?")
        t = p.get("text", "").replace("\n", " ")
        m = p.get("public_metrics", {}) or {}
        out.append(f"-- @{u} | {p.get('created_at')} | id={p.get('id')} | like={m.get('like_count')} rt={m.get('retweet_count')} rep={m.get('reply_count')} imp={m.get('impression_count')}")
        out.append(f"   {t[:600]}")

open("dump.txt", "w").write("\n".join(out))
print("\n".join(out))
