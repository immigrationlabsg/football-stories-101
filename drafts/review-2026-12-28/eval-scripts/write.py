import json,copy
P='data/eval-log.json'
d=json.load(open(P))
O=json.load(open('drafts/review-2026-12-28/eval-scripts/out.json'))
n0=len(d)
assert d[68]['story'].startswith('062') and d[69]['story'].startswith('063') and d[70]['story'].startswith('089')
METHOD=("First daily snapshot at least 48 h after the Instagram post (sent.json time), by the snapshot's own read_at (21-27 Dec runs landed 11:26-12:35 UTC, so posts are scored at 58-60 h). "
 "Facebook plays = snapshot reel views, reactions = likes. TikTok/YouTube: '48h' = first live.json read at least 48 h after that network's own post time (214 versions in the local reflog of origin/live-stats, newest read 2026-12-28T04:32Z); "
 "'lifetime_latest' = the newest live.json read (lifetime counts, not 48 h). Computed by script (drafts/review-2026-12-28/eval-scripts/outcomes.py), not by hand. Filled at the 28 Dec 2026 review.")
def snapdesc(o):
    return f"data/metrics/{o['snapshot']} (read {o['read_at'][:16]}Z, {o['age_h']} h after the Instagram post)"
def netblock(o,net):
    a=o[net+'_48h']; b=o[net+'_lifetime_latest']
    blk={}
    if a: blk.update(views=a['views'],likes=a['likes'],shares=a['shares'],read_at=a['read_at'],age_h=a['age_h'],source='live.json, local reflog of origin/live-stats (first read >=48 h)')
    else: blk.update(views=None,likes=None,shares=None,note='no live.json read 48 h after posting yet')
    if b: blk['lifetime_latest']=dict(views=b['views'],likes=b['likes'],shares=b['shares'],read_at=b['read_at'],age_h=b['age_h'],note='lifetime count at the newest read, not a 48 h figure')
    return blk
def outcome(o,status,posted_as,mapping,note):
    ig=o.get('instagram'); fb=o.get('facebook'); th=o.get('threads')
    res=dict(status=status,posted_as=posted_as,mapping_evidence=mapping,snapshot=snapdesc(o))
    res['instagram']=ig
    res['facebook']=dict(plays=fb['plays'],reactions=fb['reactions'],shares=fb['shares']) if fb else None
    res['threads']=dict(views=th['views'],likes=th['likes'],reposts=th['reposts'],shares=th['shares']) if th else None
    res['tiktok']=netblock(o,'tiktok'); res['youtube']=netblock(o,'youtube')
    res['method']=METHOD
    igs=(ig or {}).get('shares') or 0; reach=(ig or {}).get('reach')
    res['instagram_shares_per_1000_reached']=round(igs/reach*1000,2) if reach else None
    res['all_networks_shares_per_1000']=round(o['all_shares']/o['all_den']*1000,2) if o['all_den'] else None
    res['all_networks_note']=f"{o['all_shares']} shares+reposts / {o['all_den']} (IG reach + FB plays + Threads views + TikTok views + YouTube views; TikTok/YouTube at their 48 h read where one exists, else the newest read)"
    res['note']=note
    return res
SHA=lambda o,folder:f"sent.json reel sha1 {o['sha1']} = sha1 of ~/Developer/football-stories-samples/{folder}/final.mp4 (checked 28 Dec 2026)."
def posted_as(o): return f"story {o['story']:03d} {o['slug']}: Facebook reel {o['fbid']}, Instagram media {o['igid']}, Instagram and Threads {o['posted'][:16]}Z (data/sent.json)"
FROZEN="Instagram insights look broken: reach, views, average watch and skip are identical in every snapshot from the first read (about 12 h old) onwards, and the average watch ({w} s) is longer than the 61 s Reel. Leave this post's IG skip and watch out of calibration, as with 061."
# 062 final
o=O['62']; old=d[68]['outcome']
d[68]['outcome']=outcome(o,'final (48 h)',old['posted_as'],old['mapping_evidence'],
  "Final at the 28 Dec review from data/metrics/2026-12-21.json. Instagram, Facebook and Threads barely moved from the provisional 32.5 h read (FB plays 213 -> 214, Threads views 3 -> 4). TikTok/YouTube 48 h figures unchanged from the 21 Dec fill; the one TikTok share is still the only share on any network for this Reel. Earlier note (21 Dec): "+old.get('note',''))
