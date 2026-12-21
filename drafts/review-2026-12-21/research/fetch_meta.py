# usage: python3 -I fetch_meta.py idsfile out.jsonl  (public YouTube, logged out, yt-dlp python API)
import sys, json, concurrent.futures as cf
from yt_dlp import YoutubeDL
KEYS=["id","title","channel","channel_id","channel_follower_count","view_count","like_count","comment_count","duration","upload_date"]
def one(i):
    o={'quiet':True,'skip_download':True,'ignore_no_formats_error':True,'extractor_args':{'youtube':{'player_client':['ios']}}}
    try:
        with YoutubeDL(o) as y: d=y.extract_info(f"https://www.youtube.com/watch?v={i}",download=False)
        return {k:d.get(k) for k in KEYS}
    except Exception as e: return {"id":i,"error":str(e)[:100]}
ids=[l.strip() for l in open(sys.argv[1]) if l.strip()]
with cf.ThreadPoolExecutor(6) as ex, open(sys.argv[2],"w") as f:
    for r in ex.map(one,ids): f.write(json.dumps(r)+"\n")
