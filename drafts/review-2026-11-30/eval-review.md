# Reel-evaluator review (third), Monday 30 Nov 2026

Review mode (owner, 16 Nov 2026). Inputs: `data/eval-log.json` (18 entries), `data/sent.json` (Reel checksums),
`data/metrics/2026-11-19.json` to `2026-11-29.json`, 115 live.json versions in the local reflog of `origin/live-stats`
(newest read 2026-11-30T04:37Z), git log on all branches since 21 Nov, owner-taste.md, lessons.md, story-development.md,
`docs/growth-log.md`, `docs/incidents/`, `drafts/*` and the sample folders' PROVENANCE, CHECK and gate files.
Nothing in the rubric was changed. `npm run verify`: 0 errors, 35 warnings (all Facebook-scheduling warnings for 050-058,
none about this work).

## 1. 48-hour outcomes written to eval-log

Only four logged entries were posted since the 23 Nov review: 033 and 034 (finalised from provisional) and 036 and 037
(new). Each was matched to its post by the Reel checksum in `data/sent.json` (sha1 of the sample folder's `final.mp4`
re-checked today: 033 1b88599f, 034 20a9b8b8, 036 44e528d9, 037 18257b28 all match). Instagram, Facebook and Threads come
from the first 13:00 SGT snapshot at least 48 h after posting. TikTok and YouTube come from the first live.json read at
least 48 h after that network's own post time.

| Entry | Gate 2 as logged | Snapshot (age) | IG reach / likes / shares / saves | IG skip / avg watch | FB plays / reactions / shares | Threads views / likes / reposts | TikTok views / likes / shares (age) | YouTube views / likes / shares (age) | IG shares per 1,000 reached | All networks, shares per 1,000 |
|---|---|---|---|---|---|---|---|---|---|---|
| 033 Trautmann | 13 pass | 11-23 (61.6 h) | 127 / 1 / 0 / 0 | 45.2% / 12.2 s | 264 / 0 / 0 | 5 / 0 / 0 | 578 / 26 / 2 (50.5 h) | 814 / 11 / 0 (50.5 h) | 0 | 1.12 |
| 034 Giroud | 12 pass (pre-fix; 14 projected, not re-scored) | 11-24 (61.5 h) | 512 / 15 / 1 / 4 | 29.7% / 17.7 s | 899 / 3 / 0 | 13 / 0 / 0 | 334 / 8 / 0 (48.1 h) | 1,230 / 12 / 0 (48.1 h) | 1.95 | 0.33 |
| 036 Agüero | 12 FAIL (fixes applied, never re-scored) | 11-26 (62.7 h) | 128 / 0 / 0 / 0 | 54.3% / 16.8 s | 208 / 1 / 0 | 26 / 0 / 0 | 343 / 5 / 0 (48.7 h) | 334 / 2 / 0 (48.7 h) | 0 | 0 |
| 037 Best v Maradona | 13 pass | 11-27 (62.7 h) | 1,209 / 46 / 0 / 1 | 33.0% / 18.2 s | 197 / 0 / 0 | 6 / 0 / 0 | 111 / 10 / 0 (68.0 h*) | 1,008 / 14 / 0 (68.0 h*) | 0 | 0 |

*037 went to TikTok and YouTube four hours late (04:12Z). The reads before 68 h were 44.8-45.9 h old.
"All networks" = (IG shares + FB shares + Threads reposts + TikTok shares + YouTube shares) / (IG reach + FB plays +
Threads views + TikTok views + YouTube views). YouTube shares come from live.json only and were never checked in Studio.

Earlier scored entries, from the 23 Nov outcomes, for comparison: 028 (gate 2 13): IG 235 reached, 0 shares; all networks 0.49 per 1,000 (1 TikTok
share). 031 Ronaldinho v2 (14 logged, 13 as built): IG 124, 0 shares; 0 per 1,000. 910 Henry v2 (14): IG 1,277, 1 share; 0.73 per 1,000.

### Reels posted in the window that were never logged (gate skipped): process finding

