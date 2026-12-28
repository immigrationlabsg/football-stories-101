import sys
from yt_dlp import YoutubeDL
for q in sys.argv[1:]:
    with YoutubeDL({'quiet':True,'extract_flat':True,'ignoreerrors':True}) as y:
        d=y.extract_info(f"ytsearch25:{q}",download=False)
    print("##",q)
    for e in d.get('entries',[]):
        if e: print(e.get('channel'),'|',e.get('channel_id'),'|',e.get('title')[:70],'|',e.get('view_count'))
