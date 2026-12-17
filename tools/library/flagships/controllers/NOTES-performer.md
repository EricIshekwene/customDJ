# Performer: how the flagship file is made, and the honest scorecard (PERFORMER, round 7)

## How it is made

- Measurements: `session/ref-photos/rane-performer/LAYOUT.md` (every block in mm, read off a gridded copy of the
  top photo; `node tools/compare/grid.cjs` makes the gridded copies in `session/ref-photos/rane-performer/grid/`).
- The file `rane-performer.json` is WRITTEN BY `tools/compare/gen-performer.cjs`. Edit the table in that script, not
  the JSON. Each part is placed by anchor: "this control's centre is at (x, y) mm on the real unit"; the script asks
  the engine where that control lies inside the part's footprint and works out the part's x, y. So when a part's
  padding or spacing changes in the catalog, re-running the script puts the controls back on the measured spots.
- One command for everything: `tools/compare/performer.sh` (generate, check, shoot both comparison pictures).
- Any unit: `node tools/compare/compare.cjs <library id> <real-top.png> [real-angle.png]` (options at the top of the
  file: `--top-body`, `--angle-corners`, `--angle-points`, `--angle-cam`, `--file`). `tools/compare/probe.cjs '<json
  parts>'` prints a part's footprint and where each control sits in it.
- Body: 783.3 x 376 mm faceplate, not 783 x 402. The platters are round in the photo, so the scale is the same both
  ways and the plate measures 376 mm deep; the published 402.3 mm includes rear sockets, the mixer's nose and the
  front knobs. Shell 67 mm, feet 22 mm (67 + 22 + 20 of platter = the published 109.7).
- Decks are the same way round (not mirrored): deck 2 = deck 1 + 507.5 mm.
- No brand words anywhere in the JSON except the id (the two logos and the model word on the real plate are left off).

## What stands in for what (TODO list, revisit when the block exists)

State at the end of round 7: 73 parts, every one a catalog part with catalog parameters, nothing drawn by hand.

| real block | in the file today | wanted, from whom |
|---|---|---|
| stop-time knob at (21.5, 52.5), tucked beside the platter | moved to the back-left corner (8.5, 26): the checker and `finalize.ts` test RECTANGLES, and the platter's rectangle covers that spot | LIBRARY3: `layoutProblems` (flagship.ts) and finalize.ts:95 should use the engine's `controlsCollide`. Then run `gen-performer.cjs --true` |
| shift key at (28, 248), in the platter's front-left corner | 16.5 mm lower, at (28, 264.5), same reason | same; `--true` puts it back |
| two lit blue pills under the fader pairs (346 / 440, 327) | LEFT OUT, they lie inside the fader bank's rectangle | same; `--true` adds them |
| four channel level meters between the knob columns | four `single-meter`, 1.5 mm right of the measured spots; the knob grid is four 4 x 1 `knob-bank` columns so the rectangles clear. LEDs show green, the real ones are white | CORE-PARTS: a `color` on `single-meter`; with footprint overlap tests the grid can be one bank again |
| front lip: three mic knobs + socket (left), two headphone knobs + switch + two sockets (right), tension and contour knobs + four assign switches (centre) | LEFT OUT: a flagship part cannot say `face: 'front'` (the loader drops it) | LIBRARY3: pass `face` through `validateFlagship` / `toHandLaid` / `handLaidModules`. Parts are ready: `mic` row at x 61, `headphones` row (split) at x 620, two `single-knob` at x 389.5 |
| pad display strip: four small windows naming the pad columns | `pads.displayStrip`, right place and size, but it shows the stock words "ECHO 1/2" | CORE-PARTS: a `stripText` on `pads` |
| effect paddles: a flat lever lying across a square gloss well | `fx-paddles` `size: 'large'`: an upright lever | CORE-PARTS / THREE-SHAPE: a "wide lever in a well" look |
| mixer knobs: 15 mm white caps on black skirts, 25 mm tall | `knob-bank` `role: 'eq'`, 11 mm so the rectangle clears its neighbours; white caps read small from above | goes to 15 mm once overlaps are tested on real footprints |
| SYNC dark with a blue edge, CUE dark with a white edge, START-STOP dark with a green edge | `transport` `square-stack`: right places and sizes, keys filled with light instead of edged | CORE-PARTS: an "edge-lit" key look |
| the mixer's 7 mm nose past the front edge | LEFT OUT | CORE-BODY: a section that may run past the front edge |
| ribbed side cheeks, 68 mm wide feet, recessed front panels | `endCaps: 'rails'` (thin), round feet, flat front wall | CORE-BODY / THREE-SHAPE |
| second (shift) legends in orange, tick scales round the tempo fader, lit frame around the two stem keys | LEFT OUT | CORE-PARTS / THREE-SHAPE: second legend colour, group frame |
| the two logos and the model word | LEFT OUT on purpose (no brand marks on our model) | nothing |

