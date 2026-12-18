# 2-channel battle mixer with a touchscreen (rane-seventy-two-mkii): what we got and what we could not (2026-12-18)

Model page title: "In the style of a 2-channel battle mixer with a touchscreen" (no maker or model names on the page).

Verdict: every visible control on the top, front and rear is placed from the maker's own to-scale vector drawings
(user guide v1.4: p.4 top, p.7 rear, p.8 front). The 3D model, built only from dossier.json plus `model/extra.js`,
lines up with the maker top render, the maker 3/4 render and a real-unit photo under solved cameras
(1.6, 2.0 and 3.4 px reprojection error).

## Got
- Manuals: MKII user guide v1.4 (vector drawings of top, rear and front; specs p.102-103), firmware 1.6 notes, warranty;
  the original SEVENTY-TWO guides and FAQ as sibling references.
- Pages: maker product page, maker support FAQ and articles, Serato hardware page and quickstart, 7 launch/review
  articles (2020), 13 retailer pages, the inMusic Japan press release (2020-08-07), two dealer spare-parts lists.
- Photos: maker orthographic renders (top 1727 x 2711, front, rear, left side), maker 3/4 renders, real-unit photos
  (DJ TechTools top, bonedo, dealer photos). No underside anywhere.
- Spec table (pub): 285 x 445 x 105 mm, 5.6 kg, 4.3 in display 54 x 95 mm, 16 velocity-sensitive pads, 3 MAG FOUR
  faders, full audio table, IEC 100-240 V 30 W, box contents. Launch price US$1,899 / GBP 1,749.99 (3p).
- Top panel: 90 controls (22 knobs, 2 source selectors, 4 encoders, 35 keys, 16 pads, 2 paddles, 2 channel faders,
  1 crossfader, 1 display, 5 LED meters), 112 prints (group panels, deck frames and tabs, pad-mode bands, fader
  scales, knob numerals, 5 `brand_mark` zones), 16 screw positions, the lower fader plate as a module.
- Front: 15 controls (5 knobs incl. the new tension knob, 1 toggle, 4 slide switches, footswitch and 2 headphone jacks),
  the two bumper handles. Rear: 30 controls (IEC + rocker, 2 XLR, 2 booth jacks, 12 RCA, 2 PH/CD and 2 line/mic
  slides, 2 ground posts, 2 combo inputs, 2 USB-A, 2 USB-B). Left/right ends: no controls; grooves and logo zone.
- Body: top face 285.0 x 413.9 mm, 89.3 mm above the desk, 2.8 mm double top plate, 4 feet 20.3 mm wide x 5.7 mm.
- Internals (3p, dealer part list): 10 board part numbers, the 4.3 in TFT, fader, paddle, knob and handle parts.
- Templates: 33 pickable parts in components.json.
- Sibling: `identity.variants` lists the original SEVENTY-TWO differences (MAG THREE faders, no external tension knob,
  conflicting published height/weight).

## Not obtainable
- No underside image or drawing: feet depth and y positions are estimates (x is from the face drawings).
- No published fader travel (45 mm estimated; slots 51.7 / 52.2 mm). No service manual or schematic.
- No straight right-end view; it is assumed to mirror the left.
- No downloadable 3D model (one non-downloadable user model on Sketchfab, recorded only).
- Knob, encoder and fader-cap heights come from one side render (+-1 mm); paddle and front-knob heights are estimates.

## Checks
- Scale: p.4 outline set to the published 285 mm width (0.917224 mm/pt). The screen measures 54.04 x 95.38 mm
  against the published 54 x 95 mm (diagonal 109.6 vs 109 mm).
- The maker top render scaled by width gives a depth of 413.6 mm (drawing 413.9); LED meters agree within 0.2 mm.
- Depth conflict resolved: 445 mm = 413.9 top face + 17 mm handles + about 8 mm rear jacks; scaling the drawing to 445
  would make the screen 58 x 103 mm. The original's FAQ figure 16.2 in (411.5 mm) is the body.
- Height: drawings give 89.3 mm to the top face (p.7 89.6, p.8 89.1) + 16.8 mm knobs = 106.1 vs published 105 mm.
- Front and rear drawings scaled by the same plate width put the feet at x 38.5 / 246.5 on both.
- Overlays in `verification/`: layout over the p.4 drawing, the maker top render and a real-unit top photo; all sit
  on the controls (Mic 1 and Main meters, absent from the drawing, were placed from the render and confirmed on the photo).
- Cameras (tools/solve_camera.py, points in `work/cameras/`):

| camera | image | points | reprojection |
|---|---|---|---|
| maker top | zZounds top render 1727 x 2711 (centroids of 20 lit keys/pads) | 20 | 1.61 px |
| maker 3/4 | Serato top-down angle render 1800 x 1200 | 26 | 1.98 px |
| real photo | bonedo / dealer photo of a lit unit 2032 x 1219 | 25 | 3.41 px |

## 3D model (model/)
- `model/index.html` built with `--extend model/extra.js`; no console errors. Renders in `model/renders/`: top, front,
  rear, left, right, hero (dpr 2), close-ups of the mixer strip, pads, screen/FX and faders, plus the three
  solved-camera renders. Side-by-side and 50/50 overlays in `model/comparisons/` (private).
- `extra.js` draws what the engine cannot: U-shaped front bumper handles, black Phillips screws, raised paddle housings
  with chamfered wells and lit bar/dot, a glossy black glass screen panel with printed legends and lifted keys, a portrait
  screen picture, pressed grooves on the end panels and the double top-plate edge line.
- Engine should gain: handles/bumper bars on faces; screw colour and slot; recessed wells (negative geometry) and
  raised bezels; glossy glass panels and portrait screens; pressed grooves on end panels; face `printed_text` by rect,
  `printed_lines` with `z_list` on end faces; knob cap diameter (caps are fixed at 0.66 x knob) and dark pointer lines on
  white caps; a rocker switch part.

## Still different
- Upper plate colour sits between the maker renders (lighter, gradient-lit) and real photos (darker charcoal).
- Knob caps are smaller than the real near-full-width white/grey/blue caps and carry a white instead of a dark pointer.
- Logos and the fader brand lockup are left blank on purpose (brand_mark).
- Ground posts render as plain bright discs; USB-A ports are generic; rear jacks may stand slightly further out than real.
- Source-selector USB icons are plain text; small arrows and some legends are simplified.
