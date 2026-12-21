# usage: chan.py CHANNEL_ID tab  -> writes ids_<id>_<tab>.txt (flat playlist, up to 60)
import sys,json
from yt_dlp import YoutubeDL
cid,tab=sys.argv[1:3]
o={'quiet':True,'extract_flat':True,'playlistend':60,'ignoreerrors':True}
with YoutubeDL(o) as y: d=y.extract_info(f"https://www.youtube.com/channel/{cid}/{tab}",download=False)
e=[x['id'] for x in (d or {}).get('entries',[]) if x] if d else []
open(f"ids_{cid}_{tab}.txt","w").write("\n".join(e)); print(cid,tab,len(e))
