import json, glob, os, sys

def parse(path):
    with open(path) as f:
        raw = f.read()
    if len(raw) < 60:
        return None, raw
    try:
        d = json.loads(raw)
    except Exception as e:
        return None, str(e)
    users = {}
    for u in d.get("includes", {}).get("users", []):
        users[u["id"]] = u.get("username", "?")
    out = []
    for t in d.get("data", []):
        pm = t.get("public_metrics", {}) or {}
        out.append({
            "id": t.get("id"),
            "created_at": t.get("created_at"),
            "user": users.get(t.get("author_id"), "?"),
            "text": t.get("text", "").replace("\n", " "),
            "like": pm.get("like_count"),
            "rt": pm.get("retweet_count"),
            "reply": pm.get("reply_count"),
            "views": pm.get("impression_count"),
            "meta": d.get("meta"),
        })
    return out, None

files = sorted(glob.glob("*.json"))
for f in files:
    res, err = parse(f)
    print("=" * 70)
    print("FILE:", f)
    if res is None:
        print("  (no data) raw:", err[:200] if err else "")
        continue
    print("  count:", len(res), "meta:", res[0]["meta"] if res else None)
    for t in res:
        print("-" * 60)
        print(f"{t['created_at']} | @{t['user']} | id={t['id']}")
        print(f"  likes={t['like']} rt={t['rt']} reply={t['reply']} views={t['views']}")
        print(t["text"][:700])
