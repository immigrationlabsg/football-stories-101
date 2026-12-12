# Painting log, week of 12 Dec 2026 (hero repaints for 060 and 064)

Painted 12 Dec 2026 with `npm run paint:codex` (Codex CLI on the owner's ChatGPT plan; no API, no key, no refusals:
every Codex log ends "DONE"). Two heroes from 28 Nov failed the editor's check against the picture standard
(060: Buffon and Cannavaro in Italy kit; 064: Donato in a suit and scarf, no kit) and were repainted from new reference
photos. Every try was opened at full size (1024 x 1024) and its face, crest, maker's logo, sponsor and lettering were
checked again in enlarged crops next to the reference photo and next to a photo of the real shirt. Every try is kept in
`design/paintings/codex/tries-2026-12-12/` with its Codex log (`NNN-tryN-log.txt`); the paintings that failed on 28 Nov are kept there too as
`060-before-italy1998.png` and `064-before-donato2025.png`. The accepted try is also `design/paintings/NNN.png`.
Time and tokens per try: `design/paintings/codex/usage.csv` (5 rows dated 2026-12-12).

The prompt is built by `scripts/lib/paint-inputs.ts` from the entry's `kit` and `why` in `data/reference-photos.json`
(keys 060 and 064); between tries only the `why` text changed. The photo sent to Codex is `design/references/NNN-1.jpg`
(placed lower in the square for headroom). Credits rows are in `design/references/README.md`.

Standard points (docs/picture-guide.md): 1 likeness, 2 nothing cut off / headroom, 3 real period kit, 4 the moment makes
sense, 5 no mangled text, 6 comparisons (n/a: single players), 7 anonymous scenes only without a photo (n/a: both are
painted from a real photo of the named player).

## Summary

| Story | Accepted file | Tries | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Grade |
|---|---|---|---|---|---|---|---|---|---|---|
| 060 Parma (Cannavaro) | design/paintings/060.png = design/paintings/codex/tries-2026-12-12/060-try3.png | 3 | ✓ | ✓ | ✓ | ✓ | ✓ | n/a | n/a | good (face from his photo at 17, see note) |
| 064 Super Depor (Makaay) | design/paintings/064.png = design/paintings/codex/tries-2026-12-12/064-try2.png | 2 | ✓ | ✓ | ✓ | ✓ | ✓ | n/a | n/a | good |

Both published with `npm run publish-painting -- 60 64` on 12 Dec 2026: `public/images/stories/060-parma-parmalat-1990s.jpg`
and `public/images/stories/064-super-depor-deportivo-champions-2000.jpg` (1440 x 1440, opened at full size after
publishing), and the hero alt, credit and credit link rewritten in both story files.

## 060 Parma and Parmalat (key 060)

Reference: `File:Fabio Cannavaro Napoli 1990.jpg` (public domain, PD-Italia, unknown photographer; uploaded to it.wikipedia
by Snake90), https://commons.wikimedia.org/wiki/File:Fabio_Cannavaro_Napoli_1990.jpg, 928 x 1280. Its description: Cannavaro
aged 17 in Napoli's youth side (the ball reads "WORLD 94", so the photo may be from about 1991-93). design/references/060-1.jpg
is the file cropped at y 1170 to drop the "21" on his shorts. Cannavaro played for Parma 1995-2002 and started the 1999 UEFA
Cup final (story fact 3).

Why this photo: Commons has no free photo of any 1990s Parma player in Parma kit with a usable face. Searched 12 Dec 2026:
Commons API full-text searches "Buffon Parma", "Cannavaro Parma", "Crespo Parma", "Thuram Parma", "Verón Parma", "Zola Parma",
"Asprilla Parma", "Enrico Chiesa", "Parma calcio 1999", "Parmalat Parma football", "Dino Baggio Parma", "Fuser Parma",
"Sensini Parma", "Brolin Parma", "Parma AC 1993/1995", "Parma Coppa Italia 1999", "Parmalat shirt"; categories Players of
Parma Calcio 1913, History / Teams / Matches / line-ups of Parma Calcio 1913, and the categories of Buffon, Cannavaro, Crespo,
Thuram, Verón, Dino Baggio, Mussi, Benarrivo, Fuser, Balbo, Brolin, Couto, Ortega, Almeyda, Asprilla, Zola, Chiesa, Stoichkov,
Boghossian, Stanić, Ballotta, Sensini, Vanoli, Fiore. The only Parma-era photos are two sticker scans (Benarrivo 1993,
219 x 280; Sensini 1995-96, 147 x 213) and the 1998 Italy photo used before (faces about 50 px). Other candidates looked at:
Thuram 2007 (glasses, hand over the face), Thuram 2008 (small, far), Crespo 2007 at Inter (applauding, face small), Cannavaro
2006 World Cup. The Napoli photo has the largest, sharpest face of any 1999 finalist, so it is repainted in Parma's 1998-99
home shirt, as docs/picture-guide.md point 3 allows ("paint from the clearest photo of him... and name the season's kit").

