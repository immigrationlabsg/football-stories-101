# Reel-evaluator review (sixth), Monday 21 Dec 2026

Review mode (owner, 16 Nov 2026). Inputs:
- `data/eval-log.json`: 64 entries at the start, including the 20 Dec rows for 916-918 written by another session. Those rows were not touched.
- `data/sent.json` (post times and Reel sha1).
- `data/metrics/2026-12-14.json` to `2026-12-20.json`, each read by its own `read_at`.
- 183 versions of `live.json` from the local reflog of `origin/live-stats` (newest read 21 Dec 04:40Z, after `git fetch`).
- The `reels` release (asset dates and sha256).
- Sample folders: `story-080`, `story-059-v2` to `story-063-v2`, `story-089` and `story-089-fix`, `batch-21dec/*`.
- `docs/fact-checks`, `data/new-style.json` and the git log since 14 Dec.

All numbers come from a script (`/tmp/evalrev3/outcomes.py`). Its 054 TikTok and YouTube 48 h reads equal the ones logged on 14 Dec. The rubric and evaluators.md were not changed. `npm run verify`: 0 errors, 43 warnings. The warnings are about the story mix, "on this day" slots, Facebook scheduling for 090-096, 064 and 065, and stories running out on 30 Dec. None of them is about this work.

## 1. 48-hour outcomes (written to eval-log)

**What changed in eval-log** (64 entries before, 71 after; checked with `diff` against `eval-log.before.json`):
- Three outcome fields were filled. 054 and 078 went from "PROVISIONAL" to final, and 056 from a "pending" string to a final outcome. The 14 Dec derby note on 078 is kept inside its new note.
- Seven rows were added with `"flag": "no gate score before install"`: 080, 059, 060, 061 and 062 (062 provisional), 063 (provisional) and 089 (pending).
- No score, verdict or other row changed. The diff touches only lines 3443-3566 (the three outcome fields) and adds lines after the old last row.

**Checksums.** The sha1 in `sent.json` equals the sha1 of the sample-folder `final.mp4` for all 7 new Reels (080, 059-v2 to 063-v2, and 089 = 089-fix).

**Snapshot timing.** From 16 Dec the runs land at 10:30-15:50 UTC, so this week's posts are scored at 58-64 h. The exception is 078: reads at 43.9 h (15 Dec file), 70.9 h (16 Dec 00:56Z, overwritten by the next run; git b1607e6) and 85.8 h; it is scored from the file at 85.8 h. [Corrected by the master session, 21 Dec, after the growth-verifier.]

| Story (posted) | Snapshot (age) | IG reach / likes / shares / saves | IG skip / watch | FB plays / shares | Threads views | TikTok views / likes / shares (age) | YouTube views / likes (age) | All-network shares |
|---|---|---|---|---|---|---|---|---|
| 054 Beckham (12 Dec) | 12-15 (67.9 h) | 109 / 1 / 0 / 0 | 49.5% / 12.1 s | 242 / 0 | 19 | 419 / 8 / 0 (48.1) | 997 / 5 (48.1) | 0 / 1,786 |
| 078 Rome derby (13 Dec) | 12-16 (85.8 h) | 116 / 0 / 0 / 0 | 43.6% / 10.7 s | 196 / 0 | 3 | 557 / 7 / 0 (48.1) | 1,149 / 9 (48.1) | 0 / 2,021 |
| 056 Cameroon (14 Dec) | 12-16 (63.7 h) | 124 / 4 / 0 / 0 | 36.6% / 13.8 s | 201 / 0 | 1 | 253 / 12 / 0 (48.9) | **6** / 0 (48.9) | 0 / 585 |
| 080 Eriksen (15 Dec) | 12-17 (59.4 h) | 109 / 0 / 0 / 0 | 37.6% / 13.2 s | 205 / 0 | 10 | 636 / 12 / 0 (48.9) | 442 / 7 (48.8) | 0 / 1,402 |
| 059 Greaves v Kaká (16 Dec) | 12-18 (58.9 h) | 108 / 0 / 0 / 0 | 45.8% / 12.7 s | 203 / 0 | 12 | 265 / 6 / 0 (48.6) | **6** / 0 (48.6) | 0 / 594 |
| 060 Parma, countdown day 1 (17 Dec) | 12-19 (58.4 h) | 107 / 2 / 0 / 0 | 40.6% / 12.1 s | 197 / 0 | 26 | 440 / 16 / 0 (48.6) | 833 / 14 (48.6) | 0 / 1,603 |
| 061 France, day 2 (18 Dec) | 12-20 (58.5 h) | 109 / 1 / 0 / 0 | **broken** (views 2, 100%, 1.1 s) | 118 / 0 | 36 | 154 / 11 / 0 (48.4) | 636 / 9 (48.4) | 0 / 1,053 |
| 062 Rivaldo, day 3 (19 Dec), *provisional* | 12-20 (32.5 h) | 115 / 1 / 0 / 1 | 47.8% / 13.7 s | 213 / 0 | 3 | 304 / 7 / **1** (48.0) | 385 / 6 (48.0) | **1** / 1,020 |
| 063 Zlatan, day 4 (20 Dec), *provisional* | 12-20 (8.5 h) | 116 / 1 / 0 / 0 | 36.2% / 10.1 s | 191 / 0 | 0 | 687 / 20 / 0 (26.6) | 91 / 0 (26.6) | 0 |
| 089 Shearer, day 5 (21 Dec), *pending* | none yet | n/a | n/a | n/a | n/a | 308 / 10 / 0 (4.6) | 55 / 1 (4.6) | n/a |

