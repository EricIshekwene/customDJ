# Pioneer DJ XDJ-RX3 dossier: what we got and what we could not (2026-12-18)

Verdict: the third device reaches the Reloop Ready bar. All 147 top controls are measured on the maker's vector drawing (operating instructions rev C, p.19), scaled to the published 728.1 mm width. The 3D model is built only from dossier.json and lines up part for part with the maker's top and 3/4 renders and with a real unit photo (bonedo review). The tilted 10.1-inch screen, its housing and the browse wing are what make it read as this unit; they are drawn from the p.20 front and rear views.

## Got
- **Manuals:** operating instructions rev C (current, with technical data, the p.19 top drawing and the p.20 front and rear drawings) and rev B (Full Compass); a Polish rev A; 4 regional quickstarts plus the addendum; MIDI message list; firmware update guide; firmware and driver change histories; the XDJ-RX2 manual as a sibling.
- **Pages (51 texts):** maker product page, launch news and 7 firmware news items, 8 AlphaTheta support pages, 7 Instrumental Parts service pages, Serato and 10 VirtualDJ pages, 11 reviews (bonedo, Crossfader, Digital DJ Tips, DJ Hookup and others), 5 retailers.
- **263 saved files:**
  - 25 maker images and 32 retailer photos (maker renders served by Long & McQuade, Bop DJ, Korn and DJ City, including a 1750 px top render);
  - 76 other photos (real units, including front-left and rear 3/4 views);
  - 27 diagrams;
  - 38 internals files (service exploded views 9.1 to 9.5, spare-part photos);
  - 14 manual files and 51 page texts.
  - 25 more links are recorded.
- **Published specs:**
  - 728.1 x 118.4 x 469.5 mm, 9.3 kg;
  - 10.1-inch 1280 x 800 touch screen;
  - 14 Beat FX, 6 Sound Color FX, 8 Release FX;
  - 2 x USB-A and 1 x USB-B;
  - AC 110-240 V, 54 W;
  - 24 bit / 44.1 kHz, plus S/N and THD per input;
  - full I/O, box contents (manual p.7), operating range, launch date and price.
- **Top panel:** 147 controls with type, position, size, height, legend and lit colour, measured on the drawing (about 0.3 mm). The screen keys and browse wing carry `base_z` and `tilt_deg`. By type: 84 buttons, 24 knobs, 16 pads, 5 switches, 5 meters, 2 sockets, 2 jogs, 2 pitch faders, 2 channel faders, 2 rotary switches, 1 crossfader, 1 encoder and 1 display.
- **Prints:** 137 legends, lines, frames and scale-end labels.
- **Other faces:**
  - Rear: 24 items (power button, AC inlet and 22 sockets on a recessed bay).
  - Front: 2 PHONES jacks.
  - Left end: no I/O; a maker logo (seen on a real unit photo, not drawn).
  - Right end: a brand-mark zone only.
- **Body:**
  - slab 38 to 77.5 mm, with a lower box and a recessed rear bay;
  - screen glass rising from 79.0 to 118.4 mm at 12.8°, with a browse wing at 13.0°;
  - 4 compound feet (67 mm metal cylinder on a rubber base, foot x from the drawing);
  - module plates and their colours.
- **Internals:** assembly and part numbers from the service parts lists (MAIN DWX4531, PAD, jog, fader and USB boards; chassis and feet).
- **Templates:** 70 pickable parts in components.json, each with editable settings: 34 buttons, 13 sockets, 7 knobs, 4 meters, 3 switches, 2 rotary switches, and one each of display, encoder, jog, pad, pitch fader, channel fader and crossfader.

## Not obtainable
- No teardown, iFixit guide or schematic. The service manual (SM-XDJRX3) is paid. Exploded view 9.9 (LCD) and control panel 3/3 are not published. There is no FCC ID because the unit has no radio.
- No straight-on side drawing or photo, and no underside photo. As a result, these are estimates:
  - foot y positions (40 / 338 mm, about ±10 mm);
  - the front edge of the lower box;
  - the depth of the rear bay (16 mm);
  - button and pad heights.
