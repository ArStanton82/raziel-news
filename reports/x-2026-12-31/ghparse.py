import json, sys

for f in sys.argv[1:]:
    try:
        j = json.load(open(f))
    except Exception as e:
        print(f, "ERRORE", e); continue
    print("==", f)
    for k in ["full_name", "description", "created_at", "pushed_at", "stargazers_count", "html_url", "title", "state", "merged_at", "tag_name", "published_at", "body"]:
        if k in j:
            v = j[k]
            if k == "body" and v:
                v = v[:1200].replace("\n", " ")
            print("  %s: %s" % (k, v))
