# Technics SL-1200MK7 (SL-1210MK7) dossier: what we got and what we could not (2026-12-18)

Verdict: the first turntable is in. There is no straight-on top drawing anywhere, so the top is measured on the maker's orthographic top render. The scale comes from the published width, and the result is checked against the manual's vector rear elevation and a second (silver) top render. The 3D model is built only from the dossier. It lines up with a maker top render, a maker 3/4 render and a real review photo. The tone arm, platter, insulators and rear well are drawn by `model/extra.js`, from parameters stored in the dossier.

## Got
- Manuals: North American owner's manual TQBM0410 (specifications p23, DIP switches p17, parts names p8), the UK/EU, EG, EB, EE, GK, GD, JP and PP regional manuals, the US spec sheet, the JP catalog, three press releases and the LOT6/26 eco sheet. 219 saved files are listed in `reference_files` and 61 more links in `reference_links`.
- Pages: maker support pages, a comparison chart, a parts list (Parts Warehouse), 25 reviews (bonedo test and MK2-vs-MK7, StereoNET, Positive Feedback, phileweb, AV Watch, Digital DJ Tips and others) and 10 retailer pages.
- Specs (maker): 453 x 169 x 353 mm, about 9.6 kg, 8.0 W / 0.2 W, coreless brushless DC direct drive, 332 mm aluminium die-cast platter (about 1.8 kg with mat), 33/45 rpm (78 rpm by DIP switch), pitch +-8 / +-16 %, 1.8 kg-cm torque, 0.7 s start, wow and flutter 0.025 % WRMS. Tone arm: static balance, 230 mm effective length, 15 mm overhang, 22 deg offset, 0-6 mm arm height, 0-4 g stylus pressure. DIP switch functions. Accessories.
- Top panel: 26 controls, all placed on the maker top render (`photo`). They were first measured on a Guitar Center copy that has since been removed; they are re-checked on the Perfect Circuit copy of the same render (see Checks). Sizes and heights come from the vector rear elevation (`drw`) where it shows them: platter rim, power knob, stylus light, arm-height ring, counterweight, arm heights.
  - Platter: rim profile, 4 strobe rows (171 / 176 / 182 / 188 dots), slipmat, spindle.
  - Tone arm: one parametric block (pivot, rest stylus, effective length, offset, axis height 33.4 mm, tube path, rear stub, counterweight, yoke, turret, well, height ring, head shell, arm rest, arm lift). It is listed with its balance weight, stylus pressure ring, head shell, locking nut, arm-height ring, anti-skating dial, arm lock, cue lever, arm rest, arm clamp and arm lift.
  - Deck controls: EP adaptor, head shell stand, ON/OFF knob, strobe light, START-STOP, 33, 45, stylus light, x2, PITCH ADJ, RESET and RESET LED.
- Prints: 43 items (strobe legend, pitch scale -8..+8, RESET line, key bezels, PITCH ADJ, platter gap, arm well). 4 `brand_mark` zones (plate logo, model line, slipmat logo, head shell logo) are never drawn.
- Rear panel: 4 parts measured on the vector rear elevation (`drw`): PHONO OUT L and R (RCA), PHONO EARTH screw terminal, and the AC IN IEC inlet (C14-style on the EU photo). The well, terminal plate, partition and cable notch are measured the same way. Front, left and right faces are plain.
- Body:
  - 86.6 mm to the top face (`drw`), with a 10.46 mm die-cast top plate band and a lower cabinet inset 0.77 mm per side.
  - A set-back plinth at the bottom (maker front elevation).
  - Corner pockets over 4 insulators: 54.4 mm knurled rings, centres 32 mm from the ends (`drw`) and about 34 mm from front and rear (`est`).
  - Lift-off dust cover. The published 169 mm height includes the closed dust cover.
- Templates: 29 entries in `components.json`.
  - New types: turntable_platter, spindle, tonearm, counterweight, stylus_pressure_ring, headshell, locking_nut, arm_height_ring, tonearm_dial, tonearm_lock, cue_lever, arm_rest, arm_clamp, arm_lift, headshell_stand, ep_adaptor, power_switch_knob, strobe_light, target_light, led.
  - Existing types: 4 unlit keys, pitch fader, RCA white and red, ground terminal, IEC inlet.

## Not obtainable
- **No top-view or dimensioned drawing.** The vector scan of every manual, catalog and spec sheet (`work/vector-scan.txt`) found only p8, which has a 3/4 view and a straight vector rear elevation.
- **No side elevation.** Heights come from the rear elevation; the side profile comes from oblique photos.
- **No tone-arm drawing with dimensions, and the pivot-to-spindle distance is not published.** 230 - 15 = 215 mm is derived.
- No service manual or exploded view (ManualsLib walled), no teardown, no FCC photos (no radio).
- technics.com is walled (403) in every region.
- **Removed on 2026-12-18** because they were fetched past a block (listed in raw/NOT-FOUND.md): 36 files from Turntable Lab (14), Guitar Center (11, including the 2000 px black top render and the front and 3/4 renders), zZounds (5), Equipboard (2), Reverb (2), Musician's Friend (1) and Newegg (1). Redone: the top and front 3/4 cameras and comparisons and the top overlay (now on the Perfect Circuit copies of the same maker renders); the 21 controls, tone-arm parameters, strobe, slipmat, depth and plinth values that cited the Guitar Center renders were re-checked on those copies. The top-plate corner radius and the dust-cover shape (zZounds photo) are now estimates without a source image.
- **Dust-cover hinges do not exist on the MK7.** The cover lifts off (manual p13; StereoNET, Positive Feedback and bonedo). The task's hinge hint does not apply.
- Estimates: heights of the keys, pitch cap, anti-skating dial, lock and cue lever; rear well depth (22 mm); insulator y; dust-cover shape (60 mm box plus a bubble over the arm to 82.4 mm); head shell plate size; tube diameter; top-plate corner radius.

