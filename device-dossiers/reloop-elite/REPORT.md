# Reloop Elite dossier: what we got and what we could not (2026-12-18)

Verdict: all 130 visible controls (85 top, 16 front, 29 rear) were measured on the maker's own to-scale vector drawing (Operating Instructions 238128, p.14 top, p.15 front and rear). Scaled to the published 290 mm width, the top face comes out exactly 400.00 mm deep and every part lands on round values. The front elevation gives 105.1 mm to the knob tops, which matches the manual's 105 mm. The 3D model is built only from the dossier. It lines up with a real photo to 1.29 px.

## Got
- **Manuals:**
  - Operating Instructions DE/EN/FR/ES (44 pp). EN p.14 top, p.15 front and rear, and p.16 connections are vector drawings. p.18 has the setup menu and p.20 the specifications;
  - the Serato quick-start guide (vector overview drawings on p.3–5);
  - the mini Innofader Pro calibration sheet.

  That is 3 manual files and 6 diagram renders.
- **Pages:** 12 saved page texts:
  - the maker product page, plus its Wayback copy from 2019-10-14;
  - the maker FAQ;
  - Serato and VirtualDJ;
  - reviews from bonedo and Digital DJ Tips;
  - Thomann, Guitar Center and Musician's Friend.
- **Photos:**
  - 18 maker and Serato renders, including the 1800 x 1800 top render, the front and rear renders and 3/4 views;
  - 15 real photos (12 from bonedo, 3 from Digital DJ Tips);
  - 20 retailer images, including a real top photo (thomann 10) and a real underside photo (thomann 11).
- **Published specs:** everything is in `specs`, with conflicting figures side by side:
  - 2 decks, 16 velocity RGB pads, 12 pad modes;
  - 3 mini Innofader Pro;
  - 2 OLEDs, Tweak FX;
  - a DUAL 10 in/out USB 2.0 24-bit interface, a Smart Link USB-A hub, 2 USB-B ports;
  - the full I/O list;
  - prices: EUR 1,249.99 at launch, USD 1,299 to 1,399.99.
- **Top panel:** 85 controls.
  - All positions and sizes are `drw` (about 0.3 mm).
  - Heights are `drw` for 19 controls: the knobs, encoders, BROWSE and line faders, from the front elevation. The other 66 are `est`: keys, pads, mini faders, TWEAK FX and switches.
  - There are 357 prints: legends, grey legend boxes, fader scales, knob dials (110 dots), dotted fields, the blue Tweak FX arcs, the meter legends and 14 screws.
  - Five `brand_mark` zones are left blank. The partner name in "FX UNIT n" is left out.
- **Front:** 16 controls (9 knobs, 5 slide switches, 2 headphone jacks) and 183 prints, from p.15. There are 3 `brand_mark` zones.
- **Rear:** 29 controls (25 sockets, 2 GND terminals, the power rocker, the mic LEVEL slide) and 79 prints, from p.15. There are 7 `brand_mark` or regulatory zones.
- **Body:**
  - top face 290.0 x 400.0 mm with 3.0 mm corners;
  - a 3.0 mm plate at z 83.4–86.4;
  - feet 3.0 mm high;
  - overall depth 426.7 mm;
  - 4 round feet, 20 mm across. Their x comes from the elevation and their y from the real underside photo;
  - the underside: label, vents and screws;
  - a plate overhang of about 1.8 mm per side, from the front render.
- **Variants:** none known.
- **Internals:** nothing published.
- **Templates:** 49 pickable parts in components.json:
  - 17 buttons, 4 knobs, 1 encoder, 1 pad;
  - 2 faders, a channel fader and a crossfader;
  - 3 LED meters and 1 display;
  - 5 switches, 12 sockets and 1 terminal.

## Not obtainable
- **No straight end view:** bonedo's side shot is oblique. The end walls are plain in the model.
- **Hidden heights:** TWEAK FX, the mini faders, the cue fader, all keys and pads, and the SOURCE and STEREO/MONO switches are hidden in both elevations, so their heights are estimated. The crossfader is taken as equal to the line faders.
- **No internals:** no service manual, teardown, spare-part listing or FCC internal photos.
- **No usable 3D model:** the only one (Sketchfab, DDman1000) is not downloadable. It was recorded only.
- **Published numbers disagree (recorded, not forced):**
  - size: web 290 x 414 x 107.5 mm and 6 kg vs manual and bonedo 290 x 426 x 105 mm and 6.3 kg. The drawing supports the manual: 426.7 mm overall and 105.1 mm high. 414 mm matches nothing (400 mm top face, or 417.3 mm with the front knobs);
  - EQ: manual −45 dB / −90 / +12 dB vs web −∞ / +9 dB;
  - mic EQ: manual −26 / +12 dB vs web −12 / +12 dB;
  - pads: bonedo "250 mm" (25 meant) vs 26.0 mm on the drawing.
