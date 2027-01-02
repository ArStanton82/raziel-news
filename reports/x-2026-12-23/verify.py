import json, glob, re, os

BASE = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-23"
REPORT = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-23-report.md"

posts = {}
for f in glob.glob(os.path.join(BASE, "*.json")):
    with open(f) as fh:
        raw = fh.read()
    if len(raw) < 60:
        continue
    try:
        d = json.loads(raw)
    except Exception:
        continue
    users = {u["id"]: u.get("username") for u in d.get("includes", {}).get("users", [])}
    for t in d.get("data", []):
        pm = t.get("public_metrics") or {}
        posts.setdefault(t["id"], []).append({
            "file": os.path.basename(f),
            "user": users.get(t.get("author_id")),
            "created_at": t.get("created_at"),
            "like": pm.get("like_count"), "rt": pm.get("retweet_count"),
            "reply": pm.get("reply_count"), "views": pm.get("impression_count"),
        })

txt = open(REPORT).read()
lines = txt.splitlines()
print("lines:", len(lines))
print("last line:", lines[-1])
print("second last:", lines[-2][:120])

# section counting
sec = None
counts = {"Hermes AI": 0, "Venice.ai / VVV / DIEM": 0, "Bitcoin & Crypto": 0}
for ln in lines:
    if ln.startswith("## "):
        sec = ln[3:].strip()
    if re.match(r"^### \d+\.", ln) and sec in counts:
        counts[sec] += 1
print("item counts:", counts)

# x links verification: find blocks
blocks = re.split(r"\n### ", txt)[1:]
problems = []
for b in blocks:
    title = b.splitlines()[0][:90]
    m = re.search(r"^- \*\*Link\*\*: (.*)$", b, re.M)
    if not m:
        problems.append(("no-link", title))
        continue
    links = m.group(1)
    is_web = "- **Fonte**:" in b and "- **Account**:" not in b
    xlinks = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", links)
    if is_web:
        continue
    if not xlinks:
        problems.append(("web-no-x", title))
        continue
    # metrics line
    mm = re.search(r"^- \*\*Metriche\*\*: (.*)$", b, re.M)
    dline = re.search(r"^- \*\*Data\*\*: (\d{4}-\d{2}-\d{2})$", b, re.M)
    for i, (u, sid) in enumerate(xlinks):
        if sid not in posts:
            problems.append(("id-not-in-json", sid, title))
            continue
        snaps = posts[sid]
        users_ok = any(s["user"] == u for s in snaps)
        if not users_ok:
            problems.append(("user-mismatch", u, [s["user"] for s in snaps]))
        if i == 0:
            print("OK", u, sid, snaps[0]["created_at"], "|", title)
            print("   json:", {k: snaps[0][k] for k in ("like","rt","reply","views")})
            print("   rep :", mm.group(1) if mm else None, "| data", dline.group(1) if dline else None)

print("PROBLEMS:", problems)