Pending for next week:
- 062: Instagram, Facebook and Threads from `2026-12-21.json`.
- 063: from `2026-12-22.json`.
- 089: from `2026-12-23.json`.

**The week in one line: one share in nine Reels** (062 on TikTok), out of about 11,000 views and reach. The last share before it on any network was 072 on Facebook (4 Dec). [Corrected 21 Dec after the growth-verifier.] Instagram reach sat at 107-124 for every Reel again.

**Data problems to keep out of calibration:**
- **061's Instagram insights look broken.** Reach is 109, but views are 2, skip is 100% and average watch is 1.1 s. These figures are identical in three snapshots and in live.json, so 061's skip and watch can't be used.
- **YouTube shows 6 views for 056 and 6 for 059** (8 now). The other 13 Reels since 5 Dec got 335-1,286 at 48 h. Both videos are public, not age-limited and 61-62 s long (yt-dlp, 21 Dec). The cause is unknown, so both count as outliers rather than content signals. 071 (4 views) was the same.

**Share predictions.** None can be scored yet. 913, 914 and 915 (planned for 15, 17 and 20 Dec) are still `draft: true` and never posted; their eval-log outcome still reads "not posted yet (planned ...)", and I left it as it is. [Master session, 21 Dec: those 10 outcome fields (913-915, gates 1-2) now read "not posted: the planned slot (...) passed with the Reel still a draft (story file draft: true, no data/sent.json row; checked at the 21 Dec 2026 review)." No score changed.] 916-918 are drafts too.

## 2. The gate-log gap continued (fourth week)

**Posted this week: 080, 059-063 and 089.** None had a gate row before install. All of them now have the retrospective rows added today.
- The scores that exist are the writers' own: 080 13/14 on the hook the owner later replaced, 059 "14 (13 if strict)", 060 13, 061 13, 062 14 and 063 13.
- 061's only independent score is the checker's 14/14, given after its own edits.
- No Reel has a gate 1 or gate 3 score.

**Countdown 060-063 (17-20 Dec).** These were installed on 12 Dec with no row. They are already in last week's count of 31.

**Festive 089-096, owner-directed run of 18-20 Dec.** The owner picked the subjects and approved the scripts on 19 Dec. All eight were installed on 20 Dec (10:13-12:16Z, `reels` release) with **no eval-log row**.
- Script scores are the writers' own: 089 12/14 (the writer flags that S1 may be 1), 090 14/14, 093 12/14, 096 12/14 ("passes, just"). 091 has a self-score that I didn't total.
- Independent checkers (`batch-21dec/verify-081-084.md` and `verify-085-088.md`, which use the earlier numbering) gave PASS/FIX verdicts on facts and rules, with **no rubric totals**.
- None of the `batch-21dec` briefs mentions eval-log. `BRIEF-new-story.md` asks the writer to "score it honestly", which is a self-score.

**Running total: 39 distinct Reels posted or installed since 16 Nov with no gate row before install.** That is last week's 31, plus 089-096. 089-096 are 8 new; 064 and 065 were re-uploaded on 18 Dec and are already counted. No Reel since 18 Nov has a gate 3 score anywhere.

**Where the gate held.** The extras 916, 917 and 918 were scored on 20 Dec by an independent reel-evaluator. The scores are in eval-log, all six gates FAILED, and none was installed. That is proposals 4 and 13 working wherever a brief asks for them.

