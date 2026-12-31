# Inpulse 300 MK2 dossier: what we got and what we could not (2026-12-18)

Device id `djcontrol-inpulse-300-mk2` (2-channel DJ controller, batch 04). Model page title: "In the style of a 2-channel DJ controller".

Verdict: every visible control is placed: 86 on the top, 1 on the front and 5 on the rear (the ends have none). There is no to-scale maker drawing of the top (the manual and the Serato quick start only have raster pictures), so the layout was measured on the software partner's 1800 x 1200 straight-down render (`photo`, about 0.3 mm against an independent maker render). The 3D model lines up with the maker's top render, a maker 3/4 render, a real-unit photo and the partner's rear render.

## Got
- Manuals:
  - the 21-language user manual (English pp. 2-70: features, specs, connectors, Vegas mode);
  - the one-page quick start guide (vector sketches of the front and rear edges only);
  - the Serato DJ Lite quick start;
  - the warranty leaflet.
- Pages (33 saved texts):
  - maker shop page with the size accordion, maker support page;
  - Serato hardware page, Serato support article, VirtualDJ (4), DJUCED and Mixxx (MK1 mapping) pages, an Algoriddim thread;
  - reviews: bonedo (DE), Digital DJ Tips (MK2), and two MK1 reviews kept for comparison;
  - news: bonedo NAMM 2022, Digital DJ Tips launch, gearnews;
  - retailers: Amazon, Chuck Levin's, Currys, DJ Kit, Equipboard, Guitar Center, Long & McQuade, Musician's Friend, Thomann (Wayback copy and US pages), Woodbrass, zZounds.
- Files: 159 saved (16 maker images, 51 retailer photos, 30 other photos incl. 24 bonedo real-unit photos, 25 diagrams, 4 manuals, 33 pages) and 24 link-only entries. All are in `reference_files` / `reference_links`.
- Step 0 (brief v3): 9 files that were fetched past a block were deleted and their entries removed (support.hercules.com KB pages x5, the www.hercules.com product page, a Wayback copy of that page, two reverb.com listings). See `raw/NOT-FOUND.md`.
- Published specs:
  - 480 x 286 x 52 mm and 1.8 kg (maker shop; Thomann, bonedo and Digital DJ Tips agree);
  - USB bus power, USB-B 2.0;
  - 24 bit / 44.1 kHz; master 2 x RCA (5 dBu at 1 kOhm); headphones 3.5 mm on the front;
  - proprietary expansion port (reserved) on the rear;
  - white rubber pads; Serato DJ Lite and DJUCED included;
  - NAMM 2022, launch 22 September 2022, EUR 199.99 / GBP 179.99 (bonedo news).
- Third-party sizes:
  - jog 150 mm (Thomann, bonedo spec box) and 140 mm (bonedo text): the jog measures 140.6 mm and its dark well 148.9 mm, so both are right;
  - tempo fader 40 mm (bonedo).
- Measured (all in `dossier.json` with tags):
  - top face 476.7 x 282.1 mm; base 480 x 286 mm; walls lean out 1.65 mm at the ends and about 1.95 mm front and rear;
  - top face 31.7 mm above the desk (29.0 mm wall + 2.7 mm feet); tallest part (browser encoder) 18.1 mm above the top;
  - six round rubber feet, 14 mm, from the underside photo;
  - rear sockets from the square-on rear render; front jack from bonedo 12 and Thomann 17904018.
- Variants: product numbers 4780944 and 4780945 are both listed on the support page with no difference described. No Red or Silver edition exists for the MK2 in the saved pages. The 2018 MK1 is a different unit.

## Not obtainable
- A to-scale top drawing: only raster top pictures exist (manual p.8, Serato QSG p.3). The QSG vector sketches show only the front and rear edges and are not to scale.
- Any view of the end faces (only seen at an angle in 3/4 renders).
- A dimension drawing, spec sheet, service manual, exploded view, teardown or FCC photos (the unit has no radio).
- Fader travel and cap sizes from the maker (bonedo gives 40 mm for the tempo fader only).
- Underside label text (800 px photo).
- A 3D model of this unit (Sketchfab API, GrabCAD: none; Thingiverse, Printables, TurboSquid 403).
- What the two product numbers mean.

