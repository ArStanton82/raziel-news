import json, glob, os, sys

base = "reports/x-2026-12-07"
files = sorted(glob.glob(os.path.join(base, "*.json")))
for f in files:
    name = os.path.basename(f)
    print("=" * 100)
    print("FILE:", name)
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print("  PARSE ERROR:", e)
        continue
    data = d.get("data") or []
    users = {u["id"]: u["username"] for u in (d.get("includes") or {}).get("users", [])}
    print("  result_count:", (d.get("meta") or {}).get("result_count"), "items:", len(data))
    rows = []
    for t in data:
        rows.append(t)
    rows.sort(key=lambda t: t.get("created_at", ""), reverse=True)
    for t in rows:
        uname = users.get(t.get("author_id"), "?")
        m = t.get("public_metrics") or {}
        txt = " ".join((t.get("text") or "").split())
        print(f"--- {t.get('created_at')} @{uname} id={t.get('id')}")
        print(f"    link: https://x.com/{uname}/status/{t.get('id')}")
        print(f"    m: like={m.get('like_count')} rt={m.get('retweet_count')} imp={m.get('impression_count')}")
        print(f"    txt: {txt[:700]}")
