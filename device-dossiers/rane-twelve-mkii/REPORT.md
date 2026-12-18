# RANE TWELVE MKII dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control on the top is placed from the maker's own vector drawing (user guide v1.1, page 6), to about 0.3 mm. The connectors in the bottom recess come from page 8, to about 2 mm. The vertical faces carry no controls. The 3D model is built only from the dossier. With solved cameras it lines up part for part with:
- the maker's top render (1.51 px mean over 18 points);
- a maker 3/4 render (2.11 px over 15 points);
- a photo of a real unit (1.23 px over 17 points).

## Got
- **Manuals:**
  - User guide v1.1 (36 pages, all vector). Page 6 is the top drawing (8,416 paths), page 8 the bottom recess and page 34 the specs.
  - Serato quickstart.
  - The original TWELVE's guide v1.2, for reference only.
- **Files:** 182 saved files and 58 more links, all in `dossier.json` `reference_files` / `reference_links`. They include:
  - maker renders: top at 2239 x 2501 (zZounds copy), front and right elevations, Guitar Center 00-06, Serato and rane.com sets;
  - press close-ups;
  - real-unit photos from Thomann, bonedo, DJ TechTools and Long & McQuade, including two underside photos (547-1100 px);
  - 20 spare-part photos;
  - 40 pages of text.
- **Published specs (manual p.34, maker page):**
  - size 368 x 413 x 90 mm and 9.3 kg;
  - quartz direct drive, torque High 5.0 / 3.4 and Low 3.2 / 1.4 kgf·cm, start under 0.4 s, electronic brake;
  - aluminium die-cast platter, 332 mm and 2.2 kg;
  - 33/45 rpm, pitch ±8/16/50 %, 3,600 ticks per turn;
  - USB-B, stereo RCA timecode out and IEC power at 100-240 V, 60 W;
  - box contents, software, price ($899 list, Guitar Center; £729.99 at launch).
- **Top: 23 controls, all with positions tagged `drw`.**
  - By type: 14 keys, 3 LED indicators (pitch zero and two takeover arrows), 1 touch strip, 1 OLED display, 1 horizontal pitch fader, 1 encoder, 1 motor dial with strobe light, 1 platter.
  - Sizes are `drw`. Heights are `photo` (keys, fader cap, dial, platter stack, spindle) or `est`.
  - 23 prints:
    - legends, the pitch scale ticks and signs;
    - the two group plates;
    - the two white position markers (one rotated −40°);
    - the platter gap and chamfer rings;
    - the two raised bezels and the strip and fader floors;
    - the 10 top-plate screws (`photo`);
    - 5 brand-mark zones (blank).
- **Underside recess, `body.underside`:** 6 items from p.8, with x mirrored from the bottom view:
  - IEC inlet and rocker power switch at x 254.6;
  - torque slide switch at x 187.1;
  - USB-B at x 161.7;
  - RCA R at x 127.6 and RCA L at x 113.6.
  - The recess outline is 82.3-285.8 x 23.3-113.0 mm.
  - The faces carry no sockets: there is no MIDI DIN and no ground post.
- **Faces:**
  - Front and rear: plain black, with a large logo plate (brand mark).
  - Left and right: logo plate plus three pressed grooves in front of and behind it, at z 71.1, 52.5 and 34.0 mm, from y 18.6 to 134.7 mm and the same at the front.
- **Body:**
  - top face 368 x 410.1 mm, with its top 87.5 mm above the desk;
  - 1.5 mm top plate;
  - four feet, 59.7 mm across (`drw`) and 20 mm high: a glossy upper part, a chrome line and a knurled ring. The rear pair are `drw`; the front pair are estimates (about 4 mm).
