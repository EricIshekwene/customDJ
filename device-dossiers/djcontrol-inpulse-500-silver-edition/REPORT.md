# Inpulse 500 Silver Edition dossier: what we got and what we could not (2026-12-18)

Device id `djcontrol-inpulse-500-silver-edition` (2-channel DJ controller, batch 05). This is a variant of the finished `inpulse-500`: it started from a copy of that dossier and its `model/extra.js`, and was then measured on its own Silver images. Model page title: "In the style of a 2-channel DJ controller".

**Verdict.** The layout and chassis are the same as the parent's, to a median of 0.4 mm. The finish is different: the whole mixer faceplate is brushed silver metal with dark legends, the Filter/FX strip and the VU windows are black, and a SILVER EDITION badge sits under the model name. A few parent positions were wrong and are re-measured here: the VINYL / SLIP / QUANT rows, the left autoloop encoder, the front headphone jacks and the rear sockets.

All 94 top controls, 2 front and 11 rear items are placed. The 3D model lines up with three solved cameras: the maker top render at 1.37 px, the retailer 3/4 render at 1.76 px and a real photo at 1.94 px.

## Step 0
13 files fetched past a block were deleted from `raw/` and `sources.json`, and listed in `raw/NOT-FOUND.md` ("Removed: fetched past a block"):
- 5 page texts from www/shop/support.hercules.com. Curl met a Cloudflare challenge, then a headless load got through.
- 1 Reverb listing text and 7 Reverb gallery images. Reverb answered 403, then a headless load got through.

No removed file was used. Two maker pages (Silver and standard) were re-read with one plain WebFetch each, with no challenge. What they confirmed is in `reference_links`.

## Got
- **Images (Silver unit):**
  - maker top render, 2000 x 2000: the measuring source;
  - Musician's Friend: 10 images at 2000 x 2000 (top, rear, front, two 3/4 views, bag);
  - Hercules shop: 6 images plus a banner;
  - maker feature images: 5 at 500 px;
  - Andertons: 4; Long & McQuade: 1800 px;
  - Amazon: 5 images at 2560 x 1707. Two of these are real lifestyle photos of a powered unit (81vMNDBtFQL 3/4, 71PmCDqodjL near top-down from behind).
- **Shared with the standard unit:** English manual (34 pp), quick start, MIDI commands, Serato hardware page. Two black-unit images were saved but not used for any Silver value.
- **Pages (3p):** Musician's Friend, Andertons and Long & McQuade Silver pages. Two maker pages were read by WebFetch (pub).
- **Identity:**
  - maker Guillemot Corporation (manual p.33);
  - item numbers L&M "INPULSE 500 SLV", Andertons 4781060, MF M20725000000000, Amazon B0DSY7GC4F;
  - `identity.variants`: the standard unit, and other colourways as unknown;
  - `identity.parent` = `inpulse-500`.
- **Specs:**
  - published 54 / 54.2 x 29.6 x 5.6 / 5.7 / 7 cm, 3.2 kg, jog 14 cm;
  - software: DJUCED Pro licence key, Serato DJ Lite, Pro upgrade;
  - box adds a transport bag (MF: semi-rigid case);
  - price USD 489.99 (MF), CAD 719 (L&M).
- **Top panel:** 94 controls.
  - Position is `photo` for all 94. Breakdown:
    - 55 found automatically on the Silver render within 1.5 mm of the parent position;
    - 8 re-measured and moved;
    - 31 checked with row-edge profiles, ring fits or by eye on the camera overlay.
  - Height is `photo` for 32 (cap tops used in the 3/4 cameras); the other 62 keep `est`, src "parent inpulse-500, not confirmed".
  - 114 prints. Legends and scales are dark on silver and light on the black strip. Every logo is a `brand_mark` zone, including the model-name and SILVER EDITION badge zone [466, 3, 538, 13.5].
- **Front:** 6.35 mm jack at x 322.2 and 3.5 mm jack at x 347.5 (`photo`, Silver front render).
  - The parent's "small hole" is a printed headphone icon; it is now a print.
  - The front model-name zone is marked as a `brand_mark`.
