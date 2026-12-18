# Pioneer DJ / AlphaTheta OPUS-QUAD dossier: what we got and what we could not (2026-12-18)

Verdict: this device reaches the Reloop Ready bar. All 144 top controls, 9 front parts and 20 rear parts are measured on the maker's 1:1 vector dimension sheet. That sheet shows the top, front, rear and both sides, and it reads within 0.05 mm of every published size. The 3D model is built only from dossier.json. It lines up part for part with the maker's straight-down render (1.9 px), the maker's 3/4 render and a real review photo.

The splayed, V-fronted body, the bronze grooved end panels and front band, and the tall screen housing make it read as this unit. Those shapes come from the sheet's side and front views and are drawn in model/extra.js.

Finish: the task text called it "white-accented". Every saved source shows a matte black body with copper (rose-gold) knobs, orange and white lit accents, and bronze grooved end panels and front band, so the model follows the sources. Lit look: we use the maker render's lit look (orange BEAT LOOP / IN / OUT / CUE rings, white PLAY ring, white hot-cue bars). It matches the powered review photos.

## Got
- **Manuals (20 files):**
  - Operating instructions DRI1795D, rev D, 144 pages, vector. Technical data is on p.137, the top drawing on p.28 and the front and rear on p.29.
  - The same manual in Polish, Russian and Chinese.
  - 4 quick-start guides.
  - The dimension sheet (vector, all five views, 53,854 paths) in two copies.
  - Precautions (FCC Part 15 text), WLAN channels, MIDI message list.
  - Firmware change histories v1.10 to v1.30, update guide, driver change history.
- **Pages:** 52 saved page texts.
  - Maker product page, launch news, firmware and design-award news, landing page and support pages.
  - Serato and 8 VirtualDJ pages.
  - 10 reviews: bonedo, Crossfader, Digital DJ Tips ×3, The DJ Hookup, DJ TechTools, EDM, Home DJ Studio, Producer Hive.
  - 10 retailer pages: Amazon, AVL Gear, DJ City, The DJ Hookup, Guitar Center, Vintage King, Woodbrass, zZounds, the Pioneer DJ Store and a Thomann search.
  - 12 Bop DJ spare-part pages.
- **Saved files:** 308 listed in reference_files, plus 47 recorded links.
  - 59 maker images. The straight-down render is 3300×1931, and there are rear and front renders and rear I/O and end close-ups.
  - 54 retailer copies of the press renders (up to 3300 px).
  - 89 other photos: real units from bonedo (incl. rear and 3/4), Digital DJ Tips, DJ TechTools, Crossfader and Home DJ Studio.
  - 24 diagrams and 10 internals images.
- **Published specs:**
  - 925.7 × 499.7 × 142 mm, 13.2 kg, 60 W.
  - 10.1-inch touch screen, 206 mm jogs, a 5° sloped body.
  - Wi-Fi a/b/g/n/ac and Bluetooth 4.2.
  - Full I/O (Master 1 XLR, Master 2 RCA, Zone XLR, Booth TRS, MIC 1 combo, MIC 2 combo, 2 × line/phono RCA, USB 3 / USB-C / LINK / 2 × top USB).
  - Software, FX lists and price ($2,599 now; $3,199 at launch).
- **Top panel:** 144 controls with type, position, size, height, legend and lit colour.
  - By area: rear strips 14, each deck 29, mixer 57, screen housing 15.
  - By type: 82 buttons, 40 knobs, 6 meters, 4 channel faders, 3 displays, 2 jogs, 2 tempo sliders, 2 top USB ports, 1 switch, 1 crossfader, 1 encoder.
  - There are no pads on this unit. Each deck has 8 HOT CUE keys with lit bars instead.
  - The 15 housing parts carry `base_z` and `housing_tilt_deg` (9° to the deck plane).
- **Prints:** 95 on the top: legends, frames, meter strips, printed arcs and knob scales. The brand and logo zones are `brand_mark`, left blank.
- **Other faces:**
  - Front: 9 parts. MIC 2 combo, MIC 2 OFF/ON/TALKOVER switch, its indicator, 4 knobs (MIC 2 level/hi/mid/low), PHONES 1/4" and 3.5 mm.
  - Rear: 20 parts. AC IN, power, MIC 1, LINE/PHONO CH3/CH4 L/R, SIGNAL GND, BOOTH L/R, ZONE L/R, MASTER 1 L/R, MASTER 2 L/R, lock slot, LINK, USB-C, USB 3.
  - Ends: plain bronze grooved cheeks.
