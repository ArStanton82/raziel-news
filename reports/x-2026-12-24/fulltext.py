import json, glob

ids = ["2135839714569867529","2135862866830066040","2135918402263040046","2135978791902339269",
       "2135922007615434947","2135852845815738806","2135831559479460039","2135907519549554882",
       "2135920194526515375","2135852212505248011","2135786020561899526","2135978001825452370",
       "2135761095923048610","2135839716859682820","2135978804825006535","2136000000000000000"]
seen = {}
for f in sorted(glob.glob("*.json")):
    d = json.load(open(f))
    for p in d.get("data", []) or []:
        if p.get("id") in ids and p["id"] not in seen:
            seen[p["id"]] = p
for i in ids:
    p = seen.get(i)
    if not p:
        print(f"-- {i} NON TROVATO")
        continue
    print("==", i, p.get("created_at"))
    print(p.get("text"))
    print("METRICS", p.get("public_metrics"))
