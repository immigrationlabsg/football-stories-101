import json,subprocess,re,glob
R='/Users/spencersoo/Developer/football-stories-101/'
live=json.loads(subprocess.check_output(['git','show','origin/live-stats:live.json'],cwd=R))
print('live.json read_at',live['read_at'])
# follower history from reflog versions
hist=[l.split() for l in open(R+'drafts/review-2026-12-21/live-history.txt')]
def row(r):
    return r[0],{x.split('=')[0]:x.split('=')[1] for x in r[2:]}
H=[row(r) for r in hist]
targets=['2026-11-16','2026-11-23','2026-11-30','2026-12-07','2026-12-14','2026-12-21']
print('\n## YouTube / TikTok followers from live.json reflog versions (first read on/after 13:00 SGT = 05:00Z of date, else nearest)')
import datetime as dt
for t in targets:
    tt=dt.datetime.fromisoformat(t+'T05:00:00+00:00')
    best=min(H,key=lambda h:abs(dt.datetime.fromisoformat(h[0].replace('Z','+00:00'))-tt))
    print(t,'nearest read',best[0],best[1])
print('\n## snapshot followers (FB, IG, Threads) by file date')
for t in targets:
    f=R+f'data/metrics/{t}.json'
    try: d=json.load(open(f)); print(t,d['read_at'],'fb',d['facebook']['followers'],'ig',d['instagram']['followers'],'th',d['threads']['followers'])
    except Exception as e: print(t,'no file',e)
print('\n## TikTok / YouTube / IG / Threads / posts 056-063,089 in live.json')
for net in ['tiktok','youtube','instagram','threads']:
    for p in live['networks'][net]['posts']:
        if p.get('story') in (56,80,59,60,61,62,63,89): print(net,p['story'],p['at'],{k:p.get(k) for k in ['views','likes','shares','comments']})
print('\nany shares>0 in live.json:',[(n,p['story'],p['shares']) for n,v in live['networks'].items() for p in v['posts'] if p.get('shares')])
print('tiktok posts in live.json:',len(live['networks']['tiktok']['posts']),'; youtube:',len(live['networks']['youtube']['posts']))
