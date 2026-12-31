# Audio-Technica AT-LP140XP dossier: what we got and what we could not (2026-12-18)

Verdict: done from the maker's own vector drawings. The user manual p5 is a vector top view, p6 has vector front and
rear elevations, p7 the tone arm and p15 a dimension drawing. Every top control is measured from those paths (`drw`),
scaled by the published 452 x 352 mm; heights come from the elevations scaled by the published 158.6 mm. Colours and
lit states come from the maker top render. The 3D model is built only from the dossier and lines up with the maker top
render, a maker 3/4 render and a real retailer photo of the unit.

## Got
- Manuals: user manual (EN, 2019-04-13; vector pages 5, 6, 7, 15), 11-language quick start guide, FCC SDoC, data sheet.
  143 saved files are in `reference_files`, 25 links in `reference_links`.
- Pages: maker US/UK product and spec pages, 5 reviews (bonedo test, The Audiophile Man, The Audio Tailor, Mixdown,
  The Vinyl Factory), an owner blog and 15 retailer pages.
- Specs (maker): 452.0 x 352.0 x 158.6 mm, 10.0 kg without the dust cover, 3-speed (78 by both keys), high-torque DC
  direct drive, >2.2 kgf.cm, <0.2 % wow and flutter, S/N >50 dB, 5.5 mV, pitch +-8 / +-16 / +-24 %, quartz lock,
  reverse, 115/230 V 6 W. Tone arm: balanced S-shape, 230.5 mm effective length, 16 mm overhang, anti-skate 0-4 g,
  AT-HS6 head shell with AT-XP3 cartridge.
- Top panel: 28 controls, 27 `drw` and 1 `photo` (the strobe light glow). By section: deck 11, tone arm 11, pitch 6.
  - Platter: front-elevation rim profile (331.4 mm edge, 34 deg dot cone), 4 strobe rows (168 / 174 / 180 / 186 dots
    counted by FFT on the maker render), felt mat 300.75 mm, spindle 7.2 x 27.3 mm with a pointed tip.
  - Tone arm: one parametric block. Pivot (379.1, 95.2), tube path, head-shell axis -32 deg, stylus rest point,
    measured offset 21.1 deg (not published), axis 33.5 mm and yoke top 48.6 mm above the top face, counterweight,
    gauge ring, yoke, turret, height adjustment dial (120.5 mm), height lock, anti-skate dial, lift lever, curved
    lift bar and the rest with clamp.
  - Deck: 45 adapter in its receptacle, head shell receptacle, power dial, strobe light, START/STOP, 33, 45, target
    light and the round part beside it, REVERSE, pitch fader in its recessed well, pitch indicator LED, QUARTZ,
    +-8 and +-16 keys.
- Prints: 40 items (strobe legend with rotated labels, 78 and +-24 % brackets, pitch scale with 11 long and 10 short
  ticks, minus/plus symbols, lift symbols, key bezels, target-light bezel, platter gap). 4 `brand_mark` zones (plate
  logo, model name, branded felt mat, cartridge/head shell logo) are never drawn.
- Rear panel (`drw`, p6 rear elevation): RCA R and L (gold-plated), GND terminal, IEC AC inlet, the recessed bay
  (x 122.1-330.3, z 22.2-60.9) with two plates, both dust-cover hinge holders with 4 screws each, and two label zones
  (from the Thomann rear photo). Front and ends are plain; ribbed finger grips sit under the ends (bonedo).
- Body: top face 89.0 mm above the desk; 5.6 mm top plate band; full-width shell from 43.5 mm; inset skirt to 35.3;
  corner pods over the feet to 28.9; belly x 71.8-380 down to 15.8 (11.5 near x 71-129); 4 round feet 66 x 22.9 mm
  with a domed neck, centres x 38.45 / 413.55 (`drw`) and y 41.6 / 315.7 (`photo`, underside photo, tol 3 mm).
  Hinged dust cover (flat top) to 158.6 mm.
- Templates: 29 entries in `components.json` (all turntable types from sl-1200mk7 plus `post`).
- `identity.variants`: BK (modelled) and SV silver, which differs only in finish.

## Not obtainable
- No side elevation anywhere: the ends, grip depth and belly depth are estimates.
- No service manual, parts list, exploded view or teardown; no FCC internal photos (no radio).
- No offset angle published; no maker statement on the round part beside the target light.
- Several retailers refused (Sweetwater, Reverb, Scan, Full Compass, American Musical); bonedo images 01-05 returned 403
  and were not worked around. Step 0 removed 4 Reverb files (see `raw/NOT-FOUND.md`).
