import sys,json,subprocess,glob,re,datetime as dt
sys.path.insert(0,'/Users/spencersoo/Developer/football-stories-101/drafts/review-2026-12-28')
from analyse import *
print('## extras (story>=900) in snapshots, posted 21-27 Dec, and any post >=900 any time since 14 Dec')
for p in sorted(posts.values(),key=lambda p:p['ts']):
    if p['story'] and p['story']>=900 and p['ts']>=dt.datetime(2026,12,14,tzinfo=dt.timezone.utc).timestamp():
        o=p['obs'][-1]; print(p['net'],p['story'],dt.datetime.utcfromtimestamp(p['ts']).strftime('%d %b %H:%MZ'),'latest',o['date'],{k:o[k] for k in ['likes','shares','den','views']})
print('story None posts since 21 Dec:',[(p['net'],p['id'],dt.datetime.utcfromtimestamp(p['ts']).strftime('%d %b %H:%MZ')) for p in posts.values() if p['story'] is None and p['ts']>=dt.datetime(2026,12,21,tzinfo=dt.timezone.utc).timestamp()])
print('\n## shares: obs history of posts with any share, and whether the count changed on/after 21 Dec')
for p in posts.values():
    sh=[(o['date'],o['shares']) for o in p['obs'] if o['shares']]
    if sh: print(p['net'],p['story'],p['id'],'posted',dt.datetime.utcfromtimestamp(p['ts']).strftime('%d %b'),'first nonzero',sh[0],'last',sh[-1])
sent=json.load(open(R+'data/sent.json'))
print('\n## sent.json social entries with story>=900 in detail since 21 Dec:',[x for x in sent['social'] if x['at']>='2026-12-21' and re.search(r'9\d\d',str(x.get('detail')))])
print('\n## watch-time oddity: IG avg watch s for 089,090 and others (mean s) vs reel length')
for s in (89,90,91,92,93):
    for p in posts.values():
        if p['story']==s and p['net']=='instagram': print(s,[(o['date'],round(o['watch'],1) if o['watch'] else None,o['views'],o['reach']) for o in p['obs']])
live=json.loads(subprocess.check_output(['git','show','origin/live-stats:live.json'],cwd=R)); print('\nlive.json read_at',live['read_at'])
print('\n## TikTok / YouTube lifetime (NOT 48h scores)')
print('story | posted | age h at read | TT views/likes/shares/comments | YT views/likes/comments | YT title')
lr=dt.datetime.fromisoformat(live['read_at'].replace('Z','+00:00')).timestamp()
tt={p['story']:p for p in live['networks']['tiktok']['posts'] if p.get('story')}
yt={p['story']:p for p in live['networks']['youtube']['posts'] if p.get('story')}
for s in [56,80,59,60,61,62,63,89,90,91,92,93,94,95]:
    a=tt.get(s,{}); b=yt.get(s,{}); at=a.get('at') or b.get('at')
    age=(lr-dt.datetime.fromisoformat(at.replace('Z','+00:00')).timestamp())/3600 if at else None
    print(f"{s:03d} | {at} | {age and round(age,1)} | {a.get('views')}/{a.get('likes')}/{a.get('shares')}/{a.get('comments')} | {b.get('views')}/{b.get('likes')}/{b.get('comments')} | {b.get('title')}")
print('\nYouTube near-zeros (<=15 views) among posts since 30 Nov:')
for s,p in sorted(yt.items()):
    if p['at']>='2026-11-30' and p['views']<=15: print(s,p['at'][:10],p['views'],p['likes'],repr(p['title']))
print('all YT views since 14 Dec:',[(s,p['views']) for s,p in sorted(yt.items()) if p['at']>='2026-12-14'])
print('YT titles with "#shorts":',[(s,p['title']) for s,p in sorted(yt.items()) if 'shorts' in p['title'].lower()][-8:])
print('any shares>0 live.json:',[(n,p.get('story'),p['shares'],p['at'][:10]) for n,v in live['networks'].items() for p in v['posts'] if p.get('shares')])
print('TT counts',len(tt),'YT',len(yt),'tiktok followers',live['networks']['tiktok'].get('followers'),'yt',live['networks']['youtube'].get('followers'))
