import json, re, glob, os

base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-31"
posts = {}
for f in glob.glob(os.path.join(base, "*.json")):
    try:
        j = json.load(open(f))
    except Exception:
        continue
    if not isinstance(j, dict) or "data" not in j:
        continue
    users = {u["id"]: u["username"] for u in (j.get("includes", {}).get("users") or [])}
    for p in j.get("data") or []:
        posts.setdefault(p["id"], []).append((os.path.basename(f), users.get(p.get("author_id"), "?"), p.get("created_at"), p.get("public_metrics") or {}))

rp = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-31-report.md"
txt = open(rp).read()
blocks = txt.split("\n### ")
print("blocchi:", len(blocks) - 1)
bad = 0
for b in blocks[1:]:
    title = b.split("\n")[0][:80]
    for m in re.finditer(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", b):
        un, pid = m.group(1), m.group(2)
        if pid not in posts:
            print("ID NON NEI JSON:", un, pid, "|", title); bad += 1
        else:
            for snap in posts[pid]:
                ok = "OK" if snap[1].lower() == un.lower() else "USERNAME DIVERSO"
                print("%s %s/%s %s %s like=%s imp=%s %s" % (ok, un, pid, snap[2], snap[0], snap[3].get("like_count"), snap[3].get("impression_count"), title))
print("voci con id mancante:", bad)
print("ultime righe:")
print("\n".join(txt.strip().split("\n")[-3:])[:400])
