# Reel-evaluator review (seventh), Monday 28 Dec 2026

Review mode (owner, 16 Nov 2026). Inputs:
- `data/eval-log.json`: 85 entries at the start, the same as `.eval-log-pre.json`. That includes the 20 Dec rows for 916-918 written by another session, which were left untouched.
- `data/sent.json` for post times and Reel sha1.
- `data/metrics/2026-12-21.json` to `2026-12-27.json`, each read by its own `read_at`.
- 214 versions of `live.json` from the local reflog of `origin/live-stats`. The newest read is 28 Dec 04:32Z, after `git fetch`.
- The `reels` release: asset dates and sha256.
- Sample folders `story-064`, `story-089` to `story-103` and `batch-21dec/*`.
- `drafts/weekly-2026-12-26/*`, `drafts/extras-2026-12-29/*`, `docs/fact-checks`, `data/new-style.json` and the git log since 21 Dec.

All numbers come from scripts: `/tmp/evalrev4/outcomes.py` and `corr.py`. The 062 TikTok and YouTube 48 h reads match what was logged on 21 Dec. The rubric and evaluators.md were not changed. `npm run verify` after the edit: 0 errors, 41 warnings. The warnings cover the story mix, stories running out on 6 Jan, and Facebook not yet scheduled for 065 and 096-103. None of them is about this work.

## 1. 48-hour outcomes (written to eval-log)

**What changed in eval-log** (85 entries before, 92 after; checked field by field against `.eval-log-pre.json`):
- **Outcome fields filled.** 062 and 063 went from provisional to final. 089 went from a "pending" string to a final outcome. Each earlier note is kept inside the new note.
- **Seven rows added,** each with `"flag": "no gate score before install"`: 090, 091, 092 and 093 (final), 094 and 095 (provisional), and 064 (pending; posted today at 00:03Z).
- **Nothing else changed.** No score, verdict or other row was touched, and entries 58-63 (916-918) are byte-identical.

**Checksums.** For all 8 Reels (089-095 and 064), the sha1 in `sent.json` equals the sha1 of the sample-folder `final.mp4`. For 097-103, the sha256 of each local `final.mp4` equals the asset digest on the `reels` release.

**Extras.** None posted between 21 and 27 Dec. 917 and 918 are still `draft: true` and missed their slots (24 and 27 Dec). 916 has no story file. 919, 920 and 921 are drafts for 29 Dec, 31 Dec and 3 Jan.

| Story (posted) | Snapshot (age) | IG reach / likes / shares / saves | IG skip / watch | FB plays / shares | Threads views | TikTok views / likes / shares, 48 h | YouTube views / likes, 48 h | All-network shares / denominator |
|---|---|---|---|---|---|---|---|---|
| 062 Rivaldo (19 Dec) | 12-21 (58.5 h) | 115 / 1 / 0 / 1 | 47.8% / 13.7 s | 214 / 0 | 4 | 304 / 7 / **1** | 385 / 6 | **1** / 1,022 |
| 063 Zlatan (20 Dec) | 12-22 (58.4 h) | 117 / 1 / 0 / 0 | 36.8% / 10.0 s | 193 / 0 | 0 | 693 / 20 / 0 | 110 / 0 | 0 / 1,113 |
| 089 Shearer (21 Dec) | 12-23 (59.9 h) | 120 / 1 / 0 / 0 | **frozen** (27.7% / 67.6 s) | 365 / 0 | 0 | 365 / 11 / 0 | 1,110 / 8 | 0 / 1,960 |
| 090 Van Nistelrooy (22 Dec) | 12-24 (60.1 h) | 104 / 0 / 0 / 0 | **frozen** (34.6% / 83.7 s) | 143 / 0 | 0 | 510 / 18 / 0 | 731 / 13 | 0 / 1,488 |
| 091 Lampard (23 Dec) | 12-25 (59.9 h) | 111 / 1 / 0 / 0 | 36.7% / 13.0 s | 101 / 0 | 12 | 484 / 12 / 0 | 906 / 13 | 0 / 1,614 |
| 092 Owen (24 Dec) | 12-26 (59.4 h) | 115 / 1 / 0 / 0 | 33.3% / 11.9 s | 606 / 0 | 0 | 557 / 13 / 0 | 282 / 7 | 0 / 1,560 |
| 093 Speed (25 Dec) | 12-27 (59.6 h) | 114 / 1 / 0 / 0 | **26.1% / 20.3 s** | 466 / 0 | 0 | 405 / 9 / 0 | 1,052 / 10 | 0 / 2,037 |
| 094 Kewell (26 Dec), *provisional* | 12-27 (33.6 h) | 112 / 1 / 0 / 0 | 42.9% / 13.5 s | 279 / 0 | 2 | 92 / 1 / 0 (48 h) | 727 / 8 (48 h) | 0 |
| 095 Gerrard (27 Dec), *provisional* | 12-27 (9.5 h) | 113 / 0 / 0 / 0 | 39.3% / 12.1 s | 201 / 0 | 0 | 506 / 12 / 0 (26 h) | 546 / 6 (26 h) | 0 |
| 064 Super Depor (28 Dec), *pending* | none yet | n/a | n/a | n/a | n/a | 95 / 0 / 0 (4.4 h) | 11 / 0 (4.4 h) | n/a |