| Story | Posted (UTC) | Gate evidence | Outcome (not written to eval-log; no entry to attach it to) |
|---|---|---|---|
| 032 Pochettino v6 | 20 Nov | Independent gate 3 failed it 10/12; installed on the builder's own check (23 Nov finding) | IG 125 / 0 shares, skip 33.9%; FB 206; TikTok 319 / 0; YouTube 462 / 0 (48 h) |
| 035 Leeds at Chelsea | 23 Nov 02:43 | Gate 3 by an independent verifier: 10/14 FAIL, re-check 12/14 PASS (`~/Developer/football-stories-samples/trend-leeds-chelsea/gate3-verifier.md`, `gate3-self.md`). No gate 1 or 2 found. Never entered in eval-log. sha1 97c3f09a matches `trend-leeds-chelsea/final.mp4` | IG 118 / 0, skip 49.6%; **FB 215 plays, 1 share**; TikTok 366 / 0; YouTube 424 / 0; 0.89 per 1,000 |
| 038 Weah | 26 Nov | None found | IG 120 / 0, skip 41.7%; FB 249 / 0; TikTok 464 / **1 share**; YouTube 1,209 / 0; 0.49 per 1,000 |
| 039 Celtic | 27 Nov | None (`drafts/reels-2026-11-22/039-script.md`: "Not voiced, not evaluated yet") | IG 122 / 0, skip 56.6%; FB 250 / 0; TikTok 100 / 0 (72.9 h); YouTube 313 / 0 |
| 040 Riquelme v Ronaldinho | 28 Nov 06:04 | None (CHECK.md is a build check, not a rubric score) | **Provisional, 31.9 h** (11-29 snapshot): IG 128 / 0, skip 47.3%; FB 334; TikTok 530 / 1 share (46.5 h) |
| 041 Camp Nou 1999 | 29 Nov | None (CHECK.md is a build check) | **Provisional, 11.9 h**: IG 120 / 0, skip 55.8%; TikTok 118 / 1 share (26.5 h) |
| 042 Leicester | 30 Nov 00:02 | None | Too young (4.6 h in live.json: IG 129 views) |

Also built with no eval-log entry: 043 and 045-054 (commits 9940f5c, cc4b07f). So none of the last 7 posted Reels and
none of the 11 queued ones has a logged gate score. The evaluator cannot calibrate on work it never sees. This is the
biggest finding of the week.

## 2. Owner verdicts

- 033, 034, 036, 037: **not found** (re-searched 30 Nov: git log messages since 21 Nov on all branches, owner-taste.md
  (unchanged since 19 Nov), lessons.md, story-development.md, growth-log, incidents, drafts, sample-folder files). The
  7 Nov owner rejection of a Trautmann sample is an earlier, different build, and is not counted for 033. The 034
  Defoe-page decision is still unrecorded.
