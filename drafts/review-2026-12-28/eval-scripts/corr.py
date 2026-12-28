import json,statistics as st
# Run from the repo root: python3 drafts/review-2026-12-28/eval-scripts/corr.py (inputs copied from /tmp/evalrev4 on 28 Dec).
d=json.load(open('data/eval-log.json'))
new=json.load(open('drafts/review-2026-12-28/eval-scripts/out.json'))
score={70:13,71:12,72:13,73:12,74:13,75:12,76:13,79:14,52:14,77:14,54:14,78:14,56:14,80:13,59:14,60:13,61:13,62:14,63:13,89:12,90:14,91:13,92:13,93:12}
indep={70,71,72,73,74,75,76}
M={}
for r in d:
    o=r.get('outcome')
    if not isinstance(o,dict): continue
    try: n=int(r['story'][:3])
    except: continue
    if n not in score or n in M: continue
    g=lambda k:o.get(k) if isinstance(o.get(k),dict) else {}
    ig,fb,th,tt,yt=g('instagram'),g('facebook'),g('threads'),g('tiktok'),g('youtube')
    sh=(ig.get('shares') or 0)+(fb.get('shares') or 0)+(th.get('reposts') or 0)+(th.get('shares') or 0)+(tt.get('shares') or 0)+(yt.get('shares') or 0)
    M[n]=dict(sh=sh,reach=ig.get('reach'),skip=ig.get('skip_rate_pct'),watch=ig.get('avg_watch_s'),tt=tt.get('views'),yt=yt.get('views'))
for k,o in new.items():
    n=int(k)
    if n not in score: continue
    ig=o.get('instagram',{});fb=o.get('facebook',{});th=o.get('threads',{});tt=o['tiktok_48h'] or {};yt=o['youtube_48h'] or {}
    M[n]=dict(sh=o['all_shares'],reach=ig.get('reach'),skip=ig.get('skip_rate_pct'),watch=ig.get('avg_watch_s'),tt=tt.get('views'),yt=yt.get('views'))
def rank(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x); i=0
    while i<len(x):
        j=i
        while j+1<len(x) and x[s[j+1]]==x[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2+1
        i=j+1
    return r
def sp(a,b):
    ra,rb=rank(a),rank(b); ma,mb=st.mean(ra),st.mean(rb)
    num=sum((x-ma)*(y-mb) for x,y in zip(ra,rb)); den=(sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))**.5
    return num/den if den else float('nan')
excl={'skip':{61,89,90},'watch':{61,89,90},'yt':{56,59,71}}
print('n stories',len(M),sorted(M))
for m in ['sh','reach','skip','watch','tt','yt']:
    ks=[n for n in M if M[n][m] is not None and n not in excl.get(m,set())]
    a=[score[n] for n in ks]; b=[M[n][m] for n in ks]
    hi=[M[n][m] for n in ks if score[n]==14]; lo=[M[n][m] for n in ks if score[n]<14]
    print(m,'n',len(ks),'rho %.2f'%sp(a,b),'median 14s',st.median(hi),'(n%d)'%len(hi),'vs <=13',st.median(lo),'(n%d)'%len(lo))
# within self-scored only (excl independent)
print('--- self-scored only (079 onward)')
for m in ['sh','reach','skip','watch','tt','yt']:
    ks=[n for n in M if n not in indep and M[n][m] is not None and n not in excl.get(m,set())]
    print(m,len(ks),'%.2f'%sp([score[n] for n in ks],[M[n][m] for n in ks]))
for n in sorted(M): print(n,score[n],M[n])
