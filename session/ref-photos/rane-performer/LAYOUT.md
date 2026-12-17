# Performer: layout measured off real-top.png (PERFORMER, round 7)

How it was measured: `node tools/compare/grid.cjs real-top.png grid --body 115,94,1112,572 --mm 783.3,402.3 --cols 4 --rows 2 --zoom 5`
writes `grid/grid-full.png` and eight zoomed tiles with a 5 mm grid. Scale 0.7857 mm per pixel, taken from the
published width (783.3 mm = 997 px). Reading error about 2 mm (the photo is 1.27 px per mm).

**Body size, read this first.** The platters are round in the photo, so the scale is the same in both directions,
and the faceplate then measures **783 x 376 mm**, not 783 x 402. The published 402.3 mm depth includes what sticks
out: the rear sockets (about 9 mm), the mixer's front nose (7 mm) and the front knobs (about 12 mm).
(376 + 9 + 7 + 12 = 404.) The flagship file therefore uses a faceplate of **783 x 376 mm**. All numbers below are
in mm, origin = the faceplate's back-left corner, x to the right, y toward the DJ.

**The two decks are NOT mirrored.** Deck 2 is deck 1 shifted right by **507.5 mm** (checked on the pads, the
platter rim, START/STOP and the beat jump keys: 507 to 508 everywhere). Pitch fader on the right of both platters,
SYNC / CUE / START-STOP column on the left of both pad grids.

## Requests after trying the catalog as it stands at 22:43 UTC (PERFORMER; the 80-part limit is the pressure)

The unit needs about 95 parts when every loose key is its own part; the limit is 80. These params would let one
part stand for a real block at the measured pitch (all optional, defaults = today):

