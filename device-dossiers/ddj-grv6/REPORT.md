# DDJ-GRV6 dossier: what we got and what we could not (2026-12-18)

Device id `ddj-grv6`: 4-channel, 2-deck DJ controller with a "Groove Circuit" drum section on a raised rear strip above each deck (2024, announced 8 October 2024). There are no variants: it comes in one colour (black), and no limited or white edition was found.
Verdict: every visible control on the top (140), rear (12) and front (5) is placed from the maker's own vector drawing (manual DRI1927A p.9 top, p.51 rear, p.53 front). The drawing is scaled by the published width. The 3D model is built only from dossier.json. From three solved cameras it lines up part for part with the maker's top render, the maker's 3/4 render and a real review photo.

## Got
- Manuals:
  - Operating instructions DRI1927A, 174 pp. This is the only revision; B to E return 404. The top, rear and front drawings on p.9, p.51 and p.53 are vector paths.
  - The maker's service manual (right-to-repair page): disassembly on p.8-9, exploded views and parts list on p.16-17.
  - The MIDI message list, and the Serato and djay hardware diagrams.
- Pages and photos: 188 entries in `raw/sources.json`, 155 saved files and 33 links. They include:
  - The maker product page, comparison page, launch news and quick-start page.
  - 3300 px press renders (top, 3/4, front-angle, front, rear).
  - Reviews (bonedo with 14 real-unit photos, Digital DJ Tips, Crossfader, MusicRadar, DJ TechTools, Mixdown, DJ Life) and retailer pages.
- Published specs:
  - Size and weight: 711.4 x 375.9 x 75.7 mm, 4.6 kg. Jog 206 mm (static, electrostatic touch, LED jog display).
  - Power: DC 9 V 3 A over USB PD, or 5 V 1.5 A bus power.
  - Audio: 48 kHz / 24 bit. Also the I/O list, the software (rekordbox, Serato DJ Pro, djay) and the pad modes.
  - Prices: US$899, GBP 719 and EUR 919, all from retailers (`3p`).
- Top panel: 140 controls (mixer 37, deck_left 30, deck_right 30, fx 12, groove_left 11, groove_right 11, browse 9).
  - By type: 81 buttons, 25 knobs, 16 pads, 5 LED meters, 4 channel faders, 2 paddle levers, 2 jogs, 2 tempo faders, 1 encoder, 1 crossfader and 1 rotary switch.
  - Position and size are tagged `drw` for all 140. Height is `photo` for 31 (silhouettes on the front and rear renders) and `est` for 109 (keys, pads and fader caps).
  - The 31 controls on the raised strip (both Groove Circuit sections and the browse section) carry `base_z` 6.9 mm.
  - 426 prints:
    - 247 lines (223 read from the vector paths)
    - 146 legends
    - 12 arcs
    - 8 grey sublabel boxes
    - 6 frames
    - 5 recesses
    - 2 `brand_mark` zones that are not drawn
- The right deck is the left deck moved 446.7 to 447.3 mm to the right, not mirrored.
- Rear: 12 controls (`drw`), 61 prints. They are the Kensington slot, 2 USB-C (power and device), the Android MONO/STEREO switch, BOOTH RCA, MASTER 2 RCA, MASTER 1 balanced 6.35 mm jacks, MIC ATT knob and MIC jack. The prints include the stepped parting line and 2 brand zones.
- Front: 5 controls (`drw`): 6.35 mm and 3.5 mm phones jacks, plus the headphone LEVEL, headphone MIX and MIC LEVEL knobs. The 3 knobs stand 7.6 mm proud of the face. The 3 brand zones (a headphone icon and two partner logos) are not drawn. End faces: no controls; a parting line at 33.2 mm (est).
- Body:
  - Top face 711.4 x 364.89 mm, corner radius 5.9 mm. Deck and mixer surface 49.3 mm above the desk.
  - Raised rear strip from y 0 to 44.21 mm, 56.2 mm high, with a sloped band down to the decks at y 53.59.
  - Base walls straight to 12.3 mm, then sloping in to an 11 mm inset at the feet.
  - Feet 2 mm, five of them (x from the front render and rear drawing, depth estimated). Plate seams at x 263.84 and 447.54.
