import json,sys,statistics as st
f=sys.argv[1]
rows=[json.loads(l) for l in open(f) if l.startswith("{")]
ok=[r for r in rows if r.get("view_count") is not None]
print(f, len(rows), len(ok), "subs", ok[0].get("channel_follower_count") if ok else None)
v=[r["view_count"] for r in ok]
print("median",st.median(v),"best",max(v),"worst",min(v),"dates",min(r["upload_date"] for r in ok),max(r["upload_date"] for r in ok),"dur med",st.median(r["duration"] for r in ok if r["duration"]))
for r in sorted(ok,key=lambda r:-r["view_count"])[:int(sys.argv[2]) if len(sys.argv)>2 else 5]:
    print(r["view_count"],r["like_count"],r["comment_count"],r["duration"],r["upload_date"],r["title"][:80])
