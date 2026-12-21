import json,statistics as st
def rank(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x)
    for k,i in enumerate(s): r[i]=k
    return r
for h in ["thefootballhistorian","footballnostalgia_92"]:
    rows=json.load(open(f"tt_{h}_rows.json"))
    sh=sorted([r["shares"] for r in rows],reverse=True); tot=sum(sh)
    a=rank([r["views"] for r in rows]); b=rank([r["shares"] for r in rows])
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    rho=sum((x-ma)*(y-mb) for x,y in zip(a,b))/ (sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
    rates=[r["shares"]/max(1,r["views"]) for r in rows]
    print(h,"n",n,"top3 share of shares %.0f%%"%(100*sum(sh[:3])/tot),"top5 %.0f%%"%(100*sum(sh[:5])/tot),"spearman views~shares %.2f"%rho,"median rate %.3f%%"%(100*st.median(rates)),"max rate %.2f%%"%(100*max(rates)))
    big=[r for r in rows if r["views"]>=10000]; print("  posts >=10k views:",len(big),"median shares",st.median(r["shares"] for r in big),"| <10k:",len(rows)-len(big),"median shares",st.median(r["shares"] for r in rows if r["views"]<10000))
    print("  views per share at >=10k median: %.0f"%st.median(r['views']/max(1,r['shares']) for r in big))
