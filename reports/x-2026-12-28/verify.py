import json, glob, re, os

base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports"
rep = open(base + "/2026-12-28-report.md").read()

posts = {}
for f in glob.glob(base + "/x-2026-12-28/*.json"):
    d = json.load(open(f))
    users = {u["id"]: u["username"] for u in (d.get("includes") or {}).get("users") or []}
    for p in (d.get("data") or []):
        posts[p["id"]] = {
            "user": users.get(p.get("author_id")),
            "date": p.get("created_at"),
            "m": p.get("public_metrics") or {},
            "file": os.path.basename(f),
        }

blocks = rep.split("### ")[1:]
for b in blocks:
    title = b.split("\n")[0][:100]
    links = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", b)
    print("==", title)
    for user, pid in links:
        info = posts.get(pid)
        if not info:
            print("  MISSING", pid, user); continue
        ok = "OK " if info["user"] == user else "HANDLE-MISMATCH"
        m = info["m"]
        print("  %s %s @%s %s | likes %s rt %s rep %s imp %s | %s" % (ok, pid, info["user"], info["date"], m.get("like_count"), m.get("retweet_count"), m.get("reply_count"), m.get("impression_count"), info["file"]))
    for line in b.split("\n"):
        if line.startswith("- **Metriche**") or line.startswith("- **Data**") or line.startswith("- **Fonte**") or line.startswith("- **Account**"):
            print("   ", line[:200])
