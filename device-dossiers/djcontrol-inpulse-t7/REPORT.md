# DJControl Inpulse T7 dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control on the top, front and rear is placed, but none from a vector drawing, because the maker publishes none. The top is measured on the maker's straight top-down render (1800 x 1200), scaled to the published 652 mm width; that gives about 0.3 to 0.6 mm. The front and rear are measured on the maker's straight front and back renders, with sizes from the manual's raster connector drawing. The 3D model is built only from the dossier. With solved cameras it lines up part for part with:
- the maker's top render (0.72 px rms over 40 points, 0.30 mm);
- the maker's 3/4 render (5.2 px mean on a 1500 px image; the render has its legs folded);
- a retailer photo of a real unit with its legs out (2.6 px mean on an 800 px image).

## Got
- **Manuals:** the user manual (multilingual PDF, two editions) with a raster top overview (p14) and raster connector drawings (p44). Also the Serato DJ Lite and Serato DJ Pro quickstarts (raster top on p3), a Coolblue mirror of the manual (with the power-supply table), and VirtualDJ's mapping diagrams.
- **Files:** 106 saved files and 26 links, all in `dossier.json` `reference_files` / `reference_links`. They include:
  - maker/Serato renders: top-down flat (1800 x 1200), top-down angle, top-left 3/4, front, back, hero;
  - retailer and review photos (Thomann, Guitar Center including the white edition, Gear4music, DJ Tech Reviews, DJ TechTools, Magnetic, DJ LIFE and others);
  - saved page text for every number used.
- **Published specs:**
  - size 652 x 350 x 90 mm and 5 kg (Thomann), 25.7 x 13.8 x 3.5 in and 11 lb (Guitar Center), against 62.5 cm (Gear4music). All are recorded side by side;
  - 2 motorised metal platters, belt drive, 33 1/3 and 45 rpm, touch detection, a 7 in replica record and a 7 mm spindle;
  - 100 mm pitch faders, 8 pads per deck with 8 modes, Beatmatch Guide, 6 FX keys with a paddle each side;
  - audio (44.1 kHz / 24-bit; XLR and RCA master, two headphone jacks, rear mic), output levels from the manual;
  - power adapter A481-1852590D, 18.5 V 2.6 A 47.9 W (manual), against "18.5V - 2.5A" printed on the rear;
  - software (Serato DJ Lite/Pro, DJUCED, VirtualDJ), box contents, release (NAMM April 2023, shipping September 2023), prices.
