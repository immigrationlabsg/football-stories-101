# Numbers for the weekly review, Monday 21 Dec 2026 (task 6a)

All figures computed by script: `analyse.py`, `checks.py`, `followers_live.py`, `final_extra.py`, `live-history.sh` (this folder), plus `npm run scoreboard`. Sources: `data/metrics/*.json` (latest file 2026-12-20, read_at 2026-12-20T10:35:52Z), `data/sent.json`, `git show origin/live-stats:live.json` (fetched; read_at 2026-12-21T04:40:56Z, I read it about 04:45Z). The analyse.py scoring mirrors scoreboard.ts and reproduces its test-4 compare window (1.60 / 1, reach 112, skip 43.2, watch 12.9) and baseline (7.78 / 1).

## 1. Snapshot gaps
- 40 files, 2026-11-09 to 2026-12-20. Missing file dates: 2026-11-30 and 2026-12-07 (the two known gaps). Every day 14-20 Dec exists. 21 Dec: not yet written (it is 04:43Z; the recent runs land about 10:30Z, e.g. 20 Dec 10:35Z). Nothing missing that is catchable now.
- The file date is the Singapore date of the run. Runs (gh run list, all success): 14 Dec 21:57Z (file 15 Dec, read 05:58 SGT 15 Dec), 16 Dec 00:55Z (08:55 SGT), 16 Dec 15:47Z (23:47 SGT), then 17 Dec 11:26Z, 18 Dec 10:55Z, 19 Dec 10:27Z, 20 Dec 10:35Z.
- 2026-12-16 twice: b1607e6 (read 2026-12-16T00:56:05Z) and 118d4b9 (read 2026-12-16T15:48:33Z) are the same Singapore date; the second run overwrote the same file (118d4b9 changes 30 lines of it). Nothing was filed under a wrong date. The cost: the 00:56Z read of 16 Dec is no longer in the working tree (only in git, b1607e6), and there was no read between 14 Dec 21:58Z and 16 Dec 00:55Z, so no 15 Dec 13:00 SGT read exists.
- 15 Dec file = a real read, but of 14 Dec 21:58Z (05:58 SGT 15 Dec), before 080 posted (15 Dec 00:02Z). It holds 056 at 21.9 h old. The 14 Dec file is read 13 Dec 19:43Z (03:43 SGT 14 Dec), before 056 posted.
- Effect on scoring: 056 (posted 14 Dec 00:02Z) is scored at the 16 Dec file (read 15:48Z, 63.8 h old). If the overwritten 00:56Z read (48.9 h old) were used: IG 4 likes, reach 124, skip 36.6, watch 13.8 (identical); FB likes 1, plays 199 (vs 201); no change in any conclusion.
- Today's snapshot (21 Dec) is expected about 10:30Z; I did not run the workflow. No catch-up needed.

## 2. Scoreboard (npm run scoreboard, run 21 Dec ~04:45Z), Test 4
- Counted list [60,61,62,63,89,90,91,92,93,94]; compare window 075,076,079,052,077,054,078,056,080,059 now complete: 10 scored.
- Scored: 2 of 10 (060, 061). 062 (32.5 h, FB/IG/Threads), 063 (8.5 h), 089 (posted 21 Dec 00:03Z) too young; 090-094 not posted. Verdict printed: NOT ENOUGH DATA (scored 2 of 10 counted stories; not posted yet: 089, 090, 091, 092, 093, 094; posted but no score at the scoring age yet: 062, 063).
- Printed table (this test / baseline / compare window): stories 2 / 9 / 10; likes per post all networks 1.50 mean, 1.5 median / 7.78, 1 / 1.60, 1; FB likes 0 / 0.11 / 0.70; FB plays median 157.5 / 4 / 207; IG likes 1.50 / 7.67 / 0.90; IG shares 0 / 25 / 0; IG reach median 108 / 118 / 112; IG skip % mean 70.3 / 45.5 / 43.2; IG avg watch s 6.6 / 16.9 / 12.9; Threads views median 31 / 14 / 11; Threads likes 0; shares 0 on FB, Threads.
- Other tests (printed): Test 1 verdict DROP, "misses on every part of the bar" (likes 9 vs 7.78, +16%, bar needs more than 10.11; shares 1 from 1 story; outlier 037 with 46 likes); Tests 2 and 3 NOT ENOUGH DATA (postponed).
- Followers printed: FB +10 over 28 days (22 Nov to 20 Dec), IG +3, Threads +0.
- Scoreboard's Test 4 split by format: legendary-xi 1 story (likes mean 1), regular 1 story (likes 2).