- **Body:**
  - Plan: 865.4 wide at the rear and 925.7 at the front, because the sides splay 4.33°.
  - Top: a 5° plane from 109.42 mm at the rear to 72.6 mm at the V-shaped front crease, then a rounded nose, a black lip and a bronze band down to 31.2 mm.
  - Base: a base tray set back from the edges. There are 6 rubber feet of 40 × 17 × 2.72 mm, placed from the front and side views.
  - Screen housing: 344 mm wide, 142 mm high, with a 14° top. Its filleted rear curve is read as polylines from the side view.
  - The dossier also records the module plates and seams.
- **Internals:** part numbers only, from Bop DJ spare-part pages: FADB DWX4730, MXRB DWX4741, HPJK DWX4744, jog plate, encoder plate, ribbon cable, fader parts.
- **Templates:** 70 pickable parts in components.json: 37 buttons, 14 sockets, 7 knobs, 3 meters, 2 displays, 2 switches, and 1 each of encoder, jog, pitch fader, channel fader and crossfader.

## Not obtainable
- **Underside:** no image of any kind. As a result, these are estimates:
  - the foot count and positions, where a possible centre foot is not drawn;
  - the base tray depth.
- **End-on views:** no straight end-on photo or render. The sheet's side views cover the shape. The cheek rib count and colour come from angled photos.
- **Internals and certification:**
  - No teardown, iFixit guide or full service manual. Only spare-part excerpts were found.
  - No FCC ID: only the grantee code 2AM73 is known. Its one filing (2AM73-0001) more likely belongs to another unit, and its exhibits are behind a 403.
- **3D models:** two Sketchfab models are recorded as reference only. They were not downloaded, imported or traced.
- **Firmware:** no v1.32 release notes PDF.
- **Blocked sites, not bypassed:** AlphaTheta support articles, fccid.io exhibits, Sweetwater, Perfect Circuit, ProAudioStar, Musician's Friend, Sound House, CGTrader and TurboSquid. The Reverb seller photos were dropped after download, so the real-photo camera uses review photos.
- **Estimates only:**
  - heights of keys, hot-cue keys, buttons, the selector and USB covers;
  - lit colours of the hot cues (set by software);
  - channel-fader and tempo-slider travel, which are not published.
- **Published numbers that disagree** (all recorded side by side in dossier.json):
  - **Weight:** 13.2 kg (maker, manual p.137) vs 14 kg (Producer Hive) vs "near 20kg" (Digital DJ Tips launch article).
  - **Depth:** 499.7 mm published. The sheet gives 498.0 from the housing foot to the mixer front, and 499.65 in the side view including the feet. The top plate is 422.4 mm.
  - **Jog:** 206 mm (maker) vs "8 inch" (bonedo, rounded).
  - **Price:** $2,599 now vs $3,199 / £2,899 / €3,299 at launch.
  - **Other figures:** the product page's 878 × 466.1 × 118.4 mm and 13 kg belong to the XDJ-XZ comparison column, not to this unit. bonedo's 101 × 59 × 27 cm is the carton.

## Checks
- **Drawing scale:** the sheet is 1:1 at 2.834646 pt/mm. Published or labelled sizes against the vector paths:
  - width 925.7 → 925.68;
  - rear width 865.4 → 865.38;
  - depth 498 → 498.0 and 499.7 → 499.65;
  - top plate 422.4 → 422.42;
  - height 142 → 141.98;
  - 739.2 → 739.24, 146.5 → 146.55 (×2), 40 → 40.0.

  The worst case is 0.05 mm. Further checks:
  - the jog circle is 205.3–205.7 mm against the published 206 mm (−0.2 %);
  - the top slope is 5.0° on the side view against the maker's "sloped at a 5-degree angle";
  - circles on the top view are foreshortened by cos 5°, so plan y is kept and the model undoes the slope.
