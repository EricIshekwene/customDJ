# FLAGSHIP-B notes: mixers, players, turntables, pad and add-on units

23 hand-laid units. One JSON per unit in this folder (the deliverable). `gen/gen.mjs` is only the typing aid that
writes them: every position in it is typed by hand in mm, it loops over channel pitch and mirrors left and right.
Run `node tools/library/flagships/other/gen/gen.mjs [id ...]` to rewrite the files, then
`node tools/library/check-flagship.mjs <id>`. Top views: `tools/library/flagships/out/<id>.png` and `.svg`.

Every unit below: checker RESULT PASS, body at the real size, no overlap, nothing outside, 0 engine errors,
0 warnings. No brand or model name is inside any file except its `id`.

Also checked for all 23: built with `flagshipToBuild`, sent through JSON and `sanitizeBuild` (save and reload), then
validated again: 0 errors, 0 overlaps, nothing outside, no part moved, no param changed. Four units were loaded in
the running app with `startFrom` (club player, four channel mixer, silver turntable, pad sampler): the 3D view drew
them with no page errors and the status read "Complete". Pictures: `tools/library/flagships/other/shots/*-3d.png`.

## Two traps found on save and reload (for LIBRARY2, FLAGSHIP-A and whoever owns sanitize.ts)

- **Saved positions snap to a 2 mm grid** (`Math.round(v / 2) * 2`). A file with odd or half mm positions passes the
  checker, then overlaps or hangs off the body after the first save and reload (4 of my 23 did). Every position in
  these files is on the 2 mm grid already (`snap` in gen.mjs). FORMAT.md says "whole or half mm": it should say even mm,
  or the checker should check the build after sanitize too.
- **`pads.grid` values outside the menu are dropped on reload** (`8x1` came back as the default `2x4`, 96 x 48 mm
  instead of 24 x 192). READY.md says any `RxC` works; it does until the build is saved. The turntable's pad column
  is a `button-grid` with `style: 'pad'` for that reason.
- For THREE2: a jog with `top: 'touch-metal'` is drawn silver whatever its `color` says. Club player jogs have a dark
  top plate, so the players here look a little too bright in 3D.

"Picture" = positions read from the reference top view with the 10% grid in session/refs3d. "Record" = no picture
for this model; laid out from the library record (position_norm, layout summary, sizes) and what is known of the unit.

## What I learned about spacing (worth keeping in FORMAT.md)

- Under `spacing: 'compact'` a `gap` param is halved, under `tight` it keeps 30% (never below the finger minimum).
  To get a real pitch from a bank, use `standard` (gap is literal) or double the gap under `compact`.
- A `roomy` channel strip at `width: '38'` is 42 mm wide and about 11% taller than standard: that is the real
  club mixer strip (43 mm pitch, selector to crossfader assign over about 340 mm). `compact` strips are 31 mm wide
  whatever `width` says, so place them by hand at the real pitch.
- A beat effects column built from single parts (screen, touch strip, keys, selector, two knobs, round on key) lands
  every control at its real height. The `fx-unit` part is 214 mm tall at most and cannot hold a touch strip or the
  frequency keys, so its on key ends half way down a 414 mm mixer.
- Single knobs with `function: 'master' | 'booth' | 'phones' | 'phones-mix'` satisfy the mixer rules, so a master
  column can be built in the real order (level, meter, balance, cue, booth) without the `master` part.

## Units

