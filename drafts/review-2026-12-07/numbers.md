# Numbers for the weekly review, 7 Dec 2026 (week 30 Nov - 6 Dec)

Analyst, read-only. Only this file was written. Nothing edited in docs/growth-log.md, data/experiments.json, data/metrics,
data/sent.json or any story. Nothing committed or pushed. No browser used. No workflow triggered (see section 1).
Read times: scoreboard 2026-12-07T04:42:46Z; live.json (origin/live-stats, commit 4d66e37) read_at 2026-12-07T04:39:11Z;
sent.json at HEAD (4777364, 7 Dec 00:04Z). Helper scripts are at the end of this file (read them; they add nothing by
hand). Their numbers match the scoreboard where both print the same thing: share test 10.25 / 3.5, IG 0.41, FB 0.38,
reach 127.5, skip 44.7, watch 13.4 s; week before (test 1 table) 9 / 3, 0.60 FB, 122 / 48.3 / 12.7; baseline 7.78 / 1.

Commands run: `git fetch origin`; `ls data/metrics/`; `npm run scoreboard`; `gh run list --repo immigrationlabsg/football-stories-101
--workflow metrics-snapshot.yml --limit 14`; `git show origin/live-stats:live.json > /tmp/live.json`; `git reflog show
origin/live-stats` + `git show <sha>:live.json` for each reflog entry (follower history); `python3 /tmp/an7/week.py`,
`/tmp/an7/table.py`, `/tmp/an7/share.py` (which import `/tmp/an7/per_post.py`); greps of `src/content/stories/*` for
`date:`, `draft:`, `series:`; `git log` on docs/growth-log.md and data/experiments.json.

## 1. Snapshots
- 27 snapshot files, 2026-11-09 to 2026-12-06 (scoreboard: "Snapshots in data/metrics: 27", latest read
  2026-12-06T14:11:27Z). Scoreboard: "MISSING DAYS: 2026-11-30".
- Only 2026-11-30 is missing. Every other date from 23 Nov to 6 Dec is present (23-29 Nov, 1-6 Dec). Workflow runs
  (`gh run list`): 22 Nov 13:03Z, 23 Nov 15:40, 24 Nov 15:30, 25 Nov 15:17, 26 Nov 14:42, 27 Nov 14:41, 28 Nov 13:52,
  29 Nov 13:56, **30 Nov 16:34**, 1 Dec 23:27, 3 Dec 04:35, 4 Dec 05:43, 5 Dec 13:59, 6 Dec 14:10 UTC, all `schedule`, all success.
  The 30 Nov run fired at 16:34Z, which is 00:34 SGT on 1 Dec, so it is filed as 2026-12-01; the next run fired 1 Dec 23:27Z
  (07:27 SGT 2 Dec, filed 2026-12-02) and the one after 3 Dec 04:35Z. No run has "2026-11-30" in Singapore. No other date is missing.
- Gap older than a week (29 Nov 13:57Z read to 30 Nov 16:34Z read is the only 26-hour gap): **no catch-up run triggered**, as instructed
  (the report keeps only the last 15 posts per network, and the posts of 30 Nov are well covered by the 1 Dec read at 16:34Z on 30 Nov).
- Effect on 48 h scoring: 040 scored from the 2026-12-01 file (58.5 h), 041 from the 2026-12-02 file (69.4 h; the 12-01 file had it at
  38.5 h), 042 from 2026-12-03 (76.6 h; the 12-02 file, read 1 Dec 23:28Z, had it at 47.4 h, just under 48 h). So 041 and 042 are
  scored later than 48 h (69 and 77 h), and a post's likes can only grow, so those two are, if anything, generous.
- Snapshots still land 13-16 h after 13:00 SGT on some days (15:40Z, 16:34Z, 23:27Z). 2026-12-07 has not landed (checked 04:42Z).
- Latest is 2026-12-06 (read 14:11Z). Story 075 (posted 7 Dec 00:02Z) is not in any snapshot yet.

## 2. What was posted 30 Nov - 6 Dec (data/sent.json and story files)
All seven posted, one a day, on all three networks at the same minute, none late (every post 00:02Z weekday, 02:02Z weekend;
the 040-style 4 h late post did not recur). Source: `data/sent.json` `social[].at` and story `date:` / `draft:`.

| Date (UTC) | Story | sent.json at | Story file |
|---|---|---|---|
| 30 Nov | 042 Leicester City 5000-1 | 00:02:34Z | draft false, series null |
| 1 Dec | 043 Raul v Messi | 00:02:31Z | draft false, series "On this day" |
| 2 Dec | 070 Oli McBurnie | 00:02:43Z | draft false, series null |
| 3 Dec | 071 Luka Modric | 00:02:43Z | draft false |
| 4 Dec | 072 Paul McGrath | 00:02:36Z | draft false |
| 5 Dec | 073 Gignac | 02:02:29Z | draft false |
| 6 Dec | 074 Morocco 0-0 Spain | 02:02:45Z | draft false |
| 7 Dec | 075 Gattuso | 00:02:39Z | draft false (not scored; FB row says "UNCONFIRMED: checking Facebook Reel 1165525475861704 failed ... 400" in sent.json; IG/Threads/TikTok/YouTube rows exist) |

