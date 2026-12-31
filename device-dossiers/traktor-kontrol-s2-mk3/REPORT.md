# 2-channel DJ controller (traktor-kontrol-s2-mk3) dossier: what we got and what we could not (2026-12-18)

Verdict: all 88 visible controls are placed: 78 on top, 1 on the front and 9 on the rear. There is no vector drawing, so positions come from the manual's raster top-panel overview (p.15, 4460 x 2701 px, flat). We measured it at 9.2448 px/mm. At that scale the maker's rear-face drawing is the published 486 mm wide at its bottom edge. That gives about ±0.3 mm on flat parts. The top face is 481.9 x 264.0 mm, because the end walls lean in about 2 mm each. Heights are estimates (±2 mm). The 3D model is built only from the dossier. Three solved cameras show it lining up part for part with two maker renders and a real review photo (reprojection 1.4–1.8 px at 1500 px).

## Got
- **Manuals (4 files):**
  - the English manual 12/2018: top overview on p.15, front and rear faces on p.20;
  - the jog wheel calibration guide;
  - the press release;
  - the maker data sheet as hosted by a dealer.
- **Pages (50 saved):**
  - maker pages: specifications, compare (2019, 2022), FAQ, overview, downloads (Wayback copies);
  - 11 NI support articles and 2 NI community threads;
  - reviews: bonedo, Crossfader, Digital DJ Tips, DJ Booth, MusicRadar, Home DJ Studio, DJWORX, ADSR;
  - DJ TechTools and Digital DJ Tips launch posts;
  - retailer texts, the Mixxx wiki, the Serato hardware page and Wikipedia.
- **Images (120):**
  - 36 maker images: 2500 px press renders (3/4 front, left 3/4, rear) and Serato's 1800 px top, front and back renders;
  - 22 retailer images (Guitar Center 3500 px set, including an end-face render);
  - 46 other photos, including bonedo's real review photos (powered 3/4, close-ups, a partial underside);
  - 16 diagrams.
- **Published specs:**
  - 486 x 265 x 59 mm and 2.36 kg;
  - 24 bit at 44.1 / 48 kHz;
  - mic in 6.35 mm TRS, main out on RCA and 3.5 mm, headphones 3.5 mm;
  - bus-powered over USB 2.0, with an optional supply;
  - prices and software.

  All are in `dossier.json` with tag and source; conflicting figures are kept side by side.
- **Top panel: 78 controls** (25 per deck, 28 in the mixer). Each has its type, position, size, cap style, legend and lit colour.
  - Jogs: 117.0 mm metal top, 139.3 mm knurled rim, 154.4 mm recess.
  - Faders: tempo, channel and crossfader all 45 mm.
  - Pads: 2 x 8 RGB. Meters: 2 x 6 LEDs.
  - Prints: 69 printed items (insets, the gloss FX band, tick scales, legends, the transport capsule, the deck arc). Brand marks are zones only and are never drawn.
- **Front:** PHONES OUT 3.5 mm. **Rear: 9** (Kensington slot, MIC GAIN knob, MIC 6.35 mm, MAIN OUT 3.5 mm and an RCA pair, iOS USB-A, USB-B, DC in), plus 2 threaded inserts and the "15V ⎓ 1.2A" print. Both faces come from the manual's p.20 drawings: the rear at 9.2448 px/mm, the front at 3.70 px/mm (±0.8 mm).
- **Body:**
  - top face 481.9 x 264.0 mm, 43.5 mm above the desk (shell face 41.8 mm plus about 1.7 mm of feet);
  - end walls lean in by 2.05 mm each toward the top;
  - ribbed grip pockets under both ends;
  - 4 corner feet (estimated).

## Not obtainable
- **No vector drawing.** p.15 and p.20 are raster in the only manual revision.
- **No teardown, service manual, schematic, spare-parts list or FCC internal photos.** Internals are known at function level only.
- **No full underside photo.** Foot count, size and positions, and the grip pocket's depth, are estimates from one partial view (bonedo_19) and one maker end-view render.
- **Heights.** The maker publishes only the 59 mm overall height; part heights are estimated.
- **No maker MIDI/HID chart.**
- See `raw/NOT-FOUND.md` for the searches and for 6 files removed in Step 0.