- **Platter (from the drawing):**
  - 333.1 mm outer;
  - chrome lip at r 163.1-166.55 mm;
  - conical strobe band from r 163.1 to 150.3 mm, rising 1.6 to 9.6 mm;
  - four dot rows: r 161.25 / 158.0 / 155.0 / 152.0 mm, dots 2.44 / 3.73 / 2.47 / 2.46 mm, 186 / 180 / 174 / 168 per turn;
  - control disc 299.2 mm, grooves from r 61 to 143.5 mm at a 2.82 mm pitch;
  - cue stripe 6.66 mm wide, from r 67.6 to 149.1 mm;
  - puck 37.8 mm, 10 mm tall;
  - spindle 7.2 mm, with its tip 33.5 mm above the top face.
- **Materials and colours:** sampled from the zZounds top render.
- **Internals:** function level only, plus the spare-parts list:
  - motor MD996EYAH01;
  - PCB TWPC19C02501;
  - 28 V PSU SPSEP10652800;
  - FSR strip OTMAS130-B10K;
  - light cap, neon lens, spindle, quick release, acrylic disc.
- **Templates:** 12 in `components.json`:
  - button 4;
  - led_meter 2;
  - one each of touch_strip, display, pitch_fader, encoder, jog_wheel and knob.
- **Variant:** the original TWELVE is in `identity.variants`. Differences, from DJ TechTools and We Are Crossfader:
  - no OLED, Hold-for-DVS key, Scroll/Load, Back or Instant Doubles;
  - no RCA timecode output;
  - a hard start/stop key instead of a plunger;
  - no 12 and 2 o'clock position marks;
  - early units have the IEC and USB on the rear face.
  - The original's page gives the same 368 x 413 x 90 mm (3.5 in).

## Not obtainable
- **Height drawing:** there is none. Heights come from the maker elevations and from two solved cameras.
- **Underside:** only 547-1100 px photos exist. The recess depth (about 40 mm) and the connector heights are estimates, so the recess is drawn as an outline only.
- **Undocumented items:**
  - No MIDI chart, teardown or FCC photos.
  - No 3D model of the unit.
