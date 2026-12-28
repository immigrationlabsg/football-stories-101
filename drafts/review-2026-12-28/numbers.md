# Numbers for the weekly review, Monday 28 Dec 2026 (task 6a)

Everything below is script output (analyse.py = mirror of scripts/scoreboard.ts normalisation, run28.py, run28b.py, run28c.py, live-history.sh, all in this folder; raw outputs: analyse-output.txt, out-b.txt, out-c.txt, scoreboard-output.txt). Sources: data/metrics/*.json (latest file 2026-12-27, read_at 2026-12-27T11:36:43Z), data/sent.json, git origin/live-stats live.json (read_at 2026-12-28T04:32:52Z). Read by me about 04:40Z; the 28 Dec snapshot run (due ~11:30Z) was NOT in yet, so no 28 Dec file.

## 1. Snapshots
- Files 2026-11-09 .. 2026-12-27 (47). Known gaps: 30 Nov and 7 Dec only. Every day 21-27 Dec exists, one read each, no day read twice, no off-date file. gh run list: success for runs created 21 Dec 12:34Z, 22 Dec 12:24Z, 23 Dec 11:58Z, 24 Dec 12:07Z, 25 Dec 11:55Z, 26 Dec 11:26Z, 27 Dec 11:35Z (all schedule, all success; also on origin/main).
- read_at (UTC): 21 Dec 12:35:18, 22 Dec 12:25:03, 23 Dec 11:59:33, 24 Dec 12:07:50, 25 Dec 11:56:13, 26 Dec 11:26:43, 27 Dec 11:36:43. Reads are ~12 h after the 00:00-02:00Z posts, so each story is first scored at the file two days later (age 58-60 h).
- 28 Dec: not in at read time (run not started). Nothing to catch up.

## 2. Test 4 (Countdown to Boxing Day), scoreboard's exact printed text
Printed Test 4 section (npm run scoreboard, run 28 Dec ~04:40Z, full file scoreboard-output.txt):

```
## Test 4: Countdown to Boxing Day (test-4) [running; 2026-12-17 to 2026-12-26]
Change: 'Day 1/10' to 'Day 10/10' countdown to Boxing Day on the 10 daily stories. Comparisons and the quiz pause for those 10 days. The one 10-day test (an exception to Monday-Sunday).
Counted: All 10 daily posts of 17-26 Dec, series 'Countdown to Boxing Day', seriesOrder 1-10: 060 (17 Dec), 061 (18), 062 (19), 063 (20), 089 (21), 090 (22), 091 (23), 092 (24), 093 (25), 094 (26). Set at the 21 Dec review, four days into the test and after five of the ten had posted (see correction21Dec). Extras (900-999, the 20:00 series) do not count. History: the first numbers (059-068, then 060-069) and the compare window (049-058) assumed one story a day from 020 with no gaps; corrected on 12 Dec (counted), 14 Dec (compare window) and 21 Dec (counted, after the owner's 18-19 Dec festive change).
Scored: 27 posts (9 of 10 counted stories; posted but no score at the scoring age yet: 094).
  not scored: facebook 2636110250149257 (story 94): too young (33.6 h at the latest snapshot)
  not scored: instagram 18161468632460420 (story 94): too young (33.6 h at the latest snapshot)
  not scored: threads 17939865756145300 (story 94): too young (33.6 h at the latest snapshot)

| Score | This test | Baseline (trial 8-16 Nov) | the 10 days before (7-16 Dec: 075, 076, 079, 052, 077, 054, 078, 056, 080, 059) |
| --- | --- | --- | --- |
| Stories scored | 9 | 9 | 10 |
| Likes per post, all networks (mean / median) | 1.56 / 2 | 7.78 / 1 | 1.60 / 1 |
| facebook: posts scored | 9 | 9 | 10 |
| facebook: likes per post (mean / median) | 0.56 / 0 | 0.11 / 0 | 0.70 / 1 |
| facebook: shares (total, posts with a share) | 0, 0 | 0, 0 | 0, 0 |
| facebook: shares per 1,000 plays (pooled / median post) | 0 / 0 | 0 / 0 | 0 / 0 |
| facebook: plays, median | 197 | 4 | 207 |
| instagram: posts scored | 9 | 9 | 10 |
| instagram: likes per post (mean / median) | 1 / 1 | 7.67 / 1 | 0.90 / 1 |
| instagram: shares (total, posts with a share) | 0, 0 | 25, 1 | 0, 0 |
| instagram: shares per 1,000 reached (pooled / median post) | 0 / 0 | 11.54 / 0 | 0 / 0 |
| instagram: reach, median | 114 | 118 | 112 |
| instagram: skip rate %, mean | 42.6 | 45.5 | 43.2 |
| instagram: average watch s, mean | 25.9 | 16.9 | 12.9 |
| threads: posts scored | 9 | 9 | 10 |
| threads: likes per post (mean / median) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: shares (total, posts with a share) | 0, 0 | 0, 0 | 0, 0 |
| threads: shares per 1,000 views (pooled / median post) | 0 / 0 | 0 / 0 | 0 / 0 |
| threads: views, median | 0 | 14 | 11 |

Followers (reported; judged only on the 4-week trend):
- facebook: 13 -> 15 (+2) from 2026-12-16 to 2026-12-26; 4-week trend: +8 over 28 days (2026-11-29 to 2026-12-27)
- instagram: 3 -> 5 (+2) from 2026-12-16 to 2026-12-26; 4-week trend: +4 over 28 days (2026-11-29 to 2026-12-27)
- threads: 0 -> 0 (+0) from 2026-12-16 to 2026-12-26; 4-week trend: +0 over 28 days (2026-11-29 to 2026-12-27)

Split by format (this period):
| Format | Stories | Likes per post (mean) | Shares (all networks) |
| --- | --- | --- | --- |
| legendary-xi | 2 | 1.50 | 0 |
| regular | 7 | 1.57 | 0 |

Outlier posts (reported always; one post never decides a test alone): none.

Verdict: NOT ENOUGH DATA (scored 9 of 10 counted stories; posted but no score at the scoring age yet: 094).

```

My reading: 9 of 10 counted scored at 48 h (060,061,062,063,089,090,091,092,093); 094 too young (33.6 h; scores at the 28 Dec file). Likes per post, 3 networks summed: 1.56 mean vs compare 1.60 (the scoreboard prints no pass/fail bar for Test 4 yet, only the table; baseline 7.78 is a different period). Shares: 0 from 0 stories (bar: 3 from 2 posts). Printed verdict: NOT ENOUGH DATA. Decision Wed 30 Dec; 094 will be scored on the 28 Dec snapshot (~11:30Z) and 095 is not counted. Tests 1-3 in the same output: Test 1 DROP (printed), Tests 2 and 3 NOT ENOUGH DATA (postponed).

## 3. Per post and tables (48 h = first snapshot >= 48 h after posting). Raw output of run28.py

```
Snapshots 47 latest 2026-12-27 2026-12-27T11:36:43.959Z

## read times, 20-27 Dec
2026-12-20 2026-12-20T10:35:52.155Z
2026-12-21 2026-12-21T12:35:18.154Z
2026-12-22 2026-12-22T12:25:03.016Z
2026-12-23 2026-12-23T11:59:33.375Z
2026-12-24 2026-12-24T12:07:50.392Z
2026-12-25 2026-12-25T11:56:13.290Z
2026-12-26 2026-12-26T11:26:43.693Z
2026-12-27 2026-12-27T11:36:43.959Z

## Per post (first snapshot >=48h)
### this week
- 089 instagram posted 21 Dec 00:01Z; SCORED 2026-12-23 age 60.0h: likes 1 shares 0 saves 0 reach/plays/views den 120 (views 131) skip 27.7 watch_s 67.6 | shares/1000 0.0 likes/1000 8.33
- 089 facebook posted 21 Dec 00:03Z; SCORED 2026-12-23 age 59.9h: likes 2 shares 0 saves None reach/plays/views den 365 (views 365) skip None watch_s 9.5 | shares/1000 0.0 likes/1000 None
- 089 threads posted 21 Dec 00:02Z; SCORED 2026-12-23 age 60.0h: likes 0 shares 0 saves None reach/plays/views den 0 (views 0) skip None watch_s None | shares/1000 None likes/1000 None
- 090 instagram posted 22 Dec 00:01Z; SCORED 2026-12-24 age 60.1h: likes 0 shares 0 saves 0 reach/plays/views den 104 (views 118) skip 34.6 watch_s 83.7 | shares/1000 0.0 likes/1000 0.0
- 090 facebook posted 22 Dec 00:03Z; SCORED 2026-12-24 age 60.1h: likes 0 shares 0 saves None reach/plays/views den 143 (views 143) skip None watch_s 12.6 | shares/1000 0.0 likes/1000 None
- 090 threads posted 22 Dec 00:01Z; SCORED 2026-12-24 age 60.1h: likes 0 shares 0 saves None reach/plays/views den 0 (views 0) skip None watch_s None | shares/1000 None likes/1000 None
- 091 instagram posted 23 Dec 00:01Z; SCORED 2026-12-25 age 59.9h: likes 1 shares 0 saves 0 reach/plays/views den 111 (views 119) skip 36.7 watch_s 13.0 | shares/1000 0.0 likes/1000 9.01
- 091 facebook posted 23 Dec 00:02Z; SCORED 2026-12-25 age 59.9h: likes 0 shares 0 saves None reach/plays/views den 101 (views 101) skip None watch_s 6.7 | shares/1000 0.0 likes/1000 None
- 091 threads posted 23 Dec 00:01Z; SCORED 2026-12-25 age 59.9h: likes 0 shares 0 saves None reach/plays/views den 12 (views 12) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 092 instagram posted 24 Dec 00:01Z; SCORED 2026-12-26 age 59.4h: likes 1 shares 0 saves 0 reach/plays/views den 115 (views 130) skip 33.3 watch_s 11.9 | shares/1000 0.0 likes/1000 8.7
- 092 facebook posted 24 Dec 00:02Z; SCORED 2026-12-26 age 59.4h: likes 0 shares 0 saves None reach/plays/views den 606 (views 606) skip None watch_s 7.6 | shares/1000 0.0 likes/1000 None
- 092 threads posted 24 Dec 00:02Z; SCORED 2026-12-26 age 59.4h: likes 0 shares 0 saves None reach/plays/views den 0 (views 0) skip None watch_s None | shares/1000 None likes/1000 None
- 093 instagram posted 25 Dec 00:01Z; SCORED 2026-12-27 age 59.6h: likes 1 shares 0 saves 0 reach/plays/views den 114 (views 132) skip 26.1 watch_s 20.3 | shares/1000 0.0 likes/1000 8.77
- 093 facebook posted 25 Dec 00:02Z; SCORED 2026-12-27 age 59.6h: likes 1 shares 0 saves None reach/plays/views den 466 (views 466) skip None watch_s 10.5 | shares/1000 0.0 likes/1000 None
- 093 threads posted 25 Dec 00:01Z; SCORED 2026-12-27 age 59.6h: likes 0 shares 0 saves None reach/plays/views den 0 (views 0) skip None watch_s None | shares/1000 None likes/1000 None
- 094 instagram posted 26 Dec 02:01Z; TOO YOUNG (33.6h at latest snap 2026-12-27); latest read: likes 1 shares 0 saves 0 reach/plays/views den 112 (views 122) skip 42.9 watch_s 13.5 | shares/1000 0.0 likes/1000 8.93
- 094 facebook posted 26 Dec 02:02Z; TOO YOUNG (33.6h at latest snap 2026-12-27); latest read: likes 0 shares 0 saves None reach/plays/views den 279 (views 279) skip None watch_s 6.4 | shares/1000 0.0 likes/1000 None
- 094 threads posted 26 Dec 02:02Z; TOO YOUNG (33.6h at latest snap 2026-12-27); latest read: likes 0 shares 0 saves None reach/plays/views den 2 (views 2) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 095 instagram posted 27 Dec 02:02Z; TOO YOUNG (9.6h at latest snap 2026-12-27); latest read: likes 0 shares 0 saves 0 reach/plays/views den 113 (views 121) skip 39.3 watch_s 12.1 | shares/1000 0.0 likes/1000 0.0
- 095 facebook posted 27 Dec 02:04Z; TOO YOUNG (9.5h at latest snap 2026-12-27); latest read: likes 0 shares 0 saves None reach/plays/views den 201 (views 201) skip None watch_s 7.2 | shares/1000 0.0 likes/1000 None
- 095 threads posted 27 Dec 02:03Z; TOO YOUNG (9.6h at latest snap 2026-12-27); latest read: likes 0 shares 0 saves None reach/plays/views den 0 (views 0) skip None watch_s None | shares/1000 None likes/1000 None
### last week
- 056 instagram posted 14 Dec 00:02Z; SCORED 2026-12-16 age 63.8h: likes 4 shares 0 saves 0 reach/plays/views den 124 (views 134) skip 36.6 watch_s 13.8 | shares/1000 0.0 likes/1000 32.26
- 056 facebook posted 14 Dec 00:03Z; SCORED 2026-12-16 age 63.7h: likes 1 shares 0 saves None reach/plays/views den 201 (views 201) skip None watch_s 6.0 | shares/1000 0.0 likes/1000 None
- 056 threads posted 14 Dec 00:03Z; SCORED 2026-12-16 age 63.8h: likes 0 shares 0 saves None reach/plays/views den 1 (views 1) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 080 instagram posted 15 Dec 00:02Z; SCORED 2026-12-17 age 59.4h: likes 0 shares 0 saves 0 reach/plays/views den 109 (views 120) skip 37.6 watch_s 13.2 | shares/1000 0.0 likes/1000 0.0
- 080 facebook posted 15 Dec 00:03Z; SCORED 2026-12-17 age 59.4h: likes 1 shares 0 saves None reach/plays/views den 205 (views 205) skip None watch_s 11.7 | shares/1000 0.0 likes/1000 None
- 080 threads posted 15 Dec 00:02Z; SCORED 2026-12-17 age 59.4h: likes 0 shares 0 saves None reach/plays/views den 10 (views 10) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 059 instagram posted 16 Dec 00:01Z; SCORED 2026-12-18 age 58.9h: likes 0 shares 0 saves 0 reach/plays/views den 108 (views 116) skip 45.8 watch_s 12.7 | shares/1000 0.0 likes/1000 0.0
- 059 facebook posted 16 Dec 00:03Z; SCORED 2026-12-18 age 58.9h: likes 1 shares 0 saves None reach/plays/views den 203 (views 203) skip None watch_s 6.3 | shares/1000 0.0 likes/1000 None
- 059 threads posted 16 Dec 00:02Z; SCORED 2026-12-18 age 58.9h: likes 0 shares 0 saves None reach/plays/views den 12 (views 12) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 060 instagram posted 17 Dec 00:01Z; SCORED 2026-12-19 age 58.4h: likes 2 shares 0 saves 0 reach/plays/views den 107 (views 117) skip 40.6 watch_s 12.1 | shares/1000 0.0 likes/1000 18.69
- 060 facebook posted 17 Dec 00:03Z; SCORED 2026-12-19 age 58.4h: likes 0 shares 0 saves None reach/plays/views den 197 (views 197) skip None watch_s 4.2 | shares/1000 0.0 likes/1000 None
- 060 threads posted 17 Dec 00:02Z; SCORED 2026-12-19 age 58.4h: likes 0 shares 0 saves None reach/plays/views den 26 (views 26) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 061 instagram posted 18 Dec 00:01Z; SCORED 2026-12-20 age 58.6h: likes 1 shares 0 saves 0 reach/plays/views den 109 (views 2) skip 100 watch_s 1.1 | shares/1000 0.0 likes/1000 9.17
- 061 facebook posted 18 Dec 00:03Z; SCORED 2026-12-20 age 58.5h: likes 0 shares 0 saves None reach/plays/views den 118 (views 118) skip None watch_s 3.9 | shares/1000 0.0 likes/1000 None
- 061 threads posted 18 Dec 00:02Z; SCORED 2026-12-20 age 58.6h: likes 0 shares 0 saves None reach/plays/views den 36 (views 36) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 062 instagram posted 19 Dec 02:02Z; SCORED 2026-12-21 age 58.5h: likes 1 shares 0 saves 1 reach/plays/views den 115 (views 129) skip 47.8 watch_s 13.7 | shares/1000 0.0 likes/1000 8.7
- 062 facebook posted 19 Dec 02:03Z; SCORED 2026-12-21 age 58.5h: likes 1 shares 0 saves None reach/plays/views den 214 (views 214) skip None watch_s 5.0 | shares/1000 0.0 likes/1000 None
- 062 threads posted 19 Dec 02:03Z; SCORED 2026-12-21 age 58.5h: likes 0 shares 0 saves None reach/plays/views den 4 (views 4) skip None watch_s None | shares/1000 0.0 likes/1000 None
- 063 instagram posted 20 Dec 02:01Z; SCORED 2026-12-22 age 58.4h: likes 1 shares 0 saves 0 reach/plays/views den 117 (views 122) skip 36.8 watch_s 10.0 | shares/1000 0.0 likes/1000 8.55
- 063 facebook posted 20 Dec 02:03Z; SCORED 2026-12-22 age 58.4h: likes 1 shares 0 saves None reach/plays/views den 193 (views 193) skip None watch_s 7.4 | shares/1000 0.0 likes/1000 None
- 063 threads posted 20 Dec 02:02Z; SCORED 2026-12-22 age 58.4h: likes 0 shares 0 saves None reach/plays/views den 0 (views 0) skip None watch_s None | shares/1000 None likes/1000 None

### Weeks vs baseline

| Metric | this wk 21-27 Dec scored | wk before 14-20 Dec scored | baseline 020-028 (latest <18 Nov) |
|---|---|---|---|
| Stories scored | 5 (089,090,091,092,093) | 7 (056,059,060,061,062,063,080) | 9 (020,021,022,023,024,025,026,027,028) |
| Likes per post, 3 networks summed (mean / median) | 1.40 / 1 | 2 / 2 | 7.78 / 1 |
| IG likes per post (mean) | 0.80 | 1.29 | 7.67 |
| FB reactions per post (mean) | 0.60 | 0.71 | 0.11 |
| Threads likes per post (mean) | 0 | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 0 / 0 | 0 / 0 | 25 / 11.54 |
| IG likes per 1,000 reached (pooled) | 7.09 | 11.41 | 31.84 |
| IG saves total | 0 | 1 | 5 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / 0 | 0 / 0 |
| IG reach median | 114 | 109 | 118 |
| IG skip rate % mean | 31.68 | 49.31 | 45.47 |
| IG avg watch s mean | 39.29 | 10.95 | 16.94 |
| FB plays median | 365 | 201 | 4 |
| Threads views median | 0 | 10 | 14 |

### By format

| Metric | this wk regular (090,091,092,093,094? scored only) | this wk 089 (cd5 Shearer) | cd 1-4 (060-063) | cd 5-10 (089-094) | prev wk non-countdown (056,080,059) | baseline regular | baseline on-this-day | baseline quiz |
|---|---|---|---|---|---|---|---|---|
| Stories scored | 4 (090,091,092,093) | 1 (089) | 4 (060,061,062,063) | 5 (089,090,091,092,093) | 3 (056,059,080) | 6 (020,021,023,024,027,028) | 2 (022,025) | 1 (026) |
| Likes per post, 3 networks summed (mean / median) | 1 / 1 | 3 / 3 | 1.75 / 2 | 1.40 / 1 | 2.33 / 1 | 10.67 / 1.50 | 3 / 3 | 0 / 0 |
| IG likes per post (mean) | 0.75 | 1 | 1.25 | 0.80 | 1.33 | 10.50 | 3 | 0 |
| FB reactions per post (mean) | 0.25 | 2 | 0.50 | 0.60 | 1 | 0.17 | 0 | 0 |
| Threads likes per post (mean) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 25 / 13.71 | 0 / 0 | 0 / 0 |
| IG likes per 1,000 reached (pooled) | 6.76 | 8.33 | 11.16 | 7.09 | 11.73 | 34.54 | 25.75 | 0 |
| IG saves total | 0 | 0 | 1 | 0 | 0 | 5 | 0 | 0 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / - | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| IG reach median | 112.50 | 120 | 112 | 114 | 109 | 126.50 | 116.50 | 110 |
| IG skip rate % mean | 32.67 | 27.70 | 56.30 | 31.68 | 40 | 42.52 | 48.30 | 57.50 |
| IG avg watch s mean | 32.20 | 67.64 | 9.22 | 39.29 | 13.25 | 20.38 | 9.86 | 10.44 |
| FB plays median | 304.50 | 365 | 195 | 365 | 203 | 4.50 | 2.50 | 199 |
| Threads views median | 0 | 0 | 15 | 0 | 10 | 13 | 15 | 3 |

### Test 4 counted vs compare

| Metric | counted 060-063,089-094 | compare 075,076,079,052,077,054,078,056,080,059 |
|---|---|---|
| Stories scored | 9 (060,061,062,063,089,090,091,092,093) | 10 (052,054,056,059,075,076,077,078,079,080) |
| Likes per post, 3 networks summed (mean / median) | 1.56 / 2 | 1.60 / 1 |
| IG likes per post (mean) | 1 | 0.90 |
| FB reactions per post (mean) | 0.56 | 0.70 |
| Threads likes per post (mean) | 0 | 0 |
| IG shares total / per 1,000 reached (pooled) | 0 / 0 | 0 / 0 |
| IG likes per 1,000 reached (pooled) | 8.89 | 7.97 |
| IG saves total | 1 | 1 |
| FB shares total / per 1,000 plays (pooled) | 0 / 0 | 0 / 0 |
| Threads reposts+shares total / per 1,000 views | 0 / 0 | 0 / 0 |
| IG reach median | 114 | 112 |
| IG skip rate % mean | 42.62 | 43.18 |
| IG avg watch s mean | 25.93 | 12.88 |
| FB plays median | 197 | 207 |
| Threads views median | 0 | 11 |

## outliers (likes summed over 3 networks, scored)
this week {89: 3, 90: 0, 91: 1, 92: 1, 93: 2} median 1 3x 3 >3x: []
last week {56: 5, 59: 1, 80: 1, 60: 2, 61: 1, 62: 2, 63: 2} median 2 3x 6 >3x: []
test4 {60: 2, 61: 1, 62: 2, 63: 2, 89: 3, 90: 0, 91: 1, 92: 1, 93: 2} median 2 3x 6 >3x: []

## shares on any network (latest read, all obs)
facebook 35 1095553326848475 max shares 1 latest 1
instagram 70 18034025873906268 max shares 12 latest 12
facebook 72 1668195904754132 max shares 1 latest 1
facebook None 1419297047928388_122114384649522790 max shares 1 latest 1

## format check: stories 0-95 with formats from frontmatter

```


### Notes on the tables
- Today's 28 Dec-posted 064 is not counted here (posted 28 Dec 00:03Z).
- Too young: 094 (33.6 h), 095 (9.6 h) on all three networks; they score on the 28 Dec and 29 Dec files.
- Likes = IG likes + FB reactions + Threads likes. Threads likes are 0 on every post; Threads views are 0 on 089, 090, 092, 093, 095 (and 063), 12 on 091, 2 on 094. Whether the 0 views are real or an empty read is unconfirmed.
- Broken/odd rows: (a) 061 IG views 2, skip 100%, avg watch 1.1 s, frozen on every read from 18 Dec; (b) 089 IG avg watch 67.6 s and 090 IG avg watch 83.7 s are identical on every read since the first, far above reel length and 5-6x the others, so treat as suspect; they make this week's IG watch mean 39.29 s (excluding 089 and 090: 15.07 s, skip 32.03%, from run28c); (c) IG skip rate this week mean 31.68% is the lowest recorded, partly the same oddity; (d) FB plays 606 (092) and 466 (093) are well above the ~100-365 usual, but not above 3x the week median (365).
- >3x median: none, by likes (3 networks summed) in any window (this week median 1, 3x = 3; 089 has 3 = not above), none by IG reach or FB plays.
- Format split: this week 089-093 are all countdown days 5-9 (regular format, all Premier League at Christmas). Countdown days 1-4 (060-063): likes mean 1.75 / median 2, IG likes/1000 reached 11.16, IG skip 56.3% (061's 100% inflates), IG watch 9.22 s. Days 5-9 scored (089-093): likes 1.40 / 1, IG likes/1000 7.09, FB plays median 365 (vs 195 on days 1-4). Formats in the window: 059 is the only on-this-day; the scoreboard's Test 4 split lists 2 legendary-xi and 7 regular stories; no quiz or comparison posted 14-27 Dec.

## 4. TikTok and YouTube lifetime counts (live.json, read 2026-12-28T04:32:52Z). NOT 48 h scores.
Raw: out-b.txt.

```
## TikTok / YouTube lifetime (NOT 48h scores)
story | posted | age h at read | TT views/likes/shares/comments | YT views/likes/comments | YT title
056 | 2026-12-14T00:06:40.000Z | 340.4 | 256/12/0/0 | 8/0/0 | Cameroon 1 Argentina 0
080 | 2026-12-15T00:05:56.000Z | 316.4 | 645/12/0/0 | 447/7/0 | Christian Eriksen
059 | 2026-12-16T00:05:51.000Z | 292.5 | 270/6/0/0 | 12/0/0 | Greaves v Kaká
060 | 2026-12-17T00:05:35.000Z | 268.5 | 443/16/0/0 | 865/14/0 | Parma
061 | 2026-12-18T00:06:05.000Z | 244.4 | 157/11/0/0 | 681/9/1 | France
062 | 2026-12-19T02:05:43.000Z | 218.5 | 310/7/1/0 | 410/6/0 | Rivaldo v Valencia
063 | 2026-12-20T02:05:26.000Z | 194.5 | 696/20/0/0 | 120/0/0 | Zlatan Ibrahimović
089 | 2026-12-21T00:05:31.000Z | 172.5 | 370/11/0/0 | 1167/9/0 | Alan Shearer
090 | 2026-12-22T00:05:08.000Z | 148.5 | 515/18/0/0 | 762/13/0 | Ruud van Nistelrooy
091 | 2026-12-23T00:05:22.000Z | 124.5 | 486/12/0/0 | 970/13/0 | Frank Lampard
092 | 2026-12-24T00:05:07.000Z | 100.5 | 557/13/0/0 | 330/7/0 | Michael Owen
093 | 2026-12-25T00:04:34.000Z | 76.5 | 406/9/0/0 | 1054/10/0 | Gary Speed
094 | 2026-12-26T02:05:30.000Z | 50.5 | 93/1/0/0 | 743/8/0 | Harry Kewell
095 | 2026-12-27T02:06:21.000Z | 26.4 | 506/12/0/0 | 546/6/0 | Steven Gerrard

YouTube near-zeros (<=15 views) among posts since 30 Nov:
56 2026-12-14 8 0 'Cameroon 1 Argentina 0'
59 2026-12-16 12 0 'Greaves v Kaká'
64 2026-12-28 11 0 'Super Depor'
all YT views since 14 Dec: [(56, 8), (59, 12), (60, 865), (61, 681), (62, 410), (63, 120), (64, 11), (80, 447), (89, 1167), (90, 762), (91, 970), (92, 330), (93, 1054), (94, 743), (95, 546)]
YT titles with "#shorts": []
any shares>0 live.json: [('tiktok', 62, 1, '2026-12-19'), ('tiktok', 70, 1, '2026-12-02'), ('tiktok', 41, 1, '2026-11-29')]
TT counts 30 YT 22 tiktok followers 3 yt 35
```

YouTube near-zeros (<=15 views, since 30 Nov, from out-b.txt): 056 (8 views), 059 (12), 064 (11, posted 28 Dec 00:07Z, too young). 071 is outside this script's window and was not re-checked. No YouTube title in the current list contains "#shorts" (script search returned an empty list), so the " #shorts" pattern cannot be what separates them now; titles are plain names or "X v Y". Every post 060-063 and 089-095 has 120 to 1,167 views, including 062 "Rivaldo v Valencia" (410). Cause of the two near-zeros: unconfirmed. TikTok views run 93 (094) to 696 (063); TikTok shares: 062 has 1.

## 5. Followers
Snapshots (FB, IG, Threads) and live.json (YouTube, TikTok). Raw: out-c.txt. The 30 Nov and 7 Dec snapshot files are missing; for those weeks I use the scoreboard's printed 29 Nov / 6 Dec values.
| Date | FB | IG | Threads | YouTube | TikTok |
|---|---|---|---|---|---|
| 16 Nov | 3 | 1 | 0 | 6 | 0 |
| 23 Nov | 6 | 1 | 0 | 16 | 0 |
| 29-30 Nov | 9 (29 Nov) | 1 | 0 | 23 | 0 |
| 6-7 Dec | 11 (6 Dec) | 1 | 0 | 24 | 0 |
| 13-14 Dec | 12 | 1 (14 Dec) | 0 | 29 | 2 |
| 21 Dec | 14 | 4 | 0 | 31 | 2 |
| 27 Dec (28 Dec for YT/TikTok) | 17 | 5 | 0 | 35 | 3 |
This week (21 -> 27 Dec): FB +3, IG +1, Threads +0; YouTube 31 -> 35 (+4), TikTok 2 -> 3 (+1) to the 28 Dec 04:32Z live read. Daily FB: 14 until 25 Dec, 15 on 26 Dec, 17 on 27 Dec; IG 4 until 25 Dec, 5 on 26 Dec. 4-week trend (scoreboard, 29 Nov to 27 Dec): FB +8, IG +4, Threads +0. YouTube/TikTok follow the same direction up.
Followers block as printed in Test 4:

```
- facebook: 13 -> 15 (+2) from 2026-12-16 to 2026-12-26; 4-week trend: +8 over 28 days (2026-11-29 to 2026-12-27)
- instagram: 3 -> 5 (+2) from 2026-12-16 to 2026-12-26; 4-week trend: +4 over 28 days (2026-11-29 to 2026-12-27)
- threads: 0 -> 0 (+0) from 2026-12-16 to 2026-12-26; 4-week trend: +0 over 28 days (2026-11-29 to 2026-12-27)
```

## 6. Extras (900-999)
None found posted 21-27 Dec: no snapshot post with story >= 900 since 14 Dec, and sent.json has no 9xx entry since 21 Dec (social entries are the dailies 089-095 and 064 on 28 Dec only). 917-918 stay drafts (916 has no story file). The only extra facebook items with story=None are one daily page post each day 21-27 Dec (ids 1419297047928388_12211797... to ..._122119533...), which are not Reels.

## 7. Shares on any network, 21-27 Dec
None. Every 089-095 post has 0 shares on IG, FB and Threads (this week and the scored window). The only share counts in the snapshots belong to older posts and did not change this week (IG 70: 12, from 2 Dec; FB 35, 72: 1 each; unchanged to 27 Dec). live.json: TikTok shares for 062 (1, posted 19 Dec), 070 and 041 (1 each, earlier). So the only share in the 14-27 Dec window is the 1 TikTok share on 062 (not a 48 h score; below the bar of 3 from 2 posts).

## 8. Routes tried
Everything needed was in the repo and live.json reflog; nothing blocked. (yt-dlp not needed: live.json already carries TikTok and YouTube counts.) The 28 Dec snapshot not yet in; reads of today's Threads view counts are still low.

**Correction (master, after the growth-verifier, 28 Dec):** the "#shorts" check above searched `live.json`'s `title`
field, which `scripts/live-stats.ts` fills from our own story files, not YouTube's titles. The public YouTube titles
(yt-dlp, logged out) of 056 and 059 do end in " #shorts", as do 12 of the newest 30 Shorts (including 090, 762 views).
The lead stays open and weak; the line above is withdrawn.
