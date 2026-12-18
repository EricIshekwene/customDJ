# DDJ-REV1 dossier: what we got and what we could not (2026-12-18)

Verdict: all 84 visible controls (75 top, 1 front, 8 rear) are placed. Their positions and sizes were measured on the maker's own to-scale vector drawing: quick start DRH1667A p.3, scaled so the body is the published 526.0 mm wide. Two more maker drawings (quick start p.1, manual p.7) agree with it to within 0.4 mm. Heights come from the maker's straight-on rear and front edge renders. The 3D model is built only from the dossier. It lines up part for part with the maker top render (scale and offset fit, 2.9 px / 0.51 mm), the maker 3/4 render (solved camera, 3.03 px) and a real bonedo photo (solved camera, 6.22 px).

## Got
- **Manuals:** EN manual DRI1744B (61 pp.; vector top drawing p.7, rear and front elevations p.19 and p.20, specifications p.55-56), quick start DRH1667A (all-vector p.1 and p.3), CN manual, precautions, the Serato hardware diagram E1 (orthographic top render 3008 x 1470 px) and the MIDI list.
- **Pages:** 38 saved page texts: the maker product page, the REV1-N page and the archived spec page; launch news; bonedo, Home DJ Studio, Digital DJ Tips, We Are Crossfader, The DJ Hookup and Stuff; retailers Turntable Lab, GAK, JB Hi-Fi, Guitar Center, Long & McQuade and Recordcase; VirtualDJ and Mixxx manuals; AlphaTheta support.
- **Photos:** 24 maker renders (5 black and 5 gold product renders at 1792 x 1316, including straight-on rear and front edge renders, plus 14 launch images), 20 diagram images, 39 review photos (bonedo real photos at 2032 x 1219, powered and unpowered) and 21 retailer images (Guitar Center).
- **Published specs:**
  - size and weight: 526.0 x 255.5 x 59.2 mm, 2.1 kg;
  - jog wheel 154 mm; tempo range +/-8/16/50 %;
  - USB-B bus power, 5 V 500 mA; 48 kHz / 24-bit audio; S/N 103 dB; THD 0.005 %;
  - outputs: MASTER RCA 2.1 Vrms; 3.5 mm headphones (32 ohm or more);
  - input: 1/4" MIC jack;
  - software: Serato DJ Lite (Pro as a paid upgrade).
  
  Everything is in `specs`. Conflicting figures are recorded side by side.
- **Top panel:** 75 controls:
  - 34 buttons, 16 pads, 13 knobs, 2 jogs, 2 tempo sliders, 2 channel faders, 1 crossfader, 2 effect paddles, 2 LED meters and 1 browse encoder;
  - position and size from the drawing (`drw`, about 0.3 mm);
  - height: `photo` for 66 (edge renders), `est` for 9 (fader caps, play keys, meters).
  
  There are also 96 prints: the brushed upper-plate outline and its seam, tempo recesses, tick rows and the "- . . 0 . . +" scale, grey print boxes, fader scales, crossfader marks, knob dot scales (9 dots over 240 deg), FILTER LPF/HPF arcs, SEARCH legends and 3 brand_mark zones, which are left blank.
- **Rear:** 8 parts from manual p.19 x positions and rear render heights:
  - USB-B, MASTER R/L RCA, MIC 1/4" jack (gold ring), MIC LEVEL knob (5.2 mm proud) and Kensington slot;
  - two unnamed round bosses;
  - 12 prints.
- **Front:** the 3.5 mm headphone jack with its icon; two large brand_mark zones.
- **Body:**
  - top face 526.0 x 250.65 mm at z 39.69, with plan corner r 7.6 and a 2.1 mm top-edge chamfer;
  - end walls that curve in under the unit (9-point profile from the edge renders, 14 mm in at the feet);
  - 6 feet, with x from p.20.
- **Jog:**
  - silver panel ring Ø156.36-163.15, sloped rim Ø152.99 to Ø132.26 with 20 large and 20 small dimples, silver bevel to Ø125.99;
  - 10 grooves Ø116.9 to Ø81.0, centre disc Ø61.82, centre dot and line;
  - top 15.6 mm above the panel.
- **Variant:** DDJ-REV1-N (gold): same chassis and controls, gold jog plates, rings and legends (`identity.variants`).
- **Templates:** 27 pickable parts in components.json: 11 buttons, 2 knobs, encoder, jog, pad, pitch, channel and crossfader, LED meter, paddle and 6 sockets.

