# Flagship controllers and all-in-ones: build notes

One file per unit, named by its library id. Each one is laid out by hand from
our own catalog parts. Check one with:

    node tools/library/check-flagship.mjs <id>

The top views are written to `tools/library/flagships/out/<id>.svg` and `.png`.

## How these were made

- Body width and depth are the published size. Shell height is the published
  overall height minus the controls on top and the feet, so it is an estimate.
- Where a picture with a size grid exists in `session/refs3d/` (DDJ-400,
  DDJ-SB3, DDJ-SZ, XDJ-XZ), block positions were measured from it by eye and
  typed in as numbers. Nothing was imported, copied or traced.
- Every other unit is placed from the library record (`controllers.json`): its
  layout text, control positions and control sizes. Those positions are
  rough, so treat these units as "right blocks in the right places", not as
  measured drawings.
- All parts use `spacing` tight or compact, because real gear is packed closer
  than our standard spacing.
- Colours are close guesses from the record text, not sampled from pictures.
- The `software` list in each file names the DJ programs the unit works with.
  These are product names. They are the only brand words inside the files
  apart from the id. Blank them if the rule should be read more strictly.

## Limits of the catalog that came up again and again

1. Every part footprint is a rectangle. Real units tuck small keys into the
   corners around a round jog wheel. Ours cannot, so those keys moved to a
   row above or below the jog, and the jog often sits a little off its real
   place.
2. A channel strip is one fixed stack. It cannot hold pads, a paddle or a
   screen between its knobs and its fader, and knobs cannot be concentric.
   Scratch layouts were built from single knobs plus fader-only strips.
3. There are no front-wall or side-wall controls. Crossfader curve, reverse,
   tension, headphone level and mix, and second mic knobs on the front of the
   real units are either left out or moved to the top.
4. There is no thin text strip screen (the smallest screen is 1.5 in), no
   joystick, no built-in speaker grille, and no media slot part for the top
   panel.
5. A raised screen hood in the middle of the back edge can only be shown as a
   tilted screen. The body cannot step up in one area only.

Smaller ones: the transport part always has a cue key and one key shape; the
stems part always has four keys; pads are always square; jog centre options
are none, lcd, led marker or logo (no full picture ring); the drum machine on
the DJ-808 is only drawn, it does nothing in the engine.

## Per unit

Checker result is the last run of `check-flagship.mjs`. "PASS" means format
ok, no overlaps, nothing outside the body, zero engine errors. All units below
also had zero engine warnings.

### rane-performer (PASS, 46 parts)
- Matches: 783.3 x 402.3 body, two same-way decks with 7 in motorized jogs
  with a centre display, four-channel mixer, two paddle effect units, pad
  grid 2x4 under each jog, long tempo fader on the outer right of each deck.
- Approximate: shell 68 mm; positions from the record, not a picture.
- Could not express: the thin display strip over the pads (a touch strip
  stands in), front-wall fader controls, the stems keys as a row of their own
  shape.

### rane-four (PASS, 44 parts)
- Matches: same body as the Performer, 8.5 in static jogs, four channels,
  paddle effects, stems keys.
- Approximate: shell 72 mm; jog area keys moved to rows.
- Could not express: pad display strip (touch strip stands in), front-wall
  controls.

### rane-one-mkii and rane-one (PASS, 29 parts each)
- Matches: 674 x 345 body, two 7 in motorized platters, two-channel scratch
  mixer in the middle with paddle effects and a small screen, 2x4 pads at the
  front under each platter, transport at the front left.
- Approximate: shell 78 mm. The MKII is white only because the library record
  says so; check before showing it. The first One is black. Both share one
  layout.
- Could not express: front-wall crossfader contour and reverse controls,
  the real turntable style start/stop key shape.

### pioneer-dj-ddj-400 (PASS, 23 parts)
- Matches: 482 x 272.4 body, measured from the grid picture: jog size and
  place, tempo on the outer right, 2x4 pads, two-channel mixer, beat effect
  column on the right of the mixer.
- Approximate: shell 37 mm; pad size rounded to our sizes.
- Could not express: nothing important.

### pioneer-dj-ddj-flx4 (PASS, 25 parts)
- Matches: same shell plan as the DDJ-400 with the changed mixer keys (smart
  fader and smart mix keys shown as plain keys).
- Approximate: positions reuse the DDJ-400 measurements; body and pad colours
  are a guess.
- Could not express: nothing important.

### pioneer-dj-ddj-sb3 (PASS, 32 parts)
- Matches: 482.6 x 272.4 body, measured from the grid picture: jogs, pads,
  short tempo faders, effect knobs on top of each deck, two-channel mixer.
- Approximate: pad light colour is red as on the reference model; the record
  says blue and white.
- Could not express: nothing important.

### pioneer-dj-ddj-sz (PASS, 50 parts)
- Matches: 870 x 419.5 body, measured from the grid picture: full-size jogs,
  four-channel mixer with effect units over each deck, large pads.
