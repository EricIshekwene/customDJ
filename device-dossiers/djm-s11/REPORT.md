# DJM-S11 dossier: what we got and what we could not (2026-12-18)

Verdict: all 126 visible controls (83 top, 17 front, 26 rear) were measured on the maker's own to-scale vector drawing (manual DRI1653B, p.10 top, p.11 front, p.12 rear). Scaled to the published 267 mm width, the drawing gives the published height to 0.16 %. The 3D model is built only from the dossier. It lines up part for part with the maker's orthographic top render, the maker's 3/4 render and a real photo of the unit. The three cameras were solved to 0.14 to 1.36 px. The one open number is the depth: the drawing gives 447.2 mm against the published 452.2 mm.

## Got
- **Manuals:**
  - Operating Instructions DRI1653B (current) and DRI1653A, with the specifications on p.119–121 and the to-scale drawings on p.10–12;
  - the quick start, precautions, MIDI list, firmware notes and the update guide;
  - the sibling DJM-S9 manual;
  - Serato and rekordbox hardware diagrams.

  That is 14 manual files and 31 diagrams.
- **Pages:** 67 saved page texts:
  - the maker specs, overview and launch news (15 October 2020);
  - Serato, VirtualDJ and AlphaTheta support;
  - reviews from bonedo, DJ TechTools, Digital DJ Tips, Crossfader and MusicRadar;
  - retailers;
  - the AVLGEAR service-parts list and Bop DJ spares.
- **Photos:**
  - 85 maker renders and feature images, including the 2093 x 3300 orthographic top render;
  - 42 retailer photos;
  - 99 other photos: real top, side, rear and front of the unit;
  - 6 internals images.
- **Published specs:**
  - size and weight: 267 x 452.2 x 107.9 mm, 5.2 kg;
  - 4.3-inch touch screen;
  - 16 RGB pads;
  - MAGVEL FADER PRO crossfader;
  - 22 Beat FX;
  - dual USB-A hub plus 2 USB-B ports;
  - 48 kHz audio with a 32-bit master D/A;
  - the full audio table from the manual;
  - price USD 2,269.

  Everything is in `specs`, with conflicting figures side by side.
- **Top panel:** 83 controls.
  - Every position comes from the drawing (`drw`, about 0.3 mm).
  - Sizes are `drw` for 81 controls and `photo` for 2.
  - Heights are `drw` for 18 controls: knobs, BROWSE and faders, all from the front elevation. The other 65 are `est`: keys, pads, levers and the input selectors.
  - There are 133 prints: legend text, grey print boxes, recesses, fader scales, the meter dB legends and the panel screws. Three `brand_mark` zones are left blank.
  - `base_z` lifts the controls that sit on the raised gloss upper panel (+2.3 mm) and on the screen pod (+3.0 mm).
- **Front:** 17 controls (9 knobs, 5 switches, 2 jacks, 1 indicator) and 52 prints, from the p.11 elevation.
- **Rear:** 26 controls (23 sockets, 2 SIGNAL GND terminals, the power rocker) and 50 prints, from the p.12 elevation. RCA colours were checked on a real rear photo.
- **Body:**
  - top face 267.0 x 423.93 mm at z 87.48;
  - gloss upper panel at 89.78 and screen pod at 90.47;
  - tallest part at 108.07 mm;
  - end walls set 1.04 mm inside the top plate, vertical down to z 13.9, then chamfered 9.6 mm inward at the underside;
  - the outline of the upper panel as a polygon;
  - front guards 10.7 mm deep;
  - 2 racetrack grooves and 3 screws on each end wall (from a side photo);
  - 4 feet (x from the elevations).
- **Variant:** DJM-S11-SE in `identity.variants`. It has the same chassis and specifications, with a face styled after the DJM-909 (maker news, bonedo, Crossfader, MusicRadar).
- **Internals:** the AVLGEAR parts list (boards, panels, knobs, flex cables) and Bop DJ board line drawings.
- **Templates:** 52 pickable parts in components.json:
  - 22 buttons, 7 knobs, 1 encoder and 1 rotary switch;
  - pad, channel fader, 2 crossfaders, paddle lever, display and LED meter;
  - 2 switches, 11 sockets and 1 terminal.

