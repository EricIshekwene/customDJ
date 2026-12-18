# DDJ-FLX4 dossier: what we got and what we could not (2026-12-18)

Verdict: all 88 visible controls (79 top, 8 rear, 1 front) are placed from the maker's own vector drawings in the English manual, to about 0.3 mm. The 3D model is built only from dossier.json and lines up part for part with the maker's top and 3/4 renders and with a real photo (solved cameras, 50/50 overlays in model/comparisons/).

## Got
- Manuals (raw/manuals/): operating instructions DRI1804A (EN, with vector top, deck, mixer, rear and front drawings and the spec table, p.159–160), RU and ZH-CN editions, two quick starts, two precautions addenda, MIDI message list, firmware change history and update manual, knob-centre guide, the official spec sheet, and six software hardware diagrams (rekordbox, rekordbox iOS/Android, djay, Traktor Play, Serato).
- Pages (raw/pages/): maker product pages (black and white), press release 2022-11-08, 15 AlphaTheta support articles, 5 reviews (bonedo, Crossfader, Digital DJ Tips, Home DJ Studio, Magnetic), Serato, Mixxx and VirtualDJ pages, one retailer page (Coolblue). DDJ-400 sibling pages in sibling-ddj-400/.
- Images: 55 photos (28 maker, 6 retailer including the Coolblue 2048 px tight crops of the maker top, front and rear elevations, 21 review) and 25 diagrams (Mixxx SVGs, Serato gallery, VirtualDJ). 132 files and 23 links recorded in dossier.json.
- Full published spec table: 482 x 272.8 x 59.2 mm, 2.1 kg, USB bus power (5 V, 500 mA) or a USB-C adapter (9 V, 3 A), a device port marked 5 V 3 A output, 16/24 bit at 44.1/48 kHz, master RCA, 6.35 mm mic (TS/TRS), 3.5 mm headphones, Bluetooth MIDI for mobile, software list, price.
- Top panel: 79 controls (deck left 23, mixer 33, deck right 23) with type, position, size, cap height, legend and lit colour; 197 printed graphics (legends, frames, scale rules, arcs, recess rings, brand-mark zones). Rear 8 (lock slot, MIC ATT., MIC jack, master RCA L/R, Android MONO/STEREO switch, two USB-C) with x, height above the desk and the rear legends. Front 1 (3.5 mm headphones).
- Body: top face 482.0 x 267.30 mm, 39.98 mm to the top face, top-plate lip 6.7 mm, drafted lower walls, 10.17 mm corners, three module panels with seams, 4 feet.
- identity.variants: DDJ-400 (2018), the earlier unit on a similar chassis: same layout per reviews; black and glossy, no SMART keys or MIC LEVEL, USB-B, no Bluetooth, 272.4 mm deep.
- Internals: functions only. The service part numbers came from AVL Gear pages that were fetched past a block; they were removed and the part-number fields are now empty `est` entries.
- Templates: 35 pickable parts in components.json (16 keys, jog, pad, pitch, channel and cross faders, encoder, 3 knobs, 2 meters, 2 switches, 6 sockets).

## Not obtainable
- No underside view anywhere (maker, retailers, reviews, 4 Reverb listings since removed); eBay blocked. Feet front/back positions are estimates.
- No straight end views; the end profile comes from the front and rear elevations.
- No teardown, service manual, schematic or FCC ID (no grant found under the maker's grantee code), so no internal photos.
- No published fader lengths or jog diameter from the maker. Slot and scale lengths are measured; travel is estimated.
- No free 3D model (all Sketchfab and RenderHub listings paid or not downloadable); nothing downloaded or traced.
- Blocked retailers listed in raw/NOT-FOUND.md.
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 41 files and 7 links from Serato Support (8), Pioneer DJ Store (8), MusicRadar (1), zZounds (6), Reverb (3), AVL Gear (8) and Amazon (7). Redone: the top, front and rear comparisons and the top overlay now use the Coolblue copies of the same maker renders; the real-photo camera was solved again on a bonedo review photo; the gold-edition colour, the DDJ-400 difference, the housing colour note and the price were re-sourced; the AVL part numbers could not be re-sourced.
- Conflicting figures recorded side by side in dossier.json: weight 2.1 kg / 4.6 lb vs 4.9 lb (spec sheet, Crossfader) vs 2 kg / 5 lb (DJTT); jog "5-inch" (Serato) vs 111.6 mm (Home DJ Studio; the drawing shows that is the top plate).

## Checks
- Measuring source: manual p.11 (vector, 1,796 paths), scaled by the 482 mm width. Body depth 267.30 mm; with the rear parts 272.12 mm vs the published 272.8 mm (-0.68 mm, -0.25 %). Rear elevation p.34 (own scale): height 59.26 vs 59.2 mm (+0.1 %).
- Maker top render (Coolblue copy, 4.249 px/mm): top face depth 267.7 vs 267.30 mm (0.15 %); lit keys and pads within 0.26 mm (median) and 0.57 mm (max) of the dossier. Jog top plate 112.2 mm vs Home DJ Studio 111.6 mm (+0.5 %).
- Mixxx SVG (third party, cross-check only): same outline, 266.86 mm deep at 482 mm (-0.16 %), corners 9.69 vs 10.17 mm.
- Right deck: one offset, +314.70 mm (drawing +314.27 to +314.88; Coolblue render +313.9 to +315.3, median +314.9).
- Layout drawn back over the drawing and the maker top render (verification/); every control sits on its part.

## 3D model (model/)
Built by the shared engine from dossier.json, plus model/extra.js for what the engine cannot draw yet: edge-lit pads with dark tops and grey sides, jog centre print (silver ring and 120-tick ring), jog rim dimples on the slope, CUE/PLAY spun faces with full-size legends, orange SMART faces with dark text, the rotated SEARCH legend, rear and front face legends on the drafted shell, and a low rear fill light. Renders: top, front, rear, left, right, hero, close-ups of jog, pads and mixer. No console errors.
Cameras (OpenCV solvePnP): maker 3/4 15 points, 0.91 px; real bonedo photo 25 points, 4.81 px (work/cams/real_bonedo01.json). The maker top, front and rear elevations are framed orthographically by matching silhouettes (Coolblue copies). Side-by-side and 50/50 overlays for all five.

## Still different
- Legend font is the engine's condensed bold; the real panel uses a lighter grotesque.
- Knobs use the engine's ribbed cap; the real knobs have a fluted grip with a white pointer.
- BEAT FX CH SELECT is a 3-position slide; the engine slide has 2 positions (shown at "1").
- MIC jack nut is black; the real one is gold.
- Maker and partner logos are left out on purpose (jog centres, mixer, rear).
- Lit colours follow the powered maker render; daylight photos show unlit white/grey keys and pads.
- Heights of the pads, SHIFT, SMART keys, meters and the slide switch, feet positions and fader travel are estimates.
