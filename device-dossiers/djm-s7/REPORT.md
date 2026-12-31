# DJM-S7 dossier: what we got and what we could not (2026-12-18)

Verdict: all 120 visible controls (77 top, 17 front, 26 rear) were measured on the maker's own to-scale vector drawing (manual DRI1682B, p.9 top, p.10 front, p.11 rear). Scaled to the published 267 mm width, the drawing matches the published depth to 0.05 % and the height to 0.33 %. The 3D model is built only from the dossier. It lines up part for part with the maker's top render, the maker's 3/4 render and a real photo of the unit. The three cameras were solved to 0.1 to 2.2 px.

The batch list gives a depth of 452.2 mm. That figure is the DJM-S11's depth. Every saved S7 source says 397.4 mm.

## Got
- **Manuals:**
  - Operating Instructions DRI1682B (English, 105 pp), with the vector drawings on p.9–11 and the specifications on p.98–100;
  - DRI1682A (Polish/multilingual);
  - the quick start DRH1613A (p.2 has the same top drawing) and the addendum DRH1615D;
  - firmware and driver notes.

  That is 8 manual files and 10 diagrams.
- **Pages:** 46 saved page texts after Step 0:
  - the maker spec page (US and AU) and the launch news (19 January 2021);
  - Serato and VirtualDJ pages;
  - reviews: DJ TechTools, Digital DJ Tips (2), Crossfader, The DJ Hookup, Recordcase, DJ Life, DJ Mag;
  - retailers;
  - AVLGEAR spare-knob listings and the CGTrader listing.
- **Photos:**
  - 50 official images, including Serato's flat top and 3/4 renders;
  - 73 retailer copies of the press renders (top, angle, front-angle, front, rear);
  - 35 others: the 2317 x 3300 press top render (Crossfader copy), the press front and rear renders, and DJ TechTools real-unit photos (top, rear, front, setups).
- **Published specs:**
  - 267.0 x 397.4 x 107.9 mm, 4.5 kg / 9.92 lbs;
  - OLED FX display;
  - 16 pads (8 per channel);
  - Magvel Fader Pro;
  - 22 Beat FX;
  - Bluetooth 5.0 input;
  - Loop MIDI;
  - 2 x USB-A hub plus 2 x USB-B;
  - 48 kHz / 24 bit;
  - the full audio table from manual p.98–99;
  - 24 W;
  - MSRP USD 1,399 (DJ TechTools, The DJ Hookup; Digital DJ Tips gives USD 1,449).

  Everything is in `specs`, with conflicting figures side by side.
- **Top panel:** 77 controls.
  - Every position and size comes from the drawing (`drw`, about 0.3 mm).
  - Heights are `drw` for 70 controls, from the front elevation silhouette:
    - knob tops 104.0–107.5 mm;
    - fader caps 103.5 and 103.0 mm;
    - lever tops 102.3 mm;
    - key and pad caps 89.64 mm.
  - Heights are `est` for 7: the input selectors, PANEL/UTILITY, SHIFT, the OLED display, the cue fader and the meter.
  - There are 144 prints: legend text placed on the drawing's own glyph positions, grey print boxes, recesses, fader scales, the meter dB legends and the 6 panel screws. Four `brand_mark` zones are left blank: the maker logo, the model name, the partner logo and the fader trade name.
  - `base_z` lifts the four controls on the raised centre pod by 2.3 mm.
- **Front:** 17 controls (8 knobs, 4 slide switches, the PAIRING key, 2 indicators, 2 jacks) and 52 prints, from the p.10 elevation. The knobs protrude 9.7 mm (from the top drawing).
- **Rear:** 26 controls (23 sockets, 2 SIGNAL GND terminals, the POWER button) and 53 prints, from the p.11 elevation. RCA colours were checked on the real rear photo.
- **Body:**
  - top face 267.0 x 378.95 mm at z 87.34;
  - the gloss upper panel is **flush**: the steps in the elevation silhouette are the outer key caps;
  - centre pod 34.99 x 92.97 mm, raised by an estimated 2.3 mm;
  - the outline of the upper panel as a polygon;
  - end walls set 1.0 mm inside the top plate, vertical down to z 16.99, then chamfered 9.1 mm inward at z 5.13, with the underside at 3.85;
  - front guards protruding 10.70 mm, z 14–77;
  - 4 feet (x from the elevations);
  - 2 racetrack grooves on each end wall (`est`).
- **Variants:** "unknown". No other finish or edition appears in the saved sources; the maker spec URL is `.../djm-s7/black/`.
- **Internals:** only the AVLGEAR spare-knob part numbers (crossfader, channel fader, stoppers, insert, lever, trim).
- **Templates:** 50 pickable parts in components.json:
  - 22 buttons, 5 knobs and 1 encoder;
  - pad, channel fader, 2 crossfaders, paddle lever, display and LED meter;
  - 3 switches, 11 sockets and 1 terminal.