# 063 final
o=O['63']; old=d[69]['outcome']
d[69]['outcome']=outcome(o,'final (48 h)',old['posted_as'],old['mapping_evidence'],
  "Final at the 28 Dec review from data/metrics/2026-12-22.json. YouTube 110 views at 48 h is low for the period (median of the 48 h reads 2-27 Dec is about 700) but above the 1/20-of-median outlier line, so it stays in. Earlier note (21 Dec): "+str(old.get('note','')))
# 089 final
o=O['89']; old=d[70]['outcome']
d[70]['outcome']=outcome(o,'final (48 h)',posted_as(o),SHA(o,'story-089'),
  FROZEN.format(w=o['instagram']['avg_watch_s'])+" Final at the 28 Dec review. Earlier note (21 Dec, pending): "+old)
# new rows
G={90:('story-090/script.md line 85','14/14','batch-21dec/verify-081-084.md, part 082 (earlier numbering): FIX (minor), no rubric total; voice-copy and page fixes',"check_reel.py: 1 measured failure (every word survives the music; story-090/check.log, 19:07 on 20 Dec), but the installed final.mp4 is from 20:16, after the 'Scholes' line-5 splice (story-090/PROVENANCE.md lines 36-44): no word check exists on the installed file. PROVENANCE line 44 records that both owner-approved retakes still read as 'scores' to the transcriber, so 'Scholes' was a known flagged risk (F6 at most 1).",'story-090 (= story-090-fix, same sha1)',"Owner picked the festive subjects (batch-21dec/list-A.md) and approved the script on 19 Dec 2026 (story-090/script.md line 30); owner approved two paid voice retakes for line 5 on 20 Dec (PROVENANCE.md line 44). No finished-Reel confirmation recorded (data/new-style.json unchanged since 2 Dec)."),
   91:('story-091/script.md line 89','13/14 (S7=1: 181 words)','batch-21dec/verify-081-084.md, part 083: FIX, no rubric total (line 7 wording, hook wording, length)',"No check_reel log found in story-091 for any build (searched the folder for 'every word survives').",'story-091',"Owner approved the script on 19 Dec 2026, with added clauses (story-091/script.md lines 3 and 88). No finished-Reel confirmation recorded."),
   92:('story-092/script.md line 83','13/14','batch-21dec/verify-081-084.md, part 084: FIX, no rubric total (line 8 timing, line 3 wording)',"check_reel.py: 1 measured failure (every word survives the music; story-092/check.log, on the installed build: log 18:23:37, final 18:23:03).",'story-092',"Owner approved the script on 19 Dec 2026, adding 'club' in line 9 (story-092/script.md lines 8 and 26). No finished-Reel confirmation recorded."),
   93:('story-093/script.md line 61','12/14','batch-21dec/verify-085-088.md, 085 Speed: PASS (add one source to the page), no rubric total',"No check_reel log found in story-093 (chk1/ holds frames only).",'story-093',"Script put to the owner in batch-21dec/SCRIPTS-for-owner.md (18 Dec); the 21 Dec review recorded the owner's approval of the festive scripts on 19 Dec, but story-093/script.md and docs/fact-checks/093.md don't record it themselves. No finished-Reel confirmation recorded."),
   94:('story-094/script.md line 81','12/14 (writer: \"Self-score; an independent evaluator should re-score\")','batch-21dec/verify-085-088.md, 086 Kewell: FIX, no rubric total (hook gave the answer away; lines 8-9 repeat story 035; one painting invents faces)',"check_reel.py: 1 measured failure (every word survives the music; story-094/check.log on the installed build: log 18:27:27, final 18:26:43).",'story-094',"Owner replaced the hook on 19 Dec 2026 (story-094/script.md line 30) and kept open a swap of lines 8-10 for a 2006 World Cup ending (line 32). The posted Reel keeps the Leeds ending ('Kewell's Leeds: unlucky, or reckless?'). The changed hook was never re-scored (proposal 7). No finished-Reel confirmation recorded."),
   95:('story-095/script.md line 89','13/14','batch-21dec/verify-085-088.md, 087 Gerrard: FIX, no rubric total (two local repaints, one wording fix)',"check_reel.py: 1 measured failure (every word survives the music; story-095/build/check.txt on the installed build: 18:37:48 vs final 18:37:31).",'story-095',"Script put to the owner in batch-21dec/SCRIPTS-for-owner.md (18 Dec); approval recorded only in the 21 Dec review's summary of the festive set, not in story-095/script.md or docs/fact-checks/095.md. No finished-Reel confirmation recorded.")}
