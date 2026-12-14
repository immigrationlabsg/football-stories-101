# Numbers for the weekly review, 14 Dec 2026 (week 7-13 Dec)

> Correction, 14 Dec (master session): section 10 says `data/sent.json` records no checksums. It does: each social row holds the posted Reel's sha1 in its `reel` field (the reel-evaluator and growth-verifier matched all 20).

Analyst, read-only. Only this file was written. Nothing edited, committed, pushed or posted; no workflow triggered; no browser used.
Read times: scoreboard 2026-12-14T04:45:36Z (an earlier run at 04:42:59Z showed the old test-4 window; `data/experiments.json` was edited
in the working tree between the two runs by someone else, not me; the 04:45Z read is used); live.json (origin/live-stats, commit 359b768)
read_at 2026-12-14T04:41:14Z; `data/sent.json` at HEAD (6d006d9, 14 Dec 00:03Z). Numbers below come from scripts over `data/metrics/*.json`
(listed at the end; `per_post.py` is last week's script with only the path changed). Nothing was added by hand.

## 1. Snapshots
- 34 snapshot files, 2026-11-09 to 2026-12-14 (latest read 2026-12-13T19:43:29Z, i.e. 03:43 SGT on 14 Dec). Since 23 Nov the files are:
  11-23 to 11-29 (7), 12-01 to 12-06 (6), 12-08 to 12-14 (7). Scoreboard: "MISSING DAYS: 2026-11-30, 2026-12-07".
- **2026-12-07: never produced; not filed under another date.** `gh run list` (20 runs, all `schedule`, all success). Run times (UTC) and the file each became
  (the workflow names the file by the Singapore date when it runs): 6 Dec 14:10Z (22:10 SGT, file 12-06), **7 Dec 16:39Z (00:39 SGT on 8 Dec, file 12-08)**,
  8 Dec 16:12Z (file 12-09), 9 Dec 18:41Z (12-10), 10 Dec 20:34Z (12-11), 11 Dec 21:42Z (12-12), 12 Dec 20:24Z (12-13), 13 Dec 19:42Z (12-14).
  So the 05:00Z cron on 7 Dec fired 11.6 h late, after midnight SGT, and no run fell inside 7 Dec SGT. It did not fail and was not skipped: it is the
  same GitHub schedule delay that left 30 Nov missing (cron `0 5 * * *`, `.github/workflows/metrics-snapshot.yml`; every run since 7 Dec has landed 11-16 h late).
  There is no run on 14 Dec yet (checked 04:45Z; the 05:00Z cron has not fired).
- **No catch-up triggered.** A run now is point-in-time: it would read 14 Dec and be filed 2026-12-14, which already exists (and may overwrite it). 7 Dec cannot be recreated.
  Warning: if today's scheduled run fires before 16:00Z today it is also filed 2026-12-14; check that file was not overwritten with a read earlier than the one at 03:43 SGT (it would not lose posts, as the report keeps 15 per network).
- Effect on 48 h scoring: only **073 Gignac** (posted 5 Dec 02:01Z) is affected: with no 7 Dec file it is scored from the 12-08 file (read 7 Dec 16:39Z) at **62.6 h**
  (the 12-06 file had it at 36.2 h; a 7 Dec file on time would have been about 51 h). 074 (6 Dec 02:01Z) was 38.6 h in the 12-08 file, so it is scored from 12-09 at **62.2 h**
  (a 7 Dec file would also have been under 48 h: not caused by the gap). 075 (7 Dec 00:02Z): 12-09 file is 40.2 h, scored from 12-10 at 66.7 h (not caused by the gap).
  Every post this week is scored at 66.7-69.7 h (all late snapshots), well past 48 h: likes can only grow, so the scores are, if anything, generous.

## 2. Scoreboard (`npm run scoreboard`, read 2026-12-14T04:45:36Z), full output at the end of this file. Machine verdicts to ignore
- **Share test** [ended]: "NO MACHINE VERDICT: this bar is written as text" (read by hand; already decided in last week's review, 9 Dec task 6b).
- **Test 1** [postponed, 035-041]: "DROP: misses on every part of the bar" (likes FAIL 9 vs 7.78; shares FAIL 1 share from 1 story). Ignore: the test never ran as written (postponed, scored over old dates).
- **Test 2** [postponed, 042-048]: NOT ENOUGH DATA (2 of 7). Ignore: 070-074 are not in its range.
- **Test 3** [postponed, 7-13 Dec, Threads text takes]: "NOT ENOUGH DATA (scored 1 of 7 counted stories; ... 049, 050, 051, 053, 055; posted but no score at the scoring age yet: 054)". Ignore: its range 049-055 is wrong (049, 050, 051, 053, 055 are drafts; the real dailies are 075, 076, 079, 052, 077, 054, 078) and it is postponed. Its one "scored" post is a Threads card (story 52) with 0 likes. No Threads text take exists in any snapshot (0 unmapped Threads posts in all 34 files).
- **Test 4** [planned, starts 2026-12-17]: "NOT STARTED". Its compare window now reads "the 10 days before (7-16 Dec: 075, 076, 079, 052, 077, 054, 078, 056, 080, 059)" (corrected in the working tree), "Scored 5 posts"; not posted yet 056, 080, 059; too young 054, 078. See section 9.
- 4-week trend lines (all tests print the same): facebook +9, instagram +0, threads +0 over 28 days (2026-11-16 to 2026-12-14).
- Outlier lines: none this week. The baseline block lists 021, 025, 028 (over 3 times its median of 1); old, not this week.

## 3. What posted 7-13 Dec (data/sent.json and story files)
All seven on all three networks, one a day, at the same minute, none late: 075 Gattuso 7 Dec 00:02:39Z; 076 Platini Tokyo 8 Dec 00:03:45Z; 079 Rossi 9 Dec 00:02:54Z; 052 Benzema v Salah 10 Dec 00:03:46Z;
077 Schick 11 Dec 00:03:05Z; 054 Beckham Greece 12 Dec 02:02:38Z; 078 Rome derby 13 Dec 02:02:55Z. Matches the expected list exactly. Story files: all `draft: false`; 052 series "On this day"
(= comparison); 054 has a `lineup` block (the scoreboard classes it "legendary-xi"); the rest regular. 049, 050, 051, 053, 055 are `draft: true` (replaced). 056 Cameroon v Argentina posted today, 14 Dec 00:03:58Z.
Facebook row for 075 was "UNCONFIRMED" last week; `56e4b4f chore(publish): Facebook Reels confirm 75-75` (7 Dec 04:45Z) confirmed it.
**Extras (900-999) posted 7-13 Dec: none.** `data/sent.json` has no 9xx row after 6 Dec, and the 14 Dec snapshot has no story 900+ in Instagram or Threads. (913, 914, 915 are `draft: true`, dated 15, 17, 20 Dec.)
Window for test 4: 15 Dec = 080 Eriksen (draft false, 15 Dec 00:00Z); 057 and 058 (also dated 15 Dec) are drafts; 16 Dec = 059 Greaves v Kaka (draft false). No Threads text takes posted.

## 4. Week table, scored at 48 h (first snapshot at least 48 h after posting)
This week: 075, 076, 079, 052, 077 scored (5 of 7). **Too young at the latest snapshot (12-14 file, read 13 Dec 19:43Z): 054 (41.7 h; scorable from the first snapshot read after 14 Dec 02:02Z) and 078 (17.7 h; after 15 Dec 02:02Z).**
Week 30 Nov-6 Dec now has all 7 (073 at 62.6 h, 074 at 62.2 h), which last week's review could only show provisionally. Command: `python3 /tmp/an14/run.py` (output at the end).

| | This week 7-13 Dec (075, 076, 079, 052, 077; 5 of 7) | Week 30 Nov-6 Dec (042, 043, 070-074; 7 of 7) | Week 23-29 Nov (035-041) | Baseline (020-028, locked 18 Nov) |
|---|---|---|---|---|
| Likes per post, mean / median | 1.6 / 2 (1, 0, 2, 2, 3) | 3 / 2 (1, 5, 5, 6, 2, 1, 1) | 9 / 3 | 7.78 / 1 |
| IG likes mean / FB reactions mean / Threads likes mean | 0.8 / 0.8 / 0 | 1.43 / 1.43 / 0.14 | 8.14 / 0.86 / 0 | 7.67 / 0.11 / 0 |
| Instagram shares per 1,000 reached | 0 (0 / 563) | 11.3 (12 / 1,062, all on 070; 0 / 761 without it) | 0 (0 / 1,945) | 11.54 (25 / 2,166, all 021) |
| Facebook shares per 1,000 plays | 0 (0 / 1,257) | 0.65 (1 / 1,550, on 072) | 0.60 (1 / 1,670, on 035) | 0 (0 / 659) |
| Threads reposts + shares per 1,000 views | 0 (0 / 84) | 0 (0 / 188) | 0 (0 / 83) | 0 (0 / 234) |
| Instagram likes per 1,000 reached | 7.1 (4 / 563) | 9.42 (10 / 1,062) | 29.31 (57 / 1,945) | 31.86 (69 / 2,166) |
| Instagram reach median | 113 | 123 | 122 | 118 |
| Instagram skip mean | 43.7% | 42.6% | 48.3% | 45.5% |
| Instagram average watch mean | 13.25 s | 11.72 s | 12.66 s | 16.97 s |
| Facebook plays median / Threads views median | 212 / 13 | (not run) | 217 / 7 | 4 / 14 |
| TikTok / YouTube views median (live.json, all 7 posts, lifetime) | 419 / 997 | 365 / 384 | n/a | n/a |

(Week 16-22 Nov, for the four-week line: likes 7 / 4, IG shares 0.73, FB 0, reach 127, skip 40.0, watch 14.1 s, from the 7 Dec table.)
Per story at 48 h, likes = IG + FB + Threads: 075 = 1 (IG 1, FB 0, Th 0), 076 = 0, 079 = 2 (1, 1, 0), 052 = 2 (1, 1, 0), 077 = 3 (1, 2, 0).
Provisional (not scored): 054 = 1 (IG 1, FB 0, Th 0) at 41.7 h; 078 = 0 at 17.7 h.
Week 30 Nov-6 Dec changed from last week's 5-post table (3.8 / 5, IG shares 14.71): 073 and 074 each had 1 like and 0 shares, so the mean is now 3 / 2 and the IG share rate 11.3 (still 12 shares, all 070).
Reading, numbers only: no share on any network in any of the five scored posts (and none in 054 or 078 so far; TikTok shows 0 shares on all seven); likes are the lowest of the four weeks (mean 1.6; best 077 with 3); reach median 113 is the lowest of the four weeks (and under the baseline's 118); skip mean 43.7% is better than the baseline but worse than last week; watch 13.25 s is above last week (11.72 s) and below the baseline (16.97 s). 052 Benzema v Salah had the lowest skip (32.5%) and longest watch (20.4 s) of the week with reach 116.

## 5. Per-post table (073-079, 052, 054, 078, 056)
Meta cells are from the first snapshot at least 48 h after posting (marked too young where not). TikTok and YouTube are lifetime counts, live.json read 2026-12-14T04:41:14Z (age in the last column).
IG = reach / likes / shares / saves / skip / avg watch. FB = plays / reactions / shares. TikTok = views / likes / shares. YouTube = views / likes. Command `python3 /tmp/an14/table.py`.

| Story | Posted (UTC) | Meta age [snap] | IG reach / likes / shares / saves / skip / watch | FB plays / reactions / shares | Threads views / likes | TikTok views / likes / shares | YouTube views / likes | live.json age |
|---|---|---|---|---|---|---|---|---|
| 73 Gignac | 05 Dec 02:01 | 62.6 h [2026-12-08] | 123 / 1 / 0 / 0 / 52% / 10.3 s | 221 / 0 / 0 | 1 / 0 | 286 / 11 / 0 | 1,167 / 14 | 219 h |
| 74 Morocco 0-0 Spain | 06 Dec 02:01 | 62.2 h [2026-12-09] | 123 / 0 / 0 / 0 / 42.9% / 11.9 s | 210 / 1 / 0 | 14 / 0 | 372 / 12 / 0 | 384 / 0 | 195 h |
| 75 Gattuso | 07 Dec 00:01 | 66.7 h [2026-12-10] | 116 / 1 / 0 / 0 / 61.2% / 8.3 s | 287 / 0 / 0 | 25 / 0 | 148 / 1 / 0 | 704 / 5 | 173 h |
| 76 Platini Tokyo | 08 Dec 00:02 | 68.5 h [2026-12-11] | 107 / 0 / 0 / 0 / 43.5% / 11.1 s | 212 / 0 / 0 | 42 / 0 | 936 / 24 / 0 | 608 / 5 | 149 h |
| 79 Rossi | 09 Dec 00:01 | 69.7 h [2026-12-12] | 111 / 1 / 0 / 1 / 44% / 12.2 s | 348 / 1 / 0 | 1 / 0 | 129 / 6 / 0 | 1,339 / 24 | 125 h |
| 52 Benzema v Salah | 10 Dec 00:02 | 68.4 h [2026-12-13] | 116 / 1 / 0 / 0 / 32.5% / 20.4 s | 209 / 1 / 0 | 13 / 0 | 398 / 7 / 0 | 695 / 6 | 101 h |
| 77 Schick | 11 Dec 00:01 | 67.7 h [2026-12-14] | 113 / 1 / 0 / 0 / 37.5% / 14.3 s | 201 / 2 / 0 | 3 / 0 | 929 / 24 / 0 | 999 / 13 | 77 h |
| 54 Beckham Greece | 12 Dec 02:01 | 41.7 h (too young) [2026-12-14] | 109 / 1 / 0 / 0 / 49.5% / 12.1 s | 242 / 0 / 0 | 19 / 0 | 419 / 8 / 0 | 997 / 5 | 51 h |
| 78 Rome derby 1999 | 13 Dec 02:01 | 17.7 h (too young) [2026-12-14] | 116 / 0 / 0 / 0 / 43.6% / 10.7 s | 194 / 0 / 0 | 3 / 0 | 556 / 7 / 0 | 1,109 / 9 | 27 h |
| 56 Cameroon v Argentina | no snapshot row yet |

056 Cameroon v Argentina (posted 14 Dec 00:03Z) is not in any snapshot yet; live.json 04:41Z: TikTok 225 views / 12 likes / 0 shares, YouTube 1 view / 0 likes (4.6 h old).
Notes: 073 and 074 Meta cells differ slightly from last week's table because they are now scored at 62 h, not read young (073 FB plays 221 vs 220; 074 Threads 14 vs 11). YouTube 071 (4 views on 7 Dec) is not re-read here (outside the list). YouTube 074 grew from 171 to 384 views.
TikTok top of the week: 076 (936 views, 24 likes) and 077 (929, 24); YouTube top: 079 Rossi (1,339 views, 24 likes). 075 Gattuso has the lowest IG watch (8.3 s) and highest skip (61.2%) of the ten. Instagram saves: 1 (079), nothing else.

## 6. Followers
Meta from the snapshots (`facebook.followers`, `.page_likes` the same; `instagram.followers`; `threads.followers`). YouTube, TikTok and Instagram (public) from live.json:
158 reflog versions of origin/live-stats (`git reflog show origin/live-stats`, `git show "${sha}:live.json"`), the last reading on or before each date; the change list is at the end of this file.

| Network | 9 Nov | 16 Nov | 23 Nov | 30 Nov | 7 Dec | 13/14 Dec | 9-16 | 16-23 | 23-30 | 30 Nov-7 Dec | 7-14 Dec (this week) | 4 weeks 16 Nov-14 Dec (28 d) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Facebook (snapshots; files 11-09, 11-16, 11-23, 12-01 read 30 Nov 16:34Z, 12-08 read 7 Dec 16:39Z, 12-14 read 13 Dec 19:43Z) | 1 | 3 | 6 | 9 | 12 | 12 | +2 | +3 | +3 | +3 | 0 | **+9** (+11 since 9 Nov) |
| Instagram (snapshots, same files) | 0 | 1 | 1 | 1 | 1 | 1 | +1 | 0 | 0 | 0 | 0 | **0** (+1 since 9 Nov) |
| Threads (snapshots) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| YouTube (live.json; first reading 11 Nov = 3; 14 Dec 04:41Z = 29) | 3 (11 Nov) | 6 | 16 | 23 | 24 | 29 | +3 | +10 | +7 | +1 | +5 | **+23** (+26 since 11 Nov) |
| TikTok (live.json public count) | 0 | 0 | 0 | 0 | 0 | 2 (since 10 Dec 00:59Z) | 0 | 0 | 0 | 0 | +2 | **+2** |

Notes: Facebook's 12th follower arrived by the 7 Dec 16:39Z read (11 on 6 Dec) and it has been flat at 12 for the seven days since (the scoreboard's "+1 from 12-06 to 12-13"). live.json shows Instagram at 2 on 14 Dec (since 00:54Z), while the last Meta snapshot (13 Dec 19:43Z) says 1: a new follow in the last few hours, not yet in a snapshot; the snapshot value is used in the table. YouTube moved +5 this week after +1 the week before (steps 25 on 8 Dec, 27 on 11 Dec, 28 on 12 Dec, 29 on 14 Dec). TikTok's two followers appeared on 10 Dec (public count, unreliable). Followers are judged on the 4-week trend, not one week.

## 7. By format (story frontmatter; scoreboard classes: On this day = comparison, `lineup` = legendary-xi, quiz = none this period)
Command `python3 /tmp/an14/fmt.py`:
```
-- THIS WEEK 7-13 Dec
regular scored {75: 1, 76: 0, 79: 2, 77: 3} mean 1.5 Meta shares 0 TikTok shares 0 | not scored (young) [78]
comparison scored {52: 2} mean 2 Meta shares 0 TikTok shares 0 | not scored (young) []
legendary-xi scored {} mean None Meta shares 0 TikTok shares 0 | not scored (young) [54]
-- WEEK 30 Nov-6 Dec
regular scored {42: 1, 70: 5, 71: 6, 72: 2, 73: 1, 74: 1} mean 2.67 Meta shares 13 TikTok shares 1 | not scored (young) []
comparison scored {43: 5} mean 5 Meta shares 0 TikTok shares 0 | not scored (young) []
```
- This week: regular 075, 076, 079, 077 = 1, 0, 2, 3 (mean 1.5; 078 young); comparison 052 = 2; Legendary XI-style 054 not scorable yet (provisional 1 like). No quiz. No shares anywhere.
- Week 30 Nov-6 Dec (all 7): regular 042, 070-074 mean 2.67 (all 13 Meta shares, 1 TikTok share, on 070 and 072); comparison 043 = 5.
- "On this day" comparisons so far: 034 = 18, 037 = 46, 040 = 3, 043 = 5, 052 = 2 (5 stories; mean 14.8, median 5). The two high ones (034, 037) were shown by last week's review to carry the lead; the three latest are 3, 5, 2. n is tiny; no format effect can be read.

## 8. Posts over 3 times the week's median likes
None. This week's median is 2, so the line is 6; the top post is 077 with 3. The previous week's median is now 2 (line 6): 071 had 6, which is not above it (3 times 2 = 6, equal, not over). Reach: none near 3 times the median (113): top reach is 116.

## 9. Test-4 compare window (the 10 days before the countdown, 7-16 Dec), for the register
Window: 075 (7 Dec), 076 (8), 079 (9), 052 (10), 077 (11), 054 (12), 078 (13), 056 (14), 080 Eriksen (15), 059 Greaves v Kaka (16). Dates read from the story files (`draft: false` for all ten; 057 and 058, also dated 15 Dec, are drafts).
Scored today (the scoreboard's "Scored: 5 posts" and my script agree exactly): 075, 076, 079, 052, 077. Not scorable yet: 054 (48 h at 14 Dec 02:02Z, so the next snapshot read after that), 078 (15 Dec 02:02Z),
056 (16 Dec 00:03Z), 080 (17 Dec ~00:0xZ), 059 (18 Dec ~00:0xZ). Because snapshots land 11-16 h after the 05:00Z cron, the last two probably first appear in the 19 or 20 Dec file; the window is complete only then.
Numbers of the five scored (exact):
- Likes per post, all networks, mean / median: 1.60 / 2 (1, 0, 2, 2, 3). IG likes per post mean / median 0.80 / 1; FB reactions mean / median 0.80 / 1; Threads likes 0 / 0.
- Instagram shares per 1,000 reached: 0 (0 / 563), 0 posts with a share. Facebook shares per 1,000 plays: 0 (0 / 1,257). Threads reposts + shares per 1,000 views: 0 (0 / 84).
- Instagram reach median 113; skip mean 43.7%; average watch mean 13.2 s (13.25); Instagram likes per 1,000 reached 7.1 (4 / 563); Facebook plays median 212; Threads views median 13.
- Per post at 48 h: 075 IG 116 / 1 / 0 / 0 / 61.2% / 8.3 s, FB 287 / 0 / 0, Th 25 / 0 (snap 12-10, 66.7 h); 076 IG 107 / 0 / 0 / 0 / 43.5% / 11.1 s, FB 212 / 0 / 0, Th 42 / 0 (12-11, 68.5 h);
  079 IG 111 / 1 / 0 / 1 / 44% / 12.2 s, FB 348 / 1 / 0, Th 1 / 0 (12-12, 69.7 h); 052 IG 116 / 1 / 0 / 0 / 32.5% / 20.4 s, FB 209 / 1 / 0, Th 13 / 0 (12-13, 68.4 h); 077 IG 113 / 1 / 0 / 0 / 37.5% / 14.3 s, FB 201 / 2 / 0, Th 3 / 0 (12-14, 67.7 h).
- The scoreboard's test-4 table printed the same figures: 1.60 / 2, FB 0.80 / 1, IG 0.80 / 1, reach 113, skip 43.7, watch 13.2, FB plays median 212, Threads views median 13. Do not freeze the register's compare numbers until 054, 078, 056, 080 and 059 are scored (about 19-20 Dec).
Provisional, at the latest snapshot: 054 likes 1 (IG 1, FB 0, Th 0), 109 reached, 49.5% skip, 12.1 s, 41.7 h; 078 likes 0, 116 reached, 43.6% skip, 10.7 s, 17.7 h.

## 10. Reel versions posted (for the reel-evaluator)
**`data/sent.json` does not record checksums.** Its rows carry only the network, story slug, Facebook reel id, Instagram media id, Threads id and music; no sha1 appears in sent.json now or anywhere in its git history (`git log -S'sha1' -- data/sent.json`: nothing).
The `final.mp4` files in the sample folders are the only candidates. I measured them (sha1 and file time, local clock SGT), but the posted copy is no longer available to compare, except for 078:
Routes tried for the posted file: public site `https://immigrationlabsg.github.io/football-stories-101/images/derived/NNN-reel.mp4` (HTTP 404 for 052, 054, 073-077, 079; **200 for 078, sha1 c030fefe354650ab535f87a8dabadbdde375bc12, identical to the local story-078/final.mp4**); `assets/reels/` and `git ls-files` (no 052/054/07x mp4 is tracked); sent.json and its history (no checksum).
Music per post is in sent.json: 073 and 074 (see eval-log), 075 cinematic-trailer, 076 sports-documentary, 079 cinematic-trailer, 052 sports-documentary, 077 cinematic-trailer, 054 sports-documentary, 078 sports-documentary.

| Story | Sample folder | final.mp4 sha1 (local) | File time (SGT) | Matches the posted file? |
|---|---|---|---|---|
| 073 Gignac | story-073 | 772c27451c35b70232338acc09bc697b28bb2a77 | 2 Dec 00:07 | not provable (hosted copy gone; eval-log row 073 notes Gignac-only rewrite) |
| 074 Morocco v Spain | story-074 | dc1aeb70ee8c46d8726aa85804950cc70923e7e4 | 2 Dec 00:24 | not provable |
| 075 Gattuso | story-075 | 5665c7b0e3eb9dafbacb867da47ca1250f4e61b0 | 6 Dec 23:58 | not provable (file time is before the 7 Dec 08:02 SGT post) |
| 076 Platini Tokyo | story-076 | cb23a243f92809d04cf618e2681d50e002904213 | 2 Dec 00:38 | not provable |
| 079 Rossi | story-079 | fc5e5115677c8fed5ab42cc4b6f15bca6d10b0fd | 7 Dec 00:16 | not provable (file time before the 9 Dec post) |
| 052 Benzema v Salah | **story-052-v2** | f1b04940110710b6f2ae6dfa7d36bf2047282a6b | 7 Dec 00:03 | not provable; a v2 exists (the plain story-052 folder also exists, not read) |
| 077 Schick | story-077 | 4119503396677ec2777cca0f8f21a60adce9822e | 7 Dec 00:06 | not provable |
| 054 Beckham Greece | **story-054-v2** | 8774e0589fd9b6bf7afd869d7451b46b8b5f9521 | 7 Dec 00:03 | not provable; a v2 exists |
| 078 Rome derby | story-078 | c030fefe354650ab535f87a8dabadbdde375bc12 | 7 Dec 00:22 | **yes: identical to the file still hosted** |

Last week's table in this series (eval-log) matched 070-072 by `sent.json reel sha1`; that field is not in sent.json for 075 onward. Not checked: whether 052 and 054 were posted from the v2 folders (the 7 Dec review's eval-log says 052 v2 and 054 v2 were rewritten, so v2 is likely), and `data/eval-log.json` rows for 073-079 (not read in full).

## 11. Routes tried
- Snapshot gap: `gh run list` (worked, explains it); catch-up run not triggered on purpose (7 Dec not recoverable; today's file exists).
- Scoreboard: ran twice (04:43Z and 04:45Z); the second shows the corrected test-4 window (experiments.json was changed in the working tree between runs by another session).
- Follower history: reflog of origin/live-stats (worked; 158 versions; the branch has one commit on origin, 359b768); Meta followers from the snapshots.
- Reel checksums: sent.json (none), git history (none), public site (404 except 078), local sample folders (sha1 only). Not available: the posted copies for 052, 054, 073-077, 079.
- Not checked: TikTok Studio and YouTube Studio (owner's login); 054's and 078's 48 h scores (too young); 056, 080, 059 (not 48 h old); whether a Threads text take was posted (none in any snapshot or sent.json).

## Scoreboard output (verbatim, `npm run scoreboard`, read 2026-12-14T04:45:36Z)
```

> football-stories-101@0.1.0 scoreboard
> tsx scripts/scoreboard.ts

# Scoreboard

Read: 2026-12-14T04:45:36.378Z. Snapshots in data/metrics: 34.
First 2026-11-09, latest 2026-12-14 (read 2026-12-13T19:43:29.092Z).
MISSING DAYS: 2026-11-30, 2026-12-07 (the report lists only the last 15 posts per network, so a gap must be caught up the next day).
Scores: likes per post = Instagram likes + Facebook reactions + Threads likes for each story, scored at 48 h; shares per 1,000: Instagram reached, Facebook plays, Threads views (reposts + shares).
Verdict uses the mean likes per post (as the baseline in the plan is a mean); the median is shown beside it. Followers are reported, never judged on one test week.

## 10-day trial of the voiced style (baseline) [planned; 2026-11-08 to 2026-11-17]
Change: Narration, music samples 3 and 4, a new picture every 2-3 s, about 45 s, no credits on the Reel (owner, 8 Nov 2026). The trial itself is the baseline for every test.
Counted: The daily posts of 8-16 Nov 2026 (stories 020-028, 9 posts), at 08:00 Singapore on weekdays and 10:00 at weekends, whatever their format. The 17 Nov post (029) is too young and is not part of the baseline. Extras (stories 900-999, the 20:00 series, including 909) are excluded.
Scored: 27 posts (9 of 9 counted stories).
Baseline locked.

| Score | This period |
| --- | --- |
| Stories scored | 9 |
| Likes per post, all networks (mean / median) | 7.78 / 1 |
| facebook: posts scored | 9 |
| facebook: likes per post (mean / median) | 0.11 / 0 |
| facebook: shares (total, posts with a share) | 0, 0 |
| facebook: shares per 1,000 plays (pooled / median post) | 0 / 0 |
| facebook: plays, median | 4 |
| instagram: posts scored | 9 |
| instagram: likes per post (mean / median) | 7.67 / 1 |
| instagram: shares (total, posts with a share) | 25, 1 |
| instagram: shares per 1,000 reached (pooled / median post) | 11.54 / 0 |
| instagram: reach, median | 118 |
| instagram: skip rate %, mean | 45.5 |
| instagram: average watch s, mean | 16.9 |
| threads: posts scored | 9 |
| threads: likes per post (mean / median) | 0 / 0 |
| threads: shares (total, posts with a share) | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | 0 / 0 |
| threads: views, median | 14 |

Followers (reported; judged only on the 4-week trend):
- facebook: 1 -> 3 (+2) from 2026-11-09 to 2026-11-17; 4-week trend: +9 over 28 days (2026-11-16 to 2026-12-14)
- instagram: 0 -> 1 (+1) from 2026-11-09 to 2026-11-17; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)
- threads: 0 -> 0 (+0) from 2026-11-09 to 2026-11-17; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)

Outlier posts (reported always; one post never decides a test alone): story 021 with 49 likes (over 3 times the median of 1); story 025 with 6 likes (over 3 times the median of 1); story 028 with 10 likes (over 3 times the median of 1).

## Share test: quotable shock-line hook + split-verdict closing (share-test) [ended; 2026-11-19 to 2026-11-28]
Change: Two additions to the narrated-reel skill (SHARE-TEST-2026-11 blocks): (A) the hook is one quotable shock line; (B) the closing question is a split verdict. Topic choice and script structure unchanged.
Counted: Every Reel posted 19-28 Nov whose script was written or rewritten from 18 Nov. 031, 911 and 032 were built earlier and count as 'before'. Daily stories counted by the scoreboard: 033-040 (21-28 Nov; 033-038 scripted 18-19 Nov, 035 re-picked as Leeds at Chelsea on 22 Nov; 039-040 count only if their Reels are built from the scripts rewritten after 18 Nov, which on 23 Nov were drafts in drafts/reels-2026-11-22 and uncommitted hook/question edits; if either goes out on its older script it counts as 'before' and this range is corrected before it is scored). Extras posted in the window under the same rule (912 Bodo/Glimt, 24 Nov; 913 if posted) are reported beside the daily posts from the snapshots and live.json, because the scoreboard keeps 900-999 out. Story range added at the 23 Nov review (the entry had none, so the scoreboard printed 'Nothing to score'); the rule, the change and the bar are unchanged.
Scored: 24 posts (8 of 8 counted stories).

| Score | This test | Baseline (trial 8-16 Nov) | before the change (028-032, 16-20 Nov) |
| --- | --- | --- | --- |
| Stories scored | 8 | 9 | 5 |
| Likes per post, all networks (mean / median) | 10.25 / 3.5 | 7.78 / 1 | 6 / 4 |
| facebook: posts scored | 8 | 9 | 5 |
| facebook: likes per post (mean / median) | 1.13 / 1 | 0.11 / 0 | 2.40 / 1 |
| facebook: shares (total, posts with a share) | 1, 1 | 0, 0 | 0, 0 |
| facebook: shares per 1,000 plays (pooled / median post) | 0.38 / 0 | 0 / 0 | 0 / 0 |
| facebook: plays, median | 249.5 | 4 | 193 |
| instagram: posts scored | 8 | 9 | 5 |
| instagram: likes per post (mean / median) | 9.13 / 2.5 | 7.67 / 1 | 3.60 / 2 |
| instagram: shares (total, posts with a share) | 1, 1 | 25, 1 | 0, 0 |
| instagram: shares per 1,000 reached (pooled / median post) | 0.41 / 0 | 11.54 / 0 | 0 / 0 |
| instagram: reach, median | 127.5 | 118 | 125 |
| instagram: skip rate %, mean | 44.7 | 45.5 | 41.0 |
| instagram: average watch s, mean | 13.4 | 16.9 | 13.7 |
| threads: posts scored | 8 | 9 | 5 |
| threads: likes per post (mean / median) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: shares (total, posts with a share) | 0, 0 | 0, 0 | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: views, median | 6.5 | 14 | 58 |

Followers (reported; judged only on the 4-week trend):
- facebook: 3 -> 7 (+4) from 2026-11-18 to 2026-11-28; 4-week trend: +9 over 28 days (2026-11-16 to 2026-12-14)
- instagram: 1 -> 1 (+0) from 2026-11-18 to 2026-11-28; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)
- threads: 0 -> 0 (+0) from 2026-11-18 to 2026-11-28; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)

Split by format (this period):
| Format | Stories | Likes per post (mean) | Shares (all networks) |
| --- | --- | --- | --- |
| comparison | 3 | 22.33 | 1 |
| legendary-xi | 1 | 4 | 0 |
| regular | 4 | 2.75 | 1 |

Outlier posts (reported always; one post never decides a test alone): story 034 with 18 likes (over 3 times the median of 3.5); story 037 with 46 likes (over 3 times the median of 3.5).

Bar:
Early signs (explain, never decide alone): Instagram reach (median) 127.5 vs 118 (better); skip rate % 44.7 vs 45.5 (better); average watch s 13.4 vs 16.9 (worse)
Verdict (for the master session to confirm; a post over 3 times the median never decides alone): NO MACHINE VERDICT: this bar is written as text, so no part of it was scored here; read it by hand against the figures above.

## Test 1: story pick by feeling (test-1) [postponed; 2026-11-23 to 2026-11-29]
Change: Every daily post (stories, comparisons, quiz) chosen for awe, outrage or an absurd paradox, with a name fans know. The writer tags each story's feeling.
Counted: All 7 daily posts of 23-29 Nov (stories 035-041) at 08:00 (10:00 at weekends), whatever their format. Extras (900-999, the 20:00 series; 909 exists since 9 Nov) do not count.
Scored: 21 posts (7 of 7 counted stories).

| Score | This test | Baseline (trial 8-16 Nov) | the week before (16-22 Nov) |
| --- | --- | --- | --- |
| Stories scored | 7 | 9 | 7 |
| Likes per post, all networks (mean / median) | 9 / 3 | 7.78 / 1 | 7 / 4 |
| facebook: posts scored | 7 | 9 | 7 |
| facebook: likes per post (mean / median) | 0.86 / 1 | 0.11 / 0 | 2.14 / 1 |
| facebook: shares (total, posts with a share) | 1, 1 | 0, 0 | 0, 0 |
| facebook: shares per 1,000 plays (pooled / median post) | 0.60 / 0 | 0 / 0 | 0 / 0 |
| facebook: plays, median | 217 | 4 | 206 |
| instagram: posts scored | 7 | 9 | 7 |
| instagram: likes per post (mean / median) | 8.14 / 2 | 7.67 / 1 | 4.86 / 2 |
| instagram: shares (total, posts with a share) | 0, 0 | 25, 1 | 1, 1 |
| instagram: shares per 1,000 reached (pooled / median post) | 0 / 0 | 11.54 / 0 | 0.73 / 0 |
| instagram: reach, median | 122 | 118 | 127 |
| instagram: skip rate %, mean | 48.3 | 45.5 | 40 |
| instagram: average watch s, mean | 12.7 | 16.9 | 14.1 |
| threads: posts scored | 7 | 9 | 7 |
| threads: likes per post (mean / median) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: shares (total, posts with a share) | 0, 0 | 0, 0 | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: views, median | 7 | 14 | 22 |

Followers (reported; judged only on the 4-week trend):
- facebook: 4 -> 9 (+5) from 2026-11-22 to 2026-11-29; 4-week trend: +9 over 28 days (2026-11-16 to 2026-12-14)
- instagram: 1 -> 1 (+0) from 2026-11-22 to 2026-11-29; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)
- threads: 0 -> 0 (+0) from 2026-11-22 to 2026-11-29; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)

Split by format (this period):
| Format | Stories | Likes per post (mean) | Shares (all networks) |
| --- | --- | --- | --- |
| comparison | 2 | 24.50 | 0 |
| legendary-xi | 1 | 4 | 0 |
| regular | 4 | 2.50 | 1 |

Outlier posts (reported always; one post never decides a test alone): story 037 with 46 likes (over 3 times the median of 3).

Bar:
- likes per post: FAIL: 9 vs 7.78 in the baseline (+16%; bar +30%, needs more than 10.11)
- shares: FAIL: 1 shares from 1 different stories; per 1,000 facebook 0.60 vs 0, instagram 0 vs 11.54, threads 0 vs 0; the bar needs at least 3 shares from 2+ different stories and there are 1 from 1
Early signs (explain, never decide alone): Instagram reach (median) 122 vs 118 (better); skip rate % 48.3 vs 45.5 (worse); average watch s 12.7 vs 16.9 (worse)
Without the outlier post(s) (story 037):
- likes per post: FAIL: 2.83 vs 7.78 in the baseline (-64%; bar +30%, needs more than 10.11)
- shares: FAIL: 1 shares from 1 different stories; per 1,000 facebook 0.68 vs 0, instagram 0 vs 11.54, threads 0 vs 0; the bar needs at least 3 shares from 2+ different stories and there are 1 from 1
Verdict (for the master session to confirm; a post over 3 times the median never decides alone): DROP: misses on every part of the bar.

## Test 2: first 3 seconds (test-2) [postponed; 2026-11-30 to 2026-12-06]
Change: Test 1's change stays in (per the lag rule) unless dropped on 2 Dec. Rotate the opening line by day: a true 'most/only' fact, the result first, or a question (2-3 days each). Each story carries an `opening` tag.
Counted: All 7 daily posts of 30 Nov - 6 Dec (stories 042-048), whatever their format. Confirmed at the 16 Nov review against the story files: 042 dated 30 Nov to 048 dated 6 Dec, one a day, no gaps. Extras (900-999, the 20:00 series; 909 exists since 9 Nov) do not count.
Scored: 6 posts (2 of 7 counted stories; not posted yet (or not in any snapshot): 044, 045, 046, 047, 048).

| Score | This test | Baseline (trial 8-16 Nov) | the week before (23-29 Nov, test 1) |
| --- | --- | --- | --- |
| Stories scored | 2 | 9 | 7 |
| Likes per post, all networks (mean / median) | 3 / 3 | 7.78 / 1 | 9 / 3 |
| facebook: posts scored | 2 | 9 | 7 |
| facebook: likes per post (mean / median) | 2.50 / 2.5 | 0.11 / 0 | 0.86 / 1 |
| facebook: shares (total, posts with a share) | 0, 0 | 0, 0 | 1, 1 |
| facebook: shares per 1,000 plays (pooled / median post) | 0 / 0 | 0 / 0 | 0.60 / 0 |
| facebook: plays, median | 204 | 4 | 217 |
| instagram: posts scored | 2 | 9 | 7 |
| instagram: likes per post (mean / median) | 0.50 / 0.5 | 7.67 / 1 | 8.14 / 2 |
| instagram: shares (total, posts with a share) | 0, 0 | 25, 1 | 0, 0 |
| instagram: shares per 1,000 reached (pooled / median post) | 0 / 0 | 11.54 / 0 | 0 / 0 |
| instagram: reach, median | 122.5 | 118 | 122 |
| instagram: skip rate %, mean | 44.0 | 45.5 | 48.3 |
| instagram: average watch s, mean | 12.1 | 16.9 | 12.7 |
| threads: posts scored | 2 | 9 | 7 |
| threads: likes per post (mean / median) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: shares (total, posts with a share) | 0, 0 | 0, 0 | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: views, median | 47 | 14 | 7 |

Followers (reported; judged only on the 4-week trend):
- facebook: 9 -> 11 (+2) from 2026-11-29 to 2026-12-06; 4-week trend: +9 over 28 days (2026-11-16 to 2026-12-14)
- instagram: 1 -> 1 (+0) from 2026-11-29 to 2026-12-06; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)
- threads: 0 -> 0 (+0) from 2026-11-29 to 2026-12-06; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)

Split by format (this period):
| Format | Stories | Likes per post (mean) | Shares (all networks) |
| --- | --- | --- | --- |
| comparison | 1 | 5 | 0 |
| regular | 1 | 1 | 0 |

Outlier posts (reported always; one post never decides a test alone): none.

Verdict: NOT ENOUGH DATA (scored 2 of 7 counted stories; not posted yet (or not in any snapshot): 044, 045, 046, 047, 048).

## Test 3: Threads text takes (test-3) [postponed; 2026-12-07 to 2026-12-13]
Change: Threads only: one short text take a day on that day's football news, one topic tag, each with a fact-check entry; card posts continue. Facebook and Instagram stay as controls.
Counted: Threads posts of 7-13 Dec: the 7 daily card posts (stories 049-055) and the daily text takes (Threads posts with no story number, posted inside the week). Checked at the 16 Nov review: 049 (7 Dec) to 054 (12 Dec) exist with the right dates; 055 (13 Dec) is not written yet, so confirm it when built and correct this entry before 7 Dec. Instagram and Facebook are shown only as controls.
Scored: 1 posts (1 of 7 counted stories; not posted yet (or not in any snapshot): 049, 050, 051, 053, 055; posted but no score at the scoring age yet: 054).
  not scored: threads 18361612942171558 (story 54): too young (41.7 h at the latest snapshot)

| Score | This test | Baseline (trial 8-16 Nov) | the week before (30 Nov - 6 Dec) |
| --- | --- | --- | --- |
| Stories scored | 1 | 9 | 2 |
| Likes per post, all networks (mean / median) | 0 / 0 | 7.78 / 1 | 0 / 0 |
| threads: posts scored | 1 | 9 | 2 |
| threads: likes per post (mean / median) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: shares (total, posts with a share) | 0, 0 | 0, 0 | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: views, median | 13 | 14 | 47 |
(previous period: not posted yet (or not in any snapshot): 044, 045, 046, 047, 048)

Followers (reported; judged only on the 4-week trend):
- facebook: 11 -> 12 (+1) from 2026-12-06 to 2026-12-13; 4-week trend: +9 over 28 days (2026-11-16 to 2026-12-14)
- instagram: 1 -> 1 (+0) from 2026-12-06 to 2026-12-13; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)
- threads: 0 -> 0 (+0) from 2026-12-06 to 2026-12-13; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)

Split by format (this period):
| Format | Stories | Likes per post (mean) | Shares (all networks) |
| --- | --- | --- | --- |
| comparison | 1 | 0 | 0 |

Outlier posts (reported always; one post never decides a test alone): none.

Verdict: NOT ENOUGH DATA (scored 1 of 7 counted stories; not posted yet (or not in any snapshot): 049, 050, 051, 053, 055; posted but no score at the scoring age yet: 054).

## Test 4: Countdown to Boxing Day (test-4) [planned; 2026-12-17 to 2026-12-26]
Change: 'Day 1/10' to 'Day 10/10' countdown to Boxing Day on the 10 daily stories. Comparisons and the quiz pause for those 10 days. The one 10-day test (an exception to Monday-Sunday).
Counted: All 10 daily posts of 17-26 Dec. The numbers 059-068 assume one story a day with no gaps from 020 on 8 Nov; at the 7 Dec review they were already wrong (most dailies since 2 Dec carry new numbers 070-079, 052 and 054 kept theirs, and no story is dated after 15 Dec yet; the compare window 049-058 is wrong too, as 049, 050, 051, 053, 055 and 057 are drafts), so confirm them against the story files when the countdown is built, and correct this entry before 17 Dec. Extras (900-999, the 20:00 series; 909 exists since 9 Nov) do not count.
Scored: 0 posts (0 of 10 counted stories; not posted yet (or not in any snapshot): 060, 061, 062, 063, 064, 065, 066, 067, 068, 069).

| Score | This test | Baseline (trial 8-16 Nov) | the 10 days before (7-16 Dec: 075, 076, 079, 052, 077, 054, 078, 056, 080, 059) |
| --- | --- | --- | --- |
| Stories scored | no data | 9 | 5 |
| Likes per post, all networks (mean / median) | no data | 7.78 / 1 | 1.60 / 2 |
| facebook: posts scored | no data | 9 | 5 |
| facebook: likes per post (mean / median) | no data | 0.11 / 0 | 0.80 / 1 |
| facebook: shares (total, posts with a share) | no data | 0, 0 | 0, 0 |
| facebook: shares per 1,000 plays (pooled / median post) | no data | 0 / 0 | 0 / 0 |
| facebook: plays, median | no data | 4 | 212 |
| instagram: posts scored | no data | 9 | 5 |
| instagram: likes per post (mean / median) | no data | 7.67 / 1 | 0.80 / 1 |
| instagram: shares (total, posts with a share) | no data | 25, 1 | 0, 0 |
| instagram: shares per 1,000 reached (pooled / median post) | no data | 11.54 / 0 | 0 / 0 |
| instagram: reach, median | no data | 118 | 113 |
| instagram: skip rate %, mean | no data | 45.5 | 43.7 |
| instagram: average watch s, mean | no data | 16.9 | 13.2 |
| threads: posts scored | no data | 9 | 5 |
| threads: likes per post (mean / median) | no data | 0 / 0 | 0 / 0 |
| threads: shares (total, posts with a share) | no data | 0, 0 | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | no data | 0 / 0 | 0 / 0 |
| threads: views, median | no data | 14 | 13 |
(previous period: not posted yet (or not in any snapshot): 056, 080, 059; posted but no score at the scoring age yet: 054, 078)

Followers (reported; judged only on the 4-week trend):
- facebook: no change readable yet; 4-week trend: +9 over 28 days (2026-11-16 to 2026-12-14)
- instagram: no change readable yet; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)
- threads: no change readable yet; 4-week trend: +0 over 28 days (2026-11-16 to 2026-12-14)

Outlier posts (reported always; one post never decides a test alone): none.

Verdict: NOT STARTED (the test begins 2026-12-17).

## Test 5: re-test the best kept change (test-5) [planned; dates not set]
Change: Re-test the best kept change against the newest idea from the weekly research (January 2027). Stops us keeping something that only worked once.
Not scheduled yet: no counted stories in the register. Nothing to score.
```

## Helper script output (`python3 /tmp/an14/run.py`)
```
== THIS WEEK 7-13 Dec scored [75, 76, 79, 52, 77] young/none [(54, {'instagram': 41.7, 'facebook': 41.7, 'threads': 41.7}), (78, {'instagram': 17.7, 'facebook': 17.7, 'threads': 17.7})]
 likes {75: 1, 76: 0, 79: 2, 52: 2, 77: 3} mean 1.6 median 2  >3x median: []
  instagram shares 0 / 563 reached = 0.0 | posts with share [] | likes mean 0.8
  facebook shares 0 / 1257 plays = 0.0 | posts with share [] | likes mean 0.8
  threads shares 0 / 84 views = 0.0 | posts with share [] | likes mean 0
  IG likes per 1000 reached 7.1 ( 4 / 563 )
  IG reach median 113 skip mean 43.7 watch mean 13.25
  ages (snap,h): {75: ('2026-12-10', 66.7), 76: ('2026-12-11', 68.5), 79: ('2026-12-12', 69.7), 52: ('2026-12-13', 68.4), 77: ('2026-12-14', 67.7)}
== WEEK 30 Nov-6 Dec scored [42, 43, 70, 71, 72, 73, 74] young/none []
 likes {42: 1, 43: 5, 70: 5, 71: 6, 72: 2, 73: 1, 74: 1} mean 3 median 2  >3x median: []
  instagram shares 12 / 1062 reached = 11.3 | posts with share [70] | likes mean 1.43
  facebook shares 1 / 1550 plays = 0.65 | posts with share [72] | likes mean 1.43
  threads shares 0 / 188 views = 0.0 | posts with share [] | likes mean 0.14
  IG likes per 1000 reached 9.42 ( 10 / 1062 )
  IG reach median 123 skip mean 42.6 watch mean 11.72
  ages (snap,h): {42: ('2026-12-03', 76.6), 43: ('2026-12-03', 52.6), 70: ('2026-12-04', 53.7), 71: ('2026-12-05', 62.0), 72: ('2026-12-06', 62.2), 73: ('2026-12-08', 62.6), 74: ('2026-12-09', 62.2)}
== WEEK 23-29 Nov scored [35, 36, 37, 38, 39, 40, 41] young/none []
 likes {35: 3, 36: 1, 37: 46, 38: 6, 39: 4, 40: 3, 41: 0} mean 9 median 3  >3x median: [37]
  instagram shares 0 / 1945 reached = 0.0 | posts with share [] | likes mean 8.14
  facebook shares 1 / 1670 plays = 0.6 | posts with share [35] | likes mean 0.86
  threads shares 0 / 83 views = 0.0 | posts with share [] | likes mean 0
  IG likes per 1000 reached 29.31 ( 57 / 1945 )
  IG reach median 122 skip mean 48.3 watch mean 12.66
  ages (snap,h): {35: ('2026-11-25', 60.6), 36: ('2026-11-26', 62.7), 37: ('2026-11-27', 62.7), 38: ('2026-11-28', 61.9), 39: ('2026-11-29', 61.9), 40: ('2026-12-01', 58.5), 41: ('2026-12-02', 69.4)}
== BASELINE scored [20, 21, 22, 23, 24, 25, 26, 27, 28] young/none []
 likes {20: 1, 21: 49, 22: 0, 23: 1, 24: 2, 25: 6, 26: 0, 27: 1, 28: 10} mean 7.78 median 1  >3x median: [21, 25, 28]
  instagram shares 25 / 2166 reached = 11.54 | posts with share [21] | likes mean 7.67
  facebook shares 0 / 659 plays = 0.0 | posts with share [] | likes mean 0.11
  threads shares 0 / 234 views = 0.0 | posts with share [] | likes mean 0
  IG likes per 1000 reached 31.86 ( 69 / 2166 )
  IG reach median 118 skip mean 45.5 watch mean 16.97
  ages (snap,h): {20: ('2026-11-10', 59.3), 21: ('2026-11-11', 60.4), 22: ('2026-11-12', 61.5), 23: ('2026-11-13', 60.8), 24: ('2026-11-14', 59.9), 25: ('2026-11-15', 60.5), 26: ('2026-11-16', 58.4), 27: ('2026-11-17', 60.1), 28: ('2026-11-18', 61.6)}
== Test4 compare 7-16 Dec scored [75, 76, 79, 52, 77] young/none [(54, {'instagram': 41.7, 'facebook': 41.7, 'threads': 41.7}), (78, {'instagram': 17.7, 'facebook': 17.7, 'threads': 17.7}), (56, {'instagram': None, 'facebook': None, 'threads': None}), (80, {'instagram': None, 'facebook': None, 'threads': None}), (59, {'instagram': None, 'facebook': None, 'threads': None})]
 likes {75: 1, 76: 0, 79: 2, 52: 2, 77: 3} mean 1.6 median 2  >3x median: []
  instagram shares 0 / 563 reached = 0.0 | posts with share [] | likes mean 0.8
  facebook shares 0 / 1257 plays = 0.0 | posts with share [] | likes mean 0.8
  threads shares 0 / 84 views = 0.0 | posts with share [] | likes mean 0
  IG likes per 1000 reached 7.1 ( 4 / 563 )
  IG reach median 113 skip mean 43.7 watch mean 13.25
  ages (snap,h): {75: ('2026-12-10', 66.7), 76: ('2026-12-11', 68.5), 79: ('2026-12-12', 69.7), 52: ('2026-12-13', 68.4), 77: ('2026-12-14', 67.7)}
```

## live.json follower changes (first reading of each new value; from the 158 reflog versions)
```
2026-11-11T12:39 IG 0 TT 0 YT 3 Th 0
2026-11-12T12:05 IG 0 TT 0 YT 5 Th 0
2026-11-13T23:58 IG 0 TT 0 YT 6 Th 0
2026-11-15T14:56 IG 1 TT 0 YT 6 Th 0
2026-11-17T00:55 IG 1 TT 0 YT 8 Th 0
2026-11-20T00:56 IG 1 TT 0 YT 10 Th 0
2026-11-21T00:00 IG 1 TT 0 YT 14 Th 0
2026-11-21T17:01 IG 1 TT 0 YT 15 Th 0
2026-11-22T14:47 IG 1 TT 0 YT 16 Th 0
2026-11-24T00:56 IG 1 TT 0 YT 18 Th 0
2026-11-27T00:58 IG 1 TT 0 YT 19 Th 0
2026-11-28T00:11 IG 1 TT 0 YT 21 Th 0
2026-11-30T00:56 IG 1 TT 0 YT 23 Th 0
2026-12-05T02:07 IG 1 TT 0 YT 24 Th 0
2026-12-08T00:57 IG 1 TT 0 YT 25 Th 0
2026-12-10T00:59 IG 1 TT 2 YT 25 Th 0
2026-12-11T00:59 IG 1 TT 2 YT 27 Th 0
2026-12-12T18:17 IG 1 TT 2 YT 28 Th 0
2026-12-14T00:54 IG 2 TT 2 YT 29 Th 0
```

## Helper scripts (verbatim)
`/tmp/an14/per_post.py` is last week's `/tmp/an7/per_post.py` (in drafts/review-2026-12-07/numbers.md) with `/tmp/an7` changed to `/tmp/an14`; nothing else.
### /tmp/an14/run.py
```python
import sys; sys.path.insert(0,'/tmp/an14')
from per_post import *
import statistics as st
live=json.load(open('/tmp/an14/live.json'))
tt={p['story']:p for p in live['networks']['tiktok']['posts']}
yt={p['story']:p for p in live['networks']['youtube']['posts']}
liveread=ts(live['read_at'])
def grp(label,stories):
    R={s:{n:score(n,s) for n in('instagram','facebook','threads')} for s in stories}
    ok=[s for s in stories if all(R[s][n] and not R[s][n].get('young') for n in R[s])]
    young=[(s,{n:(round(R[s][n]['age'],1) if R[s][n] else None) for n in R[s]}) for s in stories if s not in ok]
    L={s:sum(R[s][n]['likes'] or 0 for n in R[s]) for s in ok}
    print('==',label,'scored',ok,'young/none',young)
    if not ok: return
    l=list(L.values()); print(' likes',L,'mean',round(st.mean(l),2),'median',st.median(l),' >3x median:',[s for s in ok if L[s]>3*st.median(l)])
    for n,k in(('instagram','reached'),('facebook','plays'),('threads','views')):
        sh=sum(R[s][n]['shares'] or 0 for s in ok); dn=sum(R[s][n]['denom'] or 0 for s in ok)
        print(' ',n,'shares',sh,'/',dn,k,'=',round(1000*sh/dn,2) if dn else None,'| posts with share',[s for s in ok if (R[s][n]['shares'] or 0)>0],'| likes mean',round(st.mean(R[s][n]['likes'] or 0 for s in ok),2))
    lk=sum(R[s]['instagram']['likes'] or 0 for s in ok); rc=sum(R[s]['instagram']['reach'] for s in ok)
    print('  IG likes per 1000 reached',round(1000*lk/rc,2),'(',lk,'/',rc,')')
    print('  IG reach median',st.median(R[s]['instagram']['reach'] for s in ok),'skip mean',round(st.mean(R[s]['instagram']['skip'] for s in ok),1),'watch mean',round(st.mean(R[s]['instagram']['watch'] for s in ok),2))
    print('  ages (snap,h):',{s:(R[s]['instagram']['snap'],round(R[s]['instagram']['age'],1)) for s in ok})
grp('THIS WEEK 7-13 Dec',[75,76,79,52,77,54,78])
grp('WEEK 30 Nov-6 Dec',[42,43,70,71,72,73,74])
grp('WEEK 23-29 Nov',list(range(35,42)))
grp('BASELINE',list(range(20,29)))
grp('Test4 compare 7-16 Dec',[75,76,79,52,77,54,78,56,80,59])
```
### /tmp/an14/table.py
```python
import sys; sys.path.insert(0,'/tmp/an14')
from per_post import *
live=json.load(open('/tmp/an14/live.json'))
tt={p['story']:p for p in live['networks']['tiktok']['posts']}
yt={p['story']:p for p in live['networks']['youtube']['posts']}
liveread=ts(live['read_at'])
names={73:'Gignac',74:'Morocco 0-0 Spain',75:'Gattuso',76:'Platini Tokyo',79:'Rossi',52:'Benzema v Salah',77:'Schick',54:'Beckham Greece',78:'Rome derby 1999',56:'Cameroon v Argentina'}
print('| Story | Posted (UTC) | Meta age [snap] | IG reach / likes / shares / saves / skip / watch | FB plays / reactions / shares | Threads views / likes | TikTok views / likes / shares | YouTube views / likes | live.json age |')
print('|---|---|---|---|---|---|---|---|---|')
for s in [73,74,75,76,79,52,77,54,78,56]:
    ig,fb,th=score('instagram',s),score('facebook',s),score('threads',s)
    if not ig: print(f'| {s} {names[s]} | no snapshot row yet |'); 
    else:
        posted=dt.datetime.utcfromtimestamp(ig['posted']).strftime('%d %b %H:%M')
        f=lambda x:f'{x:,}'
        igc=f"{f(ig['reach'])} / {ig['likes']} / {ig['shares']} / {ig['saves']} / {ig['skip']}% / {ig['watch']:.1f} s"
        fbc=f"{f(fb['denom'])} / {fb['likes']} / {fb['shares']}" if fb else 'n/a'
        thc=f"{th['views']} / {th['likes']}"+(f" / shares {th['shares']}" if th and th['shares'] else '') if th else 'n/a'
        t=tt.get(s); y=yt.get(s)
        tc=f"{t['views']} / {t['likes']} / {t['shares']}" if t else 'n/a'
        yc=f"{y['views']:,} / {y['likes']}" if y else 'n/a'
        print(f"| {s} {names[s]} | {posted} | {ig['age']:.1f} h{' (too young)' if ig.get('young') else ''} [{ig['snap']}] | {igc} | {fbc} | {thc} | {tc} | {yc} | {(liveread-ig['posted'])/H:.0f} h |")
```
### /tmp/an14/fmt.py
```python
import sys; sys.path.insert(0,'/tmp/an14')
from per_post import *
import statistics as st
live=json.load(open('/tmp/an14/live.json'))
tt={p['story']:p for p in live['networks']['tiktok']['posts']}
fm={75:'regular',76:'regular',79:'regular',52:'comparison',77:'regular',54:'legendary-xi',78:'regular',73:'regular',74:'regular',42:'regular',43:'comparison',70:'regular',71:'regular',72:'regular'}
def run(label,stories):
    print('--',label)
    for f in ('regular','comparison','legendary-xi'):
        ss=[s for s in stories if fm[s]==f]
        if not ss: continue
        R={s:{n:score(n,s) for n in('instagram','facebook','threads')} for s in ss}
        ok=[s for s in ss if all(not R[s][n].get('young') for n in R[s])]
        L={s:sum(R[s][n]['likes'] or 0 for n in R[s]) for s in ok}
        sh=sum((R[s][n]['shares'] or 0) for s in ok for n in R[s])
        tk=sum(tt[s]['shares'] for s in ok if s in tt)
        print(f,'scored',L,'mean',round(st.mean(L.values()),2) if L else None,'Meta shares',sh,'TikTok shares',tk,'| not scored (young)',[s for s in ss if s not in ok])
run('THIS WEEK 7-13 Dec',[75,76,79,52,77,54,78])
run('WEEK 30 Nov-6 Dec',[42,43,70,71,72,73,74])
```
