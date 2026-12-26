# Hero blocks for 097-103 (art director, 26 Dec 2026)

All seven paintings are accepted and already published at the `src` paths the story files use (1440x1440 JPEG from
design/paintings/NNN.png, the same conversion as `npm run publish-painting`). The master session replaces each story's
whole `hero:` block with the block below; for 099 that also removes the placeholder `prompt:` line. Credit forms follow
scripts/publish-painting.ts (CC BY: "a photo by NAME, LICENCE"; CC0: "a photo by NAME, CC0"; public domain: "a
public-domain photo") and the pair form of 088. Tries and verdicts: drafts/weekly-2026-12-26/qa/paint-log.md. Sources:
data/reference-photos.json keys "097"-"103".

## 097 Cruyff v Cristiano Ronaldo
```yaml
hero:
  src: "/images/stories/097-cruyff-v-cristiano-ronaldo-31-december.jpg"
  alt: "Watercolour painting split in two: a young Johan Cruyff with long brown hair in the Netherlands' orange shirt, and a young Cristiano Ronaldo in Manchester United's red Vodafone shirt"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Ronaldo_-_Manchester_United_vs_Chelsea.jpg"
  credit: "Painting after photos by Rob Mieremet / Anefo (CC0) and Ray Booysen (CC BY 2.0), via Wikimedia Commons. Image generated with AI."
```
creditUrl links the CC BY photo (its licence needs the attribution link); the CC0 Cruyff photo is
https://commons.wikimedia.org/wiki/File:Johan_Cruyff_1974c.jpg (088 also links one of its two photos).
Photos: Cruyff 30 Apr 1974 (Netherlands orange); Ronaldo at Stamford Bridge 29 Apr 2006 (2005-06 United shirt, the season of the 31 Dec 2005 Bolton double).

## 098 Galatasaray 2000 / Hagi
```yaml
hero:
  src: "/images/stories/098-galatasaray-hagi-uefa-cup-2000.jpg"
  alt: "Watercolour painting of Gheorghe Hagi in Galatasaray's red and yellow striped shirt, leaning forward with his hands on his knees"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Last_photo_before_the_game_with_Gheorghe_Hagi.jpg"
  credit: "Painting after a photo by dan_avraham2000, CC BY 2.0, via Wikimedia Commons. Image generated with AI."
```
Redone 26 Dec: Hagi's face from the 2008 photo, repainted in Galatasaray's 1999-2000 adidas home stripes. Open point: the
real shirt's chest sponsor (Marshall Boya, per Wikipedia) is left off because no photo showed how it looked. In the
final itself Galatasaray wore their white away kit.

## 099 Van Gaal's Ajax / Frank Rijkaard
```yaml
hero:
  src: "/images/stories/099-van-gaal-ajax-rijkaard-vienna-1995.jpg"
  alt: "Watercolour painting of Frank Rijkaard smiling with both fists raised, in Ajax's navy and red 1995 Champions League final shirt with ABN AMRO down the side"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Ajax_tegen_Feyenoord_4-2_Rijkaard_verlaat_juichend_het_veld._Uiterst_links_van_,_Bestanddeelnr_933-3308.jpg"
  credit: "Painting after a photo by Rob Bogaerts / Anefo, CC0, via Wikimedia Commons. Image generated with AI."
```
Redone 26 Dec: face and pose from the 1985 photo, repainted in the Umbro / ABN·AMRO shirt Ajax wore in the Vienna final, 24 May 1995.

## 100 Iniesta v Torres
```yaml
hero:
  src: "/images/stories/100-iniesta-v-torres-3-january.jpg"
  alt: "Watercolour painting split in two: Andrés Iniesta smiling in Barcelona's half blue, half garnet unicef shirt, and Fernando Torres in Liverpool's red Carlsberg shirt"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Andr%C3%A9s_Iniesta_2011.jpg"
  credit: "Painting after photos by Christopher Johnson (CC BY-SA 2.0) and Vincent Teeuwen (CC BY 2.0), via Wikimedia Commons. Image generated with AI."
```
Second photo: https://commons.wikimedia.org/wiki/File:Fernando_Torres_vs_Utrecht.jpg (Torres repainted from Liverpool's 2010 black away kit into the 2008-09 red home shirt of 3 Jan 2009). Redone 26 Dec: Iniesta repainted from his 2011 photo into Barcelona's 2008-09 home shirt (halves, unicef), medal removed.

## 101 Roberto Baggio
```yaml
hero:
  src: "/images/stories/101-roberto-baggio-italys-third-miss-pasadena.jpg"
  alt: "Watercolour painting of a young Roberto Baggio with curly dark hair in Italy's blue 1994 World Cup shirt"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Roberto_Baggio_-_Italia_%2790.jpg"
  credit: "Painting after a public-domain photo, via Wikimedia Commons. Image generated with AI."
```
Face from the 1990 photo; shirt repainted as the 1994 shirt from the real USA 94 Baggio shirt in Florence's Museo del Calcio (File:Maglia di roberto baggio indossata in USA 1994, 01.JPG, used only as the kit reference, not painted from).

## 102 Ronaldo (R9)
```yaml
hero:
  src: "/images/stories/102-ronaldo-r9-old-trafford-ovation-second-career.jpg"
  alt: "Watercolour painting of Ronaldo in Real Madrid's white kit, standing side-on with a hand on his hip in front of a blurred crowd"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Ronaldo_em_campo.jpg"
  credit: "Painting after a photo by Martin Belam, CC BY-SA 2.0, via Wikimedia Commons. Image generated with AI."
```
Photo: 21 Dec 2005, Real Madrid. Merely acceptable (see report).

## 103 Beckham v Henry
```yaml
hero:
  src: "/images/stories/103-beckham-v-henry-6-january.jpg"
  alt: "Watercolour painting split in two: David Beckham in AC Milan's red and black stripes in a goal hug, and Thierry Henry applauding in Arsenal's red and white shirt with 12 on his shorts"
  creditUrl: "https://commons.wikimedia.org/wiki/File:Thierry_Henry_applauding_2012.jpg"
  credit: "Painting after photos by Tsutomu Takasu (CC BY 2.0) and wonker (CC BY 2.0), via Wikimedia Commons. Image generated with AI."
```
Second photo: https://commons.wikimedia.org/wiki/File:David_Beckham_of_AC_Milan,_April_19,_2009.jpg (Milan v Torino, 19 Apr 2009, his first Milan loan; no free photo of the Jan 2010 loan shows his face). Henry photo is the loan return itself, 9 Jan 2012. Redone 26 Dec: reframed so Beckham's 32 is whole; his photo is from the first loan (2008-09 shirt), and the parts in view match the 2009-10 kit.
