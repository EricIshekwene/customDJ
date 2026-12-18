# Mixtour Pro dossier (reloop-mixtour-pro): what we got and what we could not (2026-12-18)

Verdict: every visible control on the top, front, rear and left end is placed and sized. The top layout comes from the
maker's straight-down render (no vector top drawing exists), scaled by the published 129 mm width, and is confirmed on a
real photo (14 points, 0.13 mm RMS). The 3D model built only from the dossier lines up with the maker top render, a
maker 3/4 render and a real photo.

## Got
- Manuals: instruction manual (designations p.3, connections p.4 with a vector rear elevation, technical data p.7), highlights overview, signature-features sheet, USB-C/iPad note.
- Pages: maker product page and FAQ, Algoriddim, bonedo test, Digital DJ Tips (review, announcement, stores), DJ TechTools (NAMM 2024), DJ City AU.
- 59 saved files: 14 maker images (13 renders at 1800 px: top, 3/4 views, close-up, left end, front, rear; one setup image), 18 other photos (12 bonedo real-unit photos, DDT and DJ TechTools images), 13 retailer copies of maker renders (DJ City AU), 4 manuals, 9 pages, 1 diagram; 13 more links.
- Published spec table: 129 x 310 x 51 mm, 956 g; USB-C 5-20 V / 20 W minimum, 45 W power delivery; 4-out 24-bit sound card; main out 18 dBu, THD+N < 0.03 %, S/N < -100 dB; headphones 4 dBu at 32 ohm; 45 mm faders; 8 pad modes; box contents; prices (3p).
- Top panel: 56 controls (channel strips 11 + 11, mixer 6, pads 8, FX 9, transport 8, faders 3) with type, position, size, height, legend, lit colour and manual designation. 116 printed graphics re-typed from the render (lines, boxes, arcs, legends; 4 brand_mark zones left blank).
- Faces: front 2 (mono/stereo slide switch, 3.5 mm headphone jack, both in recessed wells), rear 5 (RCA R and L, two USB-C, power button), left end 1 (Kensington slot). Right end: no controls (manual p.3).
- Body: top face 129.0 x 308.8 mm, 32.2 mm above the desk, 9 mm top-plate band, end and front walls leaning in 4.3 mm, vertical rear wall, 4 feet (estimated). Materials: brushed aluminium plate, gloss acrylic FX inlay, electroplated filter and dry/wet knobs, rubber-coated transport keys, aluminium browse encoder, gold-plated RCA.
- Internals: function level only (no teardown exists).
- Templates: 28 pickable parts in components.json (3 knobs, 11 keys, 3 LED types, encoder, pad, paddle, line fader, crossfader, slide switch, 5 sockets).

## Not obtainable
- No vector top drawing: the manual's p.3 top view is a 449 px embedded raster; only its callouts are vectors.
- No underside photo anywhere (maker gallery, bonedo, DDT, DJ TechTools, DJ City): feet size and positions are estimates (about 3 mm).
- No straight-on image of the right end.
- No teardown, service manual, schematic, spare parts, FCC photos (no radio) or MIDI chart.
- No 3D model of this unit (Sketchfab search in the download run).
- Blocked sites were not bypassed (Thomann 429, zZounds 403, DJ Kit 429, Reverb 403); no file was fetched past a block, so Step 0 removed nothing.

## Checks
- Measuring source: maker top render 246959_Reloop_TP.jpg, near-orthographic (knob tops sit over their dot-ring centres). Body edges fitted to sub-pixel; 129.0 mm width = 670.67 px, 5.199 px/mm.
- Depth measures 308.8 mm against 310 published (0.4 %); recorded side by side, the model uses 308.8.
- Line-fader scale spans 45.6 mm, crossfader major ticks 45.5 mm (maker: 45 mm travel).
- Layout symmetric about x = 64.53 mm (pairs agree within 0.1 mm). Dot rings and pads re-detected in the render: 19 points, 0.11 mm RMS (0.58 px), worst 0.46 mm.
- Real photo bonedo_16 (top-down from the front): homography from 14 panel-level points (8 pads, 2 channel boxes, 4 shift-legend boxes), 0.51 px RMS at about 3.9 px/mm, i.e. 0.13 mm.
- Overlays: verification/overlay_TP.jpg (measuring source), verification/overlay_bonedo16_real.jpg (real photo), verification/layout-plain.jpg (plain drawing, public).
- Manual p.4 rear elevation (vector, scaled by the width) agrees on the top-face height (32.2 mm vs 32.06 on BA) and socket sizes; its socket heights differ (see conflicts).
- Conflicts recorded in dossier.json: depth 310 vs 308.8; height 51 vs 49.2 mm measured stack (top 32.2 + EQ knob 17.0); top-plate band 9 mm (renders) vs 6.3 mm (p.4); rear socket heights p.4 (RCA 18.7, USB-C 12.45, power 16.7 mm) vs BA render (17.0, 10.7, 15.1) vs real photo (RCA about 16.4); release year 2023 (batch list, no source) vs announced January 2024 and launched June 2024 (3p); manual socket numbers on p.4/p.5 run one lower than the p.3 designations (master out 26 vs 27, USB-C 27/28 vs 28/29).

## 3D model (model/)
Built from dossier.json by the shared engine plus model/extra.js (vertical rear wall with the rear print and sockets moved onto it, gloss acrylic inlay, rocker FX paddles, electroplated filter and dry/wet knobs, chrome rings and bezels, wedge line-fader caps, horizontal Kensington slot, brushed grain, fader caps at the rendered positions). No downloaded model, no logos; page title "In the style of a compact 4-channel DJ controller". No console errors.
Renders (model/renders/): top, front, rear, left, right, hero (dpr 2), closeup-pads, closeup-mixer, closeup-fx-faders, and cam-top / cam-angle / cam-real from the solved cameras.
Cameras (model/comparisons/, side by side plus 50/50 overlays):
- cam-top: maker top render, orthographic scale + offset only (5.199 px/mm), 0.58 px / 0.11 mm RMS on 19 points; residual depth error 1.2 mm against the published 310 mm.
- cam-angle: maker 3/4 render PP, solvePnP on 19 points (7 pads, 8 transport keys, 2 channel boxes, headphone icon, crossfader slot end), 3.12 px mean on a 1000 px image; the lit key centroids pull about 4 px toward the viewer.
- cam-real: real photo bonedo_16, solvePnP on 14 points, 1.35 px mean on a 1600 px image.

## Still different
- Knob dot rings span about 300 degrees on the unit; the engine draws 270.
- The engine has no mode icon (square with a diagonal): MODE caps and pad/deck legends show no icon or a plain frame. The Neural Mix amber ring is drawn as a small lit cap.
- Browse encoder, dry/wet, key and pad heights are estimates (1 to 2.5 mm); the browse legend ring (BACK box, SEEK) is approximated.
- Lit colours follow the maker top render (blue transport, RGB pads); the real unit shows software colours and unlit white pads.
- Fader caps sit where the maker render shows them; the real photos show other positions. The render's crossfader cap seems to overhang the front edge; the model keeps it inside.
- Feet are estimates (no underside image); the right end is plain (no image).
- Overall height 49.2 vs 51 mm published.
