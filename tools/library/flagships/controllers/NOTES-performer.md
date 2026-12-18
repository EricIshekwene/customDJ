# Performer: how the flagship file is made, and the honest scorecard (round 7 PERFORMER, round 8 UNITS)

## How it is made

- Measurements: `session/ref-photos/rane-performer/LAYOUT.md` (every block in mm, read off a gridded copy of the
  top photo; `node tools/compare/grid.cjs` makes the gridded copies in `session/ref-photos/rane-performer/grid/`).
- The file `rane-performer.json` is WRITTEN BY `tools/compare/gen-performer.cjs`. Edit the table in that script, not
  the JSON. Each part is placed by anchor: "this control's centre is at (x, y) mm on the real unit"; the script asks
  the engine where that control lies inside the part's footprint and works out the part's x, y. So when a part's
  padding or spacing changes in the catalog, re-running the script puts the controls back on the measured spots.
- One command for everything: `tools/compare/performer.sh` (generate, check, shoot both comparison pictures;
  `performer.sh library` shoots the unit as the library entry builds it, after `node tools/library/convert.mjs`).
- Any unit: `node tools/compare/compare.cjs <library id> <real-top.png> [real-angle.png]` (options at the top of the
  file: `--top-body`, `--angle-corners`, `--angle-points`, `--angle-cam`, `--file`). `tools/compare/probe.cjs '<json
  parts>'` prints a part's footprint and where each control sits in it.
- Body: 783.3 x 376 mm faceplate, not 783 x 402. The platters are round in the photo, so the scale is the same both
  ways and the plate measures 376 mm deep; the published 402.3 mm includes rear sockets, the mixer's nose and the
  front knobs. Shell 67 mm, feet 22 mm (67 + 22 + 20 of platter = the published 109.7).
- Decks are the same way round (not mirrored): deck 2 = deck 1 + 507.5 mm.
- No brand words anywhere in the JSON except the id (the two logos and the model word on the real plate are left off).

## What changed in round 8

