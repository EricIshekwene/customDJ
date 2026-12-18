# RANE SYSTEM ONE dossier: what we got and what we could not (2026-12-18)

Verdict: every top and front control is placed from the maker's own vector drawings (user guide v5.4.0, p.11 top and p.17 front), to about 0.3 mm. The rear is placed from the maker's straight-on rear render, to about 1 mm, because the manual's rear drawing is a raster. The 3D model is built only from the dossier. With solved cameras it lines up part for part with:
- the maker's 9504 px top render (6.7 px over 22 points, about 0.55 mm);
- a maker 3/4 press master (11.7 px over 27 points, on an 8910 px image);
- a real-unit review photo (4.35 px over 22 points).

## Got
- **Manuals:** user guide v5.4.0 (74 pages) and v5.3.0. p.11 has the whole top in vectors (18,273 paths) and p.17 has the front in vectors. The p.18 rear drawing is a raster only (2183 x 404).
- **Files:** 375 saved files and 74 more links, all in `dossier.json` `reference_files` / `reference_links`. They include:
  - the press top render at 9504 x 5346;
  - the zZounds HIRES press masters: front, rear, both ends, three angles and two details, 7100 to 9570 px;
  - real-unit photos: the Thomann rear (7111 px), the Thomann underside (800 px), the bonedo set with the rating label, and support FAQ photos;
  - 15 reviews, retailer pages, and Serato, Engine DJ, djay and VirtualDJ pages.
- **Published specs:**
  - size 736.6 x 403.0 x 144.7 mm (29.00 x 15.87 x 5.70 in);
  - weight 13.33 kg / 29.4 lb;
  - 150 W, IEC inlet;
  - 7 in / 178 mm portrait touchscreen;
  - 8 pad OLEDs at 128 x 32;
  - 8-core ARM, 4 GB RAM, Wi-Fi 5, Bluetooth 5.4;
  - 24 bit / 44.1 kHz;
  - 7.2 in aluminium motorised platters;
  - an internal SATA bay;
  - USB, SD, mic and output lists;
  - software list and prices ($2,499 / €2,499 / £2,199).
- **Top: 125 controls.** Position and size are all `drw`. Heights are 21 `drw` (from the front drawing) and 104 `est`.
  - By type: 73 keys, 16 pads, 15 knobs, 5 encoders, 3 displays (the touchscreen and 2 pad-OLED strips), 3 LED meters, 2 platters, 2 pitch faders, 2 channel faders, 2 FX paddles, 1 joystick, 1 crossfader.
  - 172 prints: legends, boxed sublabels, scales, frames, the mixer plate and the seams. Brand marks are zones only.
- **Front: 24 controls (`drw`):** 14 knobs, 8 switches, and the 6.35 mm and 3.5 mm headphone jacks. 97 prints, including group brackets, scales and the tension tray.
- **Rear: 20 controls (`photo`):** 18 sockets (2 combo mic, aux, main and booth RCA and TRS, 2 XLR, 4 USB, SD, IEC, fan), the power button and the stereo/mono switch. 43 prints.
- **Ends:** pressed grooves, screws, the bumper and a brand-mark zone. They have no controls.
- **Body:**
  - top face 736.6 x 375.5 mm, 93.3 mm above the desk;
  - 2.5 mm top plate;
  - chassis bottom 24.9 mm above the desk;
  - 4 round feet, 70 mm across;
  - a mixer-plate lip with 45° corners over the front tension tray;
  - U-hook corner bumpers.
- **Internals:** function level only.
- **Templates:** 47 in `components.json`.
- **Look:** lit.

## Not obtainable
- **FCC photos:** fccid.io, fcc.report and apps.fcc.gov all blocked the FCC ID Y4O-RMZ2, read from the label. There is no teardown, service manual, spare-parts category or 3D model; the one Sketchfab model is recorded only.
- **Views and drawings:**
  - the underside only at 800 px;
  - no side-elevation drawing;
  - no vector rear;
  - no press-kit Drive folder.
