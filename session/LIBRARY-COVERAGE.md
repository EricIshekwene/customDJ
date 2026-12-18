# Library coverage

## Round 16: the CDJ-3000 and Xone:92 styles read as the real units (LIKE16)

- **CDJ-3000 style (UC4)**, compared with the maker's top and three-quarter renders: jog top vinyl in #141416 (was a touch-metal plate, which the top camera draws as a mirror of the white studio, so it read light silver), rim chrome #d9dbe0, side dimpled; feet round 30 mm with 60 mm pucks (the real feet are 40 mm tall metal pucks, the engine stops at 30; was 6 mm round feet), shell 55 mm so the top stays near the real 87 mm; CUE and PLAY lit round the edge on dark keys; media slots on the top left of the screen: USB and SD. Issues on load: none.
- **Xone:92 style (UC5)**, laid out again from the reference top view of the silver original: faceplate #a7abaf aluminum brushed with dark legends (was slate blue #454e5c); 2 MIC/RTN faders bottom left at x 8 mm; filter columns at x 63 and 237 mm either side of the four strips (x 95 to 200 mm), each with LFO depth, LFO on, tap, resonance, HPF/BPF/LPF, FREQ and FILTER ON; 35 parts. Issues on load: none.
- **Xone:92 MK2 style**: hand-laid with the same layout, dark (faceplate #3c3e43, black MIC/RTN and master insets, light legends), so the list counts both alike: "Mixer, 4 channels, 2003" and "Mixer, 4 channels, 2024" (the MK2 said 6 channels because the converter built the two MIC/RTN channels as strips). Issues on load: none.
- **Not expressible yet** (asked of the 3D and core owners): metal (chrome) feet, a wide polished ring between a jog top and its side (`rim: plain` draws a 1 mm line), a dark touch-metal jog top seen from above, media slots placed on the top still also drawn on the front wall by the system sockets, printed panel outlines and red legends on a light faceplate, the DUCK / FILTER / XFADE toggles under each Xone strip, a headphone socket on the top.

## Round 12: real units look like the real thing (LIB12)

- **Colour (Kontrol S8 style read light grey)**: the converter took "glossy display windows" for a gloss top plate, and the stage draws a gloss top as a mirror of the white studio from the top camera (a black top reads grey, a red one pink). A gloss on a display, window, strip or key no longer counts; a real gloss top is drawn satin, in plastic when the unit is plastic. Units with a gloss top plate now: 0. Every unit's top colour was checked against the first colour of its record: the only difference is rane-one-mkii (record "white", black on purpose since the round 7 user test).
- **Sparse units hand-laid** (from memory and the carried size, no picture): numark-ns7 11 -> 22 parts at 762 x 403 mm; rane-sixty-one 4 -> 13 parts at 254 x 363 mm; native-instruments-traktor-kontrol-z2 4 -> 16 parts at 320 x 355 mm.
- **TX-6 at its carried size**: 90 x 62 mm (carried 90 x 62), six mini faders (core/BODY.md section 22) at 11 mm pitch under three knob rows.
- **Xone:92 and Xone:96**: the knob column above each fader-only strip is that channel's gain, EQ and sends (knob bank role `eq`), so the build knows every channel has a trim: no more "Channels 1 to 4 have no trim" under four full strips.
- **"Playable, with limits"** with only suggestions in the list (7 units): monster-go-dj (Decks 1 and 2 cannot be beat-matched by hand (no tempo fader); You cannot pre-listen to the next track in headphones); denon-dj-dn-hc4500 (There is no way to blend between the decks on this unit); hercules-djcontrol-mix (Decks 1 and 2 cannot be beat-matched by hand (no tempo fader)); hercules-djcontrol-starlight (Decks 1 and 2 cannot be beat-matched by hand (no tempo fader)); hercules-p32-dj (Decks 1 and 2 cannot be beat-matched by hand (a jog wheel or a tempo fader is missing)); reloop-mixtour-pro (Decks 1 and 2 cannot be beat-matched by hand (a jog wheel or a tempo fader is missing)); reloop-mixtour (Decks 1 and 2 cannot be beat-matched by hand (a jog wheel or a tempo fader is missing)). Each is what the real unit lacks (no jog or no pitch fader, no mixer on a deck controller, no play key on an add-on), so the data stays, with two catalog gaps: the S8 and Twitch strips do nudge (their records say "replaces the jog wheel: slide to nudge") but the needle-search strip cannot say so, and their tempo encoders have no part that counts as tempo control. The headline and the list disagree because the rules file a limit under "suggestions" (reported to the rules owner).
- **Price, Performer style against Four style** (information; pricing is not the library's): $2,960 against $2,680 est. (the real ones list about $2,200 and $1,800). Parts differ by $154 and the margin roughly doubles that: motorised platters against jog wheels +$183, magnetic against standard line faders +$41, top panels −$109.

## Round 8: hand-laid units carry the body blocks, wall parts and real control footprints

| Measure | Round 7 | Now |
|---|---|---|
| Hand-laid units | 47 | 60 |
| Hand-laid units with faceplate panels and seams (`chassis.sections`) | 1 | **14** (pioneer-dj-ddj-flx10, pioneer-dj-ddj-flx4, pioneer-dj-ddj-rev7, pioneer-dj-djm-900nxs2, alphatheta-xdj-az, pioneer-dj-cdj-3000, denon-dj-sc6000-prime, rane-performer, rane-four, rane-one-mkii, rane-one, allen-heath-xone-96, allen-heath-xone-92-mk2, allen-heath-xone-92) |
| Hand-laid units with parts on the front wall (`face: 'front'`) | 0 (the loader dropped `face`) | **4** units, 27 parts (pioneer-dj-ddj-rev7, rane-performer, rane-four, rane-one-mkii) |
| Hand-laid units that say their feet or end caps | 9 | **23** |
| Units with a control tucked inside another part's rectangle (key beside a round platter, meter between knob columns) | 0 (rectangles had to clear) | 5 units, 77 pairs |

- **Overlap test**: `layoutProblems` (app/src/core/library/flagship.ts) and this finalize step now test real control footprints with the engine's `controlsCollide` (1 mm between controls) instead of part rectangles; parts on a wall are compared with that wall only and must stay inside `wallSize`. `layoutIsClean(build, true)` is the same test for the library tests.
- **`face` pass-through**: `FlagshipPart.face`, an optional 8th entry in the compact `hl` list (1 = front, 2 = rear), `validateFlagship` checks the catalog allows the wall. Body fields `sections`, `endCaps`, `feet`, `feetHeight` are validated and carried as given.
- **Measured dossiers**: `tools/library/flagships/gen-from-dossier.cjs` turns a device dossier into a flagship file (FORMAT.md, "From a measured dossier"). First unit: `rane-four` (153 top controls and 14 front parts -> 80 parts, scorecard in tools/library/flagships/controllers/NOTES-rane-four.md).
- **Older hand-laid units**: `tools/library/flagships/apply-blocks.cjs` added panels with seams, feet, the jog centre display or platter look and a few front-wall parts to pioneer-dj-ddj-flx10, pioneer-dj-ddj-rev7, pioneer-dj-cdj-3000, pioneer-dj-djm-900nxs2, technics-sl-1200mk7, rane-one-mkii, rane-one, alphatheta-xdj-az, denon-dj-sc6000-prime, pioneer-dj-ddj-flx4 and allen-heath-xone-96. No existing part was moved.
- **The flat top views** (topview.mjs, check-flagship.mjs) draw the panel seams and show front-wall parts on a strip under the faceplate.
- **Round 7 user test, real gear**: new hand-laid files for ableton-push-3 (one 8 x 8 grid, screen and encoders across the top), allen-heath-xone-k2 (faders above the key matrix) and reloop-mixtour-pro (narrow 129 x 310, no jogs), all three laid out from memory and the published size, no picture. rane-one-mkii is black, the pads of pioneer-dj-djm-s11, pioneer-dj-djm-s7 and rane-seventy-two-mkii light in cue colours. `SIZE_FIX` in convert.mjs gives real sizes to units whose size was missing or borrowed from a sibling of another kind: numark-ns7 (762 x 403, a shop's spec page), and from memory, read as estimates: rane-sixty-one and rane-sixty-two (254 x 363), the Kontrol Z2 (320 x 355), xdj-aero (620 x 341), xdj-r1 (617 x 354), dn-hc4500 (482 x 133, rack width), the Jogvision (530 x 275); reloop-mixtour loses the jogs inferred for an empty record, intech-studio-grid is one 16-encoder module. Still too big for their real size (parts that do not fit, not fixed this round): teenage-engineering-tx-6, monster-go-dj, korg-kaoss-dj, hercules-djcontrol-mix and -starlight, numark-dj2go2-touch.
- **R7-6**: a hand-laid unit whose faceplate is smaller than its published size carries `LibraryEntry.sizeNote` ("top 783 × 376 mm, overall 783 × 402 mm with what sticks out") for the picker row.

## Round 7: honest list, real sizes, likeness (before = round 6 data, after = this run)

| Measure | Before | After |
|---|---|---|
| Units listed in the picker | 369 | **357** (12 hidden: not units you can build on) |
| Published or third-party size, built within 3% | 103 of 119 (86.6%) | **108 of 116 (93.1%)** |
| Published or third-party size, built over 1.3 times the real footprint | 10 | **0** |
| Any listed size (incl. the researcher's estimates), built within 3% | 248 of 292 | 283 of 296 (95.6%) |
| Any listed size, built over 1.3 times the real footprint | 26 | 0 |
| Units turned the wrong way (wide where the real one is tall) | 0 (26 in the user test, one version earlier) | 0 |
| Units with a light colour of their own or their family's | 146 | 270 |
| Converted controllers with three faceplate panels (deck, mixer, deck) | 0 | 58 |
| Units that load with a warning or error under the full rules (visible units) | 2 | 0 |
| `system.software` | maker strings cut at 28 characters | only the builder's own four chips; names kept as search words in `sw` |

### Hidden: kept in data.json with a reason, never listed (12)

- Pioneer DJ TORAIZ AS-1 (`pioneer-dj-toraiz-as-1`): a synthesiser with a touch keyboard; the builder has no keys
- Teenage Engineering TP-7 field recorder (`teenage-engineering-tp-7`): a pocket recorder with a motorised reel
- Yaeltex Custom controllers (Yaeltex Factory configurator) / Turn (`yaeltex-custom`): made to order, so there is no fixed layout to start from
- SoundSwitch Control One (`soundswitch-control-one`): a lighting remote; the research has no control counts or positions
- Denon DJ DS1 (`denon-dj-ds1`): an audio interface box with no controls
- Reloop Flux (`reloop-flux`): an audio interface box: sockets and three thru buttons
- Reloop Tape 2 (`reloop-tape-2`): a pocket recorder with one button
- Reloop Tape (`reloop-tape`): a pocket recorder with one button
- MWM Phase Essential / Phase Ultimate (`mwm-phase`): a wireless sender that sits on a record, not a control surface
- Audio Innovate Innofader Pro 2 (`audio-innovate-innofader-pro-2`): a replacement fader that lives inside another mixer
- Audio Innovate Innobender and Mini Innofader family (`audio-innovate-mini-innofader-innobender`): a replacement fader that lives inside another mixer
- Ortofon Concorde MkII (Mix, DJ, Club, Scratch, Digital) (`ortofon-concorde-mkii`): a cartridge for a tonearm, not a unit with controls

### Reclassified by a rule (what the unit is built as changed)

| Unit | Round 6 | Now | Rule |
|---|---|---|---|
| akai-apc40-mkii | addon, 0 decks, 424 x 254 | addon, 0 decks, 424 x 254 | add-on rule: the record's crossfader kept as a plain fader |
| akai-afx | addon, 0 decks, 133 x 254 | addon, 0 decks, 133 x 254 | jog rule: no jog built, the record has none |
| novation-launchpad-pro-mk3 | addon, 0 decks, 268 x 268 | addon, 0 decks, 268 x 268 | ring rule: buttons placed around the pad grid |
| novation-launchpad-x | addon, 0 decks, 241 x 241 | addon, 0 decks, 241 x 241 | ring rule: buttons placed around the pad grid |
| novation-launchpad-mini-mk3 | addon, 0 decks, 180 x 180 | addon, 0 decks, 180 x 180 | ring rule: buttons placed around the pad grid |
| novation-twitch | controller, 2 decks, 350 x 350 | controller, 2 decks, 350 x 350 | jog rule: no jog built, the record has none |
| behringer-cmd-mm-1 | addon, 0 decks, 157 x 305 | addon, 0 decks, 157 x 305 | add-on rule: the record's crossfader kept as a plain fader; strip rule: buttons in rows of one per fader |
| teenage-engineering-tx-6 | mixer, 0 decks, 315 x 217 | addon, 0 decks, 90 x 62 | pocket mixer rule: built from its own knob and fader rows, not as a club mixer |
| faderfox-dj3 | controller, 2 decks, 468 x 273 | addon, 0 decks, 216 x 105 | jog rule: no jog built, the record has none |
| electrix-tweaker | addon, 0 decks, 300 x 300 | addon, 0 decks, 300 x 300 | jog rule: no jog built, the record has none; add-on rule: the record's crossfader kept as a plain fader |
| livid-ohmrgb | addon, 0 decks, 430 x 280 | addon, 0 decks, 430 x 280 | add-on rule: the record's crossfader kept as a plain fader |
| monster-go-dj | controller, 2 decks, 480 x 230 | controller, 2 decks, 240 x 115 | fader rule: volume knobs, the record lists no channel faders |
| korg-nanokontrol2 | addon, 0 decks, 325 x 103 | addon, 0 decks, 325 x 83 | strip rule: buttons in rows of one per fader |
| akai-force | addon, 0 decks, 350 x 389 | addon, 0 decks, 350 x 389 | add-on rule: the record's crossfader kept as a plain fader |
| stanton-scs-3m-damix | controller, 2 decks, 360 x 600 | addon, 0 decks, 120 x 200 | jog rule: no jog built, the record has none; add-on rule: the record's crossfader kept as a plain fader |
| hercules-djcontrol-mix | controller, 2 decks, 340 x 200 | controller, 2 decks, 340 x 100 | fader rule: volume knobs, the record lists no channel faders |
| hercules-djcontrol-starlight | controller, 2 decks, 340 x 200 | controller, 2 decks, 340 x 100 | fader rule: volume knobs, the record lists no channel faders |
| reloop-mixtour-pro | controller, 2 decks, 296 x 310 | controller, 2 decks, 129 x 310 | jog rule: no jog built, the record has none |
| native-instruments-traktor-kontrol-s8 | controller, 2 decks, 585 x 388 | controller, 2 decks, 585 x 388 | jog rule: no jog built, the record has none |
| native-instruments-traktor-kontrol-s4-mk2 | controller, 2 decks, 500 x 322 | controller, 2 decks, 500 x 322 | screen rule: no screen inferred, loads as a controller |
| numark-dj2go2-touch | controller, 2 decks, 314 x 172 | controller, 2 decks, 314 x 86 | fader rule: volume knobs, the record lists no channel faders |
| numark-dj2go2 | controller, 2 decks, 628 x 172 | controller, 2 decks, 329 x 90 | fader rule: volume knobs, the record lists no channel faders |
| allen-heath-xone-k3 | addon, 0 decks, 135 x 358 | addon, 0 decks, 135 x 358 | jog rule: no jog built, the record has none |
| allen-heath-xone-k2 | addon, 0 decks, 135 x 358 | addon, 0 decks, 135 x 358 | jog rule: no jog built, the record has none |
| allen-heath-xone-k1 | addon, 0 decks, 135 x 358 | addon, 0 decks, 135 x 358 | jog rule: no jog built, the record has none |
| audio-innovate-innofader-pro-2 (hidden) | addon, 0 decks, 78 x 60 | addon, 0 decks, 78 x 60 | add-on rule: the record's crossfader kept as a plain fader |
| audio-innovate-mini-innofader-innobender (hidden) | addon, 0 decks, 78 x 60 | addon, 0 decks, 78 x 60 | add-on rule: the record's crossfader kept as a plain fader |
| jesse-dean-jddx2rs | addon, 0 decks, 100 x 60 | addon, 0 decks, 100 x 60 | add-on rule: the record's crossfader kept as a plain fader |
| korg-kaoss-dj--turntables-scratch | controller, 2 decks, 552 x 284 | controller, 2 decks, 307 x 158 | screen rule: no screen inferred, loads as a controller |

29 units. The rules are in tools/library/convert.mjs (search for RULE): jog, add-on, pocket mixer, ring, strip, screen, deck and section.

### Still off size (13 visible units with a listed size; * = published or third-party)

| Unit | Real | Built | Footprint | Why |
|---|---|---|---|---|
| ik-multimedia-irig-mix | 210 x 110 | 210 x 137 | x1.25 | a body this shallow has its controls side by side in one row; our strips, jogs and pads stack front to back |
| faderfox-dj3 | 180 x 105 | 216 x 105 | x1.20 | banks at their smallest pitch (faders 18 mm apart, knobs 3 mm apart) are still larger than the real, denser panel |
| reloop-spin * | 370 x 260 | 370 x 299 | x1.15 | the shortest tonearm and its rest need more depth than this portable deck has |
| vestax-handy-trax | 350 x 265 | 350 x 304 | x1.15 | the shortest tonearm and its rest need more depth than this portable deck has |
| reloop-ready * | 325 x 220 | 344 x 233 | x1.12 | at tight spacing with pocket options the parts still need this much |
| reloop-rp-7 * | 350 x 270 | 350 x 297 | x1.10 | the shortest tonearm and its rest need more depth than this portable deck has |
| numark-dj2go2 | 314 x 86 | 329 x 90 | x1.10 | a body this shallow has its controls side by side in one row; our strips, jogs and pads stack front to back |
| hercules-djcontrol-inpulse-200-mk3 * | 320 x 195 | 335 x 204 | x1.10 | at tight spacing with pocket options the parts still need this much |
| novation-dicer | 95 x 95 | 95 x 104 | x1.09 | banks at their smallest pitch (faders 18 mm apart, knobs 3 mm apart) are still larger than the real, denser panel |
| hercules-djcontrol-mix-ultra * | 315 x 174 | 333 x 174 | x1.06 | at tight spacing with pocket options the parts still need this much |
| stokyo-record-mate * | 381 x 216 | 381 x 225 | x1.04 | hand-laid file at its own size |
| rane-four * | 783 x 402 | 783.3 x 376.3 | x0.94 | hand-laid file at its own size |
| rane-performer * | 783 x 402 | 783.3 x 376 | x0.94 | hand-laid file at its own size |

### Worst 25 for likeness

Score 0 to 8 from the data alone: real size kept (2), a light colour of its own, a body that is not a plain black one-panel box, a jog with a trait of its own, pads with their own light, caps that are not the catalog default, 8 or more control groups in the research. Hand-laid units are not ranked. These are the next candidates for a hand-laid file.

| Unit | Score | Missing |
|---|---|---|
| denon-dj-dn-mc6000 | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| denon-dj-dn-sc2900 | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| numark-mixdeck-express | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| numark-mixtrack-pro-ii | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| numark-n4 | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| pioneer-dj-cdj-350 | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| pioneer-dj-cdj-850 | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| pioneer-dj-cdj-900nxs | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| pioneer-dj-cdj-tour1 | 1 | no real size in the research; light colour taken from the family; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| reloop-beatmix-2-mk2 | 1 | no real size in the research; no light colour in the record; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| reloop-beatmix-4-mk2 | 1 | no real size in the research; no light colour in the record; plain one-panel black body; jog with no trait of its own; caps at the catalog default; fewer than 8 control groups in the research |
| korg-handytraxx-play | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| numark-dj2go2 | 2 | body not at the real size; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| reloop-mixtour | 2 | no real size in the research; no light colour in the record; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| allen-heath-xone-24 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| allen-heath-xone-24c | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| alphatheta-djm-v5 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| denon-dj-dn-s3700 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| denon-dj-dn-sc3900 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| denon-dj-dn-x1600 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| denon-dj-dn-x1700 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| denon-dj-mc4000 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; pads with no colour of their own; caps at the catalog default |
| denon-dj-vl12-prime | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| headache-sound-omni | 2 | no real size in the research; no light colour in the record; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |
| numark-ns6 | 2 | no real size in the research; light colour taken from the family; plain one-panel black body; caps at the catalog default; fewer than 8 control groups in the research |

Likeness score spread over the 297 converted visible units (score 0 to 8): 0: 0, 1: 11, 2: 21, 3: 29, 4: 51, 5: 49, 6: 66, 7: 55, 8: 15.

### Decks stacked instead of beside the mixer (6)

The real body is too small for one of our deck blocks on each side of the mixer, so deck parts take the free places nearest to their research positions (`x.stk`): behringer-cmd-studio-4a, denon-dj-mc6000mk2, reloop-ready, reloop-buddy, numark-dj2go2, vestax-vci-400.

### Pictures

In the app (3D): session/shots/round7-library/ (DDJ-FLX6 and DDJ-REV5 with three panels, DDJ-800 with round jog screens and rainbow pads, Kontrol S3, Launchpad Pro with its ring, Xone:K2, TX-6). Flat top views in mm of any unit: `node tools/library/topview.mjs <id>` writes tools/library/topviews/.

### Visible units that load with a warning or error under the full rules (0)

None.

Written by tools/library/finalize.ts (after tools/library/convert.mjs, phase 2). 369 models, 184 detailed, 185 approximate, 0 failing. data.json is 568 kB. The round 5 report is kept in tools/library/coverage-before.md.

A model is **detailed** when it was laid out by hand (a flagship file), or when its real size is kept within 3%, at least 8 of its component rows were mapped to builder parts and no engine fix was needed. Everything else is approximate.

## Earlier: before and after (round 5 -> this run)

| Measure | Round 5 | Round 6 |
|---|---|---|
| Units with a published or third-party size that build at that size (within 3%) | 12 of 120 | **110 of 120 (91.7%)** |
| Units with any listed size (published, third-party or the researcher's estimate) that build at it | 19 of 303 | 286 of 303 (94.4%) |
| Units with no size in the research: sized from the closest sibling, and built at that size | 0 of 66 (fitted around a roomy arrange) | 61 of 66 |
| Bodies that had to grow | 264 | 22 |
| Median growth of the bodies that grew | width x1.11, depth x1.19 | width x1.00, depth x1.15 |
| Detailed | 19 | 184 (60 hand-laid) |
| Body height | the published overall height | the shell only: overall minus the tallest control and the feet |
| Arrangement | generic auto-arrange | each part at the free place nearest to its research position, decks matched, or hand-laid |
| data.json | 341 kB | 568 kB |

Spacing used by the fitted units: standard 63, compact 186, tight 60. 0 units could not be fitted and use the roomy auto-arrange. Distance of parts from their research positions (the positions are rough estimates of control centres, and the sanity rules move parts on purpose: decks matched, screens at the back, crossfader front centre, one mixer block): the average part of a unit ends 26 mm away (median over 260 units with position hints), the furthest part of a unit 66 mm.

Shell height by base, mm (lowest / median / highest): controller 16 / 44 / 78, mixer 22 / 86 / 110, player 55 / 88 / 110, turntable 90 / 93 / 116, add-on 10 / 28 / 60.

## Counts by category and fidelity

| Category | Base | Models | Detailed before | Detailed now | Hand-laid | Approximate | Real size kept (of units with a listed size) |
|---|---|---|---|---|---|---|---|
| controller | controller, addon | 132 | 6 | 93 | 23 | 39 | 114 of 121 |
| all-in-one | controller | 28 | 0 | 23 | 8 | 5 | 26 of 26 |
| mixer | mixer, addon | 91 | 10 | 33 | 14 | 58 | 58 of 59 |
| player | player | 21 | 1 | 8 | 4 | 13 | 14 of 14 |
| turntable | turntable, player | 37 | 0 | 18 | 5 | 19 | 26 of 30 |
| pads | addon, controller | 27 | 1 | 6 | 5 | 21 | 25 of 26 |
| effects | addon | 3 | 0 | 1 | 1 | 2 | 3 of 3 |
| modular | addon | 9 | 1 | 0 | 0 | 9 | 7 of 7 |
| other | addon | 21 | 0 | 2 | 0 | 19 | 13 of 17 |
| all | | 369 | 19 | 184 | 60 | 185 | 286 of 303 |

## Hand-laid flagship files

Merged (60): pioneer-dj-ddj-flx10, pioneer-dj-ddj-flx4, pioneer-dj-ddj-1000, pioneer-dj-ddj-400, pioneer-dj-ddj-xp2, pioneer-dj-ddj-rev7, pioneer-dj-ddj-rev1, pioneer-dj-ddj-sb3, pioneer-dj-ddj-sz, pioneer-dj-djm-a9, pioneer-dj-djm-s11, pioneer-dj-djm-s7, pioneer-dj-djm-900nxs2, pioneer-dj-djm-450, pioneer-rmx-1000, alphatheta-xdj-az, pioneer-dj-opus-quad, alphatheta-omnis-duo, pioneer-dj-xdj-rx3, pioneer-dj-xdj-xz, pioneer-dj-cdj-3000, pioneer-dj-cdj-2000nxs2, pioneer-dj-xdj-1000mk2, pioneer-dj-plx-1000, akai-apc40-mkii, akai-mpc-one, novation-launchpad-mini-mk3, ableton-push-3, teenage-engineering-tx-6, monster-go-dj, denon-dj-prime-4-plus, denon-dj-sc-live-4, denon-dj-sc6000-prime, denon-dj-x1850-prime, hercules-djcontrol-inpulse-500, hercules-djcontrol-mix, hercules-djcontrol-starlight, reloop-mixtour-pro, reloop-rp-8000-mk2, native-instruments-traktor-kontrol-s4-mk3, native-instruments-traktor-kontrol-s2-mk3, native-instruments-traktor-kontrol-z2, numark-mixtrack-platinum-fx, numark-dj2go2-touch, numark-ns7, rane-performer, rane-four, rane-one-mkii, rane-one, rane-seventy-two-mkii, rane-sixty-one, roland-dj-808, allen-heath-xone-96, allen-heath-xone-92-mk2, allen-heath-xone-92, allen-heath-xone-k2, mastersounds-radius-4v, technics-sl-1200mk7, technics-sl-1200mk2, stokyo-record-mate.

Every flagship file present passed the checks.

## Worst 25 for the next pass

Ranked by how far the body grew past the real size, then by how far parts ended from their research positions. These are the first candidates for a flagship file or a new part.

| Unit | Real size | Built | Area | Spacing | Largest move | Parts |
|---|---|---|---|---|---|---|
| audio-innovate-mini-innofader-innobender | 78 x 13 | 78 x 60 | x4.62 | compact | 0 mm | 1 |
| ortofon-concorde-mkii | 58 x 18 | 75 x 60 | x4.31 | tight | 0 mm | 2 |
| reloop-tape-2 | 103 x 14 | 103 x 60 | x4.29 | standard | 0 mm | 2 |
| reloop-tape | 103 x 14 (sibling) | 103 x 60 | x4.29 | standard | 0 mm | 3 |
| soundswitch-control-one | 78 x 26 (sibling) | 78 x 60 | x2.31 | standard | 0 mm | 1 |
| denon-dj-ds1 | 78 x 26 (sibling) | 78 x 60 | x2.31 | compact | 0 mm | 1 |
| audio-innovate-innofader-pro-2 | 78 x 26 | 78 x 60 | x2.31 | compact | 0 mm | 1 |
| reloop-ready | 325 x 220 | 344 x 233 | x1.12 | tight | 318 mm | 17 |
| reloop-buddy | 325 x 220 | 325 x 226 | x1.03 | tight | 300 mm | 18 |
| behringer-cmd-studio-4a | 430 x 300 | 430 x 300 | x1.00 | tight | 396 mm | 16 |
| denon-dj-mc6000mk2 | 460 x 254 | 460 x 254 | x1.00 | tight | 322 mm | 19 |
| vestax-vci-400 | 457 x 330 | 457 x 330 | x1.00 | tight | 398 mm | 17 |
| alphatheta-ddj-grv6 | 711 x 376 | 711 x 376 | x1.00 | compact | 631 mm | 20 |
| pioneer-dj-ddj-sr2 | 554 x 335 | 554 x 335 | x1.00 | compact | 300 mm | 22 |
| rane-twelve-mkii | 413 x 368 | 413 x 368 | x1.00 | compact | 338 mm | 6 |
| rane-twelve | 413 x 368 | 413 x 368 | x1.00 | compact | 338 mm | 5 |
| rane-seventy-two | 284 x 445 | 284 x 445 | x1.00 | compact | 340 mm | 12 |
| denon-dj-prime-4 | 728 x 497 | 728 x 497 | x1.00 | compact | 292 mm | 22 |
| numark-mixstream-pro-plus | 566 x 284 | 582 x 284 | x1.03 | tight | 251 mm | 18 |
| numark-mixstream-pro-go | 566 x 284 | 582 x 284 | x1.03 | tight | 251 mm | 18 |
| numark-mixstream-pro | 566 x 284 | 582 x 284 | x1.03 | tight | 251 mm | 18 |
| denon-dj-sc6000m-prime | 320 x 463 | 320 x 463 | x1.00 | tight | 262 mm | 8 |
| reloop-beatpad-2 | 460 x 325 | 460 x 325 | x1.00 | tight | 259 mm | 15 |
| numark-mixtrack-pro-fx | 536 x 246 | 552 x 253 | x1.06 | tight | 212 mm | 17 |
| numark-ns4fx | 597 x 274 | 597 x 274 | x1.00 | tight | 225 mm | 21 |

## The look: what is taken from the research

- Body: colour and face colour from the first finish named (black plastics are dark grey #1f1f22 / #28282c, gloss black a shade darker, never pure black); silver units get an aluminium body and a brushed or anodized face; steel and aluminium chassis from the materials line; body finish matte, satin or gloss; wooden or aluminium side cheeks; corner radius from the corner style.
- Jog: top plate colour (silver or white plates), top material (touch metal, vinyl, textured, acrylic), ring or halo and its colour when one colour is named, centre display, LED marker or logo plate, side pattern, height above the panel, tension knob, vinyl and slip buttons.
- Pads: grid, size, velocity, RGB, single colour (with the colour) or unlit, pad material (rubber, translucent, hard), light pad colour for white pads. Play and cue: button style and light colours when named.
- Knobs and faders: cap style (aluminum, slim, fat, pointer, chroma) and cap colour on channel strips, master, mic and effects; fader cap style and colour; crossfader cap and colour; tempo cap colour; browse knob cap.
- Screens: count, size and touch. Turntables: strobe, target light, platter colour, mat, tonearm shape and colour.
- Accent colour in `look`: the light colour the unit's controls name most often (270 units have one; RGB and multi-colour lights do not count, the rest keep the builder's accent). Cap, button and pad colours in `look` when most rows agree; dark legends on light bodies.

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
| knob | 552 | 463 | 87 | 2 | channel-strip (EQ) (273), master (83), channel-strip (trim) (43), channel-strip (filter) (32), knob-bank (29), fx-unit (27), jog (feel adjust) (16), mic (16), channel-strip (rotary level) (14), crossfader (curve) (9), single-knob (8) |
| button | 422 | 407 | 15 | 0 | loop (80), button-grid (64), channel-strip (cue) (52), pads (modes) (40), fx-unit (38), transport (29), platter (start/stop and speed buttons) (29), tempo (buttons) (27), hotcues (17), stems (12), jog (buttons) (10), single-button (9), deck-select (6), button-grid (around the pad grid) (3), channel-strip (FX assign) (2), button-grid (one per fader) (2), mic (1), browse (load) (1) |
| channel_fader | 207 | 206 | 1 | 0 | channel-strip (189), fader-bank (18) |
| crossfader | 201 | 200 | 0 | 1 | crossfader (191), single-fader (crossfader) (9) |
| transport_button | 175 | 175 | 0 | 0 | transport (139), platter (start/stop and speed buttons) (26), button-grid (10) |
| performance_pad | 168 | 165 | 3 | 0 | pads (131), button-grid (pads) (36), single-pad (1) |
| pitch_fader | 161 | 159 | 2 | 0 | tempo (159), single-fader (2) |
| vu_meter | 143 | 143 | 0 | 0 | channel-strip / master (meters) (142), single-meter (1) |
| browse_encoder | 131 | 131 | 0 | 0 | browse (122), single-encoder (8), encoder-bank (1) |
| jog_wheel | 127 | 127 | 0 | 0 | jog (125), single-encoder (2) |
| other | 119 | 6 | 0 | 113 | xy-pad (5), single-fader (1) |
| fx_unit | 114 | 114 | 0 | 0 | fx-unit (112), knob-bank (2) |
| screen | 91 | 90 | 1 | 0 | single-screen (28), main-display (26), deck-display (22), fx-unit (screen) (15) |
| rotary_encoder | 82 | 81 | 1 | 0 | encoder-bank (38), loop (31), single-encoder (6), browse (4), fx-unit (3) |
| switch | 70 | 70 | 0 | 0 | channel-strip (input select) (21), transport / tempo (speed and range) (20), channel-strip (crossfader assign) (15), crossfader (switches) (6), single-switch (6), tempo (range) (2) |
| mic_section | 61 | 61 | 0 | 0 | mic (61) |
| headphone_section | 58 | 58 | 0 | 0 | master (headphones) (58) |
| touch_strip | 54 | 49 | 5 | 0 | search (needle strip) (32), single-strip (22) |
| led_indicator | 41 | 0 | 0 | 41 | nothing |
| paddle_lever | 35 | 35 | 0 | 0 | fx-unit (paddles) (30), jog / tempo (direction or speed lever) (3), single-switch (2) |
| turntable_platter | 33 | 33 | 0 | 0 | platter (33) |
| tonearm | 31 | 31 | 0 | 0 | tonearm (31) |
| jog_display | 26 | 26 | 0 | 0 | jog (center screen) (26) |
| motorized_platter | 20 | 19 | 0 | 1 | jog (17), platter (2) |

Mapped = the row became a builder part or a param of one. Approximated = the part exists but with a rounded size, a nearest grid or fewer pieces than the real unit. Dropped = no builder part shows it (indicator lights, feet, covers, dust lids, batteries, and controls on add-on units that need a deck).

## Parts filled in where the research lists few or no components

- tempo assumed: 51 models
- browse knob assumed: 51 models
- play and cue assumed: 38 models
- crossfader assumed: 34 models
- jog assumed: 31 models
- screen assumed: 14 models
- controls assumed from the kind of unit: 4 models
- tonearm assumed: 4 models

## Models whose body is more than 3% away from the real size (22)

Fitting order: standard spacing when no part has to move far from its research position, then compact, then tight with smaller gaps; only when tight does not fit does the body grow (one side first, then both), and `x.gr` in data.json records by how many mm. 178 models have 8 or more mapped component rows; 6 of them are approximate only because the body grew.

- Novation Dicer (pair): real 95 x 95 mm, built at 95 x 104 mm
- Faderfox DJ3 (micromodul): real 180 x 105 mm, built at 216 x 105 mm
- IK Multimedia iRig Mix: real 210 x 110 mm, built at 210 x 137 mm
- SoundSwitch Control One: real 78 x 26 mm (from a sibling), built at 78 x 60 mm
- Denon DJ X1850 Prime: real 333 x 414 mm (from a sibling), built at 320 x 437 mm
- Denon DJ DS1: real 78 x 26 mm (from a sibling), built at 78 x 60 mm
- Hercules DJControl Inpulse 200 MK3: real 320 x 195 mm, built at 335 x 204 mm
- Hercules DJControl Mix Ultra: real 315 x 174 mm, built at 333 x 174 mm
- Reloop Ready: real 325 x 220 mm, built at 344 x 233 mm
- Reloop Spin: real 370 x 260 mm, built at 370 x 299 mm
- Reloop RP-7: real 350 x 270 mm, built at 350 x 297 mm
- Reloop Tape 2: real 103 x 14 mm, built at 103 x 60 mm
- Reloop Tape: real 103 x 14 mm (from a sibling), built at 103 x 60 mm
- Numark DJ2GO2: real 314 x 86 mm, built at 329 x 90 mm
- RANE PERFORMER: real 783 x 402 mm, built at 783.3 x 376 mm
- RANE FOUR: real 783 x 402 mm, built at 783.3 x 376.3 mm
- Vestax Handy Trax: real 350 x 265 mm, built at 350 x 304 mm
- Audio Innovate Innofader Pro 2: real 78 x 26 mm, built at 78 x 60 mm
- Audio Innovate Innobender and Mini Innofader family: real 78 x 13 mm, built at 78 x 60 mm
- Stokyo Record Mate (RM-1B): real 381 x 216 mm, built at 381 x 225 mm
- Korg handytraxx play: real 350 x 270 mm (from a sibling), built at 350 x 324 mm
- Ortofon Concorde MkII (Mix, DJ, Club, Scratch, Digital): real 58 x 18 mm, built at 75 x 60 mm

## Engine disagreements

Rules that fired as an error on a conversion that follows the research data. 4 models needed the engine's own fixes (baked into data.json). Each line: rule, headline, how many models, fixes applied, first models.

- `addon.connection` "No way to connect it": 4 models. Fixes applied: Add a USB port. For example audio-innovate-innofader-pro-2, audio-innovate-mini-innofader-innobender, jesse-dean-jddx2rs, ortofon-concorde-mkii.

### Warnings left on converted builds (not errors, listed so the rules can be checked)


### Still failing after fixes (0)

None.

## Price estimate against list price (information only)

237 models have a list price in the research. Median of our estimate divided by list price: 1.41. Our estimate is a made-to-order price, so it is expected to sit above mass-produced gear.
