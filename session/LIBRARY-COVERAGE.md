# Library coverage

Written by tools/library/finalize.ts (after tools/library/convert.mjs, phase 2). 369 models, 157 detailed, 212 approximate, 0 failing. data.json is 490 kB. The round 5 report is kept in tools/library/coverage-before.md.

A model is **detailed** when it was laid out by hand (a flagship file), or when its real size is kept within 3%, at least 8 of its component rows were mapped to builder parts and no engine fix was needed. Everything else is approximate.

## Before and after (round 5 -> round 6)

| Measure | Round 5 | Round 6 |
|---|---|---|
| Units with a published or third-party size that build at that size (within 3%) | 12 of 119 | **103 of 119 (86.6%)** |
| Units with any listed size (published, third-party or the researcher's estimate) that build at it | 19 of 292 | 248 of 292 (84.9%) |
| Units with no size in the research: sized from the closest sibling, and built at that size | 0 of 77 (fitted around a roomy arrange) | 65 of 77 |
| Bodies that had to grow | 264 | 56 |
| Median growth of the bodies that grew | width x1.11, depth x1.19 | width x1.15, depth x1.25 |
| Detailed | 19 | 157 (47 hand-laid) |
| Body height | the published overall height | the shell only: overall minus the tallest control and the feet |
| Arrangement | generic auto-arrange | each part at the free place nearest to its research position, decks matched, or hand-laid |
| data.json | 341 kB | 490 kB |

Spacing used by the fitted units: standard 61, compact 178, tight 83. 0 units could not be fitted and use the roomy auto-arrange. Distance of parts from their research positions (the positions are rough estimates of control centres, and the sanity rules move parts on purpose: decks matched, screens at the back, crossfader front centre, one mixer block): the average part of a unit ends 30 mm away (median over 273 units with position hints), the furthest part of a unit 75 mm.

Shell height by base, mm (lowest / median / highest): controller 30 / 44 / 78, mixer 11 / 86 / 110, player 68 / 88 / 110, turntable 90 / 93 / 116, add-on 10 / 28 / 60.

## Counts by category and fidelity

| Category | Base | Models | Detailed before | Detailed now | Hand-laid | Approximate | Real size kept (of units with a listed size) |
|---|---|---|---|---|---|---|---|
| controller | controller, addon | 132 | 6 | 78 | 17 | 54 | 97 of 116 |
| all-in-one | controller | 28 | 0 | 19 | 7 | 9 | 20 of 24 |
| mixer | mixer | 91 | 10 | 28 | 10 | 63 | 53 of 56 |
| player | player | 21 | 1 | 8 | 4 | 13 | 14 of 14 |
| turntable | turntable, player | 37 | 0 | 17 | 4 | 20 | 26 of 30 |
| pads | addon, controller | 27 | 1 | 4 | 4 | 23 | 18 of 25 |
| effects | addon | 3 | 0 | 1 | 1 | 2 | 3 of 3 |
| modular | addon | 9 | 1 | 0 | 0 | 9 | 6 of 7 |
| other | addon | 21 | 0 | 2 | 0 | 19 | 11 of 17 |
| all | | 369 | 19 | 157 | 47 | 212 | 248 of 292 |

## Hand-laid flagship files

Merged (47): pioneer-dj-ddj-flx10, pioneer-dj-ddj-flx4, pioneer-dj-ddj-1000, pioneer-dj-ddj-400, pioneer-dj-ddj-xp2, pioneer-dj-ddj-rev7, pioneer-dj-ddj-rev1, pioneer-dj-ddj-sb3, pioneer-dj-ddj-sz, pioneer-dj-djm-a9, pioneer-dj-djm-s11, pioneer-dj-djm-s7, pioneer-dj-djm-900nxs2, pioneer-dj-djm-450, pioneer-rmx-1000, alphatheta-xdj-az, pioneer-dj-opus-quad, alphatheta-omnis-duo, pioneer-dj-xdj-rx3, pioneer-dj-xdj-xz, pioneer-dj-cdj-3000, pioneer-dj-cdj-2000nxs2, pioneer-dj-xdj-1000mk2, pioneer-dj-plx-1000, akai-apc40-mkii, akai-mpc-one, novation-launchpad-mini-mk3, denon-dj-prime-4-plus, denon-dj-sc-live-4, denon-dj-sc6000-prime, denon-dj-x1850-prime, hercules-djcontrol-inpulse-500, reloop-rp-8000-mk2, native-instruments-traktor-kontrol-s4-mk3, native-instruments-traktor-kontrol-s2-mk3, numark-mixtrack-platinum-fx, rane-performer, rane-four, rane-one-mkii, rane-one, rane-seventy-two-mkii, roland-dj-808, allen-heath-xone-96, allen-heath-xone-92, mastersounds-radius-4v, technics-sl-1200mk7, technics-sl-1200mk2.

Every flagship file present passed the checks.

## Worst 25 for the next pass

Ranked by how far the body grew past the real size, then by how far parts ended from their research positions. These are the first candidates for a flagship file or a new part.

| Unit | Real size | Built | Area | Spacing | Largest move | Parts |
|---|---|---|---|---|---|---|
| teenage-engineering-tx-6 | 90 x 62 | 315 x 217 | x12.25 | tight | 14 mm | 9 |
| stanton-scs-3m-damix | 120 x 200 | 360 x 600 | x9.00 | tight | 60 mm | 15 |
| faderfox-dj3 | 180 x 105 | 468 x 273 | x6.76 | tight | 133 mm | 16 |
| ortofon-concorde-mkii | 58 x 18 | 84 x 60 | x4.83 | tight | 0 mm | 2 |
| audio-innovate-mini-innofader-innobender | 78 x 13 | 78 x 60 | x4.62 | compact | 0 mm | 1 |
| reloop-tape-2 | 103 x 14 | 103 x 60 | x4.29 | standard | 0 mm | 2 |
| reloop-tape | 103 x 14 (sibling) | 103 x 60 | x4.29 | standard | 0 mm | 3 |
| monster-go-dj | 240 x 115 | 480 x 230 | x4.00 | tight | 18 mm | 15 |
| numark-dj2go2 | 314 x 86 | 628 x 172 | x4.00 | tight | 0 mm | 11 |
| korg-kaoss-dj--turntables-scratch | 307 x 158 | 552 x 284 | x3.23 | tight | 95 mm | 15 |
| hercules-p32-dj | 320 x 196 (sibling) | 528 x 323 | x2.72 | tight | 235 mm | 17 |
| intech-studio-grid | 106 x 106 | 174 x 174 | x2.69 | tight | 61 mm | 3 |
| novation-dicer | 95 x 95 | 156 x 156 | x2.70 | tight | 48 mm | 2 |
| hercules-djcontrol-jogvision | 320 x 196 (sibling) | 480 x 294 | x2.25 | tight | 240 mm | 17 |
| reloop-mixtour-pro | 129 x 310 | 296 x 310 | x2.29 | tight | 14 mm | 16 |
| numark-ns7 | 325 x 197 (sibling) | 487 x 295 | x2.24 | tight | 39 mm | 11 |
| soundswitch-control-one | 78 x 26 (sibling) | 78 x 60 | x2.31 | standard | 0 mm | 1 |
| denon-dj-ds1 | 78 x 26 (sibling) | 78 x 60 | x2.31 | compact | 0 mm | 1 |
| audio-innovate-innofader-pro-2 | 78 x 26 | 78 x 60 | x2.31 | compact | 0 mm | 1 |
| hercules-djcontrol-mix | 340 x 100 | 340 x 200 | x2.00 | tight | 127 mm | 15 |
| hercules-djcontrol-starlight | 340 x 100 | 340 x 200 | x2.00 | tight | 115 mm | 15 |
| numark-dj2go2-touch | 314 x 86 | 314 x 172 | x2.00 | tight | 111 mm | 15 |
| korg-kaoss-dj | 307 x 158 | 429 x 221 | x1.95 | tight | 103 mm | 16 |
| rane-sixty-one | 210 x 110 (sibling) | 210 x 198 | x1.80 | tight | 44 mm | 4 |
| kmi-k-mix | 235 x 170 | 305 x 221 | x1.69 | tight | 99 mm | 14 |

## The look: what is taken from the research

- Body: colour and face colour from the first finish named (black plastics are dark grey #1f1f22 / #28282c, gloss black a shade darker, never pure black); silver units get an aluminium body and a brushed or anodized face; steel and aluminium chassis from the materials line; body finish matte, satin or gloss; wooden or aluminium side cheeks; corner radius from the corner style.
- Jog: top plate colour (silver or white plates), top material (touch metal, vinyl, textured, acrylic), ring or halo and its colour when one colour is named, centre display, LED marker or logo plate, side pattern, height above the panel, tension knob, vinyl and slip buttons.
- Pads: grid, size, velocity, RGB, single colour (with the colour) or unlit, pad material (rubber, translucent, hard), light pad colour for white pads. Play and cue: button style and light colours when named.
- Knobs and faders: cap style (aluminum, slim, fat, pointer, chroma) and cap colour on channel strips, master, mic and effects; fader cap style and colour; crossfader cap and colour; tempo cap colour; browse knob cap.
- Screens: count, size and touch. Turntables: strobe, target light, platter colour, mat, tonearm shape and colour.
- Accent colour in `look`: the light colour the unit's controls name most often (146 units have one; RGB and multi-colour lights do not count, the rest keep the builder's accent). Cap, button and pad colours in `look` when most rows agree; dark legends on light bodies.

### Appearance traits the catalog cannot express yet

Found in the research text (body lines, component materials, colours, lighting, profile and tags). Each line: the trait, how many units mention it, examples.

- controls on the front or side walls: 89 units (pioneer-dj-ddj-rev7, pioneer-dj-ddj-1000srt, pioneer-dj-ddj-sz2, pioneer-dj-ddj-sx3)
- backlit legends: 64 units (alphatheta-ddj-grv6, pioneer-dj-ddj-rev7, pioneer-dj-djm-a9, pioneer-dj-djm-v10)
- large isolation feet: 19 units (pioneer-dj-plx-crss12, pioneer-dj-plx-1000, pioneer-dj-plx-500, denon-dj-vl12-prime)
- dust covers and lids: 14 units (pioneer-dj-plx-500, livid-ohmrgb, hercules-djcontrol-mix-ultra, reloop-spin)
- concentric (dual) knobs: 13 units (pioneer-dj-ddj-flx4, pioneer-dj-ddj-rz, pioneer-dj-ddj-rx, pioneer-dj-ddj-rr)
- built-in speakers: 13 units (akai-mpc-live-ii, casio-xw-dj1, denon-dj-sc-live-4, denon-dj-sc-live-2)
- printed zones or two-tone faceplate sections: 12 units (pioneer-dj-djm-a9, pioneer-dj-djm-v10, pioneer-dj-djm-v10-lf, pioneer-dj-djm-s11)
- LED collars around knobs with their own colour: 7 units (pioneer-dj-ddj-flx6-gt, pioneer-dj-ddj-flx6, pioneer-rmx-500, behringer-cmd-mm-1)
- carry handles and grip rails: 7 units (pioneer-dj-xdj-xz, hercules-djcontrol-inpulse-t7, hercules-djcontrol-inpulse-t7-premium, reloop-spin)
- wedge or stepped body profile beyond one tilt angle: 6 units (pioneer-dj-ddj-wego4, pioneer-rmx-1000, pioneer-rmx-500, pioneer-dj-opus-quad)
- rack ears: 5 units (denon-dj-mc6000mk2, denon-dj-dn-hc4500, union-audio-orbit-6, bozak-ar-6)
- knobs with a display in the cap: 4 units (stanton-scs-1d, akai-force, native-instruments-traktor-kontrol-s4-mk2, native-instruments-traktor-kontrol-s2-mk2)
- leather, fabric or rubberized body coatings: 2 units (teenage-engineering-tp-7, teenage-engineering-tx-6)
- two-tone or colour-coded cap sets (a different colour per knob row): 1 units (ortofon-concorde-mkii)
- a short tonearm for portable record decks (the shortest arm needs 294 mm of depth; Reloop Spin, RP-7, Stokyo Record Mate and Numark PT01 are 216 to 302 mm deep)
- a channel strip with 12 mm knobs and a 30 to 40 mm fader for pocket controllers (the tight strip is 25 to 29 mm wide and 134 to 189 mm long; DJControl Inpulse 200, Mix Ultra, Reloop Ready and Buddy, KAOSS DJ need about 20 x 120 mm)
- a screen with a thin bezel (a 7 inch main display is 166 x 109 mm at tight spacing; on Mixstream Pro and Prime Go the screen and the strips share the centre column and are 30 mm too deep together)
- bodies under 60 mm deep (two spare-part units, 13 and 14 mm, are built at the 60 mm minimum)
- per-control light colours that differ inside one part (a red cue beside a green play is covered; a strip of buttons with five fixed colours is not)
- jog ring that changes colour with the deck or stem (drawn in one colour or the accent)
- the exact legend text and typeface of the real unit (legends are our own generic words; brand and trade names are never printed)
- body shapes that are not a rounded rectangle (cut corners, a waist, round units)
- a second finish colour sold as a variant (only the first finish is built)

## Library component type to builder part

| Library type | Rows | Mapped | Approximated | Dropped | Goes to |
|---|---|---|---|---|---|
| knob | 552 | 463 | 87 | 2 | channel-strip (EQ) (275), master (83), channel-strip (trim) (43), channel-strip (filter) (32), fx-unit (27), knob-bank (27), jog (feel adjust) (16), mic (16), channel-strip (rotary level) (14), crossfader (curve) (9), single-knob (8) |
| button | 422 | 405 | 17 | 0 | loop (81), button-grid (67), channel-strip (cue) (52), pads (modes) (40), fx-unit (39), transport (29), platter (start/stop and speed buttons) (29), tempo (buttons) (27), hotcues (17), stems (12), jog (buttons) (10), single-button (9), deck-select (6), channel-strip (FX assign) (2), mic (1), browse (load) (1) |
| channel_fader | 207 | 206 | 1 | 0 | channel-strip (191), fader-bank (16) |
| crossfader | 201 | 200 | 0 | 1 | crossfader (200) |
| transport_button | 175 | 175 | 0 | 0 | transport (139), platter (start/stop and speed buttons) (26), button-grid (10) |
| performance_pad | 168 | 165 | 3 | 0 | pads (131), button-grid (pads) (36), single-pad (1) |
| pitch_fader | 161 | 159 | 2 | 0 | tempo (159), single-fader (2) |
| vu_meter | 143 | 143 | 0 | 0 | channel-strip / master (meters) (142), single-meter (1) |
| browse_encoder | 131 | 131 | 0 | 0 | browse (122), single-encoder (8), encoder-bank (1) |
| jog_wheel | 127 | 127 | 0 | 0 | jog (125), single-encoder (2) |
| other | 119 | 6 | 0 | 113 | xy-pad (5), single-fader (1) |
| fx_unit | 114 | 114 | 0 | 0 | fx-unit (112), knob-bank (2) |
| screen | 91 | 90 | 1 | 0 | single-screen (27), main-display (26), deck-display (22), fx-unit (screen) (16) |
| rotary_encoder | 82 | 81 | 1 | 0 | encoder-bank (37), loop (32), single-encoder (5), fx-unit (4), browse (4) |
| switch | 70 | 70 | 0 | 0 | channel-strip (input select) (21), transport / tempo (speed and range) (20), channel-strip (crossfader assign) (15), crossfader (switches) (6), single-switch (6), tempo (range) (2) |
| mic_section | 61 | 61 | 0 | 0 | mic (61) |
| headphone_section | 58 | 58 | 0 | 0 | master (headphones) (58) |
| touch_strip | 54 | 49 | 5 | 0 | search (needle strip) (33), single-strip (21) |
| led_indicator | 41 | 0 | 0 | 41 | nothing |
| paddle_lever | 35 | 35 | 0 | 0 | fx-unit (paddles) (30), jog / tempo (direction or speed lever) (3), single-switch (2) |
| turntable_platter | 33 | 33 | 0 | 0 | platter (33) |
| tonearm | 31 | 31 | 0 | 0 | tonearm (31) |
| jog_display | 26 | 26 | 0 | 0 | jog (center screen) (26) |
| motorized_platter | 20 | 19 | 0 | 1 | jog (17), platter (2) |

Mapped = the row became a builder part or a param of one. Approximated = the part exists but with a rounded size, a nearest grid or fewer pieces than the real unit. Dropped = no builder part shows it (indicator lights, feet, covers, dust lids, batteries, and controls on add-on units that need a deck).

## Parts filled in where the research lists few or no components

- tempo assumed: 53 models
- browse knob assumed: 53 models
- play and cue assumed: 40 models
- crossfader assumed: 36 models
- jog assumed: 33 models
- screen assumed: 16 models
- controls assumed from the kind of unit: 6 models
- tonearm assumed: 4 models

## Models whose body is more than 3% away from the real size (56)

Fitting order: standard spacing when no part has to move far from its research position, then compact, then tight with smaller gaps; only when tight does not fit does the body grow (one side first, then both), and `x.gr` in data.json records by how many mm. 178 models have 8 or more mapped component rows; 19 of them are approximate only because the body grew.

- Pioneer DJ DDJ-XP1: real 333 x 156 mm, built at 399 x 156 mm
- Novation Dicer (pair): real 95 x 95 mm, built at 156 x 156 mm
- DJ TechTools Midi Fighter 3D: real 154 x 154 mm, built at 154 x 177 mm
- DJ TechTools Midi Fighter Spectra: real 154 x 154 mm, built at 154 x 163 mm
- Behringer CMD Studio 4a: real 430 x 300 mm, built at 494 x 300 mm
- Teenage Engineering TX-6 field mixer: real 90 x 62 mm, built at 315 x 217 mm
- Faderfox DJ3 (micromodul): real 180 x 105 mm, built at 468 x 273 mm
- Faderfox PC4: real 180 x 105 mm, built at 198 x 105 mm
- Keith McMillen Instruments K-Mix: real 235 x 170 mm, built at 305 x 221 mm
- Intech Studio Grid modular controllers (PO16, BU16, EN16, PBF4, EF44): real 106 x 106 mm, built at 174 x 174 mm
- monome Grid (128): real 240 x 125 mm, built at 288 x 150 mm
- Monster (JD Sound) GO-DJ: real 240 x 115 mm, built at 480 x 230 mm
- IK Multimedia iRig Mix: real 210 x 110 mm, built at 210 x 154 mm
- SoundSwitch Control One: real 78 x 26 mm (from a sibling), built at 78 x 60 mm
- Korg KAOSS DJ: real 307 x 158 mm, built at 429 x 221 mm
- Korg nanoKONTROL2: real 325 x 83 mm, built at 325 x 103 mm
- Akai Professional APC mini mk2: real 237 x 200 mm, built at 296 x 200 mm
- Stanton SCS.3m DaMix: real 120 x 200 mm, built at 360 x 600 mm
- Denon DJ X1850 Prime: real 333 x 414 mm (from a sibling), built at 320 x 437 mm
- Denon DJ MC6000MK2: real 460 x 254 mm, built at 598 x 254 mm
- Denon DJ DS1: real 78 x 26 mm (from a sibling), built at 78 x 60 mm
- Denon DJ DN-MC2000: real 325 x 197 mm (from a sibling), built at 422 x 256 mm
- Denon DJ DN-HC4500: real 325 x 197 mm (from a sibling), built at 357 x 216 mm
- Hercules DJControl Inpulse 200 MK3: real 320 x 195 mm, built at 368 x 224 mm
- Hercules DJControl Inpulse 200 MK2: real 320 x 195 mm, built at 368 x 224 mm
- Hercules DJControl Mix Ultra: real 315 x 174 mm, built at 346 x 191 mm
- Hercules DJControl Mix: real 340 x 100 mm, built at 340 x 200 mm
- Hercules DJControl Starlight: real 340 x 100 mm, built at 340 x 200 mm
- Hercules DJControl Jogvision: real 320 x 196 mm (from a sibling), built at 480 x 294 mm
- Hercules P32 DJ: real 320 x 196 mm (from a sibling), built at 528 x 323 mm
- Hercules DJControl Inpulse 200: real 320 x 196 mm, built at 368 x 225 mm
- Reloop Ready: real 325 x 220 mm, built at 373 x 252 mm
- Reloop Buddy: real 325 x 220 mm, built at 406 x 275 mm
- Reloop Mixtour Pro: real 129 x 310 mm, built at 296 x 310 mm
- Reloop Spin: real 370 x 260 mm, built at 370 x 299 mm
- Reloop RP-7: real 350 x 270 mm, built at 350 x 297 mm
- Reloop Tape 2: real 103 x 14 mm, built at 103 x 60 mm
- Reloop Tape: real 103 x 14 mm (from a sibling), built at 103 x 60 mm
- Native Instruments Traktor Kontrol F1: real 120 x 294 mm, built at 127 x 294 mm
- Numark Mixstream Pro+: real 566 x 284 mm, built at 566 x 326 mm
- Numark Mixstream Pro Go: real 566 x 284 mm, built at 566 x 326 mm
- Numark Mixstream Pro: real 566 x 284 mm, built at 566 x 326 mm
- Numark DJ2GO2 Touch: real 314 x 86 mm, built at 314 x 172 mm
- Numark NS7: real 325 x 197 mm (from a sibling), built at 487 x 295 mm
- Numark DJ2GO2: real 314 x 86 mm, built at 628 x 172 mm
- RANE SIXTY-TWO: real 132 x 251 mm (from a sibling), built at 151 x 288 mm
- RANE SIXTY-ONE: real 210 x 110 mm (from a sibling), built at 210 x 198 mm
- Vestax Handy Trax: real 350 x 265 mm, built at 350 x 304 mm
- Vestax VCI-300 (and VCI-300MKII): real 425 x 293 mm, built at 531 x 293 mm
- Vestax VCI-400: real 457 x 330 mm, built at 594 x 330 mm
- Audio Innovate Innofader Pro 2: real 78 x 26 mm, built at 78 x 60 mm
- Audio Innovate Innobender and Mini Innofader family: real 78 x 13 mm, built at 78 x 60 mm
- Stokyo Record Mate (RM-1B): real 381 x 216 mm, built at 381 x 302 mm
- Korg handytraxx play: real 350 x 270 mm (from a sibling), built at 350 x 324 mm
- Korg KAOSS DJ: real 307 x 158 mm, built at 552 x 284 mm
- Ortofon Concorde MkII (Mix, DJ, Club, Scratch, Digital): real 58 x 18 mm, built at 84 x 60 mm

## Engine disagreements

Rules that fired as an error on a conversion that follows the research data. 4 models needed the engine's own fixes (baked into data.json). Each line: rule, headline, how many models, fixes applied, first models.

- `addon.connection` "No way to connect it": 4 models. Fixes applied: Add a USB port. For example audio-innovate-innofader-pro-2, audio-innovate-mini-innofader-innobender, jesse-dean-jddx2rs, ortofon-concorde-mkii.

### Warnings left on converted builds (not errors, listed so the rules can be checked)

- `mix.blend`: 1 models

### Still failing after fixes (0)

None.

## Price estimate against list price (information only)

237 models have a list price in the research. Median of our estimate divided by list price: 1.38. Our estimate is a made-to-order price, so it is expected to sit above mass-produced gear.