- Templates: 53 in components.json (button 30, socket 7, knob 5, led_meter 2, and one each of paddle_lever, performance_pad, jog_wheel, pitch_fader, encoder, channel_fader, crossfader, rotary_switch, switch).
- Internals: function level, plus the service manual knob part numbers (A to I, 29 top knobs + 5 slider knobs + 3 front knobs) and the exterior and packing part numbers.

## Not obtainable
- No maker side or underside views, and no underside photo anywhere. The end faces come from the front and rear renders and drawings. The feet depth positions are estimates.
- No teardown, PCB photos or FCC internal photos (the unit has no radio). Internals are the service manual lists only.
- No 3D model of this unit exists as a free download (Sketchfab, GrabCAD, Thingiverse, CGTrader, TurboSquid searched). Nothing was downloaded, imported or traced.
- Not published, so read from the drawing:
  - Fader lengths: channel 38.8 mm and crossfader 39.8 mm between end marks, tempo 60 mm.
  - Pad size 20.8 x 11.9 mm.
  - Control heights. Keys, pads and fader caps are estimated.
- Seven photos on The DJ Hookup did not load: GET returned an empty reply. They were not retrieved or worked around.
- Step 0 (fetched past a block): 30 files and 1 URL record removed and never used. Sites: zZounds 6, Perfect Circuit 6, Swee Lee 4, Reverb 4, Turntable Lab 2, DJ Kit 2, Pioneer DJ Store 2, JB Hi-Fi 1, Selfridges 1, AVLGEAR 1 (+ URL record), Bax 1. The list is in `raw/NOT-FOUND.md`.
- Published figures that disagree (recorded side by side in dossier.json):
  - Weight: 4.6 kg (maker). Retailers give 10.14 lb (the same mass) and 14.9 lb shipping.
  - Depth: 375.9 mm is the maximum size, including the jacks and front knobs.
  - Audio: 48 kHz / 24 bit in the manual, against "44.1k/48k/24bit/16bit" on the maker comparison page.

## Checks
- Scale: the drawing body is 354.66 pt, set to the published 711.4 mm (2.005865 mm/pt). Against the other published sizes:
  - Depth: 364.89 top face + 4.09 rear jacks + 7.62 front knobs = 376.60 mm against 375.9 mm (+0.70 mm, +0.19 %).
  - Jog: drawing outlines 207.07 and 204.38 mm against 206 mm (+0.5 % / -0.8 %).
  - Height: front render, feet to the GAIN knob tops, 75.65 mm against 75.7 mm.
  - Maker top render: 4.217 px/mm, overall depth 376.1 mm.
  - The front drawing's heights read 1.6 % high, so they are scaled by 0.9847. The rear drawing agrees with the rear render (56.0 against 56.2 mm).
- Layout drawn back over the measuring source (`verification/overlay_manual-p9.jpg`), the maker top render (`verification/overlay_maker-cgi-top.jpg`) and the bonedo review photo (`verification/overlay_photo-bonedo01.jpg`). The outlines sit on the controls. On the photo, the controls on the raised strip are offset slightly, as expected from the perspective. These files are private because they contain maker or press images.
- Cameras (`work/cam-*.json`, solved with ../tools/solve_camera.py and tools/ortho_fit.py):

  | camera | points | reprojection |
  |---|---|---|
  | maker top render, orthographic fit (used for the comparison) | 22 controls | 2.26 px RMS (0.54 mm), max 5.24 px (1.24 mm), 4.2192 px/mm |
  | maker 3/4 render (3300 x 2088) | 24 (20 controls + 4 strip points given as xyz) | 2.88 px, focal 4483 px |
  | real photo (bonedo 01) | 22 (16 controls + 6 strip points given as xyz) | 2.76 px |

