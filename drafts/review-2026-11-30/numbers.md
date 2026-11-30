# Numbers for the weekly review, 30 Nov 2026 (week 23-29 Nov = daily stories 035-041)

Analyst, read-only. Nothing edited in docs/growth-log.md, data/experiments.json, data/eval-log.json or data/metrics.
Read times: scoreboard 2026-11-30T04:42:40Z; live.json (live-stats branch) read_at 2026-11-30T04:37:05Z; sent.json at
commit 5b1c035 (30 Nov 02:46Z). Helper scripts (read the files, add nothing by hand): /tmp/an/per_post.py,
/tmp/an/agg2.py, /tmp/an/table.py (run as `python3 /tmp/an/agg2.py`). Their numbers match the scoreboard where both
print the same thing (week 12 / 4, week before 7 / 4, trial 7.78 / 1, share test 11.29 / 4, before 6 / 4).

## 1. Snapshots
Command: `ls data/metrics/`, `git fetch && git log origin/main --format='%h %ad %s' -- data/metrics`.
- 21 snapshots, 2026-11-09 to 2026-11-29. Scoreboard: "No missing days between the first and latest snapshot."
  23-29 Nov all present (read 15:41, 15:31, 15:18, 14:43, 14:41, 13:52, 13:57 UTC, i.e. 21:41-23:41 SGT, again 8-10 h
  after the 13:00 SGT the plan says). No catch-up run needed.
- **2026-11-30.json has NOT appeared** (checked 04:44Z; latest origin/main metrics commit is 24b266b, 29 Nov 13:58Z).
  Timing note: 040 was posted at 06:04Z, not 02:00Z (see section 10), so it is 48 h old only at 06:04Z on 30 Nov. The 30 Nov
  snapshot (about 14:00Z at the recent pace) will have it at about 56 h. Nothing in this file uses 040 or 041 at 48 h.

## 2. Scoreboard (`npm run scoreboard`, read 2026-11-30T04:42:40Z), share-test table
Share test (running, 19-28 Nov). Scored 21 posts, 7 of 8 counted stories (033-039); 040 not scored (too young, 31.9 h at latest snapshot). Verdict printed: "NOT ENOUGH DATA".

| Score | This test (033-040, 7 scored) | Baseline (trial 020-028) | Before (028-032) |
|---|---|---|---|
| Stories scored | 7 | 9 | 5 |
| Likes per post all networks, mean / median | 11.29 / 4 | 7.78 / 1 | 6 / 4 |
| FB likes mean / median | 1.14 / 1 | 0.11 / 0 | 2.40 / 1 |
| FB shares (total, posts with a share) | 1, 1 | 0, 0 | 0, 0 |
| FB shares per 1,000 plays (pooled / median) | 0.44 / 0 | 0 / 0 | 0 / 0 |
| FB plays median | 249 | 4 | 193 |
| IG likes mean / median | 10.14 / 3 | 7.67 / 1 | 3.60 / 2 |
| IG shares (total, posts with share) | 1, 1 | 25, 1 | 0, 0 |
| IG shares per 1,000 reached (pooled / median) | 0.43 / 0 | 11.54 / 0 | 0 / 0 |
| IG reach median | 127 | 118 | 125 |
| IG skip mean | 44.3% | 45.5% | 41.0% |
| IG avg watch mean | 13.8 s | 16.9 s | 13.7 s |
| Threads likes mean/median | 0 / 0 | 0 / 0 | 0 / 0 |
| Threads shares | 0, 0 | 0, 0 | 0, 0 |
| Threads views median | 7 | 14 | 58 |

Followers (scoreboard): FB 3 -> 7 (+4, 18 to 28 Nov), IG +0, Threads +0; 4-week trend so far FB +8, IG +1, Threads +0 over 20 days (9-29 Nov).
Split by format (printed): comparison 2 stories, 32 likes mean, 1 share; legendary-xi 1, 4, 0; regular 4, 2.75, 1.
Outliers printed: 034 (18 likes) and 037 (46 likes), each over 3x the median of 4.

Other things the scoreboard printed that matter:
- **Test 1 (feeling picks, 23-29 Nov) is shown as status "postponed"** in the register, though its counted stories 035-041 are
  the week being reviewed. Its table: 5 of 7 scored (040, 041 too young). Flag for the master session: the status
  and the printed label disagree with what was run.
