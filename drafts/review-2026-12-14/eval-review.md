# Reel-evaluator review (fifth), Monday 14 Dec 2026

Review mode (owner, 16 Nov 2026). Inputs:
- `data/eval-log.json` (42 entries at the start).
- `data/sent.json` (posting times and Reel sha1).
- `data/metrics/2026-12-04.json` to `2026-12-14.json`. There is no 12-07 file. Each snapshot's own `read_at` is used, not its file name.
- 158 live.json versions from the local reflog of `origin/live-stats` (newest read 2026-12-14T04:41Z).
- The `reels` GitHub release (sha256 of the installed Reels).
- Every `script.md`, `check.log`/`check.txt` and batch file in the sample folders for 052-v2, 054-v2, 056-v2, 059-v2 to 063-v2, 064, 065 and 073-080.
- `batch-2dec/eval-A/B/C.md`, `batch-9dec/eval-9dec.md`, `BRIEF-final-round.md`, `batch-14dec/*`.
- `docs/fact-checks/052-080.md`, `data/new-style.json` and the git log since 6 Dec.

All numbers were computed by script (`/tmp/evalrev2/outcomes.py`). It reproduces last week's 070, 071 and 072 figures exactly, and its 073-077 ages match the analyst's `numbers.md` (62.6, 62.2, 66.7 h and so on).

Nothing in the rubric was changed, and evaluators.md was not edited. `npm run verify`: 0 errors, 35 warnings (story mix, captions and Facebook scheduling for 080 and 059-065; none about this work).

## 1. 48-hour outcomes (written to eval-log)

**What was done in `data/eval-log.json`** (42 to 58 entries):
- Final outcomes filled in for 073, 074, 075 and 076: the `outcome` field of rows 25-32, both gate rows of each.
- 16 rows added with `"flag": "no gate score before install"`, one for every Reel posted since the gates began (16 Nov) that had no row: 029, 030, 911, 035 (Leeds v Chelsea), 038-043, 079, 052, 077, 054, 078 and 056.
- No earlier score was touched. `git diff` shows exactly 8 outcome lines replaced: 6 "pending" (073-075) and 2 "not posted yet" (076).

**Checksums.** Every posted Reel was matched by checksum. The sha1 in `sent.json` equals the sha1 of the sample folder's final file for all 20:
- 029 `story-029-v5`, 030 `trend-brazil-v2/final-fast`, 911 `trend-ronaldo`, 035 `trend-leeds-chelsea`;
- 038-043 and 073-079 in their `story-0NN` folders;
- 052, 054 and 056 in the `-v2` folders.

**The 7 Dec gap.** The 48 h point for 073 (7 Dec, 02:02Z) fell on a day with no snapshot. It is scored from `2026-12-08.json` (read 7 Dec 16:39Z, 62.6 h), and the row says so.

**Snapshot timing.** Since 8 Dec the snapshot runs land at 16:00-22:00 UTC, which is 00:00-06:00 SGT, not 13:00 SGT. So every post this week is scored at 62-70 h. That is generous rather than strict.

