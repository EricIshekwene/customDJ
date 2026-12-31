# 2-channel battle mixer (numark-scratch) dossier: what we got and what we could not (2026-12-18)

Verdict: all 67 visible controls (48 top, 2 front, 17 rear) are placed from the maker's own vector drawings in the User Guide v1.2 (p.5 top, p.7 front, p.8 rear), to about 0.3 mm on the top. The 3D model is built only from dossier.json plus model/extra.js. With solved cameras it lines up with the maker top render, the maker 3/4 render and a real review photo.

## Got
- Manual: User Guide v1.2 (the only version there is). It has vector top, front and rear drawings, the feature list (pp.6-8) and the specs (pp.49-50). Also the Serato quick-start (raster drawings) and the VirtualDJ manual pages.
- Pages: the maker product page plus a 2019 Wayback copy, the press release (2019-06-13, USD 499), 2 support articles (crossfader calibration, driver), 7 reviews and news pages (bonedo, Digital DJ Tips, DJ Booth, DJ TechTools, We Are Crossfader, Happy Mag, Equipboard), and retailers (Thomann, Musician's Friend, KPODJ, Target).
- 137 saved files after Step 0: 11 maker renders (ortho, front, rear, 3/4), 4 Guitar Center renders at 2000 px, 12 Thomann photos (real, including the only underside photo), 17 bonedo photos (2032 px, including the underside hatch opened), 22 diagrams and 26 page texts.
- Top: 48 controls: 17 knobs, 2 loop encoders, 2 effect paddles, 4 slide switches, 6 FX keys, PAD MODE, SHIFT, 2 CUE, 8 pads, 2 meters, 2 channel faders and the crossfader. There are 324 prints: legends at their glyph positions, knob end ticks, filter tick scales, the FX and LOOP arcs, fader scales, stepped lines, meter windows and 3 brand_mark zones.
- Front: 2 headphone jacks, the bracket and icon print, 6 screws. Rear: power rocker, IEC inlet, USB-B, 2 XLR, 8 RCA, GND, 2 LINE/PHONO slides, mic combo, the header bars and frames, a perforated vent and 14 screws.
- Body: top face 244.09 x 306.21 mm. The plate sits 87.93 mm above the desk (84.40 mm body plus 3.53 mm feet) and is 1.3 mm thick. There are 23 top screws, 4 round 25 mm feet, and the underside hatch for the mini Innofader. Materials, full audio specs, power, price and box contents are recorded.
- Templates: 32 in components.json.

## Not obtainable
- No end views (no photo or drawing of the left or right end), so the ends are drawn plain. The underside comes from one 800 px photo (feet y ±4 mm).
- No service manual, parts list, teardown or 3D model. No FCC ID (the unit has no radio).
- Step 0 removed 21 files that had been fetched past a block (reverb.com 14, zzounds.com 5, bhphotovideo.com 1, guitarcenter.com 1). None of them was used. See raw/NOT-FOUND.md.
- Published figures that disagree (all kept side by side in dossier.json):
  - Weight: 4.6 kg / 10.14 lb (Musician's Friend, Digital DJ Tips) against 2.15 kg (Thomann, bonedo). The maker gives no weight.
  - Thomann and bonedo give 320 x 245 x 108 mm. The 108 mm matches the drawn overall height to the knob tops (108.6 mm), so this is the overall size, not the box.
  - The published 3.32 in (84.3 mm) is the body without feet.

## Checks
- p.5 scaled by the published width gives a depth of 306.21 mm against 306.07 mm published (+0.05 %). The orthographic GC render has the same aspect ratio, and the layout overlays it within about 0.3 mm (verification/).
- The channel fader scale spans 45.05 mm against bonedo's 45 mm. The crossfader end marks are 41.5 mm apart against 40 mm.
- The elevations' vertical scales were set so that 84.40 mm runs from the plate top to the underside. Knob heights 20.35–21.2 mm and fader caps 17.26 mm come from p.7.
- Solved cameras (mean reprojection error):

  | Camera | Points | Error |
  |---|---|---|
  | GC top render | 22 | 0.71 px |
  | Maker 3/4 render | 21 | 1.75 px |
  | bonedo real top photo | 19 | 3.48 px |

## 3D model (model/)
- model/index.html is built by the shared engine with model/extra.js. The page title is "In the style of a 2-channel battle mixer". No logos are drawn and nothing downloaded was imported.
- Renders in model/renders/: top, front, rear, left, right, hero (dpr 2), and close-ups of the mixer, the pads and faders, and the FX paddle. There were no console errors.
- Comparisons in model/comparisons/: a side-by-side and a 50/50 overlay for each of the three cameras.
- model/extra.js adds what the engine cannot draw yet:
  - black Phillips screws on the top, front and rear;
  - the paddle housings (raised frame and well) and the lever bodies;
  - ball levers on the slide switches;
  - chrome tops on the channel fader caps;
  - lit CUE rings;
  - the rear vent holes and the front headphone icon.

## Still different
- The maker front render shows the fader caps about 10.6 mm tall and no knobs. The vector front elevation, the real photos and the maker 3/4 render agree with the 17.26 mm caps and 20.9 mm knobs used, so the render camera probably sits below the plate.
- These heights are estimates: the paddle lever (12 mm), the LOOP encoders (17 mm) and the crossfader cap (17 mm).
- The fader cap positions follow the GC top render (mid travel). The maker 3/4 render has them at the top.
- Shapes are approximated: the filter caps are flat grey, not brushed metal; the fader and crossfader caps are boxes, not chamfered; the paddle is a simple block.
- Pads and keys are shown lit red, as in the renders. Real unpowered units have white pads and grey keys.