## Not obtainable
- **Missing views:** no side (end) elevation or photo and no underside photo. The end under-curve is taken from the front and rear silhouettes and assumed constant along the depth. Feet y and size are estimates.
- **No internal or service material:** no teardown, service manual or parts list. The only parts item is a replacement jog listing (avlgear DNK7044).
- **Hidden heights:** fader cap heights (tempo cap behind the jog; channel faders and crossfader in no elevation) are estimated at 11 and 13 mm. The browse encoder is bounded at <= 13.1 mm by the rear render; 12.5 mm is used.
- **Distorted elevations:** the manual's p.19/p.20 elevations are vertically compressed (55.5 mm for 59.2 mm), so face heights come from the maker edge renders.
- **Unnamed parts:** two round bosses on the rear face are not named in the manual.
- **Published numbers disagree (recorded, not forced):**
  - depth 254.8 mm (batch list) vs 255.5 mm (every maker source);
  - weight 2.1 kg vs 2.08 kg (Home DJ Studio);
  - jog 154 mm (maker) vs Ø156.36 base / Ø152.99 slope foot (drawing);
  - channel fader 45 mm (bonedo) vs 38.9 mm printed scale (slot 46.1 mm);
  - crossfader 30 mm (bonedo) vs 39.9 mm between end marks;
  - Turntable Lab "20.1 in" vs its own 526 mm.
- **No 3D model:** none exists (Sketchfab, GrabCAD and others searched).
- **Step 0:** 22 files fetched past a block were removed: zZounds 6, Amazon 8, Reverb 1, Musician's Friend 7 (raw/NOT-FOUND.md).

## Checks
- **QS p.3 at 526.0 mm wide (1.15670 mm/pt):** top face 250.65 mm deep. With the MIC LEVEL knob, the overall depth is 255.84 mm vs 255.5 published (+0.34 mm, +0.13 %). Circles are round on both axes (jog 141.046 x 141.046 pt).
- **QS p.1 (separate drawing):** depth 250.73 (+0.08), jog ring 163.18 (+0.03), jog centres 89.33 / 437.67 vs 89.32 / 437.65.
- **Manual p.7:** depth 250.34 (-0.31), jogs 348.77 mm apart vs 348.38 (+0.11 %).
- **Maker top render:** 5.697 px/mm fit; corners and jog centres within 0.51 mm mean, 0.73 mm max. Ring Ø163.4 vs drawing 163.15.
- **Rear positions:** jacks in the top-view protrusions (83.08, 98.1, 133.18, 147.15) vs manual p.19 (83.62, 98.57, 133.69, 147.51) vs rear render (97.4, 147.1): within 0.6 mm.
- **Heights:** knob tops 58.2-59.2 mm above the desk = published 59.2.
- **Mirror check:** mixer channel 2 = 526.52 - x of channel 1 on 6 controls.
- **Overlays:** the layout sits on the controls of the drawing, the Serato top render and the maker lit top render (`verification/`; `layout_plain.jpg` has no maker image).

## 3D model (model/)
- `index.html` is built with `--extend extra.js`, title "In the style of a battle-style 2-channel DJ controller". There are no console errors.
- Look: lit, as in the maker renders and powered real photos. That means orange keys with dark legends, pads with orange edges and dark tops, a dark play key with a green icon, and meters red / orange / orange / green / green.
- **extra.js adds:**
  - the body loft (end under-curve plus top chamfer; top print and face prints cut to fit);
  - the brushed upper plate polygon and seam;
  - knob dots at 240 deg (the engine's are fixed at 270), MIN/MAX and FILTER arcs, key and pad bezels;
  - the full jog (panel ring, dimpled slope, bevel, grooves, centre disc);
  - pad tops, lit-key legends (the engine darkens the whole cap), play keys, paddle tops;
  - rear and front icons, the gold MIC ring and a rear fill light.
- **The engine should gain:**
  - a per-axis inset loft (end profiles);
  - a knob scale span setting;
  - lit caps with dark legends;
  - a dimpled sloped jog rim;
  - face icons;
  - a polygon module plate.
- **Renders:** `model/renders/` holds top, front, rear, left, right and hero, plus close-ups of the jog, pads, mixer and rear.
- **Comparisons:** `model/comparisons/` holds compare- and overlay- images for cmp_top, cmp_angle and cmp_real.

## Still different from the real unit
- Our top reads a little lighter grey than the maker's near-black renders. Real dimples are deeper.
- Fader cap heights and shapes are estimated.
- The end under-curve is assumed the same along the whole depth.
- Brand marks are left blank: the front "serato" and maker wordmarks, the top model name, and the maker and software logos.
- The SEARCH legend is drawn straight, not along the arc.
- Knob grip scallops are drawn as ribs.
- Feet positions in y are guesses.
