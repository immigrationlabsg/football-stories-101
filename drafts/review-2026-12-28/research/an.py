import sys,json,statistics as S,datetime
for fn in sys.argv[1:]:
    r=[json.loads(l) for l in open(fn)]
    ok=[x for x in r if x.get('view_count') is not None]
    if not ok: print(fn,'none',len(r)); continue
    v=[x['view_count'] for x in ok]
    ds=sorted(x['upload_date'] for x in ok if x.get('upload_date'))
    print('\n==',fn,'n',len(ok),'err',len(r)-len(ok),'subs',ok[0].get('channel_follower_count'),ds[0],ds[-1],'median',S.median(v),'max',max(v),'min',min(v),'medlen',S.median([x['duration'] or 0 for x in ok]))
    for x in sorted(ok,key=lambda x:-x['view_count'])[:6]: print(' TOP',x['view_count'],x.get('like_count'),x.get('comment_count'),x['upload_date'],x['duration'],x['title'][:80])
    fest=[x for x in ok if any(k in (x['title'] or '').lower() for k in ['christmas','boxing','xmas','new year','festive','santa'])]
    for x in fest: print(' FEST',x['view_count'],x['upload_date'],x['duration'],x['title'][:80])
    if fest: print(' fest median',S.median([x['view_count'] for x in fest]),'rest',S.median([x['view_count'] for x in ok if x not in fest]))
    rec=[x for x in ok if x['upload_date']>='20261214']
    print(' since14Dec',[(x['view_count'],x['upload_date'],x['title'][:50]) for x in rec])