## Checks
- Rear elevation scaled so the top plate is 453 mm (1.4777 mm/pt): platter 333.2 mm (published 332, +0.4 %); arm-height ring 81.8 mm (render about 82); insulator 54.4 mm (front render 54.7).
- Maker top render, Perfect Circuit copy: 2.2440 px/mm from the width; depth 352.9 mm (published 353, -0.03 %); platter lip 333.1 mm. Circle fits put the platter, spindle, EP adaptor, power knob, RESET, head shell stand and arm well within 1.0 mm of the layout, and the strobe rows count 171/176/182/188 again. Silver renders: StereoNET depth 352.3 mm (-0.2 %), spindle within 0.5 mm; DJ Box 3.323 px/mm, depth 353.2 mm, the same five parts within 1.0 mm.
- Plinth bands on the maker front render (Perfect Circuit copy): 42.4-43.1 / 13.7-13.9 / 14.7-14.9 mm, against 42.8 / 13.7 / 14.3 in the dossier.
- Pivot to spindle: 216.1 mm, against 215 mm derived from the published figures. Stylus at 229.9 mm from the pivot (published 230).
- Strobe dot ratios: +6.4 / +3.3 / 0 / -3.2 %, against the printed +6.4 / 3.3 / 0 / -3.3.
- The layout is drawn over the maker top render and the silver render (`verification/overlay-top-*.jpg`) and sits on the controls. A plain layout drawing is in `verification/layout-top-plain.jpg`.
- Published figures that disagree are recorded side by side:
  - weight 9.6 kg (maker) vs 9.4 kg (bonedo);
  - power AC 120 V 60 Hz (manual) vs "AC 110 - 240 V, 60 Hz" (spec sheet);
  - power knob x 24.9 mm (drawing) vs 23.6 / 23.4 mm (black and silver renders);
  - pivot (see Still different).

## 3D model (model/)
- Built with `node engine/build.mjs dossier.json model/index.html --title "In the style of a direct-drive DJ turntable" --extend model/extra.js`. No console errors.
- Options: `?cover=1` shows the dust cover, `?light=up` raises the stylus light, `?arm=<deg>` swings the arm.
- Look: black unit, powered on. The strobe light, 33 LED and RESET LED are lit red, as in the maker renders.
- Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), hero-dust-cover, and close-ups of the platter, tone arm, pitch section (the mixer-equivalent), keys and rear well.
- Solved cameras and 50/50 overlays in `model/comparisons/`:
  - maker top render (Perfect Circuit copy), 12 points from circle fits, a lit LED and the body corners, 1.04 px;
  - maker front 3/4 render (Perfect Circuit copy), 13 points, 2.68 px;
  - real review photo (bonedo, SL-1210MK7), 13 points, 3.03 px.

## Still different
- **Tone arm line.** The black top render draws the rear half of the arm tube and the counterweight 5-9 mm right of the arm-base circle centre. The model keeps the pivot at the circle centre, because of:
  - the published geometry (216.1 vs 215 mm);
  - the vector rear elevation (counterweight at x 379.6);
  - the silver render, where the tube passes within about 1.5 mm of that centre.

  The doubled counterweight shows in the top overlay.
- **Lower body in the maker 3/4 render.** The maker render shows the cabinet ending higher above the feet than our plinth does. The real photo agrees with the model.
- **Pitch scale prints.** The drawn -8..+8 squares span 101.1 mm (first read on the removed Guitar Center copy). On the kept black and silver renders they span 99.9 and 100.2 mm, so the outer squares are up to 1.2 mm off. The fader travel in the dossier is now 100.0 mm; the prints were not redrawn.
- **Not drawn on purpose:** the slipmat and head shell logos (brand marks).
- **Simplified parts:**
  - the head shell is darker and plainer than the maker render's light-grey one (real photos show it black);
  - the gimbal yoke is a plain block;
  - the cue lever, arm clamp and arm lift are simplified;
  - the knurling is a texture;
  - the corner pockets are straight slants, where the real ones are a curved saddle;
  - the AC inlet is set flush on the back wall of the well.
- The stylus light is retracted by default, as in the top render. The 3/4 render and the photo show it raised.

## What the engine should gain (extra.js now)
- A `tonearm` part type built from the parameter block here (pivot, rest stylus, offset, axis height, tube path, counterweight, yoke, head shell, rest, lift, anti-skate, lock, cue lever).
- A real turntable platter (rim profile, conical strobe rows with counts and dot sizes, lit sector, slipmat, spindle). The current `jog_wheel` `platter` style only has one row of strobe dots and a vinyl record.
- An insulator foot type (pad, knurled ring, cup) with corner pockets cut out of the body.
- A shell made of stacked outlines (plinth, chamfer).
- `side_insets` as real recesses, with face sockets placed at the recess depth.
- Dark key caps with a non-glowing legend and an LED window (`led {x0,x1,y0,y1,lit}`).
- An `led` type, and a raised fader escutcheon frame.
- Top decals with planar UVs for round caps (cylinder-cap UVs turn the legend).
- Also: `RoundedBoxGeometry` has no `parameters`, so replacing the body needed a bounding-box test; and lathe surfaces are one-sided (extra.js makes them double-sided).