## Checks
- Scale: the measuring render's outline is 1580 x 935 px. With the top face at 476.7 mm (480 mm base minus the flare measured on the rear render) it is 3.3145 px/mm and 282.1 mm deep; 286 - 282.1 = 3.9 mm, which is the front + rear flare (2 x 1.95 mm).
- Underside photo: base ratio 1.680 against 480 / 286 = 1.678.
- Jog well 148.9 mm against 150 mm published (-0.7 %); jog 140.6 mm against 140 mm (+0.4 %).
- Independent maker top render (`hercules_DJCInpulse300MK2_Top-slicer_2499x1711.jpg`): scale + offset fit on 32 keys and pads: 4.4724 px/mm, 1.27 px RMS = 0.28 mm, worst 0.69 mm (right PLAY). Same fit on the measuring render: 25 points, 0.27 mm RMS.
- Rear: the RCA pair sits at unit x 240.6 / 255.9 on the rear render and under the mixer strip at x 239-257 on the top render.
- Height: 31.7 + 18.1 = 49.8 mm against 52 mm published (-4 %).
- Right deck = left deck + 296.7-297.2 mm; each deck is placed from its own measurements.
- Layout overlays (`verification/`): measuring render, maker top render and a real-unit photo (bonedo 06, white pads, homography from the 4 top corners). All keys, pads, wells, slots and jogs sit on their outlines.

## 3D model (model/)
- `model/index.html` built with the shared engine plus `model/extra.js`. Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, the pads and the mixer. No console errors.
- Look: powered, as in the maker renders (red-lit pads, lit key frames, blue browser ring). Real unpowered units have white rubber pads and grey keys.
- `extra.js` adds what the engine cannot draw:
  - outward-leaning walls (the base is larger than the top face): the body box is replaced by a lofted shell, and the face prints and sockets are leaned and moved onto it;
  - a 16-facet jog skirt (the finger notches);
  - the jog centre ring, the browser's lit ring and chrome top rim, and the chrome rims of the filter knobs;
  - lit triangle guide arrows;
  - cap graphics: the list icon on the assistant key, the two wedge arrows on the beatmatch key, and the corner triangles on the mode keys.
- Solved cameras (`work/cam-*.json`, `python3 -I ../tools/solve_camera.py`):

| camera | image | points | error |
|---|---|---|---|
| maker top | `hercules_DJCInpulse300MK2_Top-slicer_2499x1711.jpg` (shot at 1461 px) | 32 (scale + offset only, near-orthographic) | 1.27 px RMS at 4.47 px/mm = 0.28 mm |
| maker 3/4 | zZounds maker render `..._02_Main_...` (shot at 1600 x 847) | 28 | 2.51 px |
| real photo 3/4 | `thomann_556736_17904007_800.jpg` (lit real unit) | 37 | 0.65 px |
| rear | partner rear render (1500 x 1000), orthographic at 2.77 px/mm | - | visual |

- Comparisons (side-by-side and 50/50) are in `model/comparisons/` (private): top-maker, top-partner, maker-34, real-34, rear. The body outline, jogs, knobs, keys, pads, faders and the VU line up in all of them.
- What the engine should gain: outward-flared walls with leaned face prints; faceted jog skirts; a lit ring round an encoder base and a chrome rim on knob tops; lit triangle indicators; small cap icons (a list icon, double wedge arrows, a corner triangle); `printed_icon` on vertical faces (the front headphone icon is ignored now); printed scales that stay visible inside `wells` (the tempo wells are drawn as `recess` prints for this reason).

## Still different
- The front of each deck is a sculpted concave sweep; the model has a flat face with a lighter centre panel. The flared band also covers the lower part of the flat front centre panel.
- The top edges have a small (about 1.2-1.5 mm) chamfer and the corners are chamfered; the model uses a 3 mm round and no edge chamfer.
- The jog skirt facets are evenly spaced flats; the real notches are angular grooves of varying size. The jog top shows ring grooves, not fine vinyl grooves.
- Fader caps are plain boxes (the real ones are ridged). Their heights (11 mm), the pad height and the filter-knob height are estimates.
- Pad numbers, the small 3-segment look of each VU LED, the expansion port's 8 pins, the screw between the RCA jacks and the keyhole shape of the security slot are simplified.
- The silver strip is drawn mid-silver: bright in the maker renders, a darker grey in real photos.
- The headphone icon under the front jack is not drawn (the engine ignores `printed_icon` on faces).
- All logos (maker, both software partners, model name, jog centres, ends) are left blank on purpose.
