# 4-deck controller with drum machine (roland-dj-808) dossier: what we got and what we could not (2026-12-18)

Verdict: all 206 top controls, 15 front and 26 rear parts are placed from the maker's own hi-res renders. The 3D model is built only from the dossier. With solved cameras it lines up part for part with the maker's straight-down render, the maker's 3/4 render and a real photo. No vector drawing exists, so positions are `photo`, not `drw`.

## Got
- Manuals: owner's manual (rev 01 from 2016 and rev 03), startup guide, Ver.1.05 additional-functions leaflet. Panel descriptions run from p.4 to p.10 and give every control name used here. Specs are on p.32.
- Pages: maker product, features, specifications, support and download pages, plus the 2017 press release. Also Serato and VirtualDJ hardware pages, 8 reviews or launch articles (bonedo, Digital DJ Tips, DJ TechTools, DJ TechZone, Home DJ Studio, Crossfader, DJ Booth, Mixmag) and 5 retailer pages. 35 page texts in all.
- 190 saved files: 29 maker images (15 hi-res renders up to 3840 px: straight top, 3/4 views, front, rear and close-ups), 62 review photos (30 bonedo shots of a real unit), 21 retailer photos, 31 diagrams (manual rasters, Serato gallery, VirtualDJ layout pictures), 4 manuals and 8 video thumbnails. 13 more links are recorded.
- Full published spec table: 668 x 427 x 84 mm, 6.8 kg, 2,000 mA AC adaptor, 24-bit A/D and 32-bit D/A at 96 / 48 / 44.1 kHz. Also the nominal levels and impedances, the connector list, the "100mm pitch faders" figure, box contents and prices (US$1,499; 969 EUR).
- Top panel: 206 controls. By section: TR-S 49, VT 9, left deck 44, right deck 44, mixer 51, browser 9. By type: 121 keys, 38 knobs, 16 pads, 11 meters / LEDs, 9 channel faders, 4 encoders, 2 tempo sliders, 2 jogs, 1 crossfader, 1 display, 1 slide switch. Each has a position, size, height, legend and lit colour.
- 294 prints: light grey surrounds and insets, dividers, scales, labels, the jog bezel tabs, screws and 9 blank brand_mark zones. Every position is tagged `photo`; heights are `est`.
- Front: 15 parts (2 PHONES jacks, VOLUME and MIXING knobs, MONO SPLIT/STEREO switch, 8 CROSS FADER ASSIGN / INPUT SELECT switches, 2 curve switches), plus label prints and screws.
- Rear: 26 parts (DC IN, POWER, MIC SENS, MIC IN combo, 2 XLR, 2 RCA and 2 TRS outputs, 8 RCA inputs, PHONO GROUND, MIDI OUT, 2 USB-A host ports, USB-B, 2 cord hooks, security slot).
- Body: top face 668.0 x 411.5 mm, 62.3 mm above the desk, feet 2.7 mm. The end walls are vertical down to z 28, then chamfered in by 12.4 mm. The mixer plate, crossfader plate and TR-S / VT band are separate plates with seams. Materials are given for the shell, plates, jog, knobs, keys, pads, fader caps and feet.
- Internals: function level only (converters, standalone mixer, TR-S and VT engines, AIRA Link USB host ports, touch jogs with LED centre indicator).
- Templates: 81 pickable parts in components.json (49 keys, 4 knobs, 3 encoders, jog, pad, tempo slider, channel fader, crossfader, display, meter, 3 switches, 12 sockets, 2 terminals).

## Not obtainable
- No vector drawing. Every manual panel picture is a raster (p.4 top is 1567 x 1002), and the PDFs hold callout lines only.
- No teardown, service manual, schematic, spare-parts photos or iFixit guide. There is no radio, so no FCC internal photos.
- No 3D model of this unit (Sketchfab, GrabCAD, CGTrader and TurboSquid only show the drum machine with a similar name).
- No underside photo. The only one came from a listing fetched past a block and was removed in Step 0. Feet depth and y positions, screws and the label are estimated.
- No end-face (side) photo or render. The chamfer comes from the front and rear silhouettes.
- Not published: jog diameter, pad size, channel fader and crossfader travel, and any part heights.
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 24 files from DJ Mag (1), Reverb (12) and zZounds (11). None of them was used for a value, a camera or a comparison.

## Checks
- Measuring source: the maker's straight-down render F_FR (3840 x 2608). It was rectified on its 4 top-face corners and scaled to the published 668 mm width (4.822 px per mm).
- Tempo slider printed scale 100.9 mm vs the published 100 mm pitch faders (+0.9 %).
- Top-face aspect 1.623 in F_FR, 1.622 in the Serato flat render and 1.624 in the manual p.4 raster. At 668 mm that gives 411.5 mm, against the published depth of 427 mm. The rear cord hooks and front knobs account for about 10 mm; the rest is not explained. Both figures are kept.
- Symmetry: channel strips at a 40.35 mm pitch about x 333.6, and jog centres mirror about x 333.75.
- Front render FR_IN: 668 mm = 3544 px. Rear render R_FR: 668 mm = 3692 px. The front and rear silhouettes agree on the top face height (62.3 mm) and the chamfer within 0.4 mm.
- The layout was drawn back over F_FR (verification/overlay_F_FR.jpg) and over the Serato flat top render (verification/overlay_serato_flat.jpg). Keys and pads sit on the controls in both. Only the tops of tall parts are pushed outward by the render perspective (jog top 2-3 mm).
- Solved cameras (work/cam-*.json, tools/solve_camera.py), with reprojection error at 1600 px width:

  | camera | points | error |
  |---|---|---|
  | maker top F_FR | 16 | 0.88 px |
  | maker 3/4 DR_IN | 25 | 2.5 px |
  | real bonedo photo | 25 | 3.59 px |

## 3D model (model/)
- model/index.html is built by the shared engine from dossier.json with model/extra.js. Title: "In the style of a 4-deck DJ controller with a drum machine". No console errors.
- extra.js adds:
  - slanted knurl ribs on the sloped jog rim;
  - the lit translucent ring and the raised silver bezel around each jog;
  - centre target rings on the jog;
  - the end-wall chamfer, with the front and rear prints clipped to it;
  - the horizontal front slide switches, with the lever where the maker render shows it;
  - the rear cord hooks.
- Renders in model/renders/: top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads, mixer and TR-S. Raw renders from the solved cameras are in model/renders/solved/.
- Comparisons (private) in model/comparisons/: compare-top, compare-angle and compare-real, with a 50/50 overlay of each. All three overlays line up on pads, keys, knobs, jogs and the body edges.
- Panel colours were tuned against the maker top render: the plates are set at about 0.5-0.85x the sampled values, so the engine lighting gives back the sampled look.

## Still different
- Pads are more saturated than in the maker render, where they read pastel because they are overexposed. Lit colours are the maker's demo colours; in use the software sets them.
- DECK 1-4 and CLEAR keys are fully lit domes without the printed number or word. The engine cannot draw a legend on a lit small round key.
- Small icons are left out or drawn as text: the USB trident, the cue |< icon, the front curve icons and the sampler 1-8 groupings.
- Knob pointers all point to 12 o'clock; in the render the FX knobs are turned slightly left.
- The ground shadow in the straight-down solved view shows as a light grey band to the upper right. This is engine lighting, not geometry.
- Heights are estimates (knobs 14-16.5 mm, jog 11.5 mm, fader caps 11-13 mm, about +-2 mm). The 3/4 and real-photo overlays show no visible height mismatch.
- Underside feet, screws and label are estimated.
