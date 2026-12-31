# RANE ONE (original, black) dossier: what we got and what we could not (2026-12-18)

Variant of the finished `rane-one-mkii`. Its dossier, build script and `model/extra.js` were the starting point; every control was then re-measured on the ONE's own sources and everything that differs was changed.

Verdict: every visible control on the top, front and rear is placed from the ONE's own vector drawings (user guide v1.5, pages 5, 8 and 9), to about 0.3 mm. The 3D model is built only from the dossier. With solved cameras it lines up part for part with:
- the maker's top render (45 key centres, 0.84 px RMS = 0.43 mm);
- the maker's 3/4 render (1.35 px mean over 30 points);
- a review photo of a real unit (1.65 px mean over 65 points).

## Got
- **Manual:** user guide v1.5 (56 pages), the only published version. To-scale vector drawings of the top (p5), front (p8) and rear (p9); spec tables on p53-54.
- **Files:** 228 saved files and 26 more links, all in `dossier.json` `reference_files` / `reference_links`. They include:
  - Serato renders 1800 x 1200: top, 3/4, front, rear, both ends;
  - rane.com and press renders, retailer photos, one underside photo (Thomann);
  - about 70 real-unit review photos (bonedo, DJ TechTools, Digital DJ Tips, DJ Hookup, Home DJ Studio);
  - the Instrumental Parts spare-parts list for the ONE; web pages.
- **Published specs:**
  - size 674 x 345 x 124.3 mm; weight 10.68 kg / 23.55 lb (manual p54);
  - 7-inch motorised platter with a 7.2 in control disc, LOW/HIGH torque switch;
  - MAG FOUR crossfader, standard channel faders, software FX only;
  - audio and IO (manual p53-54), box contents, software (Serato DJ Pro, VirtualDJ, djay), launch price $1299 / £1299 / €1345 (Digital DJ Tips).
- **Top: 101 controls, all tagged `drw`.**
  - By type: 49 keys, 16 pads, 15 knobs, 3 encoders, 5 LED meters (2 search-strip rows, 2 channel, 1 main pair), 2 touch strips, 2 platters, 2 pitch faders, 2 channel faders, 2 FX paddles, 2 source switches, 1 crossfader.
  - 115 prints: number and OFF/+6 legends, panels, frames, the fader plate and screws, recesses, seams. 3 brand-mark zones (never drawn).
- **Front: 18 controls (`drw`):** 10 knobs, 6 slide switches, 3.5 mm and 6.35 mm headphone jacks. No sampler knob (MKII only). 19 prints.
- **Rear: 23 controls (`drw`):** 2 combo mic inputs, 8 RCA sockets, 4 XLR outputs, 2 USB-B, phono ground, line/phono and torque switches, fan, IEC inlet, power button. 25 prints.
- **Ends:** three pressed grooves each side of the logo plate and four screws, measured on the Serato left render (`left_panel.ribs`). No controls.
- **Body:** top face 674 x 316.25 mm, 84.5 mm above the desk (face 58.5 mm from p8/p9 + 26 mm feet); 1.6 mm top plate; feet 69 mm across at x 49 / 625, y 42 / 277 (renders).
- **Internals:** from the ONE parts list: PCBs, motor PCB, 150 W open-frame supply, 40 mm fan, search-strip sensor, acrylic disc, slipmat, rubber foot.
- **Templates:** 36 in `components.json`: socket 9, button 5, knob 5, switch 5, led_meter 3, and one each of encoder, touch_strip, pitch_fader, jog_wheel, performance_pad, paddle_lever, channel_fader, crossfader, terminal.
- **Variant note:** `identity.variants` lists the ONE MKII and ten differences, from the differences article and the two drawings.