- 035 Leeds at Chelsea (not in eval-log): **approved**. Commit 6698677 says "Owner approved the script (v3) and the clip on 22 Nov 2026" (the commit's words,
  not the owner's).
- 038-042: not found.
- No owner rejection was recorded this week, so there is no new evaluator miss to count. With verdicts this sparse, the
  evaluator's own score (how often the owner finds a problem it passed) can't be measured.

## 3. Do the gates predict anything? (n stated)

**Shares (gate 2 vs shares per 1,000).** n = 7 posted gate-2 entries (028, 031, 910, 033, 034, 036, 037). Logged totals
are 12-14, so there is almost no spread to predict with.
- With at least 1 share: 028 (13), 910 (14), 033 (13), 034 (12). Mean 13.0.
- With 0 shares: 031 (14 logged, 13 built), 036 (12, failed), 037 (13). Mean 13.0.
- Pooled, gated posts: 6 shares / 15,660 = 0.38 per 1,000. Ungated posts at 48 h (032, 035, 038, 039): 2 / 5,113 =
  0.39 per 1,000. No difference.
- **The gates predict nothing about shares yet.** Shares are 0-2 per post, so one share moves any rate.

**Criterion level.** Only S1, S2, S3, S5 and S7 ever scored below 2 on a posted entry, and most of those are pre-fix
scores (034, 036). S7 (length) is the only one with any pattern, and it runs the wrong way: all 3 posts marked down for
length (028, 033, 034, S7=1) got a share, against 1 of 4 at S7=2. That is n=7 with a one-sided Fisher p of about 0.11:
noise-level, but it is the opposite of what the rubric assumes.

**Reach.** The gate-2 score does not separate the posts that got past Instagram's first batch of about 120. 037 (13)
reached 1,209 and 033 (13) reached 127. 910 and 031 both scored 14 logged and reached 1,277 and 124. What does separate
them is the one gate-1 criterion that is never scored now, P2 (a famous name). See proposal 9.

**Owner verdicts.** Across all 18 entries, gates and owner agree in every case where both exist: 028 v5/v6 failed 4 of 4
and the owner rejected them; 031 and 910 passed and the owner approved them; 028 passed gates 1-2 and was approved. The
one known miss is still the Pochettino final-v8 script, which was scored 14/14 outside the log and whose hook the owner
then rejected. n with an owner verdict = 9 entries plus that one unlogged score. Too few to call the gates reliable, and
the gap is widening because nothing has been logged since 18 Nov.

**What the share-earners had that the rubric misses.** Only Denmark 021 is a real share-earner: 25 IG shares at 1,101
reached, 9 Nov, older format. Its hook names no one ("They hadn't qualified. Ten days before kick-off they were in. Three weeks later,
champions."): an underdog arc in three short beats. Every other post has 0-2 shares, too few to read. The new data point
is negative: 037 joins Zidane 908 as "high reach, no shares" (1,209 and 1,488 reached on IG, 0 shares on all five
networks). Famous-name nostalgia gets reach and likes (46 and 29 IG likes), not sends.

## 4. Rubric proposals, revisited (for the owner to confirm; nothing changed)

| # | 23 Nov proposal | New evidence | Now | Confidence (n) |
|---|---|---|---|---|
| 1 | Use 908 Zidane as the "high reach, no shares" example, not a "high shares" one | 037: 1,209 IG reached, 46 likes, 0 shares anywhere | **Strengthen**: list 908 and 037 as the two examples; Denmark 021 is the only high-share example | High (n=2 for "reach without shares") |
| 2 | Add a "send-to" criterion (would a fan send it to a named friend?) | Nothing new; the share test is read on 2 Dec | **Keep, undecided**: decide with the share test | Low |
| 3 | Stricter hook and question scores (the parked P1/P4) | No new owner rejection; split-verdict closings (034, 035, 037, 038, 039) got 3 shares, the open questions (033, 036) got 2 | **Keep, no change**: wait for the 2 Dec share-test read | Moderate on taste, none on numbers (n=7) |
| 4 | Every gate result goes into eval-log; scores given after the owner's verdict are marked retrospective | 0 entries for 7 posted Reels (035, 038-042) and 11 queued ones (043, 045-054). 035's independent gate 3 (10 → 12/14) exists only in a sample folder | **Strengthen**: a story can't be installed until its gate-2 and gate-3 rows are in eval-log, and they score the words actually built (034 and 036 logged pre-fix scores only). `npm run verify` could warn when a story with `narratedReel` has no eval-log row | High |
| 5 | Score facts on the evidence even when the owner settles a figure | No new case in two weeks | **Withdraw for now** (park); bring back when a case arises | Low |
| 6 | A plain news hook can't score S1=2; it must plant a question the headlines don't answer | 035's news-tied hook ("Leeds hadn't won at Stamford Bridge since 1999...") stayed at 118 reached, skip 49.6% | **Keep** | Moderate on taste (owner rejection), low on numbers (n=3: 031, 032, 035) |
| 7 | No install after an independent gate-3 fail without a new independent pass; re-score after fixes | 035 did it right (fail 10, independent re-check 12, then install). 036 went out after a failed gate 2 with fixes applied and no re-score | **Keep, widen to gate 2**: a failed gate 2 is re-scored on the edited script before voicing | High (process) |
| 8 | Word count (S7) should not decide pass or fail, or should be measured by spoken time (55 s or less) | All 3 S7=1 posts got a share (028, 033 2 TikTok shares, 034); 036, the shortest (126 words), had the worst skip (54.3%) | **Strengthen slightly**: make S7 a note, not a scored criterion, or score spoken time | Low to moderate (n=7, Fisher p about 0.11) |

**New proposal 9: score the famous name every time (P2), on line 0.** Gate 1 has not been run on any Reel since 16 Nov,
so P2 ("a global name or moment") is never scored, and gate 2 has nothing like it. In the current narrated format
(16-29 Nov plus the extras 908, 910 and 911), Instagram 48 h reach above 200, i.e. getting out of the first batch of about 120:
- **A global star named in line 0:** 5 of 7 got out: 028 Messi 235, 034 Henry 512, 037 Best and Maradona 1,209, 908
  Zidane 1,488, 910 Henry 1,277. The two that didn't: 031 Ronaldinho 124 (plain news hook) and 911 Ronaldo 6 (an
  Instagram delivery anomaly).
- **No star named:** 0 of 8 got out: 029, 030, 032, 033, 035, 036, 038, 039 (118-128). 040 and 041 are also at
  the floor provisionally.
- 038 and 040 hid the star's name ("The world's best footballer", "A Ballon d'Or winner").

One-sided Fisher p is about 0.007, or about 0.003 without 911. **But** I found this pattern after looking at the data, and it
is confounded: the escapers also have the lowest skip (29.7-40%), and three are "X v Y" legend pages. In the older
format before 16 Nov, star-named hooks stayed at the floor (013 Henry/Kaká, 016 Owen/Beckham, 019 Torres, 022 Van
Persie/Salah, 900 Ronaldo). It predicts reach, not shares (037 and 908 had 0).

Proposal: run gate 1 for every daily Reel, or add to S1 that line 0 names a global star or moment by name (no
"a Ballon d'Or winner" riddles). Treat it as a test over at least 7 posts, as evaluators.md requires. Confidence:
moderate for reach (n=15), none for shares.

**New proposal 10 (process): record which version was scored.** Each eval-log row names the sha1 of the scored
`lines.json`, or of the `final.mp4` for gate 3. At 48 h the outcome is then matched to the exact words scored, not to a
pre-fix draft. This cost a mapping caveat on 031, 034 and 036.

## What I couldn't check

- The 30 Nov snapshot had not landed when I last looked (2026-11-30 04:48 UTC after `git fetch`; this week snapshots landed between 13:06 and 15:42 UTC).
  So 040 stays provisional at 31.9 h, and 041 and 042 are too young. 040 is scored from `data/metrics/2026-11-30.json`, 041
  from 12-01 and 042 from 12-02. None of them has an eval-log entry to attach the outcome to.
- TikTok watch time and retention are in TikTok Studio only (owner's login). YouTube shares were never checked in Studio.
- I didn't re-watch any Reel or re-score any gate. This was a review, not a gate.

Routes tried:
- `git pull --ff-only`: refused ("Cannot fast-forward to multiple branches"). `git fetch origin` worked; local main =
  origin/main, and the newest snapshot on origin/main is 2026-11-29.
- data/metrics snapshots 2026-11-19 to 2026-11-29: read (Instagram is under `posts`, Facebook under `reels`).
- `git show origin/live-stats:live.json` keeps only the last 3 posts per network. The local reflog of origin/live-stats
  gave 115 older versions back to 19 Nov, used for TikTok and YouTube at 48 h or more.
- data/sent.json reel sha1 against `shasum` of the sample-folder and assets/reels files: matched for 032, 033, 034, 035, 036, 037, 038, 039,
  040, 041, 042.
- Owner verdicts: git log on all branches, owner-taste.md, lessons.md, story-development.md, growth-log, incidents,
  drafts, sample-folder PROVENANCE/CHECK/gate files, project memory. Only the 035 approval was found.
- 912 Bodø/Glimt extra: still `draft: true`, absent from sent.json and live.json, so not posted.
- No browser was opened.