## Scorecard (23:17 UTC, round 7 end; pictures: session/ref-photos/rane-performer/compare-top.png, compare-angle.png)

Judged by eye on the two pictures, real unit left, ours right. MATCH = you would not notice at this size; CLOSE =
right thing in the right place, a visible difference; OFF = wrong or missing.

| trait | score | what is different | needs, from whom |
|---|---|---|---|
| silhouette, top | CLOSE | outline, proportion and the three sections with their seams are right; no mixer nose, no rear socket bumps, feet do not show | CORE-BODY: nose section, wide feet |
| silhouette, angle | CLOSE | right slab, right height, recessed fader panel reads; front wall is bare (real: knobs, sockets, recessed panels), cheeks are thin rails instead of ribbed blocks | LIBRARY3 `face`; CORE-BODY cheeks |
| platters | MATCH | place and size to the mm, black record, silver strobe rim, round screen; the screen artwork differs | nothing |
| deck top row (keys, encoders) | CLOSE | all in place except the stop-time knob, 13 mm left and 26 mm back of its real spot | LIBRARY3 footprint overlap test |
| deck right column (deck key, two green keys, tempo fader) | MATCH | | |
| shift + SYNC / CUE / START-STOP | CLOSE | stack in place; shift 16.5 mm low; keys filled with light instead of edge-lit | LIBRARY3; CORE-PARTS edge-lit key |
| pads, mode keys, display strip | CLOSE | place, size, 4:3 shape and rainbow right; the colour order differs from the photo; strip says "ECHO 1/2" | CORE-PARTS strip text (and a per-pad colour list) |
| key clusters right of the pads | CLOSE | places within 1 mm; real has pink and orange keys we show white or blue in two spots | mine, next pass |
| mixer: mic column, 4 x 4 knob grid, selectors, master column | CLOSE | every knob on its spot; knobs 11 mm instead of 15, so the grid looks thinner | LIBRARY3 footprint overlap test |
| mixer: channel meters | CLOSE | in place (1.5 mm right), green LEDs where the real ones are white | CORE-PARTS: meter colour |
| mixer: filter row, effect keys, display, joystick | CLOSE | in place, blue rings right; display text and key colours simplified | nothing blocking |
| mixer: effect paddles | OFF | upright levers; real are flat levers lying in gloss wells | CORE-PARTS / THREE-SHAPE |
| channel faders, cue keys, crossfader | CLOSE | in place inside the recessed panel; blue pills missing; real caps are chunkier | LIBRARY3 (pills); THREE-SHAPE cap |
| front-lip controls | OFF | all missing | LIBRARY3 `face` pass-through |
| colours | CLOSE | body near-black like the real one (darkened at 23:13), whites, blues and greens right; the real unit has more pink / orange accents and edge-lit keys | CORE-PARTS edge-lit key; mine: accent keys |
| legends | OFF | main key words are there (SYNC, CUE, HOT CUE, ROLL ...); no orange second legends, no tick scales, no section titles | CORE-PARTS / THREE-SHAPE |

Checker at 23:16 UTC: `node tools/library/check-flagship.mjs rane-performer` gives RESULT: PASS (73 parts, overlaps none,
outside none, engine 0 errors, 0 warnings, 4 suggestions). The pictures were shot through the library entry
(`lib.buildFromLibrary('rane-performer')`, 73 parts, 783.3 x 376 x 67 mm) after `node tools/library/convert.mjs`.
`system.software` still names the DJ software the unit works with (a format field, never printed on the model).