## 3D model (model/)
- `model/index.html` is built with the shared engine plus `model/extra.js` (extend hook). The page title is "In the style of a 4-channel DJ controller". It has no logos or brand names and no console errors.
- Renders:
  - `model/renders/`: top, front, rear, left, right, hero, plus close-ups `closeup-jog`, `closeup-pads`, `closeup-mixer` and `closeup-groove`.
  - `model/renders/cameras/`: the camera-matched renders.
- Comparisons (private): `model/comparisons/` has compare-* and 50/50 overlay-* files for top, angle (maker 3/4) and photo.
- What `extra.js` draws:
  1. The raised rear strip: a 6.9 mm block carrying the top print, plus the sloped band and its end triangles.
  2. The sloped base below 12.3 mm, with the face prints trimmed to the straight wall.
  3. Jogs: platter, bevel and 45° rim with 24 finger pads, plus a hub print (72 ticks and a red marker).
  4. Lit parts: lit strips on pads and keys, lit rings, centre LEDs and orange knob pointers. Rubber keys get their colour.
  5. The selector's 4-segment bezel and a metal ring at its top edge.
  6. Beat-indicator legends.
- Fixed after looking at the comparisons:
  - Jog marker turned to -120° to match the maker renders.
  - Sloped band changed from silver to dark matte.
  - Deck and mixer plates, jog top, rim, finger pads and hub ticks darkened.
  - Metal ring added on the selector.
  - Stray letter strokes removed from the GROOVE CIRCUIT title.

## Still different
- The model is still lighter than the maker renders: deck grey level 61 against 34 to 42. The real photo sits between the two.
- Jog finger pads are flat slabs. The maker rim has deep scalloped dimples with small three-dot studs.
- The jog hub shows a printed tick ring. The real hub is an LED display, and its ticks are not visible when unlit in the photo.
- The sloped band is dark matte. On the maker's front render it catches the light.
- Legends use the engine's condensed bold font, which is heavier than the maker's. The LOAD keys' red deck numbers are printed in one colour. The Beat FX display is drawn as LED legends.
- Knob grip shapes and jacks are simplified. The Serato overlay sheet is not modelled.
- Brand marks are not drawn, on purpose: the browse-panel maker logo, the model name, 2 rear logos, and the front headphone icon and partner logos.

## For the engine (what extra.js had to add)
- A stepped top: a raised strip with a sloped front face. `base_z` already lifts the controls, but the body is one flat box.
- A base chamfer (`body.measured.base_chamfer_mm`), with face prints trimmed to the straight wall.
- Jog:
  - A cone rim profile (`profile_rh`).
  - Finger pads (`grips`).
  - A hub print (`hub.ticks`, `hub.marker`).
- Lit parts and colours: `lit_strip`, `lit_ring`, `centre_led`, `cap_color` for rubber keys, and `pointer_color` for knob pointers.
- Encoder parts: a segmented `boss` bezel and a `top_ring`.
- LED meters: per-LED text legends.
- The extend hook is read too early. Workaround: extra.js registers itself on `window.__EXTEND__`.
- Shared tools: solve_camera.py's `"at": "cap"` uses TOP + h and ignores `base_z`. Controls on the raised strip had to be given as xyz points.

## Files
- Public: dossier.json, components.json, layout-top.csv, REPORT.md, model/index.html, model/extra.js, model/renders/.
- Private: raw/, work/ (refs, camera points, compare spec), verification/, model/comparisons/.
- Scripts in tools/:
  - build_dossier.py: writes dossier.json.
  - sheet.py, meas.py, glyphs.py, face_profile.py, face_meas.py: drawing readers.
  - render_page.py, grid.py, cgi_sample.py: image helpers.
  - find_points.py, ortho_fit.py, project.py: cameras.
  - step0_remove.py: Step 0.