- The checker and the library now test real control footprints (the engine's `controlsCollide`), so the stop-time
  knob (21.5, 52.5), the shift key (28, 248) and the two lit blue pills (346 / 440, 327) sit on their MEASURED spots
  inside the platter's and the fader bank's rectangles; the four channel meters are back on their measured x.
  `gen-performer.cjs` writes these by default (`--moved` gives the old rectangle-safe places).
- Mixer knob caps are the real 15 mm, in ONE 4 x 4 `knob-bank` again (`role: 'eq'`), meters between its columns.
- Front lip: 12 parts with `face: 'front'` at the x positions of LAYOUT.md: three mic knobs, tension and contour
  knobs, four crossfader-assign toggles, headphone mix and level knobs, the split-cue toggle. Sockets come from `system`.
- New catalog settings used: meters `ledColor: 'white'`, paddles `look: 'flat'`, transport `keyLight: 'edge'`, pads
  `stripText`, second legends in orange (`legendText2`, `legend2`, `legend2Color`) on the beat-jump, slip / censor,
  back and loop keys, `scaleNumbers` on the channel faders; the tempo fader prints its tick scale by default.
- A build holds 80 parts: with the 12 front parts the unit needed 87, so the two green keys are one 2 x 1 grid, the
  two paddles one part, booth and sampler level one 2 x 1 knob bank (the engine no longer sees a booth knob: one
  suggestion, `system.booth-control`).
- `system.software` holds the builder's own chips only (no partner name in the file).

## What still stands in for what (TODO, revisit when the block exists)

| real block | in the file today | wanted, from whom |
|---|---|---|
| the mixer's 7 mm nose past the front edge, with chamfered corners | LEFT OUT: a panel cannot run past the faceplate | CORE: a `nose` on a section (BODY.md has `bevel` and rear legs this round, no nose) |
| ribbed end cheeks 16 mm thick, 6 mm proud of the front wall | `endCaps: 'rails'`: thin plain rails | CORE / THREE: rail width, ribs, front bumper |
| four feet 68 mm wide, 22 mm tall, 63 mm in from the ends | `feet: 'round'`, `feetHeight: 22`: right height, engine's own width and place | CORE / THREE: foot diameter and inset |
| front wall: two inset plates, a slot under the nose, 6 mm chamfer at the top | flat wall (`bevel` exists since round 8 but is not set: untested with wall parts) | UNITS next pass: try `bevel: 6` |
| edge-lit SYNC / CUE / START-STOP | `keyLight: 'edge'` in the data; the picture still shows filled keys | THREE: draw `edgeLit` |
| pad display strip: four small windows, one per pad column | `stripText` set; the picture shows one line of text | PARTS / THREE: split the strip per column |
| effect paddles in square gloss wells | `look: 'flat'`: flat levers in grey wells | THREE: gloss black well |
| mixer knobs: white caps on black skirts, 25 mm tall | 15 mm caps, right from above; no skirt | PARTS: a skirted cap |
| chunky fader caps, lit frame round the two stem keys, section titles | LEFT OUT | PARTS / THREE |
| the two logos and the model word | LEFT OUT on purpose (no brand marks on our model) | nothing |

## Scorecard (round 8 end, re-shot by the UNITS replacement through the library entry after `convert.mjs`; pictures: session/ref-photos/rane-performer/compare-top.png, compare-angle.png)

Judged by eye on the two pictures, real unit left, ours right, shot through the library entry
(`lib.buildFromLibrary('rane-performer')`, 80 parts, 783.3 x 376 x 67 mm). MATCH = you would not notice at this
size; CLOSE = right thing in the right place, a visible difference; OFF = wrong or missing. Round 7 score in brackets
where it changed.

| trait | score | what is different | needs, from whom |
|---|---|---|---|
| silhouette, top | CLOSE | outline, proportion, three sections with seams, recessed fader panel; no mixer nose, feet do not show | CORE: nose, foot width |
| silhouette, angle | CLOSE | right slab and height, front wall now carries its knobs and toggles; cheeks are thin rails instead of ribbed blocks, the body seems to float on a dark tray where the real one stands on four wide feet | CORE / THREE: cheeks, feet |
| platters | MATCH | place and size to the mm, black record, silver strobe rim, round screen; the screen artwork differs | nothing |
| deck top row (keys, encoders, stop-time knob) | MATCH (was CLOSE) | stop-time knob on its measured spot beside the platter | nothing |
| deck right column (deck key, two green keys, tempo fader) | MATCH | | |
| shift + SYNC / CUE / START-STOP | CLOSE | shift on its measured spot; SYNC and CUE now drawn edge-lit (dark face, lit outline) as on the real unit; START-STOP's outline is grey where the real one is green | UNITS: outline colour on the play key |
| pads, mode keys, display strip | CLOSE | place, size, 4:3 shape and rainbow right; colour order differs from the photo; strip shows one line | PARTS / THREE |
| key clusters right of the pads | CLOSE | places within 1 mm; pink and orange keys of the real unit are white or blue in two spots | UNITS: accent keys |
| mixer: mic column, 4 x 4 knob grid, selectors, master column | CLOSE | every knob on its spot at 15 mm; real caps have black skirts and look heavier | PARTS: skirted cap |
| mixer: channel meters | CLOSE | on the measured spots and now drawn white; ours are solid bars where the real ones are dotted columns | THREE: dotted segments |
| mixer: filter row, effect keys, display, joystick | CLOSE | in place, blue rings right; display text and key colours simplified | nothing blocking |
| mixer: effect paddles | CLOSE (was OFF) | flat silver levers in square wells, right places and sizes; the wells are grey where the real ones are gloss black | THREE: well colour |
| channel faders, cue keys, pills, crossfader | CLOSE | blue pills in; caps are slimmer than the real ones, cue keys are dark with an icon where the real ones glow pink | PARTS: cap width, cue key colour in a fader bank |
| front-lip controls | CLOSE (was OFF) | 12 knobs and toggles at the measured x; no inset plates, sockets in the engine's own places, no chamfer | CORE: bevel with wall parts; socket positions |
| colours | CLOSE | near-black body, whites, blues, greens right; fewer pink / orange accents than the real unit | UNITS: accent keys |
| legends | CLOSE (was OFF) | key words, orange second words on six key groups, tick scales on tempo and channel faders; no section titles, small print hard to read at this size | PARTS: section titles |
| nose, ribbed rails, wide feet | OFF | none of the three can be said yet | CORE / THREE |

R7-5: the unit loads with 0 errors and 0 warnings; the headphone cue is met by the front-lip mix and level knobs
(app/src/core/library/round8.test.ts). The 4 suggestions are the booth knob, shared space, weight and tight spacing.
In the re-shot top view the deck 1 centre screen was caught blank while its live BPM picture redrew (deck 2 shows
126.0): a capture-timing quirk of the live screen (THREE), not the data.

Checker: `node tools/library/check-flagship.mjs rane-performer` gives RESULT: PASS (80 parts, 19 tucked pairs, overlaps
none, outside none, engine 0 errors, 0 warnings, 5 suggestions).
