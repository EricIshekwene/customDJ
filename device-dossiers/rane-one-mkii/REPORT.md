# RANE ONE MKII dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control on the top, front and rear is placed from the maker's own vector drawings (user guide v1.1, pages 6, 13 and 14), to about 0.3 mm. The 3D model is built only from the dossier. With solved cameras it lines up part for part with:
- the maker's top render (0.55 px mean over 47 points);
- a maker 3/4 press photo (2.25 px);
- a review photo of a real unit (2.0 px).

## Got
- **Manuals:** user guide v1.1 (31 pages), with vector drawings of the top (p6), the front (p13) and the rear (p14). Also the Serato quickstart, firmware notes v1.2.0.2, and the sibling ONE's guide v1.5.
- **Files:** 386 saved files and 36 more links, all in `dossier.json` `reference_files` / `reference_links`. They include:
  - maker press photos at 9504 x 6336: front, left, low angle, rear and 3 details;
  - maker and Serato renders: top, both ends, front, rear, 3/4;
  - retailer and review photos, including one underside photo;
  - Instrumental Parts spare-part photos;
  - web pages.
- **Published specs:**
  - size 674 x 345 x 124.3 mm;
  - weight 11.14 kg / 24.56 lb on the product page, the manual and bonedo, against 10.68 kg in the FAQ (both recorded);
  - 7.2 in control disc on an aluminium direct-drive platter, with a LOW/HIGH torque switch;
  - 100 mm pitch fader and Mag Four crossfader;
  - hardware FX with an OLED display, stems keys and 8 pad modes;
  - audio and IO, box contents, software list, price ($1,699, Guitar Center), firmware.
- **Top: 116 controls, all tagged `drw`.**
  - By type: 66 keys, 16 pads, 15 knobs, 3 encoders, 3 LED meters, 2 platters, 2 pitch faders, 2 channel faders, 2 FX paddles, 2 switches, 1 OLED display, 1 joystick, 1 crossfader.
  - 96 prints: legends, boxed sub-labels, the scale rings, panels, the fader plate and the seams.
  - Brand marks are zones only.
- **Front: 19 controls (`drw`):** 11 knobs, 6 slide switches, and the 3.5 mm and 6.35 mm headphone jacks. 17 prints.
- **Rear: 23 controls (`drw`):** 2 combo mic inputs, 8 RCA sockets, 4 XLR outputs, USB-B and USB-A, the phono ground, the line/phono and torque switches, the fan, the IEC inlet and the power button. 19 prints.
- **Ends:** left and right plates with their edge strips, screws and a brand-mark zone. They have no controls.
- **Body:**
  - top face 674 x 316.3 mm, with its top 85.2 mm above the desk;
  - 2 mm dark top plate;
  - feet 69 mm across and 26 mm high;
  - deck, mixer and fader-plate seams.
- **Materials and colours:** sampled from the Andertons top and real photos.
- **Internals:** function level only, plus the spare-parts list (motor MD998CYAH01/02, PCBs, 100 mm slide pot).
- **Templates:** 39 in `components.json`:
  - socket 9, knob 7, button 5, switch 5;
  - encoder 2, led_meter 2;
  - one each of pitch_fader, jog_wheel, performance_pad, paddle_lever, channel_fader, display, joystick, crossfader and terminal.
- **Variant:** the original RANE ONE (2020) is in `identity.variants`, with its differences from the maker's differences article.

## Not obtainable
- **Height drawing:** there is no side-elevation drawing of the top parts. Knob, key, fader-cap, puck and spindle heights are estimates checked on photos.
- **Missing views:** no full-size maker top-down or right-end render (the press kit lacks them). There is only one underside photo (800 px).
- **Undocumented items:**
  - No MIDI chart, teardown, service manual or FCC photos.
  - No 3D model of the unit.
  - No numeric motor torque.