Confirmed: the planned 044-048 are `draft: true` (044 quiz cancelled 18 Nov; 045 "replaced on 3 Dec by 071", 046 "on 4 Dec by 072",
047 "on 5 Dec by 073", 048 "on 6 Dec by 074", all "owner, 1 Dec 2026"). 044-048 have no post rows in any snapshot or in sent.json.
Consequence: `npm run scoreboard` Test 2 (counted 042-048) scores only 042 and 043 ("Scored: 6 posts (2 of 7 counted stories; not
posted yet (or not in any snapshot): 044, 045, 046, 047, 048)") and ignores 070-074.

## 3. Scoreboard (`npm run scoreboard`, read 2026-12-07T04:42:46Z), read in full
Key lines, verbatim:
- "MISSING DAYS: 2026-11-30 (the report lists only the last 15 posts per network, so a gap must be caught up the next day)."
- Share test: "Scored: 24 posts (8 of 8 counted stories)." Verdict: "EXTEND: the verdict flips without the outlier post(s) (with them: KEEP; without: EXTEND), so a single post cannot decide this test." (outliers 034 and 037). Status still printed "[running; 2026-11-19 to 2026-11-28]".
- Test 1 (postponed; 035-041): "Verdict (for the master session to confirm ...): DROP: misses on every part of the bar." Likes FAIL "9 vs 7.78 in the baseline (+16%; bar +30%, needs more than 10.11)"; shares FAIL "1 shares from 1 different stories".
- Test 2 (postponed; 042-048): "Verdict: NOT ENOUGH DATA (scored 2 of 7 counted stories; not posted yet (or not in any snapshot): 044, 045, 046, 047, 048)."
- Test 3 (planned; 7-13 Dec): "Scored: 0 posts (0 of 7 counted stories; not posted yet (or not in any snapshot): 049, 050, 051, 052, 053, 054, 055)." Verdict "NOT ENOUGH DATA (no counted post has a 48 h score yet)."
- Test 4 (planned): "Verdict: NOT STARTED (the test begins 2026-12-17)."
- 4-week trend printed (9 Nov to 6 Dec, 27 days): facebook +10, instagram +1, threads +0.

Oddities in the scoreboard:
1. **Test 3's story range is wrong.** It counts stories 049-055. The real 7-13 Dec dailies are 075 (7 Dec), 076 (8 Dec), 079 (9 Dec),
   052 (10 Dec), 077 (11 Dec), 054 (12 Dec), 078 (13 Dec). 049, 050, 051, 053, 055 are `draft: true`. As registered, the scoreboard
   would score only 052 and 054 and never see 075, 076, 077, 078, 079. The register (`storiesConfirmed: false`) must be corrected
   before the week can be read. (Not edited here.)
