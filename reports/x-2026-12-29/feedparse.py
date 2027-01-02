import re, html

p = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-29/defiant-feed.xml"
raw = open(p, encoding="utf-8", errors="replace").read()
items = re.findall(r"<item>(.*?)</item>", raw, flags=re.S)
print("items:", len(items))
keys = ["Venice", "Putin", "Cashtab", "Cuba Strike", "Cyberattack"]
for it in items:
    t = re.search(r"<title>(.*?)</title>", it, flags=re.S)
    l = re.search(r"<link>(.*?)</link>", it, flags=re.S)
    d = re.search(r"<pubDate>(.*?)</pubDate>", it, flags=re.S)
    desc = re.search(r"<description>(.*?)</description>", it, flags=re.S)
    title = html.unescape(t.group(1)) if t else ""
    if any(k.lower() in title.lower() for k in keys):
        print("---", title)
        print("PUB:", d.group(1) if d else "")
        print("LINK:", l.group(1).strip() if l else "")
        ds = html.unescape(desc.group(1)) if desc else ""
        ds = re.sub(r"<[^>]+>", " ", ds)
        print("DESC:", " ".join(ds.split())[:600])
