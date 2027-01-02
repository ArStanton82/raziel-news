import re, sys, html

def text_of(path, limit=6000):
    raw = open(path, encoding="utf-8", errors="ignore").read()
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    txt = re.sub(r"(?s)<[^>]+>", "\n", raw)
    txt = html.unescape(txt)
    lines = [re.sub(r"\s+", " ", l).strip() for l in txt.split("\n")]
    lines = [l for l in lines if len(l) > 40]
    out = []
    seen = set()
    for l in lines:
        if l in seen:
            continue
        seen.add(l)
        out.append(l)
    return "\n".join(out)[:limit]

for p in sys.argv[1:]:
    print("=" * 100)
    print("FILE:", p)
    print(text_of(p))