| Story (posted) | Snapshot (age) | IG reach / likes / shares / saves | IG skip / avg watch | FB plays / reactions / shares | Threads views / reposts | TikTok views / likes / shares (age) | YouTube views / likes / shares (age) | IG shares per 1,000 | All networks per 1,000 |
|---|---|---|---|---|---|---|---|---|---|
| 073 Gignac (5 Dec) | 12-08 (62.6 h)* | 123 / 1 / 0 / 0 | 52% / 10.3 s | 221 / 0 / 0 | 1 / 0 | 283 / 11 / 0 (48.0 h) | 1,159 / 14 / 0 (48.0 h) | 0 | 0 (0/1,787) |
| 074 Morocco v Spain (6 Dec) | 12-09 (62.2 h) | 123 / 0 / 0 / 0 | 42.9% / 11.9 s | 210 / 1 / 0 | 14 / 0 | 372 / 12 / 0 (48.0 h) | 335 / 0 / 0 (48.0 h) | 0 | 0 (0/1,054) |
| 075 Gattuso (7 Dec) | 12-10 (66.7 h) | 116 / 1 / 0 / 0 | **61.2%** / 8.3 s | 287 / 0 / 0 | 25 / 0 | 145 / 1 / 0 (48.9 h) | 658 / 5 / 0 (48.9 h) | 0 | 0 (0/1,231) |
| 076 Platini (8 Dec) | 12-11 (68.5 h) | 107 / 0 / 0 / 0 | 43.5% / 11.1 s | 212 / 0 / 0 | 42 / 0 | 919 / 23 / 0 (48.9 h) | 573 / 4 / 0 (48.9 h) | 0 | 0 (0/1,853) |
| 079 Rossi (9 Dec) | 12-12 (69.7 h) | 111 / 1 / 0 / 1 | 44% / 12.2 s | 348 / 1 / 0 | 1 / 0 | 120 / 6 / 0 (48.9 h) | 1,286 / 24 / 0 (48.9 h) | 0 | 0 (0/1,866) |
| 052 Benzema v Salah (10 Dec) | 12-13 (68.4 h) | 116 / 1 / 0 / 0 | **32.5% / 20.4 s** | 209 / 1 / 0 | 13 / 0 | 398 / 7 / 0 (48.7 h) | 691 / 6 / 0 (48.7 h) | 0 | 0 (0/1,427) |
| 077 Schick (11 Dec) | 12-14 (67.7 h) | 113 / 1 / 0 / 0 | 37.5% / 14.3 s | 201 / 2 / 0 | 3 / 0 | 897 / 24 / 0 (48.9 h) | 993 / 13 / 0 (48.9 h) | 0 | 0 (0/2,207) |
| 054 Beckham (12 Dec), **provisional** | 12-14 (41.7 h) | 109 / 1 / 0 / 0 | 49.5% / 12.1 s | 242 / 0 / 0 | 19 / 0 | 419 / 8 / 0 (48.1 h) | 997 / 5 / 0 (48.1 h) | 0 | 0 |
| 078 Rome derby (13 Dec), **provisional** | 12-14 (17.7 h) | 116 / 0 / 0 / 0 | 43.6% / 10.7 s | 194 / 0 / 0 | 3 / 0 | 556 / 7 / 0 (26.6 h) | 1,109 / 9 / 0 (26.6 h) | 0 | 0 |

\*No 12-07 snapshot exists; scored from the 8 Dec file.

Pending for next week:
- 054: final from `2026-12-15.json`.
- 078: final from `2026-12-16.json`.
- 056 Cameroon v Argentina, posted today at 00:03Z: final from `2026-12-17.json`. Early read: TikTok 225 views and 12 likes at 4.6 h.

**The week in one line: zero shares on every network for all nine Reels**, out of about 14,400 views and reach.
- Instagram reach sat at 107-123 for all of them, whatever the hook.
- 052 had the lowest Instagram skip since 070, and no earlier post beats it on skip and watch together (32.5% skip, 20.4 s average watch; corrected by the growth-verifier, 14 Dec: 070, 034 and 908 had lower skip, 023 and 021 longer watch) and still reached only 116.

## 2. The gate-log gap: still open for the daily Reels

**Posted 7-13 Dec (and 056 today).** None had a gate row in eval-log before install:

| Reel | Gate 1 | Gate 2: who scored, on which words | Gate 3 | Finished Reel in `new-style.json`? |
|---|---|---|---|---|
| 075 Gattuso | eval-A 1 Dec (transcribed 7 Dec) | eval-A 12 FAIL on the 1 Dec draft; fixed, never re-scored | none | No |
| 076 Platini | eval-B (transcribed 7 Dec) | eval-B 13 PASS on the draft | none | Yes (2 Dec) |
| 079 Rossi | none | eval-9dec 14/14 on draft v3. The final-round checker then rewrote it and scored its own words 14/14. **The posted hook differs from both scored hooks** | none (`chk1/` holds build checks only) | No |
| 052 Benzema v Salah v2 | none | Final-round checker scored its own rewrite 14/14 | none | No |
| 077 Schick | none | eval-9dec 14/14 on v3, then the checker scored its own rewrite 14/14 | none | No |
| 054 Beckham v2 | none | Checker scored its own rewrite 14/14 | none | No |
| 078 Rome derby | none | Writer's self-score 14/14. The main session then edited lines 3 and 9 (fact-check 078 line 3) | none | No |
| 056 Cameroon v2 | none | Writer's self-score 14/14. The checker flagged a half-known hook and a question that "isn't a real split". Posted unchanged, with no re-score | none; check_reel: 1 measured failure | No |

**Scheduled 15-22 Dec.** All are installed. Each sha256 on the `reels` release equals the sample folder's final file. None has any eval-log row.

