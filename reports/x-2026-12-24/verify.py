import json, glob, re

XDIR = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-24/"
posts = {}
for f in glob.glob(XDIR + "*.json"):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    us = {u["id"]: u["username"] for u in (d.get("includes", {}) or {}).get("users", [])}
    for p in d.get("data", []) or []:
        pid = p["id"]
        posts.setdefault(pid, {"user": us.get(p.get("author_id"), "?"), "created": p.get("created_at"), "m": p.get("public_metrics", {})})

def fmt(n):
    s = f"{n:,}".replace(",", ".")
    return s

txt = open("/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-24-report.md").read()
blocks = re.split(r"\n### ", txt)[1:]
print("blocchi:", len(blocks))
errs = 0
for b in blocks:
    title = b.split("\n")[0][:70]
    mdate = re.search(r"- \*\*Data\*\*: (\d{4}-\d{2}-\d{2})", b)
    date = mdate.group(1) if mdate else "?"
    linkline = ""
    for line in b.split("\n"):
        if line.startswith("- **Link**:"):
            linkline = line
    ids = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", linkline)
    for user, pid in ids:
        p = posts.get(pid)
        if not p:
            print("ERRORE id non nei JSON:", pid, "|", title); errs += 1; continue
        if p["user"].lower() != user.lower():
            print("ERRORE username:", user, "vs", p["user"], pid); errs += 1
        if not p["created"].startswith(date):
            print("ERRORE data:", date, "vs", p["created"], pid, "|", title); errs += 1
        m = p["m"]
        for key, lab in (("like_count", "like"), ("retweet_count", "retweet"), ("reply_count", "reply"), ("impression_count", "views")):
            v = m.get(key)
            if v:
                tok = f"{lab} {fmt(v)}"
                if tok not in b:
                    print("METRICA ASSENTE/DIVERSA:", tok, "per", pid, "|", title); errs += 1
print("errori:", errs)
# conteggi
secs = re.findall(r"## (Hermes AI|Venice\.ai / VVV / DIEM|Bitcoin & Crypto)", txt)
cur = None
cnt = {}
for line in txt.split("\n"):
    if line.startswith("## "):
        cur = line[3:].strip(); cnt[cur] = 0
    elif line.startswith("### ") and cur:
        cnt[cur] += 1
print("conteggi sezioni:", cnt)
print("ultime righe:")
print("\n".join(txt.strip().split("\n")[-3:]))
