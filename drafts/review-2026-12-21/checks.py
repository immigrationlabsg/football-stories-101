import sys,json
sys.path.insert(0,'/Users/spencersoo/Developer/football-stories-101/drafts/review-2026-12-21')
from analyse import *
print('## 061 IG trajectory')
for p in posts.values():
    if p['story'] in (61,) and p['net']=='instagram':
        for o in p['obs']: print(o['date'],o['read'] and dt.datetime.utcfromtimestamp(o['read']).strftime('%H:%MZ'),{k:o[k] for k in ['likes','reach','views','skip','watch','saves']})
print('## snapshot read_at 12-13..12-20')
for date,rat,d in snaps:
    if date>='2026-12-06': print(date,d['read_at'],'fb',d['facebook']['followers'],'ig',d['instagram']['followers'],'th',d['threads']['followers'], 'top IG story', d['instagram']['posts'][0].get('story'), d['instagram']['posts'][0]['timestamp'][:10])
