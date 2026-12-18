# Traktor Kontrol S3 dossier: what we got and what we could not (2026-12-18)

Verdict: all 125 visible controls are placed: 110 on top (30 per deck, 50 in the mixer), 3 on the front and 12 on the rear. There is no vector drawing. Positions were measured on the maker's top render, using the Guitar Center 2000 px copy scaled to the published 544 mm width (3.649 px per mm). Raised parts were corrected for the render's perspective. The layout lines up with a real straight-down dealer photo within about 1 mm. Heights are estimates (`est`).

## Got
- **Manual:** the English manual 01/2020 (39 pp, rasters only). Its top overview (p.10) is the maker render with boxes; extracted at 2641 x 1614.
- **Maker pages (Wayback copies):** specifications (audio figures), compare (size, weight, type line), overview, downloads. NI support has an S2/S4 vs S3 table: 4.7 in jog, jog LED ring, 15/9-segment meters, ⅛ + ¼ in phones.
- **Maker renders:** Serato top-down (1800 x 1200), top-down angle, back and hero. The NI gallery (Wayback) and the DJ TechTools launch images.
- **Real-unit photos:**
  - Gear4music nearly-new set 535591–535606: straight-down, 3/4, rear halves and edges. It is a real studio shoot: the rear label reads 12V ⎓ 2A, where the renders print 15V ⎓ 1.2A.
  - Gear4music secondhand photos (unpowered: white pads, light grey key frames).
  - DJWORX first-look photos.
- **Published figures, side by side (not forced):**
  - 544 x 316 x 61.3 mm, 3.23 kg: maker compare page and Musikhaus Korn.
  - 540 x 360 x 66 mm: Gear4music and Muziker.
  - 533.4 x 311.9 x 61 mm, 9.3 lb: DJTT store.
  - 533 x 312 x 61 mm: Home DJ Studio.
  - Jog: 14 cm (Korn, Muziker, Stars Music); 5.5 in (Gear4music); 4.7 in (NI support).
  - Audio: 24 bit 44.1/48 kHz on the spec page vs 24 bit/96 kHz in the compare table.
- **Removed in Step 0:** 15 files fetched past a block (Reverb 4, Amazon 2, Equipboard 5, Guitar Center page text, Mixmag, Serato support, Woodbrass). See `raw/NOT-FOUND.md`.

## Not obtainable
- A vector drawing of any face.
- An underside image: the feet are `est`.
- Straight end elevations: the arch cut-out in each end face is ±10 mm, from oblique photos.
- Any maker height figure other than the overall 61.3 mm.
- Internals: no teardown, FCC photos, service manual or parts list.
- A MIDI/HID chart.
- 3D models: none of the unit exist; only a MakerWorld stand.

## Checks
- **Scale:** the top face measures 544 x 307.0 mm (aspect 1.770 on GC 00, 1.7747 on Serato, about 1.766 on manual p.10). The published depth of 316 mm is 9 mm more; it probably counts sockets or is a rounded figure. Both values are kept.
- **Sizes against published figures:**
  - Jog metal top 118.0 mm after the perspective correction (120.2 mm raw), against the 4.7 in (119 mm) jog in the NI support table.
  - Jog rim at the panel 141 mm, against the third-party 14 cm.
  - The real photo gives a 119.0 / 118.8 mm top (raw).
- **Perspective:**
  - The maker top render is taken from about 0.7 m. Panel-level parts (LED ring, dot rings, slots, prints) are used as measured.
  - Each raised part's shift was removed with its own L/R spacing. The right deck is the left deck moved 362.3 mm.
  - The jog tops moved 3.3–3.6 mm; keys and pads moved 0.3–0.7 mm.
- **Same render three times:** Serato, GC 00 and manual p.10 agree within 0.2 mm. They are one source, not three.
- **Layout drawn back** (`verification/`, private) over GC 00 (the measuring source), the Serato top and the real Gear4music 535591. On the real photo every control sits within about 1 mm.
- **Gear4music 535591 is squashed 1.5 % vertically.** Its top-face aspect is 1.80. Stretched back to 1.77, the camera solves to a physical 0.81 m above the desk.
- **Solved cameras** (points in `work/cam/`):

  | Camera | Points | Reprojection error |
  |---|---|---|
  | Maker top render (Serato copy, 1500 px) | 13 | 0.33 px |
  | Maker render, front elevated (Serato top-down-angle) | 9 | 4.03 px |
  | Real dealer photo (Gear4music 535591, de-squashed) | 13 | 0.25 px |

  The top-view cameras use the top-face corners, panel-level features and the two jog-top centres. The angle camera uses the corners, the front bottom edge and the three front sockets.

## 3D model (model/)
- `model/index.html` is built by the engine from `dossier.json` with `--extend model/extra.js`. The title is "In the style of a 4-channel DJ controller". The renders show no console errors.
- **What `extra.js` adds:**
  - Brushed jog tops.
  - A ribbed jog skirt that flares to the panel.
  - The LED ring with four lit arcs.
  - Knurled encoder rings.
  - CUE/PLAY with a light grey bezel and lit inner frame.
  - Small left-aligned key legends with lit frames.
  - The arched end cut-outs, drawn as dark recesses.
  - Two rear recessed holes.
- **No logos:** brand marks stay blank. That covers the top-left wordmark, the jog centres, the front wordmark, the rear logo and the left-end wordmark.
- **Renders** (`model/renders/`): top, front, rear, left, right, hero (dpr 2), closeup-jog, closeup-pads, closeup-mixer, plus one per camera (cam-*).
- **Comparisons** (`model/comparisons/`, private): compare-* and overlay-* for each camera.

## Still different
- Heights are `est`: knobs about 16 mm, jog 12.5 mm, encoders 14 mm, fader caps 15 mm. In the front-elevated view the maker's jog skirt looks taller and its ribs coarser.
- The front, rear and end wordmarks are blank (brand_mark), so the faces look plainer than the maker's.
- Encoder rings are drawn as dark knurl with a silver top. In the maker renders they range from chrome to dark depending on the lighting.
- Colours are the lit look of the maker render: blue jog arcs, RGB pads, coloured key frames. Unpowered real units show white pads and grey frames.
- The tempo fader cap is drawn as one silver-grey block; the maker's has a dark body with a light top.
- The end-arch span and depth, the feet, and the two rear holes (purpose unknown) are approximate.
- The power label is drawn as 12V 2A (the real unit); the maker render says 15V 1.2A. Both are recorded.