- **Layout drawn back over the controls** (verification/):
  - over the dimension sheet (overlay-drawing-top.jpg, private);
  - over the maker top render at 3.2398 px/mm (overlay-render-top.jpg, private);
  - plain, with no maker image under it (layout-top.png, public).

  Every control sits on its drawn and rendered part. The faders and crossfader follow the render's middle and centre positions; the drawing shows them at the bottom and at the A end.
- **Cameras solved from known control positions** (work/cam_*.json, via tools/solve_camera.py):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render, 3300×1931 (pioneerdj product image 2) | 23 | 1.86 px (about 0.6 mm; effectively orthographic) |
  | Maker 3/4 render, 3300×2086 (DJ Hookup press angle) | 19 | 4.28 px |
  | Real review photo, 2032×1219 (bonedo 03) | 19 | 4.15 px |
  | Maker rear render (orthographic rear view, 3.24 px/mm) | scale + desk line | n/a |

  The maker front render is seen from slightly above, so it was not used as an orthographic check.
- **Colour check:** we took median samples at the same pixels in the top render and in our render. After darkening the plates, the deck plate is 43 vs 41, the mixer 46 vs 36 and the rear strip 61 vs 69. In the 3/4 view the plates are within 7. In the review photo they are within 12, except one spot on the right deck (53 vs 26).

## 3D model (model/)
- **How it is built:**
  - The shared engine builds index.html from dossier.json. The page title is "In the style of a 4-channel all-in-one DJ system".
  - model/extra.js was needed. It is driven by the dossier and adds:
    - the splayed body with a V front and a rounded nose, which replaces the engine box;
    - bronze grooved cheeks and a front band with ribs parallel to the top;
    - a set-back base tray, a chamfered rear I/O plate and rear screws;
    - the screen housing with its 14° top, steep back and filleted rear curve, and cover glass;
    - plan-y preservation on the 5° top;
    - `base_z` and tilt for the parts on the housing;
    - front parts yawed onto the angled deck fronts, with our own legends;
    - a swirl-grooved cone jog, a segmented jog display and a dark ring round it;
    - metallic copper knobs (BEAT LOOP, Sound Color FX, the selector encoder with its skirt and arrows);
    - lit rings on small round keys and on CUE/PLAY;
    - hot-cue keys with a lit bar and letter;
    - the MIC 1 horizontal slide lever;
    - flip covers on the top USB ports.
  - No downloaded model was used, and no logos are drawn.
  - No console errors.
- **Renders** (model/renders/): top, front, rear, left, right, hero (3200×2000), and close-ups of the jog, the hot-cue keys and the mixer.
- **Comparisons** (model/comparisons/, private): side-by-side and 50/50 overlays against the top render, the 3/4 render, the review photo and the rear render.

## Still different
- The main screen, deck displays and jog displays show our own generic picture, not the maker UI.
- The jog touch top reads lighter than the render in the straight-down view only, because of specular light. In the angled views it matches.
- The end-panel and front-band grooves are a procedural stripe texture, not modelled grooves.
- Legends are our own text and simplified. The small scale numbers are left out, and there are no rear legends.
- Heights of keys, hot-cue keys, buttons and the USB covers are estimates. The foot layout and the underside are estimated, since no underside image exists.
- The MIC 2 switch on the front is a plain box. The SIGNAL GND terminal is a plain disc. The rear I/O plate is darker than in the maker render.
- The real unit's powered LEDs (lit jog-display segments, meter LEDs) look brighter than our flat glow.

## What the engine should gain (from extra.js)
1. Non-box bodies: a splayed plan outline, a V front with a rounded nose, and set-back base trays.
2. A ribbed or grooved trim material for ends and bands.
3. A raised screen housing behind the body, with its own tilted top and a filleted rear profile from points.
4. Plan-y preservation on tilted tops.
5. Per-control `base_z` and seat tilt for parts on a second plane.
6. Front parts on faces angled in plan.
7. A cone jog with swirl grooves and a segmented jog display.
8. A metallic copper knob material.
9. Lit rings on small round keys and on transport keys without text.
10. Hot-cue keys with a lit bar and letter.
11. Horizontal slide levers.
12. Flip covers on top USB ports.
