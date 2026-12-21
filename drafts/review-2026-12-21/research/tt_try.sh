#!/bin/bash
h=$1
for i in 1 2 3 4 5 6; do python3 -m yt_dlp --flat-playlist --playlist-end 40 -J "https://www.tiktok.com/@$h" > tt_$h.json 2> tt_$h.err; if [ "$(head -c 4 tt_$h.json)" != "null" ] && [ -s tt_$h.json ]; then echo "$h ok try $i"; exit; fi; grep -q "does not have any videos" tt_$h.err && { echo "$h no videos/nonexistent"; exit; }; sleep 3; done; echo "$h failed: $(grep ERROR tt_$h.err | tail -1 | cut -c1-90)"
