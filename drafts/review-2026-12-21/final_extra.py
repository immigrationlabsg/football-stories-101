import sys,json,statistics as st
sys.path.insert(0,'/Users/spencersoo/Developer/football-stories-101/drafts/review-2026-12-21')
from analyse import *
print('## followers by snapshot (file date, read_at)')
for t in ['2026-11-16','2026-11-23','2026-11-29','2026-12-06','2026-12-14','2026-12-20']:
    d=json.load(open(R+f'data/metrics/{t}.json')); print(t,d['read_at'],'FB',d['facebook']['followers'],'IG',d['instagram']['followers'],'Threads',d['threads']['followers'])
print('\n## outliers: story likes 3 networks summed, scored posts of this week')
a=agg([56,80,59,60,61]); u=a['unit']; m=st.median(u.values()); print(u,'median',m,'3x',3*m,[s for s,v in u.items() if v>3*m])
for net in ['instagram','facebook','threads']:
    v=[(p['story'],score(p)['likes']) for p in posts.values() if p['net']==net and p['story'] in (56,80,59,60,61) and score(p)]
    mm=st.median([x[1] for x in v]); print(net,v,'median',mm,'>3x:',[x for x in v if x[1]>3*mm] if mm>0 else 'median 0 -> any like is above 3x; likes>0: %s'%[x for x in v if x[1]>0])
live=json.loads(subprocess.check_output(['git','show','origin/live-stats:live.json'],cwd=R))
tl=[p['likes'] for p in live['networks']['tiktok']['posts'] if p.get('story') in (56,80,59,60,61,62,63)]
print('tiktok likes 056-063',tl,'median',st.median(tl),'3x',3*st.median(tl))
tv=[p['views'] for p in live['networks']['tiktok']['posts'] if p.get('story') in (56,80,59,60,61,62,63)]; print('tiktok views',tv,'median',st.median(tv))
print('shares this week 14-20 Dec scored posts (IG/FB/Threads):',sum(o['shares'] or 0 for p in posts.values() if p['story'] in (56,80,59,60,61) for o in [score(p)] if o))
print('shares incl young posts latest read:',[(p['net'],p['story'],p['obs'][-1]['shares']) for p in posts.values() if p['story'] in (56,80,59,60,61,62,63,89) and p['obs'][-1]['shares']])
# IG 061 oddity: this week excluding 061
for lbl,s in [('this week excl 061',[56,80,59,60]),('countdown 060 only',[60])]:
    x=agg(s)['instagram']; print(lbl,'IG skip',x['skip'],'watch',x['watch'],'likes mean',x['likes_mean'])