## 3. Per post at 48 h (first snapshot >= 48 h after posting). Ages = age at that snapshot; "too young" lists the latest read.
Instagram (lead with sends per reach, then likes):

| Story (date, format) | Posted (UTC) | Scored at (age) | IG reach | IG shares (sends) | IG likes | IG saves | Skip % | Avg watch s |
|---|---|---|---|---|---|---|---|---|
| 056 (14 Dec, regular) | 14 Dec 00:02 | 16 Dec file (63.8 h) | 124 | 0 | 4 | 0 | 36.6 | 13.8 |
| 080 (15 Dec, regular) | 15 Dec 00:02 | 17 Dec file (59.4 h) | 109 | 0 | 0 | 0 | 37.6 | 13.2 |
| 059 (16 Dec, On this day) | 16 Dec 00:01 | 18 Dec file (58.9 h) | 108 | 0 | 0 | 0 | 45.8 | 12.7 |
| 060 (17 Dec, countdown 1) | 17 Dec 00:01 | 19 Dec file (58.4 h) | 107 | 0 | 2 | 0 | 40.6 | 12.1 |
| 061 (18 Dec, countdown 2) | 18 Dec 00:01 | 20 Dec file (58.6 h) | 109 | 0 | 1 | 0 | 100 | 1.1 |
| 062 (19 Dec, countdown 3) | 19 Dec 02:02 | TOO YOUNG, 32.6 h at 20 Dec file | 115 | 0 | 1 | 1 | 47.8 | 13.7 |
| 063 (20 Dec, countdown 4) | 20 Dec 02:01 | TOO YOUNG, 8.6 h | 116 | 0 | 1 | 0 | 36.2 | 10.1 |
| 089 (21 Dec) | 21 Dec 00:01 | TOO YOUNG, not in any snapshot (live.json 04:40Z, 4.7 h: IG views 131, likes 1, shares 0) | - | - | - | - | - | - |

Facebook (Reel plays, reactions, shares) and Threads (views, likes, reposts+shares):

| Story | FB plays | FB reactions | FB shares | Threads views | Threads likes | Threads reposts+shares |
|---|---|---|---|---|---|---|
| 056 | 201 | 1 | 0 | 1 | 0 | 0 |
| 080 | 205 | 1 | 0 | 10 | 0 | 0 |
| 059 | 203 | 1 | 0 | 12 | 0 | 0 |
| 060 | 197 | 0 | 0 | 26 | 0 | 0 |
| 061 | 118 | 0 | 0 | 36 | 0 | 0 |
| 062 (too young, 32.5 h) | 213 | 1 | 0 | 3 | 0 | 0 |
| 063 (too young, 8.5 h) | 191 | 1 | 0 | 0 | 0 | 0 |

Same ages and snapshots as the IG rows. FB average watch s (Reel): 056 6.0, 080 11.7, 059 6.3, 060 4.2, 061 3.9, 062 5.0 (young), 063 7.1 (young).

TikTok and YouTube lifetime counts, live.json read 2026-12-21T04:40:56Z (ages from the posting time to the read are in the Age column):

