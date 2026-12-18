# Reloop RP-8000 MK2 dossier: what we got and what we could not (2026-12-18)

Verdict: the second turntable is in, and the first with performance pads. The operating instructions contain a clean vector top drawing and rear elevation (p9 EN, p3 DE), so every top control is measured on that drawing (`drw`). The scale comes from the published width, and parts land on round CAD sizes at that scale. The layout is checked against three maker top renders. The 3D model is built only from the dossier. It lines up with a maker top render, a maker front 3/4 render and a real review photo. The platter, tone arm, feet, rear well and small parts are drawn by `model/extra.js`, from parameters stored in the dossier.

## Got
- Sources: 132 entries in `raw/sources.json` after Step 0. 117 saved files are listed in `reference_files` and 15 more links in `reference_links`.
- Manuals:
  - current operating instructions 238668 (vector drawing p9, specs p12), plus an earlier Wayback revision of the same PDF;
  - Platter Play guide, KR test sheet and firmware update instructions;
  - Serato quick-start;
  - the MK1 manual, kept as a predecessor reference only.
- Renders and photos:
  - Maker renders: 13 at 1800 px (AB1-9, BA, FR, PP, TP) and 7 Serato renders.
  - Real-unit photos: 16 from bonedo, plus Digital DJ Tips, DJ TechTools and retailer photos (Thomann underside, Guitar Center, Henley).
  - Diagrams: VirtualDJ hardware and rear diagrams.
- Specs (maker unless noted): 458 x 354 x 144.6 mm, 11.8 kg, 17 W.
  - Motor and drive: 16-pole 3-phase brushless motor; 33/45/78 rpm; torque 2.8-4.5 kg/cm; brake 0.2-6 s.
  - Pitch: +-8 / 16 / 50 % at 0.02 %.
  - Platter: 332 mm die-cast, about 1.5 kg.
  - Tone arm: S-shaped, static balance, 230 mm effective length, 15 mm overhang, 22 deg offset, 0-4 g stylus pressure, 0-6 mm height, 0-3 g anti-skating.
  - Controls and I/O: 8 RGB pads, a 4-digit LC display, USB MIDI, and TT LINK.
  - Launch (`3p`): January 2019 (Digital DJ Tips). Price at launch 599.99 EUR / 699.99 USD / 525 GBP (DJ TechTools).
- Top panel: 38 controls (37 `drw`, 1 `photo`).
  - Deck: platter (4 strobe rows of 168 / 174 / 180 / 186 dots), spindle, MOTOR knob with platter light, START/STOP, REVERSE, 33, 45, stylus light.
  - Performance: 4 mode keys, NAV push encoder, 8 pads.
  - Tone arm: one parametric block (pivot, tube path, SME collar, rear stub, counterweight and scale ring, gimbal yoke, base ring, platform). It is listed with its counterweight, pressure scale, height ring, ring lock, anti-skating wheel, cue lever and rest.
  - Pitch section: TORQUE and BRAKE dials, LCD, +-8 and +-16 keys, RESET key, RESET LED, pitch fader (100 mm travel, escutcheon, scale).
- Prints: 51 items, including 3 top `brand_mark` zones (partner logo, model line, slipmat logo) that are never drawn.
- Rear panel: 9 parts on the vector rear elevation (`drw`): PHONO OUT L/R, LINE OUT L/R, GND screw, TT LINK (USB-A), USB-B, POWER rocker and a figure-8 AC inlet.
  - The open-bottom connection well and the two cover-mount pockets are measured from the same elevation.
  - The front face is plain. The left and right faces carry embossed logo panels (brand marks).
- Body (all `drw`):
  - top face 86.0 mm above the desk;
  - 15 mm top plate (z 71-86) over a drafted lower body (inset 0.5 -> 2.7 -> 8.4 mm);
  - four 67 mm two-tier damper feet, 28 mm tall;
  - bottom plate and damper pad. Their y extents come from the underside photo (`est`).
- Templates: 30 entries in `components.json`.
  - New since the SL-1200MK7: mode keys with rotated legends and boxed sub-legends, the RGB pad column, the segment LCD, the USB-A/B pair and the rocker switch.

## Not obtainable
- **No side elevation and no heights for parts above the top face.**
  - The rear elevation stops at the top plate, because the top view is drawn over that area.
  - Platter, spindle, stylus-light and arm heights are estimates: from the nearly level maker rear render (BA), then checked with the solved cameras.
- **No head shell.** It is not supplied and not drawn by the maker, so the model ends the arm at the SME collar.
- **No underside render.** The feet y positions and the plate and pad extents come from one angled underside photo (Thomann), about 4 mm.
- **No depth for the rear well or the cover pockets** (25 and 10 mm, `est`).
- **No teardown or service manual.**
- **Blocked or walled sites, not used:** amazona, Full Compass, Reverb and others (see `raw/NOT-FOUND.md`).