- No 3D model of this unit except a rough Sketchfab scan (CC BY). It is recorded as a reference only and was not imported.
- Blocked and not bypassed: Sweetwater, Thomann (geo), Guitar Center search, Scan, ProAudioStar, MusicRadar; see raw/NOT-FOUND.md.
- **Removed on 2026-12-18** because they were fetched past a block (listed in raw/NOT-FOUND.md): 88 files and 1 link from Reverb (39, through its API), Amazon (13), Pioneer DJ Store (7), Guitar Center (7), Woodbrass (7), zZounds (7, including the 2300 px top and 3/4 renders), Vintage King (5) and one each from Equipboard, Musician's Friend and Leisuretec. Redone: all three cameras and comparisons and both verification overlays (now on the Long & McQuade top render, the pioneerdj.com 3/4 render and a bonedo photo); the 97 prints, 2 indicators, 4 switch levers and 6 material notes that cited the zZounds top were re-checked on the Long & McQuade copy of the same render; the foot, end-face, rear-bay and rating-label notes that cited Reverb photos now cite bonedo photos or the maker 3/4 render (still estimates); the Equipboard jog size, the Leisuretec on-jog display size and the zZounds price note were dropped.
- Published numbers disagree. All are recorded side by side in dossier.json:
  - **Depth:** the maker gives 469.5 mm. The drawing gives 466.4 mm (top face plus housing at the glass edge). The render gives 470.0 mm (it includes the housing's rear slope).
  - **Jog:** the drawing gives 152.5 mm (rotating part). bonedo gives 154 mm; the maker gives no size.
  - **Weight:** the maker gives 9.3 kg; bonedo says "knapp 9 kg".
  - **Screen resolution:** the maker gives 1280 x 800; bonedo writes 1200:800.
  - **BEAT FX selector skirt:** the drawing shows a 19.1 mm outer circle, but the render shows no skirt wider than about 16 mm. The model uses 16.2 (est).

## Checks
- **Drawing scale:**
  - The front-view height is 118.41 mm against 118.4 published.
  - The tempo scale is 100.0 mm against bonedo's 100 mm.
  - The channel-fader scale is 44.0 mm against bonedo's 45 mm (-2.2 %; scale against travel).
  - The screen is 216.2 mm wide against about 217.0 mm for a 10.1-inch 16:10 panel.
  - The top-face depth is 377.97 mm on the drawing and 378.0 mm on the render (Long & McQuade copy).
- **Layout drawn back over the controls** (verification/, private): the drawing (overlay-drawing-p19.jpg), the maker top render (overlay-render-top-longmcquade.jpg; lit keys and pads 0.26 mm median) and a real photo (overlay-real-photo-bonedo73.jpg).
- **Cameras solved from known control positions** (work/cameras/*.solved.txt):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render (Long & McQuade copy) | 26 | 0.42 px (0.22 mm) |
  | Maker 3/4 render (pioneerdj.com) | 38 | 2.21 px on 1792 px |
  | Real unit photo (bonedo) | 27 | 4.46 px on 2032 px |

## 3D model (model/)
- **How it is built:**
  - The shared engine builds index.html from dossier.json. The page title is "In the style of a 2-channel all-in-one DJ system".
  - model/extra.js adds what the engine cannot draw, driven by the dossier:
    - the stepped body, the recessed rear bay and its labels;
    - the compound feet;
    - the housing standing out behind the body, the browse wing with its legends, and the cover glass;
    - per-control tilt on the glass and wing;
    - LED dots;
    - metal CUE/PLAY caps in a wide lit ring;
    - the jog rim with 20 scallops;
    - edge-lit pads;
    - left-right slide-switch levers.
  - No downloaded model was used, and no logos are drawn.
  - No console errors.
- **Renders** (model/renders/): top, front, rear, left, right, hero, and close-ups of the jog, pads, mixer, and screen with the wing.
- **Comparisons** (model/comparisons/, private): side-by-side and 50/50 overlays against the top render, the 3/4 render and the real photo.
- **Still different:**
  - The screen and on-jog displays show our own generic picture, not the maker UI.
  - The finish reads mid-grey under the engine's studio light, where the maker's renders are near-black.
  - Knob caps lack the knurled metal tops.
  - Small scale numbers are simplified.
  - Button heights, the rear-bay depth and the foot y positions are estimates.