2. **Test 2's range (042-048) misses 070-074.** Its register status is "postponed", so it is moot, but its table is wrong.
3. **The share-test verdict says "with them: KEEP"** although the main bar (IG shares per 1,000 reached above the trial's 11.54) is far missed
   (0.41); the printed bar lines for it are empty. The master session must read the bar itself (section 6).
4. The 2 Dec decision is **not recorded**: `git log` shows `docs/growth-log.md` last changed 30 Nov (9385487, "weekly review 30 Nov") and
   `data/experiments.json` last changed in the same commit, 9385487 (no later commit touches either); `share-test` is still `status: running`, `end: 2026-11-28`, and grep of the log finds no "2 Dec" decision text (only the plan and interim lines).

## 4. Week table, scored at 48 h
This week = 042, 043, 070, 071, 072 scorable (5 of 7). **Too young at the 6 Dec snapshot (read 14:11Z): 073 (36.2 h) and 074 (12.2 h).**
075 (posted 7 Dec 00:02Z) is not in any snapshot. Week before = 035-041, 7 of 7 scorable (040 and 041 now final). Week 16-22 Nov and
the trial baseline (locked 18 Nov) as in the 30 Nov table. Command: `python3 /tmp/an7/week.py`.

| | Week 30 Nov - 6 Dec (042, 043, 070-072; 5 of 7) | Week 23-29 Nov (035-041; 7 of 7) | Week 16-22 Nov (028-034) | Baseline (020-028) |
|---|---|---|---|---|
| Likes per post, mean / median | 3.8 / 5 (1, 5, 5, 6, 2) | 9 / 3 (3, 1, 46, 6, 4, 3, 0) | 7 / 4 | 7.78 / 1 |
| IG likes mean | 1.8 (0, 1, 4, 3, 1 -> mean 1.8) | 8.14 | 4.86 | 7.67 |
| FB reactions mean | 1.8 (1, 4, 1, 2, 1 -> 1.8) | 0.86 | 2.14 | 0.11 |
| Threads likes | 1 in total (071) | 0 | 0 | 0 |
| Instagram shares per 1,000 reached | 14.71 (12 / 816; all 12 on 070; 0 / 515 without it) | 0 (0 / 1,945) | 0.73 (1 / 1,375) | 11.54 (25 / 2,166, all 021) |
| Facebook shares per 1,000 plays | 0.89 (1 / 1,119, on 072) | 0.60 (1 / 1,670, on 035) | 0 (0 / 2,443) | 0 |
| Threads reposts + shares per 1,000 views | 0 (0 / 173) | 0 (0 / 83) | 0 (0 / 269) | 0 (0 / 234) |
| Instagram reach median | 123 | 122 | 127 | 118 |
| Instagram skip mean | 40.7% | 48.3% | 40.0% | 45.5% |
| Instagram average watch mean | 12.0 s | 12.7 s | 14.1 s | 16.9 s |

Per story at 48 h (likes = IG + FB + Threads): 042 = 1 (IG 0, FB 1, Th 0), 043 = 5 (1, 4, 0), 070 = 5 (4, 1, 0), 071 = 6 (3, 2, 1), 072 = 2 (1, 1, 0).
Note the FB baseline plays total differs by my script (659) from the 30 Nov figure (459); both have 0 shares, so the rate is 0 either way.
Provisional (not scored), at the 6 Dec snapshot: 073 = IG 123 / 1 like / 0 shares / 52% skip / 10.3 s, FB 220 plays / 0, Threads 1 view;
074 = IG 123 / 0 / 0 / 42.9% / 11.9 s, FB 208 / 1, Threads 11 views.

Reading, numbers only:
- Likes: the mean (3.8) is below the week before (9, pulled up by 037's 46) and below the trial's 7.78; the median (5) is the highest of
  the four weeks (4, 3, 1 before it). Nobody got near 3 times the median (15): top is 071 with 6.
- **Shares: the first real Instagram sharing since the trial.** 070 McBurnie: 12 shares on 301 reached (39.9 per 1,000 on that post), already 12 in
  the snapshot read at 28.6 h and unchanged at 77 h. It is one post (so the rule "one post above 3 times the median is reported, not decisive"
  applies to the share count: 12 against a median of 0). Its reach 301 is 2.4 times the week's median (123), not above 3 times. 0 saves. The only other
  share: 1 Facebook share on 072 (Meta Reel). TikTok 070 also has 1 share; YouTube 070 has 1,265 views, the week's top.
- Skip is 7.6 points better than the week before (40.7 vs 48.3), and the best of the four weeks apart from week 16-22 (40.0). Watch time is the
  shortest of the four (12.0 s).

## 5. Per-post table (040-043, 070-074; 075 not yet in a snapshot)
Meta cells are from the first snapshot at least 48 h after posting (marked young where not). TikTok and YouTube: live.json lifetime counts, read 2026-12-07T04:39Z
(so each post's count is at its age in the last column; older posts have had longer). Command: `python3 /tmp/an7/table.py`.
IG = reach / likes / shares / saves / skip / avg watch. FB = plays / reactions / shares. Threads = views / likes. TikTok = views / likes / shares. YouTube = views / likes.

| Story | Posted (UTC) | Meta age | IG reach / likes / shares / saves / skip / watch | FB plays / reactions / shares | Threads views / likes | TikTok views / likes / shares | YouTube views / likes | live.json age |
|---|---|---|---|---|---|---|---|---|
| 40 Riquelme v Ronaldinho | 28 Nov 06:02 | 58.5 h [snap 2026-12-01] | 128 / 2 / 0 / 0 / 47.3% / 10.6 s | 334 / 1 / 0 | 1 / 0 | 532 / 9 / 1 | 625 / 15 | 215 h |
| 41 Camp Nou 1999 | 29 Nov 02:01 | 69.4 h [snap 2026-12-02] | 120 / 0 / 0 / 0 / 55.8% / 11.6 s | 217 / 0 / 0 | 21 / 0 | 121 / 4 / 1 | 1,151 / 12 | 195 h |
| 42 Leicester 5000-1 | 30 Nov 00:01 | 76.6 h [snap 2026-12-03] | 123 / 0 / 0 / 0 / 54.5% / 11.5 s | 203 / 1 / 0 | 79 / 0 | 12 / 0 / 0 | 379 / 4 | 173 h |
| 43 Raul v Messi | 01 Dec 00:01 | 52.6 h [snap 2026-12-03] | 122 / 1 / 0 / 0 / 33.6% / 12.6 s | 205 / 4 / 0 | 15 / 0 | 365 / 6 / 0 | 74 / 3 | 149 h |
| 70 Oli McBurnie | 02 Dec 00:01 | 53.7 h [snap 2026-12-04] | 301 / 4 / 12 / 0 / 27.5% / 14.8 s | 247 / 1 / 0 | 66 / 0 | 404 / 11 / 1 | 1,265 / 18 | 125 h |
| 71 Luka Modric | 03 Dec 00:01 | 62.0 h [snap 2026-12-05] | 161 / 3 / 0 / 0 / 41.5% / 12.8 s | 196 / 2 / 0 | 12 / 1 | 246 / 3 / 0 | 4 / 0 | 101 h |
| 72 Paul McGrath | 04 Dec 00:01 | 62.2 h [snap 2026-12-06] | 109 / 1 / 0 / 0 / 46.3% / 8.0 s | 268 / 1 / 1 | 1 / 0 | 615 / 10 / 0 | 1,301 / 15 | 77 h |
| 73 Gignac | 05 Dec 02:01 | 36.2 h (too young) [snap 2026-12-06] | 123 / 1 / 0 / 0 / 52% / 10.3 s | 220 / 0 / 0 | 1 / 0 | 283 / 11 / 0 | 1,160 / 14 | 51 h |
| 74 Morocco 0-0 Spain | 06 Dec 02:01 | 12.2 h (too young) [snap 2026-12-06] | 123 / 0 / 0 / 0 / 42.9% / 11.9 s | 208 / 1 / 0 | 11 / 0 | 372 / 12 / 0 | 171 / 0 | 27 h |
| 75 Gattuso | 7 Dec 00:02 | not yet in a snapshot | (live.json 04:39Z: IG 122 views / 1 like) | n/a | Threads 22 views / 0 | 137 / 1 / 0 (per the widget list; 128 in the island sig) | 202 / 1 (92 in the island sig) | 5 h |

Notes: 040 and 041 are now 48 h scored (the 30 Nov table had them young). 073 and 074 are young (*) as above. TikTok views here for 040/041 differ slightly from the 30 Nov table (532 vs 530; 121 vs 118) because live.json is read later. YouTube 071 Modric shows 4 views and 0 likes at
4 days old (against 74-1,301 for others): odd, worth a check in YouTube Studio (owner's login; not available to me). YouTube 043 Raul v Messi has 74 views and 042 has 379, both low against the 1,000+ of 070, 072, 073.
TikTok 042 shows 12 views at 173 h (the 30 Nov table showed it as 12 at 4 h old and it never grew), against 246-615 for 043 and 070-074.

## 6. Followers
Meta from the snapshots (`facebook.followers`, `.page_likes` the same; `instagram.followers`; `threads.followers`). YouTube and TikTok from live.json and from the
136 reflog versions of live.json on origin/live-stats (`git reflog show origin/live-stats`, then `git show "<sha>:live.json"`; the last one of each day, kept in /tmp/an7/followers_hist.txt).

| Network | 9 Nov | 16 Nov | 23 Nov | 30 Nov (file 12-01, read 30 Nov 16:34Z) | 6 Dec (latest) | 9-16 | 16-23 | 23-30 | 30 Nov-6 Dec | 4 weeks: 9 Nov to 6 Dec (27 d) |
|---|---|---|---|---|---|---|---|---|---|---|
| Facebook | 1 | 3 | 6 | 9 | 11 | +2 | +3 | +3 | +2 | **+10** |
| Instagram | 0 | 1 | 1 | 1 | 1 | +1 | 0 | 0 | 0 | **+1** |
| Threads | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| YouTube (live.json history; first reading 11 Nov = 3) | 3 (11 Nov) | 6 | 16 | 23 | 24 (7 Dec 04:39Z) | +3 | +10 | +7 | +1 | +21 over 26 d (11 Nov to 7 Dec) |
| TikTok (public count) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

(The 23 Nov Meta read is the 23 Nov 15:41Z file: Facebook 6; the 22 Nov file read 13:04Z had 4. Facebook steps: 9 (29 Nov), 9 (30 Nov file), 10 (1 Dec file read 23:28Z), 11 (3 Dec file) and flat at 11 to 6 Dec.)
The 7 Dec Meta follower counts are not yet in a snapshot; live.json on 7 Dec: Instagram 1, TikTok 0, YouTube 24. The Meta 4-week trend (9 Nov to 7 Dec) is thus read to 6 Dec, at 27 days: Facebook +10, Instagram +1, Threads +0. Facebook has slowed since the
2 Dec to 3 Dec step (11, flat for 3 days); YouTube slowed the most (+7 last week to +1 this week). Both slowed in the week that did not have 044-048. Followers are judged on the 4-week trend, not one week.

## 7. By format (scoreboard's split, from each story's series / format / lineup)
Command: scoreboard "Split by format" blocks and the story files. No `format` field exists for the regular posts; the scoreboard classes by series "On this day" = comparison, `lineup` = legendary-xi, `format: quiz` = quiz.
- This week (042, 043, 070-072 scored): regular 042, 070, 071, 072 = 1, 5, 6, 2, mean 3.5, 12 + 1 shares (IG 12 on 070, FB 1 on 072); comparison 043 = 5 (1 story, 0 shares); no Legendary XI, no quiz. 073 and 074 (regular) are too young.
- Week before (035-041): comparison 037 = 46, 040 = 3 (2 stories, mean 24.5, 0 shares); regular 035, 036, 038, 041 = 3, 1, 6, 0 (mean 2.5, 1 FB share); Legendary XI 039 = 4. This is the scoreboard's Test 1 table.
- Comparisons (034 = 18, 037 = 46, 040 = 3, 043 = 5): 4 stories, mean 18, median 11.5. The last two are as low as regular posts: the comparison lead from 037 and 034 was two posts. Regular posts this week (mean 3.5) are above last week's (2.5). Far too small to call a format effect.

## 8. Share test (data/experiments.json id "share-test", counted 033-040), FINAL read
The Wednesday 2 Dec decision was not recorded anywhere (section 3, item 4); this is the first complete read. 040 now scored at 58.5 h. All 8 stories scored. Command: `python3 /tmp/an7/share.py`; TikTok shares, TikTok and YouTube views from live.json (lifetime).
Bar (register): main = "shares and reposts per 1,000 reached (and per first ~120 views) above the trial" (trial: 11.54 per 1,000 reached on Instagram, all 021); guardrails IG average watch >= 12.4 s, IG skip <= 46.7%, views >= trial medians (IG reach 121.5, YouTube 1,134, TikTok 346.5).
Scoreboard verdict, verbatim: "EXTEND: the verdict flips without the outlier post(s) (with them: KEEP; without: EXTEND), so a single post cannot decide this test."

| | All 033-040 (8) | Without 033 and 036 (034, 035, 037-040; 6) | Only 033 and 036 (2) | Before 028-032 (5) | Trial 020-028 |
|---|---|---|---|---|---|
| Likes mean / median (all networks) | 10.25 / 3.5 | 13.33 / 5 | 1 / 1 | 6 / 4 | 7.78 / 1 |
| IG shares per 1,000 reached | 0.41 (1 / 2,464; 034) | 0.45 (1 / 2,209) | 0 (0 / 255) | 0 (0 / 736) | 11.54 (25 / 2,166) |
| FB shares per 1,000 plays | 0.38 (1 / 2,616; 035) | 0.47 (1 / 2,144) | 0 (0 / 472) | 0 (0 / 1,280) | 0 |
| Threads shares per 1,000 views | 0 (0 / 80) | 0 (0 / 49) | 0 (0 / 31) | 0 (0 / 251) | 0 |
| Meta shares (total; posts) | 2; 2 posts (034 IG, 035 FB) | 2; 2 posts | 0 | 0 | 25; 1 post |
| TikTok shares, lifetime | 4; 3 posts (033: 2, 038: 1, 040: 1) | 2; 2 posts (038, 040) | 2; 1 post (033) | 3 (028: 1, 030: 2) | |
| Meta + TikTok shares | 6; 5 posts (033, 034, 035, 038, 040) | 4; 4 posts | 2; 1 post | 3; 2 posts | |
| IG reach median (guardrail >= 121.5) | 127.5 (pass) | 125 (pass) | 127.5 | 125 | 118 |
| IG skip mean (<= 46.7%) | 44.7% (pass) | 43.0% (pass) | 49.8% | 41.0% | 45.5% |
| IG avg watch mean (>= 12.4 s) | 13.4 s (pass) | 13.0 s (pass) | 14.5 s | 13.7 s | 16.9 s |
| TikTok views median (>= 346.5) | 356.5 (pass; 601, 334, 368, 345, 112, 468, 101, 532) | 351 (pass) | 473 | 378 | 221 |
| YouTube views median (>= 1,134) | 722 (fail) | 817.5 (fail) | 590.5 | 1,244 | 1,189.5 |

Reading, numbers only:
- Main bar: **missed**. 0.41 per 1,000 reached on Instagram against 11.54, with and without 033 and 036 (0.45). Even pooling all three Meta networks the
  count is 2 shares. Per post, the trial's 11.54 comes from one post (021).
- Share floor ("at least 3 shares from at least 2 posts", improvement-loop section 1): **Meta only: 2 shares from 2 posts, one short of 3 (not met), with or without 033 and 036**.
  Meta + TikTok's public counts: 6 shares from 5 posts (met); without 033 and 036: 4 shares from 4 posts (met). The register's bar names no network; which counts is a judgement for the master session, not a number I can settle.
- Guardrails: IG reach, skip and watch all pass; TikTok median passes by 10 views (356.5 vs 346.5; the 30 Nov interim had 344 on 7 posts); YouTube fails (722 vs 1,134; the before-period median was 1,244).
- Likes: 10.25 mean vs 6 before and 7.78 in the trial, driven by 034 (18) and 037 (46); median 3.5 vs 4 before. Without 034 and 037 the mean is 3 (18 likes over 6 stories).
- For the same-day comparison ("extra look", not scored as a test): the five post-test posts 042, 043, 070-072 (written under the same skill blocks, which stayed in until 2 Dec) have likes mean 3.8, IG 14.71 per 1,000 reached (all 070), reach median 123, skip 40.7%, watch 12.0 s; the 070 McBurnie share count (12) is the largest on any non-trial post. It is outside the counted range 033-040 and cannot change the register's result.

## 9. Early signs (explain only)
IG per Reel, this week (042, 043, 070-072 at 48 h; 073, 074 provisional):
| Story | Reach | Skip | Avg watch |
|---|---|---|---|
| 042 | 123 | 54.5% | 11.5 s |
| 043 | 122 | 33.6% | 12.6 s |
| 070 | 301 | 27.5% | 14.8 s |
| 071 | 161 | 41.5% | 12.8 s |
| 072 | 109 | 46.3% | 8.0 s |
| 073 (36 h, young) | 123 | 52% | 10.3 s |
| 074 (12 h, young) | 123 | 42.9% | 11.9 s |
- Reach sat at 109-123 on four of five scored Reels; 070 (301) and 071 (161) left the first batch (reach 118-128 was the usual in the previous weeks). 070 has both the lowest skip (27.5%), the longest watch (14.8 s) and the 12 shares; 043 has the second-lowest skip (33.6%) at a reach of only 122, so low skip alone did not widen reach (as with 036 and 037 the week before).
- Over 3 times the median: **no post** this week (likes median 5, top 6; IG reach median 123, top 301 = 2.4x). On shares, 070's 12 is a reported outlier (the median is 0). Last week's outliers: 037 (46 likes, 1,209 reached) and 034 (18).
- Lowest watch: 072 McGrath at 8.0 s (skip 46.3%), lowest reach 109; it still has the week's FB share and 1,301 YouTube views.
- Facebook plays were 196-268 on every post of the week (vs 197-334 the week before).

## 10. Threads text takes (test 3, registered 7-13 Dec)
- Snapshots: the latest (2026-12-06, read 14:11Z) holds only the 15 daily posts 34-74 for Threads, every one with a story number (no post without one). Across all 27 snapshots, no Threads post has a null story number.
- data/sent.json: the Threads rows are the daily card posts (900-911 extras and 042-075); 7 Dec shows one Threads row, story 075 (00:02:39Z, "cards, Reel in reply, topic Football"). No row exists with no story number.
- live.json (04:39Z): Threads shows only 073, 074, 075 with 1, 13, 22 views, followers 0.
- **So no Threads text take is in the snapshots for 7 Dec onward; none has been posted as of 04:45Z on 7 Dec (and the 7 Dec snapshot cannot land before ~08:00Z at the earliest).** If a take is posted today, it appears in the 7 Dec snapshot (file 2026-12-07, probably late) and is scored 48 h later by the scoreboard's `includeUnmappedInWindow`.
- Reminder (section 3, item 1): test 3's counted story range is 049-055, but the daily cards of 7-13 Dec are 075, 076, 079, 052, 077, 054, 078.

## Routes tried (everything that was needed worked; for the record)
- Catch-up snapshot for 30 Nov: not run, by instruction (older than a week). Instead the 1 Dec file (read 30 Nov 16:34Z) and the run list show what the gap was.
- Follower history for YouTube/TikTok: live-stats branch has one commit on origin (4d66e37, "Live stats", 7 Dec 01:03Z), so `git log` has nothing older; the local reflog holds 136 older versions, and `git show "<sha>:live.json"` read them (a first loop failed because zsh treated `$sha:live` as a modifier; fixed with `${sha}`).
- Facebook "plays" for 075 and the 7 Dec Facebook Reel: sent.json says UNCONFIRMED (a 400 on the Reel read); not investigated (a posting check, not mine).
- Not checked: TikTok Studio and YouTube Studio (owner's login), any text take on Threads posted after 04:45Z, 075's 48 h score (it is not 48 h old until 9 Dec), the story files' hooks and closings (not part of these numbers).

## Helper scripts used (verbatim, so the numbers can be rerun)
### /tmp/an7/per_post.py
```python
#!/usr/bin/env python3
# Per-post 48 h scores from data/metrics/*.json (same rule as scripts/scoreboard.ts: first snapshot >=48 h after the post).
import json,glob,os,re,statistics as st,datetime as dt,sys
R='/Users/spencersoo/Developer/football-stories-101'
def ts(s):
    if not s: return None
    return dt.datetime.fromisoformat(s.replace('Z','+00:00').replace('+0000','+00:00')).timestamp()
sent=json.load(open(f'{R}/data/sent.json'))
fbsent={}
for x in sent['social']:
    if x['network']=='facebook':
        m=re.search(r'reel (\d+)',x['detail'])
        if m: fbsent[m.group(1)]=ts(x['at'])
snaps=[]
for f in sorted(glob.glob(f'{R}/data/metrics/*.json')):
    d=json.load(open(f)); snaps.append((os.path.basename(f)[:-5],ts(d['read_at']),d))
posts={}  # (net,id)->dict
def n(v): return v if isinstance(v,(int,float)) and not isinstance(v,bool) else None
def add(net,snap,r,o):
    t=ts(r.get('timestamp')) or (fbsent.get(str(r.get('id'))) if net=='facebook' else None)
    if not r.get('id') or t is None: return
    p=posts.setdefault((net,str(r['id'])),dict(net=net,story=None,ts=t,obs=[]))
    if isinstance(r.get('story'),int): p['story']=r['story']
    p['obs'].append((snap,o))
for date,rt,d in snaps:
    fbr=d['facebook'].get('reels',[])
    stories={r['story'] for r in fbr if isinstance(r.get('story'),int)}
    for r in fbr:
        allnull=lambda r:all(r.get(k) is None for k in('likes','comments','shares','views'))
        if allnull(r) and isinstance(r.get('story'),int) and any(x is not r and x.get('story')==r['story'] and not allnull(x) for x in fbr): continue
        add('facebook',(date,rt),r,dict(likes=n(r['likes']),shares=n(r['shares']),denom=n(r['views']),views=n(r['views']),skip=None,watch=n(r.get('avg_watch_s')),saves=None,reach=None))
    for r in d['facebook'].get('posts',[]):
        if isinstance(r.get('story'),int) and r['story'] in stories: continue
        add('facebook',(date,rt),r,dict(likes=n(r['likes']),shares=n(r['shares']),denom=n(r['views']),views=n(r['views']),skip=None,watch=None,saves=None,reach=n(r.get('reach'))))
    for r in d['instagram'].get('posts',[]):
        w=n(r.get('avg_watch_ms'))
        add('instagram',(date,rt),r,dict(likes=n(r['likes']),shares=n(r['shares']),denom=n(r['reach']),views=n(r['views']),skip=n(r.get('skip_rate')),watch=None if w is None else w/1000,saves=n(r.get('saves')),reach=n(r['reach'])))
    for r in d['threads'].get('posts',[]):
        rp,sh=n(r.get('reposts')),n(r.get('shares'))
        add('threads',(date,rt),r,dict(likes=n(r['likes']),shares=None if rp is None and sh is None else (rp or 0)+(sh or 0),denom=n(r['views']),views=n(r['views']),skip=None,watch=None,saves=None,reach=None))
latest=snaps[-1][1]
H=3600
def score(net,story):
    for p in posts.values():
        if p['net']==net and p['story']==story:
            o=[(s,x) for s,x in p['obs'] if s[1]-p['ts']>=48*H]
            if o: s,x=o[0]; return dict(x,age=(s[1]-p['ts'])/H,snap=s[0],posted=p['ts'])
            s,x=p['obs'][-1]; return dict(x,age=(s[1]-p['ts'])/H,snap=s[0],posted=p['ts'],young=True)
    return None
def stories_list(a): return a
```
### /tmp/an7/week.py
```python
import sys; sys.path.insert(0,'/tmp/an7')
from per_post import *
import statistics as st
def fmt(v,d=2): return 'n/a' if v is None else (f'{v:.{d}f}'.rstrip('0').rstrip('.') if d else str(v))
def agg(label,stories,verbose=True):
    rows={}
    for s in stories:
        r={net:score(net,s) for net in('instagram','facebook','threads')}
        rows[s]=r
    ok=[s for s in stories if all(rows[s][n] and not rows[s][n].get('young') for n in rows[s])]
    young=[s for s in stories if s not in ok]
    likes=[sum((rows[s][n]['likes'] or 0) for n in rows[s]) for s in ok]
    out={'label':label,'scored':ok,'young':[(s,{n:(round(rows[s][n]['age'],1) if rows[s][n] else None) for n in rows[s]}) for s in young]}
    out['likes']=likes
    out['likes_mean']=st.mean(likes) if likes else None; out['likes_median']=st.median(likes) if likes else None
    def pool(net,key):
        sh=sum(rows[s][net]['shares'] or 0 for s in ok); dn=sum(rows[s][net]['denom'] or 0 for s in ok)
        return sh,dn,(1000*sh/dn if dn else None)
    for net in rows[stories[0]]:
        out['shares_'+net]=pool(net,'shares')
        out['likes_'+net]=[rows[s][net]['likes'] for s in ok]
    out['ig_reach']=[rows[s]['instagram']['reach'] for s in ok]
    out['ig_skip']=[rows[s]['instagram']['skip'] for s in ok]
    out['ig_watch']=[round(rows[s]['instagram']['watch'],2) for s in ok]
    out['fb_plays']=[rows[s]['facebook']['denom'] for s in ok]
    out['th_views']=[rows[s]['threads']['denom'] for s in ok]
    out['ig_reach_med']=st.median(out['ig_reach']) if ok else None
    out['ig_skip_mean']=st.mean(out['ig_skip']) if ok else None
    out['ig_watch_mean']=st.mean(out['ig_watch']) if ok else None
    out['per_story_likes']=dict(zip(ok,likes))
    out['age_snap']={s:(rows[s]['instagram']['snap'],round(rows[s]['instagram']['age'],1)) for s in ok}
    return out
groups={
 'THIS WEEK 30 Nov-6 Dec (042,043,070-074)':[42,43,70,71,72,73,74],
 'WEEK BEFORE 23-29 Nov (035-041)':[35,36,37,38,39,40,41],
 'WEEK 16-22 Nov (028-034)':[28,29,30,31,32,33,34],
 'BASELINE trial (020-028)':list(range(20,29)),
}
import json
for k,v in groups.items():
    o=agg(k,v); print('==',k); print(json.dumps(o,indent=None,default=str))
```
### /tmp/an7/table.py
```python
import sys; sys.path.insert(0,'/tmp/an7')
from per_post import *
live=json.load(open('/tmp/live.json'))
tt={p['story']:p for p in live['networks']['tiktok']['posts']}
yt={p['story']:p for p in live['networks']['youtube']['posts']}
liveread=ts(live['read_at'])
names={40:'Riquelme v Ronaldinho',41:'Camp Nou 1999',42:'Leicester 5000-1',43:'Raul v Messi',70:'Oli McBurnie',71:'Luka Modric',72:'Paul McGrath',73:'Gignac',74:'Morocco 0-0 Spain',75:'Gattuso'}
print('| Story | Posted (UTC) | Meta age | IG reach / likes / shares / saves / skip / watch | FB plays / reactions / shares | Threads views / likes | TikTok views / likes / shares | YouTube views / likes | live.json age |')
print('|---|---|---|---|---|---|---|---|---|')
for s in [40,41,42,43,70,71,72,73,74,75]:
    ig,fb,th=score('instagram',s),score('facebook',s),score('threads',s)
    if not ig: print(f'| {s} {names[s]} | no snapshot row yet |'); continue
    star='*' if ig.get('young') else ''
    posted=dt.datetime.utcfromtimestamp(ig['posted']).strftime('%d %b %H:%M')
    f=lambda x:f'{x:,}'
    igc=f"{f(ig['reach'])} / {ig['likes']} / {ig['shares']} / {ig['saves']} / {ig['skip']}% / {ig['watch']:.1f} s"
    fbc=f"{f(fb['denom'])} / {fb['likes']} / {fb['shares']}" if fb else 'n/a'
    thc=f"{th['views']} / {th['likes']}" + (f" / shares {th['shares']}" if th['shares'] else '') if th else 'n/a'
    t=tt.get(s); y=yt.get(s)
    tc=f"{t['views']} / {t['likes']} / {t['shares']}" if t else 'n/a'
    yc=f"{y['views']:,} / {y['likes']}" if y else 'n/a'
    age=(liveread-ig['posted'])/H
    print(f"| {s} {names[s]} | {posted} | {ig['age']:.1f} h{' (too young)' if star else ''}{' [snap '+ig['snap']+']'} | {igc} | {fbc} | {thc} | {tc} | {yc} | {age:.0f} h |")
```
### /tmp/an7/share.py
```python
import sys; sys.path.insert(0,'/tmp/an7')
from per_post import *
import statistics as st
live=json.load(open('/tmp/live.json'))
tt={p['story']:p for p in live['networks']['tiktok']['posts']}
yt={p['story']:p for p in live['networks']['youtube']['posts']}
def cut(label,stories):
    R={s:{n:score(n,s) for n in('instagram','facebook','threads')} for s in stories}
    ok=[s for s in stories if all(R[s][n] and not R[s][n].get('young') for n in R[s])]
    L=[sum(R[s][n]['likes'] or 0 for n in R[s]) for s in ok]
    def sh(n): return sum(R[s][n]['shares'] or 0 for s in ok), sum(R[s][n]['denom'] or 0 for s in ok), [s for s in ok if (R[s][n]['shares'] or 0)>0]
    ig,fb,th=sh('instagram'),sh('facebook'),sh('threads')
    meta_sh=ig[0]+fb[0]+th[0]; meta_posts=len(set(ig[2]+fb[2]+th[2]))
    tk=sum(tt[s]['shares'] for s in ok if s in tt); tkp=[s for s in ok if s in tt and tt[s]['shares']>0]
    print(f'--- {label}: stories {ok}')
    print(' likes mean/median',round(st.mean(L),2),st.median(L),L)
    print(' IG shares/1000 reached',ig[0],'/',ig[1],'=',round(1000*ig[0]/ig[1],2),'posts',ig[2])
    print(' FB shares/1000 plays',fb[0],'/',fb[1],'=',round(1000*fb[0]/fb[1],2),'posts',fb[2])
    print(' Threads',th[0],'/',th[1],th[2])
    print(' Meta shares total',meta_sh,'from posts',sorted(set(ig[2]+fb[2]+th[2])))
    print(' TikTok shares (live.json lifetime)',tk,'posts',tkp,'; Meta+TikTok total',meta_sh+tk,'posts',sorted(set(ig[2]+fb[2]+th[2]+tkp)))
    reach=[R[s]['instagram']['reach'] for s in ok]; sk=[R[s]['instagram']['skip'] for s in ok]; wa=[R[s]['instagram']['watch'] for s in ok]
    print(' IG reach median',st.median(reach),'skip mean',round(st.mean(sk),1),'watch mean',round(st.mean(wa),2))
    tv=[tt[s]['views'] for s in ok if s in tt]; yv=[yt[s]['views'] for s in ok if s in yt]
    print(' TikTok views median',st.median(tv),tv,' YouTube views median',st.median(yv),yv)
cut('ALL 033-040',list(range(33,41)))
cut('WITHOUT 033 and 036',[34,35,37,38,39,40])
cut('ONLY 033 and 036',[33,36])
cut('BEFORE 028-032',list(range(28,33)))
cut('POST-TEST 042,043,070-072 (not counted; extra look)',[42,43,70,71,72])
```
