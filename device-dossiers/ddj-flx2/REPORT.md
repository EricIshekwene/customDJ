# DDJ-FLX2 dossier: what we got and what we could not (2026-12-18)

Verdict: all 50 visible controls (44 top, 2 rear, 4 left end) are placed from the maker's own vector drawings in the English manual, to about 0.3 mm. The 3D model is built only from dossier.json and lines up part for part with the maker's top and 3/4 renders, the maker's rear and left-end elevations, and a real photo of a powered unit (solved cameras, 50/50 overlays in model/comparisons/).

## Got
- Manuals (raw/manuals/): operating instructions DRI1917A (EN, vector top p.12, deck p.13, mixer p.19, rear p.24, left side p.25, spec table p.141), ZH-CN and JA editions, quick starts, addenda, MIDI message list, five software hardware diagrams, and the maker's 14-page service manual DRT2026 (checks, knob parts, firmware, exterior parts).
- Pages (raw/pages/): maker product and news pages, 24 AlphaTheta support pages, 13 reviews (bonedo, Crossfader, Digital DJ Tips, DJ LIFE, Mixdown x2, gearnews, EDM.com, DJBox, ALIA, On The Rise, Beatportal, MusicRadar news), Serato and VirtualDJ pages, 18 retailer pages and the AVL Gear jog-plate part.
- Images: maker top / rear / left-end / front-angle renders (3500 px), 13 hot-spot close-ups, Serato gallery, zZounds CGI set, retailer galleries, the bonedo set (powered and unpowered real unit), service-manual pages. 250 files and 23 links recorded in dossier.json.
- Published spec: 383.2 x 208 x 48.2 mm, 1.2 kg, USB-C bus power 5 V 500 mA, 16/24 bit at 44.1/48 kHz, 3.5 mm master and headphones outputs, Bluetooth LE MIDI, software list, price ($179 / GBP 159 / EUR 189).
- Top panel: 44 controls (deck left 14, mixer 16, deck right 14) with type, position, size, cap height, legend and lit colour; 108 printed graphics (legends, frames, tapering fader rules, EQ ticks, tapered CFX arcs, bezels, rotated SEARCH legends, icons, 2 brand-mark zones). Rear 2 (USB-C, Kensington) with icons; left end 4 (master out, master level, headphones out, headphones level). Front and right end plain.
- Body: top face 377.94 x 207.91 mm (383.2 mm with the left-end knobs), 29.40 mm to the top face, vertical walls to 7.45 mm then a chamfered pan (rear wall straight down), 7.84 mm corners, two seams, 4 feet from the rear and side elevations.
- identity.variants: none found (one black version). The DDJ-200 is recorded as the predecessor, not a variant (MusicRadar, DJTips, bonedo), with the one sourced difference (no audio interface).
- Internals: service-manual knob parts (DAA1501 x 8, DNK6839 x 2, DAC3440 x 3), fitting specs, power check (SMART FADER flashes outside 4.2-6 V), firmware USB IDs; jog plate DAH3457 (3p).
- Templates: 16 pickable parts in components.json (5 keys, jog, pad, tempo, channel and cross faders, 2 knobs, LED, 3 sockets).

## Not obtainable
- No underside view: the only underside photos (Reverb) were fetched past a block and removed in Step 0; the service manual shows no underside. Feet come from the elevations; screws and label unknown.
- No board photos, schematic, FCC ID or teardown.
- No published fader travel or jog diameter from the maker (bonedo: 100 mm jog, 60 mm tempo).
- No free 3D model (CGTrader / TurboSquid paid, links only); nothing downloaded or traced.
- Step 0: 17 files removed from 3 sites (pioneerdjstore.com 5, reverb.com 7, support.serato.com 5); see raw/NOT-FOUND.md.
- Conflicts recorded side by side: height 48.2 mm (maker) vs 48.6 mm (drawing) vs 48.0 mm (maker rear render); master rated output 1 Vrms / 10 kohm (manual) vs 10 ohm (service manual); bonedo prose "38 x 48 x 21 cm"; pad mode "Beat Jump" (Serato) vs LOOP (panel).

## Checks
- Measuring source: manual p.12 (pure vector, 1,042 paths), scaled by 383.2 mm over the silhouette with the left-end knobs (0.983017 mm/pt). Body depth 207.91 vs published 208 mm (-0.04 %); circles round (one scale).
- Tempo scale 59.80 mm vs bonedo 60 mm (-0.33 %). Rear elevation p.24 on its own scale: body 377.60 vs 377.94 mm (-0.09 %).
- Maker top render: orthographic fit over 27 lit keys and pads: 3.8081 px/mm, mean error 0.30 px (0.08 mm), max 0.84 px (0.22 mm).
- Right deck: one offset, +235.234 mm (jogs +235.34).
- Layout drawn back over the drawing and the maker top render (verification/): every control sits on its part.

## 3D model (model/)
Built by the shared engine from dossier.json, plus model/extra.js for what the engine cannot draw yet: edge-lit pads with dark tops, lit-ring round keys with dark faces and lit legends (CUE, PLAY, BEAT SYNC, SMART FADER), jog rim dimples at the measured phase with dots between them, jog centre print (gapped ring and 60 slanted ticks), pointed-frame SEARCH legends, the speaker icon, rear and left-end face prints, a vertical rear wall under the lip, dark USB-C shell, rear fill light.
Cameras (OpenCV solvePnP, lit-feature centres from tools/measure/lit_blobs.py): maker top 27 points, 0.30 px (orthographic fit); maker 3/4 (zZounds CGI) 26 points, 1.73 px; real powered photo (bonedo) 26 points, 1.85 px. Side-by-side and 50/50 overlays for those three plus the maker rear and left-end elevations. Fixed after comparing: body, top and jog colours darkened, dimple contrast, rear socket depth.

## Still different
- Legend font is the engine's condensed bold; the panel uses a wider, lighter grotesque (centres match, widths do not). Deck numbers are bold, not thin.
- Knobs use the engine's ribbed knob; tempo cap is the engine's stepped box (the real cap is a narrow column on wide low wings).
- Lit colours follow the powered maker render; the maker's pads read brighter; daylight photos show grey pads and rings.
- Maker and partner logos are left out on purpose (mixer model name and logo).
- Key, pad and SHIFT heights, feet shape and fader travel are estimates; the engine's lower shell is drafted all round (rear filled back in by extra.js).