Each TikTok and YouTube block in the log carries two figures: the 48 h read, and `lifetime_latest`, which is the lifetime count at the 28 Dec 04:32Z read and is labelled as not a 48 h figure. Lifetime counts barely differ from the 48 h ones. For example, 062's TikTok is 310 views and 1 share lifetime, and 089's YouTube is 1,167 lifetime against 1,110 at 48 h.

Pending for next week:
- 094 from `2026-12-28.json`.
- 095 from `2026-12-29.json`.
- 064 from `2026-12-30.json`. Its TikTok and YouTube 48 h figures come from live.json after 30 Dec 00:07Z.

**The week in one line: zero shares on every network for the seven Reels posted 21-27 Dec**, out of about 11,000 reach and views at 48 h (089-093 final, 094-095 provisional). The last share anywhere is still 062's single TikTok share on 19 Dec. Instagram reach sat at 104-120 for every Reel.

**New data problem: Instagram insights froze on 089 and 090.**
- Reach, views, skip and average watch are identical in every snapshot from the first read (about 12 h old) onward.
- The average watch is 67.6 s and 83.7 s, on Reels that are 60.9 and 61.0 s long.
- 061 last week showed the same freeze in a different shape.
- So 3 of the last 11 Instagram Reels have unusable skip and watch figures.
- **This affects the growth review.** The scoreboard's test-4 "Instagram average watch, mean 25.9 s" includes 089 and 090, and "skip 42.6%" includes 061's 100%. Without 061, 089 and 090 the test-4 means are **13.5 s and 36.9%**, against 12.9 s and 43.2% for the 10 days before. Watch still improves a little and skip more clearly, but nothing like 25.9 s.

**The one genuine retention standout is 093 (Speed, Christmas Day): skip 26.1%, watch 20.3 s.** Both figures moved between snapshots, so they look real. Its writer self-score was 12/14, the lowest this week. It still earned 0 shares.

## 2. Gates against outcomes and owner verdicts

**Sample.** 24 final posts since 2 Dec have a gate 2 score:
- 070-076 are independent reel-evaluator rows.
- 079, 052, 077, 054, 078, 056, 080, 059, 060, 061, 062, 063 and 089-093 are writer self-scores.

Scores run only 12-14. Spearman rho of score against each measure:

| Measure | n | rho | Median, 14s vs 13-or-less |
|---|---|---|---|
| All-network shares | 24 | +0.06 | 0 vs 0 |
| IG reach | 24 | -0.31 | 113 vs 115 |
| IG skip (lower is better) | 21, without 061, 089, 090 | +0.04 | 43.8% vs 40.6% |
| IG average watch | 21, without the same three | +0.30 | 13.2 s vs 11.9 s |
| TikTok views at 48 h | 24 | +0.11 | 398 vs 405 |
| YouTube views at 48 h | 21, without 056, 059, 071 (under 1/20 of the median) | 0.00 | 993 vs 746 |

