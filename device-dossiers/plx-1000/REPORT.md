# Pioneer DJ PLX-1000 dossier: what we got and what we could not (2026-12-18)

Verdict: the second turntable is in, and the first with a full vector drawing set. The top is measured on the manual's vector top drawing (p9), and the heights on its vector rear elevation (p10) and left-end elevation (p11). Both maker top renders and the maker rear render agree with them within 0.1 %. The 3D model is built only from the dossier. It lines up with the maker top render, the maker 3/4 render and a real used-unit photo. The platter, tone arm, insulators, shell and rear bay are drawn by `model/extra.js` (adapted from `sl-1200mk7`), from parameters stored in the dossier.

## Got
- Manuals: owner's manual rev DRC1694-F (parts names p7-p10, specifications p18, vector top / rear / end drawings p9-p11), the earlier rev DRB1694-D and the Full Compass brochure. 97 saved files are listed in `reference_files` and 15 more links in `reference_links`.
- Pages: maker product, spec and FAQ pages (live and Wayback), the 2014 launch news, 4 reviews (Resident Advisor, Digital DJ Tips, DJ TechTools, Stereophile), retailers (Guitar Center, zZounds, Long & McQuade, Coolblue, Equipboard) and 7 Reverb listings.
- Photos: maker renders (top 3882 x 3023, launch top, 3/4, rear 3098 x 970, close-ups) and 23 used-unit photos (black and gold), including the rear I/O. One teardown frame (DJ TechTools forum).
- Specs (maker): 453 x 159 x 353 mm, 14.6 kg, 9 W, 3-phase brushless DC direct drive, 332 mm aluminium die-cast platter, 33/45 rpm, pitch +-8 / +-16 / +-50 %, 4.5 kg-cm starting torque, 0.3 s start, wow and flutter 0.1 % WRMS. Tone arm: universal S-shape, gimbal, static balance, 230 mm effective length, 15 mm overhang, 6 mm height adjustment, 0-4 g stylus pressure, cartridge weight ranges.
- Top panel: 30 controls. Position: 29 `drw` (p9), 1 `photo` (strobe-light lens). Heights: 12 `drw` (p10 / p11), 9 `est`, the rest flat.
  - Platter: rim profile, 4 strobe rows (168 / 174 / 180 / 186 dots), slipmat with its grey ring, rubber sheet, 2 holes, spindle.
  - Tone arm: one `tonearm` parameter block (pivot, rest stylus, offset, axis height 32.6 mm, tube path, rear stub, counterweight, yoke, head shell), listed with its balance weight, stylus pressure ring, head shell, locking nut, HEIGHT ADJUST ring and lock, anti-skating dial, lifter lever, arm lifter, arm rest and arm clamper.
  - Deck: EP adaptor, head shell stand, POWER knob, strobe light, START/STOP, 33, 45, stylus illuminator and its switch.
  - Pitch section: TEMPO fader with escutcheon, RESET, RESET LED, TEMPO RANGE key and its 3 windows (+-50 / +-16 / +-8).
- Prints: 50 items (strobe legend, tempo scale, TEMPO, RESET, TEMPO RANGE, HEIGHT ADJUST scale, anti-skating index, bezels, arm well). 4 `brand_mark` zones (plate logo, model line, slipmat logo, head shell logo) are never drawn.
- Rear panel: 5 parts measured on the rear elevation (`drw`): PHONO OUT R and L (RCA), SIGNAL GND, the security slot and the AC IN inlet. The bay, I/O plate and AC plate are measured the same way. Front, left and right faces are plain.
- Body (`drw`): 89.67 mm to the top face; top plate band, bright top chamfer, lower body, base slab and bottom plate; a sloped motor cover underneath (end and rear elevations); 4 insulators, 65 mm, 26.05 mm high, centres 35.5 mm from the ends and 35.1 mm from front and rear.
- Variants: the gold Limited Edition (PLX-1000-N) and the regional power versions are recorded in `identity.variants`.
- Templates: 32 entries in `components.json`, 24 types: the same type set as `sl-1200mk7`. The differences are in the parameters (lit ring on START/STOP, TEMPO RANGE windows, security slot as a `socket`).

## Not obtainable
- **No underside view and no right-end view.** The bottom is built from the rear and left-end elevations; the right end is the mirror of the left.
- No service manual (RRV4511 exists; third-party copies and the official CD are links only). One teardown frame, no exploded view. No FCC photos (no radio).
- No real straight-down photo of a black unit; all real photos are oblique.
- Sites that refused (DJBooth, Juno Daily, Sweetwater, B&H, Adorama, Juno, American Musical, Sound House, Soundpro, GrabCAD, CGTrader, Thingiverse, TurboSquid) saved nothing.
- Estimates: rear bay depth (14 mm), heights of the keys, TEMPO cap (10 mm), RESET, HEIGHT ADJUST lock and lifter details; slipmat thickness (2.5 mm). The dust cover is not measured and not modelled. Gold colours come from photos only.

