# Benchmark, 14 Dec 2026

Read 14 Dec 2026, logged out, public YouTube pages only, with yt-dlp (version 2025.10.14). Method as 7 Dec: channel /shorts or /videos tab for the post list, then per-video counts from `/watch?v=ID` with `--extractor-args youtube:player_client=ios --ignore-no-formats-error`. Counts, dates and lengths are the ones YouTube shows today; subscriber counts are as YouTube shows them. Titles only: I did not watch the videos, so hooks, openers and closings are read from titles. YouTube shows no share counts, and logged-out visitors see likes on only some pages (Ballpitch hides them). Nothing copied; their stories not fact-checked. None of these pages was in the 30 Oct, 9, 16, 23, 30 Nov or 7 Dec notes (grepped docs/growth-log.md).

Raw per-video files (not in the repo) were in /tmp/bm/*.json; every figure below was computed from them on 14 Dec. The three "short-form" pages are all YouTube; no second platform could be read (see Routes tried).

## Pages, in order of closeness to us

### 1. Ballpitch (short explainer "why/how" Shorts about football quirks and stories) - closest in size and length
https://www.youtube.com/channel/UCyAIgQTtd0_uzq8PBJSJYEg (@Ballpitch). 24,500 subscribers (about 980 times our ~25, so size is a large confound).
- Sample: the 45 newest Shorts, 10 Oct-12 Dec 2026 (about 0.7 a day). Lengths 17-45 s, median 26 s.
- Views: median 58,620; best 2,737,731 ("He Stole the Best Goal of His Teammate's Career!", 6 Dec, 20 s); worst 17,291 ("Why Lamine Yamal's Legs Are Always Bleeding!", 20 Nov). Second 860,650 ("What Neuer Told His Backup Keeper Before Magic Happened!", 11 Dec, 35 s); third 839,255 ("What Happened to Euro's Legendary RC Car?", 16 Nov). The best is 47 times the median.
- Likes: hidden on every post. Comments: median 8 (0.007% of views), so 40 of 43 posts have under 50. Exceptions: "Top 4 Most Powerful Shots in Football History!" 943 comments on 393,374 views; "Ronaldo Passed to Felix vs. Messi Passed to Suarez!" 278 on 257,265; "How Ronaldinho Created the Greatest Ad Ever!" 238 on 252,114; "He Stole the Best Goal..." 217. So a ranking and a Messi-v-Ronaldo comparison drew conversation, not the story posts.
- Shape: 24 of 45 titles open "Why..." (median 58,419) against 21 others (81,865); every title ends in an emoji; nearly all are a single odd fact or rule ("Why Liverpool Players Couldn't Touch the Anfield Sign!" 93,302; "Why Goalkeepers Stopped Wearing Hats!" 56,268). Mostly evergreen: I could not tie any of the 45 to a match or news item from the title. The best two are not "why" titles but a story with a twist ("He Stole...", "What Neuer Told...").
- Famous name in the title (Messi, Ronaldo, Mbappe, Neymar, Yamal, Pele, Ronaldinho, Cristiano: 18 posts): median 91,561 against 58,217 for the 27 without. About 1.6 times, but the single best post has no name.
- Length: Spearman rank correlation of length against views +0.21 (n=45): essentially none. By bucket: 17-29 s (34 posts) median 54,301; 30-44 s (10 posts) 118,329; 45 s (1 post) 644,493. The top five all run 20-45 s.

### 2. FutyNoty (narrated football-moment Shorts, news-flavoured, "#usa" tags)
https://www.youtube.com/channel/UCMzG6sSZKr7FQMrIo3HhTBQ. 8,620 subscribers, the page closest to our scale of anything benchmarked so far.
- Sample: 45 newest Shorts, 21 Nov-14 Dec 2026 (about 2 a day); 2 are unrelated Chinese pet clips, which I drop, leaving 43. Lengths 20-77 s, median about 40 s.
- Views: median 5,047; best 39,451 ("He SAVED a Goal... But His Own Teammates Got FURIOUS!", 3 Dec, 20 s); second 34,448 ("Will Cristiano Ronaldo Ever Play Alongside His Son?", 28 Nov, 21 s); worst 1,082 ("Lamine Yamal's Pink Outfit Had Everyone Talking!", 13 Dec, 35 s). Best is 7.8 times the median.
- Comments: nearly all 0-8; outliers 126 ("The Footballer Who Was NEVER Substituted?!", 25,203 views) and 40 ("Brazil Won the World Cup Before These Football Legends Grew Up!", 9,801 views). Likes not shown.
- Hook shapes in the top six: "He [did odd thing]... But/Then [reversal]" with no name in line one (39,451, 33,129, 21,933) and Ronaldo/Messi posts framed as a question or superlative (34,448, 30,140). Three of the worst eight (1,082-1,107 views) are current-news titles about Yamal, Barcelona and Mbappe; the other five are mixed.
- News or live tie: I hand-marked 14 titles as news-tied ("Just Silenced", "Is Being Overlooked", "Destroyed Arsenal", "Pink Outfit", MLS season ended, a new wonderkid, and similar). Median 2,824 against 6,401 for the other 29. So here the news-tied posts did worse, by about 2.3 times, the opposite of Offsideman on 7 Dec. My marking is by title and by judgement; another reader could mark a few differently.
- Famous name (20 posts with a big-star name) median 3,419 against 6,401 for the 25 without; the top post has no name.
- Length: Spearman -0.15 (n=43). Under 30 s (7 posts) median 20,992; 30-44 s (22) 3,718; 45 s and over (16) 6,088. The under-30 group is small and helped by two 20-21 s top posts.
- Page style: AI-style punchy titles, "😳" on nearly every title, hashtags "#usa #shorts" on some; not a history page, but a story/moment page of the same length as ours.

### 3. Goal Craft Edits (match clips with captions, not narrated history) - used for the length question only
https://www.youtube.com/channel/UCgK1uUWMn2IRXE6SPdOSF4A. 10,400 subscribers. 29 Shorts, 8 Nov-13 Dec 2026, lengths 23-73 s, median 61 s.
- Views: median 69,344; best 9,018,586 ("Ronaldo Tried to STEAL Bruno's Goal!", 10 Nov, 61 s); 8,221,066 ("Impossible Football Goal", 9 Nov, 63 s); worst 521. Spread is huge: 4 of the 16 posts of 58 s or more got 521-1,266 views (generic "Football's Most Unbelievable Moments..." titles), while 8 of them got over 1 million.
- Length 58 s or more (16 posts): median 312,265; under 58 s (13): 55,593. Spearman +0.09 (n=29), so no clean relation. The long ones are match-clip compilations; our 61 s narrated Reels are a different build.
- Title formula: claim or scene plus 1-3 emojis plus 4 hashtags; "Ronaldo", "Messi", "Haaland" in 8 titles (median 188,402 against 68,651 for 21 without).
- Weak page for the lessons: it is clip-based and some posts look like re-uploads, so it is useful for length variance only.

### 4. Number 9 (narrated story documentaries, long-form, 120,000 subscribers) - for the "named star" and series-title questions
https://www.youtube.com/channel/UCZgF9dakpC8y7mz-o0R4r7w. Only 20 videos read, 24 Aug 2025-12 Dec 2026, 974-2,833 s (about 16-20 min), roughly one a month. Videos only; the page has no Shorts tab.
- Views: median 300,560; best 3,460,025 ("When Mocking the Wrong Man Cost Atletico Everything", 22 Oct 2025); 1,492,581 ("How a 16-Year-Old Kid Brought The Mighty France to Its Knees", 22 Sep 2025); worst 15,053 ("The Night Brazilian Football Died on Home Soil", 12 Dec 2026, 2 days old). Likes about 1-2% of views; comments 0.03-0.5%.
- Series titles: 11 of 20 open "The Night / The Day / The Game ...". Four of the five newest are under 50,000 views (15,053; 49,533; 25,824; 43,876), but they are 2 to 65 days old, so age explains part of that. Named-star titles (5: Messi x2, Henry, Ronaldo, Zlatan) median 310,031 against 297,100 for the other 15: no lift. The top two have no star name in the title and lead with a reversal ("Mocking the Wrong Man", "16-Year-Old Kid Brought... France to Its Knees").
- Not our format (17 minutes), so used only for the name and title-shape questions.

### Countdown / series note: HITC Sevens (https://www.youtube.com/channel/UCi9SqUCnW_flgsrl6_PRJFQ, 649,000 subscribers, long-form 10-20 min)
20 videos, 12 Aug-13 Dec 2026. Ten titles carry "7" or "Seven" ("The 7 Worst Debuts in Football History" 69,795; "The 7 Best Footballers Who NEVER Played For Besiktas" 190,825; "7 Footballers With Palindromic Career Paths" 202,886; "Seven SHORTEST Managerial Reigns" 7,158). Numbered-7 median 83,568 against 14,246 for the other ten, a 5.9 times gap, but the numbered ones are the older videos (12 Aug-6 Dec) and the un-numbered include seven from the last 6 weeks, so video age is a heavy confound. Its numbered list is the page's brand, so it says nothing about a day-by-day countdown to a date.
Short-form countdown data: Ballpitch's ranked or numbered Shorts: "Top 4 Most Powerful Shots in Football History!" 393,374 views and 943 comments (the page's most-commented, against a median of 8); "3 Things That Will Get You Kicked Out of a Stadium!" 81,865; FutyNoty's "4 Football Moments That Look Completely IMPOSSIBLE!" 20,992 (about 4 times its median). Three numbered posts, all above their page median, one with comments. Too few to call, but nothing says numbered titles hurt.

## Answers to the open questions (all correlation, titles only, subscriber counts are a confound)

(a) Does a news or live tie lift views? Mixed. FutyNoty (8,620 subs): news-tied posts did worse than evergreen ones, 2,824 against 6,401 median (14 against 29, my marking). Ballpitch (24,500 subs): none of 45 posts is tied to news by title, and it still has a 58,620 median and a 2.7 million best, so evergreen travels at that size. This runs against the 30 Nov and 7 Dec pages (Offsideman 2.3 times for news). So three pages say news lifts views (Football Explained, Prusias, Offsideman) and two say it does not (FutyNoty, Ballpitch evergreen). All measure views, none shares. Not enough to bet on a live tie; our own 070 tie remains one data point.

(b) Does a famous name in line one lift reach? Weakly. Ballpitch: name posts median 91,561 against 58,217 (1.6 times). Goal Craft: 188,402 against 68,651. FutyNoty: opposite (3,419 against 6,401). Number 9: no lift (310,031 against 297,100). The best post on every one of Ballpitch, FutyNoty and Number 9 had no star name; each led with a human reversal or odd act ("He Stole...", "He SAVED a Goal... But His Own Teammates Got FURIOUS!", "Mocking the Wrong Man"). On 7 Dec Goal Whiz's top two did carry a famous name plus a contradicting claim. Net: name helps on pages whose audience is the name (Ronaldo fan page, clip pages) but a nameless "someone did X, then Y" hook ties or beats it on story pages.

(c) ~60 s against ~45 s: no clean signal. Within-page length correlation is +0.21 (Ballpitch), -0.15 (FutyNoty), +0.09 (Goal Craft); all weak. The two top pages' best posts are 20 s and 35 s, and Ballpitch's median is 26 s, well under ours. Goal Craft's 61 s group has the biggest posts but also four of the page's six lowest. Nothing here says 61 s will hurt or help; the length range of the best story posts on these pages is 20-45 s, so a 61 s Reel is above everything the story pages made (FutyNoty's 77 s post, 1,970 views, is the longest on that page and among its weaker). A reasonable reading: do not shorten for its own sake, but note the three story-page leaders are all under 45 s.

## Takeaways, by strength of evidence (all correlation, one to three pages, titles read not watched)
1. (Moderate, 3 pages agree: Ballpitch, FutyNoty, Number 9.) The top post is a human reversal or odd act in line one ("He stole...", "He SAVED... but his own teammates...", "When mocking the wrong man cost...") rather than a star name. Consistent with our 034/037 winners being about the twist, not just the player. Weakness: three pages, different sizes, titles only.
2. (Moderate.) One-fact quirk or rule posts ("Why X can't...") hold a steady floor: Ballpitch's 45 posts have a 17,291 worst and 58,620 median at 24,500 subscribers. A repeatable question-and-answer slot (a rule, a ban, a superstition) may suit our daily format as a short extra. Not tested on our channel.
3. (Weak.) News-tied posts are not a reliable lift (FutyNoty worse; Ballpitch's evergreen posts travel without one); do not time a Reel to news without a story that stands alone.
4. (Weak.) Ranked or numbered Shorts ("Top 4...", "3 Things...", "4 Football Moments...") beat their page medians 3 of 3 times and drew the most comments on Ballpitch. Supports, but cannot prove, countdown formats; a Boxing Day countdown would be a numbered series of 26 Dec.
5. (Very weak.) Length: no consistent effect; best story Shorts are 20-45 s.

## What these cannot show
Views are not shares or follows; no closing or opener was watched; subscriber counts differ from ours by 340 to 1,000 times; Ballpitch hides likes; FutyNoty and Goal Craft look like volume pages (2 a day) and Goal Craft is clip-based; FutyNoty's "news" marking is mine; the videos' ages differ (older posts have had longer to collect views). Nothing here is a share count.

## Not for us
Clip re-uploads (Goal Craft); AI-style "😳" title churn at 2 a day (FutyNoty); 17-minute documentaries and 10-minute listicles as formats (Number 9, HITC Sevens); a name-only title that promises no twist.

## Routes tried
- yt-dlp channel /shorts and /videos tabs, logged out: worked for Ballpitch, FutyNoty, Goal Craft Edits, Floodlit (6 Shorts only, median 1,360), Number 9, HITC Sevens. /shorts tab does not exist for Number 9, Group Chat FC, Football Heritage, balon English.
- yt-dlp per-video /watch?v=ID with ios client plus --ignore-no-formats-error: worked for all (counts exact); likes empty on Ballpitch.
- yt-dlp ytsearch and YouTube results URLs with the Shorts filter: poor, mostly big brands and kids' content. YouTube hashtag Shorts pages (hashtag/footballhistory/shorts, /footballstories/shorts) returned ids only; resolving them one by one gave the channel list that produced Ballpitch, FutyNoty and Goal Craft.
- WebSearch and WebFetch (shortsfast.com list, vling-style trackers): gave candidate names only; shortsfast gave HITC Sevens and balon, no counts. Social Blade and vling not retried.
- Second platform: tiktok.com/@ballpitch returned a bot-check shell (not worked around). TikTok oEmbed returned only a profile title, no counts. instagram.com/ballpitch returned a login shell with no counts; facebook.com/spiritfootball returned HTTP 302 to login. Web search for Ballpitch on TikTok or Instagram found nothing. So TikTok, Instagram and Facebook pages were not benchmarked this week; no channel links in Ballpitch's YouTube About page were found. Still works: YouTube only, and TikTok on the Football Historian profile from 23 Nov if a post sample is wanted.
- No browser tabs opened.
