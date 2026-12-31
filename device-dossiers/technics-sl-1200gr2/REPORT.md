# Technics SL-1200GR2 (SL-1210GR2) dossier: what we got and what we could not (2026-12-18)

Verdict: the second turntable is in, built as a variant of `sl-1200mk7`. It started from the parent's build script and extra.js, but almost every value was measured again on this unit's own images. The GR2 has a different platter and mat, a silver arm with a different gimbal, a different body, blue lighting, a stylus light with its own switch, no head shell stand, and hinged dust-cover fittings. There is no straight-on top drawing. The top is measured on the silver maker top render, which turned out to be a perspective render (camera solved, about 1000 mm above the plate), so raised parts are corrected for perspective. Heights and body come from the manual's vector rear elevation (p11). The model lines up with the maker top render, a maker 3/4 render and a real review photo.

## Got
- Manuals: North American owner's manual TQBM0909 (parts p10, rear elevation p11, dust cover p17, torque/brake p20, LEDs p22, specifications p27), the EB, EG, PP, Q, JP and KR regional manuals, the earlier GR manual, the JP catalog and the LOT6/26 eco sheet. 216 saved files are listed in `reference_files` and 24 links in `reference_links` (after Step 0, see below).
- Pages: JP spec, features and top pages; Panasonic NA support, features/specs and help pages; reviews (Stereophile, Analog Planet, Hi-Fi News and its lab report, What Hi-Fi, TechRadar, Mixmag, DJ Mag, gearnews, Sound & Vision) and retailers (Long & McQuade, Richer Sounds, Sevenoaks).
- Specs (maker): 453 x 173 x 372 mm, about 11.5 kg, 11 W / 0.2 W, coreless brushless DC direct drive, 332 mm aluminium die-cast platter (about 2.5 kg with the rubber sheet), 33/45/78 rpm, pitch +-8 / +-16 %, 2.2 kg-cm torque, 0.7 s start, 0.025 % WRMS. Arm: static balance, 230 mm effective length, 15 mm overhang, 22 deg offset, 0-6 mm arm height, 0-4 g stylus pressure, 3 mm cartridge spacer, auxiliary weight. Torque 3 levels and brake 5 levels via buttons under the platter. Release late Oct 2023 (JP).
- Top panel: 27 controls (deck 10, tone arm 13, pitch 4). Positions: 26 `photo`, 1 `drw`. Sizes: 20 `photo`, 3 `drw`, 2 `pub`, 2 `est`. Heights: 7 `drw`, 13 `est`, the rest flat.
  - Platter: rim profile (`drw`), 4 strobe rows (171/176/182/188 dots, same counts as the parent, checked by Fourier on both top renders), rubber sheet with 13 measured groove radii, spindle 6.7 mm / 25.1 mm (`drw`).
  - Tone arm: one parametric block (pivot, rest stylus at the published 230 mm, axis 33.3 mm and top 54.4 mm (`drw`), perspective-corrected tube path, rear stub, silver counterweight with pressure ring and end cap, gimbal frame 65.8 mm at 31.4 deg, turret, well 120.6 mm, height ring, black head shell, arm rest, white-roller arm lift). Listed with its balance weight, stylus pressure ring, auxiliary weight mount, head shell, locking nut, height ring, anti-skating dial, LOCK knob, cue lever, arm rest, arm clamp and arm lift.
  - Deck controls: EP adaptor, ON/OFF knob with blue strobe light, START-STOP, 33, 45 ("78" bracket), stylus light (raised) and stylus light switch, x2, PITCH ADJ (silver frame and cap), RESET and the blue pitch-0 LED.
- Prints: 42 items (strobe legend, pitch scale -8..+8 at 12.5 mm per 2 %, RESET line, key bezels, 78 bracket, PITCH ADJ, platter gap, arm well). 3 `brand_mark` zones on top (plate logo, model line, head shell logo) and the rear label are never drawn.
- Rear panel: 6 parts, all `drw` on the p11 rear elevation: PHONO OUT L/R (RCA) and the earth thumb screw on a small bracket under the right-rear corner, the AC inlet in a cable recess, and 2 dust-cover fitting blocks (56.8 mm wide, z 62-90.1). "AC IN ~" print from the Hi-Fi News rear photo. Front, left and right faces are plain.
- Body: top face 91.6 mm above the desk (`drw`); 10.4 mm plate band; black wall to 48.6 mm, inset 0.9; chamfered lower band to 33.5 mm; round under-platter cover to 20.2 mm; conical corner bosses over 4 insulators (54.4 mm knurled rings, centres x 32 / 421 `drw`, y 36 from front/rear `est`). Hinged dust cover (manual p17).
- `identity.variants`: SL-1200GR2-S silver (modelled), SL-1210GR2-K black (same body), regional suffixes.
- Templates: 32 entries in `components.json`. New types: `aux_weight_mount`, `hinge_block`; the rest are shared with the parent (turntable_platter, tonearm, counterweight, ...).
- Step 0: 25 of 264 files removed from `raw/` and `sources.json` (fetched past a block): the StereoNET page and its 7 images, and page text from turntablelab, tmraudio, worldwidestereo, equipboard, theabsolutesound, news.panasonic.com (JP), phileweb, AV Watch, Shimamura, RA, Tracking Angle, Stuff, Sound Advice, ListenUp, What Hi-Fi news and Yahoo. Listed in `raw/NOT-FOUND.md`; none of their facts are used.