| Reel | Gate 1 | Gate 2 | Independent checker | Owner on the script | Finished Reel confirmed? |
|---|---|---|---|---|---|
| 080 Eriksen (15 Dec) | none | Writer self 13/14 on the **original** hook. The checker said it fails owner-taste rule 2 (S1 at 1). The owner chose the checker's alternative hook (fact-check 080 line 30). The alternative was not re-scored | yes, 12 Dec | Hook chosen 12 Dec | No |
| 059 v2 Greaves v Kaká (16 Dec) | none | Writer self "14/14 (13 if strict)" | yes (changes, no score) | Put to the owner 12 Dec, call 2; no answer recorded | No |
| 060 v2 Parma (17 Dec) | none | Writer self 13/14 | yes (changes, no score) | No record | No |
| 061 v2 France (18 Dec) | none | Writer self 13/14; **checker 14/14** after its own changes | yes | "Approved by the owner 12 Dec" (fact-check 061) | No |
| 062 v2 Rivaldo (19 Dec) | none | Writer self 14/14 | yes, "PASS" (no rubric total) | "Owner-approved script, 12 Dec" (fact-check 062) | No |
| 063 v2 Zlatan (20 Dec) | none | Writer self 13/14 | yes (changes, no score) | No record | No |
| 064 Super Depor (21 Dec) | none | Writer self 13/14 only | **none found** | No record (commit 56e1f5c: "rewritten by the narrated-reel rule") | No |
| 065 Class of 92 (22 Dec) | none | Writer self 13/14 only | **none found** for the Reel script (fact-check 065 says the writer opened the sources) | No record | No |