- **Wall inset:** the p.15 outline is 284.0 mm wide at the top-view scale (3.0 mm per side) vs about 1.8 mm in the front render. The model uses 1.8 mm.

## Checks
- **Drawing p.14:** scaled to 290.0 mm wide, the top face is 400.00 mm deep.
  - Pads are 26.00 mm at a 32.0 mm pitch.
  - The right pad block is the left one moved by +139 mm. Everything else is mirrored at 290 − x.
  - The maker top render (4.0052 px/mm) gives 400.2 mm deep.
- **Drawing p.15:** at the same scale and centred on the unit:
  - the front knob columns come out at 20 / 53 / 86 / 136 / 186 / 235 mm and the rear jack columns at 93 / 107 / 121 mm;
  - knob rings measure 17.2 / 16.0 mm, as in the top view;
  - the plate top is 86.40 mm above the desk. The front render gives 86.4.
- **Layout overlays** (verification/):
  - `overlay_p14_drawing.jpg`, on the measuring source;
  - `overlay_maker_top_render.jpg`;
  - `overlay_thomann_top_photo.jpg`, a real photo;
  - `overlay_bonedo_top_photo.jpg`, a real 3/4 photo through a homography.

  All four sit on the controls. `layout_plain.png` has no maker image under it.
- **Solved cameras** (../tools/solve_camera.py). Pads were found by brightness blobs (`tools/padfind.py`) and corners by edge tracing. Point files and per-point residuals are in `work/cams/` and `tools/camres.py`.

| Camera | Points | Error |
|---|---|---|
| maker-top (render, 1000 px) | 20 (16 pads + 4 corners) | 0.24 px |
| maker-angle (Serato 3/4 render, 1500 px) | 21 (16 pads, 4 corners, body bottom corner) | 2.57 px (rounded corners 5–11 px) |
| bonedo-top (real photo, unpowered unit, 1530 px) | 20 (16 pads + 4 corners) | 1.29 px |

## 3D model (model/)
`model/index.html` is built with the shared engine plus `model/extra.js`. Page title: "In the style of a 2-channel battle mixer". No logos and no downloaded model. Renders are in model/renders/:
- top, front, rear, left and right;
- hero, at dpr 2;
- close-ups of the pads and the mixer;
- the 3 camera-matched renders.

No console errors. model/comparisons/ holds a side-by-side and a 50/50 overlay for each camera. On the real photo the overlay matches the top and front face, including the plate overhang.

extra.js was needed for:
- slide switches with the lever where the drawing has it: the 4-position SOURCE switch, STEREO/MONO, the 3-position talkover, the horizontal REVERSE, SPLIT and rear LEVEL slides;
- 6.4 mm black cross-head screws;
- the plate overhang: the body is narrowed by 1.8 mm per side, and the face prints and parts move in with it.

Still different:
- **Lit colours:** pads, keys and meter are lit as in the maker render. The real unit is white or grey when idle.
- **TWEAK FX:** a white knurled cap. Its LED ring is not lit.
- **OLED:** shows generic content, not the boot logo.
- **Simplified parts:**
  - the knob skirts have no silver highlight;
  - the GND nuts are flat chrome discs;
  - the master RCA sockets are not gold.
- **Estimated heights:** keys, pads and mini-fader caps.

## Engine gains needed
1. **Knob scales:** a `scale.span_deg` (this unit uses 300°, the engine fixes 270°) and `scale.dot_mm`, plus a top-mark triangle. The dials are drawn as prints here. Face prints need round dots too.
2. **Slide switches:** a `positions` / `lever` offset for slides (multi-position), and `rotation_deg` for face parts (horizontal slides on the front and rear).
3. **Screws:** a screw size and colour on the `screws` print (`dia_mm`, black cross-head).
4. **Plate overhang:** a `top_plate_overhang_mm` on the body that moves the face planes in with it.
5. **Known bugs met:**
   - the body mesh is found by its bounding box, because `RoundedBoxGeometry.parameters` is unreliable;
   - the horizontal LED bar works only as a one-row meter with `y0` omitted.
