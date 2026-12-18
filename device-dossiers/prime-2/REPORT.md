# 2-deck standalone DJ system (prime-2) dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control on the top, front and rear is placed from the maker's own vector drawings (Engine OS guide v5.4.0, p.13 top and p.17 front and rear), scaled by the published width. The 3D model, built only from the dossier, lines up part for part with the maker's top, 3/4, front and back renders and with a real photo. Three solved cameras show it: 1.07 mm mean on the top, 1.81 px on the 3/4 view, 2.5 px on the real photo.

## Got
- Manuals: 27 files. They include the three stand-alone user guides (v1.0, v1.1, v1.6; specs p.32-33, box contents p.5) and every Engine OS PRIME & SC LIVE guide. Each one carries the same pure-vector top page and the same front/rear page.
- 242 saved files: 137 photos, 55 page texts, 27 manuals and 23 diagrams. There are also 93 link-only records (firmware, videos and blocked shops).
- Published specs: 644.8 x 410.1 x 120.2 mm and 7.2 kg. The 7 in touch screen and 2.2 in jog displays, the 6 in jogs, the audio figures, the power figures (32 W, or 34 W while charging), the I/O list and the box contents are also published. Software: Engine DJ OS (standalone) and VirtualDJ. Serato is not supported, per the maker's support article.
- Top panel: 127 controls, all placed from the drawing (`drw`, about 0.3 mm). Deck left 35, deck right 35, mic/FX 1 14, master/FX 2 14, mixer 28, screen 1. Heights: 95 `drw` from the elevation silhouettes and 32 `est`. 276 printed graphics: 215 `drw`, plus 61 `photo` screw heads and marks taken from the maker top render. 4 `brand_mark` zones.
- Front: 5 controls, all `drw`: 6.35 mm and 3.5 mm headphone jacks, two 3-way crossfader-assign switches and the curve knob. 12 prints.
- Rear: 19 controls, all positioned `drw` from p.17, with protrusion `est`: power, ground, IEC, 2 USB-A, USB-B, link, 4 XLR out, mono/stereo switch, 4 RCA, 2 combo mic inputs and a lock slot. 21 prints: 6 `drw`, and 15 `photo` legends read off a real 3/4 photo.
- Ends: no controls. One `brand_mark` zone each.
- Body, all `drw`:
  - The top face is 644.8 x 356.0 mm at 88.7 mm above the desk.
  - The upper shell runs from 41.9 to 88.7 mm, above a base box set in about 79 mm from each end.
  - Four tall round feet.
  - The screen slab is tilted 19.8° and reaches 129.5 mm, on a wedge stand.
  - The rear I/O panel is a recessed trapezoid. The 10 mm recess depth is `est`.
- Materials, specs, io, internals (function level). There is also an FCC ID, Y4O-JC16, which I read off the underside label in a review photo; it is tagged `photo` and was not checked against the FCC database.
- Templates: 60 in components.json: 28 buttons, 13 sockets, 4 knobs, 3 encoders, 3 LED meters, 2 switches, 1 terminal, and 1 each of pad, jog, pitch fader, channel fader, crossfader and display.

## Not obtainable
- No teardown, service manual, schematic, parts list or board numbers. FCC internal photos were not reachable in the download run, and this run may not download.
- No published screen tilt, screen-pod height, fader travel or MIDI chart.
- Underside: the only straight-on view is 800 px (Thomann). The drive-bay door, label and vents are not measured.
- The only straight-on end photo of a real unit (Gear4music 678784) shows the **right** end, not the left as the download run listed it. There is no left-end photo, so the end faces come from the drawings.
- No 3D model exists (download-run search). None was downloaded, imported or traced.
- Shops behind bot walls (Sweetwater, B&H, Guitar Center used listings, Juno, Bax and others) were not bypassed.
- Published figures that disagree, all recorded in dossier.json:
  - Height: 120.2 mm published against 129.5 mm on the maker's elevations (+7.7 %). The zZounds front and back renders are cut off at about 127.5 mm, so they only show that the unit is taller than that. The model uses the drawing.
  - Depth: 410.1 mm published against 408.8 mm on the drawing; one FAQ gives 401.1 mm, which is a typo.
  - Power: "USB4" in the guide is a typo for USB port 3.
  - Top-left legend: "SMART DJ CONSOLE" on the 2024 drawing, "2-DECK STAND-ALONE / PROFESSIONAL DJ CONSOLE" on the 2020 maker render. The model follows the drawing.