## Checks
- **Scale:** at 9.2448 px/mm the knob outlines fit standard sizes:
  - 15.96–16.00 mm for 11 knobs (EQ, MASTER, MIX, VOL);
  - 12.94–12.98 mm for GAIN and SAMPLE;
  - 21.22–21.49 mm for BROWSE, MOVE and LOOP.

  The sister S4 MK3 uses 16.0 and 21.0 mm knobs. Against published sizes:
  - crossfader end ticks 45.1 vs 45 mm (+0.2 %);
  - tempo scale 45.1 vs 45 mm (+0.2 %);
  - jog rim 139.3 vs 140 mm (−0.5 %);
  - jog metal top 117.0 vs 120 mm (−2.5 %; the published figure probably includes the top bevel);
  - depth 264.0 vs 265 mm (−0.4 %).
- **Width:** the maker rear drawing is 4493 px wide at the bottom and 4455 px at the top, the same 4455 px as the top view. The front drawing (1799 → 1783) and the maker back render (1566 → 1553) lean the same way. So 486 mm is taken as the footprint, not the top face.
- **Second top image:** the maker top render (Serato), scaled to 481.9 mm, puts pads within 0.2 mm and keys within 0.3 mm of the drawing. Jogs and the rear knob are shifted by its perspective, and the solved camera (0.78 m above) explains that.
- **Third top image:** the dealer top render (DJTT store) lines up on its 4 corners (`verification/overlay-dealer-top-render.jpg`).
- **Right deck:** it is the left deck moved 298.82 mm right on jogs, pads, keys and encoders, with a spread of 0.1 mm.
- **Solved cameras** (`work/cams/`):
  - maker top render: 26 points, 1.77 px;
  - maker 3/4 front render (press kit rendering-2): 24 points, 1.70 px;
  - real review photo (bonedo_00, powered): 23 points, 1.38 px.

## 3D model (model/)
- `model/index.html` is built by the shared engine from `dossier.json` with `model/extra.js`. Its title is "In the style of a 2-channel DJ controller". The renders ran with no console errors.
- `extra.js` adapts the S4 MK3 hook (copied, not imported) and adds the end-wall lean and the grip pockets. It draws:
  - the brushed jog tops and knurled rims;
  - CUE / PLAY frames with a bright rim and chamfered caps;
  - small left-aligned key legends, with a boxed SHIFT;
  - the gloss FX band;
  - the leaning end walls with ribbed grip pockets.
- **Renders** (`model/renders/`): top, front, rear, left, right, hero (dpr 2), and jog, pads and mixer close-ups.
- **Comparisons** (`model/comparisons/`): side by side and 50/50 overlay for each solved camera. In all three the body outline, jogs, pads, keys, knobs and faders sit on the reference within a few pixels.

## Still different
- **Tempo-strip legends.** The manual drawing and every maker render print KEYLOCK above SYNC, with the grey strip under the lower key only. Three real photos (bonedo_00, bonedo_12, crossfader_s2mk3) show SYNC above KEYLOCK and the strip behind both keys. The model follows the real units, so the maker comparisons differ there.
- **Brand marks are left blank:** the top-left logo, the jog centre logo, the front wordmark, the rear logo and the end-face wordmark.
- **Grip pockets** are drawn as a dark ribbed trapezoid on the slanted end face, not as a real cut into the body. Their depth and height are estimated.
- **Lit colours** of pads and keys are as rendered by the maker. Unlit keys in photos have translucent light-grey sides; ours are plain dark.
- **The padlock icon over the Kensington slot is not drawn,** because the engine's face prints have no icons.
- **Jog top:** the maker's has a bevelled bright edge and a darker printed centre zone; ours is plain brushed metal.
- **Channel-fader caps** are drawn near mid-travel, as on the maker renders. The manual draws them at the top.
- **Feet** are estimated: 4 corner pads, 20 x 22 mm.
