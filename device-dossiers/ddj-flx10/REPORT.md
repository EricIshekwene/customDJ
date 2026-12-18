# DDJ-FLX10 dossier: what we got and what we could not (2026-12-18)

Device id `ddj-flx10`: 4-channel, 2-deck DJ controller with a static LCD in each jog (2023; a white limited edition DDJ-FLX10-W followed in 2025 with the same layout).
Verdict: every visible control on the top (162), rear (26) and front (2) is placed from the maker's own vector drawing (manual DRI1822D p.10 top, p.58 rear, p.61 front), scaled by the published width. The 3D model is built only from dossier.json. From its cameras it lines up part for part with the maker's top render, the maker's 3/4 render and a real photo.

## Got
- Manuals: operating instructions DRI1822D (current) and DRI1822A. The top panel drawing on p.10 and the rear and front drawings on p.58 and p.61 are vector paths. Also the quick start, the MIDI message list, hardware diagrams (rekordbox, Serato, djay) and firmware notes.
- Pages and photos: 175 saved files and 22 links (`raw/sources.json`). They include the maker product pages (black and white), the comparison page, the launch news, reviews, retailers, the maker's own 1792 px renders (top, 3/4, front, rear), a 2880 px rear render and real-unit photos (bonedo: 3/4, both ends, underside).
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 99 files from The DJ Hookup shop (23, including the 3300 px press renders), Guitar Center (19), Pioneer DJ Store (12), Serato Support (9), Woodbrass (8), AVL Gear (8), zZounds (6), Turntable Lab (5), MusicRadar (4) and one each from Equipboard, Musician's Friend, Newegg, Reverb and Vintage King.
- Published specs: 716 x 400.3 x 73.4 mm, 6.7 kg, jog 206 mm (comparison page), DC 12 V 1800 mA, audio figures, I/O list, software, prices (US$1,729 black, US$1,839 white).
- Top panel: 162 controls (deck_left 43, deck_right 43, mixer 66, fx 10).
  - By type: 80 buttons, 32 knobs, 16 pads, 11 LED meters, 9 switches, 4 channel faders, 2 encoders, 2 jogs, 2 tempo faders, 2 rotary switches, 1 display and 1 crossfader.
  - Position and size are tagged `drw` for all 162. Height is `photo` for 106 (silhouettes on the front and rear renders; first read on the 3300 px press renders, re-checked on the maker's 1792 px copies after those were removed) and `est` for 56 (low keys and indicators).
  - 616 prints: 297 lines (285 read from the vector paths), 219 legends, 58 grey sublabel boxes, 14 frames, 13 recesses, 7 arcs, 1 icon, 1 recess ring and 6 `brand_mark` zones that are not drawn.
- Rear: 26 controls (`drw`, checked on the rear render within 0.3 to 0.4 mm), 31 prints.
  - Connector frames with title bars.
  - Kensington slot, XLR master, RCA master 2, TRS booth, GND, 2 LINE/PHONO switches, 8 input RCAs, DMX, 2 USB-C, MIC 2 TRS, MIC 1 combo, power button, DC in and cord hook.
- Front: 2 headphone jacks (6.35 mm and 3.5 mm). Ends: no controls; logo zone, grooves and the hand-grip recess (from photos).
- Body:
  - Top face 716 x 390.68 mm, corner radius 5.7 mm, 52.9 mm above the desk.
  - Three top plates (matte decks, gloss mixer) with seams at x 245.73 and 470.27.
  - End grooves at 43.2 to 44.9 mm and 19.3 to 21.0 mm. They step to 42.0 and 24.1 mm across the mixer on the front.
  - The base slopes inward below 10.8 mm to a 10 mm inset at the feet.
  - 5 feet, 41 x 21 x 2 mm, plus side grips.
- Templates: 65 in components.json (button 32, socket 12, knob 4, switch 4, led_meter 4, and one each of encoder, jog_wheel, performance_pad, pitch_fader, channel_fader, crossfader, display, rotary_switch, cord_hook).
- Internals: function level only. The AVL Gear spare-part numbers and board photos were removed (fetched past a block) and could not be re-sourced.

## Not obtainable
- No teardown, service manual, schematic or FCC internal photos.
- No usable 3D model. Two Sketchfab models, one paid TurboSquid model and accessories are recorded as links only; nothing was downloaded or traced.
- No maker side renders. The end faces come from two real photos (bonedo 07 and 08).
- Not published: the jog display size (66.72 mm circle on the drawing) and the fader travel (channel and crossfader slots 46.4 mm, tempo slot 106.2 mm on the drawing; the printed scales span about 44.4 and 100 mm). Control heights are not published either; they were read from the render silhouettes.
- Published figures that disagree (all recorded side by side in dossier.json):
  - Weight: 6.7 kg (maker), 14.77 lb at a retailer, 8.60 kg shipping.
  - One review's spec box gives 676 x 345.7 x 68.7 mm / 7.2 kg. These are another model's figures and were not used.
  - Power: 12 V 3 A is the adapter rating (manual); the unit draws 1 800 mA.
- Estimates: heights of the low keys and indicators (56 controls), the corner feet x (the underside photo puts them about 5 mm wider than the drawing; the drawing was kept), and lit colours (they depend on mode and software).

## Checks
- Scale: the drawing body is 381.607 pt, set to the published 716 mm (1.876276 mm/pt). Against the other published sizes:
  - Depth: 390.68 mm top face + 9.16 mm cord hook = 399.84 mm against 400.3 published (-0.46 mm, -0.11 %). The published depth includes the hook.
  - Jog: drawing outlines 207.45 mm and 205.0 mm against 206 mm published (+0.7 % / -0.5 %).
  - Height: front render, feet to the tallest knob, 73.3 mm against 73.4 mm (-0.1 mm). Re-check on the maker's 1792 px front and rear renders (0.47 mm per px): overall 73.5 and 72.6 mm; our model's silhouette top sits within 1 mm of the render over 83 % (front) and 88 % (rear) of the width.
  - Maker top render (pioneerdj.com, 1792 px): 716 x 401.0 mm at 2.279 px/mm; lit keys and pads sit 0.37 mm (median) and 0.86 mm (p90) from the dossier. The first check used the 3300 px press render (since removed): 716 x 400.0 mm at 4.193 px/mm, rear positions within 0.3 to 0.4 mm of the p.58 drawing. The right deck is the left deck moved 467.12 mm (upper half) and 466.90 mm (lower half), not mirrored.
- Layout drawn back over the measuring source (`verification/overlay_manual-p10.jpg`) and over the maker top render (`verification/overlay_top-render-pioneerdj.jpg`, remade on the maker's own copy). The outlines sit on every control. Both files are private because they contain maker images.
- Cameras (`work/cam-*.json`, solved with ../tools/solve_camera.py):

  | camera | points | reprojection |
  |---|---|---|
  | maker top render (pioneerdj.com) | orthographic, framed by matching silhouettes | 716.0 x 400.6 mm against our 716.0 x 402.2 mm |
  | maker 3/4 render (pioneerdj.com) | 20 controls (pads, CUE/PLAY rings, stem keys) | 1.05 px |
  | maker front and rear renders | orthographic, framed by matching silhouettes | 2.108 px/mm |
  | real photo (bonedo 01) | 9 controls | 2.97 px |
  | real photo, with the 4 rounded body corners added | 13 | 5.23 px |

## 3D model (model/)
- `model/index.html` is built with the shared engine plus `model/extra.js` (extend hook). The page title is "In the style of a 4-channel DJ controller". It has no logos or brand names and no console errors.
- Renders: `model/renders/` has top, front, rear, left, right, hero (dpr 2), plus close-ups `closeup-jog`, `closeup-pads`, `closeup-mixer` and `closeup-mixer-top`. `model/renders/cameras/` holds the camera-matched renders.
- Comparisons (private): `model/comparisons/` has compare-* and 50/50 overlay-* files for the top, 3/4, real photo, front and rear.
- What `extra.js` draws:
  1. Jog: a 45° cone rim with 24 rounded finger pads, and a bevel ring that is bright only on its upper 2 mm (silver on the left deck, lit cyan on the right).
  2. Pads: dark tops, so only the edge glows.
  3. FX part select: the three keys as ring sectors.
  4. Rear cord hook.
  5. The sloped base below 10.8 mm, with the face prints trimmed to the straight wall.
- Fixed after looking at the comparisons:
  - Jog ring narrowed to the bright upper band, as on the front render.
  - Pads lowered from 3.0 mm (est) to 1.8 mm (photo).
  - Jog top and finger pads darkened.
  - Base chamfer added, replacing a flat recessed band.
  - Grooves moved to the measured heights, with the step across the mixer.
  - Rear frames given light title bars.
  - A duplicate channel number on the mixer removed.

## Still different
- The model is lighter than the maker renders: the mixer plate is matte dark grey, not deep gloss black with a diagonal reflection. The real photo sits between the two.
- The jog centre shows a static "00:00" ring, not the real screen UI. The printing around the screen on the hub (DECK, SYNC, MASTER) is left out.
- Pad sides are lit. On the unlit front render the pad sides are grey.
- The hand grips are drawn as dark wells on the end faces, not cut into the sloped base.
- XLR and jack contacts are plain (no gold pins). Knob grip shapes are simplified.
- Brand marks are not drawn, on purpose (front software logos, rear and end maker logos, the model name, the crossfader trademark).

## For the engine (what extra.js had to add)
- The extend hook is read too early: ES import hoisting runs main.js before the shim sets `window.__EXTEND__`. Workaround: extra.js registers itself.
- `body.measured.wall_draft_mm` turns off every face print (`if (!(meas.wall_draft_mm)) add(pl, false)`). The face planes should be trimmed to the straight wall instead. Add a base-chamfer option; this dossier records it as `body.measured.base_chamfer_mm`.
- Jog: a cone rim profile (`profile_rh`), finger pads (`grips`) and an edge ring with a bright band (`edge_ring.bright_outer_dia`).
- Pads: a dark `top` with only the edge lit (the engine draws a fully lit box).
- Ring-sector keys (`sector`), the rear `cord_hook` part (unknown face types fall back to a 6 mm socket disc), multi-line labels, and LED meters with explicit positions or pairs.
- Face `printed_text` reads `size`, while the top uses `text_size`.
- The perspective camera's near plane of 5 mm causes z-fighting for near-orthographic solved cameras (fov about 2°, 12 m away). Allow `near`/`far` in the query.
- Shared tools: `build_components.py` crashes on a `framed` style with no `cap_text`. `tools/overlay_layout.py` treats any `slot` dict as a fader slot.

## Files
- Public: dossier.json, components.json, layout-top.csv, REPORT.md, model/index.html, model/extra.js, model/renders/.
- Private: raw/, work/ (refs, camera points, compare spec), verification/, model/comparisons/.
- Scripts in tools/: build_dossier.py (writes dossier.json), p10.py / meas.py / grid.py (drawing reader), refs.py, blobs.py, zoom.py, ortho_fit.py.
