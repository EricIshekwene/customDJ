# Xone:96 dossier (xone-96): what we got and what we could not (2026-12-18)

Verdict: every visible control on the top, front and rear is placed from the maker's own vector dimension drawing (Weights & Dimensions sheet, page 1: top, rear, front and side views). That is 139 top controls, 57 rear and 2 front, each to about 0.3 mm. The 3D model is built only from the dossier. It lines up part for part with the maker's top render (23 points, 0.21 px), the maker's 3/4 render (17 points, 2.32 px) and a real photo (26 points, 1.47 px).

## Got
- Manuals: the vector W&D sheet (top, rear, front and side elevations, with dimensions), user guide issue 2 (41 pages, panel close-ups, spec page 36, drawing pages 37 and 38), quick start guide, factory assembly instructions ABI2 (rear) and ABI3 (base and PSU), crossfader calibration, rack kit, MIDI overview, connectivity chart, release notes and declarations of conformity.
- Images and pages: 425 files in raw/. They include the 3186x3783 straight-on top render (the user-guide SVG), the 2840x944 rear render, 10 maker 2800 px renders, retailer photos up to 2000 px, review photos up to 10368 px (DJ Hookup, bonedo, DJWORX), one underside photo (525x600), 63 saved pages and 62 recorded links.
- Specs: 336 x 410 x 109 mm, 7 kg, 6+2 channels, 4-band EQ on CH 1-4, 3-band EQ with parametric MID on A/B, 2 analogue VCFs (HPF/BPF/LPF, FREQ, RES, CRUNCH), two 12-in/12-out USB 2.0 soundcards, 60 mm channel faders, a 45 mm Innofader Mini crossfader, 100-240 V IEC power at 45 W, prices from 4 reviews, and a June 2018 release.
- Top panel: 139 controls: 60 knobs, 31 buttons, 7 chicken-head selectors, 20 meter columns, 12 toggles, 6 faders, 1 crossfader, and 2 phones sockets. Each has a position, size, height, legend, scale, lit colour and a pointer angle read off the maker render. There are 649 prints: divider lines, channel tabs, every legend and scale, screw heads and 3 brand-mark zones.
- Rear: 57 controls (20 1/4" jacks, 4 XLR, 18 RCA, 3.5 mm audio-sync out, 2 USB-B, MIDI DIN, RJ45 X:Link, IEC, power button, 2 earth posts, 4 USB/LN-PH switches, Line/HiZ switch, lock slot). Front: phones 1/4" and 3.5 mm jacks. Sides: screws, hand slots and vent slots (front 36 slots, right side 48 slots) traced from the drawing.
- Body: flat steel box, 336 x 390 mm top face, 91.94 mm above the desk, 2.04 mm top plate, 4 feet (40 mm diameter, 7.5 mm high) at 256 x 310 mm spacing.
- Internals: the part numbers on the factory sheets (base panel, PSU board, rear panel, connector board, earth posts, power button, feet) plus the maker's support pages for spares.
- Templates: 32 pickable parts in components.json: 3 knobs, 6 buttons, 1 rotary selector, 3 meters, 1 toggle switch, 2 channel faders, 15 sockets and 1 crossfader.

## Not obtainable
- No teardown, service manual, schematic or top-board photos. The Parts Identification PDF and factory sheets ABI1 and ABI4-7 were not archived. There is no FCC ID (the unit has no radio) and no iFixit guide.
- No CAD from the maker. Three Sketchfab models are recorded only; none was downloaded or used.
- Real underside: only 525x600. The rear hand slots and left-end screws are assumed to mirror the drawn right end.
- Bot walls, not bypassed: Sweetwater, B&H, Adorama, Juno, Music Store, Kirstein, Full Compass and manuals.plus.
- Dropped: channel fader 004-999X and crossfader AI11470 part numbers are not in the saved page text.
- Published figures that disagree (recorded side by side in dossier.json):
  - width: 336 mm (drawing, maker pages) vs 339 mm (user guide p.37);
  - packed size: 480 x 535 x 215 mm vs 450 x 530 x 190 mm;
  - depth: 410 mm overall vs 390 / 392 mm body.
- Estimates: A/B fader cap height, button and LED heights, rear socket protrusions, knob angles (about ±10°) and the colours of unlit LEDs.

## Checks
- Drawing scale: set by the 336.00 mm width, it gives 1.410935 mm per pt. The sheet's 1:4 scale gives 1.411111, a 0.01 % difference. Measured against the drawing's own dimensions: depth 390.09 vs 390, body 392.13 vs 392, overall 409.65 vs 410, height 109.21 vs 109, top face 91.94 vs 92, feet 39.9-40.1 vs 40, feet spacing 256.0 / 309.97 vs 256 / 310.
- Maker top render: 9.077 px/mm, giving 336 x 389.7 mm.
- Layout overlays in verification/: drawn over the drawing itself, over the maker top render and over a real top-down photo (bonedo). Every centre sits on its part. Tall knobs lean in the photo because of perspective.
- Solved cameras (work/cameras/): maker top render 23 pts, 0.21 px (about 0.1 mm; nearly orthographic); maker 3/4 render 17 pts, 2.32 px; real photo from the front, high, 26 pts, 1.47 px.

## 3D model (model/)
The model is built by the engine from dossier.json, with model/extra.js for the parts the engine lacks. It uses no downloaded model and draws no logos. The page title is "In the style of a 6-channel analogue club mixer". The engine reported no console errors.

Renders are in model/renders/: top, front, rear, left, right, hero, and close-ups of the channels, the filter and the faders. Side-by-side and 50/50 overlays from the 3 cameras are in model/comparisons/.

extra.js draws:
- vent slots;
- chicken-head selectors with a red stripe;
- coloured ring lights around the buttons;
- cap marks (MIDI 1/2, ON/OFF rings);
- dark lenses for unlit LEDs;
- centre-off toggles.

## Still different
- Lit state follows the powered maker render. Real photos show the unit unpowered: black MIDI caps and no ring lights.
- The rear LN/PH and Line/HiZ caps render dark grey; the real caps are light grey, but the engine ignores cap_color on rectangular face buttons.
- There is no USB icon print, and the MIDI DIN and RJ45 are simplified.
- The real photo's front face looks lighter grey than the maker render; the model follows the render.
- 21 hollow circles on the drawing's top view do not appear in any photo and are left out.
- Brand marks are zones only.
