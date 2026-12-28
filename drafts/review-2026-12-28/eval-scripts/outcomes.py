import json,glob,re,datetime as dt,sys
R=''
def ts(s):
    s=re.sub(r'([+-]\d\d)(\d\d)$',r'\1:\2',s).replace('Z','+00:00'); return dt.datetime.fromisoformat(s).timestamp()
snaps=[]
for f in sorted(glob.glob(R+'data/metrics/*.json')):
    d=json.load(open(f)); snaps.append((f.split('/')[-1],ts(d['read_at']),d))
sent=json.load(open(R+'data/sent.json'))['social']
live=json.load(open('drafts/review-2026-12-28/eval-scripts/live-all.json'))
H=3600
out={}
for num in [int(a) for a in sys.argv[1:]]:
    rows=[x for x in sent if x['number']==num and x['status']=='posted']
    fb=[x for x in rows if x['network']=='facebook'][0]; ig=[x for x in rows if x['network']=='instagram'][0]
    fbid=re.search(r'reel (\d+)',fb['detail']).group(1); igid=re.search(r'media (\d+)',ig['detail']).group(1)
    thr=[x for x in rows if x['network']=='threads']; thid=re.search(r'thread (\d+)',thr[0]['detail']).group(1) if thr else None
    t0=ts(ig['at'])
    o=dict(story=num,slug=fb['story'],posted=ig['at'],fbid=fbid,igid=igid,thid=thid,sha1=fb.get('reel'))
    pick=None
    for name,rt,d in snaps:
        if rt-t0>=48*H: pick=(name,rt,d); break
    final=pick is not None
    if not pick: pick=snaps[-1]
    name,rt,d=pick; o['snapshot']=name; o['read_at']=d['read_at']; o['age_h']=round((rt-t0)/H,1); o['final']=final
    i=[p for p in d['instagram']['posts'] if p['id']==igid]
    if i:
        p=i[0]; o['instagram']=dict(reach=p['reach'],views=p['views'],likes=p['likes'],comments=p['comments'],shares=p['shares'],saves=p['saves'],skip_rate_pct=p['skip_rate'],avg_watch_s=None if p['avg_watch_ms'] is None else round(p['avg_watch_ms']/1000,1))
    f=[p for p in d['facebook'].get('reels',[]) if str(p['id'])==fbid]
    if f: p=f[0]; o['facebook']=dict(plays=p['views'],reactions=p['likes'],comments=p.get('comments'),shares=p['shares'],avg_watch_s=p.get('avg_watch_s'))
    th=[p for p in d['threads']['posts'] if str(p['id'])==thid]
    if th: p=th[0]; o['threads']=dict(views=p['views'],likes=p['likes'],reposts=p['reposts'],shares=p.get('shares'))
    for net in ['tiktok','youtube']:
        first48=None; latest=None
        for L in live:
            ps=[p for p in L['networks'].get(net,{}).get('posts',[]) if p.get('story')==num]
            if not ps: continue
            p=ps[0]; age=(ts(L['read_at'])-ts(p['at']))/H
            rec=dict(views=p['views'],likes=p['likes'],shares=p['shares'],comments=p.get('comments'),read_at=L['read_at'],age_h=round(age,1),posted_at=p['at'])
            latest=rec
            if first48 is None and age>=48: first48=rec
        o[net+'_48h']=first48; o[net+'_lifetime_latest']=latest
    sh=0;den=0
    for k,dk,sk in [('instagram','reach','shares'),('facebook','plays','shares'),('threads','views','reposts')]:
        if k in o: sh+=(o[k][sk] or 0)+((o[k].get('shares') or 0) if k=='threads' else 0); den+=o[k][dk] or 0
    for net in ['tiktok','youtube']:
        r=o[net+'_48h'] or o[net+'_lifetime_latest']
        if r: sh+=r['shares'] or 0; den+=r['views'] or 0
    o['all_shares']=sh; o['all_den']=den
    out[num]=o
json.dump(out,open('drafts/review-2026-12-28/eval-scripts/out.json','w'),indent=1)
for n,o in out.items():
    print(n,o['slug'],o['snapshot'],o['age_h'],'FINAL' if o['final'] else 'PROV','IG',o.get('instagram'),'FB',o.get('facebook'),'TH',o.get('threads'))
    for net in ['tiktok','youtube']: print('   ',net,'48h',o[net+'_48h'] and {k:o[net+'_48h'][k] for k in ['views','likes','shares','age_h']},'latest',o[net+'_lifetime_latest'] and {k:o[net+'_lifetime_latest'][k] for k in ['views','likes','shares','age_h']})
    print('   shares',o['all_shares'],'/',o['all_den'],'sha1',o['sha1'])
