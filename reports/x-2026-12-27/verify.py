import json, glob, os, re

rep = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/2026-12-27-report.md"
d = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-27"

# index all posts from xurl JSONs
idx = {}
for f in sorted(glob.glob(os.path.join(d, "*.json"))):
    with open(f) as fh:
        j = json.load(fh)
    if not isinstance(j, dict):
        continue
    users = {u["id"]: u["username"] for u in ((j.get("includes") or {}).get("users") or [])}
    for p in (j.get("data") or []):
        pm = p.get("public_metrics") or {}
        idx[p["id"]] = {
            "user": users.get(p.get("author_id")),
            "created": p.get("created_at"),
            "like": pm.get("like_count"), "rt": pm.get("retweet_count"),
            "reply": pm.get("reply_count"), "bm": pm.get("bookmark_count"),
            "imp": pm.get("impression_count"), "file": os.path.basename(f),
        }

txt = open(rep).read()
blocks = txt.split("### ")[1:]
ok = True
for b in blocks:
    title = b.split("\n")[0][:60]
    links = re.search(r"^- \*\*Link\*\*: (.+)$", b, re.M)
    if not links:
        print("NO LINK:", title); ok = False; continue
    ids = re.findall(r"x\.com/([A-Za-z0-9_]+)/status/(\d+)", links.group(1))
    met = re.search(r"^- \*\*Metriche\*\*: (.+)$", b, re.M)
    for user, sid in ids:
        if sid not in idx:
            print("ID NOT IN JSON:", sid, title); ok = False; continue
        e = idx[sid]
        status = "ok" if e["user"] == user else "USER MISMATCH %s" % e["user"]
        print("X", sid, user, status, "|", e["created"], "| like", e["like"], "rt", e["rt"], "reply", e["reply"], "bm", e["bm"], "imp", e["imp"])
    if ids and met:
        print("   METRICHE:", met.group(1))
        # collect the numbers from the metrics line
        nums = [int(x.replace(".", "")) for x in re.findall(r"views ([\d.]+)", met.group(1))]
        likes = [int(x) for x in re.findall(r"like (\d+)", met.group(1))]
        replies = [int(x) for x in re.findall(r"reply (\d+)", met.group(1))]
        bms = [int(x) for x in re.findall(r"bookmark (\d+)", met.group(1))]
        js = [idx[s]["imp"] for _, s in ids]
        jl = [idx[s]["like"] for _, s in ids]
        jr = [idx[s]["reply"] for _, s in ids]
        jb = [idx[s]["bm"] for _, s in ids]
        for i, n in enumerate(nums):
            if n != js[i]:
                print("   VIEWS MISMATCH", n, js[i]); ok = False
        for i, n in enumerate(likes):
            if n != jl[i]:
                print("   LIKE MISMATCH", n, jl[i]); ok = False
        for i, n in enumerate(replies):
            if n != jr[i]:
                print("   REPLY MISMATCH", n, jr[i]); ok = False
        for i, n in enumerate(bms):
            if n != jb[i]:
                print("   BM MISMATCH", n, jb[i]); ok = False

print("\nLAST 3 LINES:")
print("\n".join(txt.strip().split("\n")[-3:]))
print("\nRESULT:", "OK" if ok else "PROBLEMS")
print("chars:", len(txt))
