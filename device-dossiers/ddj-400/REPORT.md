# DDJ-400 dossier: what we got and what we could not (2026-12-18)

Verdict: all 82 visible controls (75 top, 6 rear, 1 front) are placed from the maker's own vector drawing in the English manual (a 1:1 CAD export), to about 0.2 mm. The 3D model is built only from dossier.json and lines up part for part with the maker's top, 3/4, front and rear renders and with a real photo (solved cameras, 50/50 overlays in model/comparisons/). This unit is a variant of `ddj-flx4` (its 2018 predecessor). Every top, rear and front value here was measured again on the DDJ-400's own drawing and images; no parent value is carried over unconfirmed.

## Got
- Manuals (raw/manuals/): operating instructions DRI1551B EN (vector top panel p.5, deck and mixer sections pp.6-9, rear and front elevations p.10), quick start DRH1505B (9 languages), precautions DRH1703, firmware change history ver 1.03, MIDI message list, four software hardware diagrams (rekordbox dj, djay iOS / Mac / Windows, all vector) and three djay audio setup guides, mostly via the Wayback Machine (the maker pages are gone).
- Pages (raw/pages/, 72): maker product and spec pages (black, silver, gold, current "Archived" page), news items 2018 / 2019 / 2020, AlphaTheta support articles, reviews (Digital DJ Tips, We Are Crossfader, bonedo, Home DJ Studio, DJ TechTools, CDM, DJWORX and others), Serato, VirtualDJ and Mixxx pages, AVL Gear part listings, Equipboard.
- Images: 71 maker renders (black main 3117 x 1794 straight-on top, 3/4, front and rear elevations at 3000 px, CGI sets in black, gold, silver and Happy Around), 34 retailer and 38 other real photos, 19 diagrams, 29 internals files (Hackaday teardown and PCB photos). 275 files and 29 links recorded in dossier.json.
- Specs: 482 x 272.4 x 58.5 mm (2018 news, black and gold spec pages) or 59.2 mm (current page, silver), 2.1 kg, USB bus power, 24 bit / 44.1 kHz, master RCA, 1/4 in mic with MIC LEVEL, 3.5 mm headphones on the front, jog 132 mm (silver spec page), rekordbox dj, djay from 2019, launch price.
- Top panel: 75 controls (deck left 23, mixer 29, deck right 23) with type, position, size, cap height, legend and lit colour; 402 printed graphics (legends, frames, filled boxes, scale dots, rules, stippled bands, arcs, recess rings, brand-mark zones). Rear 6 (lock slot, USB-B with cable hook, master RCA R/L, MIC jack, MIC LEVEL) with x and height above the desk and the rear frames and legends. Front 1 (PHONES).
- Body: 482.0 x 267.0 mm top face, 39.85 mm to the top face, rounded front top edge (4.6 mm deep, 2.86 mm drop), three blocks with 0.8 mm seams, base tray 12.5 to 469.5 mm with 12.5 mm end overhangs (the "easy grab" handles), 6 feet.
- identity.variants: DDJ-400-S (silver, 2019, listed 59.2 mm high, jog 132 mm), DDJ-400-N (black and gold, 2020, own jog plate part), DDJ-400-HA (Happy Around!, 2020). Same body and controls on the maker renders; finishes only.
- Internals: Hackaday.io teardown (two control PCBs and a main logic board on flat flex cables, single-sided through-hole boards, 3 mm LEDs, about 60 screws) and AVL Gear service part numbers. No chip list.
- Templates: 31 pickable parts in components.json (14 keys, jog, pad, tempo fader, encoder, 3 knobs, channel fader, meter, slide switch, crossfader, 6 sockets).