- **Top: 95 controls.** Positions and sizes are tagged `photo`; heights are `est`, except the platters (`drw`, from the manual's raster rear drawing).
  - Each deck has 29: 17 keys, 8 pads, 2 encoders (browse with its red lit ring, autoloop), the pitch fader and the platter.
  - The mixer has 37: 15 knobs, 12 keys, 4 LED meters, 2 FX paddles, 2 channel faders, the crossfader and the curve switch.
  - Deck 2 is placed from its own detections where they exist. The parts that could not be detected are deck 1 moved by the measured 389.15 mm pitch (spread 0.3 mm over 8 pads).
  - 102 prints: legends, deck strips, Beatmatch Guide arrows, platter recess rings and ticks, octagon plates, mixer plates, VU scales and screws.
  - Brand marks are zones only (6 on the top, 1 on the front, 3 on the rear).
- **Platter record:** strobe band (202.6 mm base, 3 rows of 120/130/140 triangles), top ring, slipmat, the 7 in record with its groove band, label dot ring and cue line, and the spindle.
- **Front: 2 controls:** the 6.35 mm and 3.5 mm headphone jacks (render positions, size `photo`). 9 prints (base, mixer block, seams, jack recess, legend).
- **Rear: 9 controls:** security slot, XLR R/L, RCA R/L, mic jack, USB-B, power button and DC inlet. Positions come from the back render; sizes and the cross-check come from the manual's connector drawing (within 0.8 mm). 23 prints.
- **Ends:** end caps with 4 screws each. They have no controls.
- **Body:**
  - two tiers: a 27 mm top band of full width over a 32.8 mm base, 620 mm wide;
  - top face 652 x 317.06 mm, with its top 93.1 mm above the desk with the legs out;
  - 4 fold-out legs: their profile is traced from the front render and their positions come from photos;
  - deck, mixer and seam modules.
- **Materials and colours:** sampled from the maker top render and checked on real photos.
- **Internals:** function level only (belt motors, touch detection, the USB audio interface, the adapter).
- **Templates:** 35 in `components.json`:
  - button 11, socket 9, knob 4;
  - encoder 2, led_meter 2;
  - one each of pitch_fader, jog_wheel, performance_pad, paddle_lever, switch, channel_fader and crossfader.
- **Variants:** `identity.variants` has the Limited-Edition White ($749.99, Guitar Center; colours only) and the Premium Edition (DJ Tech Reviews; Thomann).
- **Step 0:** 5 zZounds images, fetched by a headless load after a 403, were deleted. Their entries are gone from `sources.json` (136 → 131) and logged in `raw/NOT-FOUND.md`.

## Not obtainable
- **Vector drawings:** none of any face. The manual p14 and the Serato p3 are rasters. The top is measured on a render, so positions carry the `photo` tag.
- **Heights:** there is no height drawing for keys, knobs or fader caps. They are estimates checked on the front and rear renders. Platter and spindle heights come from the raster rear drawing.
- **Missing views:** no straight end view or underside view from the maker. No published depth for the top face or base, and no leg geometry (the legs are traced from the front render, about 5 mm).
- **Undocumented items:**
  - fader and crossfader travel (slots measured, travel estimated);
  - the purpose of the raised octagon plates;
  - motor and belt details;
  - no teardown or FCC photos (the unit has no radio);
  - no 3D model of the unit (Sketchfab, GrabCAD, Thingiverse checked; CGTrader and TurboSquid gave 403).
- **Conflicts recorded side by side, not forced:**
  - height 90 mm "feet extended" (Thomann, DJ Tech Reviews, DJ Hookup) against 3.5 in "feet retracted" (Magnetic). We measured the top face at 93.1 mm with the legs out and spindle tips at about 121 mm, so 90 mm fits legs folded better;
  - depth 350 mm against the 317.06 mm top face (the published figure likely includes sockets and legs);
  - width 652 / 652.8 mm against 625 mm (Gear4music, likely a typo);
  - adapter 2.6 A (manual) against 2.5 A (rear print);
  - base width 620 mm (renders) against 627 mm (manual raster drawing).

## Checks
- **Measuring scale** (top render 2.4087 px/mm = 652 mm wide) against other figures:

| Check | Measured | Published / other source | Difference |
|---|---|---|---|
| Pitch fader printed scale | 99.2 mm | 100 mm (Thomann, DJ Hookup) | 0.8 % |
| Record smooth outer edge | r 89 mm | 7 in = 177.8 mm | under 1 mm |
| Strobe band base | 202.6 mm | 202.6 mm (manual rear drawing scaled by width) | none |
| Mixer module centre | 326.15 mm | 652 / 2 = 326 | 0.15 mm |
| Rear sockets (back render vs manual drawing) | XLR 274.3, mic 377.5, USB 415.4, DC 484.6 | 273.5, 377.3, 415.3, 485.2 | within 0.8 mm |
| Deck pitch | 389.15 mm (8 pads, spread 0.3 mm) | same on the Thomann top photo overlay | lines up |

- **Layout overlays:** the layout was drawn back over the measuring render (`verification/overlay-serato-top.jpg`) and over the Thomann top photo (`verification/overlay-thomann-top.jpg`). Both line up. The only offsets are tall knob tops near the edges, which lean by perspective.
- **Solved cameras** (`verification/cameras.json`):

| Camera | Points | Error |
|---|---|---|
| Maker top render (`serato_t7-gallery-top-down-flat-xl.jpg`), scale + offset only | 40 | 0.72 px rms (0.30 mm), max 1.64 px |
| Maker 3/4 render (`serato_t7-gallery-top-left-angle-xl.jpg`), at 1500 px | 13 | 5.17 px mean, all points in front of the camera |
| Thomann photo of a real unit (`thomann_566514_18451962_800.jpg`), at 800 px | 14 | 2.56 px mean, all points in front of the camera |

  - The top fit uses 36 automatic key and pad detections plus the 4 corners. Its scale (2.413 px/mm) agrees with the measuring scale (2.4087) to 0.2 %.
  - The maker 3/4 render shows the legs folded and our model has them out. Points are only on the top face, so the base and legs differ there by design.

## 3D model (model/)
- **Build:** `model/index.html`, built by the shared engine with `model/extra.js`. No downloaded model is used and no logos are drawn. Page title: "In the style of a 2-channel DJ controller with motorised platters".
- **Renders** (`model/renders/`):
  - top, front, rear, left, right;
  - hero (dpr 2);
  - close-ups of the platter, the pads and the mixer;
  - the five camera views (`cmp-*.jpg`).
  - No console errors.
- **Comparisons** (`model/comparisons/`, private): side by side and 50/50 overlays for top-maker, angle-maker, angle-real, front-maker and rear-maker.
- **Fixes after comparing:**
  - The plates and the record rendered too light: the viewer's room environment adds a grey specular floor to dark materials. They now use a low-specular physical material.
  - Plate, mixer, key, record, label and band colours were tuned against the maker top (14 sampled regions). Ten now match within about 10 %. The near-black deck strip and the record are within 20 to 50 % (only a few grey levels apart). The rear lip differs, because the render's highlight there is lighting.
  - The octagon plates were flat grey. They now have the dark groove, a lighter bevel and brushing.
  - The record got a light clear coat, so it greys at grazing angles as in the photos.
  - The single-block body became the band over the narrower base, and the fold-out legs were added.

`extra.js` draws:
- the two-tier body: band, narrower base, front and rear faces clipped to that T shape, end caps with screws, and 4 angled legs with ribs;
- the platters: conical band with 3 rows of strobe triangles, top ring, slipmat, a 7 in record with 40 groove rings, smooth edge, label with a dot ring and cue line, and a chrome spindle;
- knob dot scales (300° sweep, no 12 o'clock dot) and centre marks;
- the octagon plates, the lit rings on the browse encoders and the metal encoder caps;
- key corner triangles, lit bars on the FX keys, pad numbers and paddle ridges;
- horizontal brushing on the deck and mixer plates.

## Still different
- **Legends** use our font. Cue and play text is smaller than on the unit, because the engine caps cap text at 2.8 mm.
- **Lighting baked into the maker renders:** the gradient on the brushed deck plates and the light rear lip. Our plates are evenly dark.
- **Browse rings** are lit red as in the maker renders; real photos often show them dark.
- **Records:** logos and the slogan are blank brand marks, and the label is a flat grey.
- **Fader cap positions** follow the moment of the maker top render.
- **Rear sockets** stick out a little behind the rear edge in the top view. On the real unit they sit in a recess under the band (recess depth not known).
- **Legs:** ours are out, so the maker 3/4 render (legs folded) differs below the base. Leg shape is about 5 mm.
- **Heights** of keys, knobs and caps are estimates within about 1 to 2 mm.

## Engine should gain
- A two-tier body (full-width band over a narrower base) with face prints clipped to it, and fold-out angled legs.
- A motorised-platter part: conical band with rows of strobe triangles, top ring, slipmat, record grooves, label, cue line and spindle, with no puck.
- Knob scale sweep and skip angles.
- A light ring on encoders.
- Key corner marks, lit bars and pad corner numbers.
- A larger cap-text option.
- A low-specular material option for dark plates and records, because the room environment lifts blacks.
- A brushed-finish option.
- End-face screws drawn without face prints.
- Rear sockets set into a recess.