- **Service manual:** a confidential maker service manual exists on a third-party site. By decision it was not saved or read.
- **Conflicts recorded side by side, not forced:**
  - height 90 mm (maker metric) / 5.3 in = 134.6 mm (maker imperial, same line; the original's page says 3.5 in) / 113 mm (download-run estimate from elevation bounding boxes) / about 121 mm overall to the spindle tip (two solved cameras);
  - depth 413 mm published against 410.1 mm drawn and 410.8 mm on the maker render;
  - platter weight "2.2 g" (typo for kg);
  - torque written "kgf/cm";
  - "36000 ticks" (We Are Crossfader) against 3,600;
  - 22.7 lb on Amazon (boxed) against 9.3 kg.

## Checks
- **Drawing scale (width 368 mm, 2.34335 mm/pt) against published and photo sizes:**

| Check | Drawing | Published / photo | Difference |
|---|---|---|---|
| Top-face depth | 410.1 mm | 413 mm (maker); 410.8 mm (maker top render) | 0.7 %; 0.2 % |
| Platter | 333.1 mm | 13.1 in / 332 mm | 0.3 % |
| Control disc | 299.2 mm | 12 in (30.5 cm) nominal; LP 301.6 mm | n/a |
| Platter centre x | 184.02 mm | 368 / 2 | 0.02 mm |
| Main strobe row | 180 dots | 33 1/3 rpm at 50 Hz | exact |
| Feet (p.8 scaled on its own) | 39.3 mm in from the sides | elevations | agrees |

- **Overlays** (`verification/`): the layout is drawn over:
  - the cleaned page-6 drawing;
  - the zZounds top (6.068 px/mm);
  - the press top (3.633 px/mm, bbox measured without its shadow);
  - the Guitar Center top.

  On all four the outlines sit on the keys, the strip, the fader slot and cap, the platter edge, the dial and START/STOP.
- **Cameras** (`work/cam-*.json`, `../tools/solve_camera.py`; per-point residuals from `tools/cam_resid.py`):

| Camera | Points | Mean error |
|---|---|---|
| Maker top render (zZounds copy, 2239 x 2501) | 18 | 1.51 px |
| Maker 3/4 render (Guitar Center 01, 2000 x 2000) | 15 | 2.11 px |
| Real unit (Thomann photo 15326432, 752 x 600) | 17 | 1.23 px |

  - Lit frames (START/STOP, 33 RPM) are taken at their bbox centre, because glow pulls the centroid down.
  - Both angled cameras put the spindle tip 33-34 mm above the top face. The perspective front elevation had suggested 25.5 mm. Puck and spindle were corrected, and they now overlay exactly.

## 3D model (model/)
- **Build:** `model/index.html`, built by the shared engine with `--extend model/extra.js`. Title: "In the style of a motorised 12-inch turntable controller". No downloaded model is used and no logos or model names are drawn.
- **Renders** (`model/renders/`):
  - top, front, rear, left, right;
  - hero (dpr 2);
  - close-ups: platter, keys (strip block), mixer (pitch fader, range and browse column) and transport;
  - the three camera views.
  - No console errors.
- **Comparisons** (`model/comparisons/`, private): side by side and 50/50 overlays for cam-top, cam-angle and cam-real.
- **Fixes after comparing:**
  - The disc rendered grey; it is now near-black.
  - The strobe dots were tilted into the cone; they now lie on it.
  - The OLED housing was grey; it is now a black gloss block.
  - Groove highlights were added so the end grooves read.
  - The puck went from 4.5 to 10 mm and the spindle tip from 25.5 to 33.5 mm, from the solved cameras.
  - The Scroll/Load knob was lowered to 12 mm.

`extra.js` draws:
- the 12-inch platter (adapted from `rane-one-mkii`): lip, conical band with 4 dot rows of different counts, inner deck, slipmat, grooved disc with a round-ended cue stripe, puck with its side button, spindle;
- the motor dial: a chrome strobe-light housing with a lamp window facing the platter, a knurled knob and its printed top (OFF / ON / MOTOR, our own lettering);
- the chrome twin-lobe pitch cap;
- the raised black bezels round the strip and the fader;
- the strip's 8 coloured LED bars and 14 divider pills;
- the outline takeover arrows;
- 10 dark cross-head screws;
- knurled feet;
- the underside recess outline;
- the z-fight fix for the top plate.

It self-registers `window.__EXTEND__`, as in rane-one-mkii.

## Still different
- **Logos and names:** the disc and plate logos and the model name are blank brand marks.
- **OLED:** shows generic bars, not "120.00 BPM".
- **Lighting:** the platter has no lit colour reflections and no red strobe glow. Key colours follow the maker render; real unpowered keys look white.
- **Plate tone:** uniform mid-dark grey. The maker render has a light-to-dark gradient, and the real unit is darker.
- **Dial:** the chrome on the housing reads grey under the viewer light.
- **Fader cap:** a simplified lobe-and-fin shape.
- **Top-plate edge:** the notch at the corners is not modelled.
- **Underside:** the connectors are data only, not modelled. The recess is an outline.
- **Estimates:** heights within about 1-1.5 mm; front feet within about 4 mm.

## Engine should gain
- A motorised 12-inch platter part: lip, conical band, dot rows with different counts per row, deck step, slipmat, disc grooves, cue stripe, quick-release puck, spindle.
- A horizontal pitch fader with a raised bezel, a one-sided tick scale and a chrome twin-lobe cap.
- A strobe-light dial: chrome housing with a directional window and a knurled knob with a printed top.
- An FSR touch strip with custom LED bars and divider pills (the engine has single-colour LEDs every third step).
- `bottom_panel` support: a recess with connectors facing a wall. `components.json` cannot list the underside sockets, because `build_components.py` reads only five faces.
- `raised_frame` and `screws` print kinds (dark cross-head screws), outline-triangle LEDs, and an LED-indicator type (otherwise named "Level meter" in `components.json`).
- Face grooves as geometry, and knurled feet.