## Not obtainable
- **No underside:** no photo or drawing of the bottom anywhere, so the feet y positions are estimated.
- **No end drawing:** the grooves and screws on the end walls come from one real side photo (bonedo, about 3 mm).
- **Hidden heights:** the effect levers, input selectors, LEVEL/DEPTH and all keys and pads are hidden in both elevations, so their heights are estimated. The crossfader cap is taken as equal to the channel fader caps.
- **No service material:** no service manual (the exploded view on elektrotanya sits behind a download form), no teardown and no FCC filing.
- **No usable 3D model:** the only one (Sketchfab, DDman1000) is not downloadable and was recorded only.
- **SE colours:** the brief's "white/gold Serato edition" is not in any saved page. bonedo calls the SE face plate grey-black metallic. Left unconfirmed.
- **Published numbers disagree (recorded, not forced):**
  - depth: 452.2 mm published vs 447.2 mm on the drawing, from guard to GND nut;
  - height in inches: 4.25 vs 4.2 vs 4.24;
  - weight: 11.46 vs 11.5 vs 11.4 lbs;
  - bonedo's pad size "220 x 260 mm" (22 x 26 meant) vs 24.96 x 20.95 mm caps on the drawing.

## Checks
- **Drawing p.10 scaled to 267.0 mm:** top face 423.93 mm deep. The maker top render, which is orthographic at 6.7154 px/mm, gives 423.95.
- **Elevations p.11 and p.12:** each scaled on its own, both give 108.07 mm height (published 107.9, +0.16 %).
- **Screen window:** 53.13 x 95.09 mm, a 4.29 in diagonal (published 4.3 in).
- **Symmetry:**
  - channel 2 = 267 − x of channel 1;
  - the right deck section, pads included, = the left one + 208.88 mm;
  - the pads repeat at a 30.0 mm pitch.
- **Hough circle fits on the render:** knob centres fall within 0.3 mm of the drawing.
- **Layout overlays** (verification/):
  - `overlay_manual-p10.jpg`, on the measuring source;
  - `overlay_maker-top-render.jpg`;
  - `overlay_real-photo_bonedo-top.jpg`, a real photo through a homography.

  All three sit on the controls; the only offset is parallax on tall knobs in the photo. `layout-top-plain.png` has no maker image under it.
- **Solved cameras** (../tools/solve_camera.py; pads and lit keys found by colour or brightness blobs, `tools/blobs.py`; point files in `work/cams/`):

| Camera | Points | Error |
|---|---|---|
| maker-top (orthographic render) | 16 (12 pads + 4 corners) | 0.14 px |
| maker-angle (3/4 render) | 43 (12 pads, 8 mode keys, 4 PARAMETER, 6 loop, 12 FX keys, SMOOTH ECHO) | 1.36 px |
| bonedo-top (real photo, unpowered unit) | 20 (16 pads + 4 corners) | 0.77 px |

## 3D model (model/)
`model/index.html` is built with the shared engine plus `model/extra.js`. Page title: "In the style of a 2-channel battle mixer". No logos and no downloaded model. Renders are in model/renders/:
- top, front, rear, left and right;
- hero, at dpr 2;
- close-ups of the screen, the pads and the mixer.

No console errors. The comparisons in model/comparisons/ hold a side-by-side and a 50/50 overlay for each camera.

extra.js was needed for:
- the raised gloss upper panel: a polygon with the tongue around SHIFT, with the engine's top print re-mapped onto it and a darker gloss inside the outline;
- the screen pod: a rounded slab with a grey chamfered edge;
- the chrome bezels around the effect levers;
- a portrait screen picture (our own generic drawing);
- the chamfered end profile with the wall inset, with the face prints clipped to it;
- the end-wall grooves and screws;
- the front guards;
- turning the vertical USB-A ports.

Still different:
- **Gloss:** the upper panel's gloss is toned down; the maker render shows strong diagonal reflections.
- **Lit colours:** pads and keys are lit as in the maker render. The real unit is white or grey when idle.
- **Simplified parts:**
  - the SIGNAL GND nuts are drawn as a flat chrome disc on a pin (engine `ground`), not knurled;
  - the MIC lever and the slide switches;
  - the front guards, which are plain blocks;
  - the face knob scales, which are not printed.
- **Brand marks:** the maker logo, model name and fader trade name are left out on purpose.

## Engine gains needed
1. **Raised module plates:** a raised plate with a polygon outline (`body.modules[].raise_mm` + outline) that carries the top print on its top, has its own finish (gloss or matte) and a chamfered edge colour. Two devices need this now (polygon plates in ddj-rev7 too).
2. **End-chamfer body:** an end-chamfer profile with a wall inset under a lipped top plate, with the face prints clipped to it (ddj-rev7 needs this too).
3. **New parts:**
   - front guards / bumpers on the front face;
   - racetrack grooves and screws on the end walls;
   - a raised bezel for `paddle_lever.housing`;
   - a knurled `ground` nut.
4. **Face sockets:** a `rotation_deg` for face sockets, such as vertical USB-A.
5. **Portrait screens:** generic portrait screen content for `display` when d > w.
6. **Bug:** `RoundedBoxGeometry.parameters` reads [1, 1, 1] in three r170. Any extra.js that finds the body by `geometry.parameters.width`, as ddj-rev7's does, silently finds nothing. This one uses the bounding box instead.