1. CORE-PARTS `knob-bank` / `encoder-bank`: a separate row pitch (`rowGap` mm, like `pads.rowGap`). The 4 x 4 grid is
   36.2 mm across and 26 mm down; today one `gap` drives both, so it takes four 1 x 4 banks (4 parts instead of 1).
   Also a per-row cap colour for `role: 'eq'` (row 1 grey #8a8a90, rows 2 to 4 white #f2f2f2).
2. CORE-PARTS `pads`: `modeRowGap` (mm between the mode keys and the first pad row; real 27 mm, the display strip
   sits in between) and `modeRowHeight` (real 10 mm; today 8). Then the four mode keys are part of `pads` (saves 6 parts).
   Optional `displayStrip: true`: a black 131 x 15 lens with four small text windows between the keys and the pads.
3. CORE-PARTS `pads.padShape: 'wide'` is 3:2 (29 x 19 for a 19 mm pad). The real pad is 4:3 (28 x 21). A `padDepthMm`
   or a second shape `'wide-4-3'` fixes it.
4. CORE-PARTS `transport` `square-stack`: centre pitches today (roomy) SYNC to CUE 21, CUE to START/STOP 31.5; real
   23.7 and 38.3 (a `stackGap` mm param, real gaps 10.5 between the two keys and 14.5 above the big key).
5. CORE-PARTS `fader-bank` `buttons: 'above'`: key centre is 40.5 mm above the fader centre; real 49.3 (cue keys
   12 x 6.3). A `buttonGap` param, or accept 9 mm low.
6. CORE-PARTS `button-grid`: `color` per key is not needed if `single-button` stays cheap, but a `keyW` / `keyH`
   pair (12.5 x 6.5 keys; 28 x 10 mode keys; 31 x 9.5 stem keys) would replace `shape: 'wide'` guesses.
7. LIBRARY3 `flagship.ts`: `toHandLaid` / `handLaidModules` drop `face`; a flagship part needs `"face": "front"`
   passed through to `PlacedModule.face` (and `validateFlagship` should accept it), and data.json must keep
   `body.sections`, `endCaps`, `feet`, `feetHeight`.
8. LIBRARY3 `flagship.ts` `layoutProblems` (22:53): the checker still fails a file when two part RECTANGLES overlap.
   The engine's own `fit.overlap` now tests real control footprints (`controlsCollide` in core/rules/fit.ts), and
   this unit has tucked controls that no rectangle test can pass (the stop-time knob and the shift key sit inside the
   platter's bounding square, as on the real unit). Please use `controlsCollide(a, b)` for the pair test (same face
   only), otherwise the converter ignores this file. With that change the file passes: engine errors 0, outside 0.
9. CORE-PARTS `button-grid`: `style: 'backlit'` (as `single-button` has), so key rows glow white / blue / green.
10. THREE-SHAPE: the record surface of a motorized `jog` renders mid grey under the studio light even with
   `platterColor: '#0c0c0e'`; the real disc is deep black with only a faint sheen. Pads with `led: 'rainbow'` and
   `material: 'translucent'` come out pastel; the real ones are saturated (#ff5c8a, #f5b26b, #6f8fe8, #e6cf55 /
   #19d97a, #c59af0, #39c7e8, #b59cf0).
11. CORE-PARTS `single-button` (22:57, the biggest visual gap left): a `style: 'backlit'` key comes out DARK because
   the layout sets `lit: f.value === 'play'` (false), and the 3D key only glows when `lit !== false`
   (three/Prims.tsx `Button`). SYNC and CUE of the square stack glow correctly. Fix: in catalog/mixer/singles.ts
   leave `lit` out (or set it true) when `style === 'backlit'`. About 40 white, blue and green keys of this unit wait
   on that one line.

## (a) Sections

| section | x | y | w | h | height | notes |
|---|---|---|---|---|---|---|
| left deck panel | 0 | 0 | 278.5 | 376 | main plate | seam (a 1 mm dark groove) at x = 278.5 |
| mixer upper panel | 278.5 | 0 | 226.5 | 232 | main plate | seam at x = 505; a horizontal seam at y = 232 |
| mixer lower fader panel | 278.5 | 232 | 226.5 | 144 | **recessed about 2 mm** (`drop: 2`) | slightly lighter, more textured black (#262629); six countersunk screws at (287, 241) (392, 241) (497, 241) (287, 366) (497, 366); its front edge runs 7 mm past the decks' front edge (to y = 383) with 12 mm chamfers at x = 300 and x = 485 (the "nose") |
| right deck panel | 505 | 0 | 278.3 | 376 | main plate | |
| end rails | 0 and 779 | 0 | 4 (seen from above) | 376 | flush with the top | black, about 16 mm thick seen from the front, taller than the shell (they reach 10 mm below the body's bottom edge and 6 mm in front of the front wall) |

**Front lip** (photo-a; the front wall is about 49 mm high under a 6 mm chamfer; x from the body's left edge):
- left deck: an inset plate x 30 to 149, with a 3.5 mm socket at x = 41 and three 12 mm knobs at x = 70, 99, 129, all at mid height (about 24 mm down). Mic 2 on the real unit (level, tone, echo).
- mixer: a 14 mm knob at x = 389.5 near the top (about 12 mm down; crossfader tension) above a second 12 mm knob at x = 389.5 (36 mm down; contour), and four small toggle switches at x = 300, 347, 432, 477 (42 mm down; crossfader assign per channel). A shallow slot (x 290 to 492) runs under the nose.
- right deck: an inset plate x 614 to 747 with two 12 mm knobs at x = 630 and 661 (headphone mix and level), a toggle at x = 688 (split cue), a 6.35 mm socket at x = 719 and a 3.5 mm socket at x = 732.
- a white printed logo left of centre on each deck front (not reproduced: brand).

**Rear wall** (photo-b, as seen from behind, left to right; ours is derived from `system`): power switch, mains inlet,
fan grille, two USB-B, then on the mixer section two XLR (main), an RCA pair, two 6.35 mm booth sockets, two RCA
pairs with a ground post, three small slide switches, two combo mic sockets. Rear wall height 67 mm.

## (b) Every control block on the top (deck 1; deck 2 = same at x + 507.5)

Sizes are the visible control; "pitch" is centre to centre.

| # | block | count | rows x cols | x | y | w | h | control size, pitch | colour and light | legend |
|---|---|---|---|---|---|---|---|---|---|---|
| D1 | beat jump keys | 2 | 1 x 2 | 22.8 | 13.8 | 36 | 12 | square keys 12 x 12, pitch 23.7 | white backlit | "< BEAT JUMP >" above, orange shift text below |
| D2 | small knob | 1 | | 70 | 11 | 14 | 14 | 14 mm knob, centre (77, 18) | black | two-line white text above |
| D3 | brand logo | | | 102 | 6 | 42 | 15 | | white print | not reproduced |
| D4 | slip and censor keys | 2 | 1 x 2 | 162.7 | 14 | 36.5 | 12 | square 12 x 12, pitch 24 | left **blue**, right pale pink-white | white above, orange below |
| D5 | back key | 1 | | 215.8 | 19 | 13 | 6.5 | wide low key 13 x 6.5 | white | "BACK" above, orange below |
| D6 | scroll / load encoder | 1 | | 240.5 | 8 | 17 | 17 | 17 mm knurled knob, centre (249, 16.5) | black | two lines below |
| D7 | stop time knob | 1 | | 15.5 | 46.5 | 12 | 12 | 12 mm knob, centre (21.5, 52.5) | black, grey top | "STOP TIME" below |
| D8 | **platter** | 1 | | 14 | 37.5 | 216 | 216 | see (c); centre (122, 145.5) | | index mark at 12 o'clock on the plate (x 122, y 27 to 31, white) |
| D9 | deck key column | 4 | 4 x 1 | 240 | 41 | 17 | 86 | top: 17 x 17 key at y 41; then two 13 x 13 keys at y 67 and y 90.5; then a 12 x 6.5 key at y 120 | top **bright blue** (#1f8fff, with a paler inner label window); the two square keys **green** (#3fe08a); the low key pale blue | small blue line art links the three upper keys to two round blue icons at x = 265 (y 73 and y 97); white text between and above the keys; orange under the low key |
| D10 | pitch fader | 1 | | 238 | 144.5 | 21 | 111 | slot x = 248.5, y 144.5 to 255.5 (travel 100); cap 19 wide x 23 deep, silver with four ribs, shown at centre (y 200) | silver cap, black slot | tick marks both sides every 5 mm, a small LED at (263, 150), "0" marks at centre |
| D11 | shift key | 1 | | 21.7 | 242 | 12.5 | 12 | square 12.5 x 12 | white | orange "SHIFT" above |
| D12 | SYNC key | 1 | | 11 | 273.8 | 34.5 | 13.5 | 34.5 x 13.5 | black key, **blue** lit outline | "SYNC" on the key, orange "OFF" below |
| D13 | CUE key | 1 | | 11 | 297.7 | 34.5 | 13 | 34.5 x 13 | black key, **white** lit outline | "CUE" on the key, orange below |
| D14 | START-STOP key | 1 | | 11 | 325 | 35 | 35 | 35 x 35 square | black key, **green** lit outline | "START-STOP" on the key |
| D15 | pad mode keys | 4 | 1 x 4 | 57.4 | 275.4 | 126.6 | 10 | wide keys 28 x 10, pitch 32.8 | white backlit; a blue lit bar sits above the fourth | white names above (HOT CUE, ROLL, SAMPLER, 4th under the blue bar), orange second names below |
| D16 | pad display strip | 1 (4 windows) | | 55.3 | 291 | 131 | 15 | one black lens, four small displays at the pad pitch | black, white text | |
| D17 | **pads** | 8 | 2 x 4 | 57.4 | 312.6 | 126.6 | 47 | **28 wide x 21 deep** (not square), pitch 32.8 x 26, gaps 4.8 and 5 | RGB, every pad its own colour. Row 1: pink-red #ff5c8a, amber #f5b26b, blue #6f8fe8, yellow #e6cf55. Row 2: green #19d97a, violet #c59af0, cyan #39c7e8, lilac #b59cf0 | none |
| D18 | parameter keys | 2 | 1 x 2 | 192.3 | 277 | 30.7 | 6.5 | 12 x 6.5, pitch 18.8 | white | "< PARAMETER >" above |
| D19 | second pair right of it | 2 | 1 x 2 | 232.8 | 277 | 30.5 | 6.5 | 12 x 6.5, pitch 18.6 | white | bracketed white text above, orange below each |
| D20 | key adjust pair | 2 | 1 x 2 | 232.8 | 302 | 30.5 | 7 | 12 x 7 | **blue** lit | white text above, orange below each |
| D21 | loop key | 1 | | 192.3 | 321 | 30.7 | 9 | wide key 30.7 x 9 | pale pink-white | white text above, orange below |
| D22 | loop halve / double | 2 | 1 x 2 | 192.3 | 345.5 | 30.7 | 6 | 12 x 6, pitch 18.8 | pale pink-white | white above, orange below |
| D23 | stem keys (acapella, instrumental) | 2 | 2 x 1 | 232.5 | 321 | 31 | 31.5 | wide keys 31 x 9.5, pitch 23 | **blue** lit keys inside a **bright blue lit frame** (frame x 229.4, y 315.3, 37.5 x 45, with a 3 mm solid blue header bar) | names on the keys, orange below each |

Mixer, upper panel (x 278.5 to 505, y 0 to 232):

| # | block | count | rows x cols | x | y | w | h | control size, pitch | colour and light | legend |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | mic key | 1 | | 296.7 | 14.6 | 12.7 | 6.5 | 12.7 x 6.5 | **green** lit (the one green key of the mixer) | white above, orange below |
| M2 | mic column knobs | 3 | 3 x 1 | 296 | 33 | 13 | 66 | 11 mm knobs at x = 302, y = 39.5, 65.5, 92; pitch 26 | top one grey cap, lower two white caps with a pointer line | "LEVEL" under the first, "MIC 1" right of it; names under the others |
| M3 | mic echo knob | 1 | | 296 | 112 | 13 | 13 | 13 mm, centre (302.6, 118.6) | **blue** cap | name below |
| M4 | mic toggle | 1 | | 284 | 116 | 5 | 10 | small lever switch at (286.6, 121) | silver tip | text above and below |
| M5 | toggle switch | 1 | | 321 | 14 | 6 | 10 | small lever switch at (324, 19) | white tip | text above and below |
| M6 | source selectors | 2 | 1 x 2 | 348 | 11 | 87 | 14 | 14 mm rotary selectors at x = 355.3 and 428, y = 18 | black with a white pointer | orange and green words either side above, name below |
| M7 | **channel knob grid** | 16 | **4 x 4** | 327 | 29 | 130.5 | 100 | columns x = 338, 374, 410, 446.5 (pitch 36.2); rows y = 40, 66, 92.2, 118.1 (pitch 26). Cap 10 mm inside an 18 mm ring | row 1 (LEVEL): grey caps, dark ring. Rows 2 to 4 (HIGH, MID, LOW): **white caps with a white pointer line inside a white-silver ring** | row name under each knob at the left (LEVEL, HIGH, MID, LOW), a grey second word at the right |
| M8 | channel level meters | 4 | | 351 | 55 | 4 | 44 | LED column, 10 segments at 4.7 mm pitch, at x = 353, 389, 424.7, 460.3 (15 mm right of each knob column), y 55 to 98 | white LEDs (unlit grey in the photo) | channel number above each |
| M9 | master meter | 1 (2 columns) | | 475.5 | 58 | 11 | 42 | two LED columns at x = 478 and 484.3, 9 segments | white / grey | |
| M10 | right column key (top) | 1 | | 475.5 | 14.6 | 12 | 6 | 12 x 6 | white | white text above |
| M11 | main knob | 1 | | 477.5 | 33.5 | 12 | 12 | 11 mm, centre (483.4, 39.3) | grey cap | "MAIN" below |
| M12 | booth knob | 1 | | 477.5 | 106.5 | 12 | 12 | 11 mm, centre (483.4, 112.3) | grey cap | two words below |
| M13 | third level knob | 1 | | 477.5 | 131.5 | 12 | 12 | 11 mm, centre (483.4, 137.5) | grey cap | two lines below |
| M14 | right column key (low) | 1 | | 475.8 | 158.4 | 12 | 6 | 12 x 6 | white | |
| M15 | channel effect keys | 4 | 2 x 2 | 287 | 141.4 | 31.4 | 20.4 | 12.5 x 6 keys, pitch 18.8 x 14.2 | pale blue lit | a name above each (FILTER, ...) |
| M16 | **channel effect encoders** | 4 | 1 x 4 | 325 | 139 | 134 | 25 | at x = 338, 374, 410, 446.5 (the knob grid's columns), y = 151.6; 14 mm cap in a 24 mm ring | cap ringed with **two concentric blue lit rings** and an outer silver arc scale | "CHANNEL FX" top right at (400, 137.5); channel number at each knob's lower right. M15 + M16 sit inside one thin outlined box x 289 to 465, y 135 to 166 |
| M17 | effect select encoder (left) | 1 | | 296 | 176 | 13 | 13 | 13 mm, centre (302.6, 182.6) | black | name above (y 173) and below |
| M18 | effect keys | 6 | 1 x 3, twice | 316.8 and 418.5 | 174 | 50 and 49.2 | 6.7 | 12.5 x 6.5, pitch 18.8; left three at x = 316.8, 335.6, 354.5; right three at x = 418.5, 436.6, 455.4 | pale blue lit | a name above each |
| M19 | effect display | 1 | | 371.8 | 170.5 | 43 | 20 | black OLED window | black, white text | "BEATS" style caption above |
| M20 | joystick (right) | 1 | | 476 | 176.5 | 12 | 12 | 12 mm stick, centre (482.1, 182.6) | black | arrows and words left, right and below |
| M21 | effect assign keys | 2 + 2 | 2 x 1, twice | 296.7 and 475.5 | 200.3 | 12.4 | 21 | 12.4 x 6.5 keys at y = 200.3 and 214.8 | upper white-blue, lower blue; each pair inside a thin rounded outline (x 293 to 313, y 195 to 226) | channel numbers beside them (1, 3 left; 2, 4 right), a word between |
| M22 | **effect paddles** | 2 | | 329.8 and 423.7 | 193.2 | 31 | 32 | gloss black square well 31 x 32 with a horizontal silver lever 22.5 x 7 in its middle (y 206.5 to 213.5) | black well, silver lever with a blue line | word below at y 229 |
| M23 | keys between the paddles | 2 | 1 x 2 | 373 | 197 | 38 | 6.3 | 12.5 x 6.3 at x = 373 and 398.9 | left blue-white, right white | white above, orange below |
| M24 | depth encoder | 1 | | 383.3 | 210.5 | 18 | 18 | centre (392.3, 219.5), 10 mm cap in an 18 mm ring | **solid blue lit cap with a blue ring** | word below at y 230 |

Mixer, lower recessed panel (x 278.5 to 505, y 232 to 376):

| # | block | count | rows x cols | x | y | w | h | control size, pitch | colour and light | legend |
|---|---|---|---|---|---|---|---|---|---|---|
| L1 | cue keys | 4 | 1 x 4 | 316.8 | 239 | 151.3 | 6.3 | 12 x 6.3 at centres x = 322.9, 369.3, 415.6, 462.1 (pitch 46.4) | pale pink-white lit | "CUE" above, orange word below |
| L2 | **channel faders** | 4 | 1 x 4 | 310.5 | 262 | 164 | 59 | slots at x = 322.5, 369, 415, 462 (pitch 46.5), y 266 to 317 (travel 45); cap 24 wide x 12 deep, black with a white line | black caps (photo shows 1 and 4 down, 2 and 3 up) | channel number above each (y 258), tick scales both sides of each slot (11 lines, 22 mm wide in all), blue lines 1-2 and 3-4 and a blue two-word mark at the centre (x 385 to 405, y 257 to 261) |
| L3 | lit marks under the faders | 2 | | 316 and 409 | 323 | 59 | 8 | a round blue icon under each fader (x = 322, 369, 415, 462; y = 327) joined in pairs by a 22 x 6 **blue lit pill** (x 335 to 357 and 429 to 451) | blue | none |
| L4 | **crossfader** | 1 | | 365.5 | 344 | 52.2 | 22 | horizontal slot x 365.5 to 417.7 at y = 354 (travel 45); cap 5 wide x 19 deep, silver | silver cap | 6 tall tick lines each side of centre (y 344 to 366) |
| L5 | printed marks | 2 | | 307 and 446 | 360 | 36 | 9 | | left blue, right white | brand and model words: not reproduced |

## (c) Platter

- Centre (122, 145.5) on deck 1 and (629.5, 145.5) on deck 2. **Outer diameter 216 mm** (the die-cast platter under the disc).
- Rim: a **silver strobe band 16 mm wide** (radius 92 to 108) with four rows of raised dots (a classic turntable strobe edge), seen from above as a dotted silver ring; then a 2.5 mm bright bevel ring at radius 92 to 94.
- Disc: **black vinyl-look disc, 184 mm**, fine grooves, sitting on a slipmat (no label, no spindle).
- Centre: a **fixed round colour screen, 90 mm diameter** (dark grey bezel 3 mm, then the picture: a vertical orange level bar left, a white needle line, a red bar right, white numbers top and bottom). It does not turn.
- Height above the plate: about 20 mm (rear photo: platter top is 17 to 20 mm above the top edge).

## (d) Catalog part per block, and what the catalog cannot say today (acceptance list)

| block | part and params I will use | missing today (owner) |
|---|---|---|
| sections, rails, feet | `chassis.sections` (four panels above; lower mixer `drop: 2`, colour #262629), `endCaps: 'rails'`, `feet: 'round'`, `feetHeight: 22` | CORE-BODY / THREE-SHAPE: sections with seams and a recessed panel; rails; four large round feet (68 mm wide, 22 tall). The mixer's 7 mm front nose with chamfers cannot be said (a `noseDepth` per section would do it): acceptable to skip |
| D8 platter | `jog` `size: custom`, `diameter: 216`, `motorized: true`, `rim: 'strobe'`, `platterColor` black, `slipmat`, `center: 'screen-round'` (screen 90 mm), height 20 | CORE-PARTS / THREE-SHAPE: strobe rim (dotted silver band 16 mm wide), black grooved disc 184 mm, round screen 90 mm that shows a colour picture; a param for the screen diameter if not fixed |
| D17 pads | `pads` `grid: 2x4`, `led: 'rainbow'`, pad **28 x 21** | CORE-PARTS: non-square pads (a `padDepthMm` or `padShape: 'wide'`); rainbow order as listed above; `modeRow` gives D15 (four 28 x 10 white keys at the pad pitch, 27 mm above the pads) but the display strip D16 sits between: a `modeRowGap` or a `displayStrip: true` option |
| D12 to D14 transport | `transport` `style: 'square-stack'`: SYNC 34.5 x 13.5 (blue outline), CUE 34.5 x 13 (white outline), START-STOP 35 x 35 (green outline), pitch 24 then 27 | CORE-PARTS: black keys with a lit outline and the word on the key; total block 35 x 86 |
| D10 pitch | `tempo` `travel: long` (100), silver ribbed cap | cap colour silver and 19 x 23 ribbed cap; without its own buttons (the keys are D9) |
| D9, D1, D4, D5, D18 to D23, M1, M10, M14, M15, M18, M21, M23, L1 keys | `button-grid` / `single-button` with `shape: 'wide'`, colours white, blue, green | CORE-PARTS: per-key colour in a grid (D4 blue + pink-white, D9 blue + green + green + pale blue), key sizes 12 x 6.5, 12 x 12, 17 x 17, 31 x 9.5; `legend` above and a second orange legend below (shift function); a lit frame around a group (D23) |
| M7 knob grid | `knob-bank` `rows: 4`, `cols: 4`, `role: 'eq'`, pitch 36.2 x 26, cap 10, `tickRing: true`, white caps with pointer line (row 1 grey) | CORE-PARTS: separate x and y pitch; per-row cap colour; row legends |
| M16 encoders | `encoder-bank` `count: 4`, `ring: 'blue'`, pitch 36.2 | CORE-PARTS: blue double ring |
| M22 paddles | paddles part (two wells 31 x 32, 94 mm apart centre to centre) | CORE-PARTS: a paddle part (lever in a gloss well) |
| M19 display | `single-screen` 43 x 20 | none |
| M8, M9 meters | `single-meter` / `master-meter` | thin 4 mm columns, 10 segments |
| L2 faders | `fader-bank` `count: 4`, `role: 'channel-faders'`, travel 45, pitch 46.5 | CORE-PARTS: pitch 46.5; black 24 x 12 caps |
| L4 crossfader | `crossfader` travel 45, thin silver cap | cap 5 x 19 silver |
| front lip | `single-knob` and mic / headphone parts with `face: 'front'` at the x positions in (a) | CORE-BODY / CORE-PARTS: `face: 'front'`; toggle switches on the front; sockets on the front come from `system` |
| printed text | `legend` on every block; orange second legends | CORE-PARTS / THREE-SHAPE: a second legend colour (orange #e0603a) for shift functions; tick scales beside faders |

## (e) Body

- Faceplate 783 x 376 mm, corner radius 2 mm (square corners). Shell height **67 mm** (rear photo: 85 px at 0.784 mm/px).
  Published total 109.7 mm = feet 22 + shell 67 + platters and knobs 20.
- Feet: **four large round black feet, 68 mm diameter, 22 mm tall**, centres about 63 mm in from each end and 45 mm in from the front and rear walls.
- End rails: black, full depth, about 16 mm thick, top flush with the plate, 10 mm taller than the shell at the bottom and 6 mm proud of the front wall; the body's side faces between them are dark grey with four horizontal grooves.
- Front lip: the top plate meets the front wall with a 6 mm chamfer; the front wall is 49 mm high and carries the knobs and sockets listed in (a).
- Colours: shell and rails near-black #17171a; top plate matte black #212124 (fine texture); recessed fader panel #262629; printed text white #e6e6ea with orange #e0603a for shift functions; lit keys white #eef2ff, blue #5f9bff (bright frames #1f8fff), green #3fe08a, cue and loop keys pink-white #f3dde0.
