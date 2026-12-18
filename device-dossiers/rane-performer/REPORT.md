# Rane Performer dossier: what we got and what we could not (2026-12-18)

Verdict: every visible top, front and rear control is placed from the maker's own to-scale vector drawings (user guide v1.5 pages 6, 19, 22 and 23), joined into one unit on the straight-on maker top render. The 3D model is built only from the dossier. Its cameras were solved from six reference images (maker top, maker 3/4, a real review photo and three of Eric's photos), and it lines up with all six at 0.5 to 2.5 px.

## Got
- **Manuals:** user guide v1.3, v1.4 and v1.5. v1.5 has the vector drawings: deck top (p6), mixer top (p19), front (p22), rear (p23). It also has the spec table (p48-50) and box contents (p4). Also saved: 2 firmware release-note PDFs, the Serato quick-start and 12 maker support articles (FAQ included).
- **Pages:** rane.com product and downloads pages, plus the Serato and VirtualDJ pages. 6 reviews (bonedo test and news, Crossfader, Digital DJ Tips, The DJ Hookup, gearnews). 5 retailers (Gear4music, Guitar Center, Musician's Friend, Thomann, zZounds), plus Instrumental Parts for spare parts.
- **Files:** 199 reference files and 68 more links in dossier.json, taken from raw/sources.json plus Eric's 4 photos. Notes on entries copied from the FOUR folder are rewritten for this unit. The files used for measuring carry a `used_for` field.
- **Spec table:** 783.3 x 402.3 x 109.7 mm and 12.8 kg (with platters). IEC mains, 100-240 V, 150 W. 24-bit / 48 kHz Cirrus Logic converters, with dynamic range, mic, line, phono, output and headphone figures. 16 pads and 9 OLEDs. Two 3.5 in 320 x 240 platter LCDs. MagFour crossfader, 4 Precision Feel channel faders, 29 Main FX plus 4 Channel FX. Box contents. Prices: USD 1,999 release (DJ Hookup, bonedo news), GBP 1,999 and EUR 2,299 (Crossfader), EUR 2,298 (bonedo test), USD 1,899 later street price.
- **Top panel:** 155 controls (left deck 42, mixer 71, right deck 42), all positioned `drw`. Heights are `est` except the platter and the faders (`photo`, from the front render). Each control has type, size, cap style, lit colour, legend and shift legend (red), and a manual callout number.
  - The right deck is the left plate moved 505.05 mm, not mirrored, as on the unit.
  - 106 printed items: raised insets, frames with titles, the STEMS box and frame, stem-link lines and icons, Channel FX arcs, long fader tick lines, dB scale, channel numbers, the fader plate with its 5 screws, and recess rings.
  - 5 `brand_mark` zones: maker logo, partner logo, fader badge, crossfader badge, model name.
- **Front:** 15 controls (MIC 2 group, 4 crossfader-assign slides, contour, tension knob in the lip recess, cue mix and level, split cue, 1/4 in and 1/8 in phones). Also frames, the recess under the lip, and 2 brand-mark zones.
- **Rear:** 21 controls (power, IEC, fan grille, USB A and B, main XLR and RCA, mono switch, booth 1/4 in, CH3/CH4 RCA with line/phono switches, ground post, 2 mic combo inputs). Also 2 brand-mark zones.
- **Ends:** no controls; groove and bumper description, plus a logo zone.
- **Body:** top face 783.3 x 376.9 mm, 90.5 mm above the desk. Deck plates 278.25 mm wide, mixer 226.56 mm, seam to the fader plate at y 232.9 mm.
  - The fader-plate lip overhangs the front by 7.4 mm, with chamfered ends.
  - End caps 20.1 mm thick, with front bumpers 15 mm wide standing 14.4 mm proud and set 3.9 mm in from the ends.
  - 4 round feet, 69 mm across and 23.3 mm tall, at x 61.5 / 721.8 and y 52.5 / 322.
  - Materials and colours for every part family.
- **Platter (drawing p6):**
  - Outer diameter 217.2 mm, with four rows of dots (r 97.4 / 100.3 / 103.6 / 107.0, 90 spokes).
  - Bright bevel ring from 178 to 192.3 mm.
  - 7 in acrylic disc 176.9 mm, grooves from 105.7 mm out.
  - Fixed hub 93 mm with a portrait 52.7 x 70.2 mm screen.
- **Internals:** part list only, from Instrumental Parts (Performer category). Board numbers for the top mixer, left and right platter, rear, 3.5 in screen and pad boards. DD motor MDDD2AYAH01, platter module, acrylic disc, slip rings, TFT panel, joystick and knobs. Photos of 8 of the parts saved. Also the maker photo with the fader plate removed.
- **Templates:** 50 pickable parts in components.json:
  - 8 keys, 10 knobs, 3 encoders, 6 switches, 1 rotary switch;
  - platter, pad, pitch, channel and cross faders, paddle, joystick, 2 displays, 2 meters;
  - 10 sockets and the ground terminal.
- **Layout files:** layout-top.csv (155 rows) and verification/layout-plain.jpg (no maker image under it).

## Not obtainable
- **Repair and design documents:** no teardown, service manual, schematic or exploded view. Internals are a part list. No FCC ID (no radio). No MIDI chart, only the Serato and VirtualDJ mapping descriptions.
- **Views:** no straight-on left or right end view. The end caps come from the top render, the front drawing and 3/4 images. The underside is a single 800 px photo, so foot y positions are +-4 mm.
- **Platter:** no dimension drawing of the platter, disc or slip rings. All of it is measured on drawing p6.
- **Sizes:** no published sizes for keys, knobs, pads or faders, except bonedo's 50 mm faders and 10 cm pitch. The first run's 27 x 20 mm pads is not in the saved bonedo text and was dropped.
- **Heights:** key, pad and knob heights are estimates (+-1.5 mm). Channel fader travel is 45 mm (est): the printed scale spans 40.5 mm and bonedo says 50 mm.
- **3D model:** the only existing model (Sketchfab, view-only) was not downloaded or used.
- **Retailers:** Sweetwater, B&H, Adorama, Music Store, Full Compass, Musik Produktiv and Juno were blocked by bot checks and not bypassed (first run).
- **Removed on 2026-12-18:** the Alto, Newegg and Reverb page texts, which came through a headless load after those sites refused plain requests (listed in raw/NOT-FOUND.md). No value, camera or comparison used them, so nothing had to be redone.
- **Published numbers that disagree** (all recorded in dossier.json):
  - Size: 783 x 402 x 110 (maker), 783 x 402 x 109 (bonedo), 780 x 394 x 109 (Thomann), 783 x 393 x 109 (Digital DJ Tips), 780.2 x 402.3 x 103.6 (Gear4music).
  - Depth: 402.3 mm = 376.9 mm top face + 14.4 mm bumpers + about 11 mm of rear connectors.
  - Platter screen: guide p6 says "2 in"; the spec table, FAQ and spare part say 3.5 in. The drawing gives 52.7 x 70.2 mm, which fits 3.5 in 4:3.
  - Booth outputs: the spec table heads them "XLR"; the connector list, drawing and photos show 1/4 in TRS.
  - Platter size: 7 in (maker) vs 8.5 in platter with a 7 in disc (bonedo). The drawing gives 217.2 mm and 176.9 mm, so both are right.
  - Weight: 12.79 kg (rane.com, Gear4music), 12.8 kg including platters (guide and most retailers), "knapp 13 kg" (bonedo).
  - Pad modes: 9 per deck (spec table), 10 (rane.com feature text), 8 (Serato quick-start).

## Checks
- **Scale.**
  - Width 783.3 mm (published) scales the top render to 2.0083 px/mm.
  - Deck drawing scaled by the render deck width gives 377.0 mm deep, against 376.9 mm on the render (0.03 %).
  - Mixer drawing scaled by its render width puts the deck front at 376.95 mm and the lip at 384.3 mm, against 383.9 mm on the render (0.1 %).
  - Pitch scale 100.2 mm against bonedo's 10 cm (0.2 %).
  - Platter 217.2 mm against 8.5 in (215.9 mm, +0.6 %); disc 176.9 mm against 7 in (-0.5 %).
  - Screen 52.7 x 70.2 mm against 3.5 in 4:3 (-1.2 %).
- **Layout drawn back:** over the measuring drawings (verification/overlay-p6-deck-drawing.jpg, overlay-p19-mixer-drawing.jpg) and over the maker top render (overlay-top-render.jpg).
- **Join check:** 87 lit key and pad centres found in the maker top render are within 0.57 mm of the dossier on average (median 0.47 mm, worst 1.6 mm). The right deck sits 0.26 mm further right than the left (verification/join-check.json).
- **Solved cameras** (OpenCV solvePnP on auto-found key and pad centres, work/cameras.json):

  | Camera | Points | Reprojection | Silhouette IoU / median edge error |
  | --- | --- | --- | --- |
  | Maker top render | 87 | 0.75 px | 0.985 / 1.9 px |
  | Maker 3/4 front-left render (note 1) | 59 | 2.53 px | 0.965 / 5.2 px |
  | Real review photo, top (bonedo; note 2) | 83 | 1.37 px | n/a |
  | Eric's 3/4 front-left | 76 | 1.28 px | 0.987 / 1.4 px |
  | Eric's top (note 3) | 87 | 0.52 px | 0.983 / 1.9 px |
  | Eric's front | 70 | 2.30 px | 0.981 / 1.9 px |

  1. 5 points over 8 px dropped: thick lit pads seen from the side bias the centroids.
  2. 1 point dropped: the slip key's blob picked up its legend.
  3. Focal capped at 12 x the image width so the camera stays inside the viewer's far plane (0.51 px uncapped).
- **Pad height:** tested 3, 5 and 7 mm against both 3/4 views; 3 mm fits best.
- **Page check:** no console errors in any render. No maker, partner or model names anywhere in model/index.html.

## 3D model (model/)
- **Build:** shared engine plus model/extra.js, title "In the style of a 4-channel DJ controller with motorised platters". No downloaded model, no traced texture, no logos.
- **Renders (model/renders/):** top, front, rear, left, right, hero (dpr 2), and close-ups of the platter, pads, mixer (top) and mixer (angle).
- **Comparisons (model/comparisons/):** side-by-side and 50/50 overlays for all six cameras.
- **extra.js:** needed for four things the engine cannot draw:
  1. the motorised platter (dark wall, bright edge, 4 x 90 dot rows, bevel ring, grooved disc, fixed hub, portrait screen with our own generic deck UI; the engine platter adds a spindle and has only round screens);
  2. the fader-plate lip;
  3. inset end-cap bumpers;
  4. dark fader-plate screws.

  It also turns the screen lenses into black glass and adds a rear fill light, since the rear face otherwise renders near black.
- **Engine should gain:**
  - **Bug, `--extend` ignored:** build.mjs sets `window.__EXTEND__` after its imports have run, so main.js has already read the empty hook. extra.js sets the hook itself as a workaround.
  - **Bug, unlit LED colours:** every unlit LED takes the first LED's colour, because the `K.solid` cache key is a THREE.Color, not a hex string.
  - **Bug, printed_lines:** `printed_lines` with only `y_list` crashes unless `y` is set.
  - **Platter options:** rectangular (portrait) screen, no-spindle option, dot rows on the platter top, bevel ring, dark wall.
  - **Body and print options:** `body.front_lip` overhang polygon; `cheeks.front_bumper.inset_mm`; screw colour; full-length fader tick lines; seams drawn on the front and rear faces; a rear fill light.
  - **Material and legend fixes:** a black-glass lens option (the clearcoat lens reads grey from above); lit rect keys with dark cap text (today the overlay darkens the whole key).

## Still different
- **Logos and badges:** left blank on purpose (maker and partner logos, fader badges, model name), and so are the ACAPELLA / INSTRUMENTAL cap texts.
- **Screens:** show our own generic UI, not the partner software.
- **Maker 3/4 view:** the lower edge is 5-13 px off. All solve points lie on the top face, so focal and height are loosely tied. Eric's 3/4 from a similar angle fits at 1.4 px median.
- **End caps:**
  - modelled as a plate with 4 full-length ribs; the real caps have two groove groups around the logo, three screws, and a chamfered bumper top;
  - the fan grille is a plain round opening, not a square frame with spokes.
- **Heights (estimated):** platter stack 9.5 mm band, disc from 13.2 to 17.4 mm. Pad, key and knob heights.
- **Meter LEDs:** render reddish when unlit (engine bug above).
- **Lit colours:** come from the maker render; on the unit, software sets them.
- **Platter dots:** drawn in straight radial rows per the drawing; the maker render shows them slightly staggered.
