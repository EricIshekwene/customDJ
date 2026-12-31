# Traktor MX2 dossier: what we got and what we could not (2026-12-18)

Verdict: all 121 visible controls are placed (111 top, 8 rear, 2 front). There is no vector drawing, so positions were measured on the maker's straight-down 5000 px press render, scaled to the published 511.4 mm width (about ±0.3 mm). The 3D model is built only from the dossier. It lines up part for part with the maker's top and 3/4 renders and with two real photos.

## Got
- **Manuals**
  - NI user guide PDF, 21 pp. Its top overview on p.9 is a raster render.
  - Press release PDF.
  - 4 pages of the HTML online guide, plus its 21 images (callouts for the top, front and rear panels).
  - VirtualDJ hardware manual: 9 pages and 13 images.
- **Pages:** 40 saved texts.
  - NI: product page, specifications, FAQ (questions only), blogs, press kit page.
  - Reviews: Digital DJ Tips, MusicRadar, Crossfader, Mixtape Madness.
  - News: DJ TechTools, MusicRadar, Sound On Sound, Beatsource.
  - Retailers: Thomann GB, Thomann B-stock, Thomann reviews, Long & McQuade, Vintage King, Woodbrass blog.
- **Sources:** 197 entries.
  - 107 photos: 65 maker, 27 retailer, 15 other. The maker set includes 6 clean 5000 px press renders (top, two high angles, steep angle, front, rear).
  - 32 diagrams, 40 pages, 2 manuals, 16 links.
- **Spec:** 511.4 x 323.1 x 61.9 mm, 2730 g (NI specifications). Sizes from other sources agree; they are recorded side by side in `body.published.conflicts`. The control counts (58 buttons, 6 encoders, 21 pots, 16 pads) and the ports come from the maker's text.
- **Top panel:** 111 controls.
  - By section: deck left 39, deck right 39, mixer 33.
  - By type: 58 buttons, 21 knobs, 16 pads, 6 encoders, 2 jogs, 2 tempo faders, 2 channel faders, 1 crossfader, 2 meters and the clip LED.
  - Each one has its type, position, size, cap height, legend and lit colour.
  - 65 printed graphics on the top: legends, insets, recess rings, icons, ticks, and 1 blank brand zone. The rear has 9 prints and the front 1, each with 1 blank brand zone.
- **Rear (8):**
  - OUT 3.5 mm
  - RCA R and L
  - MIC 6.35 mm
  - MIC VOL knob
  - USB-C
  - PSU socket
  - ON button
- **Front (2):** headphone jacks, 3.5 mm and 6.35 mm.
- **Body:**
  - Two-tone shell: black upper shell 20.7 mm; smoky translucent lower shell 21.35 mm, inset 10.3 mm at the ends.
  - Black rear I/O block.
  - The top face sits 43.7 mm above the desk.
  - 6 feet, 17 mm in diameter.
  - Materials are recorded.
- **Templates:** 29 in components.json: 2 knobs, 11 keys, 2 encoders, jog, pad, tempo fader, channel fader, crossfader, meter and 8 sockets.
- **Internals:** function level only.
- **Variants:** none known (`identity.variants`).

## Not obtainable
- **No vector or to-scale drawing.** `tools/pdf_vectors.py` finds at most 19 vector paths on any page of the two PDFs (`work/vector-scan.txt`).
- **No published sizes for the jog, pads, faders, knobs or fader travel.**
  - The only clue is in the live NI FAQ, checked with WebFetch: the jogs are "the same size as Traktor S4's jog wheels".
  - Our sizes are measured on the render. Travel is an estimate.
- **No left or right elevation.** The underside exists only as one 800 px retailer render.
- **No teardown, service manual or spare parts.** There is no FCC ID (USB only), so no FCC photos. No PSU rating is published.
- **No 3D model of this unit:** none on Sketchfab, GrabCAD, CGTrader, Thingiverse or TurboSquid.
- **Bot walls, not bypassed:** Sweetwater, zZounds, American Musical, iDJNow, Equipboard, Reverb, bonedo.
- **Step 0:** 9 files were removed because they were fetched past a block:
  - guitarcenter.com: 1 page
  - media.guitarcenter.com: 6 renders
  - musiciansfriend.com: 1 page
  - magneticmag.com: 1 page
  - None was the source of a value, a camera or a comparison. The list is in raw/NOT-FOUND.md.