- Estimates: heights of the dials, lock, lift lever, yoke bottom and turret; rear bay depth and plate tops; label sizes;
  dust-cover depth; head-shell plate length; felt-mat thickness.

## Checks
- p5 scale: body outline 267.32 x 208.75 pt, so 1.69085 mm/pt across and 1.68623 mm/pt deep. The drawing is 0.27 %
  anisotropic; the p15 dimension drawing has the same W/D ratio and its 452.0 / 352.0 lines span the body outline exactly.
  p6 elevations show the same 0.25 % anisotropy (2.27452 / 2.28028 mm/pt).
- Pivot to spindle 214.5 mm (drawing) = 230.5 - 16 = 214.5 mm (published).
- Platter gap ring 336.18 mm (drawing) vs 336.6 mm (render circle fit, rms 0.25 px); felt mat 300.75 vs 301.
- Feet 66.0 mm (drawing) vs 65.7 mm (Hough fit on the underside photo).
- Strobe ratios +7.1 / +3.4 / 0 / -3.2 % vs the printed +7.8 / +3.3 / 0 / -3.3 % (see conflicts).
- The layout is drawn over the p5 drawing (`verification/overlay-p5-drawing.jpg`), the maker top render and the
  Guitar Center top render (`verification/overlay-maker-top.jpg`, `overlay-gc-top.jpg`) and sits on the controls.
  Plain drawing: `verification/layout-top-plain.jpg`.
- Height conflict: 158.6 mm (maker) is the desk to the top of the closed dust cover. Turntable Lab's 5.5 in / 139.7 mm
  is not explained; it matches the tallest fixed part without the cover (arm yoke at 137.5-138 mm). Both are kept.

## 3D model (model/)
- Built with `node engine/build.mjs dossier.json model/index.html --title "In the style of a direct-drive DJ turntable" --extend model/extra.js`. No console errors.
- Options: `?cover=1` (closed cover with hinges), `?light=up` (target light raised), `?arm=<deg>`.
- Look: black unit, powered on: strobe light, 33 LED, +-8 LED and pitch indicator lit blue; a second blue glow on the
  platter edge by the target light, as in both maker top renders.
- Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), hero-cover (`?cover=1`), and close-ups of
  the platter, keys, pitch section and tone arm. Render check on `renders/top.jpg` (2.667 px/mm): rear edge row 29-30,
  front edge row 969 (352.5 mm deep), spindle at deck y 175.1.
- Cameras and 50/50 overlays in `model/comparisons/`:
  - maker top render: orthographic scale + offset fit on 11 points, mean 2.7 px (0.72 mm), max 4.7 px (1.24 mm);
  - maker 3/4 render (`at_us_at-lp140xp_01`): solved, 11 points, 5.26 px on 2000 px (about 1.4 mm);
  - real unit, retailer photo (Thomann 14035337): solved, 12 points, 1.55 px on 800 px (about 1.2 mm).

## Still different
- Tall parts in the maker top overlay sit outward of ours: the render has mild perspective (the counterweight, power
  dial and head shell are shifted away from the image centre).
- The maker 3/4 render shows the dust cover open; our model has no open-cover option.
- Not drawn on purpose: plate logo, model name, felt-mat logo, cartridge logo (brand marks).
- Simplified: yoke as a plain block, lift bar as a torus segment, head shell and cartridge as boxes, knurls as textures,
  grips as plain ribs, bay plates flush.

## What the engine should gain (extra.js now)
- Face groups tagged in `userData` (e.g. `face: 'rear'`), so an extend hook can move the rear sockets into a recess
  without finding them by position. A position test here first caught the top panel group too and shifted the whole
  top 10.8 mm (bay depth - 1.2) forward; fixed in extra.js by excluding the panel group.
- The turntable set again (second device needing it): `turntable_platter` with a rim profile and strobe rows, a
  parametric `tonearm`, round feet with a neck, a stepped lower body (skirt, corner pods, belly), and `side_insets` as
  real recesses with sockets moved to the recess depth.
- A `post` / target-light part, a raised key bezel, a recessed fader well, and a dome key with a two-line legend.
- `printed_icon` should not print unknown icon names as text; `printed_frame` could take an open side.