| id | source | body (mm) | what matches | what is approximate |
|---|---|---|---|---|
| pioneer-dj-cdj-3000 | picture | 329 x 453, shell 70 + rear rise 30 over 37% | 9 inch tilted screen with 6 keys above; selector right; 8 hot cues in a row at y 0.37; 206 mm jog with display at 0.50 x 0.69; loop, direction, search, cue and play down the left; speed knob, sync keys, range, master tempo and 100 mm slider down the right | media slots are not parts; cue/loop call, delete, memory and tempo reset keys left out; beat loop keys are part of the loop part |
| pioneer-dj-djm-900nxs2 | picture | 333 x 414, shell 84 | channel centres 83 / 126 / 170 / 213 mm (43.3 pitch); selector, trim, 3 EQ, big colour knob, cue, 45 mm fader, crossfader assign in the real order and height; left column mic, 2 x 3 colour effect keys, parameter, cue, mixing, level; master column level, meter, balance, cue, booth, 3 curve switches; send/return and the beat effects column in the real order | channel meters sit beside the fader (beside the EQ on the real unit); X-PAD is a plain touch strip |
| pioneer-dj-djm-a9 | picture | 407.4 x 458.3, shell 86 | channel centres 123 / 166 / 209 / 252 mm; two left columns (mics and mic effects, colour effects and headphones A); master column with booth EQ and headphones B; send section, 2.8 inch screen, touch strip, 2 x 4 channel select keys, beat effects | cue A / cue B is one cue key per channel; aerial left out; USB keys left out |
| pioneer-dj-djm-s11 | record | 267 x 452.2, shell 84 | 4.3 inch touch screen top centre with a browse knob each side; 2 x 6 effect keys with the depth knob; two EQ strips in the middle with meters; 2 x 4 pads, loop keys, effect lever and big filter knob per side; open front third with the crossfader | pads are 21 mm square (real 24 x 17); levers are single paddle switches; headphone knobs sit low on the right |
| pioneer-dj-djm-s7 | record | 267 x 452.2, shell 84 | same as above without the screen, pairing key top centre | same |
| pioneer-dj-djm-450 | record | 230 x 320.4, shell 84 | two strips with selector, trim, EQ, colour knob, cue, 45 mm fader, assign; mic, 2 x 2 colour keys, parameter and headphones on the left; slim beat effects column with a small display on the right | master sits between strip 2 and the effects column |
| rane-seventy-two-mkii | record | 285 x 445, shell 82 | touch screen top centre, paddles and effect keys each side, two EQ strips with filter knobs in the middle, 2 x 4 pads each side, clean fader area with the crossfader (reverse, tension, cut-in) | pads 22 mm (real 27): limited by the strip footprints; contour knobs and front panel controls left out |
| technics-sl-1200mk2 | picture (the black sister model) | 453 x 360, shell 98, feet 14 | silver; 332 mm platter centre 0.39 x 0.50 with strobe dots, start/stop and 33/45 front left, adaptor back left, target light; S arm with counterweight, anti-skate, height ring, lever; 100 mm pitch slot at 0.93 x 0.73 with centre click | platter, arm and fader footprints touch (as READY.md says); power dial and dust cover hinges are not parts |
| technics-sl-1200mk7 | record + the picture above | 453 x 353, shell 100 | matte black, blue lights, pitch with reset and range keys | as above |
| pioneer-dj-plx-1000 | record + picture | 453 x 353, shell 96 | black body, silver platter rim, range and reset keys by the pitch slot | as above |
| reloop-rp-8000-mk2 | picture | 458 x 354, shell 92 | platter centre 0.43 x 0.50; eight pads in a column down the left edge with 4 mode keys and the browse encoder above | pitch display, torque and brake knobs and the second start key left out: no room beside the arm footprint |
| allen-heath-xone-96 | record | 336 x 410, shell 86 | four strips at 44 mm pitch with 7 knobs each (gain, 4 EQ, 2 sends), cue, 60 mm fader with meter; filter block each side of the crossfader (3 type keys, big frequency knob, resonance); mic and returns left; main meter, master, booth, two headphone systems right | EQ and sends are a knob bank above a fader-only strip |
| allen-heath-xone-92 | record | 320 x 358, shell 68 | same family layout at the real size, blue grey panel, LFO knob and tap key | same |
| denon-dj-sc6000-prime | record | 320 x 463, shell 72 + rear rise 34 | 10.1 inch tilted touch screen; nav keys, loop knob and select knob under it; 216 mm jog with display and lit ring; deck keys, sync, cue and play left; 100 mm pitch right; 8 pads in a row along the front | pad mode keys left out; height not in the record |
| denon-dj-x1850-prime | record | 320 x 437, shell 84 | four strips with selector, gain, EQ, filter knob with ring, cue, 60 mm fader; mics and headphones left; master, booth and booth tone top right; meter; effects column with screen, touch strip, keys, selector, time, wet/dry, on | depth is from memory (the record has none); the second big knob per channel (sweep effect) left out |
| pioneer-dj-cdj-2000nxs2 | record | 320 x 414.2, shell 70 + rear rise 28 | 7 inch tilted screen, 4 hot cues stacked on its left, needle search strip under it, 206 mm jog with display, same left and right columns as the 9 inch player | disc slot in the front face is not a part |
| pioneer-dj-xdj-1000mk2 | record | 305 x 382.7, shell 68 + rear rise 28 | 7 inch screen, 206 mm jog with red ring and no display, same columns | play and cue at 90% size so the column fits beside the jog |
| pioneer-dj-ddj-xp2 | record | 333 x 156.2, shell 34 | 4 x 4 pads with mode keys and a touch strip at each end, browse knob with 2 load keys and 24 utility keys in the middle | pads 21.5 mm square (real 27 x 22) |
| novation-launchpad-mini-mk3 | record + square launcher picture | 180 x 180, shell 10 | 8 x 8 pads of 17 mm, top row of 8, right column of 8 | three grids (a grid has at most 8 rows); pitch 20 mm (real 19.5) |
| akai-apc40-mkii | record | 424 x 254, shell 28, grey cheeks | 8 ring-lit knobs, 5 x 8 clip keys at 34.5 mm pitch, 4 rows of track keys, 8 short faders plus master, scene column, 2 x 4 device knobs, bank keys, crossfader | clip keys 18 x 12 (real 27 x 12); each track column is its own grid |
| akai-mpc-one | picture | 272 x 272, shell 32, tilt 3 | 7 inch screen back left; 4 knobs in a column; 4 x 4 pads of 26 mm at 30 mm pitch front left; key column left of the pads; mode rows, data dial with - and +, transport row | black edition (the picture is the red one); key rows are grids so keys share one colour |
| pioneer-rmx-1000 | record | 334 x 157, shell 30, tilt 4 | 50 mm scene knob with 10 keys, 3 big isolate knobs, small display, release lever, 4 keys over the wide touch strip | the 10 scene keys are two straight rows (an arc on the real unit) |
| mastersounds-radius-4v | record (my pick of rotary) | 350 x 282, shell 58 | four strips with selector, trim, 3 EQ, cue, meter and a big rotary level knob; 3 knob isolator; master, booth and headphone knobs; small crossfader | valve windows and needle VU meters cannot be expressed (an LED meter stands in); aux knobs left out |

