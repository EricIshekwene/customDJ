# X1850 PRIME dossier (batch 02): what we got and what we could not (2026-12-18)

Verdict: all 102 top-panel controls are placed from the maker's own vector drawing (user guide v1.4 p.6), scaled by the published width 310.9 mm. All 44 rear items are placed from the maker's straight-on rear render. The 3D model is built only from dossier.json (plus model/extra.js for shapes the engine cannot draw yet). It lines up part for part with the maker's top render, the maker's 3/4 render and a real photo (cameras solved at 0.41, 2.22 and 1.48 px).

## Got
- Manuals: user guide v1.1 (two builds), v1.2, v1.3 and v1.4. Pages 6 (top) and 9 (rear) are vector art and every revision carries the same drawings. Also the sibling X1800 PRIME guide v1.6 (same chassis drawing) and Serato's quickstart.
- Pages: maker product page (spec table), Serato and VirtualDJ pages, reviews (Digital DJ Tips, bonedo, DJWORX, DJ TechTools, Crossfader, Product London), launch news (DJ Mag, MusicRadar, rekkerd), retailer pages, and about 60 Engine DJ community threads. 315 files are referenced in dossier.json and 43 more are links only.
- Spec table (all `pub` unless noted): 310.9 x 445 x 109.7 mm, 7.00 kg, locking IEC 100-240 V 65 W internal supply, 2 x 1.6 in displays (35 x 17 mm), 5-port link hub (4 players + PC), 4 channels with Digital / Line / Phono / USB / DVS inputs, 4 sweep FX plus filter, 16 BPM FX with a time-division touch strip, audio figures and box contents. Prices are `3p`.
- Identity: no colour, limited or regional variants found. The sibling is the X1800 PRIME (2017): same chassis and size, and same crossfader (forum). It lacks BPM-FX quantize and the locking IEC, and has a lighter finish.
- Top panel: 102 controls (37 knobs, 20 keys, 14 LED meters, 12 slide switches, 5 rotary switches, 5 sockets, 4 channel faders, 2 encoders, 1 crossfader, 1 display pair, 1 touch strip). Each has its type, position and size from the drawing (`drw`; only the 1/4 in headphone jack's size is from a photo), plus the legend and lit colour. There are 204 printed items: 143 legends, 33 line sets, 12 fills, 8 symbols, 1 icon, the crossfader plate, 2 screw sets and 4 `brand_mark` zones.
- Rear panel: 44 items (42 sockets, power switch, ground post), position and size from the rear render (`photo`), plus 76 printed items. The front and both ends carry no controls; this was checked in the 3/4 renders and real photos.
- Body: top face 90.6 mm above the desk; upper shell down to 61.1 mm; a lower base that steps in 10.15 mm along a 45° chamfer at the sides and front, and is flush at the rear; raised 1.7 mm end rails; 4 feet 3.2 mm high.
- Internals: X1800 spare-part numbers (PCBs, PSU, OLEDs, faders, pots) and the X1850 top PCB number. Function level only.
- Templates: 41 pickable parts in components.json (12 sockets, 8 keys, 7 knobs, 4 meters, 2 switches, 2 rotary switches, encoder, channel fader, crossfader, display, touch strip, terminal).

## Not obtainable
- No underside photo and no straight-on side view anywhere. The front set-back of the lower base and the foot positions and sizes are estimates (`est`).
- No X1850 service manual, schematic, exploded view or teardown. No 3D model of the unit: Sketchfab and GrabCAD returned nothing, and CGTrader and TurboSquid returned 403.
- Thomann page delisted, Wayback rate-limited. Full Compass, magneticmag, Decksaver and Perfect Circuit were blocked and not bypassed. 5 Reverb API items were dropped after the download run.
- The vector rear page has callout discs over the jacks, so rear positions come from the render (about 0.5 mm) rather than the drawing.
- Heights of keys, switches and sockets are estimates. Knob and fader cap heights come from the rear-render silhouette (`photo`).
- Published numbers disagree; all are recorded side by side in dossier.json:
  - display "OLED" (manual, part codes) vs "LED-backlit" (spec table);
  - fader throw: retailer "60 mm" vs 45.3 / 44.7 mm printed scales on the drawing (no maker figure);
  - price US$1,099 vs $1,199 / £1,199 / €1,399;
  - size 310.9 x 445 x 109.7 mm vs 309.88 x 444.5 x 109.22 mm (the inch figures converted back) vs 31.1 x 44.5 x 11.0 cm;
  - weight 7.00 kg vs 10.18 kg (one store, probably shipping weight).

## Checks
- Scale: the drawing scaled by the 310.9 mm width gives a body depth of 434.2 mm; the maker top render, scaled the same way, gives 432.8 mm (-0.3 %). Adding the 10.9 mm ground post gives 445.1 mm against the published 445 mm (+0.02 %). The rear render gives a height of 109.2 mm against the published 109.7 mm (-0.5 %). The displays measure 35.27 x 17.63 mm against the published 35 x 17 mm (+0.8 %, +3.7 %).
- Control centres found by circle detection on the maker top render agree with the dossier to 0.1-0.4 mm. Legends were re-read on mm-gridded crops of the drawing rendered at 10.3 px/mm.
- The layout is drawn back over the drawing, the maker top render and a real photo of an unpowered unit (verification/). The drawing and the render overlays sit on every part; the photo overlay agrees at panel level, with knob tops offset by parallax.

## 3D model (model/)
- Built by the shared engine from dossier.json, with model/extra.js. Title: "In the style of a 4-channel club mixer". No downloaded model, no logos.
- Renders in model/renders/: top, front, rear, left, right, hero, and close-ups of the mixer, the upper and lower FX section, the faders and a front-left perspective. No console errors.
- Comparisons in model/comparisons/ (private) cover top, 3/4, real photo, mixer close-up and FX close-up, with 50/50 overlays. Cameras were solved with solvePnP:
  - maker top: 19 points, 0.41 px;
  - maker 3/4: 12 points, 2.22 px;
  - real photo: 17 points, 1.48 px.
- extra.js draws what the engine cannot yet draw:
  - the chamfered lower base, with a rear print that follows it, and the raised end rails;
  - black hex and cross screws;
  - 300° dot dials with a large top dot and a hollow mark, the filter crescents and the position dots;
  - knobs on a light base ring, and round lit-ring keys without a full lit face;
  - white slide levers;
  - rubber USB covers;
  - the touch-strip frame, pills and digits;
  - printed curve, USB and contour symbols;
  - a matte display window.

## Still different
- The lower base front set-back and the feet are estimates, because no side or underside view exists.
- Display content is our own generic drawing. The model shows a powered look (meters part lit, lit key rings), while the real photos are of unpowered units.
- The legend font is condensed; the real one is a wide bold sans.
- Every knob pointer is set at 12 o'clock, while the maker render and the photos show them turned. Fader caps follow the maker render's positions.
- The combo jack centre and the knob grip ribs are simplified.
- Brand marks are left blank on purpose (`brand_mark` zones).
- Real units show slight wear and a satin finish that the flat shading does not reproduce.
