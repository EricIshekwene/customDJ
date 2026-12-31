# Pioneer DJ PLX-CRSS12 dossier: what we got and what we could not (2026-12-18)

Verdict: the second turntable and the first hybrid (analog arm plus DVS controls and performance pads) is in. The manual's part-name pages are vector drawings, so the whole top is measured on the maker's own to-scale top view (manual p15), and the front, rear and left elevations (p16-18) give the faces and heights. The 3D model is built only from the dossier. It lines up with the maker top render, a maker 3/4 render and a real top-down photo.

## Got
- Manuals (8): instruction manual DRI1842B (part names p15-21, specifications p61-62), quick start DRH1746A, addendum DRH1748B, MIDI message list, Serato DJ Pro and rekordbox hardware diagrams, update guide and firmware history.
- Diagrams (24): the vector pages extracted to SVG plus PNG (18 files: manual p15-19, quick start p1-2, both hardware diagrams) and 6 VirtualDJ manual images.
- Pages (16 saved texts): the maker product, overview and launch pages; the Serato and VirtualDJ pages; 7 reviews (Crossfader, Digital DJ Tips, DJ TechTools, DJWORX, MusicTech, Recordcase, Darkside Vinyl).
- Photos (109): 6 maker gallery renders (1792 x 1390: 3/4, angle, top, front, rear, left end), 45 maker page images, 10 Serato gallery images, and review photos (DJ TechTools 10, Digital DJ Tips 10, Recordcase 9, Crossfader 7, MusicTech 7, The DJ Hookup 5).
- Records: 157 files in `reference_files` and 12 links in `reference_links`.
- Specs (maker):
  - Size and power: 453 x 353 x 159 mm, 12.2 kg, 8 W.
  - Motor: direct drive with 3 torque settings (0.45 / 0.32 / 0.2 N-m), 0.3 s start, brake 3.5 / 1.0 / 0.5 s.
  - Playback: 33/45 rpm, pitch +-8 / 16 / 50 %, wow and flutter 0.15 %, S/N 65 dB.
  - Platter: 332 mm aluminium die-cast.
  - Tone arm: universal S-shape, gimbal bearing, static balance, 230 mm effective length, 15 mm overhang.
  - Also recorded: cartridge weight range, outputs, software list, accessories.
  - Launched 1 August 2023 at USD 1,599.
- Top panel: 38 controls, all placed on the manual p15 vector drawing (`drw`):
  - Pitch section: STEP PITCH, TEMPO RANGE, the horizontal tempo slider in its raised housing, RESET and its LED.
  - Display strip: OLED, APPLICATION, DECK/UTILITY, NEEDLE MODE.
  - Deck: target illuminator and its switch, 45, 33, START/STOP with its lit ring, MOTOR OFF and its dot.
  - Pads: SHIFT, 5-8, HOT CUE, SAMPLER and 4 outline-lit performance pads.
  - Platter: rim profile, 4 strobe rows (168 / 174 / 180 / 186 dots), slip mat, spindle, record clamp and its storage seat.
  - Tone arm: one parametric block, plus its balance weight, pressure ring, height dial and lock, anti-skating dial, lifter, arm rest, clamper and head shell.
- Prints: 75 items (pitch scale, strobe legend, key frames and labels, platter gap, arm-well rings, display strip). There are 4 `brand_mark` zones (maker logo, model name, two slip-mat logos), never drawn.
- Faces, all `drw`:
  - Front: the BRAKE slide switch in its recess.
  - Rear: power key, USB-C, SIGNAL GND, PHONO OUT R and L, all in a 4 mm I/O well with framed boxes and label bands.
  - Left end: Kensington slot and AC IN in a recess.
  - Right end: plain.
- Body:
  - Top face 353.0 x 453.0 mm, 88.25 mm above the desk.
  - Layers: a 15 mm top plate, the main body inset 1.3 mm, a set-back lower tray, and a centre plinth with a bottom chamfer.
  - Feet: 4 knurled insulators (64.8 mm) with pads and cups.