Skipped: none from the list. The classic 19 inch rack rotaries in the library have no depth in their records, so
the valve rotary with a published size was chosen instead.

## What the catalog could not express (nearest part used)

1. **Channel strip is one fixed column.** No send / aux knobs, no second big knob, no second cue key (A / B), no meter
   beside the EQ, and the fader cannot sit apart from its EQ. Analogue mixers needed a knob bank above a fader-only
   strip, which loses "this channel has EQ" in the rules. Wanted: `sends: 0 | 1 | 2`, `cue: 'a-b'`,
   `meterBeside: 'eq' | 'fader'`, and a strip that may be split into an EQ block and a fader block.
2. **Rectangular pads and clip keys.** Pads are square and a grid has one gap for both directions: real battle and
   sub-controller pads are about 27 x 22 or 24 x 17 mm, clip keys 27 x 12 at a 34.5 x 15.5 mm pitch. Wanted: pad
   width and depth, grid gap per direction, grids of 9 x 9.
3. **Footprints are boxes.** A jog or platter keeps its empty corners, a tonearm keeps a 66 x 324 mm column. Real
   units put keys in those corners (call / memory keys by a jog, pitch display by a tonearm, the 33/45 keys under the
   platter rim). Wanted: round footprints for jog and platter, an L shaped one for the arm.
4. **Things that are not controls:** media slots on the top panel, a disc slot, a dust cover and hinges, a power
   dial with strobe tower, valve windows, a wireless aerial, needle VU meters (only LED meters), a pitch read-out on
   a turntable. Wanted: a `media-slot` part, a `vu-needle` meter style, a `window` or badge part.
5. **Mixer blocks:** send / return and insert sections, an X-PAD with its printed beat keys, an effect lever as big
   as on battle mixers, a filter block (frequency, resonance, type keys), a three knob isolator, a second headphone
   section, key rows where each key has its own colour and legend. All were built from single parts and banks.

Sockets: the three club mixers with a network socket have `link: true`, which gives one suggestion ("Network link
is not used in controller mode"); the rule should not fire on a mixer.

Smaller ones: the `master` part always has a headphone knob and puts its meter beside the knobs (real master
columns stack level, meter, balance, booth); `browse` cannot be placed twice (second browse knob is a single
encoder); tonearm footprint does not shrink with spacing; `rearRiseShape` and `feetHeight` are not kept on reload.
