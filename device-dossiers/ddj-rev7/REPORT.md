# DDJ-REV7 dossier: what we got and what we could not (2026-12-18)

Verdict: all 168 visible controls (125 top, 18 front, 25 rear) were measured on the maker's own to-scale vector drawing (manual DRI1713D, page 12 top and page 13 front and rear). The drawing scales to every published size it shows. The 3D model is built only from the dossier. It lines up part for part with the maker's top and 3/4 renders and with two real photos (cameras solved to 0.29 to 1.70 px).

## Got
- **Manuals:** Operating Instructions rev D (current) and rev B, with technical data p.106-108 and the to-scale drawings on p.12 and p.13. Also the quick start, the rekordbox and Serato hardware diagrams, and the slip-sheet FAQ (16 manual files, 29 diagrams).
- **Pages:** 57 saved page texts, including:
  - the maker product page and the gold DDJ-REV7-N page;
  - news, Serato and the Red Dot entry;
  - reviews from bonedo, djtechtools and digitaldjtips;
  - retailers (thedjshop, Korn and others).
- **Photos:** 57 maker renders, including the maker's own 1792 px orthographic top render; 23 retailer photos; 79 other photos (reviews, side photo); 10 internals thumbnails.
- **Published specs:**
  - size and weight: 732 x 382.2 x 82.4 mm, 10.7 kg;
  - platter: 207 mm die-cast, 3-phase brushless servo direct drive, 0.18 N m starting torque, 33 1/3 and 45 rpm, pitch +/-8/16/50 %;
  - display: 3.5-inch on-jog display;
  - power: 24 V DC, 1000 mA;
  - audio formats and outputs, and the software list.
  
  Everything is in `specs`, with conflicting figures side by side.
- **Top panel:** 125 controls. Each has its position and size from the drawing (about 0.3 mm), a cap height (109 drw, 4 photo, 12 est), legends and lit colours. There are also 132 printed panels and prints: recess frames, fader scales, meter dB text, the JOG SKIP arc, platter notches, the power icon, and brand_mark zones that are left blank.
- **Front:** 18 controls (10 knobs, 5 switches, 2 sockets, 1 button) with 45 prints, from the p.13 front elevation.
- **Rear:** 25 controls (18 sockets, 2 switches, 2 knobs, 2 terminals, 1 button) with 19 prints, from the p.13 rear elevation.
- **Body:**
  - top face 732.0 x 362.0 mm, with the top face at z 62.0 and the tallest part (EQ knobs) 20.4 mm above it;
  - end walls vertical down to z 13.0, then a chamfer 11.6 mm inward at the underside;
  - the polygon outline of the mixer's upper plate, panel seams, and 4 feet (x from the drawing);
  - a hand-grip recess in each end wall (from a photo).
- **Platter:**
  - drawn circles Ø203.6, 181.4, 178.4, 176.2 and 173.0;
  - grooves every 2 mm from Ø94 to Ø168;
  - 4 rows of strobe dots (r 92 to 100);
  - a portrait screen window 53.0 x 74.2 mm inside a knurled ring Ø74;
  - the top sits 16.5 mm above the top face;
  - an acrylic top plate with vinyl grooves (maker page; bonedo: "abnehmbare Acrylhaube").
- **Variant:** DDJ-REV7-N (gold): same body, controls and layout (`identity.variants`).
- **Internals:** function level plus the service parts list (motor assembly, jog platter, jog LCD, jog window). No photos.
- **Templates:** 59 pickable parts in components.json: 27 buttons, 6 knobs, 1 encoder, jog/platter, pad, pitch, channel and 2 crossfader types, LED meter, display, paddle lever, 4 switches, 10 sockets and 2 terminals.

## Not obtainable
- **Missing views:**
  - no underside photo, so feet y and size are estimated;
  - no straight-on end elevation, so the grip recess comes from one oblique photo.
- **No internal or service material:** no service manual, teardown photos (videos only, recorded as links), schematic or FCC ID.
- **No usable 3D model:** the only one (Sketchfab, DDman1000) is not downloadable and was recorded only.
- **Deck control heights:** the rotary selector, STOP TIME and tempo cap are hidden by the platters in both elevations. The rotary selector and tempo cap come from the maker rear render; STOP TIME is estimated.
- **Estimated cap heights:** crossfader and headphone cue fader caps are not visible in any elevation.
- **Fader travel is not published:** channel 40 mm and crossfader 44 mm are the printed scales.
- **Published numbers disagree (recorded, not forced):**
  - tempo slider "60 mm" (thedjshop) vs 100 mm on the drawing and "10 cm" (bonedo);
  - jog top plate 7 inch marketed vs 207 mm platter (manual); drawing: Ø173.0 top plate edge, Ø203.6 rim;
  - slip sheet OD 174 mm (manual p.104) vs 175 mm (support FAQ);
  - djtechtools "9-inch steel platters" (likely wrong);
  - bonedo "250 x 200 mm" pads and "350 x 100 mm" OLED (typos).