- **Blocked retailers:** Sweetwater (page), B&H, Adorama and Juno.
- **Conflicts recorded side by side, not forced:**
  - weight 11.14 / 10.68 / 11.6 kg / 19.18 lb (10.68 kg is the original ONE's figure);
  - depth 345 mm overall against the 316.3 mm top face and Amazon's 317 mm;
  - height 124.3 mm against Digital DJ Tips' 658 x 386 x 82 mm;
  - power 50 W (maker) against the 150 W on the rear label;
  - bonedo's spec box, which lists the FOUR's size.

## Checks
- **Drawing scale (width 674 mm) against published sizes:**

| Check | Drawing | Published | Difference |
|---|---|---|---|
| Top-face depth | 316.3 mm | 317.0 mm (Amazon) | 0.2 % |
| Pitch scale | 100.0 mm | 10 cm (bonedo), 100 mm (parts list) | none |
| Platter | 218.0 mm | 8.5 in | 1.0 % |
| Control disc | 182.88 mm | 7.2 in | none |
| IEC inlet screw pitch | 40.06 mm | 40 mm standard | 0.15 % |

- **Layout overlays:** the layout was drawn back over the clean page 6 (`verification/overlay-drawing-p6.jpg`) and over the Andertons top (`verification/overlay-andertons-top.jpg`). Both line up.
- **Solved cameras** (`verification/cameras.json`, solvePnP with the focal length searched):

| Camera | Points | Mean error |
|---|---|---|
| Maker top render (`rane-top-b8734c.webp`) | 47 | 0.55 px |
| Maker low 3/4 press photo | 16 | 2.25 px |
| Real-unit review photo (bonedo) | 30 | 2.0 px |

  - The maker 3/4 photo has its principal point off centre. `tools/cam_shift.py` pads the image so the principal point is centred.
  - On the maker top, the 45 lit keys and pads match the layout to within about 1.6 px (0.7 mm) with a plain scale.

## 3D model (model/)
- **Build:** `model/index.html`, built by the shared engine with `model/extra.js`. No downloaded model is used and no logos are drawn.
- **Renders** (`model/renders/`):
  - top, front, rear, left, right;
  - hero (dpr 2);
  - close-ups of the platter, the pads and the mixer;
  - the three camera views.
  - No console errors.
- **Comparisons** (`model/comparisons/`, private): side by side and 50/50 overlays for top-maker, angle-maker and angle-real.
- **Fixes after comparing:**
  - The control disc rendered grey; it is now black with visible grooves.
  - The strobe dots are now brighter, and a chrome ring sits inside the band.
  - The end plates got their dark front and rear edges.
  - The fan grille now shows.
  - Grey hatching on the top came from the engine's top plate z-fighting with the printed top. `extra.js` now lowers the plate's top by 0.25 mm.

`extra.js` draws:
- a detailed platter: chrome lip, conical band with 4 rows of 90 strobe dots, slipmat, grooved disc with cue stripe, puck and spindle;
- knob dot scales with a 240° sweep and no 12 o'clock dot;
- the pressed end ribs;
- the diagonal slot;
- the fan grille.

It also self-registers, because build.mjs sets `window.__EXTEND__` after main.js has already read it (ES imports are hoisted).

## Still different
- **Fader cap positions** follow each photo's moment (not geometry).
- **Printed legends** use our font and are a little lighter.
- **Disc:** the logos are blank brand marks, and the groove bands are uniform.
- **Estimated shapes:** the puck shape and the dot counts.
- **Fan:** the real one is a square fan guard; ours is a round grille with 4 screws.
- **Rear face** renders grey under the engine's front key light (white in the photos).
- **Heights** of caps, knobs, the puck and the spindle (124.3 mm published total) are estimates within about 1 to 2 mm.
- **Feet positions** are from photos (about 4 mm).

## Engine should gain
- `--extend` registration before main.js runs (hoisting bug).
- Knob scale sweep and skip angles.
- A motorised-platter part: lip, conical dotted band, slipmat, disc grooves, cue stripe, puck.
- Rotated prints.
- A `fan_grille` socket style.
- End-plate rib groups that do not run the full depth.
- A top plate drawn below the print plane (z-fight).