## Checks
- Top drawing p9: 453 mm wide gives 1.398990 mm/pt and 353 mm deep gives 1.398984 mm/pt (0.0004 % apart).
  - Platter lip circle 332.00 mm (published 332).
  - Pivot to spindle 215.01 mm (published 230 - 15 = 215). Stylus at rest 230.0 mm from the pivot (published 230).
  - Strobe dot ratios: +7.1 / +3.4 / 0 / -3.2 %, against the printed +7.2 / 3.3 / 0 / -3.3.
- Rear elevation p10: 1.0000 mm/pt, top face 89.67 mm, RCA 14.5 mm. End elevation p11: 1.64315 mm/pt, top face 89.75 mm, feet at 35.1 mm.
- Maker top render: 8.5563 px/mm from the width, depth 353.19 mm (+0.05 %). Launch top render: depth 352.76 mm (-0.07 %). Maker rear render: top plate edge 89.4 mm (drawing 89.67).
- The layout is drawn over the p9 drawing and both maker top renders (`verification/overlay_*.jpg`) and sits on the controls. A plain layout drawing is in `verification/layout_plain.jpg`.
- Published figures that disagree are recorded side by side:
  - weight 14.6 kg (manual) vs 13.1 kg (brochure);
  - height 159 mm (not explained; the deck is 89.7 mm, the gimbal 143.4 mm);
  - strobe row radii (drawing vs render, 1.5-2.3 mm);
  - power knob x (render perspective);
  - arm axis height 32.1 (p11) vs 33.2 (p10);
  - motor cover low point 9.7 (p11) vs 12.4 (p10).

## 3D model (model/)
- Built with `node engine/build.mjs dossier.json model/index.html --title "In the style of a direct-drive DJ turntable" --extend model/extra.js`. No console errors.
- Options: `?light=down` retracts the stylus light, `?arm=<deg>` swings the arm, `?mat=0` removes the slipmat (rubber sheet and holes show), `?shell=0` removes the head shell, `?ep=0` removes the EP adaptor, `?used=1` does all four and retracts the light, as in the used-unit photos.
- Look: black unit, powered on. The strobe light and START/STOP ring are blue, 33 and +-16 % are lit, the RESET LED is yellow-green, and the stylus light is raised and lit, as in the maker renders.
- Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), and close-ups of the platter, keys (POWER, START/STOP, 33/45), pitch section (the mixer-equivalent), tone arm and rear bay. The model is also rendered from each solved camera (`top-maker-camera`, `34-maker-camera`, `photo-real-camera`).
- Solved cameras and 50/50 overlays in `model/comparisons/`:
  - maker top render: orthographic, scale and offset fitted on 6 colour-masked features. 8.5998 px/mm, mean 4.92 px (0.57 mm), worst 1.1 mm.
  - maker 3/4 render: 13 points, 3.24 px, 0 points behind the camera.
  - used-unit Reverb photo (with `?used=1`): 11 points, 2.80 px, 0 behind. The platter holes were left out because they turn with the platter.

## Still different
- **No cartridge.** The head shell is empty. The maker renders show a cartridge, and we have no dimensions for one.
- **Strobe rows.** The maker CGI draws the dot rows 1.5-2.3 mm further out than the vector drawing; the model follows the drawing.
- **Arm base.** The maker render has more detail on the arm base (gimbal screws, the lifter linkage and the anti-skating mechanism). The model's versions are simplified.
- **Top plate sheen.** The maker render's brushed plate is a little lighter and has a stronger directional sheen.
- **Not drawn on purpose:** the plate logo, model line, slipmat logo and head shell logo (brand marks).
- The rear bay depth and the underside are estimates; knurling is a texture.

## What the engine should gain (extra.js now)
- The `sl-1200mk7` list still applies: a `tonearm` part from the parameter block, a real `turntable_platter` (rim lathe, strobe dots on the cone with counts and a lit sector, slipmat with a ring, rubber sheet and holes), insulator feet, a shell built from stacked outlines (with a rear-bay notch and a sloped bottom cover), and rear sockets placed at the bay depth.
- Also for this unit:
  - a POWER knob with a lens arc (`power_switch_knob` + `strobe_light.arc`);
  - round metal-cap buttons with a lit ring (START/STOP);
  - `led` windows with text (TEMPO RANGE);
  - a raised fader escutcheon frame;
  - planar UVs for decals on round caps;
  - query toggles (`mat`, `shell`, `ep`, `used`).
- Known bugs met again: the body is a `RoundedBoxGeometry` with no `parameters`, so extra.js hides it with a bounding-box test.
