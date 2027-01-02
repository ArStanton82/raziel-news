import json, glob, os, re

base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-16"
snaps = {}
for f in glob.glob(os.path.join(base, "*.json")):
    try:
        j = json.load(open(f))
    except Exception:
        continue
    users = {u["id"]: u["username"] for u in (j.get("includes") or {}).get("users") or []}
    for p in j.get("data") or []:
        uid = p["id"]
        m = p.get("public_metrics") or {}
        snap = (users.get(p.get("author_id")), p.get("created_at"),
                m.get("like_count"), m.get("retweet_count"), m.get("reply_count"),
                m.get("bookmark_count"), m.get("impression_count"))
        snaps.setdefault(uid, set()).add(snap)

path = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-16-report.md"
txt = open(path).read()
blocks = txt.split("\n### ")[1:]
print("blocks:", len(blocks))
ok = True
for b in blocks:
    title = b.split("\n", 1)[0][:70]
    mlink = re.search(r"- \*\*Link\*\*: (.+)", b)
    if not mlink:
        print("NO LINK:", title); ok = False; continue
    links = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", mlink.group(1))
    for user, uid in links:
        if uid not in snaps:
            print("MISSING ID:", title, uid); ok = False
            continue
        if not any(s[0] == user for s in snaps[uid]):
            print("USER MISMATCH:", title, uid, user, snaps[uid]); ok = False
    # metrics check
    mm = re.search(r"- \*\*Metriche\*\*: (.+)", b)
    if mm and links:
        line = mm.group(1)
        pairs = re.findall(r"likes=(\d+), reposts=(\d+), replies=(\d+), views=(\d+)", line)
        bm = re.findall(r"bookmarks=(\d+)", line)
        for i, (lk, rt, rp, vw) in enumerate(pairs):
            uid = links[i][1] if i < len(links) else None
            bmk = bm[i] if i < len(bm) else None
            found = any(s[2] == int(lk) and s[3] == int(rt) and s[4] == int(rp) and s[6] == int(vw) and (bmk is None or s[5] == int(bmk)) for s in snaps.get(uid, []))
            if not found:
                print("METRICS MISMATCH:", title, "id", uid, "reported", (lk, rt, rp, vw, bmk), "actual", snaps.get(uid))
                ok = False
print("last line:", repr(txt.strip().splitlines()[-1]))
print("OK" if ok else "PROBLEMS")
