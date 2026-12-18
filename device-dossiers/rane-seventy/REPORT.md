# 2-channel battle mixer (rane-seventy): what we got and what we could not (2026-12-18)

Model page title: "In the style of a 2-channel battle mixer" (no maker or model names on the page).

Verdict: every visible control on the top, front and rear is placed from the maker's own to-scale vector drawings
(user guide v1.3: p.5 top, p.8 rear, p.9 front). The 3D model, built only from dossier.json plus `model/extra.js`,
lines up with the maker's near-orthographic top render (0.24 mm mean error), the maker 3/4 render and a real-unit
top photo under solved cameras (1.28 and 1.32 px reprojection error).

## Got
- Manual: user guide v1.3 (the only revision published): vector drawings of top (p.5), rear (p.8) and front (p.9);
  control descriptions p.6-9; specs p.97-98; box contents p.3.
- Pages: maker product page (current and two Wayback snapshots), maker download page and 8 support articles, Serato
  hardware page, the VirtualDJ manual (10 pages), 5 launch/review articles (2020), 6 retailer pages.
- Photos: maker near-orthographic top render (1920 x 1536), front and rear renders, Serato flat top, 3/4 and hero renders,
  rane.com page images, 11 bonedo real-unit photos (top, 3/4, left end, front, rear, FX and fader close-ups). No underside.
- Spec table (pub): 285 x 445 x 105 mm, 5.6 kg, 1.6 in OLED, 16 velocity-sensitive pads (10 modes), 3 MAG FOUR faders,
  full audio table, IEC 100-240 V 30 W, box contents. Price US$1,499 (Digital DJ Tips, DJ TechTools, Crossfader),
  US$1,500 (MusicRadar), EUR 1,699 (bonedo dealer), all 3p; announced NAMM January 2020, shipping Q2 2020 (3p).
- Top panel: 91 controls: 21 knobs, 2 source selectors, 3 encoders (2 scroll/load, FX TIME), 1 FX joystick, 38 keys,
  16 pads, 2 Lock FX paddles, 2 channel faders, 1 crossfader, 1 cue slider, 1 OLED display, 3 LED meters.
  Tags: position drw 88 / photo 3 (meters); size drw 70 / photo 21 (pads, scroll/load bodies, meters); height est 91.
  122 prints (5 lighter group boxes, 2 parameter panels, blue deck frames and tabs, FX plate, fader and crossfader
  scales, knob numerals, source legends, joystick rays, 4 `brand_mark` zones), 21 black screws.
- Front: 14 controls (7 knobs incl. the tension knob, 1 bat toggle, 4 slide switches, 2 headphone jacks), MIC 2 frames,
  bracket legends, 3 screws, the two bumper handles. Rear: 30 controls (IEC + rocker, 2 XLR, 2 booth jacks, 12 RCA,
  2 PH/CD and 2 line/mic slides, 2 ground screws, 2 combo inputs, 2 USB-A, 2 USB-B). Ends: grooves, logo zone, screw.
- Body: top face 285.0 x 414.22 mm, 89.3 mm above the desk, 2.76 mm double top plate, separate FX plate, upper/lower
  plate seam at y 164.1-165.3, 4 feet 20.3 mm wide x 5.66 mm.
- Templates: 35 pickable parts in components.json.
- Variant: the A-Trak Signature Edition has its own dossier (`rane-seventy-a-trak`); only linked in `identity.variants`.

## Not obtainable
- No underside image or drawing: feet depth and y positions are estimates (x is from the face drawings).
- No side view with a known scale: all heights (knobs 15.5-16.8, encoders 14.2-15, fader caps 12.9, joystick 11,
  paddles 11 mm) are estimates taken from the sibling's side-render measurements and checked by eye on the 3/4 renders.
- No published fader travel (45 mm estimated; slots 52.3 mm). No service manual, parts list, teardown or internals.
- No straight right-end view; it is assumed to mirror the left (bonedo: logo relief on both sides).
- No 3D model of this unit anywhere (one non-downloadable Seventy-Two MKII model on Sketchfab, recorded only in raw/).