- Test 2 (first 3 seconds, 30 Nov-6 Dec): planned, 0 scored. Test 3 starts 7 Dec; its entry says 055 is "not written yet" but
  `src/content/stories/055-zico-v-messi-13-december.mdx` is now in the working tree (untracked); confirm and correct before 7 Dec.
- Test 4 numbering 059-068 is also still unconfirmed ("confirm them against the story files when built").

## 3. Week 23-29 Nov (035-041), scored at 48 h
Command: `npm run scoreboard` "Test 1" table, and `python3 /tmp/an/agg2.py` / per_post.py (first snapshot at least 48 h after the
post's own `at` in data/sent.json). 035-039 are scored (read 25-29 Nov, age 60.6-62.7 h). **040 (31.9 h at the latest snapshot) and
041 (11.9 h) are not 48 h old: not scored.** Week before = 028-034 (7 of 7 scored). Baseline = trial 020-028.

| | Week 23-29 Nov (035-039, 5 of 7) | Week 16-22 Nov (028-034, 7) | Baseline (020-028) |
|---|---|---|---|
| Likes per post, all networks, mean / median | 12 / 4 (total 60; per story 3, 1, 46, 6, 4) | 7 / 4 (total 49; 10, 1, 1, 14, 4, 1, 18) | 7.78 / 1 |
| FB reactions mean / median | 1 / 1 | 2.14 / 1 | 0.11 / 0 |
| IG likes mean / median | 11 / 3 | 4.86 / 2 | 7.67 / 1 |
| Threads likes | 0 / 0 | 0 / 0 | 0 / 0 |
| IG shares per 1,000 reached | 0 (0 / 1,697) | 0.73 (1 / 1,375, 034) | 11.54 (25 / 2,166, all 021) |
| FB shares per 1,000 plays | 0.89 (1 / 1,119, 035) | 0 (0 / 2,442) | 0 (0 / 459) |
| Threads reposts + shares per 1,000 views | 0 (0 / 61) | 0 (0 / 269) | 0 (0 / 234) |
| IG reach median | 122 | 127 | 118 |
| IG skip mean | 47.0% | 40.0% | 45.5% |
| IG avg watch mean | 13.3 s | 14.1 s | 16.9 s |
| FB plays median | 215 | 206 | 4 |
| Threads views median | 7 | 22 | 14 |

Reading, numbers only: the mean (12) is almost all 037's 46 likes (without 037 the other four have mean 3.5, median 3). The
median is the same as the week before (4). Skip is 7 points worse than the week before, watch time 0.8 s shorter. Shares: one
Facebook share (035), no IG or Threads share. Likes on Threads stayed 0; Threads views fell (median 22 to 7, 040's is 1).
Not 48 h old yet (for the record, read 29 Nov 13:57Z): 040 = IG reach 128 / 2 likes / 0 shares / 47.3% skip / 10.6 s; FB 334 plays / 1 reaction; Threads 1 view.
041 = IG reach 120 / 0 likes / 55.8% skip / 11.6 s; FB 214 plays / 0; Threads 21 views.

## 4. Followers (snapshots read ~13:00-16:00 UTC; YouTube/TikTok from live.json only)
Command: `python3` loop over `data/metrics/*.json` (`facebook.followers`, `instagram.followers`, `threads.followers`).

| Network | 9 Nov (08:31Z) | 16 Nov | 22 Nov | 29 Nov | Change 9-16 | 16-22 | 22-29 | 9-29 (20 d) |
|---|---|---|---|---|---|---|---|---|
| Facebook (page_likes the same) | 1 | 3 | 4 | 9 | +2 | +1 | +5 | +8 |
| Instagram | 0 | 1 | 1 | 1 | +1 | +0 | +0 | +1 |
| Threads | 0 | 0 | 0 | 0 | +0 | +0 | +0 | +0 |

FB steps within the week: 4 (22 Nov) -> 6 (23 Nov) -> 6 -> 6 -> 6 -> 7 (27 Nov) -> 7 -> 9 (29 Nov). So +2 on the 23 Nov read, +1, +2.
The 23 Nov read follows 035's late post and the 29 Nov read follows 040's late post; followers alone cannot show a cause.
YouTube 23 and TikTok 0, from live.json (read 30 Nov 04:37Z). The 23 Nov growth-log gave YouTube 16 / TikTok 0 (23 Nov), so YouTube
+7 in the week, TikTok +0 (TikTok count is the public count, unreliable). The live-stats branch history only goes back to 30 Nov [Corrected after growth-verifier, 30 Nov: the local reflog of origin/live-stats holds older live.json versions; YouTube 6 (15 Nov), 8 (17 Nov), 16 (22-23 Nov), 18 (24 Nov), 21 (28 Nov), 23 (30 Nov).]
03:18Z (the branch was recreated), so no earlier YouTube or TikTok follower history exists to compute 9 Nov or 16 Nov changes
(`git log origin/live-stats` shows a single starting commit on 30 Nov). The 4-week trend (9 Nov to 7 Dec) is first readable on 7 Dec; at 20 days FB +8, IG +1, Threads +0.

## 5. By format (story-file `series`/title; no `format` frontmatter field exists)
Command: grep of `series:` in `src/content/stories/03[3-9]*`, `04[0-3]*`; scoreboard "Split by format".
- Regular: 033, 035, 036, 038 (and 041, 042). Series null.
- "On this day" comparison (series "On this day"): 034, 037, 040, 043.
- Legendary XI: 039 Celtic's Lisbon Lions (scoreboard classes it legendary-xi; no other Legendary XI in the window).
- Quiz: none in 23-29 Nov (the planned Modric quiz was cancelled and parked as 899).

Likes per story at 48 h (scored): regular 035 = 3, 036 = 1, 038 = 6 (mean 3.33); comparison 037 = 46; Legendary XI 039 = 4. Scoreboard
"Test 1" split: comparison 1 story / 46 mean / 0 shares; legendary-xi 1 / 4 / 0; regular 3 / 3.33 / 1 share. Share-test split (033-039): comparison 2 (034 = 18, 037 = 46)
mean 32, 1 share; regular 4 (033, 035, 036, 038) mean 2.75, 1 share; legendary-xi 1, 4. Comparisons led in both weeks (week before: 034 = 18);
2 stories in 2 weeks; far too small to call a format effect. 040 (comparison) and 041 (regular) not scored.

## 6. Per-post table, 033-041 (extras 912/913 not posted)
IG, FB, Threads at the 48 h read (034-039, 033) or the latest read for 040 and 041 (read 29 Nov 13:57Z, ages 31.9 h and 11.9 h; marked *).
TikTok and YouTube: live.json read 30 Nov 04:37Z, lifetime counts, age given in the last column (so older posts have had longer).
IG cell = reach / likes / shares / saves / skip / avg watch. FB cell = plays / reactions / shares. TikTok = views / likes / shares. YouTube = views / likes.
Command: `python3 /tmp/an/table.py`.

| Story | Posted (UTC) | Meta read age | IG | FB | Threads views | TikTok | YouTube | live.json age |
|---|---|---|---|---|---|---|---|---|
| 033 Trautmann | 21 Nov 02:02 | 61.6 h | 127 / 1 / 0 / 0 / 45.2% / 12.2 s | 264 / 0 / 0 | 5 | 593 / 26 / 2 | 819 / 11 | 219 h |
| 034 Defoe v Giroud | 22 Nov 02:02 | 61.5 h | 512 / 15 / 1 / 4 / 29.7% / 17.7 s | 899 / 3 / 0 | 13 | 334 / 8 / 0 | 1,259 / 14 | 195 h |
| 035 Leeds at Chelsea | 23 Nov 02:43 (late) | 60.6 h | 118 / 2 / 0 / 0 / 49.6% / 8.8 s | 215 / 1 / 1 | 3 | 368 / 20 / 0 | 442 / 2 | 170 h |
| 036 93:20 | 24 Nov 00:03 | 62.7 h | 128 / 0 / 0 / 0 / 54.3% / 16.8 s | 208 / 1 / 0 | 26 | 344 / 5 / 0 | 362 / 2 | 149 h |
| 037 Best v Maradona | 25 Nov 00:03 | 62.6 h | 1,209 / 46 / 0 / 1 / 33% / 18.2 s | 197 / 0 / 0 | 6 | 112 / 10 / 0 | 1,010 / 14 | 125 h |
| 038 George Weah | 26 Nov 00:02 | 61.8 h | 120 / 4 / 0 / 0 / 41.7% / 14.4 s | 249 / 2 / 0 | 7 | 465 / 10 / 1 | 1,216 / 19 | 101 h |
| 039 Lisbon Lions | 27 Nov 00:02 | 61.9 h | 122 / 3 / 0 / 0 / 56.6% / 8.2 s | 250 / 1 / 0 | 19 | 100 / 4 / 0 | 312 / 4 | 77 h |
| 040 Riquelme v Ronaldinho | 28 Nov 06:04 (4 h late) | 31.9 h* | 128 / 2 / 0 / 0 / 47.3% / 10.6 s | 334 / 1 / 0 | 1 | 530 / 9 / 1 | 604 / 15 | 47 h |
| 041 Camp Nou 1999 | 29 Nov 02:02 | 11.9 h* | 120 / 0 / 0 / 0 / 55.8% / 11.6 s | 214 / 0 / 0 | 21 | 118 / 4 / 1 | 1,077 / 12 | 27 h |
| 912 Bodo/Glimt (extra) | not posted | | | | | | | |
| 913 | not posted | | | | | | | |

(042 posted 30 Nov 00:02Z: live.json shows IG 129 views, TikTok 12, YouTube 47, Threads 36, no scores yet.)
912 is absent from sent.json and from live.json (`assets/reels/912-bodo-glimt.mp4` exists, untracked); 913 has no story file. Neither was posted in the window. The last extra posted was 911 (19 Nov).

Early signs in words: Instagram reach sat at 118-128 on every post except 034 (512) and 037 (1,209), whatever the skip rate (33% for 037,
but also 54.3% for 036 at 128; 036 had a 16.8 s watch yet 128 reach). Skip rate rose through the week (49.6, 54.3, 33, 41.7, 56.6,
47.3, 55.8; week mean 47.0 vs 40.0 the week before). The two posts that broke out are both "on this day" comparisons whose first line is a
"X never won... Y was never allowed..." contrast (034, 037), both with the lowest skips (29.7, 33). Average watch ranged 8.2 s (039) to 18.2 s (037). FB average watch 2.3-9.2 s
(039 lowest, 038 highest). TikTok views 100-593; low for 037 (112) and 039 (100) even though 037 was the IG outlier, so IG breakouts did not carry over.

## 7. Share-test interim read (no verdict; decision 2 Dec)
Register bar: main = shares per 1,000 reached above trial; guardrails IG watch >= 12.4 s, IG skip <= 46.7%, views >= trial medians
(IG reach 121.5, YouTube 1,134, TikTok 346.5). Commands: `python3 /tmp/an/agg2.py`; live.json for TikTok/YouTube.
All three cuts are 033-039 (040 not 48 h).

| | All 033-039 (7) | Without 033 and 036 (034, 035, 037, 038, 039; 5) | Only 033 and 036 (2) | Trial 020-028 | Before 028-032 |
|---|---|---|---|---|---|
| Likes mean / median (all networks) | 11.29 / 4 | 15.40 / 6 | 1.00 / 1 | 7.78 / 1 | 6 / 4 |
| IG shares per 1,000 reached | 0.43 (1 / 2,336) | 0.48 (1 / 2,081) | 0 (0 / 255) | 11.54 (25 / 2,166) | 0 (0 / 736) |
| FB shares per 1,000 plays | 0.44 (1 / 2,282) | 0.55 (1 / 1,810) | 0 (0 / 472) | 0 | 0 |
| Threads shares per 1,000 views | 0 (0 / 79) | 0 (0 / 48) | 0 (0 / 31) | 0 | 0 |
| Shares, Meta networks (total, posts) | 2 shares, 2 posts (034 IG, 035 FB) | same 2, 2 posts | 0 | 25 shares, 1 post (021) | 0 |
| IG reach median (guardrail >= 121.5) | 127 (pass) | 122 (pass) | 127.5 | 118 | 125 |
| IG skip mean (<= 46.7%) | 44.3% (pass) | 42.1% (pass) | 49.8% | 45.5% | 41.0% |
| IG avg watch mean (>= 12.4 s) | 13.8 s (pass) | 13.5 s (pass) | 14.5 s | 16.9 s | 13.7 s |
| TikTok views median (>= 346.5) | 344 (just under) | 334 (under) | 468.5 | 221 | |
| YouTube views median (>= 1,134) | 819 (under) | 1,010 (under) | 590.5 | 1,189.5 | 1,243 (028-034) |
| TikTok shares (public counts) | 3 from 2 posts (033: 2, 038: 1) | 1 | 2 | 1 | 5 (028-034) |

Numbers only: shares per 1,000 reached are 0.43 against the trial's 11.54 (the trial figure is one post, 021: 25 of the 25 shares; its median post is 0).
The "3 shares from 2 posts" bar is not reached on Meta (2 shares, 2 posts); with TikTok's public counts 033-039 it has 3 from 2 posts, but TikTok
counts are not what the register's share bar names. Instagram's three guardrails pass; TikTok misses by 2.5 views, YouTube misses. 040 added (not at 48 h):
TikTok median over 033-040 = 356, YouTube 711.5. The 033/036 cut does not change the picture: without the two open-question closings likes rise (15.4 vs 11.29) but the
15.4 is carried by 037's 46 (034 adds 18). I decide nothing.

## 8. Facebook same-day test (031-037, 19-25 Nov): plays and reactions at 48 h
Command: `python3 /tmp/an/agg2.py` (FB rows) with timing from `data/sent.json` (status posted = published at send time, "scheduled for" = scheduled ahead; lead = scheduled-for minus the record's `at`).
Every FB post from 031 to 041 has status `posted` in sent.json (31-42 all "posted reel", none "scheduled"), so all are same-day posts. 026 was also posted directly.

| Story | Method | Lead | FB plays (48 h read) | Reactions | Shares |
|---|---|---|---|---|---|
| 031 | posted same day | 0 | 791 | 9 | 0 |
| 032 | same day | 0 | 206 | 2 | 0 |
| 033 | same day | 0 | 264 | 0 | 0 |
| 034 | same day | 0 | 899 | 3 | 0 |
| 035 | same day (2 h 43 m late) | 0 | 215 | 1 | 1 |
| 036 | same day | 0 | 208 | 1 | 0 |
| 037 | same day | 0 | 197 | 0 | 0 |
| (038-039 same day) | | | 249, 250 | 2, 1 | 0, 0 |

031-037 (7 same-day): plays median 215, range 197-899; reactions median 1, total 16; shares 1 (035). Scheduled-ahead trial posts (48 h): 021 (21.1 h ahead) 1 play, 022 (45.1 h) 0, 023 (10.2 h) 3,
024 (20.1 h) 1, 025 (117.1 h) 1, 027 (46.8 h) 6, 029 (31.2 h) 2; short lead: 020 (2.5 h) 254, 028 (7.2 h) 193, 030 (6.6 h) 87; 026 posted directly: no row in the FB list at 48 h
(plays None). All 11 posts from 031 to 041 were posted directly and drew 197-899 plays, against 0-6 plays for every post scheduled 10 h or more ahead. Likes over 031-037 are not
comparable per week because 031 and 034 carry 9 and 3 reactions with the highest plays (791, 899). Facebook followers rose 4 -> 9 in the period. The test confirms the pattern from the 23 Nov
read; cause (same-day vs lead time) cannot be separated, since no post was scheduled 10 h+ ahead in the test window.

## 9. Posts over 3x the median
- Week 035-039 (median 4 likes, threshold 12): **037 Best v Maradona, 46 likes** (IG 46, reach 1,209 = 9.9x the IG reach median of 122; skip 33%). Reported, not decisive. Without it the week's mean is 3.5.
- Share-test (033-039): 034 (18 likes) and 037 (46), per scoreboard; 034 is also 4x IG reach.
- Not scored: no post in 040-041 is near the threshold (040: 2 IG likes + 1 FB; 041: 0).
- TikTok (median of 035-041 = 344, threshold 1,032): none; max 530 (040). YouTube (median 604 for 035-041): none above 3x (1,259 for 034 is outside the window).

## 10. Posting method and timing anomalies (data/sent.json, commits, docs/incidents)
Commands: `python3` over `data/sent.json` `social` records; `git log --since=2026-11-22 --format=...`; docs/incidents.
Sent.json `at` vs due time (weekday 00:00Z = 08:00 SGT, weekend 02:00Z = 10:00 SGT):
- 033 21 Nov 02:02Z, 034 22 Nov 02:02Z: on time (weekend).
- **035 23 Nov: posted 02:43Z, 2 h 43 m after the 00:00Z slot** (sent.json: FB/IG/Threads 02:43Z; IG timestamp 02:41:53Z). The commit log has a 22 Nov 23:18 SGT "fix(stories): 035 facts down to five for the carousel" and the re-pick of 035 (Leeds at Chelsea) the same evening; no incident file explains the delay, so the cause is not confirmed in the repo.
- 036-039 (24-27 Nov): 00:02-00:03Z, on time.
- **039 "missed its Reel" (docs/incidents/2026-11-26-reel-builders-stopped.md)**: the Reel was not built by the 26 Nov 09:00 run; `reels: 039 to 043` (commit 9940f5c, 26 Nov 10:04 SGT) built it. The IG record for 039 is a VIDEO (media 18135566131873442) posted 27 Nov 00:01Z, so a Reel did go out; the 039 post is a picture Reel built on 26 Nov. I can't read from the repo whether the script in it is the one rewritten after 18 Nov (the register's own condition for counting 039); the incident says its "script, fact check and voice clips were done on 22 Nov".
- **040 28 Nov: posted 06:04Z instead of 02:00Z, 4 h 04 m late** (docs/incidents/2026-11-28-morning-post-missed.md: Task 1 hit the 5-hour usage limit, then published by hand at 14:00 SGT via a manual "Publish daily" run; commit 5337d09 moved it into `run-task.sh` with plain `gh`). It was a weekend slot posted into the afternoon, which changes the time of day for IG/FB/Threads/TikTok/YouTube and for the first-hour reading. Meta figures at 48 h are unaffected as a rule, but they are comparable only with caution; 040's age at the 29 Nov snapshot (31.9 h) is why the scoreboard has no score for it.
- 041 (29 Nov 02:02Z), 042 (30 Nov 00:02Z): on time. 042 FB "Reels confirm" commit 5b1c035 (02:46Z).
- Method: every FB record 031-042 is `posted` (same-day); TikTok and YouTube are posted by the follow-on run (Zernio), after Meta, e.g. 040 on TikTok 06:05Z and YouTube 06:06Z.
- GitHub scheduled runs: incident text says "4 to 8 hours late, as the run list from 25 to 27 Nov shows", and snapshots land 13:52-15:41Z rather than 05:00Z, so every snapshot is read about 9-10 h after the 13:00 SGT target (same for all days, comparability holds).
- The Mac sign-in warning ("ends between 29 Nov and 2 Dec", the owner has to run `claude setup-token`) is still open in both incidents.
- Reel versions: 034's, 035's, 036's hooks and closings were rewritten after 18 Nov (scoreboard register fidelity note). 033 and 036 end on open questions, not split verdicts (register).
Comparability effect: 035 (2 h 43 m late) and 040 (4 h late) were posted at a different hour; the others were on slot; 039 had the Reel delay but posted on time; no post missed a day.

## Routes tried / what is not available
- 2026-11-30.json snapshot: not there at 04:44Z (`git fetch`; `git log origin/main -- data/metrics`). The workflow would run ~13:00-14:00Z; I did not trigger it (not missing: the day is not over; a "missing day" can only be judged after the 29 Nov snapshot, which exists). Pull again after ~14:00Z and re-run `npm run scoreboard` for 040's 48 h score.
- YouTube/TikTok follower history before 30 Nov: live-stats branch has one commit on 30 Nov 03:18Z (`git log origin/live-stats`); data/tiktok-studio.json does not exist, so TikTok watch time and % watched is not read (the register asks for a Studio read at the review; the owner's Chrome was not used, and it was out of scope for this read-only job). The 23 Nov log's YouTube 16 / TikTok 0 stand as the earlier read.
- TikTok/YouTube read times: live.json 30 Nov 04:37Z (YouTube follows Zernio, TikTok yt-dlp public counts).

## What I did not check
- I did not open TikTok Studio or YouTube Studio (no watch time, retention or traffic-source numbers for either).
- I did not verify that 039 and 040 were built from the post-18-Nov scripts (register condition).
- Story frontmatter has no `format` field; formats come from `series` and titles.