- **Rear:** 11 items re-measured on the Silver rear render (3.664 px/mm, ring and edge fits). They sit 0.5–1.7 mm from the parent; the aux 3.5 mm jack is 3.1 mm off. DIN 16 mm and lock slot 27.6 mm are `photo`.
- **Body:**
  - top face 542 x 289 mm (depth `photo`);
  - body 44.2 mm, confirmed on the Silver rear (44.8) and front (44.3) renders;
  - tallest part 21 mm (`photo`);
  - modules: three silver mixer plates (#8e9094, metal) and a black FX strip [211.4, 149.3, 330.1, 180.7].
- **Materials:** silver metal faceplate (3p, MF "premium silver-colored metal faceplate"), sampled #9b9da1 on a real photo. Black FX strip. The bag is listed and not modelled.
- **Files:** `components.json` has 29 templates (the parent's 30 less the hole socket). `layout-top.csv` has 94 rows.

## Not obtainable
- No Silver manual, spec sheet or drawing; the Silver unit uses the standard manual. No release date for the Silver unit in the saved sources.
- No square-on real photo of the Silver unit (top, ends or underside). The two real photos have hands over the mixer.
- No teardown or internals; there is no radio, so no FCC filing. No 3D model (parent search not repeated).
- Feet, end caps, underside, the end grip groove and 62 control heights are the parent's values and are not confirmed on Silver images.
- Reverb Silver listings: blocked, and the one that loaded was removed in Step 0. Newegg and Galaxus: 403. No Silver listing at Thomann, Gear4music or zZounds.
- **Conflicts, kept side by side in `body.published`:**
  - height: 5.6 cm (manual) / 5.7 cm (MF, Andertons) / 7 cm "Body" (maker page), and 8 / 9.1 cm with the feet extended;
  - width: 54 / 54.2 cm;
  - feet raise: 35.6 mm (MF) against 35 mm (manual) against 32.5 mm measured by the parent.

## Checks
- **Measuring source: maker Silver top render, 2000 x 2000.**
  - A camera was solved through 48 automatically found points: 1.54 px (0.49 mm), camera about 1 m above the unit.
  - 68 controls were back-projected through that camera: median 0.41 mm and mean 0.65 mm from the parent layout; 53 are within 1 mm.
- **Scale checks:**
  - depth 289.2 mm through the camera;
  - jog platter base 141.9 mm against 140 published (+1.4 %); bevel 158.5 mm; top 117.6 mm;
  - pads 20.6–21.0 mm on a 25 mm pitch;
  - the right VINYL row equals the left row + 358.3 mm.
- **Changed after checking:**
  - VINYL / SLIP / QUANT: 1.1–1.7 mm further out on both decks, from row edge profiles;
  - left autoloop: 2.5 mm right, from a cap ring fit with 0.3 px rms;
  - front jacks: +4.2 / +2.0 mm (two renders agree within 0.3 mm);
  - rear sockets as listed above.
- **Overlays:** `verification/overlay_top_silver_render.jpg` (camera corners) and `verification/overlay_top_mf_render.jpg` (a second, different Silver top render, 4-corner fit). Every outline sits on its control.

## 3D model (model/)
- Built from `dossier.json` with the shared engine and `model/extra.js`. No downloaded model was used and no logos are drawn.
- Renders: top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads and mixer. No console errors.
- Cameras. Side-by-side and 50/50 overlays are in `model/comparisons/`.

  | Camera | Image | Points | Error |
  |---|---|---|---|
  | cam_top | maker Silver top render (centred crop, 1600 x 1000) | 48 | 1.37 px |
  | cam_angle | Musician's Friend Silver 3/4 render (feet extended) | 31 | 1.76 px |
  | cam_real | real Silver unit, Amazon lifestyle photo | 19 | 1.94 px |

  In cam_angle and cam_real, the knob, jog and pad tops at the parent heights fall within about 2 px. This is how 32 heights were confirmed.
- **Fixed after comparing:** the first silver came out far too light (#eaebf0 rendered against #bababa on the maker render). The plate now uses #8e9094 at metalness 0.35 and roughness 0.5, which renders #bdbec3 against the reference's #bababa. The black strip and VU windows were made matte.
- **`extra.js`:**
  - Kept from the parent: jog bevel and top ring, browse collar and red ring, autoloop collars, LED triangles, fader-cap chrome plates, knob rims, end screws.
  - New: metalness and roughness maps for the modules marked `metal` (the engine has one roughness for the whole top face), and dark screw heads from `body.engine.screw_color`.
  - The engine should gain:
    - per-module finish (roughness, metalness, colour);
    - screw colour per print;
    - jack nut colour (gold);
    - everything the parent listed.

## Still different
- The pads are drawn fully lit and saturated; the renders show pastel pads.
- The deck pad sections are slightly lighter than the render's near-black.
- The black FX strip renders as dark grey (#262626 against #070707).
- The silver has no brushed texture or gradient.
- The feet are folded in the model; the 3/4 render shows them extended as tall angled legs.
- The rear 1/4" jack nuts are gold in the Silver rear render; the model draws them nickel.
- The jog skirt is simpler than in the renders.
- The front headphone icon is a plain glyph.
- On cam_angle and cam_real, the screws near the front sit 4–6 px from the model. Their positions check out within 0.5 mm on the top render, so the cause is not settled.
