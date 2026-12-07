# Reel-evaluator review (fourth), Monday 7 Dec 2026

Review mode (owner, 16 Nov 2026). Inputs: `data/eval-log.json` (18 entries at the start), `data/sent.json` (Reel checksums),
`data/metrics/2026-11-23.json` to `2026-12-06.json` (no 11-30 file; each snapshot's own `read_at` used, not its file name),
136 live.json versions from the local reflog of `origin/live-stats` (newest 2026-12-07T04:39Z), the git log on all branches
since 29 Nov, `data/new-style.json`, `docs/fact-checks/070-079.md`, owner-taste.md, evaluators.md, the independent
evaluator reports `~/Developer/football-stories-samples/batch-2dec/eval-A.md`, `eval-B.md`, `eval-C.md` and
`batch-9dec/eval-9dec.md`, and every `script.md` in the 052-v2, 054-v2 and 070-079 sample folders.
All numbers were computed by script (`/tmp/evalrev/outcomes.py`; it re-creates last week's 033-039 figures exactly).
Nothing in the rubric was changed. `npm run verify`: 0 errors, 34 warnings (story-mix and Facebook-scheduling warnings for
076-058; none about this work).

## 1. 48-hour outcomes

**eval-log at the start of the day:** all 18 entries already had final outcomes. None of 038-043 or 070-074 had a gate row,
so there was nothing to attach their outcomes to.

**What I did about it:** the 070-076 scripts *were* scored by independent reel-evaluators on 1 Dec (eval-A, B, C), but
those agents were told not to touch eval-log ("Not edited: script files, repo, eval-log.json", eval-A line 5). I
transcribed their gate 1 and gate 2 scores for the seven posted or queued stories (070-076) as 14 new rows (entries 19-32),
each flagged in `logged_note`. The scores are for the 1 Dec drafts **before** their fixes, and the posted words were never re-scored.
The evaluator's post-fix projection is kept separately in `projected_after_fixes`. I left out the two drafts that were never
posted (Villa v Essien, eval-A 03; Gignac v Kolo Muani, eval-B 05). They are named in section 2.

Outcomes written: 070, 071, 072 (final). 073, 074 and 075 are marked pending, and 076 is not posted yet.
Each was matched by checksum: the sha1 of the sample folder's `final.mp4` equals `reel` in `data/sent.json` for 038-043 and 070-075 (checked today).

| Story | Gate 2 (pre-fix, logged today) | Snapshot (age) | IG reach / likes / shares / saves | IG skip / avg watch | FB plays / reactions / shares | Threads views / reposts | TikTok views / likes / shares (age) | YouTube views / likes / shares (age) | IG shares per 1,000 | All networks per 1,000 |
|---|---|---|---|---|---|---|---|---|---|---|
| 070 McBurnie | 13 pass (14 projected) | 12-04 (53.7 h) | 301 / 4 / **12** / 0 | **27.5%** / 14.8 s | 247 / 1 / 0 | 66 / 0 | 402 / 11 / 1 (50.1 h) | 1,233 / 17 / 0 (50.1 h) | **39.9** | **5.78** |
| 071 Modrić | 12 FAIL (G1 9 FAIL) | 12-05 (62.0 h) | 161 / 3 / 0 / 0 | 41.5% / 12.8 s | 196 / 2 / 0 | 12 / 0 | 245 / 3 / 0 (50.0 h) | 4* / 0 / 0 (50.0 h) | 0 | 0 |
| 072 McGrath | 13 FAIL (S1=1) | 12-06 (62.2 h) | 109 / 1 / 0 / 0 | 46.3% / 8.0 s | 268 / 1 / **1** | 1 / 0 | 605 / 10 / 0 (50.1 h) | 1,279 / 15 / 0 (50.0 h) | 0 | 0.44 |

*071 YouTube: 4 views at 50 h against a 72-1,279 range for the others. This looks like a delivery fault, not a verdict on the Reel. It is worth checking in Studio (owner's login).

**Provisional, not logged** (too young for a 48 h snapshot; the next one lands about 13:00-16:00 UTC):
- 073 Gignac, 12-06 snapshot at 36.2 h: IG 123 reached, 0 shares, skip 52.0%; FB 220 / 0; TikTok 283 / 0 and YouTube 1,159 / 0 (live.json at 48.0 h).
- 074 Morocco v Spain at 12.2 h: IG 123 / 0, skip 42.9%; FB 208 / 0.
- 075 Gattuso at 4.6 h: IG 122 views (live.json).

**Ungated posts that are now 48 h old** (no eval-log entry; reported here only, same method):

| Story | Snapshot (age) | IG reach / shares, skip | FB plays / shares | TikTok views / shares | YouTube views | All per 1,000 |
|---|---|---|---|---|---|---|
| 040 Riquelme v Ronaldinho | 12-01 (58.5 h) | 128 / 0, 47.3% | 334 / 0 | 530 / 1 (66.9 h) | 623 | 0.62 |
| 041 Camp Nou 1999 | 12-02 (69.4 h) | 120 / 0, 55.8% | 217 / 0 | 118 / 1 (48.1 h) | 1,125 | 0.62 |
| 042 Leicester | 12-03 (76.6 h; the 12-02 read was 47.5 h) | 123 / 0, 54.5% | 203 / 0 | 12 / 0 (48.9 h) | 355 | 0 |
| 043 Raúl v Messi | 12-03 (52.6 h) | 122 / 0, 33.6% | 205 / 0 | 365 / 0 (50.1 h) | 72 | 0 |

(038 and 039 were final on 30 Nov and are unchanged.)

## 2. Was the gate-log gap closed? No.

No reel-evaluator wrote a single row to eval-log between 18 Nov and today. The 30 Nov finding stands, and it now
covers 14 posted Reels:

| Posted Reel | Gate evidence anywhere | In eval-log before install? |
|---|---|---|
| 032 v6, 035, 038, 039, 040, 041, 042 | As on 30 Nov (035: gate 3 in a side file only) | No |
| 043 Raúl v Messi (1 Dec) | None. `CHECK.md` is a build check, not a rubric score | No |
| 070, 071, 072, 073, 074, 075 | Independent gate 1 and 2 on the 1 Dec drafts (eval-A/B/C). Fixes applied, **no re-score**, **no gate 3** found for any | No (transcribed today, after posting) |

Queued:
- **045-051 and 053** were moved to draft and replaced by 070-079 (commits 7628030 to 4f286f0). No reason is recorded as an owner verdict.
- **052 v2 and 054 v2** (10 and 12 Dec) were scored 14/14 by "independent checkers" who also rewrote ("sharpened") the scripts. They scored their own words.
- **076** has its eval-B gates (transcribed today).
- **077 and 079** have eval-9dec scores (14/14 each) and a second 14/14 from the checker who sharpened them.
- **078** was scored 14/14 only by the agent that wrote it ("Written by this agent... then self-checked").
- None of these has a gate 3, and none is in eval-log.

Two more process slips:
- **071 failed both gates** on 1 Dec (G1 9 with P1=1, G2 12 with S3=1), was fixed, and posted with no re-score. 072 and 074 also failed gate 2 (S1=1) and posted without one.
- **075 posted today without being in `data/new-style.json`.** Commit b757290 confirms only 070-074 and 076. Its script approval is recorded (fact-check 075, 2 Dec), but no confirmation of the finished Reel was found. 033-043 are not in that list either, so the list isn't kept up consistently.

## 3. Do the gates predict anything? (n stated)

**Gate 2 against shares.** n = 10 posted gate-2 entries with outcomes (028, 031, 910, 033, 034, 036, 037, 070, 071, 072).
- With at least one share: 028, 910, 033, 034, 070, 072. Mean 13.0.
- With no shares: 031, 036, 037, 071. Mean 12.75.
- No signal.
- From 1 Dec the gate also has **no spread left**:
  - All seven post-fix projections for 070-076 are 14/14.
  - All five eval-9dec scores are 14/14.
  - All five final-round checker scores (052 v2, 054 v2, 077, 078, 079) are 14/14.
  - A total that every shipped script hits can't rank anything.

**Criterion level (new rows).**
- S1=1 on 072 and 074 (hook too long or cluttered; fixed before posting): 072 got 1 FB share.
- S3=1 on 071 (detour; fixed): 0 shares.
- P2=1 ("not a global name") on 070, 072 and 073. The one breakout, 070, is in this group.
- All of these scores are pre-fix, so none maps cleanly onto the posted words.

**Gate 1 is back,** for 070-076. It is too few to test: 9, 9, 9, 9, 10, 9, 10.

**The evaluator's own "would I send it?" call missed.**
- eval-A ranked share potential McGrath 1, Gattuso 2, McBurnie 3 ("a neat stat, not a 'no way'"; "only to a Hull or Sheffield United mate").
- Outcome: McBurnie got 12 IG shares at 301 reached. McGrath got 0 on IG and 1 on FB at 109 reached.
- eval-B called Morocco v Spain "the best share potential of the three". It has 0 shares at 12 h, too young to judge.
- This is n=1, but it is the only real share-earner since Denmark 021, and the evaluator's gut put it near the bottom.

**Reach (getting past Instagram's first batch of about 120).** Proposal 9, updated with 040-043 and 070-072:
- **Global star named in line 0:** 5 of 6 escaped (028, 034, 037, 908, 910; 031 did not). That is 5 of 7 counting 911, the Instagram delivery fault. No new final post this week named a global star in line 0. 071 hid the name ("voted him") and reached 161.
- **No star named:** 1 of 15 escaped (029, 030, 032, 033, 035, 036, 038-043, 070, 071, 072). The exception is 070, at 301, and its reach probably followed the shares rather than led them.
- One-sided Fisher p is about 0.004 (with 911) or 0.002 (without). This is still a pattern found after looking at the data.

**Owner verdicts.**
- 070-074 and 076: scripts approved 1 Dec, with the fixes the evaluators asked for (fact-checks 070-076, the project's words). Finished Reels confirmed 2 Dec (b757290).
- 075: script approved 2 Dec. No recorded confirmation of the finished Reel.
- 038-043: still not found.
- No owner rejection was recorded this week, so there is no new evaluator miss. Every failed draft (071, 072, 074, 075, Villa v Essien, Gignac v Kolo Muani) was fixed or replaced before the owner saw it, so gates and owner agree.
- With an owner verdict there are now 9 earlier entries plus 6 stories. Only one miss in total, the Pochettino v8 script, unlogged.

**Old (033-043) against the new Jack Craig open-loop style (070-072).** The 070+ hooks plant a question ("How did he end up
there?", two records that can't both stand) and the bodies follow the labelled looped arc. 033-043 used the share-test
shock line and a split-verdict close.

| Group | n | IG reach median | Escaped ~120 | IG shares / reach | All-network shares / denominator | Posts with ≥1 share | IG skip median |
|---|---|---|---|---|---|---|---|
| 033-043 | 11 | 123 | 2 (034, 037) | 1 / 2,829 = 0.35 per 1,000 | 7 / 17,093 = 0.41 per 1,000 | 6 | 47.3% |
| 070-072 | 3 | 161 | 1 (070) | 12 / 571 = 21.0 per 1,000 | 14 / 5,129 = 2.73 per 1,000 | 2 | 41.5% |
| 070-072 without 070 | 2 | 135 | 0 | 0 / 270 | 1 / 2,880 = 0.35 per 1,000 | 1 | 43.9% |

Caveats:
- The whole difference is one post. Without 070, the new style matches the old exactly (0.35 against 0.41 per 1,000).
- Escaping the first batch: 1 of 3 against 2 of 11, Fisher p about 0.58. Nothing there.
- 073 and 074 (provisional, 0 shares, 123 reached) are likely to dilute the new group further.
- 070's 12 shares came with only 4 likes and 0 saves, all between the 2 Dec 02:10Z read (153 views, 0 shares) and the 3 Dec 02:08Z read (339 views). That window holds the match the hook pointed to: Hull 1-1 Forest that night, with McBurnie's penalty making his sixth and equalling his best (Sky Sports, Irish News/PA).
  - It is possible that a few people sent it to many friends. Instagram doesn't say how many people the 12 shares came from.

**What the share-earner had that the rubric misses.**
- 070 is the second real share-earner in the account's history, after Denmark 021 (25 IG shares, 9 Nov). It is also the first in the narrated format.
- Like 021, it names no global star and tells an underdog arc.
- Unlike every other Reel, its open loop was **closed by a real event within about 20 hours of posting**: the hook says "December, and he already has five"; line 8 says "One more equals his best season ever. And on Wednesday night, Forest come to Hull". He scored that night. A fan who had just watched the match had a reason to send it.
- No criterion scores "the answer arrives this week, outside the Reel".
- Counter-cases:
  - 032 Pochettino had the same two-record shape and the match came three days later: 0 shares on IG.
  - 075 Gattuso points to the derby six days on (too young).
- It also had the lowest skip of the window (27.5%).

## 4. Rubric proposals (for the owner to confirm; nothing changed)

| # | Proposal | New evidence (7 Dec) | Now | Confidence (n) |
|---|---|---|---|---|
| 1 | List 908 and 037 as the "high reach, no shares" examples; 021 as high shares | 070 is a second high-share example: no star, underdog arc, live loop | **Strengthen**: share examples become 021 and 070; reach-without-shares stays 908 and 037 | High as a description (n=2 each) |
| 2 | Add a "send-to" criterion | The evaluator's own send-to ranking put 070 third of four and McGrath first. McGrath got 0 IG shares | **Weaken.** If adopted, it must name an observable reason to send (a live event, a rival fan to needle), not a gut "would I send it" | Low; evidence slightly against a gut version (n=1) |
| 3 | Stricter P1/P4 (parked) | eval-A said 070's "honest no-way value is closer to 1". A stricter P1 would have marked down the one share-earner | **Keep parked; lean drop** | Low, and against it (n=1) |
| 4 | Every gate result goes into eval-log before install; mark retrospective scores | 14 posted Reels with no row. The 1 Dec evaluators were briefed *not* to edit eval-log | **Strengthen (high):** every evaluator brief tells it to append to eval-log, or the master session logs the report before install. `npm run verify` warns when a story with `narratedReel` has no gate-2 and gate-3 row | High (process) |
| 5 | Facts on the evidence when the owner settles a figure | No case | **Stay withdrawn** | n/a |
| 6 | A plain news hook can't score S1=2 | 070's news hook plants a question (two records) and got shares; consistent with the rule | **Keep** | Moderate on taste, low on numbers (n=4) |
| 7 | Re-score after fixes; no install after a fail without a new pass | 071 failed G1 and G2, and 072, 074 and 075 failed G2. All were posted on projections, with no re-score and no gate 3 | **Strengthen (high):** a projection is not a pass. The edited script is re-scored (a 5-minute check of the changed lines is enough), then gate 3 on the cut | High (process) |
| 8 | Length (S7) as a note or by spoken time | No S7 below 2 in the new rows; nothing new | **Keep, low** | Low (n=7, unchanged) |
| 9 | Score P2 "global star named in line 0" every time (reach) | Star in line 0: 5/6 escaped. No star: 1/15 (070 the exception, share-driven). Still predicts reach, not shares: the share-earner has no star | **Keep, moderate for reach**: test over 7 posts. Do *not* make it a must-score: it would have cut 070 | Moderate for reach (n=21, post hoc); none for shares |
| 10 | Log the sha1 of the scored version | All 14 transcribed rows score a pre-fix draft, so the outcome can't be tied to the words scored | **Strengthen (high)** | High (process) |
| 11 **new** | **Gate 2 has hit its ceiling.** Keep the total as a pass/fail floor, but add one ranking item outside the total: the evaluator's predicted share rank, logged, with its hit rate checked at each review | Every shipped or projected script since 1 Dec scores 14/14 (17 of 17) | Propose | Moderate (process; n=17 scores, 0 spread) |
| 12 **new** | **"Live loop" test tag:** a hook whose question is settled by a scheduled event within about 24 h of posting (tonight's match) scores a note, not points, and is tested over 7 posts | 070: match the same night, 12 IG shares. 032: match three days later, 0 IG shares. 075: derby six days later (pending) | Propose as a test only | Low (n=1 positive, 1 negative) |
| 13 **new** | **Independence:** the agent that scores the final words must not have written or "sharpened" them | 052 v2, 054 v2, 077 and 079 were scored by the checker who rewrote them; 078 by its writer. evaluators.md already says the evaluator "never judges its own work", so this is enforcement, not a new rule | Propose (enforce) | High (process) |
| 14 **new** | **Log the evaluator's share prediction** (rank and "who would send it to whom") in each gate row, so the evaluator's taste can be scored against outcomes | eval-A's ranking missed the only share-earner (n=1) | Propose | Moderate (process) |

Small numbers warning: one post, 070, moves every share comparison in this report. Nothing here should become a rule on
this week's numbers. Proposals 4, 7, 10 and 13 are process fixes and don't depend on outcome numbers.

## What I couldn't check

- 073, 074 and 075 are too young for a 48 h snapshot. The next review scores them from 12-07, 12-08 and 12-09.
- Whether 070's 12 shares came from 12 people or a few: Instagram's API gives a count only.
- 071's YouTube count of 4 views, and TikTok and YouTube retention: Studio only (owner's login).
- Owner verdicts for 038-043, and why 045-051 and 053 were dropped: not recorded anywhere I could read.
- I didn't re-score any script or watch any Reel. The transcribed rows are other evaluators' scores, flagged as such.

Routes tried:
- `git fetch origin`: worked. Local main = origin/main (4777364); the newest snapshot is 2026-12-06 (read 14:11Z). There is no 11-30 file. The 12-01 and 12-02 files were read on 30 Nov 16:34Z and 1 Dec 23:28Z, so I used `read_at`, not the file name.
- `git show origin/live-stats:live.json`: it keeps only the last 3 posts per network. The local reflog gave 136 versions (11 Nov to 7 Dec 04:39Z) for TikTok and YouTube at 48 h or more.
- `data/sent.json` reel sha1 against `shasum` of the sample-folder `final.mp4`: matched for 038-043 and 070-075.
- Gate evidence: eval-log; sample folders 038-079 (`CHECK.md`, `PROVENANCE.md`, `script.md`); `batch-2dec` and `batch-9dec` eval files; `drafts/`; the git log. Found eval-A/B/C and eval-9dec. No gate 3 found.
- Owner verdicts: the git log on all branches, `data/new-style.json`, the `docs/fact-checks/070-079.md` headers, owner-taste.md (unchanged since 19 Nov), growth-log (last entry 30 Nov), and the FOR-OWNER files.
- Match result for 070's live loop: one web search, which found the Sky Sports report and Irish News/PA ("Oli McBurnie penalty ensures Hull maintain unbeaten home record").
- No browser tab was opened.