## Not obtainable
- No underside view anywhere (maker, retailers, reviews). Feet x come from the elevations; their front/back positions are estimates.
- No straight end views (render or photo); the end profile comes from the front and rear elevations.
- No service manual, schematic or chip list; the PCB photos do not show legible chip markings. No FCC ID (no radio).
- No published fader lengths; slot and scale lengths are measured, travel is not known.
- No specs for the Happy Around! edition beyond its renders.
- 3D models: four Sketchfab listings (two CC-BY downloadable), CGTrader and RenderHub paid; none downloaded, converted or traced.
- Removed in Step 0 because they were fetched past a block (listed in raw/NOT-FOUND.md): 18 files from Reverb (11), Guitar Center (6) and DJ Mag (1). None was needed.
- sources.json labels the two 2018 news elevation renders the wrong way round: B6214D9E is the front, C31BFDFC the rear (noted in dossier.json and raw/NOT-FOUND.md).
- Conflicting figures kept side by side in dossier.json: height 58.5 vs 59.2 mm (our elevations: 57.2 mm without feet, 59.05 mm with feet to the knob tops); depth 272.4 mm (maker) vs 10.74 in (Equipboard); jog 132 mm (maker) vs 4.39 in / 111.5 mm (Equipboard; the drawing shows 117.07 mm is the flat top, 132.16 mm the base).

## Checks
- Measuring source: manual p.5, vector, scaled by the 482 mm width (1.5744 mm/pt). It is a 1:1 CAD export: hole and cap sizes land on round 0.1 mm values. Body depth 267.0 mm; with the rear parts 272.2 mm vs the published 272.4 mm (-0.2 mm, -0.07 %). Jog 132.16 mm at the panel vs the published 132 mm (+0.12 %).
- Right deck = left deck + 315.00 mm: 140 shapes match exactly at that offset (next best offset: 23).
- Rear / front elevations p.10 (own scale 1.0627 mm/pt, checked by the same 482 mm width): height 57.2 mm without feet; the maker front and rear renders (6.224 px/mm) give 39.85 mm to the top face and 59.05 mm to the knob tops, between the two published heights.
- Maker top render (black, 6.224 px/mm): 34 key and pad centres within 0.18 mm (mean) and 0.50 mm (max) of the dossier.
- Layout drawn back over the drawing and over the maker top render (verification/overlay-manual-p5.jpg, verification/overlay-maker-top-render.jpg): every control sits on its part.

## 3D model (model/)
Built by the shared engine from dossier.json, plus model/extra.js for what the engine cannot draw yet: edge-lit pads with dark tops, CUE / PLAY spun faces with chrome bezels and their icons, the lit BEAT SYNC face, oval finger scallops and small dimples on the jog rim with the right phase, the jog centre print (120-tick ring and silver ring), the top print bent over the rounded front edge, brushed deck plates against a glossy mixer (per-module roughness and metalness), the base tray with its end overhangs, the 3-position BEAT FX slide, front and rear face legends with header-bar frames and dotted arcs, and a low rear fill light. Renders: top, front, rear, left, right, hero, close-ups of jog, pads and mixer. No console errors.
Cameras (OpenCV solvePnP via tools/solve_camera.py): maker top 34 points, 1.12 px (focal at the maximum, so effectively orthographic; the comparison uses an orthographic top view); maker 3/4 32 points, 4.56 px; real bonedo photo 24 points, 0.49 px. The maker front and rear elevations are framed orthographically at their own 6.224 px/mm. Side-by-side and 50/50 overlays for all five in model/comparisons/.

## Still different
- Legend font is the engine's condensed bold; the real panel uses a lighter grotesque, so legends in the 50/50 top overlay are slightly doubled.
- Knobs use the engine's ribbed cap with a white pointer line; the real knobs have a finer knurl.
- The MIC jack nut is drawn silver; the real one is gold.
- Maker and partner logos and the model name are left out on purpose (jog centres, mixer, front and rear faces).
- Lit colours follow the powered maker render (amber IN/OUT, red pad edges, blue FX ON); the real unpowered photo shows white keys and grey pads.
- Heights of SHIFT, the mode keys, the slide switch and a few small keys (13 of 75), the feet front/back positions and fader travel are estimates.
