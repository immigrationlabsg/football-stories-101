import json,sys,statistics as st,re
for f in sys.argv[1:]:
    rows=[json.loads(l) for l in open(f) if l.startswith("{")]
    rows=[r for r in rows if r.get("view_count") is not None]
    for pat in ["christmas|xmas|boxing|festive"]:
        a=[r for r in rows if re.search(pat,r["title"],re.I)]; b=[r for r in rows if r not in a]
        print(f[:40],"festive n",len(a),"median",st.median([r["view_count"] for r in a]) if a else None,"| other n",len(b),"median",st.median([r["view_count"] for r in b]))
        for r in sorted(a,key=lambda r:r["upload_date"]): print("  ",r["upload_date"],r["view_count"],r["like_count"],r["comment_count"],r["title"][:70])
