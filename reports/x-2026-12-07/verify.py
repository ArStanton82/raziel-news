import json, glob, re, os

# build id -> (username, metrics) index from all raw JSON
index = {}
for f in glob.glob("reports/x-2026-12-07/*.json"):
    if "gh-" in os.path.basename(f):
        continue
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception:
        continue
    if not isinstance(d, dict):
        continue
    users = {u["id"]: u["username"] for u in (d.get("includes") or {}).get("users", [])}
    for t in d.get("data") or []:
        if "id" in t:
            index[t["id"]] = (users.get(t.get("author_id"), "?"), t.get("public_metrics") or {})

report = open("reports/2026-12-07-report.md", encoding="utf-8").read()
blocks = report.split("### ")
problems = []
checked = 0
for b in blocks[1:]:
    title = b.split("\n")[0]
    m = re.search(r"\*\*Link\*\*: (.+)", b)
    if not m:
        problems.append("NO LINK LINE: " + title)
        continue
    links = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", m.group(1))
    for user, tid in links:
        checked += 1
        if tid not in index:
            problems.append(f"MISSING ID {tid} in {title}")
        else:
            realuser, _ = index[tid]
            if realuser.lower() != user.lower():
                problems.append(f"USER MISMATCH {tid}: report {user} vs json {realuser}")
    # metric line cross-check: find numbers like 1.732 like etc is manual; just print title+metrics
    mm = re.search(r"\*\*Metriche\*\*: (.+)", b)
    if mm and links:
        print("METRICS", title[:60], "->", mm.group(1)[:120])

print("x links checked:", checked)
print("problems:", problems if problems else "none")
# tail check
tail = report.strip().splitlines()[-3:]
print("TAIL:")
for l in tail:
    print(" ", l)
