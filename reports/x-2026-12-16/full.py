import json
base = "/root/.hermes/profiles/raziel-news/workspace/raziel-news/reports/x-2026-12-16/"
want = {"2133020652739449276", "2133023678766129623", "2133044080540270635", "2133079743381815653", "2133044180519899608", "2132986996058685849", "2132955106668675527", "2132859507789156560", "2132827530247745778", "2132939600171814996", "2133037965542928531"}
for fn in ["kw-hermes.json", "kw-venice.json", "kw-crypto.json", "core-HermesWatcher.json", "core-Teknium.json", "core-BitcoinMagazine.json", "core-CoinDesk.json"]:
    j = json.load(open(base + fn))
    for p in j.get("data", []):
        if p["id"] in want:
            print("###", p["id"], p["created_at"])
            print(p.get("text", ""))
            print()
