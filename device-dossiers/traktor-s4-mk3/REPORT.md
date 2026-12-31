# Traktor Kontrol S4 MK3 dossier: what we got and what we could not (2026-12-18)

Verdict: all 185 visible controls are placed (top 156, front 8, rear 21). There is no vector drawing, so positions come from the manual's raster top-panel overview (2235 x 1502 px), scaled to the published 542 mm width. That gives about ±0.5 mm on flat parts and about 1 mm overall. Heights are estimates (±2 mm). The 3D model is built only from the dossier. Three solved cameras show it lining up part for part with two maker renders and a real dealer photo.

## Got
- **Manuals (6 files):**
  - the English manual in 3 revisions (12/2018, 02/2019, 07/2019); 07/2019 has the top overview on p.22 and the front and rear faces on p.33;
  - a dealer copy of the manual;
  - the jog wheel calibration guide;
  - the press release.
- **Pages (45 saved):**
  - maker pages: product, specifications, compare, FAQ, downloads (Wayback copies; the live pages are gone);
  - 18 NI support articles and 10 NI community threads;
  - 6 reviews: bonedo, Crossfader, Digital DJ Tips, DJ Booth, DJ TechTools 2018, recordcase;
  - retailer texts: Thomann, zZounds, Guitar Center;
  - the Mixxx HID page.
- **186 saved files and 49 more recorded links:**
  - 55 maker images, including 2500 px press renders: top (rendering-3), 3/4 front (rendering-2) and straight rear (rendering-6);
  - 24 retailer images, among them an 800 px underside;
  - 44 other photos, including bonedo's real straight-down studio photo and its close-ups of the front and rear;
  - 11 diagrams, 6 manual files and 1 internals photo.
- **Published specs:** 542 x 339 x 60.5 mm, 4.3 kg, 24 bit / 96 kHz with CS5368 / CS4385 converters, full audio I/O table, 15 V 2.66 A supply (rear label), drivers, system requirements, prices, box contents and box size. All are in `dossier.json` with tag and source.
- **Top panel: 156 controls** (44 per deck, 68 in the mixer). Each has its type, position, size, cap style, legend and lit colour.
  - Jogs: 117.7 mm metal top and 140 mm rim, with the LED ring arc and the knurl.
  - Displays: 40 x 31 mm screens. Faders: tempo 80 mm, channel and crossfader 45 mm.
  - Pads: 2 x 8 RGB. Meters: 4 x 15 and 2 x 9 LEDs.
  - Prints: 125 printed items (insets, the glass panel, tick scales, legends, screws). Brand marks are zones only and are never drawn.
- **Front: 8 controls** (crossfader curve and 4 assign slides, MIC D combo jack, 3.5 mm and 6.35 mm phones jacks). **Rear: 21** (RCA, XLR and booth outs, 4 input pairs, GND, MIC C, Kensington slot, USB hub, USB-B, DC in, power). Both come from the manual's p.33 face drawings, about 5.9 px/mm (±1 mm).
- **Body:**
  - Top face 542 x 331.2 mm, 44.1 mm above the desk.
  - 7 plates with 5 seams; warm grey FX and tempo insets.
  - 6 rubber feet, from the underside photo (±3 mm).
  - 12 material entries.
- **Internals:** function level only (converters, motorised jogs, HID with screens over USB bulk, PCB-mounted faders, needs its supply).
- **Templates:** 34 in `components.json`:
  - knob 3, button 11, encoder 1, jog 1;
  - pitch fader 1, channel fader 1, crossfader 1;
  - LED meter 1, display 1, pad 1;
  - switch 1, socket 10, terminal 1.

## Not obtainable
- No vector drawing. The vector scan of every manual page (`work/vector-scan.txt`) found 15 paths at most per page. The top overview is a raster image in every revision.
- No straight side elevations. The left and right ends are seen only in two padded Guitar Center images.
- No heights stated anywhere. Cap, jog and fader heights are estimated from the rear render (±2 mm). Foot height is estimated.
- No teardown, service manual, schematic, spare parts or FCC photos. No MIDI or HID chart from the maker.
- No 3D model of this unit to use. Gumroad, CGTrader and TurboSquid items are recorded only and were never opened.
- The ALPS tempo-fader claim is not in the saved page text, so it was dropped.
- Published figures that disagree are recorded side by side:
  - depth 339 mm published vs 331.2 mm top face (every top image gives a 1.636 aspect; the published figure probably includes the jacks);
  - NI compare page 54 x 36 cm vs FAQ 33.9 x 54.2 cm;
  - audio 96 kHz vs 48 kHz (Thomann);
  - jog top 117.7 mm measured vs 12 cm (bonedo).

## Checks
- **Scale:** at 542 mm width, the knob outlines on the drawing fit 16.00, 15.00 and 21.00 mm, which are standard sizes. A depth-based scale would give 16.38 mm. Against published sizes:
  - jog top 117.7 vs 120 mm (−1.9 %);
  - channel-fader scale 45.6 vs 45 mm (+1.3 %);
  - screens 40 x 31 vs 4 x 3 cm.
- **Cross-checks:**
  - The maker top render, rectified on its 4 corners, puts pads and keys within 0.5 mm of the drawing. The jog tops land 3–4 mm outward because of the render's perspective, as expected.
  - Seams in bonedo's real top photo are within 1 mm of the drawing.
  - Profiles across CUE/PLAY in the drawing and the render agree within 0.2 mm.
- **Layout drawn back** over the drawing, the maker top render and the real bonedo photo: `verification/` (private, maker images underneath).
- **Solved cameras** (OpenCV, from known control positions; `work/cams/`):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render (rendering-3) | 19 | 0.83 px |
  | Maker 3/4 render (rendering-2) | 18 | 2.11 px |
  | Real dealer photo (thomann_13630061) | 17 | 1.74 px |

## 3D model (model/)
- `model/index.html` is built by the engine from `dossier.json` with the title "In the style of a 4-channel DJ controller". No downloaded model and no logos.
- Renders are in `model/renders/`: top, front, rear, left, right, hero (dpr 2), angle, and close-ups of the jog, pads and mixer. No console errors.
- Comparisons are in `model/comparisons/` (private): side-by-side and 50/50 overlays for all three cameras. Panel layout, plate seams, insets, jogs, pads, faders and keys overlap with no visible doubling.
- **`model/extra.js` was needed.** It draws:
  - the brushed radial metal jog tops, the knurled rim and the partial LED ring arc;
  - the CUE/PLAY frames with a thin chrome rim, chamfered caps and brushed tops;
  - small left-aligned key legends with the ■ mark and the boxed SHIFT label;
  - black Phillips screws and a gloss layer over the glass panel.
- **What the engine should gain:**
  - the items `extra.js` draws, listed above;
  - a fix for the `--extend` shim: build.mjs sets `window.__EXTEND__` after main.js has already read it, so `extra.js` registers itself;
  - `build_components.py` should accept a `{v,c,src}` object for `travel_mm`.
- Module colours are tuned for the renderer: about 0.7 x the colours sampled in the maker render, so the renders match it. `materials[]` keeps the sampled values.

## Still different
- The real unit reads slightly blacker in dealer photos, which have more contrast.
- Pad glow is flat; the real pads are brighter in the middle.
- Front slide switches show as small dark levers, not oval slots. The MIC D combo jack is simplified.
- The screens show our own generic content.
- Fader caps are drawn at fixed positions.
- The jog centre logo, the front wordmark and the CARBON PROTECT FADERS text are left out on purpose.
- Heights are estimates.
