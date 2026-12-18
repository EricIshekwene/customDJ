# DJM-S5 dossier: what we got and what we could not (2026-12-18)

Verdict: all 70 visible controls (47 top, 5 front, 18 rear) were measured on the maker's own to-scale vector drawing (manual DRI1776A, p.8 top, p.9 front, p.10 rear). We scaled it to the published 245 mm width. At that scale the drawing gives the published height to 0.14 % and the published overall depth to 0.03 %. The maker's orthographic top render gives the same top-face depth to 0.06 %.

The 3D model is built only from the dossier. It lines up part for part with the maker's top render, the maker's 3/4 render and two real photos of the unit. The four cameras were solved to 0.31 to 6.2 px.

The task list's size (267 x 386.3 x 108.3 mm) is not in any saved source. The maker figure, 245 x 363.5 x 107.9 mm and 3.4 kg, is used. Both are recorded side by side.

## Got
- **Manuals (6 files):**
  - Operating Instructions DRI1776A, with the specifications on p.76–77 and the to-scale drawings on p.8–10;
  - two quick-start / precautions sheets;
  - the MIDI list, the firmware update guide and the firmware history.

  `raw/diagrams/` adds 33 files: Serato's quick start and hardware renders, VirtualDJ manual pages, and page renders.
- **Pages:** 57 saved page texts:
  - the maker product page, launch news (31 May 2022) and the old specifications page (Wayback);
  - AlphaTheta support articles;
  - reviews from bonedo, DJ TechTools, Digital DJ Tips, We Are Crossfader, Get In The Mix and The DJ Hookup;
  - launch notes (DJ Mag, Mixmag);
  - retailers;
  - Bop DJ spare-part pages.
- **Photos:**
  - 43 maker images;
  - 107 retailer images, including the zZounds 3069 x 4546 orthographic top render and DJ Hookup 3300 px angle, front and rear renders;
  - 54 other photos: bonedo real-unit top, 3/4, front, side and rear;
  - 2 internals images.
- **Published specs** (manual p.76–77 and the maker pages):
  - size and weight: 245 x 363.5 x 107.9 mm, 3.4 kg;
  - 4 performance pads per deck (20.6 x 20.6 mm), 2 effect levers and 6 FX/CUT keys;
  - MAGVEL FADER PRO crossfader;
  - 2 x USB-C (power, PC);
  - terminals, audio and power tables;
  - USD 839.

  Everything is in `specs`, with conflicting figures side by side.
- **Top panel:** 47 controls: 15 knobs, 14 keys, 8 pads, 2 input switches, 2 channel faders, 1 encoder, 2 effect levers, the crossfader, the headphone CUE fader and the LED meter.
  - Positions: `drw` for all 47.
  - Sizes: `drw` for 35, `pub` for the 8 pads and `photo` for 4 (TRIM and the headphone knobs, from a Hough fit on the render).
  - Heights: `drw` for 16 (EQ, FILTER, MASTER, BOOTH, headphone knobs and all faders, from the front elevation). The other 31 are `est`.
  - Prints: 123 top prints:
    - legends, grey print boxes and the FX sub-boxes;
    - the red FILTER arcs;
    - the red diagonal stripes as polygons;
    - fader and crossfader scales;
    - the meter window and dB legends;
    - 8 panel screws.

    4 `brand_mark` zones are left blank.
- **Front:** 5 controls and 27 prints, from the p.9 elevation:
  - MIC LEVEL, AUX LEVEL and crossfader FEELING ADJUST knobs;
  - PHONES 3.5 mm and 1/4" jacks;
  - the smoked crossfader window as two chamfered recesses.
- **Rear:** 18 controls and 40 prints, from the p.10 elevation:
  - power rocker;
  - 2 USB-C;
  - MASTER 1 XLR pair;
  - 4 RCA pairs (BOOTH, CH2, CH1, AUX);
  - 2 LINE/PHONO switches;
  - MIC combo;
  - SIGNAL GND;
  - Kensington slot.

  RCA colours were checked on a real rear photo. 3 `brand_mark` zones are left blank.
