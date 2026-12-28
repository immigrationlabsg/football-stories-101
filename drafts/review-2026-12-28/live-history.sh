#!/bin/bash
# Reads every live.json version still reachable from the reflog of origin/live-stats (branch is force-pushed each run).
cd /Users/spencersoo/Developer/football-stories-101
for h in $(git reflog show origin/live-stats --format='%H'); do
  git show "${h}:live.json" 2>/dev/null | python3 -c "
import json,sys
d=json.load(sys.stdin);n=d['networks']
print(d['read_at'],sys.argv[1][:7],*[k+'='+str(n[k].get('followers')) for k in ['instagram','tiktok','youtube','threads'] if k in n])" "$h" 2>/dev/null
done | sort -u