## Not obtainable
- **No underside:** no photo or drawing of the bottom, so the feet y positions are estimated.
- **No end views:** the end profile comes from the front and rear elevations. The two end grooves are seen only at a grazing angle in the maker 3/4 renders, so their heights and length are borrowed from the DJM-S11 end photo (same body family).
- **Hidden heights:** the input selector sliders, the cue fader cap, the PANEL/UTILITY and SHIFT caps, and the pod rise.
- **Not in the drawing:** the panel screws, so they were placed on the maker render.
- **No service material:** no service manual, teardown, FCC internal photos (the fccid.io exhibits were 403; the saved fccid page was removed in Step 0) or board pictures.
- **No usable 3D model:** the only one is a paid CGTrader bundle, recorded only. Nothing was downloaded.
- **No MIDI list published.**
- **Published numbers disagree (recorded, not forced):**
  - depth: batch 452.2 mm (the S11's figure) vs 397.4 mm in all S7 sources;
  - height: 107.9 vs 107 vs 108 mm;
  - weight: 9.92 vs 9.9 lbs;
  - mic EQ frequencies printed as LOW 10 kHz / HI 100 Hz (manual p.99, probably swapped).

## Step 0
6 files were removed, and their sources.json entries deleted (270 to 264). A table was added to raw/NOT-FOUND.md:
- `pages/bonedo.txt` (bonedo.de: 403 hotlink wall on its images);
- `pages/fccid.txt` (fccid.io: 403 challenges);
- `pages/reverb.txt` and 3 `reverb-catalog_*.jpg` images (reverb.com is documented as walled).

## Checks
- **Drawing p.9:** 1.28809 mm/pt from the 267.0 mm width.
  - Top face: 378.95 mm deep. The maker top render (7.552 px/mm from its 2016.5 px body width) gives 379.1 (+0.04 %).
  - Overall depth: 7.57 + 378.95 + 10.70 = 397.2 mm vs published 397.4 (-0.05 %).
- **Elevations p.10 / p.11:** scaled on their own outlines to 267 mm, they give 107.54 and 107.55 mm height (published 107.9, -0.33 %).
- **Symmetry:**
  - channel 2 = 266.66 - x of channel 1 (TRIM 199.85 vs 199.85);
  - pads repeat at a 30.0 mm pitch;
  - FX keys at a 16.0 mm pitch.
- **Hough circle fits on the maker top render:** 18 knobs, mean offset (-0.08, -0.19) mm and rms 0.54 mm; most sit within 0.2 mm, and the three outliers lock onto the dot rings.
- **Layout overlays** (verification/):
  - `overlay_manual-p9.jpg`, on the measuring source;
  - `overlay_maker-top-render.jpg`;
  - `overlay_real-photo_djtt-top.jpg`, a real photo through a homography fitted to 16 pads and 6 screws (rms 1.4 px).

  All three sit on the controls; the only offset is parallax on tall knobs in the photo. `layout-top-plain.png` has no maker image under it.
- **Solved cameras** (../tools/solve_camera.py; points from `tools/cam_points.py`, files in `work/cams/`):

| Camera | Points | Error |
|---|---|---|
| maker-top (press render, scaled to 702 x 1000) | 20 (16 pads + 4 corners) | 0.1 px |
| maker-angle (3/4 press render, retailer copy, 1362 x 1000) | 19 (12 pads, 4 corners, 2 screws, PHONES jack) | 2.2 px |
| real-top (DJ TechTools photo, unpowered unit, 709 x 1000) | 22 (16 pads + 6 screws) | 0.63 px |

## 3D model (model/)
`model/index.html` is built with the shared engine plus `model/extra.js`. Page title: "In the style of a 2-channel battle mixer with a screen". No logos and no downloaded model. Renders are in model/renders/:
- top, front, rear, left and right;
- hero, at dpr 2;
- close-ups of the mixer, the pads and the FX screen with the levers;
- cam_* renders from the solved cameras.

No console errors. The comparisons in model/comparisons/ hold a side-by-side and a 50/50 overlay for each camera.

extra.js was needed for:
- the flush gloss upper panel: a tint and a seam on the engine's top print inside the polygon, and a shinier material there;
- the raised centre pod (a rounded slab carrying the top print);
- the lever frames;
- the effect lever as a tall tapered block with its lit bar, instead of the engine's T-shaped paddle;
- a landscape OLED picture (our own generic drawing);
- the chamfered end profile with the wall inset, with the face prints clipped to it;
- the end grooves;
- the front guards;
- dark feet and dark domed panel screws;
- moving the slide-switch levers along x;
- turning the vertical USB-A ports.

Still different:
- **Gloss:** the maker render shows diagonal reflections on the upper panel; ours is a plain dark gloss.
- **Lit colours:** pads and keys are lit as in the maker render. The real unit is white or grey when idle.
- **Simplified parts:**
  - the SIGNAL GND nuts are drawn as flat discs (engine `ground`);
  - the PAIRING key has no Bluetooth rune;
  - the rear plate's screws are not drawn;
  - the input selector and MIC slide switches are simple blocks;
  - the face knob scales are not printed.
- **Lever:** the block shape (taper, height 15 mm) is inferred from the renders and the front silhouette.
- **Type:** the legend type is our own condensed face, so it reads smaller than the maker's.
- **Brand marks:** left out on purpose.

## Engine gains needed
1. **Body and modules:**
   - a flush gloss zone with a polygon outline (`upper_panel_outline` with `raise_mm: 0`) as an engine feature, plus raised module plates (S11, S7, ddj-rev7);
   - the end-chamfer body with a wall inset (S11, S7).
2. **paddle_lever:** a `boot` (slot) size, drawn as a tapered block from the slot to the paddle top.
3. **Slide switches:**
   - honour `slider.x` / `positions` (top and face);
   - honour `rotation_deg` in overlay_layout.py too, which ignores it now.
4. **New parts and icons:**
   - front guards and end grooves (shared with S11);
   - a `bluetooth` cap icon;
   - a knurled `ground` nut;
   - top screws with a size and finish (the engine draws 1.4 mm nickel discs).
5. **Bug:** the encoder's `ring_dia` paints a dark base that hides a silver `recess_ring` print. Here BROWSE drops `ring_dia` and draws the ring as a print.