- Templates: 38 entries in `components.json`.
  - New types: target_illuminator, record_clamp, clamp_storage.
  - Reused turntable types: turntable_platter, spindle, tonearm, counterweight, stylus_pressure_ring, arm_height_ring, tonearm_lock, tonearm_dial, cue_lever, arm_rest, arm_clamp, headshell, led.
  - Engine types: 11 keys, pitch fader, display, performance pad, switch, 5 sockets, 1 terminal.

## Not obtainable
- **No underside image** of any kind. The plinth footprint and insulator centres come from the elevations (insulator y about 3 mm).
- **No right-end view** (no render, no elevation). It is modelled plain, as every 3/4 render that shows it is plain.
- **No dimension drawing.** The manual gives only W x D x H. All positions come from the to-scale part-name drawings.
- No teardown, service manual or exploded view. No FCC filing (no radio).
- No downloadable 3D model was found, and none would have been used.
- Removed at Step 0 because they were fetched past a block: 148 files and 4 link entries (zZounds 15, Reverb 14, bonedo 17, Woodbrass 10, Leisuretec 9, DJ City AU 9, Perfect Circuit 8, Vintage King 7, Musos Corner 7, audio46 7, AlphaTheta help articles and FAQ 7 and help-centre images 6, Sweelee 6, Turramusic 5, Guitar Center 4, Pioneer DJ Store 4, The DJ Shop 4, Musician's Friend 2, and one each from Music & Arts, Equipboard, Long & McQuade, CGTrader, GrabCAD, fccid and The DJ Hookup text). The list is in `raw/NOT-FOUND.md`.
  - The zZounds 2338 x 3002 top image was among them. The maker top render and the p15 drawing replaced it, and nothing measured depended on it.
- Estimates (`est`):
  - heights of keys, pads, dials and the pitch cap;
  - rear well depth (4 mm) and left recess depth (4.7 mm);
  - socket protrusion (5 mm from the well floor; the maker top render shows nothing past the top plate edge);
  - the lowered illuminator height;
  - lit colours (set by software).
- Published figures that disagree, recorded side by side in dossier.json:
  - height 159 mm vs 142.3 mm for the tallest fixed part in the front elevation (gimbal yoke), not explained;
  - standby power 0.3 W (manual) vs 0.5 W (launch page);
  - W x D order: the maker's 453 x 353 is used portrait, so our x is 353 and our y is 453;
  - manual p18 is about 7 % taller than p16/p17 and the maker side render for the same parts, so p18 is used only along the end.

## Checks
- **Top scale (p15 vector):** 1.503025 mm/pt from the outline. Width and depth agree to 0.0002 % (353/234.860 pt and 453/301.392 pt).
  - Platter circle: 332.02 mm (published 332).
  - Spindle: exactly at the centre of the platter outline.
  - Pivot to spindle: 215.0 mm (230 - 15 derived from the published figures).
  - Head shell offset: 22.0 deg.
  - Aspect: maker top render 1.2838 vs 1.2833.
- **Elevations:** p16/p17 at 0.84377 mm/pt (body 418.36 pt = 353 mm).
  - Top face: 88.25 mm above the desk (maker front render 89.3, side render 88.2).
  - Raised target illuminator: 26.9 mm above the top face, measured on the maker front render (4.904 px/mm).
- **Strobe rows** (dot counts from the maker top render by FFT): 168 / 174 / 180 / 186 dots give +7.1 / +3.4 / 0 / -3.2 % against the 180-dot row. The printed legend says +7.2 / 3.3 / 0 / -3.3.
- **Layout overlays:** the layout is drawn over the measuring source (p15) and over the maker top render (`verification/`), and sits on the controls.
- **Key check:** the top-level keys match the Reloop Ready dossier in the same order. `build_components.py` and `layout_csv.py` run clean (38 templates, 38 rows).

## 3D model (model/)
- Build command: `node engine/build.mjs dossier.json model/index.html --title "In the style of a hybrid direct-drive DJ turntable" --extend model/extra.js`.
  - No console errors in any shot.
  - No logos are drawn. Brand and model names are not in the title or description.
- `model/extra.js` draws what the engine has no type for. Everything is read from the dossier:
  - the layered body, with real recesses for the rear I/O well and the left-end AC IN pocket;
  - insulators;
  - platter, strobe rows and slip mat, with the dots lit blue on the illuminator's side;
  - spindle and record clamp (lathe profile from the front elevation);
  - the parametric tone arm (same builder as the sl-1200mk7);
  - the raised tempo-slider housing;
  - the START/STOP ring, the RESET and MOTOR OFF dots and the outline-lit pads;
  - the ribbed target illuminator;
  - face labels and a knurled SIGNAL GND nut.
- Options:
  - `?light=down` lowers the illuminator;
  - `?clamp=0` removes the clamp and `?clamp=stored` puts it on its storage seat;
  - `?arm=<deg>` swings the arm.
- Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), and close-ups of the platter with the illuminator, the pads, the pitch section (the mixer-equivalent) and the tone arm (top and 3/4).
- Solved cameras (`work/cam-*.json`, OpenCV solvePnP via `tools/solve_camera.py`). Side-by-side and 50/50 overlays are in `model/comparisons/`:
  - **maker top render**, 11 points (4 corners, START/STOP, MOTOR OFF, RESET, 4 pads), 0.38 px. The camera is near-orthographic, so this checks registration.
  - **maker 3/4 render** (gallery 1), 11 points (3 corners, START/STOP, MOTOR OFF, 4 pads, 45, clamp top), 3.96 px on 1792 px.
  - **real top-down photo** (DJ TechTools IMG_8489-2, rotated 90 deg, clamp stored, illuminator down), 16 points, 10.56 px on 3361 px (0.31 %, about 1.4 mm).
    - The worst points are the corners, START/STOP and the spindle (20-24 px), consistent with phone-lens distortion.
    - Without the corners: 4.75 px, but then the focal length is not constrained.