| Story | Age at read | TikTok views / likes / shares | YouTube views / likes |
|---|---|---|---|
| 056 | 7 d 4.6 h | 255 / 12 / 0 | 6 / 0 |
| 080 | 6 d 4.6 h | 645 / 12 / 0 | 445 / 7 |
| 059 | 5 d 4.6 h | 269 / 6 / 0 | 8 / 0 |
| 060 | 4 d 4.6 h | 442 / 16 / 0 | 859 / 14 |
| 061 | 3 d 4.6 h | 157 / 11 / 0 | 666 / 9 |
| 062 (too young for IG/FB/Threads scoring; needs the 21 Dec file) | 2 d 2.6 h | 304 / 7 / 1 | 395 / 6 |
| 063 (too young) | 1 d 2.6 h | 687 / 20 / 0 | 91 / 0 |
| 089 (too young) | 4.6 h | 308 / 10 / 0 | 55 / 1 |

(Ages computed from the live.json "at" times to the 21 Dec 04:40Z read.)
Two odd YouTube figures: 056 has 6 views and 059 has 8 views, against 400 to 860 on neighbours (080, 060, 061, 062).

## 4. Week tables (scored posts; likes = IG likes + FB reactions + Threads likes, summed per story)
### This week (scored) vs week before vs baseline

| Metric | this week (056,080,059,060,061) | week before 7-13 Dec | baseline 020-028 (latest-before-18-Nov read) |
|---|---|---|---|
| Stories scored | 5 (056,059,060,061,080) | 7 (052,054,075,076,077,078,079) | 9 (020,021,022,023,024,025,026,027,028) |
| Likes per post, 3 networks summed (mean / median) | 2 / 1 | 1.29 / 1 | 7.78 / 1 |
| IG likes per post (mean) | 1.40 | 0.71 | 7.67 |
| FB reactions per post (mean) | 0.60 | 0.57 | 0.11 |
| Threads likes per post (mean) | 0 | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 0 / 0 | 0 / 0 | 25 / 11.54 |
| IG likes per 1,000 reached (pooled) | 12.57 | 6.35 | 31.84 |
| IG saves total | 0 | 1 | 5 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / 0 | 0 / 0 |
| IG reach median | 109 | 113 | 118 |
| IG skip rate % mean | 52.12 | 44.54 | 45.47 |
| IG avg watch s mean | 10.59 | 12.72 | 16.94 |
| FB plays median | 201 | 212 | 4 |
| Threads views median | 12 | 13 | 14 |

### By format

| Metric | this wk regular (056,080) | this wk on this day (059) | this wk countdown (060,061) | wk before regular (075,076,079,077,078) | wk before on-this-day (052) | wk before legendary XI (054) |
|---|---|---|---|---|---|---|
| Stories scored | 2 (056,080) | 1 (059) | 2 (060,061) | 5 (075,076,077,078,079) | 1 (052) | 1 (054) |
| Likes per post, 3 networks summed (mean / median) | 3 / 3 | 1 / 1 | 1.50 / 1.50 | 1.20 / 1 | 2 / 2 | 1 / 1 |
| IG likes per post (mean) | 2 | 0 | 1.50 | 0.60 | 1 | 1 |
| FB reactions per post (mean) | 1 | 1 | 0 | 0.60 | 1 | 0 |
| Threads likes per post (mean) | 0 | 0 | 0 | 0 | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| IG likes per 1,000 reached (pooled) | 17.17 | 0 | 13.89 | 5.33 | 8.62 | 9.17 |
| IG saves total | 0 | 0 | 0 | 1 | 0 | 0 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| IG reach median | 116.50 | 108 | 108 | 113 | 116 | 109 |
| IG skip rate % mean | 37.10 | 45.80 | 70.30 | 45.96 | 32.50 | 49.50 |
| IG avg watch s mean | 13.54 | 12.67 | 6.61 | 11.30 | 20.41 | 12.09 |
| FB plays median | 203 | 203 | 157.50 | 212 | 209 | 242 |
| Threads views median | 5.50 | 12 | 31 | 3 | 13 | 19 |

### Baseline by format (latest read before 18 Nov)

