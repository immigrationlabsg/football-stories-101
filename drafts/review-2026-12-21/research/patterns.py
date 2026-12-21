import json,re,statistics as st
# TikTok share-rate by simple title/caption features (rule-based, my marking)
for h in ["thefootballhistorian","footballnostalgia_92"]:
    rows=json.load(open(f"tt_{h}_rows.json"))
    def feat(r,name,rx):
        a=[r2 for r2 in rows if re.search(rx,r2["desc"],re.I)]; b=[r2 for r2 in rows if r2 not in a]
        f=lambda L:(len(L),st.median([x["views"] for x in L]) if L else None,round(100*st.median([x["shares"]/max(1,x["views"]) for x in L]),3) if L else None)
        print(h,name,"n,medViews,medShareRate% with:",f(a),"without:",f(b))
    feat(rows,"funny/gaffe words",r"funn|slip|accident|embarrass|rant|prank|😂|😭|aged awkwardly|destroy")
    feat(rows,"question mark",r"\?")
    feat(rows,"exclusive/asked-interview",r"EXCLUSIVE|I asked")
    feat(rows,"quote marks","[“\"‘]")
    feat(rows,"numbered/list",r"\b(top|best|biggest|last \d|part \d)\b")
# YouTube Old Football Ground numbered titles
rows=[json.loads(l) for l in open("meta_UCHT1zdMpM3B9KaDwff_v_pQ_videos.txt.jsonl") if l.startswith("{")]
num=[r for r in rows if re.match(r"\d+ ",r["title"])]; oth=[r for r in rows if r not in num]
print("OFG numbered-start n",len(num),"median",st.median(r["view_count"] for r in num),"others n",len(oth),"median",st.median(r["view_count"] for r in oth))
rows=[json.loads(l) for l in open("meta_UCfXyU_CYwj9hRcwhBeKG9OA_shorts.txt.jsonl") if l.startswith("{")]
fb=[r for r in rows if re.search(r"footbal|cantona|totti|bilardo|pel|salah|vlaar|kane|vertonghen|strikers|premier|perryman|world cup|adu|england|vlaar|man of the match|match of the day|matchday",r["title"],re.I) and not re.search(r"cric|test match|rugby|golf|tennis|stokes",r["title"],re.I)]
oth=[r for r in rows if r not in fb]
print("SIH football-ish n",len(fb),"median",st.median(r["view_count"] for r in fb),"| other",len(oth),st.median(r["view_count"] for r in oth))