TITLE={90:'Ruud van Nistelrooy, Christmas 2001; festive countdown day 6',91:'Frank Lampard, the Christmas Chelsea stopped conceding; day 7',92:"Michael Owen, Newcastle's five and the record signing; day 8",93:"Gary Speed, the man Newcastle couldn't replace; day 9",94:'Harry Kewell, Leeds top of the league 2000; day 10',95:'Steven Gerrard, two penalties then goodbye (after the countdown)'}
for n in [90,91,92,93,94,95]:
    o=O[str(n)]; ss,sc,ind,chk,folder,ov=G[n]
    status='final (48 h)' if o['final'] else 'PROVISIONAL (younger than 48 h at the newest snapshot; final at the next review)'
    note=''
    if n==90: note=FROZEN.format(w=o['instagram']['avg_watch_s'])
    if n==93: note="Best Instagram skip (26.1%) and average watch (20.3 s) of the week, and the figures moved between snapshots, so they look real. 0 shares on every network."
    if n==94: note="Provisional: Instagram, Facebook and Threads from the 33.6 h read; final from data/metrics/2026-12-28.json at the next review. TikTok (92 views at 48 h, the lowest of the week) and YouTube are already 48 h figures."
    if n==95: note="Provisional: 9.5 h read. Final from data/metrics/2026-12-29.json; TikTok/YouTube 48 h from live.json after 29 Dec 02:06Z."
    if n in (91,92): note="0 shares on every network."
    row=dict(story=f"{n:03d} ({TITLE[n]})",gate="none: no gate score before install",date="2026-12-28",scores={},total=None,bar=None,**{'pass':None},fixes=[],owner_verdict=ov,flag="no gate score before install",
      logged_note="Added at the 28 Dec 2026 review so that every posted Reel has a row. No reel-evaluator wrote a gate row for this Reel before it was installed (20 Dec, reels release). Scores found elsewhere are listed in gate_evidence_outside_log; they are not this row's scores and none scores the posted words independently.",
      gate_evidence_outside_log=f"Writer self-score {sc} ({ss}). Independent script check: {ind}. {chk} No gate 1, no gate 3. Installed 20 Dec 2026.",
      outcome=outcome(o,status,posted_as(o),SHA(o,folder),note))
    d.append(row)
# 064 pending
o=O['64']
d.append(dict(story="064 (Super Depor, Deportivo 1988-2000; moved from countdown day 5 to 28 Dec)",gate="none: no gate score before install",date="2026-12-28",scores={},total=None,bar=None,**{'pass':None},fixes=[],
  owner_verdict="Owner kept 064 Super Depor for 28 Dec (owner, 18 Dec; commit 44733b6 and drafts/weekly-2026-12-26/BRIEF-COMMON.md). No recorded owner verdict on the script or the finished Reel (docs/fact-checks/064.md records none; data/new-style.json unchanged since 2 Dec).",
  flag="no gate score before install",
  logged_note="Added at the 28 Dec 2026 review so that every posted Reel has a row. 064 was already counted in the gap (re-uploaded 18 Dec). Scores found elsewhere are listed in gate_evidence_outside_log; they are not this row's scores.",
  gate_evidence_outside_log="Writer self-score 13/14 (story-064/script.md line 79), with S7=2 on an estimate of 'about 61 to 62 s ... under end_src 62.5 (measure after voicing)'. Measured: the installed final.mp4 is 65.4 s on sample 3 (end_src 62.5), so reel.py applies the 8-bar music repeat (reel.py line 380): by the rubric S7 is 1 ('fits only with a music loop'), so the measured self-score would be 12/14. check.log is dated 14 Dec but final.mp4 18 Dec; the reviewer re-ran check_reel.py on the installed final.mp4 on 28 Dec (output drafts/review-2026-12-28/eval-scripts/chk064/check.txt): same result, every sound and picture measure PASS, 1 measured failure (every word survives the music: respellings such as 'Ryazor', 'trussing', 'Miraslav Dukic', plus 'debt' heard as 'that' and 'they're one win' as 'there won win'). No gate 1, no gate 3.",
  outcome=f"pending: posted {o['posted'][:16]}Z (Facebook reel {o['fbid']}, Instagram media {o['igid']}). {SHA(o,'story-064')} First snapshot at least 48 h old will be data/metrics/2026-12-30.json. Early read (live.json {o['tiktok_lifetime_latest']['read_at'][:16]}Z): TikTok {o['tiktok_lifetime_latest']['views']} views, {o['tiktok_lifetime_latest']['likes']} likes, {o['tiktok_lifetime_latest']['shares']} shares at {o['tiktok_lifetime_latest']['age_h']} h; YouTube {o['youtube_lifetime_latest']['views']} views at {o['youtube_lifetime_latest']['age_h']} h."))
open(P,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
print(n0,'->',len(d))