| Metric | regular 020,021,023,024,027,028 | on this day 022,025 | quiz 026 |
|---|---|---|---|
| Stories scored | 6 (020,021,023,024,027,028) | 2 (022,025) | 1 (026) |
| Likes per post, 3 networks summed (mean / median) | 10.67 / 1.50 | 3 / 3 | 0 / 0 |
| IG likes per post (mean) | 10.50 | 3 | 0 |
| FB reactions per post (mean) | 0.17 | 0 | 0 |
| Threads likes per post (mean) | 0 | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 25 / 13.71 | 0 / 0 | 0 / 0 |
| IG likes per 1,000 reached (pooled) | 34.54 | 25.75 | 0 |
| IG saves total | 5 | 0 | 0 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / 0 | 0 / 0 |
| IG reach median | 126.50 | 116.50 | 110 |
| IG skip rate % mean | 42.52 | 48.30 | 57.50 |
| IG avg watch s mean | 20.38 | 9.86 | 10.44 |
| FB plays median | 4.50 | 2.50 | 199 |
| Threads views median | 13 | 15 | 3 |

### Test 4 compare window (check vs scoreboard)

| Metric | compare window | test-4 days 1-2 (060,061) |
|---|---|---|
| Stories scored | 10 (052,054,056,059,075,076,077,078,079,080) | 2 (060,061) |
| Likes per post, 3 networks summed (mean / median) | 1.60 / 1 | 1.50 / 1.50 |
| IG likes per post (mean) | 0.90 | 1.50 |
| FB reactions per post (mean) | 0.70 | 0 |
| Threads likes per post (mean) | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 0 / 0 | 0 / 0 |
| IG likes per 1,000 reached (pooled) | 7.97 | 13.89 |
| IG saves total | 1 | 0 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / 0 |
| IG reach median | 112 | 108 |
| IG skip rate % mean | 43.18 | 70.30 |
| IG avg watch s mean | 12.88 | 6.61 |
| FB plays median | 207 | 157.50 |
| Threads views median | 11 | 31 |

IG skip/watch note: 061's Instagram row is anomalous (views 2, skip 100%, avg watch 1.1 s against reach 109, unchanged on three daily reads). Excluding 061: this week IG skip 40.15% mean, avg watch 12.96 s mean (likes mean 1.5). Including it (as the scoreboard does): 52.12% and 10.59 s. The countdown "skip 70.3, watch 6.6" printed by the scoreboard is the same 061 effect (060 alone: skip 40.6, watch 12.1).
Countdown (060-063) scored so far = 060, 061 only; 062 scorable in the 21 Dec file, 063 in the 22 Dec file. Quiz: none this week or last week (baseline 026 only, shown above).
"Likes per post" bars are tiny numbers (0 to 5 likes); a change of 1 like moves the mean by 20%.

## 5. Test 4 so far
- Bar (register): likes per post at least 30% above the previous window (compare window 1.60 mean, so needs more than 2.08) and shares at least 3 from at least 2 posts.
- Scored so far (2 of 10): likes per post 1.50 (median 1.5) = -6% vs 1.60. IG 1.50 vs 0.90; FB reactions 0 vs 0.70; Threads 0. Shares 0 on every scored network. Verdict printed: NOT ENOUGH DATA.
- Days separately (48 h reads, all networks): day 1 (060): IG 2 likes, FB 0, Threads 0 = 2; IG reach 107, no shares, skip 40.6, watch 12.1; FB plays 197; Threads views 26. Day 2 (061): IG 1, FB 0, Threads 0 = 1; IG reach 109, views 2 / skip 100 / watch 1.1 (anomalous); FB plays 118; Threads views 36. Day 3 (062) not scorable yet: latest read 32.6 h, IG 1 like 1 save reach 115, FB 1, Threads 0. Day 4 (063) not scorable: 8.6 h, IG 1, FB 1. Day 5 (089) posted 21 Dec 00:03Z.
- Earliest scorings: 062 in the 21 Dec file; 063 in the 22 Dec file; 089 on 23 Dec; 090 on 24 Dec; 091 on 25 Dec; 092 on 26 Dec; 093 on 27 Dec; 094 on 28 Dec file (each about 48 h after posting plus the roughly 10:30Z read). A complete test-4 verdict is possible from the 28 Dec file (28 Dec is a Monday, so the 28 Dec review sees 093 and earlier only if the 28 Dec file is written before it; 4 Jan is the safe review).