- **Body:**
  - top face 245.0 x 349.0 mm at z 87.35, on a 2.29 mm red plate;
  - tallest part 107.75 mm;
  - end walls 1.0 mm inside the plate, vertical to z 16.94, then chamfered 10.6 mm inward to the underside at z 3.85;
  - the underside cut up between four corner blocks and a centre belly (`body.base_blocks`, from the elevations and a side photo);
  - 4 feet (x from the elevations, y estimated).
- **Variants:** none known. Digital DJ Tips: "no other colours are available" (`identity.variants`).
- **Internals:** Bop DJ spare boards, Audio/PC USB PCB 704-061-C534 (with a photo) and MPU adaptor PCB 704-061-C535. DJ TechTools: inner metal chassis, plastic casing, metal faceplate.
- **Templates:** 31 pickable parts in components.json:
  - 2 switches, 5 knobs, 7 buttons, 1 pad, 1 channel fader, 1 encoder;
  - 1 paddle lever, 2 crossfaders, 1 LED meter;
  - 9 sockets and 1 terminal.

## Not obtainable
- **No underside:** no photo or drawing of the bottom anywhere. The feet y positions, the centre belly and the corner-block y ranges are estimates.
- **No square side view:** only 3/4 side photos exist. The end walls are drawn plain, with the chamfer taken from the front and rear elevations.
- **Hidden heights:** the effect levers, TRIM, LEVEL/DEPTH, BROWSE, all keys and pads are hidden in the elevations, so their heights are estimated.
- **No service material:** no service manual, no teardown and no FCC filing (the unit has no radio).
- **No 3D model:** none found on Sketchfab, CGTrader, GrabCAD or TurboSquid. Nothing was downloaded or used.
- **Published numbers disagree (recorded, not forced):**
  - size: the task list's 267 x 386.3 x 108.3 mm appears in no saved page, manual or review. It sits close to the DJM-S7's 267 x 397.4 x 107.9. The maker figure 245 x 363.5 x 107.9 mm is used (manual p.76, product page, old spec page, launch news), and the drawing agrees with it.
  - pad size: 20.6 mm published vs a 19.8 mm top face on the drawing, which shows it inside a 23.9 mm opening. The model uses 20.6.

## Checks
- **Drawing p.8 scaled to 245.0 mm (1.182113 mm/pt):** top face 349.0 mm deep. The zZounds orthographic top render (12.5265 px/mm from the width) gives 349.2 (+0.06 %).
- **Overall depth on p.8** (rear RCA shells to the front knob tops): 363.6 mm vs the published 363.5 (+0.03 %).
- **Elevations p.9 and p.10:** each scaled to 245 mm on its own, both give 107.75 mm height (published 107.9, −0.14 %).
- **Drawn circles are round:** x and y scales agree within 0.1 %.
- **Hough circle fit on the render:** knob centres within 0.25 mm of the drawing (HI, MASTER, TRIM, headphone LEVEL, BROWSE).
- **Symmetry:** channel 2 = 245 − x of channel 1, and the right pad row = the left row + 130.2 mm.
- **Layout overlays** (verification/):
  - `overlay_manual-p8.jpg`, on the measuring source;
  - `overlay_maker-top-render.jpg`;
  - `overlay_real-photo_bonedo-top.jpg`, a real photo through a homography.

  All three sit on the controls. The slide-switch outline is drawn unrotated, and tall knobs show parallax in the photo. `layout-top-plain.png` has no maker image under it.
- **Solved cameras** (point files in `work/cams/`; `tools/ortho_fit.py` for the orthographic render; `tools/solve_above.py` keeps a near-top-down camera above the desk):

| Camera | Image | Points | Error |
|---|---|---|---|
| maker-top (orthographic fit, scale + offset) | zZounds top render 3069 x 4546 | 24 (Hough knob centres, 8 screws, corners) | 1.39 px = 0.11 mm (0.31 px at the 675 px ref) |
| maker-angle | DJ Hookup 3/4 render 3300 x 2829 | 14 (4 corners, 8 screws, 2 PHONES jacks) | 4.34 px |
| bonedo-top (real photo, unpowered unit) | bonedo_03, 1700 px | 21 (4 corners, 8 screws, 9 knob caps) | 4.36 px; camera 2.24 m above the desk |
| bonedo-angle (real photo) | bonedo_15, 1700 px | 21 (3 corners, 6 screws, FX keys, pads, MODE) | 6.17 px (lens distortion) |