- **Dropped:** homedjstudio 731 x 81.3 x 381 mm is not in the saved page text.
- **Blocked sites:** Kirstein, Musik Produktiv, Thomann (item gone), MusicRadar, Amazon and others (see raw/NOT-FOUND.md).
- **Removed on 2026-12-18** because they were fetched past a block (raw/NOT-FOUND.md): 74 files and 6 links from Alto Music (15), zZounds (15), Pioneer DJ Store (13), Guitar Center (11), Woodbrass (7), DJ Kit (5), AVL Gear (2), Leisuretec (2) and one each from Equipboard, Musician's Friend, Reverb and Serato Support. Redone: the top and 3/4 comparisons and the top overlay (now on the maker's own renders); the 18 AVL part numbers and the parts-list board names could not be re-sourced and are now empty `est` entries.

## Checks
- **Drawing p.12 scaled to the published 732.0 mm width:**
  - top face 362.0 mm deep;
  - overall depth 382.28 mm (published 382.2);
  - control centres land on 0.5 mm values (CAD output).
- **Front and rear elevations (p.13):** each scaled independently, both give 82.40 mm height (published 82.4). The platter base spans 207 mm (published 207).
- **Symmetry:**
  - right deck = left deck + 490.0 mm on every shared control;
  - mixer channel 2 = 732 - x of channel 1 (EQ 429.11 vs 429.0).
- **Maker top render:** first checked on the 4544 px zZounds copy (6.2072 px/mm on both axes; since removed). Re-checked on the maker's own 1792 px render (2.2268 px/mm): lit pads and keys sit 0.32 mm (median) from the dossier; the lit slot keys read 2.4 mm off because only their label band lights.
- **Layout overlays** (verification/), drawn back over:
  - the drawing;
  - the maker top render;
  - a real top photo (djlifemag);
  - a real 3/4 photo (bonedo). The only offset is the expected parallax on tall knobs.
  
  `layout-plain.jpg` has no maker image under it.
- **Solved cameras** (../tools/solve_camera.py; pads found automatically, mirrored matches rejected):

| Camera | Points | Error |
|---|---|---|
| maker-top (pioneerdj.com render) | orthographic, framed by matching silhouettes | 732.0 x 382.2 mm against our 732.0 x 380.9 mm |
| maker-angle (Crossfader-hosted press render) | 18 (16 pads, both START/STOP rings) | 1.45 px |
| real bonedo 3/4 | 20 (16 pads + 4 corners) | 1.70 px |
| real djlifemag top | 18 (16 pads + 2 corners) | 0.31 px |

## 3D model (model/)
`model/index.html` is built with the shared engine plus `model/extra.js`. Page title: "In the style of a battle-style DJ controller with motorised platters". No logos and no downloaded model. Renders are in model/renders/: top, front, rear, left, right, hero and close-ups of the platter, pads and mixer. No console errors.

The comparisons in model/comparisons/ hold side-by-side and 50/50 overlays for each camera.

extra.js was needed for:
- the platter: a sloped rim with 4 dot rows, a dark band, an acrylic grooved plate, a knurled ring, the portrait screen and the 12 o'clock marker;
- the START/STOP metal domes;
- the mixer's polygon upper plate and seam;
- brushed grain on the upper plates;
- the chamfered end profile, with face planes clipped to it;
- the grip recesses.

Still different:
- **Screen and pad content:** the on-jog screen shows our own generic content. Pads are lit as in the maker render (the real unit is white when idle).
- **Fader caps:** an even metallic grey, not true chrome with dark inserts.
- **Simplified parts:**
  - the paddle levers;
  - the rear cord hook (engine fallback shape);
  - the 3-position input selector, which shows 2 positions;
  - the front slide switches, which slide vertically.
- **Lighting:** the rear face renders dark under the default lights.
- **Brand marks:** maker, model, software and fader logos are left out on purpose.

## Engine gains needed
1. **build.mjs/main.js:** `--extend` never runs, because ESM import hoisting means main.js reads `window.__EXTEND__` before the shim sets it. The workaround is in extra.js (it sets the global itself).
2. **Perspective far plane:** it should scale with camera distance. A near-orthographic solved camera 29 m away was clipped, so the ortho query was used instead.
3. **New body and panel features:**
   - a motorised-platter part: sloped dotted rim, acrylic grooved plate, non-round centre window;
   - polygon module plates and printed polygons;
   - an end-chamfer body profile with clipped face prints;
   - a brushed-metal plate texture;
   - a metal START/STOP dome.
4. **Switches and sockets:**
   - rotation for face slide switches;
   - 3-position switches;
   - a 'hook' socket style.
