import sys,json,subprocess,statistics as st,datetime as dt
sys.path.insert(0,'/Users/spencersoo/Developer/football-stories-101/drafts/review-2026-12-28')
from analyse import *
wk=[89,90,91,92,93,94,95]; prev=[56,80,59,60,61,62,63]; base=list(range(20,29))
print('Snapshots',len(snaps),'latest',snaps[-1][0],snaps[-1][2]['read_at'])
print('\n## read times, 20-27 Dec')
for d,r,x in snaps:
    if d>='2026-12-20': print(d,x['read_at'])
print('\n## Per post (first snapshot >=48h)')
def post_rows(stories):
    for s in stories:
        for net in ['instagram','facebook','threads']:
            for p in [p for p in posts.values() if p['story']==s and p['net']==net]:
                o=score(p); last=p['obs'][-1]; posted=dt.datetime.utcfromtimestamp(p['ts']).strftime('%d %b %H:%MZ')
                if o:
                    age=(o['read']-p['ts'])/3600; tag=f"SCORED {o['date']} age {age:.1f}h"
                else:
                    o=last; tag=f"TOO YOUNG ({(snaps[-1][1]-p['ts'])/3600:.1f}h at latest snap {last['date']}); latest read"
                rr=lambda a,b: None if not b else round(a/b*1000,2)
                lr=rr(o['likes'] or 0,o['den']) if net=='instagram' else None
                print(f"- {s:03d} {net} posted {posted}; {tag}: likes {o['likes']} shares {o['shares']} saves {o['saves']} reach/plays/views den {o['den']} (views {o['views']}) skip {o['skip']} watch_s {None if o['watch'] is None else round(o['watch'],1)} | shares/1000 {rr(o['shares'],o['den']) if o['shares'] is not None else None} likes/1000 {lr}")
print('### this week'); post_rows(wk); print('### last week'); post_rows(prev)
def S(l): return l
table('Weeks vs baseline',{'this wk 21-27 Dec scored':wk,'wk before 14-20 Dec scored':prev,'baseline 020-028 (latest <18 Nov)':(base,'latest')})
table('By format',{
 'this wk regular (090,091,092,093,094? scored only)':[90,91,92,93,94],
 'this wk 089 (cd5 Shearer)':[89],
 'cd 1-4 (060-063)':[60,61,62,63],
 'cd 5-10 (089-094)':[89,90,91,92,93,94],
 'prev wk non-countdown (056,080,059)':[56,80,59],
 'baseline regular':([20,21,23,24,27,28],'latest'),'baseline on-this-day':([22,25],'latest'),'baseline quiz':([26],'latest')})
table('Test 4 counted vs compare',{'counted 060-063,089-094':[60,61,62,63,89,90,91,92,93,94],'compare 075,076,079,052,077,054,078,056,080,059':[75,76,79,52,77,54,78,56,80,59]})
print('\n## outliers (likes summed over 3 networks, scored)')
for lbl,ss in [('this week',wk),('last week',prev),('test4',[60,61,62,63,89,90,91,92,93,94])]:
    a=agg(ss); u=a['unit']
    if u: m=st.median(u.values()); print(lbl,u,'median',m,'3x',3*m,'>3x:',[s for s,v in u.items() if v>3*m and m>0])
print('\n## shares on any network (latest read, all obs)')
for p in posts.values():
    mx=max([o['shares'] or 0 for o in p['obs']] or [0])
    if mx>0 and p['obs'][-1]['date']>='2026-12-14': print(p['net'],p['story'],p['id'],'max shares',mx,'latest',p['obs'][-1]['shares'])
print('\n## format check: stories 0-95 with formats from frontmatter')