The plain `solve_camera.py` put the bonedo top camera below the desk. That solve was rejected and redone with the camera constrained above.

## 3D model (model/)
`model/index.html` is built with the shared engine plus `model/extra.js`. Page title: "In the style of a 2-channel battle mixer". No logos and no downloaded model. Renders are in model/renders/:
- top, front, rear, left and right;
- hero, at dpr 2;
- close-ups of the pads, the mixer and meter, the effect lever, the crossfader with the front window, and the rear.

No console errors. model/comparisons/ holds a side-by-side and a 50/50 overlay for each of the four cameras. All four overlays line up on the panel edges, screws, knobs, pads, levers, faders and the front window.

Fixed after the comparisons:
- **FILTER knobs:** were a light alu body; now a black knurled body with a dark cap.
- **Effect-lever paddles:** were a plate on a stem; now a solid black block.
- **Body:** lifted from #1e1e20 to #26262a, toward the dark grey of the daylight photos.

extra.js was needed for:
- **Top print:** polygon prints (the red diagonal stripes, the black band and stripes at the front edge), red rings under the screws on the black area, and the panel screw heads.
- **Effect levers:** raised black housings with a dark well and slot, the solid paddle block and the wide white bar.
- **Keys and meter:**
  - the white split line on the FX/CUT keys;
  - the grey legend box on SHIFT;
  - a glossy lens over the meter window.
- **Body:**
  - the end-chamfer profile with the wall inset under the red plate;
  - the underside cut between four corner blocks and a centre belly, with rib bands and a rubber strip;
  - front and rear face prints clipped to that outline and kept off the red plate edge.
- **Front window:** chamfered lower corners, a hint of the feeling-adjust gears and a smoked glass cover.
- **Rear icons and feet:** the plug, laptop and lock icons on the rear face, and dark feet.

Still different:
- **Lit colours:** pads and keys are lit as in the maker render. A real unpowered unit shows white pads and grey keys.
- **Colour and gloss:** the red reads lighter and less saturated than the maker render (rendered about #da3136 vs the maker's #cc0809; the daylight photo reads about #fe0040). The upper black panel reads dark grey, not glossy black, and the maker's diagonal reflections are not there.
- **Simplified parts:**
  - the FILTER knob's fine metal knurl is plain ribs;
  - the PHONES 1/4" ring is silver (gold in the maker render);
  - the effect lever's shape under its cap is a guess;
  - the corner blocks, belly and feet y positions are estimates (no underside source).
- **Brand marks:** the maker and partner logos, the model name and the fader trade name are left out on purpose. The "<partner> FX 1/2" legends read "SOFTWARE FX 1/2", and the built page holds no brand, partner or model name.

## Engine gains needed
1. **Polygon print kind:** a `printed_polygon` print for diagonal stripes and bands (the djm-s11 report asks for polygon outlines on raised plates too).
2. **Panel screws:** a `panel_screws` print or part: screw heads with cross slots and an optional coloured ring.
3. **Lever housing:** `paddle_lever.housing`, a raised frame with a well and slot, a solid paddle block and a top bar (djm-s11 needs it too).
4. **Base profile:** an end-chamfer body with a wall inset under a lipped top plate, plus `base_blocks` (corner blocks, belly, rib bands) for an underside cut up between blocks. Face prints should be clipped to that outline and kept off the plate edge (djm-s11 needs the chamfer too).
5. **Front window:** a smoked window with chamfered corners and glass, as a face part.
6. **Face icons:** icon prints on the front and rear faces (power plug, laptop, lock).
7. **Key detail:** a key split line and a legend box on a key cap.
8. **Knob options:** a separate skirt colour, and a fine knurl look on a dark knob.
9. **Known bugs** (worked around here):
   - `build.mjs` drops `front_fascia` and `underside`, so geometry lives in `body.base_blocks` and `body.front_window`;
   - the facePrint canvas keeps its scale, so extra drawing needs `setTransform(1,0,0,1,0,0)`;
   - the body RoundedBox reports 1 x 1 x 1 parameters and has to be found by bounding box.
