import json, glob, os, sys

day = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-29"
files = ["kw-hermes.json", "kw-venice.json", "kw-crypto.json",
         "core-HermesWatcher.json", "core-NousResearch.json", "core-Teknium.json",
         "core-venicestats.json", "core-AskVenice.json", "core-JonShapeShift.json",
         "core-CoinDesk.json", "core-BitcoinMagazine.json", "core-VitalikButerin.json",
         "core-roasbeef.json"]

out = []
for f in files:
    p = os.path.join(day, f)
    raw = open(p, encoding="utf-8").read()
    try:
        d = json.loads(raw)
    except Exception as e:
        out.append("=== %s PARSE-ERROR %s" % (f, e))
        continue
    posts = d.get("data") or []
    users = {u["id"]: u.get("username") for u in (d.get("includes", {}).get("users") or [])}
    meta = d.get("meta", {})
    out.append("\n===== %s  result_count=%s  posts=%d" % (f, meta.get("result_count"), len(posts)))
    for pw in posts:
        un = users.get(pw.get("author_id"), "?")
        txt = (pw.get("text") or "").replace("\n", " ")
        pm = pw.get("public_metrics") or {}
        urls = []
        for u in (pw.get("entities", {}).get("urls") or []):
            urls.append(u.get("expanded_url") or u.get("unwound_url") or "")
        out.append("--- id=%s @%s %s" % (pw.get("id"), un, pw.get("created_at")))
        out.append("TXT: %s" % txt)
        out.append("METRICS: like=%s rt=%s rep=%s q=%s views=%s" % (
            pm.get("like_count"), pm.get("retweet_count"), pm.get("reply_count"),
            pm.get("quote_count"), pm.get("impression_count")))
        if urls:
            out.append("URLS: " + " | ".join([u for u in urls if u]))
        if pw.get("article"):
            out.append("ARTICLE: %s" % pw["article"].get("title"))
        if pw.get("referenced_tweets"):
            out.append("REF: " + ",".join(["%s:%s" % (r.get("type"), r.get("id")) for r in pw["referenced_tweets"]]))

open(os.path.join(day, "digest.txt"), "w", encoding="utf-8").write("\n".join(out))
print("wrote digest", len("\n".join(out)))