Kit researched (1998-99 home):
- Source 1: storiadelparmacalcio.com, "Le maglie del Parma nella stagione 1998-1999" (Wayback 2017,
  https://web.archive.org/web/2016/http://www.storiadelparmacalcio.com/collezione-parma/98-99-maglie-parma.htm): "La Lotto,
  nuovo sponsor tecnico, propone... un modello a righe gialle e blu orizzontali"; "Sponsor Tecnico: Lotto - Sponsor sulla
  maglia: Parmalat (senza il 'fiore' nelle partite di Coppa Uefa)", with photos of Dino Baggio's and Chiesa's match shirts:
  lotto wordmark alone on the right chest, crest on the left chest (yellow band "PARMA A.C.", white half with black cross,
  yellow-and-blue striped half), Parmalat flower above "parmalat", no number on the front.
- Source 2: it.wikipedia "Parma Associazione Calcio 1998-1999", "Divise e sponsor": "Lo sponsor tecnico della stagione
  1998-1999 fu Lotto, mentre lo sponsor ufficiale fu Parmalat"; en.wikipedia "Parma Calcio 1913" kit table (Lotto 1998-99,
  Parmalat 1987-2003) and kit image Kit_body_parma9899h.png (yellow with blue hoops, blue collar).
- Squad number 17: en.wikipedia "1998–99 Parma AC season" and "1999 UEFA Cup final" line-up, and footballsquads.co.uk
  Parma 1998-1999 ("17 Fabio Cannavaro D"). Worn on the back only, so not painted. The flower version (Serie A and Coppa
  Italia) is painted; the source says UEFA Cup matches used Parmalat without the flower (so probably the 1999 final too; no free photo to confirm): noted in the entry's `note`.