## Not obtainable
- **No top-view or dimensioned drawing.** `work/vector-scan.txt`: p10 is a 3/4 parts view, p11 a straight rear elevation, and p21 another 3/4 view.
- **No side elevation and no underside photo.** Insulator y, lower-band inset and the plan shape of the under-platter cover are estimates.
- **No tone-arm drawing.** 215 mm pivot-to-spindle is derived (230 - 15). Gimbal frame size comes from the top render and the rear elevation.
- No service manual, no exploded view, no AC inlet photo (the inlet sits inside the rear recess), and no rubber sheet thickness (2.7 mm est).
- Parent values kept as `est` "parent sl-1200mk7, not confirmed": the arm-well depth only.

## Checks
- Rear elevation scaled to the 453 mm plate (1.1833 mm/pt): platter 334.0 mm (published 332, +0.6 %), insulator 54.4 mm, arm-height ring 81.1 mm (render 82).
- Silver top render: 3.7106 px/mm from four fitted plate edges; depth 351.1 mm; platter lip 332.2 mm (+0.07 %). Black render g8: depth 351.8 mm; platter and well centres within 0.2 mm.
- Pivot to spindle 215.4 mm (derived 215). Stylus at exactly 230 mm by construction.
- Overlays: `verification/overlay-top-silver-render.jpg` (measuring source), `overlay-top-black-render.jpg`, `overlay-top-silver-retailer.jpg`, plus a plain layout drawing `layout-top-plain.jpg`. All controls sit on the reference; raised arm parts sit 3-7 mm toward the image centre (expected perspective).
- Conflicts recorded side by side: depth 372 vs 351.5 (hinges); top height 91.6 vs about 88 (front render); platter 332/332.2/334; pivot x 377.1 vs 379.7; offset 19.9 vs 22 deg; standby 0.2 vs 0.3 W.

## 3D model (model/)
- Built with `node engine/build.mjs dossier.json model/index.html --title "In the style of a direct-drive turntable" --extend model/extra.js`. No console errors in any render.
- Options: `?cover=1` closed dust cover, `?light=down` stylus light lowered, `?arm=<deg>` swings the arm.
- Look: silver unit, powered on: blue strobe light, 33, x2 and pitch-0 LEDs lit as in the maker renders.
- Renders in `model/renders/`: top, front, rear, left, right, hero (dpr 2), hero-dust-cover, and close-ups of the platter, keys, pitch section (mixer-equivalent), tone arm and rear.
- Solved cameras (`work/cameras/`) with side-by-side and 50/50 overlays in `model/comparisons/`:
  - maker top render (L&M silver), 15 points, 0.94 px;
  - maker 3/4 render (gallery g1), 11 points, 2.64 px;
  - real review photo (What Hi-Fi, 4032 px), 11 points, 15.7 px (phone-lens distortion; no single outlier).

## Still different
- **Arm-base well**: the model's well is a flat bowl with rings. The real one is a deeper polished bowl with an inner black ring, and there is a link toward the platter recess at its rear-left.
- **Gimbal frame**: a plain rectangular frame. The real one has more shaping, a side bearing screw and a cut-out for the lift.
- **Body**: the maker 3/4 render shows a charcoal body with a softer, lighter lower band. The model's band is straight lofted and darker. The rear cable recess is drawn as a dark panel.
- **Mat**: the real sheet has terraced ridges that read strongly in the 3/4 render. The model uses grooves on a texture plus a bump map.
- **Not drawn on purpose**: the logo, model line, head shell logo and rear label text (brand marks).
- **Simplified**: knurling is a texture; the cue lever, arm clamp, arm lift and LOCK knob are basic shapes; no cartridge is drawn.

## What the engine should gain (extra.js now)
- Everything the parent listed: tonearm, platter with strobe rows and lit sector, insulator feet, stacked-outline shell, LED key windows, `led` type, raised fader frame.
- New with the GR2:
  - a mat with `groove_r` (grooved or ridged rubber sheet);
  - a `hinge_block` rear part;
  - a recolourable unlit key cap (`cap_color` is ignored for `unlit` rect keys, so extra.js swaps their material);
  - rear sockets on a sub-bracket at a given depth;
  - a raised target-light post with a separate switch.
- Engine note: with no matching style, rear `hinge_block` and the AC inlet fall back to a dark disc on the rear face.
