#!/usr/bin/env python3
"""Weekly review numbers 21 Dec 2026. Mirrors scripts/scoreboard.ts normalisation (first snapshot >=48h after posting).
Reads data/metrics/*.json, data/sent.json. Prints markdown tables."""
import json,glob,re,statistics as st,datetime as dt,sys,subprocess
R='/Users/spencersoo/Developer/football-stories-101/'
def ts(s):
    if not isinstance(s,str): return None
    s=re.sub(r'([+-]\d\d)(\d\d)$',r'\1:\2',s).replace('Z','+00:00')
    return dt.datetime.fromisoformat(s).timestamp()
snaps=[]
for f in sorted(glob.glob(R+'data/metrics/*.json')):
    d=json.load(open(f)); snaps.append((f[-15:-5],ts(d['read_at']),d))
sent=json.load(open(R+'data/sent.json'))
fbsent={}
for x in sent.get('social',[]):
    if x.get('network')!='facebook' or not isinstance(x.get('detail'),str): continue
    m=re.search(r'reel (\d+)',x['detail'])
    if not m: continue
    w=re.search(r'scheduled for (\S+)',x['detail']); t=ts(w.group(1) if w else x['at'])
    if t: fbsent[m.group(1)]=t
def allnull(r): return all(r.get(k) is None for k in ['likes','comments','shares','views'])
posts={}
def add(net,date,rat,r,o):
    t=ts(r.get('timestamp'))
    if t is None and net=='facebook': t=fbsent.get(str(r.get('id')))
    if not r.get('id') or t is None: return
    k=(net,str(r['id']))
    p=posts.setdefault(k,dict(net=net,id=str(r['id']),story=None,ts=t,obs=[]))
    if isinstance(r.get('story'),int): p['story']=r['story']
    p['obs'].append(dict(date=date,read=rat,**o))
for date,rat,d in snaps:
    rs=set(); reels=d['facebook'].get('reels',[])
    for r in reels:
        if isinstance(r.get('story'),int): rs.add(r['story'])
        if allnull(r) and isinstance(r.get('story'),int) and any(x is not r and x.get('story')==r['story'] and not allnull(x) for x in reels): continue
        add('facebook',date,rat,r,dict(likes=r.get('likes'),shares=r.get('shares'),den=r.get('views'),reach=None,views=r.get('views'),skip=None,watch=r.get('avg_watch_s'),saves=None,reposts=None))
    for r in d['facebook'].get('posts',[]):
        if isinstance(r.get('story'),int) and r['story'] in rs: continue
        add('facebook',date,rat,r,dict(likes=r.get('likes'),shares=r.get('shares'),den=r.get('views'),reach=r.get('reach'),views=r.get('views'),skip=None,watch=None,saves=None,reposts=None))
    for r in d['instagram'].get('posts',[]):
        w=r.get('avg_watch_ms'); add('instagram',date,rat,r,dict(likes=r.get('likes'),shares=r.get('shares'),den=r.get('reach'),reach=r.get('reach'),views=r.get('views'),skip=r.get('skip_rate'),watch=None if w is None else w/1000,saves=r.get('saves'),reposts=None))
    for r in d['threads'].get('posts',[]):
        rp,sh=r.get('reposts'),r.get('shares'); s=None if rp is None and sh is None else (rp or 0)+(sh or 0)
        add('threads',date,rat,r,dict(likes=r.get('likes'),shares=s,den=r.get('views'),reach=None,views=r.get('views'),skip=None,watch=None,saves=None,reposts=rp))
H=3600
def score(p,mode='48'):
    if mode=='latest':
        c=[o for o in p['obs'] if o['date']<='2026-11-18']; return c[-1] if c else None
    for o in p['obs']:
        if o['read']-p['ts']>=48*H: return o
    return None
def fmt(n):
    if n is None: return '-'
    return str(int(n)) if float(n).is_integer() else f'{n:.2f}'
def agg(stories,mode='48'):
    rows=[]; unit={}
    for p in posts.values():
        if p['story'] in stories:
            o=score(p,mode)
            if o: rows.append((p,o)); unit[p['story']]=unit.get(p['story'],0)+(o['likes'] or 0)
    res={'stories':sorted(unit),'n':len(unit)}
    ul=list(unit.values())
    res['likes_mean']=st.mean(ul) if ul else None; res['likes_med']=st.median(ul) if ul else None
    for net,unitname in [('instagram','reach'),('facebook','plays'),('threads','views')]:
        rr=[(p,o) for p,o in rows if p['net']==net]
        pairs=[o for p,o in rr if o['shares'] is not None and o['den']]
        den=sum(o['den'] for o in pairs); sh=sum(o['shares'] for o in pairs)
        res[net]=dict(posts=len(rr),likes_total=sum(o['likes'] or 0 for p,o in rr),likes_mean=st.mean([o['likes'] or 0 for p,o in rr]) if rr else None,
          shares=sh,den=den,rate=sh/den*1000 if den else None,
          likes_rate=sum(o['likes'] or 0 for p,o in rr if o['den'])/sum(o['den'] for p,o in rr if o['den'])*1000 if any(o['den'] for p,o in rr) else None,
          den_med=st.median([o['den'] for p,o in rr if o['den'] is not None]) if rr else None,
          skip=st.mean([o['skip'] for p,o in rr if o['skip'] is not None]) if any(o['skip'] is not None for p,o in rr) else None,
          watch=st.mean([o['watch'] for p,o in rr if o['watch'] is not None]) if any(o['watch'] is not None for p,o in rr) else None,
          saves=sum(o['saves'] or 0 for p,o in rr))
    res['unit']=unit
    return res
