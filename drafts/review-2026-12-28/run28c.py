import sys,json,subprocess,statistics as st,datetime as dt
sys.path.insert(0,'/Users/spencersoo/Developer/football-stories-101/drafts/review-2026-12-28')
from analyse import *
print('## flags')
for name,ss in [('this week scored',[89,90,91,92,93]),('last week',[56,80,59,60,61,62,63])]:
    for net in ['instagram','facebook']:
        v=[(p['story'],score(p)['den']) for p in posts.values() if p['net']==net and p['story'] in ss and score(p)]
        m=st.median([x[1] for x in v]); print(name,net,'den',v,'median',m,'>3x:',[x for x in v if x[1]>3*m])
v=[(p['story'],round(score(p)['watch'],1),score(p)['skip']) for p in posts.values() if p['net']=='instagram' and p['story'] in (89,90,91,92,93) and score(p)]
print('IG watch/skip 089-093',v); w=[x[1] for x in v if x[0] not in (89,90)]; print('IG watch mean excl 089,090:',round(st.mean(w),2),'skip mean excl',round(st.mean([x[2] for x in v if x[0] not in (89,90)]),2))
w=[x[1] for x in v]; print('IG watch median all 5:',st.median(w))
# IG views vs reach
for p in posts.values():
    if p['net']=='instagram' and p['story'] in (61,): print('061 IG obs',[(o['date'],o['views'],o['skip'],o['watch']) for o in p['obs']][:6])
print('\n## followers: snapshots (FB,IG,Threads) at weekly marks, Singapore-day files')
for t in ['2026-11-16','2026-11-23','2026-11-30','2026-12-07','2026-12-14','2026-12-21','2026-12-27']:
    f=R+f'data/metrics/{t}.json'
    try: d=json.load(open(f)); print(t,d['read_at'],'FB',d['facebook']['followers'],'IG',d['instagram']['followers'],'Threads',d['threads']['followers'])
    except Exception as e: print(t,'no file (gap)')
print('\n## followers, all days 12-14..12-27')
for date,rat,d in snaps:
    if date>='2026-12-14': print(date,'FB',d['facebook']['followers'],'IG',d['instagram']['followers'],'Th',d['threads']['followers'])
print('\n## YouTube/TikTok followers from live.json reflog (nearest read to 05:00Z of date)')
H=[]
for l in open('live-history.txt'):
    r=l.split(); H.append((r[0],{x.split('=')[0]:x.split('=')[1] for x in r[2:]}))
for t in ['2026-11-16','2026-11-23','2026-11-30','2026-12-07','2026-12-14','2026-12-21','2026-12-28']:
    tt=dt.datetime.fromisoformat(t+'T05:00:00+00:00')
    b=min(H,key=lambda h:abs(dt.datetime.fromisoformat(h[0].replace('Z','+00:00'))-tt)); print(t,b)
print('earliest/latest reflog entries',H[0][0],H[-1][0],len(H))