- Approximate: shell 68 mm; pad gap is 10 mm (the part's limit) where the
  picture shows about 13.
- Could not express: the wide pad gap, front-wall controls.

### pioneer-dj-ddj-flx10 (PASS, 47 parts) and pioneer-dj-ddj-1000 (PASS, 45 parts)
- Matches: body sizes (716 x 400.3 and 708 x 361.4), club-style decks with
  full-size jogs with a centre display, four-channel club mixer with beat
  effects on the right, long tempo faders.
- Approximate: shell 50 mm; placed from the records. Channel strips are a
  little narrower than real so four strips and the effect column fit.
- Could not express: the track part keys of the FLX10 as their own shape,
  the jog display content.

### pioneer-dj-ddj-rev7 (PASS, 51 parts) and pioneer-dj-ddj-rev1 (PASS, 34 parts)
- Matches: body sizes (732 x 382.2 and 526 x 254.8), scratch layout: tempo
  sideways above each jog, pads inside the mixer block, big crossfader,
  motorized 7 in platters on the REV7.
- Approximate: the mixer is built from single knobs and fader-only strips, so
  knob spacing is ours, not theirs.
- Could not express: pads inside a channel strip, paddles with two positions,
  platter top displays of the REV7 as a round screen.

### pioneer-dj-xdj-xz (PASS, 52 parts) (not in the asked list)
- Added because a grid picture of this unit exists and it sets the deck plan
  for the other three all-in-ones.
- Matches: 878.5 x 466.7 body, measured from the picture: club decks, 7 in
  screen in a raised hood, four-channel mixer, beat effects with a small
  screen.
- Could not express: the raised hood (tilted screen only), media slots on top.

### pioneer-dj-xdj-rx3 (PASS, 50 parts), alphatheta-xdj-az (PASS, 53 parts), pioneer-dj-opus-quad (PASS, 53 parts)
- Matches: body sizes (728.1 x 469.5, 895 x 504.1, 925.7 x 499.7), 10.1 in
  centre touch screen, club decks, two channels on the RX3 and four on the
  others, deck screens on the Opus, bronze-brown body and rounded corners and
  6 degree tilt on the Opus.
- Approximate: deck plans come from the XDJ-XZ picture plus each record, not
  from their own pictures. Opus colours are a guess.
- Could not express: the Opus sloped, sculpted top and its joystick browse
  control; the raised screen hood; media slots on top.

### alphatheta-omnis-duo (PASS, 24 parts)
- Matches: 500 x 307 body in indigo, small 105 mm jogs, touch screen top
  centre with the browse knob beside it, one row of eight hot cue keys under
  each jog, round cue and play at front left, two-channel mixer with beat
  effects on its right, battery power, standalone.
- Approximate: shell 50 mm; screen is 6 in; placed from the record only.
- Could not express: nothing important. Screen size is a guess.

### denon-dj-prime-4-plus (PASS, 40 parts) and denon-dj-sc-live-4 (PASS, 37 parts)
- Matches: body sizes (728.5 x 496.8 and 718.8 x 403.9), 10.1 in and 7 in
  tilted touch screens, 6 in jogs with centre display, four channels, pads,
  standalone with media slots.
- Approximate: placed from the records; shell 62 and 58 mm.
- Could not express: built-in speakers of the SC Live 4 (no grille part),
  the raised screen stand of the Prime 4+, media slots on top.

### native-instruments-traktor-kontrol-s4-mk3 (PASS, 37 parts) and -s2-mk3 (PASS)
- Matches: body sizes (542 x 339 and 486 x 265), motorized 5 in jogs with a
  light ring on the S4, four and two channels, small deck screens on the S4,
  2x4 pads with transport at the front left.
- Approximate: placed from the records; the mixer effect keys are a plain
  key column.
- Could not express: haptic jog feel (only "motorized"), the light ring
  around the whole jog rim in deck colour.

### numark-mixtrack-platinum-fx (PASS, 23 parts)
- Matches: 536 x 246 body, 6 in jogs with a centre display, two channels,
  two effect paddles in the mixer (shown as two switches), small pads.
- Approximate: placed from the record; pitch bend keys moved below the jog.
- Could not express: the six effect select keys share one plain key grid.

### hercules-djcontrol-inpulse-500 (PASS, 22 parts)
- Matches: 542 x 296 body, 140 mm jogs, two channels with big filter knobs,
  four effect keys, 2x4 pads, level meter in the middle.
- Approximate: placed from the record.
- Could not express: fold-out feet, the beat guide arrow lights.

### roland-dj-808 (PASS, 31 parts)
- Matches: 668 x 427 body, 150 mm jogs with a light in the centre, long
  tempo faders right of each jog, four channels, effect units in the top
  corners, the drum machine strip across the top (four instrument keys, three
  knobs, dial, four short faders, sixteen step keys in one row).
- Approximate: placed from the record; green accent is a guess.
- Could not express: the drum machine and voice changer do nothing in the
  engine; headphone knobs on the front wall.

## Skipped

- None of the asked units is missing from the library. The plain "RANE ONE"
  and the MKII are both built.

## Doubts worth a second look

- Rane One MKII white finish (from the record only).
- DDJ-SB3 pad light colour.
- Every unit without its own picture: block positions can be off by more than
  5% of the body. Units with measured pictures are DDJ-400, DDJ-SB3, DDJ-SZ
  and XDJ-XZ.
- FIT was still changing part footprints while these were laid out. Re-run
  the checker on all files after any spacing change.
