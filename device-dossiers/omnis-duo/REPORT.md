# AlphaTheta OMNIS-DUO dossier: what we got and what we could not (2026-12-18)

Verdict: this device reaches the Reloop Ready bar. All 70 top controls are measured on the maker's vector drawing (operating manual DRI1882B, cover p.1, which is the p.25 top view without callouts), scaled to the published 500 mm width. The front and rear faces come from the p.27 vector elevations at the same scale. The 3D model is built only from dossier.json plus model/extra.js. It lines up part for part with the maker's top and 3/4 renders and with a real top photo.

## Got
- **Manuals:**
  - operating manual DRI1882B (EN, 134 pp; vector top, front and rear drawings) and DRI1882A;
  - the RU and ZH-CN manuals;
  - quickstarts DRH1769A and DRH1771A, and the precautions sheets;
  - the WLAN channel sheet, the MIDI message list, and the streaming, rekordbox and Serato guides.
- **Pages (75 texts):**
  - maker product, specs, landing, news and help-center pages;
  - the full manual text;
  - Serato and VirtualDJ pages;
  - the AVLGEAR parts list (39 parts) and the FCC module page;
  - reviews (bonedo, Digital DJ Tips, Crossfader, DJTT, DJ Life, gearnews, recordcase, Red Dot and others) and retailers.
- **578 saved files (dossier `reference_files`), plus 44 recorded links:**
  - 176 maker images: CGI at 3500 x 2994 (top, 3/4, front 3/4, rear), a straight rear elevation at 4096 px, and landing frame sequences;
  - 138 retailer images;
  - 144 other photos, including bonedo's real unit (top, front, sides, rear and **one underside photo**);
  - 22 diagrams;
  - 4 spare-part photos;
  - 18 manual files.
- **Published specs:**
  - 500 x 307 x 71 mm, 4.6 kg;
  - 7-inch capacitive touch screen;
  - 47.52 Wh built-in battery, about 5 h play and about 3 h charge;
  - USB-C PD 45 W input;
  - Wi-Fi a/b/g/n/ac and Bluetooth 5.2;
  - full I/O, launch date (2024-01-25) and prices.
- **Top panel:** 70 controls, every one with position tagged drw (about 0.3 mm):
  - by type: 24 buttons, 17 knobs, 16 pads, 5 faders, 3 encoders, 2 jogs, 2 meters and 1 display;
  - heights: 57 drw (front view) and 13 est;
  - each carries its legend, lit colour, cap shape (D keys, pill keys, round keys) and label widths.
- **Prints:** 188 legends, scale dots, tick marks, arcs and frames.
- **Other faces:**
  - Rear: 13 items (USB-C power with its cable hook, SD, USB-A, USB-C PC, the Kensington slot, MASTER 1 XLR pair, MASTER 2 RCA pair, MIC 1 and MIC 2 with ATT knobs), all drw.
  - Rear prints: 21 (9 drw, 12 est).
  - Front: the 1/4-inch and 3.5 mm PHONES jacks (drw).
  - Left and right ends: plain.
- **Body:**
  - a 3.3 mm top-plate lip (z 53.7 to 57.0) over drafted walls (498 mm below the lip);
  - R12 bottom rounding at the ends and about R3 front and rear;
  - plan corner radius 10.2 mm;
  - 5 feet (4 corners plus 1 centre, from the underside photo);
  - module plates and seams around the screen module;
  - indigo top and body colours.
- **Internals:** spare-part numbers (AVLGEAR) and the wireless module (FCC ID N6C-SDMAX, from the underside label). All are tagged 3p.
- **Templates:** 29 pickable parts in components.json: 11 sockets, 7 buttons, 3 faders, 2 knobs, 2 meters, and one each of encoder, display, jog and pad.

## Not obtainable
- No teardown, schematic or service manual. Internals are part numbers only.
- No side or end drawing and no straight side photo. The end shape is taken from the front and rear views plus photos.
- Only one underside photo exists. Which edge is the rear in that photo is assumed, so the foot y positions are ±3 mm.
- No published jog size. 134.52 mm comes from the drawing only.
- No published key heights, apart from those the front view shows.
- The charging LED colour is not stated.
- The rear icons are only approximate, so they are not drawn.
- No downloadable 3D model of this unit; nothing was imported.
- Published numbers disagree. All are recorded side by side in dossier.json:
  - **Dimensions:** the maker, the manual and bonedo all give 500 x 307 x 71 mm. A Musikhaus Korn search snippet gave 498 x 57 x 306, but it is in no saved page, so it is kept only as a note. The drawing does give 498.0 wide below the lip and 57.0 to the top face; those values are tagged drw.
  - **Screen:** the maker gives 7 inch; bonedo gives 7.1 inch. The drawing gives 6.98 inch (active area).
  - **Jog side:** the p.27 front view reads as a near-vertical knurled wall. The photos and the maker 3/4 render show a cone. Both readings are in `band_profile`, and the model uses the cone.

## Checks
- **Drawing scale:**
  - The outline is 419.545 x 257.602 pt, which gives 500.0 x 307.0 mm (published 500 x 307) at k = 1.191767 mm/pt.
  - Desk to the tops is 71.03 mm against 71 published.
  - The tempo scale is 60.0 mm against bonedo's "6 cm".
  - The screen active area is 6.98 inch against 7 published.
  - The front-view lip is the same 419.545 pt, so all views share one scale.
- **Layout drawn back over the controls** (verification/, private):
  - the drawing (overlay_drawing_p1.jpg);
  - the maker top render (overlay_maker_top_render.jpg, corners fitted at 6.354 px/mm);
  - a real bonedo photo (overlay_photo_bonedo06.jpg).
- **Cameras solved from known control positions** (work/cam-*.json):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render | 20 (corners, jog rings, 14 meter LEDs) | 0.15 px on 3500 px |
  | Maker 3/4 render | 29 | 1.34 px on 3500 px |
  | Real bonedo top photo | 11 | 2.43 px on 2560 px |

## 3D model (model/)
- **How it is built:**
  - The shared engine builds index.html from dossier.json with `--extend model/extra.js`. The page title is "In the style of a portable 2-channel all-in-one DJ system".
  - model/extra.js adds what the engine cannot draw, driven by the dossier:
    - the shell with separate end (R12) and front/rear (R3) bottom rounding;
    - wide-font legends redrawn at the measured widths;
    - navy round keys with icon legends (Bluetooth, skip, headphones, play/pause, power, CUE);
    - D-shaped keys and framed pill keys;
    - letters on the pads;
    - knob dot pointers;
    - a matte screen glass;
    - the jog: a knurled cone band, a flat top and a lit ring;
    - the rear legends.
  - No downloaded model was used, and no logos are drawn (brand_mark zones only).
  - No console errors.
- **Renders** (model/renders/): top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads and mixer.
- **Comparisons** (model/comparisons/, private): side-by-side and 50/50 overlays against the maker top render, the maker 3/4 render and the real top photo.
- **Still different:**
  - Fader positions follow the drawing. The maker render shows the channel faders up and the crossfader centred.
  - The screen shows our own generic picture, not the maker UI.
  - The real unit is greyer and less saturated than the maker's navy, and the maker's walls are darker.
  - The jog ring glow is weaker than in the render.
  - There are small legend kerning differences (MIC 1, CUE/MASTER, the ON/OFF slash).
  - The rear icons are not drawn.
  - The face sockets sit about 0.4 mm off the drafted wall.
  - 13 key heights are estimates.