What the table shows:
- **No measure tracks the gate 2 score.** Last week's +0.46 on watch time fell to +0.30 with six more posts. On the self-scored posts alone (n=14) it is +0.13.
- **Skip on those self-scored posts runs the wrong way (rho +0.52, n=14):** higher self-scores went with higher skip. The 12s 089 (frozen, so excluded) and 093 had the best retention.
- **Shares can't be correlated.** Two posts in 24 had any share (070 with 13, 062 with 1), so share rho is noise.
- Gate 2 remains a floor, not a ranking.

**Owner verdicts.**
- I found no owner verdict on any Reel recorded after 21 Dec in commits, `drafts/`, `docs/`, the sample folders or `data/new-style.json`. That file is unchanged since 2 Dec.
- No owner rejection of a Reel the evaluator passed, so the evaluator's miss count stays at 1 (Pochettino v8).
- Owner actions found from before this window, recorded in the new rows:
  - The owner approved the 089-092 and 094 scripts on 19 Dec, with added clauses on 091 and 092.
  - The owner replaced 094's hook on 19 Dec. The changed hook was never re-scored.
  - On 20 Dec the owner approved two paid line-5 retakes for 090 ("Scholes"). PROVENANCE line 44 says both still read as "scores" to the transcriber.
  - For 093 and 095, the approval appears only in the 21 Dec review's summary of the festive set. Neither the folder nor the fact-check records it.

**No share-earner this week,** so there is nothing to mine for what the rubric misses. 093's retention suggests that a Christmas Day story about a person and a loss (Speed, sold by the club that called him irreplaceable) held viewers. That is n=1 and a calendar effect, not a criterion.

## 3. The gate-log gap (fifth week): grown to 46

**Posted 21-27 Dec: 089-095. Posted today: 064.** None had a gate row before install. All of them now have retrospective rows (089 since 21 Dec, the rest added today). The scores that exist are the writers' own: 090 14, 091 13 (S7=1), 092 13, 093 12, 094 12, 095 13 and 064 13. The batch-21dec checkers gave PASS/FIX verdicts with no rubric totals. None of these Reels has a gate 3 score.

**097-103 (dfc3a47, db8c2aa, 77370df, 55d432d; installed 26-28 Dec for 31 Dec to 6 Jan): no gate row, and this time no self-score either.**
- I searched for any rubric total in `drafts/weekly-2026-12-26/*` and the story-097 to story-103 folders: `CHECK.md`, `VERIFY.md`, `PROVENANCE.md` and notes. None exists.
- `BRIEF-COMMON.md` never mentions the evaluator, the rubric or eval-log.
- None of the 097-103 fact-checks records an owner approval of the hook or script.
- The commits describe the work as "drafted, fact-checked by a separate agent, verifier-checked".
- Independent checkers did write CHECK.md for 098-103 and VERIFY.md for 103, covering facts, pictures and sound. Those are not gate scores.

**Running total: 46 distinct Reels posted or installed since 16 Nov with no gate row before install.** That is last week's 39 plus 097-103. 090-096 and 064/065 were already in the 39. No Reel since 18 Nov has a gate 3 score anywhere.

**Where the gate held.**
- The extras 919, 920 and 921 got independent gate 1 and gate 2 rows on 27 Dec.
- All three were re-scored after fixes, which is proposal 7 working. 919 v2 passes 9 and 13, 920 v2.1 passes 9 and 13, and 921 v2 passes its pitch at 9. Its script scores 13 but fails on a hard rule: the fact-check still holds v1 rows only.
- Share predictions are logged on several pitch rows.
- None is installed yet, and none has a gate 3. 919 is due tomorrow, 29 Dec at 12:00 UTC.

**check_reel "every word survives the music": 37 of 37 logged Reels FAIL.** That is last week's 24 plus 064, 090, 092, 094-103.