## Not obtainable
- **Heights:** there is no side-elevation drawing, and the ONE drawings show no feet. Foot height (26 mm), part heights, platter cone heights and the puck shape keep the parent's values (`est`, "parent rane-one-mkii, not confirmed"). Only the 124.3 mm total is published.
- **Undocumented items:** no MIDI chart, teardown or service manual (a Scribd copy is a link only); no 3D model; only one small underside photo.
- **Blocked retailers:** zZounds, Sweetwater, Reverb, Walmart, eBay and others (none saved, none bypassed).
- **Conflicts recorded side by side, not forced:**
  - weight 10.68 kg (maker) / "fast 11 kg" (bonedo) / "34.6 lbs / 10kg" (Digital DJ Tips) / 10 kg (Mixdown);
  - width 674 mm against Thomann's 647 mm (typo);
  - power 50 W (spec) against "150W" on the rear label (the parts list has a 150 W supply);
  - release year 2021 (launch January 2021) against the task's 2020 (manual PDF July 2020).

## Checks
- **Drawing scale (width 674 mm) against other figures:**

| Check | Drawing | Other figure | Difference |
|---|---|---|---|
| Top-face depth | 316.25 mm | 316.3 mm (parent drawing) | 0.02 % |
| Pitch scale | 100.0 mm | 100 mm fader | none |
| Control disc | 181.99 mm | 7.2 in = 182.88 mm | 0.5 % |
| IEC screw pitch | 40.06 mm | 40 mm standard | 0.15 % |
| Right deck shift | 404.79 mm | 404.8 mm (parent) | none |
| Circle roundness | 218.69 x 218.61 mm | | 0.04 % |

- **Layout overlays** (`verification/`): drawn over the clean p5 drawing, the Serato top render and the bonedo real top photo. All three line up by eye.
- **Solved cameras** (`verification/cameras.json`):

| Camera | Points | Error |
|---|---|---|
| Serato top render (scale + offset fit) | 45 keys | 0.65 px mean, 0.84 px RMS (0.43 mm); x and y scales agree within 0.05 % |
| Serato 3/4 render (solvePnP) | 30 | 1.35 px mean |
| bonedo real-unit photo (solvePnP) | 65 | 1.65 px mean |

## 3D model (model/)
- **Build:** `model/index.html`, built by the shared engine with `model/extra.js`. No downloaded model is used and no logos are drawn.
- **Renders** (`model/renders/`): top, front, rear, left, right, hero (dpr 2), and close-ups of the platter, pads and mixer. No console errors.
- **Comparisons** (`model/comparisons/`, private): side by side and 50/50 overlays for top-maker, angle-maker and top-real.
- **Fixes after comparing:**
  - The platter band was re-measured on the top render: chrome ring r 95.2-96.8, dot rows r 98.2 / 100.7 / 103.3 / 106.2, about 90 dots each (FFT), lip r 107.3-109.
  - The cue mark is now the 6 mm rounded bar (r 61.8-89.9) and the disc is darker.
  - The channel faders sit fully up, as in the maker render.
  - The end grooves are moved to their measured places, and the fan guard is now black.

`extra.js` (from the parent) draws the detailed platter, the 240° knob dot scales, the end grooves (now read from `left_panel.ribs`), the diagonal slot and the fan guard. It also lowers the engine's top plate by 0.25 mm (z-fight).

## Still different
- **Key colours:** keys are lit as in the maker renders; real unpowered units show light-grey keys.
- **Top colour** sits between the near-black renders and the charcoal flash photos.
- **Fader positions** differ per photo.
- **Disc logos** are blank brand marks, and the groove bands are uniform.
- **Estimated parts:** heights and the puck shape are within about 1 to 2 mm (estimated). The fan guard is simplified.
- **Small legends:** the USB symbols by the source switches are dots. The FX labels follow the drawing, not the Serato render.

## Engine should gain
- A motorised-platter part: lip, top ring, conical dotted band, slipmat, grooved disc, rounded cue bar, puck.
- Knob scale sweep and skip angles.
- Rotated prints.
- A `fan_grille` socket style.
- End-plate rib groups (from a dossier field).
- A `usb` print icon.
- Fixes for the known bugs: `sublabel_tag`, horizontal meter axes, `body.front_fascia`.
