# Painting log, week of 28 Nov 2026 (heroes for 055, 059-064)

Painted 28 Nov 2026 with `npm run paint:codex` (Codex CLI 0.166.0 on the owner's ChatGPT plan; no API, no key, no refusals:
every Codex log ends "DONE"). Every try was opened at full size (1024 x 1024) and its faces, crests, logos and lettering
were checked again in enlarged crops next to the reference photo. Every try is kept in `design/paintings/codex/tries-2026-11-28/`; the accepted one is
also `design/paintings/NNN.png`. Time and tokens per try: `design/paintings/codex/usage.csv` (12 rows dated 2026-11-28).

Reference photos: entries in `data/reference-photos.json` under keys 055, 059, 060, 061, 062, 063, 064 (licence, kit and
the kit sources are in each entry's `kit` and `note`). The photo sent to Codex is `design/references/NNN-1.jpg` (and
`NNN-2.jpg` for a pair); where it is a crop of the Commons file, the entry's `note` says so. Credits rows were added to
`design/references/README.md`.

Standard points (docs/picture-guide.md): 1 likeness, 2 nothing cut off / headroom, 3 real period kit, 4 the moment makes
sense, 5 no mangled text, 6 comparisons: both players real and recognisable (only for pairs; "n/a" for single players).

## Summary

| Story | Accepted file | Tries | 1 | 2 | 3 | 4 | 5 | 6 | Grade |
|---|---|---|---|---|---|---|---|---|---|
| 055 Zico v Messi (published, src) | design/paintings/055.png = design/paintings/codex/tries-2026-11-28/055-try4-retouch.png | 3 Codex + 1 local retouch | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | good |
| 059 Greaves v Kaká | design/paintings/059.png = design/paintings/codex/tries-2026-11-28/059-try1.png | 1 | ✓ | ✓ | ✓ (see note) | ✓ | ✓ | ✓ | good |
| 060 Parma (Buffon, Cannavaro) | design/paintings/060.png = design/paintings/codex/tries-2026-11-28/060-try1.png | 1 | ✓ (small source) | ✓ | ✓ as photographed, Italy not Parma | ✓ | ✓ | n/a | acceptable |
| 061 France 2000 (Trezeguet) | design/paintings/061.png = design/paintings/codex/tries-2026-11-28/061-try1.png | 1 | ✓ | ✓ | ✓ (crest detail unverified) | ✓ | ✓ | n/a | good, crest flagged |
| 062 Rivaldo | design/paintings/062.png = design/paintings/codex/tries-2026-11-28/062-try2.png | 2 | ✓ | ✓ | ✓ | ✓ | ✓ | n/a | good |
| 063 Zlatan | design/paintings/063.png = design/paintings/codex/tries-2026-11-28/063-try3.png | 3 | ✓ | ✓ | ✓ (Umbro, see note) | ✓ | ✓ | n/a | good |
| 064 Super Depor (Donato) | design/paintings/064.png = design/paintings/codex/tries-2026-11-28/064-try1.png | 1 | ✓ | ✓ | n/a: no kit, as photographed | ✓ | ✓ | n/a | good (portrait, not the moment) |

## 055 Zico v Messi (key 055; story now in src/content/stories/055-zico-v-messi-13-december.mdx)