New evidence:
- **The check output can't separate noise from real problems.** 101's log lists a phantom sentence ("For more information, visit our website at www.beadaholique.com ... beading supplies"). I re-transcribed 44-61 s of 101's final with faster-whisper small.en, with and without VAD. It is the written lines word for word, so that sentence was the transcriber hallucinating over the music tail. It sits in the same FAIL list as name respellings and real misreads.
- **Six of the 15 Reels posted or installed this week (089-095, 064, 097-103) have no word check on the installed file:**
  - 090: log 19:07, final 20:16, after the "Scholes" splice.
  - 091 and 093: no check log at all.
  - 064: log 14 Dec, final 18 Dec. I re-ran `check_reel.py` on it today and got the same result: all sound and picture measures pass, 1 word-check FAIL.
  - 102: log 09:38, final 09:46.
  - 103: log 09:29, final 09:59 after a re-voice. VERIFY.md "Recheck 2" covers it with large-v3 and medium transcriptions, so 103 is checked, just not by check_reel.
- **064 shows why S7 has to come from the measured length.** The writer scored S7=2 on an estimate of "about 61 to 62 s ... under end_src 62.5 (measure after voicing)". The installed Reel is 65.4 s, and reel.py line 380 applies the 8-bar music repeat. By the rubric that is S7=1, which takes the self-score to 12/14. Nobody re-scored it after voicing.

## 4. Rubric proposals (for the owner to confirm; nothing changed)

| # | Proposal | New evidence (21-28 Dec) | Now | Confidence (n) |
|---|---|---|---|---|
| 4 (+ verify warning) | Write the gate result to eval-log before install; `npm run verify` warns on any installed Reel with no gate row | **+7 this week (097-103), 46 in total.** The weekly brief (`BRIEF-COMMON.md`) doesn't mention the gate, and this batch has not even self-scores. Today's verify printed 41 warnings and none about the gap. Where a brief asked for rows (919-921), they were written | **Strengthen (high).** The verify warning is the only fix that doesn't depend on someone remembering the brief | High (process; 5 weeks running) |
| 7 | Re-score after fixes; a changed line 0 or last line needs a new gate 2 | For: 919-921 were re-scored after each rewrite. Against the current practice: 094's owner-changed hook posted with no re-score, as 080's did | Keep (high) | High (process) |
| 8 | Score S7 by measured spoken time (inside `end_src`), not by word count or estimate | **064: estimated 61-62 s, scored S7=2; measured 65.4 s with a music loop, so S7=1.** 091's writer gave S7=1 for 181 words even though the measured Reel fits under `end_src`. Word count and timing disagree in both directions | Keep (high) | High (n=11 + 2) |
| 10 | Log the checksum that was scored | 919-921 rows are script-stage, so no file yet. This week I matched sha1 and sha256 by hand for 16 files; nothing in the gate rows records them | Keep (high) | High (process) |
| 13 | The final scorer didn't write the words | 097-103 have no score from anyone. 090-095 have only the writers' self-scores, and the checkers gave verdicts without totals | Keep (high) | High (process) |
| 15 | Gate 3 marks each word-check difference as "masking", "misread" or "hallucination"; the word check gets a names list; re-run on the exact installed file and record its sha1 | **37 of 37 FAIL.** 101's FAIL list holds a hallucinated advert sentence next to name respellings. 6 of the 15 files posted or installed this week have no word check on that exact file | **Strengthen (high).** Add the "hallucination" class, and require the check log to be newer than the file installed | High that it doesn't discriminate (37/37) |
| 16 | Also compare with retention and TikTok/YouTube, with an outlier rule | **Instagram froze on 089 and 090** (average watch above Reel length; identical across 6-7 snapshots), on top of 061. Uncorrected, the test-4 watch mean reads 25.9 s; corrected, 13.5 s | **Keep, widen the outlier rule:** leave out an Instagram skip or watch figure when average watch exceeds the Reel's length, or when reach, views and watch are identical across 3 or more snapshots from the first read. Apply the same rule in the scoreboard | Moderate-high (process; 3 of 11 posts affected) |
| 17 | The owner's script approval doesn't replace the gate: gate 2 is still logged (marked before or after approval), and gate 3 is scored on the build | 089-095 all posted on owner approval with no gate row. 094 posted with an owner-changed hook that was never re-scored. 090 posted with a name that transcribers still hear as "scores", flagged only in PROVENANCE. 097-103 have no recorded owner approval and no gate | Keep (high) | High (process; n=7 + 7) |