- **Estimates:**
  - key, pad and fader-cap heights;
  - the paddle size and the well depth;
  - the strobe dot counts and the puck shape;
  - feet y positions (about 4 mm);
  - lit colours.
- **Conflicts recorded side by side:**
  - height 144.7 mm (maker) vs 128.0 mm (Reverb dealer sheet) vs 128.9 mm to the spindle tip on the maker's own front drawing;
  - weight 13.33 / 13.4 / 13.6 kg;
  - year 2025 (devices.json) vs the press release of January 8, 2026.

## Checks
| Check | Drawing | Published / reference | Difference |
|---|---|---|---|
| Overall depth (scaled to width 736.6) | 402.96 mm | 403.0 mm | 0.01 % |
| Screen diagonal | 178.8 mm | 7 in / 178 mm | +0.45 % |
| Control disc | 182.1 mm | 7.2 in (182.9 mm) | -0.4 % |
| Platter | 218.02 mm | ONE MKII drawing 218.0 mm | none |
| Pitch scale | 99.8 mm | 100 mm fader | 0.2 % |
| Centre column | 187.35 mm (top) | 187.0 mm (front drawing) | 0.2 % |
| Rear connectors | top-view jack tips | rear render | within 1 mm |

- **Layout overlays:**
  - drawn over the clean p.11 page (`verification/overlay-p11-drawing.jpg`);
  - drawn over the 9504 px press top (`verification/overlay-press-top-9504.jpg`);
  - plain drawing in `verification/layout-plain.jpg`.
  - Both overlays line up. Right deck = left deck + 459.80 mm on every key.
- **Cameras:** `verification/cameras.json`.

## 3D model (model/)
- **Build:** `model/index.html`, from the shared engine plus `model/extra.js`. No downloaded model and no logos.
- **Renders** (`model/renders/`):
  - top, front, rear, left, right;
  - hero (dpr 2);
  - close-ups of the platter, pads and mixer;
  - the three camera views.
  - No console errors.
- **Comparisons** (`model/comparisons/`, private): side by side and 50/50 overlays for maker top, maker 3/4 and the real photo, plus front and rear side by sides.
- **Fixes after comparing:**
  - the strobe-band tilt sign;
  - the double front labels;
  - the key-label gap;
  - the FX toggles, now black blocks with an aluminium top;
  - the mixer-plate lip and tray;
  - the corner bumpers.

`extra.js` draws:
- the platters: lip, dotted conical band, slipmat, grooved disc, cue stripe, puck and spindle;
- dot-scale sweeps;
- end grooves;
- the diagonal slot;
- the fan grille;
- the mixer-plate lip and tray;
- the U bumpers;
- dark screw heads;
- black glass and our own portrait screen image;
- a rear fill light;
- the solid FX paddles.

It also lowers the top plate by 0.25 mm (z-fight).

## Still different
- **Lighting:** our dark surfaces render about 20 levels brighter than the press render, and the real unit's keys are mostly unlit.
- **Front face:** the engine's diagonal shading shows on it.
- **Disc:** the disc tone, and blank disc logos.
- **Brand marks:** the raised end logo plate and the other brand marks are left out on purpose.
- **Front knobs:** no dot rings.
- **Fan:** our grille is round.
- **Front feet:** they look taller in ortho views than in the perspective press front.

## Engine should gain
- A motorised-platter part.
- Dot-scale sweep and start angle.
- End-plate groove groups.
- Rotated prints.
- A fan-grille socket.
- A front lip or hood from a top-view outline.
- A bumper profile.
- Screw heads with a size.
- Portrait screen texture and black glass.
- A rear fill light.
- A solid-block paddle.
- Multi-line `printed_box` text.
- A Bluetooth icon.
- `compare.py`: downscaling references to 1600 px.