References: left `File:Zico flamengo elgrafico.jpg` (public domain, El Gráfico, https://commons.wikimedia.org/wiki/File:Zico_flamengo_elgrafico.jpg),
cropped to Zico as design/references/055-1.jpg; right `File:Lionel Messi WC2022.jpg` (CC BY 4.0, Hossein Zohrevand,
https://commons.wikimedia.org/wiki/File:Lionel_Messi_WC2022.jpg), chosen over the writer's first choice
File:Lionel-Messi-Argentina-2022-FIFA-World-Cup.jpg (same photographer and licence; face much smaller).
Kit check: the Zico photo shows LUBRAX, which is not 1981 (Wikipedia "CR Flamengo" kit table: adidas 1981-84, no shirt
sponsor until Petrobras/Lubrax in 1984; Flamengo's 23 Nov 1981 team photo File:Flamengo v cobreloa 1981 06.jpg shows hoops,
white CRF crest and no sponsor). Three stars beside the crest from 1980 (same Wikipedia article). OpenAI/Codex did not refuse Messi.

- Try 1 (design/paintings/codex/tries-2026-11-28/055-try1.png). Prompt: the final 055 prompt below, except that the Zico crest sentence read "the white CRF
  monogram crest on the left chest (the viewer's right) and the small white adidas trefoil on the right chest (the
  viewer's left) as in his photo,". Verdict: rejected. Likeness of both very good, LUBRAX removed, Messi kit exact, but
  the crest has only two stars (three in 1981) and an invented, misspelt "adidas" wordmark under the trefoil (point 5).
- Try 2 (design/paintings/codex/tries-2026-11-28/055-try2.png). Prompt: crest sentence changed to "the white CRF monogram crest on the left chest (the viewer's
  right) with exactly three small white stars stacked vertically just to its right, and on the right chest (the viewer's
  left) the small white adidas trefoil flower alone, with no word under it,". Verdict: rejected. Three stars now right;
  the wordmark under the trefoil is still there and garbled ("odolsa").
- Try 3 (design/paintings/codex/tries-2026-11-28/055-try3.png). Prompt: the final prompt below ("only the small white adidas trefoil flower symbol: NO letters
  or words anywhere on Zico's shirt"). Verdict: rejected as is. Everything right except the same garbled wordmark (about
  10 px tall) under the trefoil; Codex adds it every time.
- Try 4 (design/paintings/codex/tries-2026-11-28/055-try4-retouch.png): no new painting; a local colour edit of try 3 (the skill allows a local edit of an
  existing painting): the 34 x 21 px wordmark area under the trefoil was covered with a feathered patch of the same red
  fabric copied from 40 px to its right (Python/PIL). Verdict: ACCEPTED. 1 Zico and Messi both recognisable at first
  glance (checked side by side with the photos); 2 heads, fist and hair well inside with clear space above (fist top at
  about y 185, Zico's hair at about y 130); 3 Flamengo 1981 hoops, CRF crest with three stars, trefoil, no sponsor;
  Argentina 2022 adidas shirt, AFA crest with two stars, 10, SAVE THE PLANET armband exactly as the photo (the stylised A
  is in the real armband); 4 Zico's follow-through after a strike (ball outside the frame, as in the cropped photo),
  Messi's fist pump; 5 no mangled text after the edit; 6 both from real photos and recognisable.
  Published with `npm run publish-painting -- 55` on 28 Nov 2026 (public/images/stories/055-zico-v-messi-13-december.jpg,
  1440 x 1440), then the credit was corrected by hand to name both photos (as 052 does).

## 059 Greaves v Kaká (key 059)

References: left `File:Aankomst Engelse voetbalelftal op Schiphol, Bestanddeelnr 917-2187.jpg` (CC0, Jack de Nijs for
Anefo, https://commons.wikimedia.org/wiki/File:Aankomst_Engelse_voetbalelftal_op_Schiphol,_Bestanddeelnr_917-2187.jpg),
the CC0 original of "File:Jimmy Greaves (cropped).jpg" (that crop is CC BY-SA 3.0 nl), cropped to Greaves as
design/references/059-1.jpg; "File:Jimmy Greaves - 1961 - AC Milan.jpg" not used. Right `File:Kaka of AC Milan, April 19, 2009.jpg`
(CC BY 2.0, Tsutomu Takasu, https://commons.wikimedia.org/wiki/File:Kaka_of_AC_Milan,_April_19,_2009.jpg).
Kit check: Spurs' white shirt with the cockerel-on-ball shield, white crew neck, no number/maker/sponsor: Anefo CC0 team
photos of 15 May 1963 (white shirts) and 1 Nov 1961 (the same badge on the navy change shirt in the 1961-62 European Cup).
No free photo of the December 1961 home shirt itself was found, so the plain-white crew neck is from 1963. Milan 2007-08:
Wikipedia "2007-08 AC Milan season" kit image Kit_body_acm0708h.png (black collar; 2008-09 is a round neck,
Kit_body_acm_home_08-09.png) and the back of Kaká's own 2007-08 shirt in File:Kaka and Lula.JPG (28 Dec 2007): black
fold-down collar, "A.C. Milan" script. Maker adidas and sponsor bwin confirmed by both.

- Try 1 (design/paintings/codex/tries-2026-11-28/059-try1.png). Prompt: the final 059 prompt below. Verdict: ACCEPTED. 1 Greaves matches the 1964 photo
  feature for feature (checked side by side), Kaká instantly himself; 2 both heads well inside, about 190 px above
  Greaves and Kaká; 3 Spurs white shirt with the cockerel shield, no number; Milan red-black stripes, black shoulders with
  three red stripes, black fold-down collar, adidas, crest with star, bwin, Lega Calcio patch on the sleeve as in the
  photo; 4 two portraits, no invented action; 5 adidas and bwin clean; the tiny print round the Lega Calcio patch is a
  blur, as in the photo; 6 both real and recognisable.

## 060 Parma and Parmalat (key 060)

Reference: `File:Cannavaro, Buffon, Italia-Paraguay 1998.jpg` (public domain, PD-Italy, https://commons.wikimedia.org/wiki/File:Cannavaro,_Buffon,_Italia-Paraguay_1998.jpg),
592 x 458, taken at Parma's ground on 22 April 1998, when both were Parma players.
Routes tried for a better Buffon photo or a Parma kit: Commons searches "Buffon Parma", "Buffon 1999", "Buffon 2001",
"Parma Parmalat 1999", "Parma calcio 1990s", "Asprilla Parma", "Brolin Parma", "Crespo Parma", "Thuram Parma",
"Veron Parma" (none with a Parma-era player photo; only File:Hernán Crespo.png, 224 x 401, 2011); Category:Gianluigi Buffon
and Category:Gianluigi Buffon by year (earliest year 2006; only this 1998 photo from his Parma years). Parma's 1998-99
outfield kit is checkable (Wikipedia kit _parma9899h), but no free source shows the 1998-99 goalkeeper shirt, so a
repaint would have meant inventing it. Painted as photographed (Italy kit), as the writer's note asked.

- Try 1 (design/paintings/codex/tries-2026-11-28/060-try1.png). Prompt: the final 060 prompt below. Verdict: ACCEPTED, but merely acceptable. 1 Cannavaro is
  clearly himself; young Buffon (long dark hair, face shape) reads as him, but the source face is only about 50 px wide,
  so Codex had to fill in detail: owner to judge at a glance; 2 heads and raised hands inside with space above; 3 Italy
  1998 as photographed (grey keeper shirt 12, Italy badge; blue 5), not Parma; 4 both saluting the crowd, referee and
  Paraguay player removed; 5 numbers 5 and 12 clean, badges small; 6 n/a.

## 061 France 1998-2000 (key 061)

Reference: `File:David Trezeguet.jpg` (CC BY-SA 3.0, Roberto Vicario, 7 Oct 2007, https://commons.wikimedia.org/wiki/File:David_Trezeguet.jpg),
repainted from the Juventus shirt into France's Euro 2000 home shirt. Not used: File:France 98 4 (32552760140).jpg (the
man on the right does look like him, but only the file's categories name him, not who is where). Other Commons files of
him (2010-2018) are older or in civilian clothes.
Kit check: Wikipedia kit image Kit_body_france2000h.png (used on the "UEFA Euro 2000 final" page): royal blue, white
collar, red line to a red chest band, adidas; the final's line-up photo File:Italy - France, 2 July 2000.jpg (504 x 195)
shows blue shirts with the red band and blue shorts. His number 20 (Wikipedia "UEFA Euro 2000 squads") is not painted:
where it sat on the front could not be checked.

- Try 1 (design/paintings/codex/tries-2026-11-28/061-try1.png). Prompt: the final 061 prompt below. Verdict: ACCEPTED. 1 strong likeness (checked side by
  side); 2 head well inside, about 65 px of clear space; 3 Euro 2000 shirt as specified, adidas logo clean; the crest is
  painted as a gold cockerel over "FFF" with one star: the general form of the FFF badge, but its exact 2000 design was
  not checked against a photo (none free); 4 portrait; 5 "adidas" and "FFF" legible and correct; 6 n/a.

## 062 Rivaldo v Valencia (key 062)

Reference: `File:Rivaldo (full version).jpg` (CC BY 3.0 br, Laura Cortizo/Portal da Copa, 23 May 2014, https://commons.wikimedia.org/wiki/File:Rivaldo_(full_version).jpg),
cropped below the World Cup trophy he holds and enlarged 3x (design/references/062-1.jpg). Not used:
File:Rivaldo bunyodkor 2010.jpg (a 2010 match photo uploaded in 2020 as "own work" by a Wikipedia user; licence doubtful).
Other routes: Commons category Rivaldo (4 files) and searches "Rivaldo", "Rivaldo Vítor Borba Ferreira", "Rivaldo Mogi
Mirim", "Rivaldo pentacampeão", "Rivaldo Tour da Taça", "Rivaldo seleção brasileira", "Rivaldo Olympiacos", "Rivaldo AEK",
"Rivaldo Barcelona 2001": no Barcelona-era photo. The overhead kick was not painted (no photo of it: point 4); a
celebration portrait instead.
Kit check: Wikipedia "2000-01 FC Barcelona season": kit image Kit_body_barca0001h.png (blue and claret stripes, navy
collar with white V, Nike), squad number 10; Barcelona had no shirt sponsor in 2000-01.

- Try 1 (design/paintings/codex/tries-2026-11-28/062-try1.png). Prompt: the final 062 prompt below without the words ", his forearms bare with no tattoos and
  no letters on the skin". Verdict: rejected. Likeness and kit good, but Codex turned the photo's faint forearm tattoos
  into readable invented letters ("R R A D") (point 5), and those 2014 tattoos may not belong in 2001.
- Try 2 (design/paintings/codex/tries-2026-11-28/062-try2.png). Prompt: the final 062 prompt below. Verdict: ACCEPTED. 1 recognisably Rivaldo (checked side
  by side; he is painted from a 2014 face, so slightly older than 29); 2 fists inside the frame, head well below the top;
  3 Barcelona 2000-01 stripes, navy collar with white V, Nike swoosh, FCB crest, no sponsor; 4 a celebration, no trophy,
  no invented goal; 5 no lettering anywhere except "FCB" in the crest; 6 n/a.

## 063 Zlatan (key 063)

Reference: `File:Zlatan Ibrahimović Euro 2012 vs England (2).JPG` (CC BY-SA 3.0, Илья Хохлов, https://commons.wikimedia.org/wiki/File:Zlatan_Ibrahimovi%C4%87_Euro_2012_vs_England_(2).JPG),
525 x 656. Also viewed: "Euro 2012 vs England.JPG" (standing), "goal celebration Euro 2012 vs France" (from behind),
Gamla Ullevi SWE-ICE 15 (from behind). Commons searches for the 14 Nov 2012 match ("Sweden England 2012 Friends Arena",
"Friends Arena 14 November 2012", "Sverige England 2012") found only a stadium photo.
Kit check: Wikipedia "Sweden men's national football team": Umbro 2003-2013, adidas from 2013, so November 2012 was an
Umbro shirt; the Euro 2012 Umbro home shirt is painted as photographed. Not checked against a photo of the November match
itself (none free). The Euro 2012 "RESPECT" armband and the Euro 2012 ball were removed.

- Try 1 (design/paintings/codex/tries-2026-11-28/063-try1.png). Prompt: the final 063 prompt below, except that the ball sentence read "The ball on the grass at
  his feet as in the photo." and the headroom sentence was absent. Verdict: rejected. Likeness and kit right, but the
  ball is the Euro 2012 tournament ball (wrong for a November friendly, point 3) and only about 70 px above his head.
- Try 2 (design/paintings/codex/tries-2026-11-28/063-try2.png). Prompt: ball sentence "A plain white football with simple black panels on the grass at his
  feet (not the Euro 2012 ball)." plus the headroom sentence. Verdict: rejected. Headroom now fine (about 95 px), but
  the ball still has the Euro 2012 swirl design.
- Try 3 (design/paintings/codex/tries-2026-11-28/063-try3.png). Prompt: the final 063 prompt below (classic black-pentagon ball). Verdict: ACCEPTED. 1 instantly
  Zlatan (checked side by side); 2 about 100 px above his hair; 3 Umbro diamond, Sweden crest, blue 10, pinstripes, plain
  blue armband, shorts number 10; 4 a pass on the grass, ball where his foot sends it; 5 numbers and logos clean; 6 n/a.

## 064 Super Depor (key 064)

Reference: `File:DonatoGamadaSilva.jpg` (CC0, Kefren2002, 6 May 2025, https://commons.wikimedia.org/wiki/File:DonatoGamadaSilva.jpg),
cropped to Donato (design/references/064-1.jpg). Important: the file the brief called the "original",
File:Donatogamadasilva.jpg (CC BY-SA 4.0), is NOT the scarf photo: it is a different, blurred photo of a man in a yellow
T-shirt in a bar (current version 743 x 1168, uploaded 2022; the file history was checked). The scarf photo is only in
this CC0 file; its EXIF (Sony DSC-S750, 2025-05-06) supports own work, and the uploader added photos of Deportivo's Dani
Mallo and Jacques Songo'o from the same event. Identification rests on the uploader's description and that context.
Kit: Deportivo 1999-2000 was adidas with Feiraco (Wikipedia "Deportivo de La Coruña" kit table; the brief's "Fila" is
wrong), but he was not repainted in it: his only clear photo is from age 62 and he was 37 in May 2000, so a 2000 shirt
under a 2025 face would trade likeness and truth for the kit.

- Try 1 (design/paintings/codex/tries-2026-11-28/064-try1.png). Prompt: the final 064 prompt below. Verdict: ACCEPTED. 1 strong likeness; 2 head inside with
  about 80 px above; 3 n/a (jacket, shirt, Deportivo scarf as photographed); 4 a portrait of him today, alt says so;
  5 the scarf has no readable lettering; 6 n/a. Note: shows Donato now, not the 2000 moment.

## The exact prompts (final version of each; earlier tries differ only as described above)

Each prompt below went to Codex inside scripts/paint-codex.ts's fixed wrapper ("Call your built-in image_gen tool exactly
once ... Give image_gen the Image instructions below word for word ..."), with the reference photo(s) and the style
reference design/paintings/codex/style.jpg.

### 055
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period, and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. It shows two different players side by side: keep it as a split composition, the left player in the left half and the right player in the right half, joined by a soft vertical watercolour bleed down the middle. Each player's face, skin tone, hair, build, kit, shirt number, crest and logos must stay exactly as in his half of the photo (left: Flamengo's 1981 adidas home shirt: red-and-black hoops, white CRF crest, NO shirt sponsor (repainted from this later photo's LUBRAX shirt; Flamengo's first shirt sponsor came in 1984); right: Argentina's 2022 World Cup adidas home shirt, as photographed). The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: 13 Dec comparison, Zico v Messi. Left: Zico striking the ball, from his photo (cropped to him): his face, curly light-brown hair, expression, build and kicking pose exactly as in his photo, in Flamengo's 1981 home shirt: broad horizontal red and black hoops, the collar as in his photo, the white CRF monogram crest on the left chest (the viewer's right) with exactly three small white stars stacked vertically just to its right, and on the right chest (the viewer's left) only the small white adidas trefoil flower symbol: NO letters or words anywhere on Zico's shirt, but NO sponsor: remove the LUBRAX lettering and paint that black hoop plain black (Flamengo had no shirt sponsor in 1981). White shorts, red-and-black hooped socks. Right: Lionel Messi, head and upper body, right fist raised, his face, beard, hair, tattoos and expression exactly as in his photo, in Argentina's 2022 World Cup adidas home shirt exactly as photographed: sky-blue and white vertical stripes, black collar and black sleeve trim, the black adidas logo, the AFA crest with two gold stars above it, the black number 10 on the chest and the green SAVE THE PLANET captain's armband. Only these two players: no other figures, no advertising boards and no scoreboard lettering; the background is a blurred stadium crowd at night.
### 059
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period, and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. It shows two different players side by side: keep it as a split composition, the left player in the left half and the right player in the right half, joined by a soft vertical watercolour bleed down the middle. Each player's face, skin tone, hair, build, kit, shirt number, crest and logos must stay exactly as in his half of the photo (left: Tottenham's early-1960s white home shirt: plain white, white crew neck, cockerel-on-ball shield badge, no number, sponsor or maker's logo (painted over the coat in his 1964 photo); right: AC Milan's 2007-08 adidas home shirt with bwin: as photographed (2008-09) except a small black fold-down collar in place of the round neck). The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: 16 Dec comparison, Greaves v Kaká. Left: Jimmy Greaves, head and upper body, his face, short dark side-parted hair, expression and build exactly as in his black-and-white 1964 photo, painted in natural colour (fair skin, dark brown hair), but repaint his coat, shirt and tie as Tottenham Hotspur's early-1960s white home shirt: a plain white long-sleeved shirt with a plain white round crew neck and, on the left chest (the viewer's right), the small Tottenham badge: a navy cockerel standing on a ball inside a white shield outlined in navy. No number, no sponsor, no maker's logo. Right: Kaká, head and upper body, his face, wet dark hair and fierce expression exactly as in his photo, in AC Milan's 2007-08 adidas home shirt: red and black vertical stripes, black shoulders with three red adidas stripes, a small black fold-down collar (in place of the photo's round neck), the white adidas logo in the centre of the chest, the Milan crest with a small gold star above it on the left chest (the viewer's right) and the bwin sponsor in white lower-case letters across the chest, the round Lega Calcio patch on his right sleeve as in his photo. Only these two players: no other figures and no ball; the background is a blurred stadium crowd at night.
### 060
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Italy, 22 April 1998, as photographed: Buffon in the grey goalkeeper kit number 12, Cannavaro in blue number 5), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Gianluigi Buffon, aged 20 and a Parma player, with his Parma team-mate Fabio Cannavaro, at Parma's own ground, the Stadio Ennio Tardini, on 22 April 1998 (Italy 3-1 Paraguay): both with arms raised to the crowd under floodlights, their faces, hair, expressions and builds exactly as in the photo. Buffon on the right in the grey Italy goalkeeper shirt with dark blue trim, the Italy badge and the number 12 on the chest, black shorts with the number 12, yellow gloves; Cannavaro on the left in Italy's blue shirt with the number 5, white shorts with the number 5. Only these two players: remove the referee and the Paraguay player behind them; the background is a blurred night crowd.
### 061
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (France's Euro 2000 adidas home shirt: royal blue, white collar, red chest band, FFF crest with one star, blue shorts, in place of the photo's Juventus shirt), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: David Trezeguet, scorer of the golden goal in the Euro 2000 final, head and upper body: his face, very short dark hair, slim build, expression and pose exactly as in his photo, but repaint his Juventus shirt as France's Euro 2000 adidas home shirt: royal blue with short blue sleeves, a white fold-down collar, a thin red vertical line running down from the collar to a broad horizontal red band across the chest, the small white adidas three-bar logo on his right chest (the viewer's left) and the blue-white-red FFF cockerel crest with one gold star above it on his left chest (the viewer's right), both just above the red band; thin white-red-white stripes along the outer edge of each sleeve; blue shorts. No number on the front, no sponsor, nothing from the Juventus shirt (no stripes, no New Holland, no Nike, no Serie A patch). Only Trezeguet: the background is a blurred stadium crowd.
### 062
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Barcelona's 2000-01 Nike home shirt: blue and claret stripes, navy collar, no shirt sponsor, in place of the photo's red polo), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Rivaldo celebrating, head and upper body, both arms raised high above his head with his fists clenched: his face, shaved head, smile and build exactly as in his photo, his forearms bare with no tattoos and no letters on the skin (cropped below the trophy he holds there: paint no trophy, his raised hands are empty fists). Repaint his red polo shirt as Barcelona's 2000-01 Nike home shirt: vertical stripes of dark blue and deep claret red, a dark navy fold-down collar with a small white V insert at the neck, the small Nike swoosh on his right chest (the viewer's left) and the FC Barcelona crest on his left chest (the viewer's right), no sponsor on the chest. Only Rivaldo: no lettering, logos or banners from the photo's background; the background is a blurred stadium crowd at night under floodlights.
### 063
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Sweden's 2012 Umbro home shirt as photographed, captain's armband plain blue), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Zlatan Ibrahimović passing the ball for Sweden against England, 2012: his face, hair tied back, expression, build, tattoos and pose exactly as in his photo, in Sweden's yellow 2012 Umbro home shirt exactly as photographed: yellow with thin blue pinstripes, a blue V-neck collar, the blue Umbro diamond logo on his right chest (the viewer's left), the Sweden crest on his left chest (the viewer's right), the blue number 10 on the chest; blue shorts with the yellow number 10 and the Umbro logo; yellow socks with blue hoops. His blue captain's armband is plain blue with no lettering (remove the RESPECT logo). A classic white football with black pentagon patches (the traditional black-and-white ball, no swirls or curved stripes) on the grass at his feet, in place of the photo's Euro 2012 ball. Leave clear space above his head: the top of his hair sits well below the top edge, about one fifth of the way down. Only Zlatan: the background is a blurred crowd in yellow, no banner lettering.
### 064
Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (no kit: as photographed, with a Deportivo scarf), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Donato, who headed Deportivo's first goal on the night they won the 1999-2000 league title, today: head and upper body, smiling, his face, grey-black curly hair, skin tone, expression and build exactly as in his photo, in a dark navy jacket over a pale blue open-necked shirt, with Deportivo's light-blue and white scarf around his neck as in the photo (keep the scarf's pattern loose, with no readable lettering). Only Donato: no other people; the background is a dark, blurred room with warm lights.

