import json, glob, os, re
base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports"
d = os.path.join(base, "raw-2026-12-03")
posts = {}
for f in glob.glob(os.path.join(d, "*.json")):
    try:
        data = json.load(open(f))
    except Exception:
        continue
    users = {u["id"]: u["username"] for u in (data.get("includes", {}).get("users") or [])}
    for p in (data.get("data") or []):
        posts.setdefault(p["id"], []).append((users.get(p["author_id"]), p))

rep = open(os.path.join(base, "2026-12-03-report.md")).read()
blocks = re.split(r"\n### ", rep)
ok = True
for b in blocks[1:]:
    title = b.split("\n")[0]
    m = re.search(r"- \*\*Link\*\*: (.+)", b)
    if not m:
        print("NO LINK LINE:", title); continue
    urls = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", m.group(1))
    mm = re.search(r"- \*\*Metriche\*\*: (.*)", b)
    mline = mm.group(1) if mm else ""
    for user, pid in urls:
        if pid not in posts:
            print("MISSING ID", pid, "in", title); ok = False; continue
        au = [u for u, p in posts[pid]]
        if user not in au:
            print("USER MISMATCH", pid, user, au); ok = False
    if urls and "non disponibili" not in mline:
        # check first cited id metrics present in the metric line
        pid = urls[0][1]
        p = posts[pid][0][1]
        pm = p.get("public_metrics") or {}
        for k, v in (("like_count", "like"), ("retweet_count", "retweet"), ("impression_count", "views")):
            if pm.get(k):
                num = "{:,}".format(pm[k]).replace(",", ".")
                if num not in mline:
                    print("METRIC MISS", title, k, num, "|", mline); ok = False
print("RESULT", "OK" if ok else "ERRORS")
last = rep.strip().split("\n")[-1]
print("LAST:", last)
print("COUNTS:", rep.count("\n### "), "items")