Dropped as asked: 3 (stricter P1/P4) and 9 (star name in line 0). No new evidence for or against 3: the 919 and 921 evaluators themselves flag "parked stricter P1 would cap at 1". On 9, every Reel this week again named a star, and reach was still 104-120.

**Not carried as rule changes (for context only).** Proposal 11 (gate 2 is a floor) is now supported more strongly: rho +0.06 against shares, n=24, and skip runs the wrong way among self-scored posts. Proposal 14 (share prediction in each gate row) has nothing to score yet, because no row with a prediction has posted.

**Small numbers warning.** Two posts in 24 earned any share, and nothing here rests on share outcomes. The only outcome-based change is 16's wider outlier rule, which is about leaving broken data out, not about adding a criterion. Proposals 4, 7, 8, 10, 13, 15 and 17 are process fixes.

**For the owner (one line each):**
- (a) Confirm 4 with the verify warning. This is the fifth week of the gap, and this week's batch has no scores of any kind.
- (b) Confirm 7, 13 and 17. Owner approval plus a writer self-score has been the only gate on 14 Reels in two weeks.
- (c) Confirm 8, on the 064 case.
- (d) Confirm 10 and 15. Check the installed file, record its sha1, and classify each word-check difference.
- (e) Confirm 16 with the frozen-insights rule. The growth review should also correct test-4's watch and skip means now.

## What I couldn't check
- 094, 095 and 064 are too young for a 48 h snapshot.
- Why Instagram insights froze on 061, 089 and 090. Meta Business Suite would show it, but it needs the owner's login, which I did not use.
- Whether the owner approved 097-103, or confirmed any finished Reel, in chat. Nothing is recorded in the repo.
- I didn't score any Reel. The rows I added carry no scores of their own.
- Listening and viewing were limited to two checks: re-transcribing 101's last 17 s, and re-running `check_reel.py` on 064's installed file. That run rewrote three scratch files in `story-064/build/` (final16.wav, contact.jpg, _c.png), all regenerated from the same final.mp4.
- 090's posted line 5 ("Scholes") was not re-listened. Its PROVENANCE already flags it for a person's ear.

Routes tried:
- `git fetch origin`: worked. origin/main is 55d432d, and the newest snapshot is `2026-12-27.json` (read 27 Dec 11:36Z).
- live.json: read all 214 reflog versions of `origin/live-stats`. The first attempt wrote empty files, because zsh read `$h:l` as a modifier; fixed with `${h}`. They gave 48 h TikTok and YouTube reads for 062-094 and lifetime reads for all.
- Checksums: `shasum` against the sha1 in `sent.json` (8 of 8 match: 089-095, 064). For 097-103, `shasum -a 256` against the `gh release view reels` digests (7 of 7 match).
- Install dates: `gh release view reels` asset `updatedAt` gives 097 on 26 Dec, 098-102 on 27 Dec and 103 on 28 Dec. No extra was installed.
- Gate evidence:
  - eval-log rows 71-84 (919-921).
  - `script.md` self-score lines for 064 and 090-095.
  - `batch-21dec/verify-081-084.md` and `verify-085-088.md`.
  - CHECK.md, VERIFY.md and PROVENANCE.md for 097-103.
  - `drafts/weekly-2026-12-26/*` and `BRIEF-COMMON.md`.
  - Fact-checks 064 and 090-103.
  - The git log since 21 Dec.
- Check log versus final timestamps: `stat` on every check log and final.mp4 for 064 and 090-103.
- faster-whisper: `~/Developer/football-stories-samples/.venv` with small.en, run with and without VAD on 101 from 44 s.
- `check_reel.py` re-run on 064's installed final.mp4. Output is in `/tmp/evalrev4/chk064/check.txt`.
- I opened no browser tab.