## Checks
- Scale: p.5 outline set to the published 285 mm width (0.894033 mm/pt); knob circles are round (15.07 x 15.07 mm),
  so one scale serves both axes. The face drawings are not: p.8 circles are 2 % short vertically and p.9 1.1 % tall,
  so their z values are divided by 0.98 / 1.011; both then give the top face at 89.2 / 89.3 mm and feet at x 38.4 / 246.6.
- Maker top render scaled by width gives a depth of 413.8 mm (drawing 414.22); Serato flat render 415.2 mm.
- OLED active area 36.5 x 18.3 mm on the render = 40.8 mm diagonal vs published 1.6 in (40.6 mm).
- Depth conflict: 445 mm = 414.2 top face + 19.8 mm handles (outer edge) + about 15 mm rear ground screws (449 mm, 1 %).
  Height: 89.3 + about 16.8 mm knobs = 106.1 vs published 105 mm.
- Footswitch conflict: the spec list (guide p.98, rane.com) names a 1/4 in footswitch input; no such jack exists on the
  p.9 front drawing, the p.8 rear drawing, the maker front/rear renders or the bonedo photos. Not modelled; recorded.
- Pads: 22.2 mm opening drawn, 21.2-21.5 mm pad on the render, "2 cm im Quadrat" (bonedo); modelled 21.2 mm.
- Overlays in `verification/` (private): layout over the cleaned p.5 drawing, the maker top render and the real top photo
  (bonedo 04, homography from its corners); all sit on the controls. Meters, group boxes and screws (not on the drawing)
  were placed from the render and agree on the photo.
- Cameras (points and results in `work/cameras/`):

| camera | image | points | error |
|---|---|---|---|
| maker top (near-orthographic; scale + offset fit only, tools/fit_ortho.py) | press Ortho render 1920 x 1536 | 44 lit keys/pads | 0.71 px mean, 1.69 px max = 0.24 / 0.56 mm |
| maker 3/4 (solve_camera.py) | Serato top-down-angle 1800 x 1200 | 32 (4 corners, 14 pads, 14 keys) | 1.28 px |
| real photo (solve_camera.py) | bonedo top photo 1700 x 1000 | 57 (pads, keys, 3 screws) | 1.32 px |

  All solved cameras are 0.6-1.9 m in front of and above the unit; no point lies behind a camera.

## 3D model (model/)
- `model/index.html` built with `--extend model/extra.js`; no console errors. Renders in `model/renders/`: top, front,
  rear, left, right, hero (dpr 2), close-ups of the mixer strips, pads, FX section with the Lock FX paddles and faders,
  plus the three solved-camera renders. Side-by-side and 50/50 overlays in `model/comparisons/` (private).
- `extra.js` draws what the engine cannot: U-shaped front bumper handles, black Phillips screws (top, FX plate, front,
  ends), raised Lock FX housings with chamfered wells, lit bar and ON dot, block-shaped paddles (black body, silver top,
  green lens), a slim FX joystick, the raised edge of the FX plate, pressed grooves on the end panels and the double
  top-plate edge line.
- Engine should gain: handles/bumper bars on faces; screw colour and slot; raised plates that keep their print
  (FX plate) and recessed wells; a block paddle shape and a joystick whose base follows `dia`; knob dot scales placed
  outside `ring_dia` (they use `skirt_dia || dia` and hide under a ring); a raised white skirt ring for knobs; a horizontal
  3-position slide switch on the top (the cue slider is modelled as a small `fader`); a rocker switch part; knurled
  ground thumb screws.

## Still different
- Plate colour sits between the maker renders (lighter upper plate, darker lower plate, studio-lit) and the real photos
  (one dark charcoal for both); keys and pads are shown lit with the maker render's colours (unlit they are light grey).
- Heights are estimates: in the 3/4 overlay the knobs and paddles of the maker render stand about as tall as ours,
  but no measurement confirms them.
- EQ knob rings are flat white bands rather than a raised white skirt; source-selector USB icons are plain letters;
  knob numerals and small arrows are simplified; the OLED shows our own generic picture.
- Logos (top, front, rear, ends) and the fader brand lockup are left blank on purpose (`brand_mark`).
- Ground screws render as plain bright posts; the power rocker is a flat dark bar.