- **FAQ figure dropped:** the "eight effects" figure for the mixer FX is not in the saved text. The saved pages say nine, and the dossier uses nine.

## Checks
- **Scale:** the top render is 7.888 px/mm at 511.4 mm wide.
  - Depth: 322.9 mm against 323.1 published (−0.06 %).
  - Height (rear render, 7.853 px/mm): top face 43.7 + knob fins 18.5 = 62.2 mm against 61.9 published (+0.5 %).
- **Knob gaps:** every one fits 21.53–21.61 mm (circle-fit rms 0.05–0.07 mm).
- **Right deck:** it is the left deck moved 312.91 mm.
- **Counts:** all match the maker's hardware list.
- **Layout drawn back over other images (verification/):**
  - The press render.
  - A Woodbrass top photo.
  - A real top-down photo (Digital DJ Tips): 24 points by homography, mean 1.22 px (about 0.6 mm), max 2.9 px.
- **Cameras** (`work/cam-*.solved.json`). Our tools/solve_cam.py rejects mirror poses (camera below the desk) and LM-refines the result.

| camera | image | points | reprojection (mean / max) |
|---|---|---|---|
| maker top | press render, straight down | 40 | 0.14 / 0.15 px (fixed 5.4 m camera; partly circular, since positions were measured on it) |
| maker 3/4 | press render 3, 1600 px | 17 | 2.15 / 5.27 px |
| real 3/4 | MusicRadar review photo, 1600 px | 26 | 2.23 / 5.18 px |
| real top | Digital DJ Tips photo, 1208 px | 24 | 1.30 / 2.60 px (near-planar, so the distance is loose) |

## 3D model (model/)
- **Page:** `model/index.html`, built by the shared engine plus `model/extra.js`. Title: "In the style of a 2-channel DJ controller". No logos are drawn.
- **Renders** (`model/renders/`): top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads and mixer. There were no console errors.
- **Comparisons** (`model/comparisons/`): side-by-side and 50/50 overlays for maker top, maker 3/4, real 3/4, real top and maker rear.
- **Fixed after the first comparisons:**
  - Key and round-key legends are 1.35x larger and fitted to the cap. Pad-mode icons are larger.
  - The lower-shell glow is confined to the ends; the long faces are smoky.
  - The jog lip is darker and the jog ridges are lighter.
  - Engine knob ribs were replaced by a knurl on the upper part, with a pointer fin.
  - A jog wheel profile replaced the engine cone, and the translucent shell was made opaque.
  - The rear MIC VOL knob got its pointer.
- **extra.js was needed.** The engine should gain:
  - Shell:
    - a two-tone, inset lower shell with an emissive translucent look, and a rear I/O block
    - face prints limited to a z band
  - Knobs and encoders:
    - a knurl z-range on knobs, plus a pointer fin
    - an encoder top-disc diameter
  - Jog: a jog `shaped_profile` lathe, with slanted knurl and a marker line.
  - Legends and icons:
    - a key legend size (cap_text_mm) and a font width for printed text
    - the inner lit ring on round keys (ring_light) and the lit rounded-rect rings on pads
    - custom pad-mode icons (hotcue, stems, pattern, flux_loop, two_notes)
  - Other:
    - a saddle fader cap
    - a front socket inset
    - an option to turn off floor shadows for maker-render comparisons

## Still different
- **Lower shell:** it is an opaque box with an emissive gradient. The real one is smoked translucent and lights the desk. Our end faces read slightly more saturated. The 2.5 mm front and rear inset is an estimate.
- **Fonts:**
  - Legends use our condensed web font, so letter widths differ.
  - Panel prints (2.0 mm) are a little smaller than the maker's.
  - Pad-mode icons are our own drawings.
- **Jog:** the inner profile between the wall and the top plate is read from shading only. The ridges are an approximation.
- **Textured insets** (FX units, mixer FX) read lighter in real photos than in our model, which follows the maker render.
- **Rear sockets:**
  - The PSU socket is drawn round; the maker's has a square housing.
  - USB-C is a plain slot.
- **Estimates:**
  - Heights of keys, pads, fader caps and the Move/Loop encoders: ±2 mm.
  - Front jack x position: ±2 mm.
  - Feet y position: ±5 mm.
- **Lighting:**
  - Lit colours show one state, the maker render's. In use the software sets them.
  - Our renders add floor shadows that the maker renders do not have.
- **Brand zones** are left blank: the vertical wordmark, the front wordmark and the rear logo.
