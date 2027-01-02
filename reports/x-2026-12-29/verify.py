import json, glob, os, re

base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news"
rep = os.path.join(base, "reports/2026-12-29-report.md")
txt = open(rep, encoding="utf-8").read()

# build id -> (username, metrics dict, created) from all raw jsons
posts = {}
for p in glob.glob(os.path.join(base, "reports/x-2026-12-29/*.json")):
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception:
        continue
    if not isinstance(d, dict) or "data" not in d:
        continue
    users = {u["id"]: u.get("username") for u in (d.get("includes", {}).get("users") or [])}
    for pw in (d.get("data") or []):
        pm = pw.get("public_metrics") or {}
        posts[pw["id"]] = (users.get(pw.get("author_id")), pm, pw.get("created_at"))

print("ids in json:", len(posts))

blocks = re.split(r"\n### ", txt)[1:]
print("items:", len(blocks))
errs = []
for b in blocks:
    title = b.split("\n")[0][:70]
    links = re.search(r"- \*\*Link\*\*: (.*)", b)
    met = re.search(r"- \*\*Metriche\*\*: (.*)", b)
    if not links:
        errs.append("NO LINK: " + title); continue
    xs = re.findall(r"https://x\.com/([A-Za-z0-9_]+)/status/(\d+)", links.group(1))
    for h, i in xs:
        if i not in posts:
            errs.append("ID NOT IN JSON: %s %s (%s)" % (h, i, title))
        else:
            un = posts[i][0]
            if un != h:
                errs.append("USERNAME MISMATCH: %s vs %s (%s)" % (h, un, title))
    print("ok" if xs else "-- web", "|", title, "|", (met.group(1)[:60] if met else "NOMETRICHE"))
print("\nERRORS:", len(errs))
for e in errs:
    print("  ", e)
print("\nlast 3 lines:")
print("\n".join(txt.rstrip().split("\n")[-3:]))
print("\nsha-char check:", "soft hyphen present" if "\u00ad" in txt else "clean")