- Try 1 (design/paintings/codex/tries-2026-12-12/060-try1.png). Verdict: rejected. Likeness very good (checked side by side). Invented
  details on the shirt: the Lotto double-diamond symbol and a yellow box/tab behind "lotto" (the real shirt has the
  wordmark alone, point 3/5), and the Parmalat flower drawn as a rounded daisy on a white halo (the real flower is blue
  with pointed petals, no white).

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/060-try1-log.txt`, the text Codex was told to pass to image_gen word for word):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Parma's 1998-99 Lotto home shirt: yellow with wide blue hoops, blue polo collar, lotto wordmark, Parma crest, Parmalat flower and wordmark, no front number (painted over the blue Napoli training shirt in his early-1990s photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Fabio Cannavaro, centre-back in Parma's 1999 UEFA Cup-winning side, head and upper body, holding a football in both hands at his waist, his face, short dark swept-back hair, heavy dark eyebrows, skin tone, serious expression and build exactly as in his photo. Repaint his blue Napoli training shirt as Parma's 1998-99 Lotto home shirt: bright yellow with wide royal-blue horizontal hoops across the body and sleeves (the hoop edges slightly soft), a royal-blue fold-down polo collar with a small yellow-trimmed V insert at the throat. On his right chest (the viewer's left) the small blue lotto wordmark; on his left chest (the viewer's right) the small Parma crest: a shield with a yellow band across the top with small dark lettering, below it the left half white with a black cross and the right half vertical yellow and blue stripes. Across the middle of the chest the Parmalat sponsor in blue: a blue eight-petal flower symbol above the word parmalat in bold blue lower-case letters. No number on the front of the shirt. The ball is a plain white football with black triangle panels and no lettering. Only Cannavaro: the background is a dark, blurred stadium at night with warm floodlights.

- Try 2 (design/paintings/codex/tries-2026-12-12/060-try2.png). Change: lotto wordmark only, no symbol or box; Parmalat flower described as on the shirt,
  no white. Verdict: rejected. Lotto now right and the crest reads PARMA A.C. correctly, but the blue hoop behind the
  sponsor fades out in the middle (a smeared patch at both sides of the chest), and two stray leaf-like marks sit beside
  the flower.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/060-try2-log.txt`, the text Codex was told to pass to image_gen word for word):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Parma's 1998-99 Lotto home shirt: yellow with wide blue hoops, blue polo collar, lotto wordmark, Parma crest, Parmalat flower and wordmark, no front number (painted over the blue Napoli training shirt in his early-1990s photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Fabio Cannavaro, centre-back in Parma's 1999 UEFA Cup-winning side, head and upper body, holding a football in both hands at his waist, his face, short dark swept-back hair, heavy dark eyebrows, skin tone, serious expression and build exactly as in his photo. Repaint his blue Napoli training shirt as Parma's 1998-99 Lotto home shirt: bright yellow with wide royal-blue horizontal hoops across the body and sleeves (the hoop edges slightly soft), a royal-blue fold-down polo collar with a small yellow-trimmed V insert at the throat. On his right chest (the viewer's left) only the word lotto in small dark-navy bold italic lower-case letters, printed straight onto the yellow: no symbol, no diamond, no box or patch behind it; on his left chest (the viewer's right) the small Parma crest: a shield with a yellow band across the top with small dark lettering, below it the left half white with a black cross and the right half vertical yellow and blue stripes. Across the middle of the chest the Parmalat sponsor printed straight onto the hoops in dark royal blue, with no white anywhere in it: the Parmalat flower (a blue sunburst of eight long pointed petals, with eight short points between them and a round blue centre, the yellow shirt showing through the gaps) above the word parmalat in bold blue lower-case letters. No number on the front of the shirt. The ball is a plain white football with black triangle panels and no lettering. Only Cannavaro: the background is a dark, blurred stadium at night with warm floodlights.

- Try 3 (design/paintings/codex/tries-2026-12-12/060-try3.png). Change: every blue hoop unbroken through the sponsor area; the flower across a blue hoop,
  outlined in yellow, "parmalat" on the next yellow hoop (the layout of the real shirt); nothing else near the flower.
  Verdict: ACCEPTED. 1 Cannavaro's face, swept-back wet hair, heavy brows and build as in the photo (side by side crop);
  he reads slightly older than the 17-year-old in the photo, closer to his Parma years. 2 hair top at about y 55 with dark
  background above, hands and ball whole, crest and sponsor well inside the frame. 3 Lotto 1998-99 home: yellow with blue
  hoops, blue polo collar with yellow trim, "lotto" wordmark alone, crest with PARMA A.C., cross and stripes, Parmalat flower
  above "parmalat", no front number: matches the storiadelparmacalcio shirt photo. 4 portrait holding a ball (no invented
  match action); one player, no extra limbs, five fingers per visible hand. 5 "lotto", "PARMA A.C.", "parmalat" spelt
  right; ball has no lettering. 6, 7 n/a.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/060-try3-log.txt`, the text Codex was told to pass to image_gen word for word):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Parma's 1998-99 Lotto home shirt: yellow with wide blue hoops, blue polo collar, lotto wordmark, Parma crest, Parmalat flower and wordmark, no front number (painted over the blue Napoli training shirt in his early-1990s photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Fabio Cannavaro, centre-back in Parma's 1999 UEFA Cup-winning side, head and upper body, holding a football in both hands at his waist, his face, short dark swept-back hair, heavy dark eyebrows, skin tone, serious expression and build exactly as in his photo. Repaint his blue Napoli training shirt as Parma's 1998-99 Lotto home shirt: bright yellow with wide royal-blue horizontal hoops across the body and sleeves (the hoop edges slightly soft), a royal-blue fold-down polo collar with a small yellow-trimmed V insert at the throat. On his right chest (the viewer's left) only the word lotto in small dark-navy bold italic lower-case letters, printed straight onto the yellow: no symbol, no diamond, no box or patch behind it; on his left chest (the viewer's right) the small Parma crest: a shield with a yellow band across the top with small dark lettering, below it the left half white with a black cross and the right half vertical yellow and blue stripes. Every blue hoop runs unbroken from one side of the shirt to the other, straight through the sponsor area, with no faded or missing patches. Across the middle of the chest the Parmalat sponsor printed in dark royal blue, with no white anywhere in it: the Parmalat flower (a blue sunburst of eight long pointed petals, with eight short points between them and a round blue centre) sitting across a blue hoop and outlined in thin yellow so it shows against the blue, and below it, on the next yellow hoop, the word parmalat in bold blue lower-case letters. Nothing else near the flower: no leaves, dots or marks. No number on the front of the shirt. The ball is a plain white football with black triangle panels and no lettering. Only Cannavaro: the background is a dark, blurred stadium at night with warm floodlights.

## 064 Super Depor (key 064)

Reference: `File:Roy Makaay 001.jpg` (public domain, PD-self by Knurftendans, Feyenoord open training, 7 Jul 2007; a crop of
File:Roy Makaay 006.jpg), https://commons.wikimedia.org/wiki/File:Roy_Makaay_001.jpg, 876 x 1109, used whole as
design/references/064-1.jpg. Makaay was Deportivo's number 7 in 1999-2000, La Liga top scorer for them that season (22),
and scored the 2-0 on title night, 19 May 2000 (docs/fact-checks/064.md, row 24; story fact 5). He was 25 then and 32 here,
with the same short dark hair.

Why this photo: Commons has no free photo of any Deportivo player from 1999-2000. Searched 12 Dec 2026: categories of
Donato, Djalminha, Makaay, Mauro Silva, Naybet, Songo'o, Diego Tristán, Manuel Pablo, Capdevila, Irureta (and Fran, Víctor,
Romero, Turu Flores, Pauleta, Flávio Conceição, Djukić: no category or no files), full-text searches "Donato Deportivo",
"Donato Gama", "Fran Deportivo", "Djalminha", "Makaay Deportivo", "Deportivo 2000 Liga", "Deportivo La Coruña 1999",
"Deportivo campeón 2000", "Super Depor", "Mauro Silva Deportivo", "Naybet", "Songo'o Deportivo", "Turu Flores", "Pauleta
Deportivo". Donato's free photos: 2025 suit and scarf (used before), 2014 bar photo (blurred), 2022 yellow T-shirt (small).
Djalminha: 2016 profile in a dim room, 2026 with glasses at 55. The eight 2007 Makaay photos were compared on a contact
sheet; 001 has the largest, sharpest face.

Kit researched (1999-2000 home):
- Source 1: `File:Camisetadjalminhaliga9900.jpg` (CC0, Magno2002, 21 May 2026, "Camiseta usada por Djalminha en la temporada
  99/00"), https://commons.wikimedia.org/wiki/File:Camisetadjalminhaliga9900.jpg: the real shirt: blue and white vertical
  stripes, plain white sleeves, blue collar with white stripes and buttoned placket, orange piping down the sides, orange-gold
  adidas logo on the right chest, gold-embroidered crest (red crown, gold ring, pennant with purple cross) on the left chest,
  FEIRACO in green on a white panel, no front number.
- Source 2: en.wikipedia "Deportivo de La Coruña" kit table (adidas 1997-2000; Feiraco 1992-2000) and the
  "1999–2000 Deportivo de La Coruña season" kit (blue-and-white stripes).
- Squad number 7: en.wikipedia "1999–2000 Deportivo de La Coruña season" and footballsquads.co.uk Deportivo 1999-2000
  ("7 Roy Makaay F"). On the back only, so not painted.

- Try 1 (design/paintings/codex/tries-2026-12-12/064-try1.png). Verdict: rejected. Likeness excellent. Invented three white adidas stripes over
  the shoulders and down the sleeves (the real shirt has plain white sleeves, point 3), and the crest ring carries
  garbled letters ("LAMINGOOMS... LGOUNA", point 5), drawn as a white-filled badge instead of gold outline embroidery.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/064-try1-log.txt`, the text Codex was told to pass to image_gen word for word):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Deportivo's 1999-2000 adidas home shirt: blue and white vertical stripes, blue collar with white stripes, adidas logo, gold-embroidered crest, FEIRACO in green on a white panel, no front number (painted over the black Feyenoord shirt in his 2007 photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Roy Makaay, who scored Deportivo's second goal on the night they won the 1999-2000 Spanish league title, head and upper body, his face, short dark spiky hair, dark eyebrows, light stubble and thin moustache, skin tone, expression and build exactly as in his photo, his head turned slightly towards the viewer's right as photographed. Repaint his black Feyenoord shirt as Deportivo de La Coruna's 1999-2000 adidas home shirt: wide vertical stripes of royal blue and white, a blue fold-down collar edged with three thin white stripes and a short buttoned placket at the throat, and thin orange piping curving down the sides from the armpits. On his right chest (the viewer's left) the small orange-gold adidas logo (three slanted bars above the word adidas); on his left chest (the viewer's right) the club crest embroidered in gold thread: a red and gold crown above a round gold ring, with a small pennant on a pole behind it carrying a purple diagonal cross. Across the chest a white rectangular panel with the sponsor FEIRACO in bold green capital letters. No number on the front of the shirt. Only Makaay: remove the man behind him and the fence; the background is a dark, blurred stadium crowd at night.