- Fixed after the comparisons:
  - The raised illuminator was a thin rod at 37 mm. It is now a 10.4 mm ribbed post at 26.9 mm, measured on the front render.
  - The sockets stuck out past the top plate. The rear well is now a real 4 mm recess, and the sockets protrude 5 mm.
  - A blue glow plane floated over the deck, so it was removed.
  - The pads were brightened and the slip mat lightened.
  - The SIGNAL GND terminal was a chrome post. It is now a grey knurled nut.

## Still different
- Gimbal yoke and bearing: simplified to an extruded arch. The maker's is a slimmer cast bridge with a bearing housing. The arm lift, lifter linkage and arm-base tail toward the clamp seat are simplified or left out.
- Display strip: matte. The maker's strip is gloss black, so it reads darker in the renders. The OLED shows placeholder bars, not text.
- Brand marks on the top, the slip mat and the rear are left out on purpose.
- 45 / 33 legends are centred on the caps. The real legends sit near the rear end of each cap.
- Small items not modelled: the screw beside the power key, the USB-C LED and laptop icon, and the AC IN plate screws (drawn as decals).
- The real-photo comparison shows white pad outlines (pad mode), where the model uses the four mode colours from the maker renders.

## What the engine should gain (from model/extra.js)
- Part types: turntable platter (rim lathe, strobe rows, slip mat), tone arm, spindle, record clamp (lathe profile), clamp storage seat, insulator foot, target illuminator (raised and lowered).
- Pad style `outline_lit` (a lit rim with a dark centre). A lit ring around round keys (`lit_ring`). A reversed-legend key label (a white box with dark text).
- A raised housing (escutcheon) around a horizontal fader slot.
- Face prints and controls on recessed or inset walls (a well with depth, and a per-face inset), instead of only the outer box face.
- Bugs noticed in the engine source: `sublabel_tag` prints "true"; build.mjs drops `body.front_fascia`; knob `dots: 0` still draws ticks; `envMapIntensity` is ignored.
