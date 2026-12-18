# Four: built from a measured dossier, and the honest scorecard (UNITS, round 8)

## How it is made

- Source: the device dossier `/mnt/project-files/gear-builder/device-dossiers/rane-four/` (`dossier.json`, schema in
  `SCHEMA.md` beside it): 153 top controls, 14 front parts, 20 rear parts, body modules, seams, feet, colours. The
  dossier is read as data. Its `raw/` photos, manuals and logos are never copied; the two brand marks on the plate
  and the model badge are left off.
- The file `rane-four.json` is WRITTEN BY `tools/library/flagships/gen-from-dossier.cjs`. Edit the generator or the
  dossier, not the JSON. How the generator groups controls: FORMAT.md, "From a measured dossier".
- Commands (dev server on :5190):

  ```
  node tools/library/flagships/gen-from-dossier.cjs /mnt/project-files/gear-builder/device-dossiers/rane-four
  node tools/library/check-flagship.mjs rane-four
  node tools/library/convert.mjs
  node tools/compare/compare.cjs rane-four /mnt/project-files/gear-builder/device-dossiers/rane-four/raw/photos-retailer/djkit-top-1.jpg --top-body 265,167,2734,1353
  ```

  The last one writes `session/ref-photos/rane-four/compare-top.png` (git-ignored: it holds the maker's render).
  `--top-body` is the top face in that render: 2469 px wide for 783.3 mm (3.152 px per mm), 1186 px deep for 376.3 mm.
- Result of the run: 153 + 14 controls -> 80 parts (69 on top, 11 on the front wall), 12 panels. Every block was
  tuned against the engine until its second control sat on the measured spot: largest leftover error 0 mm
  (positions are then rounded to half a mm). Checker: PASS, 0 errors, 0 warnings, 2 suggestions.
- Body: faceplate 783.3 x 376.3 mm (the measured top face; the published 402.3 mm depth counts the corner bumpers
  and the rear sockets), shell 54.5 mm, feet 30 mm (real 33: the engine's limit), decks the same way round.

## What the grouping did

| dossier | parts |
|---|---|
| 16 pads, 8 mode keys, 2 display windows | 2 `pads` (2 x 4, 27.6 x 20.4 mm pads, mode row, display strip) |
| sync, cue, play per deck | 2 `transport` `square-stack`, `keyLight: 'edge'` |
| 16 channel knobs (level, high, mid, low x 4) | 1 `knob-bank` `role: 'eq'`, 17.2 mm caps, grey level row, white EQ rows |
| 4 lit-ring effect knobs | 1 `encoder-bank` with a ring in the sampled blue |
| 4 mic knobs | 1 `knob-bank` 4 x 1 |
| 4 channel faders and their cue keys | 1 `fader-bank` `role: 'channel-faders'`, keys above |
| 2 effect paddles | 1 `fx-paddles` `look: 'flat'` |
| 51 other keys | 19 `button-grid` blocks (rows, columns, a 2 x 2) with per-key colours and both printed words, 15 `single-button` |
| 5 meters, 5 encoders, 6 switches and selectors, joystick, effect display, 4 single knobs | one part each |
| 14 front parts | 6 `single-knob` and 5 `single-switch` with `face: 'front'`; the two headphone sockets go to `system` |

Left out by the limits: one front toggle (mic 2 on/off; the 81st part) and one of nine raised insets (the 13th panel).

## Scorecard (round 8; picture: session/ref-photos/rane-four/compare-top.png, real left, ours right; looked at again by the UNITS replacement)

Judged by eye. MATCH = you would not notice at this size; CLOSE = right thing in the right place, a visible
difference; OFF = wrong or missing. Only a top view was compared (the dossier has no straight side view, and its
front render was not shot against ours this round).

| trait | score | what is different | needs, from whom |
|---|---|---|---|
| silhouette, top | CLOSE | outline, proportions, three modules with seams, rear sockets peeking over the back edge; no corner bumpers, no ribbed cheeks | CORE / THREE: end-cap width, ribs and a front bumper |
| panels | CLOSE | fader plate and the lighter insets are there; the plate still reads bluer and lighter than the real satin plate (colour already toned 60 % toward the faceplate), six plate screws missing | THREE: panel shading closer to the main plate; screws |
| jog wheels | CLOSE | place and size to the mm, black grooved top, round centre display at the right size; real has a sloped side with four rows of dots and a gloss hub, ours a straight wall and our own screen picture | THREE: draw `sideHeight` slope and raised (unlit) dots |
| deck top row and right column | CLOSE | every key and encoder on its spot with its colour (blue slip, red censor, teal layer keys); small encoders drawn at 10 mm, key legends smaller than the print | nothing blocking |
| shift + sync / cue / play | MATCH (was CLOSE) | sizes and places right; edge-lit keys now drawn: dark faces with a lit outline, green round play | nothing |
| pads, mode keys, display strip | CLOSE | 4:3 pads on the measured grid, mode keys with the right words; rainbow colours instead of the render's stems colours; strip shows one word, the real one four small windows | PARTS / THREE: four strip windows; per-pad colour list |
| key clusters right of the pads | CLOSE | all in place inside their lighter insets; orange loop key and blue stem keys right; printed frames round the stem keys missing | PARTS: printed frame around a block |
| mixer knob grid and meters | CLOSE | 17.2 mm caps with tick rings on the measured grid, meters between the columns in red / amber / green; the real caps are dark with a white top and a grey skirt, ours read as all-white discs, and our meters are brighter | PARTS: skirted cap |
| mixer: mic column, selectors, main column | CLOSE | in place; the real toggles and pointer selectors are simplified | nothing blocking |
| effect section | CLOSE | lit-ring knobs, key rows, display, joystick, flat paddles in grey wells in place; real wells are gloss black with status lights above and below, the lit rings are thinner on the real unit | THREE: well colour |
| channel faders, cue keys, crossfader | CLOSE | in place on the plate; real caps are wider (22.5 mm) and the cue keys are orange (ours white) | PARTS: fader-bank key colour and cap width |
| front-wall controls | CLOSE (not compared) | 11 of 14 parts placed from the measured x and z; one toggle left out by the 80-part limit; no inset plates | 80-part limit (CORE) |
| colours | CLOSE | body near black, whites, blues, teal, red and green keys from the sampled values | nothing blocking |
| legends | CLOSE | first and second printed words are in the data for every key that has them; section titles, icons and the tick scale numbers are missing | PARTS: section titles, icons |
| rear panel | OFF (not compared) | sockets come from `system` in their standard places, not at the measured x; power button, stereo/mono and line/phono switches missing | CORE / PARTS: rear wall parts and socket positions |

## What the dossier has that our engine cannot say yet

1. **Foot size and position**: 70 mm feet at four measured centres (the engine has a style and a height, 30 mm at most; real 33).
2. **End caps as parts of the silhouette**: 20 mm wide ribbed cheeks whose front corners are bumpers 16 mm proud of the front wall (`endCaps: 'rails'` is a thin plain rail).
3. **Rear wall parts**: a power button, a stereo/mono slide switch, two line/phono switches, a ground post, and the measured position of every socket (rear parts today: media slots only; sockets come from `system`).
4. **Printed frames and icons**: 13 prints (the blue box round the stem keys, stem icons, the channel effect frame).
5. **Section titles and scale numbers** printed on the plate; legends beside a control (`side_label`, the BPM words either side of the joystick).
6. **Jog profile**: a cone from 216 mm at the panel to a 183 mm flat top, rows of raised dots on the slope, a fixed gloss hub 75.6 mm with a 50 mm window (we say diameter, height, one display share).
7. **Fader caps**: cap width, depth and height per fader (22.5 x 9.5 x 14 mm); cue key colour in a fader bank.
8. **Meter make-up**: 8 LEDs with a colour per LED (drawn as 10 segments over the same length; `ledColor` is one of four themes).
9. **Paddle wells**: a 32 x 33 mm well 2 mm deep around each paddle, with status lights above and below.
10. **Control heights**: every control's height above the plate (17 mm knobs, 2.5 mm keys); the catalog decides heights by part.
11. **More than 80 parts or 12 panels** in one build: this unit needs 81 and 13.
12. **Plate details**: six countersunk screws on the removable plate, screw bosses along the front wall, the underside.
13. **Front fascia in three inset panels**, and the headphone sockets at their measured x on the front wall.