- Try 2 (design/paintings/codex/tries-2026-12-12/064-try2.png). Change: plain white sleeves, no stripes on the shoulders or sleeves; crest as a gold-thread
  outline with no white fill and the ring's lettering as gold stitches with no readable letters. Verdict: ACCEPTED.
  1 Makaay's face, hair, brows, stubble and moustache match the photo feature for feature (side by side crop). 2 hair top
  at about y 65 with background above; crest, logo and sponsor well inside. 3 adidas 1999-2000 home: blue and white stripes,
  plain white sleeves, blue collar with white stripes, placket, orange piping, adidas logo, gold crest with red crown and
  pennant with purple cross, FEIRACO on a white panel, no front number: matches the CC0 shirt photo. Small differences: the
  adidas logo sits on a blue stripe (on the real shirt it sits nearer a white one) and the collar is blue with white edge
  stripes where the real collar tips show blue-and-white stripes; neither is invented. 4 portrait; man and fence behind
  him removed. 5 "adidas" and "FEIRACO" spelt right; the crest ring is fine gold stitching with no readable letters (as
  the real embroidery looks at this size). 6, 7 n/a.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/064-try2-log.txt`, the text Codex was told to pass to image_gen word for word):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Deportivo's 1999-2000 adidas home shirt: blue and white vertical stripes, blue collar with white stripes, adidas logo, gold-embroidered crest, FEIRACO in green on a white panel, no front number (painted over the black Feyenoord shirt in his 2007 photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Roy Makaay, who scored Deportivo's second goal on the night they won the 1999-2000 Spanish league title, head and upper body, his face, short dark spiky hair, dark eyebrows, light stubble and thin moustache, skin tone, expression and build exactly as in his photo, his head turned slightly towards the viewer's right as photographed. Repaint his black Feyenoord shirt as Deportivo de La Coruna's 1999-2000 adidas home shirt: wide vertical stripes of royal blue and white, a blue fold-down collar edged with three thin white stripes and a short buttoned placket at the throat, thin orange piping curving down the sides from the armpits, and plain white short sleeves: no stripes on the shoulders or sleeves. On his right chest (the viewer's left) the small orange-gold adidas logo (three slanted bars above the word adidas); on his left chest (the viewer's right) the club crest embroidered as a gold-thread outline straight onto the striped fabric, with no white fill: a red and gold crown on top, a round gold ring below it, and a pennant on a thin gold pole whose triangle runs across the ring to a point on the right, with a purple diagonal cross (an X) on light blue inside the ring. The ring's lettering is too small to read: paint it as a fine row of gold stitches with no readable letters. Across the chest a white rectangular panel with the sponsor FEIRACO in bold green capital letters. No number on the front of the shirt. Only Makaay: remove the man behind him and the fence; the background is a dark, blurred stadium crowd at night.

## Not checked here

- The rendered cards (cover, reveal, Threads and Reel cards) that use these heroes were not rendered or checked in this
  task; check them at full size before scheduling.
- 064's `players` list still has Donato first; the painting now shows Makaay (fourth). 060's list has Buffon first; the
  painting shows Cannavaro (second). The editor reorders `players` (outside this task's files).

## 065 Manchester United's Class of 92 (key 065), added 12 Dec 2026

| Story | Accepted file | Tries | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Grade |
|---|---|---|---|---|---|---|---|---|---|---|
| 065 Class of 92 (Scholes) | design/paintings/065.png = design/paintings/codex/tries-2026-12-12/065-try2.png | 2 | ✓ | ✓ | ✓ | ✓ | ✓ | n/a | n/a | good (face at 33, see note) |

Reference: `File:P Scholes.jpg` (CC BY 2.0, James Adams, Flickr jmage; Manchester United v Juventus, 6 Aug 2008; licence
template cc-by-2.0, Flickr review passed 16 Nov 2008), https://commons.wikimedia.org/wiki/File:P_Scholes.jpg, the writer's
first choice (drafts/week-2026-12-12/065-photos.json). design/references/065-1.jpg is the file cropped to head and upper
body (x 10-76 %, y 4-60 %). No 1990s Scholes photo with a readable face: Category:Paul Scholes checked 12 Dec 2026; the
1999 FA Cup final photos (Michael Cairns) are long shots, and in File:1999 FA Cup Final Scholes goal celeb (cropped).jpg
he is hidden in the huddle.

Kit researched (1995-96 home, the double season):
- Source 1: historicalkits.co.uk, Manchester United page (Wayback 21 Dec 2019,
  https://web.archive.org/web/2019/https://www.historicalkits.co.uk/Manchester_United/Manchester_United.htm; the live
  domain now redirects to a casino page, so it was not used): kit drawing "Umbro 1994-1996": red, black collar trimmed in
  white with a V at the throat, Umbro logo, crest, SHARP in white, shadow print of the stadium; text: "the lettering changed
  from white to gold in 1993 and the ship also became gold".
- Source 2: en.wikipedia "1995–96 Manchester United F.C. season" kit (pattern _manutdh9496: black V collar with white trim,
  red, white shorts, black socks) and en.wikipedia "Manchester United F.C." kit table (Umbro 1992-2000, Sharp Electronics
  1982-2000).
- Crest wording MANCHESTER / UNITED on the scrolls: the club crest of the time, painted from general knowledge of the badge
  and checked only against the low-resolution historicalkits drawing; the small side scrolls (which carried FOOTBALL and
  CLUB until 1998) are painted plain gold, not invented.
- Squad number 22 in 1995-96: en.wikipedia season page squad table and footballsquads.co.uk Manchester United 1995-1996
  ("22 Paul Scholes M"). On the back only, so not painted.

- Try 1 (design/paintings/codex/tries-2026-12-12/065-try1.png). Verdict: rejected. Likeness excellent; collar, Umbro diamond, SHARP right. The crest scrolls
  carry garbled pseudo-letters (point 5), and the shadow print came out as diamonds rather than a stadium stand.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/065-try1-log.txt`):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Manchester United's 1994-96 Umbro home shirt (worn in the 1995-96 double season): red with a faint stadium shadow print, black collar edged in white, white Umbro logo, crest with gold ship and lettering, SHARP in white, no front number (painted over the 2007-09 Nike/AIG shirt in his 2008 photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Paul Scholes, the Class of 92 midfielder who won the league and FA Cup double with Manchester United in 1995-96, head and upper body, his body turned to the viewer's left and his head turned back towards the viewer as photographed, his face, short ginger-red hair, pale freckled skin, light eyebrows, steady expression and build exactly as in his photo. Repaint his 2008 Nike shirt as Manchester United's 1994-96 Umbro home shirt: bright red, with a faint darker-red shadow print of a stadium stand across the body, a black fold-down collar edged with a thin white line, meeting in a short black-and-white V at the throat, and short sleeves with black cuffs edged in white. On his right chest (the viewer's left) the small white Umbro double-diamond logo; on his left chest (the viewer's right) the small club crest: a shield with a gold sailing ship above a gold devil holding a trident on red, gold scrolls above and below it whose lettering is too small to read (paint it as fine gold strokes with no readable letters). Across the chest the sponsor SHARP in bold white capital letters, fully visible even though his body is turned. No number on the front of the shirt. Only Scholes: the background is a dark, blurred stadium crowd at night under floodlights.

- Try 2 (design/paintings/codex/tries-2026-12-12/065-try2.png). Change: crest scrolls spelt MANCHESTER (top) and UNITED (bottom), side scrolls plain; shadow
  print described as stadium stands and roof, no diamonds. Verdict: ACCEPTED. 1 Scholes's face, ginger hair, freckles,
  brows and build match the photo (side by side crop). 2 hair top at about y 85 with background above; crest, logo and
  sponsor well inside. 3 1994-96 Umbro home: red, black collar with white edge and V, black cuffs edged white, white Umbro
  double diamond, gold crest with ship and devil, SHARP in white, stadium shadow print on the lower body, no front number.
  4 portrait, as photographed; one player, no extra limbs. 5 "SHARP", "MANCHESTER", "UNITED" spelt right; no other
  lettering. 6, 7 n/a. Published with `npm run publish-painting -- 65`: public/images/stories/065-manchester-united-class-of-92.jpg
  (1440 x 1440, opened at full size); credit "Painting after a photo by James Adams, CC BY 2.0, via Wikimedia Commons.
  Image generated with AI.", creditUrl the Commons page.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/065-try2-log.txt`):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Manchester United's 1994-96 Umbro home shirt (worn in the 1995-96 double season): red with a faint stadium shadow print, black collar edged in white, white Umbro logo, crest with gold ship and lettering, SHARP in white, no front number (painted over the 2007-09 Nike/AIG shirt in his 2008 photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Paul Scholes, the Class of 92 midfielder who won the league and FA Cup double with Manchester United in 1995-96, head and upper body, his body turned to the viewer's left and his head turned back towards the viewer as photographed, his face, short ginger-red hair, pale freckled skin, light eyebrows, steady expression and build exactly as in his photo. Repaint his 2008 Nike shirt as Manchester United's 1994-96 Umbro home shirt: bright red, with a faint darker-red shadow print of a football stadium's stands and roof across the lower body (no diamonds or geometric pattern), a black fold-down collar edged with a thin white line, meeting in a short black-and-white V at the throat, and short sleeves with black cuffs edged in white. On his right chest (the viewer's left) the small white Umbro double-diamond logo; on his left chest (the viewer's right) the small club crest, outlined in gold: a shield with a gold sailing ship above a gold devil holding a trident on red, a scroll above the shield reading MANCHESTER and a scroll below reading UNITED, in clean gold capital letters spelt exactly so, and a small plain gold scroll on each side; no other letters anywhere on the crest. Across the chest the sponsor SHARP in bold white capital letters, fully visible even though his body is turned. No number on the front of the shirt. Only Scholes: the background is a dark, blurred stadium crowd at night under floodlights.

Weak spots: the face is Scholes at 33 (2008), kept exactly as photographed, so he looks older than the 21-year-old of
1995-96; no free photo of him young exists. The stadium shadow print is more visible than the faint print on the real shirt.
Cards using this hero were not rendered or checked.


## 058 Lily Parr (repaint, 12 Dec 2026)

| Picture | Tries | Result |
|---|---|---|
| 058 hero (public/images/stories/030-lily-parr.jpg) | 2 | Try 2 accepted |

Why repainted: the verifier failed the old hero. It had invented badges with garbled letters ("COLLEIIIID KRIIII"), a mouth
kiss where the photo has a cheek kiss, and it showed Alice Kell, not Parr, under a hook about Parr.

Reference: a free photo of Lily Parr herself exists, so she is painted, not the kiss photo.
File:Lily Parr (1905-1978) school portrait.jpg, Public domain (PD-UK-unknown, about 1920, source findagrave),
https://commons.wikimedia.org/wiki/File:Lily_Parr_(1905-1978)_school_portrait.jpg, saved as design/references/058-1.jpg
(202 x 248). Other Parr photos checked: File:Lily Parr (1905-1978) portrait.png (kicking, 199 x 391, face about 25 px,
too small for a likeness; used for the kit only).

Kit sources (her school photo shows a dark dress, so the jersey is painted over it):
- File:Lily Parr (1905-1978) portrait.png (Commons, PD): Parr in a white long-sleeved jersey with a small crown badge.
- File:Dick, Kerr Ladies.jpg (Commons, PD, 1925 team photo at Deepdale): white jerseys with a laced neck and a small badge.
No lettering, numbers, sponsor or maker existed on the kit, and none is painted. The hooped cap is left off so her hair
stays as photographed.

- Try 1 (design/paintings/codex/tries-2026-12-12/058-try1.png). Verdict: rejected. Point 1 failed: she looks about 30,
  with a long, hollow-cheeked face, not the round teenage face of the photo. The badge also had an invented football in it.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/058-try1-log.txt`):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Dick, Kerr Ladies' early-1920s kit: plain white long-sleeved jersey with a laced neck and a small crown badge, no lettering, numbers, sponsor or maker (painted over the dark dress in her school photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Lily Parr, the Dick, Kerr Ladies forward, as a teenager around 1920, head and shoulders, facing the viewer, her face, wide-set pale eyes, straight brows, small closed-mouth smile, fair skin, thick wavy dark hair in a bob with a side parting, and slight build exactly as in her black-and-white photo, painted in natural colour (fair skin, dark brown hair). Repaint her dark dress as the Dick, Kerr Ladies jersey of the early 1920s: a plain white, heavy long-sleeved cotton football jersey with a small laced opening at the neck (a short slit with a thin cord), and on her left chest (the viewer's right) a small dark embroidered club badge: a little crown above a round emblem, with no lettering at all. No numbers, no sponsor, no maker's logo, no other badges or writing anywhere. Only Lily Parr: the background is a blurred 1920s football ground on a grey winter afternoon, a dark wooden stand and a crowd in flat caps as soft colour.

- Try 2 (design/paintings/codex/tries-2026-12-12/058-try2.png). Change: her age (about 15) and the round, full-cheeked face
  are spelt out, with "not a grown woman"; the badge is a crown over a small shield with indistinct embroidery, no ball.
  Verdict: ACCEPTED. 1 Face matches the school photo side by side: round face, wide-set pale eyes, straight brows, small
  closed smile, thick wavy bob with a side parting. 2 Whole head with background above (hair top at about y 60 of 1024);
  on the cover card the head sits fully below the text band. 3 Plain white heavy jersey, laced neck, small crown badge; no
  numbers, sponsor or maker. 4 Head-and-shoulders portrait, one person, no extra limbs. 5 No lettering anywhere (badge
  zoomed: no letters). 6, 7 n/a. Published with `npm run publish-painting -- 58` to the story's own hero.src
  public/images/stories/030-lily-parr.jpg (1440 x 1440, opened at full size). Hero block now: alt "Watercolour painting of a
  teenage Lily Parr in the Dick, Kerr Ladies' white jersey with a small crown badge", creditUrl the school-portrait Commons
  page, credit "Painting after a public-domain photo, via Wikimedia Commons. Image generated with AI." data/hero-sources.json
  unchanged (SHA-1 5f36b2ea290645ee34d943220a14b54ee5ea5be5 before and after). `npm run images` rendered
  public/images/derived/058-ig-01.png; opened at full size: hook band on top, whole head below it, no clash.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/058-try2-log.txt`):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period (Dick, Kerr Ladies' early-1920s kit: plain white long-sleeved jersey with a laced neck and a small crown badge, no lettering, numbers, sponsor or maker (painted over the dark dress in her school photo)), and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: Lily Parr, the Dick, Kerr Ladies forward, aged about 15 around 1920, head and shoulders, facing the viewer, her face exactly as in her black-and-white photo: a young teenage girl's soft, round, full-cheeked face with a short chin, wide-set pale eyes, straight brows, a small closed-mouth smile, smooth fair skin, and thick wavy dark hair in a full bob with a side parting; keep her as young as in the photo, not a grown woman, with no hollow cheeks or lines. Painted in natural colour (fair skin, dark brown hair). Repaint her dark dress as the Dick, Kerr Ladies jersey of the early 1920s: a plain white, heavy long-sleeved cotton football jersey with a small laced opening at the neck (a short slit with a thin cord), and on her left chest (the viewer's right) a small dark embroidered club badge: a little crown above a small round shield filled with indistinct dark embroidery (no ball, no lettering). No numbers, no sponsor, no maker's logo, no other badges or writing anywhere. Only Lily Parr: the background is a blurred 1920s football ground on a grey winter afternoon, a dark wooden stand and a crowd in flat caps as soft colour.

Weak spots: the jersey is painted over a school dress (her only usable face photo), so the kit is a reconstruction from two
period photos, not the photo's own clothes. The badge detail inside the shield is deliberately indistinct because no photo
shows it sharply. The story's `prompt:` line (an old still-life idea) was left as it was; it is not used for this hero.


## 059 Greaves v Kaká (repaint, 12 Dec 2026)

| Picture | Tries | Result |
|---|---|---|
| 059 hero (public/images/stories/059-greaves-v-kaka-16-december.jpg) | 1 | Try 1 accepted |

Why repainted: the verifier failed the old hero. Kaká wore Milan's red-and-black 2007-08 home shirt with a Lega Calcio patch,
but the story's moment is the 16 Dec 2007 Club World Cup final v Boca Juniors, where Milan wore white. The old file is kept as
design/paintings/codex/tries-2026-12-12/059-before-repaint.png.

References (unchanged, data/reference-photos.json "059"):
- Left, Greaves: File:Aankomst Engelse voetbalelftal op Schiphol, Bestanddeelnr 917-2187.jpg, CC0, Jack de Nijs for Anefo,
  https://commons.wikimedia.org/wiki/File:Aankomst_Engelse_voetbalelftal_op_Schiphol,_Bestanddeelnr_917-2187.jpg (design/references/059-1.jpg).
- Right, Kaká: File:Kaka of AC Milan, April 19, 2009.jpg, CC BY 2.0, Tsutomu Takasu,
  https://commons.wikimedia.org/wiki/File:Kaka_of_AC_Milan,_April_19,_2009.jpg (design/references/059-2.jpg).
The Greaves text in the prompt is word for word the same as for the accepted earlier version; only the Kaká text changed.

Kit for the final (two sources, neither of them Wikipedia):
1. FIFA.com's own photo gallery of the final (match 61295, 16 Dec 2007, International Stadium Yokohama), archived at
   https://web.archive.org/web/2016/http://www.fifa.com/clubworldcup/matches/round=249933/match=61295/photos/index.html
   and the match page .../match=61295/index.html (photo "Boca Juniors 2:4 AC Milan", 1558195_large.jpg). The photos show Kaká
   in action against Boca and with the trophy, plus Inzaghi, Gattuso and the team groups. The shirt is white with long sleeves,
   red-black-red stripes over the shoulders and down the sleeves, a white fold-down collar, a black adidas logo, the crest with
   a gold star and black "bwin". A small rectangular FIFA Club World Cup Japan 2007 patch (blue, orange ball) is on the right
   sleeve, there is no Lega Calcio patch, and a round navy patch is on the left sleeve.
2. Football Kit Archive, "AC Milan 2007-08 Away Kit" (Cloudflare check on the live site, so read from the Archive copy of
   30 Sep 2024: https://web.archive.org/web/20240930182934/https://www.footballkitarchive.com/ac-milan-2007-08-away-kit/).
   It lists "Club World Cup" among the away kit's competitions and has a separate "AC Milan 2007-08 Club World Cup Away"
   version (that page is not archived). Its shirt image: white, red-black-red sleeve stripes, black adidas and bwin.
en.wikipedia's final article (kit pattern _acm0708a, white body) agrees and was used only as a pointer.
Left out on purpose: the left-sleeve navy patch (that sleeve is out of view in Kaká's pose) and a small gold match-detail
embroidery on the chest (too small to paint without garbled letters). No shirt number is painted: it is on the back only.

- Try 1 (design/paintings/codex/tries-2026-12-12/059-try1.png, log 059-try1-log.txt, 81 s, 25,105 tokens). Verdict: ACCEPTED.
  1 Likeness: Kaká's face, wet hair and fierce open-mouthed expression match his photo side by side. Greaves's face, hair and
  build match his 1964 photo and the earlier accepted painting. The pixels are new, since a repaint cannot keep them, but the
  likeness, crew neck and badge are the same.
  2 Framing: both whole heads with space above (hair tops at about y 170 and y 130 of 1024). On the cover card both heads sit
  fully below the text band.
  3 Kit: Greaves in the Spurs white shirt with the crew neck and the navy cockerel-on-ball shield, unchanged. Kaká in the white
  2007-08 away shirt: long sleeves, red-black-red stripes from collar to cuff, white fold-down collar, adidas logo, Milan crest
  "ACM 1899" with a gold star, black bwin. A FIFA Club World Cup patch is on his right sleeve (the viewer's left), and there is
  no Lega Calcio or Serie A patch.
  4 Limbs: two players, no extra limbs, natural arms.
  5 Text: "adidas", "bwin", "ACM", "1899" and "FIFA" are spelt right. The real patch's tiny "Club World Cup Japan 2007" lettering
  is simplified to "FIFA" under the ball; no invented letters.
  6, 7 Moment: a side-by-side portrait of the two 16 December men, each in the shirt of his day; it makes sense.
  Published with `npm run publish-painting -- 59` (1440 x 1440, opened at full size). It rewrote the credit with one name and the
  creditUrl to the Greaves file, so both were restored by hand. The hero block now differs from before only in the alt:
  "Watercolour painting split in two: Jimmy Greaves in Tottenham's white shirt with the cockerel badge and Kaká in AC Milan's white
  bwin away shirt from the 2007 Club World Cup final". credit: "Painting after photos by Jack de Nijs for Anefo (CC0) and Tsutomu
  Takasu (CC BY 2.0), via Wikimedia Commons. Image generated with AI." creditUrl: the Kaká Commons page, as before.
  data/hero-sources.json is unchanged (SHA-1 5f36b2ea...). `npm run images` rendered public/images/derived/059-ig-01.png, opened
  at full size.

  Exact prompt (from `design/paintings/codex/tries-2026-12-12/059-try1-log.txt`):

  > Repaint the first image as a detailed, semi-realistic watercolour illustration, like a sports-magazine cover. Vivid, saturated colours with strong contrast, crisp detail, confident brush edges, paper texture and loose splashes only around the borders, and a dark, detailed background with any crowd as blurred colour. Square (1:1) frame, the main subject clearly in view with clear space between the top of the head and the top edge. Keep the colours true to the period, and keep every crest, logo, stripe, shirt number and lettering exactly as in the photo. Keep the composition, pose, faces and likenesses exactly as photographed: each person's face, skin tone, hair and build must stay true to the photo, so the player is instantly recognisable. Show the whole head and hair inside the frame with clear space above it; never crop the top of a head. Do not add text, a signature or a frame. It shows two different players side by side: keep it as a split composition, the left player in the left half and the right player in the right half, joined by a soft vertical watercolour bleed down the middle. Each player's face, skin tone, hair, build, kit, shirt number, crest and logos must stay exactly as in his half of the photo (left: Tottenham's early-1960s white home shirt: plain white, white crew neck, cockerel-on-ball shield badge, no number, sponsor or maker's logo (painted over the coat in his 1964 photo); right: AC Milan's 2007-08 adidas white away shirt with bwin, as worn in the 16 Dec 2007 Club World Cup final: white, long sleeves, red-black-red stripes over the shoulders and down the sleeves, white fold-down collar, black adidas logo, Milan crest with gold star, black bwin, FIFA Club World Cup patch on the right sleeve, no Lega Calcio patch (painted over the 2008-09 home shirt in his photo)). The second image is the style reference: match its colour saturation, level of detail, contrast and brushwork, but not its subject, pose or composition. Scene: 16 Dec comparison, Greaves v Kaká. Left: Jimmy Greaves, head and upper body, his face, short dark side-parted hair, expression and build exactly as in his black-and-white 1964 photo, painted in natural colour (fair skin, dark brown hair), but repaint his coat, shirt and tie as Tottenham Hotspur's early-1960s white home shirt: a plain white long-sleeved shirt with a plain white round crew neck and, on the left chest (the viewer's right), the small Tottenham badge: a navy cockerel standing on a ball inside a white shield outlined in navy. No number, no sponsor, no maker's logo. Right: Kaká, head and upper body, his face, wet dark hair and fierce expression exactly as in his photo, in AC Milan's 2007-08 adidas white away shirt as worn in the Club World Cup final: a plain white shirt with long white sleeves and a small white fold-down collar; three thin stripes (red, black, red) run from the collar over each shoulder and down the outside of each sleeve; the black adidas logo at the top centre of the chest, the Milan crest (red and black stripes in a red-bordered oval) with a small gold star above it on the left chest (the viewer's right), and the bwin sponsor in large black lower-case letters across the chest; on his right sleeve (the viewer's left) a small rectangular FIFA Club World Cup patch, blue with an orange ball, in place of the patch in his photo. No other patches, no shirt number and no other writing. Paint the shirt as clean white fabric, not his photo's red and black stripes, and the black base layer of his photo as white long sleeves of the same shirt. Only these two players: no other figures and no ball; the background is a blurred stadium crowd at night.

Weak spots: in the cover-card crop (059-ig-01) the watercolour edge on the right trims the last letter of "bwin" a little.
The sleeve patch is a faithful simplification, not a letter-exact copy. Kaká's face comes from a 2009 photo (he was 25 in the
final, 26 in the photo), so the gap is small.