**check_reel "every word survives the music": 24 of 24 logged Reels FAIL.** That is last week's 17 plus 080, 059-v2 to 063-v2 and 089.
- **New evidence that it hides real misreads.** 089 had a real one: the voice said "Muley" for "Newly", and it was fixed on 20 Dec (story-089/PROVENANCE.md line 54). The only check logs (18:02, the same in both folders) still list `newly`/`Mule` among name noise ("Shira"/"Shearer"). No log exists for the 18:11 final.
- I transcribed the start of the posted 089 with faster-whisper small.en. It says "Newly promoted Blackburn", so the fix is in the posted file.
- I checked one difference in 063 the same way: "knocked" vs "not" is transcriber noise, and the posted Reel says "knocked".
- So the check passes or fails the same way before and after a real fix, and at gate 3 it can't tell the two apart.

## 3. Gates against outcomes: still no signal

There are 18 final or near-final posts since 2 Dec with a gate 2 score, independent or not. The scores run only 12-14. The Spearman correlation of the score with each measure:

| Measure | n | rho | 14s vs 13-or-less (median) |
|---|---|---|---|
| All-network shares | 18 | -0.01 | 0 vs 0 |
| IG reach | 18 | -0.18 | 114 vs 112.5 |
| IG skip (lower is better) | 17, without 061 | -0.17 | 43.8% vs 42.9% |
| IG average watch | 17 | **+0.46** | 13.2 s vs 11.9 s |
| TikTok views at 48 h | 18 | +0.12 | 351 vs 387 |
| YouTube views at 48 h | 16, without 056 and 059 | +0.26 | 995 vs 647 |

- **Watch time is the only measure that moves with the score, and it is confounded with the calendar.** All three 12s were 1 Dec draft scores (071, 073, 075). Watch time rose across December as the Reels settled at about 61 s.
- Inside 9-20 Dec, where every score is 13 or 14, the 14s (median 13.3 s) and the 13s (12.7 s) don't differ.
- So gate 2 is still a floor, not a ranking (proposal 11). Proposal 16's secondary measures don't rescue it either: n=17, and each measure has its own broken points (061 on Instagram, 056 and 059 on YouTube).

**Owner verdicts.**
- No owner rejection of anything a reel-evaluator passed was found, so the evaluator's miss count stays at 1 (Pochettino v8).
- The weekly run's automatic 081-088 were parked on 20 Dec because "the owner had chosen eight other festive stories" (commit 44733b6). That was a choice of subject, not a quality rejection, and 081-088 had no gate rows.
- The owner changed 094's hook (from the quiz hook "Name the team top of the Premier League...") and may swap its ending. That again shows the owner editing hooks that writers had passed themselves (see 080 last week).
- `data/new-style.json` is unchanged since 2 Dec. No finished Reel from 075 onwards has a recorded owner confirmation.

**The one share-earner, 062 (TikTok, 1 share).** By the rubric 062 is unremarkable: writer 14/14, Instagram skip 47.8%, the lowest YouTube count at 48 h this week apart from the two outliers. Its hook is a reversal with stakes ("cost Valencia the Champions League. How did they win La Liga within a year?"). One share can't carry a criterion.

## 4. Rubric proposals (for the owner to confirm; nothing changed)

