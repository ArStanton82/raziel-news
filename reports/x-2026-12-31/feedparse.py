import re, html, sys

t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
items = re.findall(r"<item>(.*?)</item>", t, re.S)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 30
for it in items[:n]:
    ti = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", it, re.S)
    li = re.search(r"<link>(.*?)</link>", it, re.S)
    pd = re.search(r"<pubDate>(.*?)</pubDate>", it, re.S)
    print((pd.group(1) if pd else "?"), "|", html.unescape(ti.group(1).strip()) if ti else "?", "|", (li.group(1).strip() if li else "?"))
