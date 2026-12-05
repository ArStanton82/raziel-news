import json, glob, os
d = os.path.dirname(os.path.abspath(__file__))
want = {
 "2128179638694232151","2128255521128157379","2128162985181098408","2128207962049319261",
 "2128205682172391917","2128148625658421536","2128345107908657286","2128353569736921236",
 "2128353582474990011","2127918626762047501","2128249686699958279","2128373538625302596",
 "2128361365375234127"
}
seen = {}
for f in glob.glob(os.path.join(d, "*.json")):
    try:
        data = json.load(open(f))
    except Exception:
        continue
    users = {u["id"]: u["username"] for u in (data.get("includes", {}).get("users") or [])}
    for p in (data.get("data") or []):
        if p["id"] in want:
            seen.setdefault(p["id"], []).append((os.path.basename(f), users.get(p["author_id"]), p))
for pid in want:
    for src, u, p in seen.get(pid, [("NOT FOUND", "?", {})]):
        m = p.get("public_metrics") or {}
        print("%s | @%s | %s | L%s RT%s I%s | %s" % (pid, u, p.get("created_at"), m.get("like_count"), m.get("retweet_count"), m.get("impression_count"), src))
        if u == "?":
            continue
    if seen.get(pid):
        print("   TEXT: " + (seen[pid][0][2].get("text") or "").replace("\n", " "))
    print()
