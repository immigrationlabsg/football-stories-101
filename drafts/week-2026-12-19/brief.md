# Weekly drafting run, Sat 19 Dec 2026: shared brief for every agent

Repository: /Users/spencersoo/Developer/football-stories-101 (Football Stories 101: one true football story a day,
posted as a narrated Reel on Facebook, Instagram and Threads). The master session wrote this brief and will
consolidate, check and commit. **Agents never commit or push.**

## The week (owner, 18 Dec 2026: "21-27 Dec open for festive Premier League legends")
21-26 Dec are days 5-10 of the "Countdown to Boxing Day" series (comparisons pause during it). 27 Dec is a normal day.
28 Dec is an "On this day" comparison. Every piece is about a Premier League legend and a festive-season (December,
Christmas, Boxing Day) moment.

| No. | Date (front matter) | Series | Pillar | Angle | Slug |
|---|---|---|---|---|---|
| 081 | 2026-12-21T00:00:00Z | Countdown to Boxing Day, seriesOrder 5 | moments | Eric Cantona's chip v Sunderland, Old Trafford, 21 Dec 1996 (30 years to the day) | cantona-chip-sunderland-1996 |
| 082 | 2026-12-22T00:00:00Z | Countdown, 6 | clubs | Chelsea field the first all-foreign starting XI in English league history, Southampton, Boxing Day 1999 (Vialli's team) + Legendary XI `lineup` | chelsea-all-foreign-xi-boxing-day-1999 |
| 083 | 2026-12-23T00:00:00Z | Countdown, 7 | moments | Paolo Di Canio catches the ball instead of scoring with Everton's keeper down, Goodison Park, 16 Dec 2000, and the FIFA Fair Play award | di-canio-catch-everton-2000 |
| 084 | 2026-12-24T00:00:00Z | Countdown, 8 | players | Frank Lampard's Premier League record of 164 consecutive appearances, ended by illness on 28 Dec 2005 | lampard-164-games-in-a-row |
| 085 | 2026-12-25T00:00:00Z | Countdown, 9 | eras | Liverpool top on Christmas Day 2013 after Luis Suárez's record December, then the festive games at Man City and Chelsea | suarez-liverpool-top-at-christmas-2013 |
| 086 | 2026-12-26T02:00:00Z | Countdown, 10 | players | Harry Kane's Boxing Day 2017 hat-trick at Southampton: the calendar-year Premier League record from Alan Shearer (1995), and his year's total | kane-boxing-day-hat-trick-2017 |
| 087 | 2026-12-27T02:00:00Z | none (series: null, seriesOrder: null) | clubs | Kevin Keegan's Newcastle: top by a wide margin at Christmas 1995, then 27 Dec 1995 at Old Trafford (Andy Cole, sold to United by Keegan that January, scored against them) and the title lost | keegan-newcastle-christmas-1995 |
| 064 slot | 2026-12-28T00:00:00Z | On this day (comparison) | moments | Shearer v Gerrard: two doubles at St James' Park on 28 Dec (1996 Newcastle 7-1 Spurs; 2008 Newcastle 1-5 Liverpool). Research done: drafts/research-2026-12-17/comparison-pairs.md | shearer-v-gerrard-28-december |

The angle is the starting point, not a script. Research it properly; if a core premise turns out false (e.g. a record
that is not a record), report that to the master session instead of bending the story. Find the "I never knew that"
detail: the human hinge, the forgotten number, the decision behind the moment.

**Do not feature (list first in `players`) any of:** Shearer or Gerrard (28 Dec comparison) in 081-087; Scholes (29 Dec);
Zlatan (20 Dec). Passing mentions are fine.

## Read first
CLAUDE.md (the "Never" list), docs/drafting-brief.md, docs/editorial-standards.md, docs/weekly-drafting.md (step 5a,
"Legendary XI", "Topical tie-in"). Model countdown story: src/content/stories/063-zlatan-rosengard-bicycle-kick.mdx
(front matter shape, voice, length). Comparison model: src/content/stories/059-greaves-v-kaka-16-december.mdx and
docs/comparison-brief.md. Fact-check log model: docs/fact-checks/063.md.

## Story rules (summary; the docs above win)
- Body 340-360 words (comparisons 320-350), aim 2,000-2,150 characters; `npm run social-length` checks it.
- Fixed beats on their own lines: "Here's what I didn't know until recently." early; "Then came the part that surprised me."
  (or "But here's where it gets interesting.") mid-way; "Here's what stays with me." then 2-4 short present-tense sentences.
- British English, numerals, no exclamation marks, no clichés, no invented personal experiences, at most one quote
  (verbatim, two sources). Full names first, surnames after.
- `hook` ≤100 chars, the most surprising true fact or a contradiction (it is line 0 of the narrated Reel).
- `dek` ≤160 chars. `facts`: exactly 5, ≤110 chars each, in story order, card 1 the most surprising (≤20 words).
- `question`: answerable with ONE name or one word (comparisons: either/or between the two names).
- `players`: featured subject first. Tags as in 063. `feeling` tag as in 063 (awe, outrage, paradox, ...).
- `sources`: URLs you actually opened. Two independent sources for every claim (Wikipedia only as a pointer).
- Living-persons rule (Cantona, Di Canio, Lampard, Suárez, Kane, Keegan, Cole, Shearer, Gerrard are alive): documented
  football facts only. No misconduct, no private life, unless an established primary-source fact the story needs.
  Nothing about Suárez's bans or Cantona's 1995 kick; nothing about Di Canio's politics; nothing about Gerrard's arrest.
- Topical tie-in only where honest (an anniversary to the day, a fixture between the same clubs on 26-28 Dec 2026:
  look up the real 2026-27 festive fixtures). Never invent a link.
- hero: `src: "/images/stories/NNN-<slug>.jpg"`, `alt` a placeholder sentence describing a watercolour of the featured
  player, `credit: "Illustration: Football Stories 101"`. The art director replaces hero later; do not hunt photos.
- No `narratedReel`/`reelCredits` fields (the daily Reel run adds them). `draft: false`.

## Pages that refuse to open
WebFetch fails on some sites. Try: curl with a browser user agent, the Wayback Machine (web.archive.org/web/2020/URL),
archive.ph, a different outlet for the same fact, RSSSF, club sites, BBC, Guardian, Premier League, Transfermarkt match
pages, 11v11, LFChistory, chelsea-fc / newcastle fan archives, search excerpts (mark "excerpt" in the log). Say in the log
which pages were opened and which were excerpts.

## Standing rules (owner, every agent)
- **Push to get it done.** Never report anything as blocked or impossible after one or two tries: try every allowed route
  (retries, narrower queries, other outlets, archives, mirrors, APIs, scripts). If still stuck, report "Routes tried:" with
  one line per route and what happened, then what still works. Never stop at the first failure.
- **Close browser tabs** you opened when you finish (Chrome or the built-in browser), at once for any tab showing a key.
  Leave the owner's own tabs.
- Edit only the files your brief names. Never commit, push, post, schedule or touch Meta/Facebook.
- No key or token in any file or message.