## 6. Followers
Snapshot reads (FB, IG, Threads): file 16 Nov (read 16 Nov 13:21Z), 23 Nov (15:41Z), 29 Nov (13:57Z; 30 Nov has no file), 6 Dec (14:11Z; 7 Dec no file), 14 Dec (read 13 Dec 19:43Z), 20 Dec (read 20 Dec 10:35Z; 21 Dec file not written yet). YouTube, TikTok from live.json versions recovered from the reflog of origin/live-stats (the branch is force-pushed, so `git log origin/live-stats -- live.json` holds one commit only; reflog versions: live-history.txt, 183 versions), nearest read to 05:00Z of the date.

| Network | 16 Nov | 23 Nov | 30 Nov | 7 Dec | 14 Dec | 21 Dec | 4-week (23 Nov to 21 Dec) | This week (14 to 21 Dec) |
|---|---|---|---|---|---|---|---|---|
| Facebook (snapshots; 21 Dec col = 20 Dec 10:35Z read; 30 Nov col = 29 Nov; 7 Dec col = 6 Dec; 14 Dec col = 14 Dec file) | 3 | 6 | 9 | 11 | 12 | 14 | +8 | +2 |
| Instagram (snapshots, same columns; live.json at 14 Dec 04:57Z = 2, 21 Dec 04:40Z = 4) | 1 | 1 | 1 | 1 | 1 (live: 2) | 4 | +3 | +3 (live: +2) |
| Threads | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| YouTube (live.json: 16 Nov 04:38Z, 23 Nov 04:47Z, 30 Nov 04:53Z, 7 Dec 05:01Z, 14 Dec 04:57Z, 21 Dec 04:40Z) | 6 | 16 | 23 | 24 | 29 | 31 | +15 | +2 |
| TikTok (same reads) | 0 | 0 | 0 | 0 | 2 | 2 | +2 | 0 |

Scoreboard's own 4-week trend (22 Nov to 20 Dec): FB +10, IG +3, Threads +0. Judge on the 4-week trend, not the week.

## 7. Outliers and shares
- Over 3 times the median likes: story 056 only. Summed likes per story this week: 056 = 5, 059 = 1, 080 = 1, 060 = 2, 061 = 1; median 1, 3x = 3; 056 (IG 4 + FB 1) is above it. On IG alone: 056 had 4 likes vs median 1 (above 3x). Reported, not decisive (one post). FB: none (median 1). Threads: all 0. TikTok likes 056-063: 12, 12, 6, 16, 11, 7, 20 (median 12, 3x = 36): none.
- Shares this week: IG 0, FB 0, Threads 0 on every post (scored and young). TikTok: one public share, on 062 (1 share; views 304). Older TikTok shares in live.json: 1 each on 038, 040, 041, 070. YouTube shares 0 (live.json carries 0). The share bar (3 from 2 posts) is not met on any network: at most 1 TikTok share this week.

## Routes tried
- `git log origin/live-stats -- live.json`: one commit only (branch is force-pushed each run). Used the origin/live-stats reflog instead: 183 live.json versions, 11 Nov to 21 Dec (live-history.txt). Worked.
- gh run list for the snapshot workflow: worked (list above). Did not run the workflow.
- FB follower history is not in live.json; used the snapshots (nearest file dates, noted).

## Not checked
- I did not check Meta or Studio directly; all numbers come from the snapshot and live.json files. 21 Dec snapshot not yet written, so 062 and 063 will change from "too young" tomorrow.
