# Pioneer DJ DJM-A9 dossier: what we got and what we could not (2026-12-18)

Verdict: this mixer reaches the Reloop Ready bar. All 132 top controls, 41 rear and 2 front parts are measured on the maker's vector drawings. The top comes from quick start DRH1701A p.1, which is the same drawing as manual DRI1785B p.9 without callouts. The front and rear come from manual p.10. Both are scaled to the published 407.4 mm width. The 3D model is built only from dossier.json. It lines up part for part with the maker's top and 3/4 renders and with a real 3/4 photo.

## Got
- **Manuals:** operating instructions rev B (English, with the p.89–91 specifications, the p.9 top drawing and the p.10 front and rear drawings), an English rev A (third party), a Polish rev A, the quick start guide (vector top drawing, no callouts), the addenda, the MIDI message list, the update guide, change histories and the Serato connection guide.
- **Pages:** maker product page and launch news, 4 firmware news items, 87 AlphaTheta FAQ pages, Serato and VirtualDJ pages, reviews and news (bonedo, Crossfader, Digital DJ Tips, DJ TechTools, djing, Record Case, Shimamura, Gizmodo JP, EDM.com, Mixmag, MusicTech), and 9 retailer pages (Chuck Levin's, Music & Arts, Andertons, DJ City AU, Gear4music and others).
- **334 saved files and 47 links** (raw/sources.json). Among them: maker renders (top, front, rear, 3/4, the full-colour 3/4 press render) and real-unit photos of the top, 3/4, front, both sides, the underside and the EU/JP label (bonedo).
- **Published specs:**
  - 407.4 x 458.3 x 107.9 mm, or 140.7 mm high with the antenna up. 10.2 kg.
  - AC 110–240 V, 61 W.
  - 96 kHz. 32-bit A/D on the channels; 32-bit D/A on master, booth, rec and send.
  - S/N ratio and THD; input and output levels.
  - EQ ranges for the channels, mic and booth.
  - Wi-Fi a/b/g/n/ac and Bluetooth 5.0.
  - USB: 2 x (B + C) for computers, plus USB-A at 5 V / 2.1 A.
  - 14 Beat FX, 6 Sound Color FX, 3 mic effects plus reverb.
  - Box contents; launch date 2023-02-28; prices.
- **Top panel:** 132 controls with type, position, size, height, legend and lit colour.
  - By type: 48 buttons, 37 knobs, 17 meters and indicators, 9 slide switches, 7 sockets, 6 rotary selectors, 4 channel faders, and one each of crossfader, display, touch strip (X-PAD) and encoder.
  - Prints: 293 legends, scale figures, fader-scale lines, knob arcs, frames and screws. 3 brand-mark zones are left blank.
- **Other faces:**
  - Rear: 40 sockets and the power key, with 19 printed legends. There are 2 signal-ground posts, which stand 13.5 mm proud.
  - Front: PHONES B (1/4 in and 3.5 mm) in an oval recess, the fascia step, and 8 screws.
  - Sides: 6 screws and 78 vent slots per side (from a straight-on side photo).
  - The antenna stands on an arm 29.8 mm behind the rear edge.
- **Body:**
  - Top face 407.4 x 423.8 mm: the top plate is 418.4 mm deep, plus a 5.4 mm fascia band.
  - Top face 87.5 mm above the desk; feet 2.05 mm, Ø18.8.
  - 20 black top screws.
  - The underside, materials and colours come from photos.
- **Internals:** the ESS converters (maker launch news) and Gizmodo Japan's close-up of them. The radio module (Silex N6C-PMACS) is kept only as an estimate: the US label photo and the fccid.io pages it was read from were removed.
- **Templates:** 72 pickable parts in components.json, each with editable settings: 37 buttons, 15 sockets, 5 meters, 4 knobs, 4 switches, 2 rotary selectors, and one each of channel fader, crossfader, display, touch strip and encoder.

## Not obtainable
- No teardown, service manual, exploded view or schematic. No FCC ID of the mixer's own was found, so there are no FCC internal photos.
- No board or spare-part numbers: the only list (an AVL Gear search page) was fetched past a block and removed.
- No straight-on side or underside drawing. The foot y positions come from one underside photo (±3 mm).
- These heights are estimates: booth EQ knobs, fader caps, keys and the Beat FX selector cap.
- The USB B port layout under its closed cover is assumed to match port A.
- No usable 3D model. A Sketchfab model and a 3D Warehouse model are recorded only, not downloaded.
- Blocked and not bypassed: see raw/NOT-FOUND.md.
- **Removed on 2026-12-18** because they were fetched past a block (listed in raw/NOT-FOUND.md): 100 files and 1 link from Reverb (35), The DJ Hookup shop (17), Guitar Center (11), zZounds (11, including the 2669 px top render), Leisuretec (6), Vintage King (6), Turntable Lab (4), Pioneer DJ Store (3), fccid.io (3), AVL Gear (2) and one each from Equipboard, Musician's Friend and Newegg. Redone: the top camera, both top comparisons and the top overlay (now on the DJ City AU copy of the same maker render); the screws, material notes and lit colours that cited the zZounds copy were re-checked on that copy; the current US price now cites Chuck Levin's. The AVL board and part numbers and the radio module's label reading could not be re-sourced.
- Published numbers disagree. All are recorded side by side in dossier.json:
  - **Depth:** 458.3 mm is the 423.8 mm body plus the antenna base 34.48 mm behind the rear edge. The drawing gives 458.28 mm in all.
  - **Height:** 107.9 mm is to the tops of the knob pointer ridges. The top face is at 87.5 mm, and the antenna stands up to 140.7 mm.
  - **Rounded figures:** 407 x 458 x 108 mm (bonedo, Digital DJ Tips). Weight 10 kg / 22 lb against 10.2 kg / 22.5 lb (22.49 lb at Chuck Levin's, which lists W x H x D).
  - **Price:** $2,699 at launch (£2,469, €2,799), then $2,799 in reviews and $2,899 at current US shops.
  - **Front fascia overhang:** 5.4 mm on the drawing, about 3 mm by eye on a side photo.

## Checks
- **Drawing scale** (body width = 407.4 mm, k = 1.393721 mm/pt):
  - The plan depth including the antenna is 458.28 mm against 458.3 published (−0.004 %).
  - In the front view at its own width scaling, the knob ridges are at 107.9 mm (published 107.9) and the antenna tip at 140.70 mm (published 140.7).
  - Parts come out as round CAD sizes: keys 14.60 x 9.90, CUE 18.40 x 9.50, knobs 16.00, meters 3.40 x 99.20, screen frame 70.00 x 59.50, channel pitch 43.00, fader scale 44.00, XLR 22.00.
- **Layout drawn back over the controls** (verification/): the drawing (overlay-top-drawing.jpg), the maker top render, DJ City AU copy, at 5.4102 px/mm (overlay-top-maker-render-djcityau.jpg; 20 lit keys and indicators sit 0.08 mm median from the layout) and a real top photo with a homography (overlay-top-real-photo.jpg). These three are private because the source image sits under the overlay. layout-top-plain.jpg has no image under it and is public.
- **Cameras solved from known control positions** (work/cameras/*.solved.txt):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render (DJ City AU copy, 920 px) | 24 (20 lit keys and indicators, 4 corners) | 0.24 px (0.11 mm) |
  | Maker 3/4 press render (1053 px) | 14 | 3.39 px |
  | Real 3/4 photo, bonedo (1600 px) | 13 | 3.87 px |

## 3D model (model/)
- **How it is built:**
  - The shared engine builds index.html from dossier.json. The page title is "In the style of a 4-channel club mixer".
  - model/extra.js adds what the engine cannot draw, driven by the dossier:
    - the closed sliding USB covers (the ports stay in the dossier);
    - black top, front and side screws;
    - the black glass of the effects section and the X-PAD strip with its dotted line;
    - left-right and 3-position slide-switch levers;
    - LED dots, lit rings and raised bezels on the round keys;
    - dark legends on the fully lit CUE A keys;
    - white fader-cap stripes and metal COLOR caps;
    - gold headphone bushes and the raised USB-A bezel;
    - the upright antenna on its arm and hinge.
  - No downloaded model was used, and no logos are drawn.
  - The look is lit, as on the maker renders: meters full, keys lit.
  - No console errors.
- **Renders** (model/renders/): top, front, rear, left, right, hero (dpr 2), and close-ups of the channel strips, the faders and crossfader, the effects section, and the buttons (mic FX and Sound Color FX). The pads and jog do not exist on this unit. Our renders from the three solved cameras are in renders/cameras/.
- **Comparisons** (model/comparisons/, private): side-by-side and 50/50 overlays against the maker top render (DJ City AU copy; solved camera and orthographic), the maker 3/4 render and the real 3/4 photo.
- **Still different:**
  - The screen shows our own generic picture, not the maker UI.
  - The engine's legend font is narrower than the maker's.
  - The fader caps are flat boxes; the real caps are taller, with a sloped front.
  - The channel fader curve and crossfader curve icons are left out.
  - The front fascia and the lower front panel are one flat face with a printed step.
  - The antenna is shown upright; the side photo shows it folded back.
  - The ground posts are plain cylinders.

## What the engine should gain
- Slide switches that move left-right or have 3 positions: a lever position along the long axis.
- Lit rings and LED dots on round keys, and raised key bezels.
- A legend in dark ink on fully lit keys, with no dimming plane.
- Wide fader-cap stripes.
- Screws on vertical faces from `screw_heads` prints.
- An antenna part.
- A non-reflective option for glass prints.