def table(title,sets):
    print(f'\n### {title}\n'); names=list(sets)
    print('| Metric | '+' | '.join(names)+' |'); print('|---|'+'---|'*len(names))
    A={k:agg(*v) if isinstance(v,tuple) else agg(v) for k,v in sets.items()}
    def line(lbl,f): print(f'| {lbl} | '+' | '.join(f(A[k]) for k in names)+' |')
    line('Stories scored',lambda a:f"{a['n']} ({','.join('%03d'%s for s in a['stories'])})")
    line('Likes per post, 3 networks summed (mean / median)',lambda a:f"{fmt(a['likes_mean'])} / {fmt(a['likes_med'])}")
    line('IG likes per post (mean)',lambda a:fmt(a['instagram']['likes_mean']))
    line('FB reactions per post (mean)',lambda a:fmt(a['facebook']['likes_mean']))
    line('Threads likes per post (mean)',lambda a:fmt(a['threads']['likes_mean']))
    line('IG shares total / per 1,000 reached (pooled)',lambda a:f"{a['instagram']['shares']} / {fmt(a['instagram']['rate'])}")
    line('IG likes per 1,000 reached (pooled)',lambda a:fmt(a['instagram']['likes_rate']))
    line('IG saves total',lambda a:str(a['instagram']['saves']))
    line('FB shares total / per 1,000 plays (pooled)',lambda a:f"{a['facebook']['shares']} / {fmt(a['facebook']['rate'])}")
    line('Threads reposts+shares total / per 1,000 views',lambda a:f"{a['threads']['shares']} / {fmt(a['threads']['rate'])}")
    line('IG reach median',lambda a:fmt(a['instagram']['den_med']))
    line('IG skip rate % mean',lambda a:fmt(a['instagram']['skip']))
    line('IG avg watch s mean',lambda a:fmt(a['instagram']['watch']))
    line('FB plays median',lambda a:fmt(a['facebook']['den_med']))
    line('Threads views median',lambda a:fmt(a['threads']['den_med']))
    return A
if __name__=='__main__':
    wk=[56,80,59,60,61,62,63]
    print('Snapshots:',len(snaps),'latest',snaps[-1][0],snaps[-1][2]['read_at'])
    print('\n## Per post (first snapshot >=48h after posting)\n')
    for s in wk+[89]:
        for net in ['instagram','facebook','threads']:
            for p in [p for p in posts.values() if p['story']==s and p['net']==net]:
                o=score(p); last=p['obs'][-1]; age=(snaps[-1][1]-p['ts'])/3600
                posted=dt.datetime.utcfromtimestamp(p['ts']).strftime('%d %b %H:%MZ')
                if o:
                    print(f"- {s:03d} {net} id {p['id']} posted {posted}; scored at snapshot {o['date']} (age {(o['read']-p['ts'])/3600:.1f} h): likes {o['likes']} shares {o['shares']} saves {o['saves']} reach {o['reach']} views {o['views']} skip {o['skip']} watch_s {o['watch'] if o['watch'] is None else round(o['watch'],1)}")
                else:
                    print(f"- {s:03d} {net} id {p['id']} posted {posted}; TOO YOUNG for 48h (age {age:.1f} h at latest snapshot {last['date']}); latest read: likes {last['likes']} shares {last['shares']} saves {last['saves']} reach {last['reach']} views {last['views']} skip {last['skip']} watch_s {last['watch'] if last['watch'] is None else round(last['watch'],1)}")
    base=list(range(20,29))
    fmts={'regular':[56,80],'on this day':[59],'countdown (060-061 scored)':[60,61]}
    cmp_=[75,76,79,52,77,54,78,56,80,59]
    table('This week (scored) vs week before vs baseline',{'this week (056,080,059,060,061)':[56,80,59,60,61],'week before 7-13 Dec':[75,76,79,52,77,54,78],'baseline 020-028 (latest-before-18-Nov read)':(base,'latest')})
    table('By format',{'this wk regular (056,080)':[56,80],'this wk on this day (059)':[59],'this wk countdown (060,061)':[60,61],'wk before regular (075,076,079,077,078)':[75,76,79,77,78],'wk before on-this-day (052)':[52],'wk before legendary XI (054)':[54],'baseline regular':[20,21,23,24,27,28],'baseline on-this-day (022,025)':([22,25],'latest'),'baseline quiz (026)':([26],'latest')} if False else {'this wk regular (056,080)':[56,80],'this wk on this day (059)':[59],'this wk countdown (060,061)':[60,61],'wk before regular (075,076,079,077,078)':[75,76,79,77,78],'wk before on-this-day (052)':[52],'wk before legendary XI (054)':[54]})
    table('Baseline by format (latest read before 18 Nov)',{'regular 020,021,023,024,027,028':([20,21,23,24,27,28],'latest'),'on this day 022,025':([22,25],'latest'),'quiz 026':([26],'latest')})
    table('Test 4 compare window (check vs scoreboard)',{'compare window':cmp_,'test-4 days 1-2 (060,061)':[60,61]})
