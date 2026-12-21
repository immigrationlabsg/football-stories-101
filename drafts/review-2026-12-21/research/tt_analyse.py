# usage: tt_analyse.py tt_<handle>.json  (yt-dlp flat TikTok profile list: view/like/repost/comment counts, public logged-out)
import json,sys,statistics as st,datetime,re
d=json.load(open(sys.argv[1])); e=d["entries"]
rows=[]
for x in e:
    t=datetime.datetime.utcfromtimestamp(x["timestamp"]).strftime("%Y-%m-%d") if x.get("timestamp") else None
    rows.append(dict(date=t,views=x.get("view_count"),likes=x.get("like_count"),shares=x.get("repost_count"),comments=x.get("comment_count"),dur=x.get("duration"),desc=(x.get("description") or "").replace("\n"," ")))
rows=[r for r in rows if r["views"] is not None]
json.dump(rows,open(sys.argv[1].replace(".json","_rows.json"),"w"),indent=0)
v=[r["views"] for r in rows]; s=[r["shares"] for r in rows]
print(len(rows),min(r["date"] for r in rows),max(r["date"] for r in rows))
print("views median",st.median(v),"best",max(v),"worst",min(v),"| shares median",st.median(s),"max",max(s),"total",sum(s),"views total",sum(v),"share rate overall %.3f%%"%(100*sum(s)/sum(v)))
print("posts with 0 shares",sum(1 for x in s if x==0),"dur median",st.median(r["dur"] for r in rows if r["dur"]))
for r in sorted(rows,key=lambda r:-r["views"]):
    print(r["date"],r["views"],r["likes"],r["shares"],r["comments"],r["dur"],"%.2f%%"%(100*r["shares"]/max(1,r["views"])),r["desc"][:110])