## Checks
- Vector drawing p9, scaled by the 458 mm width (0.979612 mm/pt):
  - depth 353.0 mm (published 354, -0.28 %);
  - platter 332.0 mm (published 332, 0.0 %);
  - pivot to spindle 215.0 mm (230 - 15 = 215, 0.0 %);
  - pitch scale 100.0 mm (bonedo: "10 cm lange Bahn");
  - circles are round, so x and y share one scale.
- Strobe dot counts give +7.1 / +3.4 / 0 / -3.2 %, against the printed +7.2 / +3.3 / 0 / -3.3.
- Overlays (`verification/`):
  - The layout is drawn on the manual drawing (`overlay-manual-p9.jpg`), the Serato top render, the maker TP render and the Guitar Center top render, and sits on the controls.
  - The plain drawing is `layout-plain.png`.
  - Top renders scaled by the width give a depth of 351.6-352.2 mm, so the renders are about 1 mm shallower than the drawing.
- Heights from the solved cameras:
  - The spindle tip is 34.5 mm above the top face (FR 34.5-35, bonedo 34.5).
  - The stylus light post is 36 mm (both cameras).
  - The first estimates were 30 and 42 mm; they are corrected in the dossier.
- Recorded side by side:
  - motor type (maker "16-pole 3-phase brushless" vs manual "brushless DC");
  - order of the dimensions;
  - slipmat ring radius (drawing r 135.7-137.9 vs renders r 138.7-141.3; the renders are used);
  - connections (the maker list omits TT LINK);
  - Product London's torque figure, which belongs to another model (not used).

## 3D model (model/)
- Built with `node engine/build.mjs dossier.json model/index.html --title "In the style of a hybrid DJ turntable with performance pads" --extend model/extra.js`. No console errors.
- Look: black unit, powered on, as in the maker renders:
  - cue-colour pads, the CUE mode key framed red;
  - white platter light lighting a sector of strobe dots;
  - LCD "0.00", green RESET LED.
  - `?lights=0` gives the unpowered look. `?arm=<deg>` swings the arm.
- Renders in `model/renders/`:
  - top, front, rear, left, right, hero (`dpr=2`);
  - close-ups: platter, pads, pitch section (the mixer-equivalent), tone arm, rear well.
- Solved cameras (in `work/cam-*.json`); side-by-side and 50/50 overlays in `model/comparisons/`:
  - maker top render TP: 16 points, 1.93 px (nearly orthographic);
  - maker front 3/4 render FR: 15 points, 4.29 px;
  - real photo (bonedo top/front view): 12 points, 3.99 px.

## Still different
- **Tone-arm base and gimbal are simplified.**
  - The real gimbal sits in a taller black housing, with a slimmer, taller arch yoke.
  - The model uses a low platform, a dome housing and an elliptical arch yoke. Its heights are estimates: arm axis 38 mm; yoke top 58.6 mm, from 144.6 published - 86.0 top face.
  - The real counterweight is a little shorter and carries its scale on the front face.
- **The arm tube is drawn level.** In the maker 3/4 render it seems to drop slightly toward the collar.
- **The top face renders lighter grey than the near-black maker renders** under the viewer's lights. The colour is #151619.
- **Maker renders are about 1 mm shallower than the drawing** (front corners 7-10 px off in the FR solve). START/STOP sits about 2 mm further forward in the renders than in the drawing.
- **Not drawn on purpose:** all brand marks (partner logo, model line, slipmat logo, rear compliance and label blocks, embossed end-face logos).
- **Simplified parts:** the NAV encoder uses the engine's knurled encoder (the real one is glossy and smooth); the cue lever, lift bar and arm rest are simple shapes; there are no screws on the top plate.

## What the engine should gain (extra.js now)
- A `tonearm` type built from the parameter block. It is the second device to need one, after sl-1200mk7, so it is time to add it to the engine. It needs:
  - a tube path with a sloping height;
  - an SME collar, without a head shell;
  - a counterweight with grip rows and a scale ring;
  - an arch yoke with a yaw;
  - a knurled height ring with its printed scale;
  - anti-skating, lock, cue lever, lift and rest.
- A real turntable platter type (rim profile with turned lip, cone with N strobe rows, lit sector, slipmat with ring, spindle). It is also the second device to need one.
- `side_insets` as real recesses that are open at the bottom, plus `rear_pockets`, with face sockets placed at the recess depth.
- Two smaller engine fixes:
  - Face print planes should follow a drafted wall that rounds under (`wall_draft_mm` with more than 3 points), or be skipped when a face has only brand marks.
  - A `rocker` switch style.
- Feet from a `profile_z_r` lathe profile.
- Key caps with a white printed legend on unlit rubber keys (`cap_text` is ignored for `rubber`/`unlit` styles).
- Mode keys with a frame, rotated legend lines and a boxed sub-legend.
- Segment displays should take their text from `digits.shows`, with glow only on lit segments; the engine draws "128.0" in blue.
- A `led` type (rectangular, lit).
- Known gotchas:
  - `build.mjs` drops the key `underside`, so its geometry moved to `body.bottom_parts`.
  - A knob `label` printed over the top-panel print of the same text (TORQUE showed twice). The keys were renamed to `legend_text`, and the scale's `min_label`/`max_label` to `min_text`/`max_text`.
