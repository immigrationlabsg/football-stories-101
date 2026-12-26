# 103 Beckham v Henry (6 Jan 2027): claim notes for the fact-checker

Story: `src/content/stories/103-beckham-v-henry-6-january.mdx`. Feeling: paradox (the man with everything to prove
loses it; the man with nothing to prove gets the fairytale). No test runs on 6 Jan (data/experiments.json: test-4 ends
26 Dec, test-5 has no dates), so no `opening` tag.

Method: no search tool reached results (DuckDuckGo bot check, Mojeek 403, Bing JS-only, Yahoo unreachable, Guardian 403).
Pages were fetched with curl and read as text, so "opened" below means the page text was read on 26 Dec 2026. ESPN match
data comes from ESPN's public summary JSON (site.api.espn.com), the same data as the ESPN match page (whose HTML returned
an empty 202).

## Correction to the brief and research
- **Beckham was not a substitute on 6 Jan 2010. He started and was taken off at 76'.** ESPN summary JSON: Beckham
  `starter: True`, substitution at 76' (Jankulovski on for him); ESPN commentary 76': "David Beckham earns a standing
  ovation from the San Siro crowd as he is taken off by Leonardo... Marek Jankulovski comes on in his place." BBC: after
  the 74' penalty, "A minute later, a smiling Beckham came off to a warm reception from the home fans." Wikipedia's
  "playing 75 minutes" agrees. The research note (on at 76') read the ESPN line the wrong way round. The story says
  "started" and "came off in the second half to applause" (no minute, as BBC implies 75 and ESPN says 76).

## Claims, in story order
| # | Claim (as written) | Source 1 | Source 2 |
|---|---|---|---|
| 1 | 6 Jan 2010, Beckham started for AC Milan v Genoa at San Siro | BBC 8444755 (opened: dated 7 Jan 2010 08:41, "outclassed Genoa 5-2 at the San Siro") | ESPN summary event 278309 (opened: date 2010-01-06T19:45Z, Beckham starter) |
| 2 | First game of a second loan from LA Galaxy | BBC 8444755 (opened: "in his first game since beginning a second loan spell", "on loan from LA Galaxy") | ESPN 278309 commentary (opened: "Will David Beckham's second spell in Milan prove as successful as his first? ... his first game unfolds"); BBC 8326285 (opened, 2 Nov 2009: Milan agreement with LA Galaxy, "first Serie A game this season could be against Genoa at the San Siro on 6 January") |
| 3 | Played on the right of a front three | BBC 8444755 (opened: "on the right side of a three-man attack") | ESPN 278309 commentary (opened: "deployed as part of a three-man attack"; 9': "Playing wide in a front three") |
| 4 | Came off in the second half to applause | BBC 8444755 (opened: "came off to a warm reception from the home fans") | ESPN 278309 (opened: 76' "standing ovation") |
| 5 | Milan won 5-2 | BBC 8444755 (opened) | ESPN 278309 (opened: scores; goals 25', 32' pen, 38', 48', 60', 74' pen, 79') |
| 6 | 6 Jan 2012, Arsenal announced Henry back on a two-month loan from New York Red Bulls | BBC 16361067 (opened: "Published 6 January 2012", "joined Arsenal on a two-month loan from New York Red Bulls") | SI (opened: dated 2012/01/06, "returning to his former club, Arsenal, as part of a short-term loan"); Premier League OTD 6 Jan (opened: "two-month loan deal") |
| 7 | "Two MLS stars" (Galaxy and Red Bulls are MLS clubs; both loans in the MLS off-season) | BBC 8326285 (opened: Beckham's loan "during the Major League Soccer off-season"; Galaxy coach Arena) | BBC 16361067 (opened: Henry "training with the club during the Major League Soccer off-season"); SI (opened: "New York Red Bulls forward") |
| 8 | Beckham, 34, went to Milan to win a place in England's 2010 World Cup squad | BBC 8326285 (opened: "Beckham, 34, is keen to play for Milan to maximise his chances of making the England squad for the 2010 World Cup"); BBC 8444755 ("Beckham, 34") | ESPN 278309 commentary (opened: "'Operation Get David Beckham to the World Cup' gets underway", "a good audition"); Gazzetta 15 Mar 2010 via Wayback (opened: "a maggio, compirà 35 anni", i.e. 34) |
| 9 | It would have been his fourth World Cup | BBC 8567353 (opened: "dream of playing in a fourth World Cup") | Gazzetta 15 Mar 2010 (opened: "il suo quarto mondiale") |
| 10 | Henry, also 34 | BBC 16361067 (opened: "The former Arsenal captain, 34") | Fox Sports/AP (opened: "the 34-year-old") |
| 11 | Came as cover while Gervinho was at the Africa Cup of Nations | BBC 16361067 (opened: "while fellow striker Gervinho is absent at the Africa Cup of Nations") | SI (opened, Henry: "Marouane [Chamakh] and Gervinho are going to the Africa Cup of Nations so I was asked to fill in the gap") |
| 12 | In December, Arsenal had unveiled a bronze statue of him outside the Emirates | Fox Sports/AP, 9 Jan 2012 (opened: "the bronze statue unveiled outside Emirates Stadium last month") | Daily Mail 2084442 (opened: "A month ago ... the unveiling of the bronzes of Henry, Tony Adams and Herbert Chapman"); BBC 16381242 (opened: "recently honoured with a statue") |
| 13 | QUOTE: "I am not coming here to be a hero or prove anything. I am just coming here to help." | BBC 16361067 (opened: verbatim) | SI (opened: verbatim) |
| 14 | 9 Jan 2012, Henry came off the bench v Leeds United in the FA Cup, three days after the announcement | BBC 16381242 (opened: "Published 9 January 2012", "emerged as a substitute", FA Cup third round) | Fox Sports/AP (opened: "Monday, Jan. 9, 2012", "replaced Marouane Chamakh"); ESPN event 334486 (opened: 2012-01-09, Henry on at 68') |
| 15 | Ten minutes later he scored the only goal; his 227th for Arsenal | BBC 16381242 (opened: "He had been on for only 10 minutes", "scored his 227th goal for the club") | Fox Sports/AP (opened: "Ten minutes after he replaced Marouane Chamakh", 1-0, "extended his club record to 227 goals"); ESPN 334486 (goal 78') |
| 16 | David Beckham was in the crowd, watching | Fox Sports/AP (opened: "A grinning David Beckham, watching from a luxury suite with two of his kids, was brought to his feet") | Daily Mail 2084409 (opened: caption "Interested spectator: David Beckham was among the special guests in the crowd watching on"); Daily Mail 2084481 (opened: caption, Wilshere "poses with Henry and David Beckham after the match") |
| 17 | 14 Mar 2010, v Chievo, Beckham tore his left Achilles tendon | BBC 8567353 (opened: page 15 Mar 2010, "tore his left Achilles tendon in AC Milan's 1-0 win over Chievo on Sunday") | Gazzetta 15 Mar 2010 (opened: "rottura del tendine d'Achille della gamba sinistra", "contro il Chievo"); ESPN scoreboard ita.1 2010-03-14 (opened: Chievo at AC Milan, 1-0, 14 Mar 2010) |
| 18 | No one was near him | BBC 8567353 (opened: "was unchallenged when he suffered the injury") | Gazzetta (opened: "tutto solo con il pallone fra i piedi", all alone with the ball at his feet) |
| 19 | He missed the World Cup | BBC 8991596 (opened, 12 Sep 2010: "rupturing his Achilles playing on loan for AC Milan in March which kept him out of the World Cup") | Gazzetta (opened: "stagione finita sicuro: salta il Mondiale", the surgeon's confirmation) |
| 20 | A month after Leeds, Henry scored one more winner for Arsenal, at Sunderland | Premier League OTD 6 Jan (opened: "netting the winner in a 2-1 win at Sunderland") | ESPN event 318071 (opened: Sunderland 1-2 Arsenal, 11 Feb 2012, Henry goal 90'+1, Henry on at 66') |

Dek, hook and the five facts restate rows 1-19 only. "Same date, two years apart", "three days" and "a month after
Leeds" are date arithmetic from the rows above.

## Dropped, and why
- Capello watched the Genoa game (BBC 8444755 only; not found on a second page). Cut.
- Beckham's first-ever Milan appearance was also on 6 January, in a 2009 friendly v Hamburg in Dubai (BBC 7805133 photo
  gallery, opened: "makes his AC Milan debut in a friendly against German side Hamburg in Dubai", off at half-time, 1-1,
  Milan won on penalties). One source only; also not a competitive match. Kept out; worth a second page if wanted later.
- Henry's number 12 shirt because Walcott had 14: number 12 is on BBC 16361067 and ESPN 334486 (jersey 12), but the
  Walcott reason is BBC only. Cut for length and the single source on the reason.
- Beckham's own quote "I need to give myself the best chance to make the World Cup squad - playing for Milan will help
  me" (BBC 8326285, opened): one verbatim source; the story allows one quote, and Henry's has two. Paraphrased motive only.
- The other Henry quote "It is a loan deal and I'll be on the bench most of the time" (SI); BBC has "I'll be on the bench
  most of the time - if I can make the bench, that is." Wording differs between the two pages, so not used.
- Chamakh as the second absentee: only in Henry's own words on SI; and he started v Leeds on 9 Jan, so he had not yet
  gone. Story names Gervinho only.
- Stoppage-time minute of the Sunderland winner (90'+1, ESPN only) and "his last Premier League game" (Premier League
  page only). Story says only "one more winner, at Sunderland".
- Messi's third Ballon d'Or on the same night as Henry's Leeds goal (ESPN commentary): off the thread, and 9 Jan 2012
  belongs to the 9 Jan slot ideas.
- Henry 226 goals in 369 matches before the loan (SI only). Not used; the 227th (two sources) is.

## Overlap check
grep of src/content/stories/ for Genoa, Achilles, Chievo, Red Bulls, LA Galaxy and statue: no story tells these events
(094 Kewell and 095 Gerrard mention an Achilles and LA Galaxy about other players). 910 (handball), 013 (Henry at Leeds,
2003), 016 (Owen v Beckham), 054 (Greece free kick), 045 (Invincibles): no overlap. One-legend check: Beckham's last
featured piece 054 (12 Dec); 065 Class of 92 (29 Dec) lists him fourth, not first. Henry's last featured piece 910
(18 Nov). The 9 Jan first choice (Zidane v Messi) avoids Henry.

## Topical tie-in
None honest enough for the body. BBC Sport's football and Arsenal RSS feeds (read 26 Dec 2026) show Arsenal top of the
Premier League (six points clear, 17 Dec) and linked with January signings in gossip columns, but nothing about Henry,
Beckham, Milan's loans or MLS loans. Gossip is not a fact, so nothing was added. A caption-free angle the caller may
use in planning only: the story posts in the first week of the January window.

## Picture queries (for the art director)
- Beckham: "David Beckham AC Milan 2010", "Beckham Milan 32", "David Beckham Milan 2009" (he wore 32 in the ESPN line-up
  data for 6 Jan 2010; check the photo's shirt).
- Henry: "Thierry Henry Arsenal 2012", "Thierry Henry Arsenal 12", "Henry Arsenal Leeds 2012".
- Do not invent file names; verify likeness and kit per docs/picture-guide.md.

## Routes tried (search)
- DuckDuckGo HTML: bot check ("anomaly") page; not bypassed.
- Bing: results load by script only; no links in HTML.
- Mojeek: 403 for automated queries.
- Brave Search: no results in HTML.
- Yahoo Search: connection failed (000).
- Guardian pages and date archives: 403 directly; Wayback copy of the archive empty; CDX prefix query needs authorisation.
- Getty captions: 403.
- What worked: BBC (old news.bbc.co.uk and new pages), SI, Fox Sports, Premier League, Daily Mail sitemap archive by
  day plus its articles, ESPN's public JSON API, Wayback copy of Gazzetta, raw Wikipedia (pointer to cited pages only).
- No browser tabs were opened.