**Totals.** Counting from 16 Nov, **31 distinct Reels were posted or installed with no gate row before install** (corrected 14 Dec: 056 was counted in both the 16 and the 9): 16 posted with no row at all (the rows added today), 7 posted whose rows were transcribed only after posting (070-076, on 7 Dec), and 9 now scheduled or posted today (056, 080, 059-065). No Reel since 18 Nov has a gate 3 score anywhere.
- `data/new-style.json` still lists only 070-074 and 076 from December. That covers none of the 6 Reels posted this week, nor 056, 080 or 059-065.
- The daily reminder "checks tomorrow's story against this list" (the file's own note), yet seven Reels posted without being on it.

**Where it worked.** The extras 913, 914 and 915 were scored on 13 Dec by an independent reel-evaluator (rows 33-42):
- each row logs the script's sha256 and a share prediction;
- each row states that the evaluator did not write the script;
- the evaluator failed 913 three times (v3, v5, v6).

This is proposals 4, 10, 13 and 14 working as intended. So the gap is in how the daily batches are briefed, not in whether it can be done.

**check_reel.py fails on every recent Reel.** Every check log I found fails "every word survives the music". That is 17 of 17: 074-079, 052-v2, 054-v2, 056-v2, 059-v2 to 063-v2, 064, 065 and 080. 070-073 have no check log in their folders. Most differences are names spelled differently in the two transcripts ("Encono", "Kanavara", "Trezogay"). No gate 3 records which differences are masking and which are real misreads. On a strict reading of F5 ("A fail" scores 0), every one of these Reels fails gate 3.

## 3. Do the gates rank anything? No.

**Gate 2 against shares** (all networks, posted and final). n = 14: 028, 031, 910, 033, 034, 036, 037, 070-076.
- With at least one share: 028, 910, 033, 034, 070, 072. Mean 13.0.
- With none: 031, 036, 037, 071, 073, 074, 075, 076. Mean 12.6.
- A 0.4-point difference on 14 posts, and the 070-076 scores are for the drafts before their fixes. No signal.

**Gate 2 against reach (escaping Instagram's first batch, reach of 200 or more).**
- Escaped: 028, 910, 034, 037, 070. Mean 13.0.
- Did not: 12.7.
- No signal.

**Gate 1** (070-076, n=7):
- The share posts 070 and 072 scored 9 each. The other five averaged 9.4. That runs the wrong way, but the numbers are tiny.

**Criterion level** (070-076 gate 1 and 2 rows, n=7, pre-fix):
- **P2 (famous name) runs against shares.** P2=2 on 071, 074, 075 and 076: all 0 shares, reach 107-161. P2=1 on 070, 072 and 073: 13, 1 and 0 shares.
- S6=1 (hook only partly told) on 071, 075 and 076: 0 shares each.
- S3=1 (side line) on 071 and 075: 0 shares.
- S1=1 on 072 and 074: 1 and 0 shares.
- None of these is a pattern you could act on with n=7.

**No spread left.** Every daily script scored since 6 Dec is 13 or 14 out of 14. That is 14 of 14 scores: five posted this week at 14, and nine scheduled at 13-14, plus the 061 checker's 14. A floor that every script clears can't rank them.

**Shares, old style against new style:**

| Group | n | IG reach median | Reach of 200 or more | IG shares / reach | All networks | Posts with a share | IG skip median |
|---|---|---|---|---|---|---|---|
| 033-043 (share-test style) | 11 | 123 | 2 | 1 / 2,829 = 0.35 per 1,000 | 7 / 17,093 = 0.41 per 1,000 | 6 | 47.3% |
| 070-077 (open-loop style, final) | 10 | 116 | 1 (070) | 12 / 1,380 = 8.7 | 14 / 16,554 = 0.85 | 2 | 43.2% |
| 070-077 without 070 | 9 | 116 | 0 | 0 / 1,079 = 0 | 1 / 14,305 = **0.07** | 1 | 43.5% |

Without 070, the new style earns fewer shares than the old one: 1 share in 9 posts, against 7 shares in 11 posts. This is still one post deciding everything.

**Owner verdicts this week.**
- No owner rejection of anything a reel-evaluator passed was found. The running count of evaluator misses stays at 1 (Pochettino v8, unlogged).
- Two owner calls touch the rubric:
  - **080:** the owner took the independent checker's alternative hook over the writer's. The writer had scored its own hook S1=2. The checker showed that a fan who read the 9 Dec news could answer it (owner-taste rule 2). So a self-score passed what the owner then replaced. That is evidence for proposals 6 and 13.
  - **058 Lily Parr** was "removed permanently by the owner, 12 Dec". It had no gate row, and no reason is recorded, so it can't be compared with any score.

## 4. Share predictions

**Logged predictions.** The only ones in eval-log are 913, 914 and 915 (13 Dec). None has posted yet; they are due 15, 17 and 20 Dec.
- 915: 45% chance of at least one share in the first ~120 views.
- 914: 30%.
- 913: 25% (v6 as written).
- Score them next week.

**Unlogged rankings found in evaluator reports, scored against the 48 h outcomes:**

| Report | Ranking | Outcome |
|---|---|---|
| eval-A (1 Dec) | McGrath 1, Gattuso 2, McBurnie 3 | McBurnie 13 shares; McGrath 1 (Facebook); Gattuso 0. **Miss** |
| eval-B (1 Dec) | Morocco v Spain 1 ("best share potential"), Platini 2, Gignac 3 | All 0. Top pick wrong; no order can be scored |
| eval-C (1 Dec) | Gignac 1, Modrić 2 | Both 0 |
| eval-9dec (6 Dec) | Rossi 1, (Bican 2), Schick 3 | Both posted ones 0 |

- None of the four top picks earned an Instagram share.
- The one share-earner (070) was ranked 3rd of 4, last of the three posted in its set.
- Every "yes, I'd send it" call (McGrath, Gattuso with the mixed hook, Morocco) got 0 Instagram shares.
- So far the evaluator's taste for shares has done no better than chance, and its one firm call was wrong. n = 4 rankings, 1 share event.

## 5. Rubric proposals (for the owner to confirm; nothing changed)

| # | Proposal | Evidence up to 14 Dec | Now | Confidence (n) |
|---|---|---|---|---|
| 1 | Share examples are 021 and 070; reach without shares are 908 and 037 | No new share-earner. 0 shares in 9 Reels this week | **Keep** as written last week | High as a description (n=2 each) |
| 2 | "Send-to" criterion | Four rankings: no top pick earned an Instagram share; the only share-earner was ranked 3rd of 4 (last of the three posted) | **Weaken further.** Don't add a gut send-to score. If anything, use a named, observable reason to send (proposal 12) | Evidence against (n=4 rankings) |
| 3 | Stricter P1/P4 (parked) | Nothing new. P2=2 (the "big name" side of the stricter view) ran against shares in 070-076 | **Keep parked, lean drop** | Low |
| 4 | Every gate result goes into eval-log before install; mark retrospective scores; verify warns on a missing row | 31 Reels from 16 Nov with no row before install. The 13 Dec extras show it works when the brief asks for it | **Strengthen (high).** The batch briefs (`BRIEF-check.md`, `BRIEF-verify.md`, `BRIEF-final-round.md`) don't mention eval-log at all; that is the hole. Add the line to every brief, or have the master session log each report before install | High (process) |
| 5 | Facts on the evidence when the owner settles a figure | No case | **Stay withdrawn** | n/a |
| 6 | A hook a fan can answer from this week's news can't score S1=2 | **New:** 080's writer scored its news hook S1=2; the checker showed the answer was in the same 9 Dec quote, and the owner chose the replacement. The evaluator also failed 913 v5 for this exact reason | **Strengthen** | Moderate (n=3 cases, all agree with the owner) |
| 7 | Re-score after fixes; no install after a fail without a new pass | **New:** 079's hook changed after its last score; 080's hook was replaced after its score; 078's lines 3 and 9 were edited after the self-score; 056's checker flags were not re-scored. Plus last week's 071, 072, 074 and 075 | **Strengthen (high).** A changed line 0 or last line always needs a new gate 2 on the changed lines | High (process) |
| 8 | Length (S7) by spoken time, not word count | **New:** the owner asked on 12 Dec for Reels of about 61 s (`BRIEF-check.md`), and the briefs now ask for 155-165 words. 5 of 9 scheduled scripts are over S7's 160-word limit (059 164, 063 175, 064 160, 065 166, 080 178), yet all self-scored S7=2. As written, S7 would mark them 1 | **Upgrade, and resolve with the owner:** S7 = 2 when the measured voice ends 58-62 s and inside the music's `end_src`; 1 if it needs a loop; 0 if over. This follows the owner's 12 Dec instruction and doesn't add a new taste rule | High (rule and practice now disagree, n=9) |
| 9 | Score P2 "global star named in line 0" for reach | **Against:** this week 076 Platini, 079 Rossi and 052 Benzema/Salah named global stars in line 0 and reached 107-116. Provisionally 054 Beckham reached 109 and 078 Totti 116. All five starred escapes date from 15-25 Nov. From 26 Nov, 1 of 16 final posts escaped (070, no star). Over the whole run, 5 of 9 starred posts escaped against 1 of 18 (one-sided Fisher p about 0.008). But in the period since 26 Nov, starred posts went 0 of 3 against 1 of 13, so the earlier result looks like timing, not the star | **Weaken to "observe only"; don't adopt.** Something account-wide changed around 26 Nov | Low now (time confound) |
| 10 | Log the checksum of the version scored | The 913-915 rows log sha256 and work. The dailies log none, and 079 and 080 show why it matters (the words changed after the score) | **Keep (high)** | High (process) |
| 11 | Gate 2 has hit its ceiling: keep it as a floor, add a logged share prediction as the ranking item | 14 of 14 daily scores since 6 Dec are 13-14 | **Keep** | Moderate (process) |
| 12 | "Live loop" tag (a scheduled event settles the hook's question within about 24 h), a note only, tested over 7 posts | **New negative:** 078 posted on derby morning, and the question ("another 1999, or another 2000?") was settled that evening, Lazio 2-1 Roma (ESPN scoreboard API, one source). 0 shares on any network at 26.6 h; 070's 12 shares all came within 26 h. Tally: for 1 (070); against 2 (032 three days later; 078 same day, provisional). 914 and 915 are built as live loops with logged predictions | **Keep as a test tag only, weakened** | Low (1 for, 2 against) |
| 13 | Independence: whoever scores the final words must not have written or rewritten them | **New:** 080's writer gave its own hook S1=2; the independent checker said 1, and the owner agreed. 059's writer called it "14/14 (13 if strict)". All seven 7-13 Dec Reels and all nine scheduled ones were scored only by their writer or rewriter | **Strengthen (high)** | High (process; n=1 clear case of a self-score the owner overruled) |
| 14 | Log the evaluator's share prediction in each gate row | Now done for 913-915. Of four unlogged rankings, no top pick earned an Instagram share | **Keep**, and score them every week (first scoring 21 Dec) | Moderate (process) |
| 15 **new** | **Gate 3 must log every check_reel failure as resolved, and the word-survival check should stop failing on names.** At gate 3, each difference is marked "masking" or "misread" from the clean-voice transcript (as `BRIEF-verify.md` already asks). The check should accept known spelling variants of the story's names, so that a FAIL means a real word was lost | 17 of 17 recent check logs FAIL "every word survives the music", nearly all on names. All 17 shipped with no record of how each was resolved. A check that always fails is ignored, so a real misread (the "Lazio was" / "heart-hard" slips in the briefs) would pass unnoticed | Propose. Process plus a checker fix; the producer would change `check_reel.py` only after the owner says yes | High that the check doesn't discriminate now (17/17); unknown how many real misreads it hides |
| 16 **new** | **Calibrate on more than shares.** At each review, also compare gate scores with Instagram skip and average watch, and with TikTok and YouTube views at 48 h. Keep shares as the main measure, but stop treating a quiet week as "no information" | Shares: 5 of the 16 final posts since 26 Nov had any share, and 4 of those had a single share. Instagram reach is flat at 107-128 for 14 of those 16 posts (the others are 070 at 301 and 071 at 161), whatever the content. TikTok (120-936) and YouTube (335-1,286) still vary by post, and so do skip (32.5-61.2%) and watch time (8.3-20.4 s) | Propose (method only; no new criterion) | Moderate (process); the secondary measures are not yet shown to follow quality |

**Small numbers warning.** Shares this week are 0 of 9, and the whole share history of the narrated format is one post (070). Proposals 4, 7, 8, 10, 13 and 15 are process fixes or follow the owner's own instruction, so they don't depend on outcome numbers. Proposals 9 and 12 lost support this week. None of them should become a rule on these numbers.

**For the owner (one line each):**
- (a) Confirm 4, 7, 10 and 13. These four would have stopped all 31 unscored installs, and they are already practised for the extras.
- (b) Confirm 8, so the 61 s target and S7 agree.
- (c) Confirm 15: gate 3 logs each check failure as resolved, and the word check gets a names list.
- (d) Confirm 16: track retention, TikTok and YouTube as secondary measures.
- (e) Drop 3 and 9, or keep them parked.
- (f) Keep 12 as a test tag only.

## What I couldn't check

- 054, 078 and 056 are too young for a 48 h snapshot. They are final at the next review (12-15, 12-16 and 12-17 files).
- Owner verdicts on the finished 075, 079, 052, 077, 054, 078 and 056 Reels, on the 056, 059, 060 and 063 scripts, and on 064 and 065: I found no record in `new-style.json`, the fact-checks, commits or batch files. The owner may have answered in chat without it being written down.
- Why 058 was removed for good on 12 Dec: no reason is recorded.
- The independent build verifications that `BRIEF-verify.md` asked for: their reports were returned to the master session and not saved, so I can't tell whether any gate 3 work was done.
- I didn't re-score, watch or transcribe any Reel. This was a review, not a gate. The rows I added carry no scores of their own.
- live.json shows Instagram "views: 0" for 054 and 056 while the snapshot shows 109 reached for 054. The live.json Instagram views field looks unreliable for some posts, so I used the Meta snapshots for Instagram.
- The derby result (Lazio 2-1 Roma, 13 Dec) rests on one source.
- TikTok and YouTube retention, and 071's 4 YouTube views: those need Studio (the owner's login).

Routes tried:
- `git fetch origin`: worked. main = origin/main (56e1f5c). The newest snapshot is `2026-12-14.json`, read 13 Dec 19:43Z. No 12-07 file; the analyst's `numbers.md` traces it to a late cron run.
- `git show origin/live-stats:live.json` keeps the last 3 Instagram and last 10 TikTok posts. The local reflog gave 158 versions (11 Nov to 14 Dec 04:41Z) for 48 h TikTok and YouTube reads. Every post had a read at 48.0-48.9 h, except 078 (26.6 h, too young).
- Checksums: sha1 in `sent.json` against `shasum` of 321 local mp4 files; all 20 posted Reels matched. `gh release view reels` sha256 against the sample-folder finals for 056, 059-065 and 080; all matched.
- Gate evidence: eval-log; `script.md` in every relevant sample folder; check logs; batch-2dec, batch-9dec and batch-14dec reports and briefs; `docs/fact-checks`; the git log. No gate 3 found.
- Owner verdicts: `data/new-style.json` and its git log (last change b757290, 2 Dec); fact-check headers; commit bodies since 6 Dec; the FOR-OWNER files; a repo-wide grep for "owner ... 8-13 Dec".
- Derby result: one web search (no 13 Dec report indexed); ESPN's public scoreboard API worked (Lazio 2-1 Roma). A second source failed: TheSportsDB returned no JSON, and the BBC, ESPN and Football Italia RSS feeds had no item. It is reported as one source.
- No browser tab was opened.