## Checks
- Scale: the drawing is scaled to the published 644.8 mm width.
  - Jog: 152.65 mm against the published 6 in (+0.16 %).
  - Screen: 151.2 mm against the 7 in panel (+0.3 %).
  - Depth: 408.8 mm against 410.1 mm (−0.3 %).
  - Sockets on the elevations come out round to 0.1 % (aspect 0.999).
  - Jog centres agree between the top and front drawings.
  - Fader scales: 44.8, 45.0 and 99.5 mm. No travel is published to check them against.
- Layout drawn back over the drawing (verification/overlay-top-drawing.jpg) and over the zZounds 2584 px top render (verification/overlay-top-zzounds.jpg; affine fit 3.55 px, 0.9 mm). Plain drawing: verification/layout-top-plain.jpg.
- Cameras (solve_camera.py; per-point residuals with tools/cam_residuals.py):
  - Maker top render: orthographic fit, 31 points, mean 4.3 px (1.07 mm), worst 10 px.
  - Maker 3/4 render (zZounds hero): 26 points, 1.81 px. The browse knob was dropped; its height was then checked again on p.17.
  - Real photo (bonedo 09): 32 points, 2.5 px. The curve knob on the front was dropped.
  - Front and back maker renders: orthographic, 2.08 px/mm.

## 3D model (model/)
model/index.html was built with the batch engine from dossier.json plus model/extra.js. Title: "In the style of a 2-deck standalone DJ system". No logos and no downloaded model. The renders in model/renders/ (top, front, rear, left, right, hero at dpr 2, and close-ups of the jog, pads, mixer and screen) gave no console errors. model/comparisons/ has side-by-side and 50/50 overlays for top, angle-maker, angle-real, front and rear.

Differences found in the comparisons and fixed:
- channel and crossfader caps changed to black;
- grey knob bodies;
- chrome dome caps on the browse and auto-loop encoders;
- silver fins on the jog skirt;
- a darker screen slab;
- the rear I/O recess, which the engine's body box was covering;
- the left-aligned legends, which sat 18-20 mm too far left.

extra.js was needed. The engine should gain:
1. A multi-part body: an upper shell, a set-in base box, and a rear notch with a recessed I/O panel that has its own face canvas.
2. Tall two-step round feet.
3. A fixed tilted screen housing from a side profile, with a wedge stand, instead of the display wedge.
4. A cone jog skirt with fins (count and colour).
5. Lit edge rings on unlit pads.
6. Chrome dome knob caps.
7. Quarter-ring keys cut round a central encoder.
8. Vents, screws, jack collars and 3-way slide levers on faces.
9. Brushed plates.
10. A role tag on the engine's meshes: the body's RoundedBoxGeometry reports `BoxGeometry`, so extend code has to guess by size.
11. A "no scale" option for knobs: `dots: 0` still draws 11 ticks.

## Still different
- Height follows the drawing (129.5 mm), not the published 120.2 mm.
- Screen and jog displays show generic content.
- Brand lettering on the plates, front, ends and jog centre is left out on purpose.
- Pads are lit in the maker render's colours; the photographed unit is off.
- Key legends are slightly small. Key, pad and cap heights are estimates (1-2 mm).
- In the rear view the wedge stand is not separated from the slab.
- The underside is not modelled beyond the base box and feet.
- The plates render a little lighter than the maker render.

## For the other devices
- Every Engine OS PRIME & SC LIVE guide has pure-vector top and front/rear pages for each PRIME unit. Measure from those, scaled by the published width, and check against the jog and screen sizes. The elevation page also gives cap heights.
- Retailer "8x10 media" top renders are near-orthographic. A Hough-circle pick plus a similarity fit (tools/ortho_pick.py) reaches about 1 mm.
- compare.py shoots at the reference image's size: pre-resize references over 1600 px into work/.
- Check which end a side photo really shows; shop labels can be wrong.
- The slab and stand, quarter keys, chrome caps, finned jog and rear recess in extra.js should fit sc-live-4 and the other PRIME units. Copy them into each device's own folder.
