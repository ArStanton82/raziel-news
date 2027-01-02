import re, html

data = open('defiant.xml', encoding='utf-8', errors='ignore').read()
items = re.findall(r'<item>(.*?)</item>', data, re.S)
for it in items:
    t = re.search(r'<title>(.*?)</title>', it, re.S)
    l = re.search(r'<link>(.*?)</link>', it, re.S)
    d = re.search(r'<pubDate>(.*?)</pubDate>', it, re.S)
    title = html.unescape(t.group(1)).strip() if t else ''
    if any(k in title.lower() for k in ['relay', 'bitcoin falls', 'etf', 'iran', 'difficulty', 'mining']):
        print(d.group(1).strip() if d else '', '|', title, '|', l.group(1).strip() if l else '')