| # | Proposal | New evidence (14-21 Dec) | Now | Confidence (n) |
|---|---|---|---|---|
| 1 | Share examples 021/070; reach without shares 908/037 | 062's one TikTok share doesn't change them | Keep | High as a description |
| 2 | Gut "send-to" score | Nothing new | Keep weakened; don't add | Evidence against (n=4) |
| 3 | Stricter P1/P4 (parked) | Nothing new | **Drop**, or keep parked | Low |
| 4 | Gate result in eval-log before install; verify warns on a missing row | **+8 this week (089-096); 39 in total.** The festive briefs still don't mention eval-log. The extras that were briefed to log (916-918) logged, and the gate held | **Strengthen (high).** Add a `verify` warning for any installed Reel with no gate row. That is the only fix that doesn't depend on someone remembering the brief | High (process) |
| 5 | Facts settled by the owner | No case | Stay withdrawn | n/a |
| 6 | A hook a fan can answer from this week's news can't score S1=2 | No news hooks this week (anniversary and festive). 089's writer flags the related risk ("most fans know the Blackburn knee") | Keep | Moderate (n=3) |
| 7 | Re-score after fixes; a changed line 0 or last line needs a new gate 2 | The owner changed 094's hook and may change its ending; 080's replaced hook was never re-scored and posted on 15 Dec | Keep (high) | High (process) |
| 8 | S7 by measured spoken time (58-62 s, inside `end_src`), not word count | 089 is 171 words and 063 is 181 heard words, both within the music; the writers estimate seconds, not words | Keep (high) | High (n=9 last week, plus 2) |
| 9 | P2 star name in line 0 | Every Reel this week named a star (Eriksen, Greaves/Kaká, Buffon/Cannavaro, Trezeguet, Rivaldo, Zlatan, Shearer): reach 107-124 for all of them | **Drop** | Moderate against (0 of 14 posts of 7-20 Dec reached 200) |
| 10 | Log the checksum scored | 916-918 rows log it; nothing else does | Keep (high) | High (process) |
| 11 | Gate 2 is a floor; a logged share prediction ranks | Scores 12-14 against shares rho -0.01 (n=18) | Keep | Moderate |
| 12 | "Live loop" test tag | No live-loop post this week | Keep as a test tag only | Low (1 for, 2 against) |
| 13 | The final scorer didn't write the words | 061's only independent score came after the checker's own edits; festive checkers gave verdicts, not scores | Keep (high) | High (process) |
| 14 | Share prediction in each gate row | None scorable: 913-918 not posted | Keep | Process |
| 15 | Gate 3 marks each word-check difference "masking" or "misread"; the word check gets a names list | **24 of 24 logs FAIL.** 089 shows a real misread ("Muley") sitting in the same FAIL list as name noise. The only log can't show whether it was fixed; a 21 Dec transcription shows the posted file is fixed | **Strengthen (high).** Re-run the check on the exact file installed, and record its sha1 in the gate 3 row | High that it doesn't discriminate (24/24); 1 confirmed real misread caught by ear, not by the check |
| 16 | Also compare with retention and TikTok/YouTube | Done: only watch time moves with the score (+0.46), and that is confounded by date; within 9-20 Dec there is no difference | **Keep as method, add an outlier rule:** leave out a network figure when its insights are broken (061 views 2 against reach 109) or more than 20 times below the week's median on that network (056 and 059 on YouTube) | Moderate (process) |
| 17 **new** | **The owner's script approval doesn't replace the gate.** When the owner approves a script, the independent gate 2 row is still written (before or after the approval, marked as such), and gate 3 is scored on the build | 089-096: approved by the owner on 19 Dec and installed on 20 Dec with no gate row and no gate 3. 089 needed a voice fix after the approval, which only a final-cut check would catch | Propose | High (process; n=8 this week) |

**Small numbers warning.** One share in nine posts, and n=18 for the score comparisons. Nothing here rests on outcome data except the weakening of 9 and 16, and those are about *not* adding rules. Proposals 4, 7, 10, 13, 15 and 17 are process fixes.

**For the owner (one line each):**
- (a) Confirm 4 with the verify warning, plus 7, 10, 13 and 17. This is the fourth week the gap is open, and the festive run shows that owner approval alone leaves gate 3 undone.
- (b) Confirm 8 (spoken-time length) and 15 (word-check names list; re-check the installed file).
- (c) Confirm 16 with its outlier rule.
- (d) Drop 3 and 9.

## What I couldn't check
- 062, 063 and 089 are too young for a 48 h snapshot. They become final next week from the 12-21, 12-22 and 12-23 files.
- Why 061's Instagram views read 2, and why YouTube held 056 and 059 near zero. These need Meta Business Suite and YouTube Studio, which take the owner's login.
- Whether the owner confirmed any finished Reel in chat. Nothing is recorded in `new-style.json`, the fact-checks or commits.
- I didn't score any Reel. Apart from two short transcriptions (089 at 0-14 s, 063 at 6-20 s), I didn't watch or listen to them. The rows I added carry no scores of their own.

Routes tried:
- `git fetch origin`: worked. origin/main = 887c5f3; the newest snapshot is `2026-12-20.json` (read 20 Dec 10:35Z).
- live.json: I read all 183 reflog versions of `origin/live-stats`. They gave 48 h TikTok and YouTube reads for 054-062, and early reads for 063 and 089.
- Checksums: `shasum` of the sample finals against the sha1 in `sent.json` (all 7 new ones match), and `gh release view reels` for the install dates of 089-096.
- The YouTube outliers: the yt-dlp binary isn't installed, so I used `python3 -m yt_dlp` with the ios client. That worked and gave availability, age limit, duration and views.
- faster-whisper: not in the earshot venv, nor in system python. Found in `~/Developer/football-stories-samples/.venv`, and it worked (small.en).
- Gate evidence: eval-log, `script.md` in every relevant folder, check logs, `batch-21dec/*` briefs and verify files, fact-checks, the git log since 14 Dec. No gate 3 found.
- I opened no browser tab.
