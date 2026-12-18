# Mixtrack Pro FX dossier: what we got and what we could not (2026-12-18)

Verdict: this is a variant of `mixtrack-platinum-fx`. The parent's dossier.json and model/extra.js were the starting point, and every position was measured again on this unit's own sources.

The maker's user guide (v1.2, page 3) draws the top panel to scale in vector. All 83 top controls are placed from it. The layout matches the parent's to within 0.1 mm on average. The real differences were measured on this drawing and on two maker top renders:
- the jog centre is a printed disc with a tick ring and a needle marker, not a display;
- BLEEP is printed under SCRATCH, with no Deck Select;
- the right deck title reads "PERFORMANCE DJ CONTROLLER";
- the model name is different;
- the LOAD keys read "1" and "2".

The 3D model is built only from the dossier. It lines up with two maker top renders, the maker's 3/4 render and one real photo (4 solved cameras, from 0.5 to 6.6 px).

## Got
- Manuals: User Guide v1.1 and v1.2 (identical drawings), plus the Serato DJ Lite and DJ Pro quickstarts. What the v1.2 guide holds:
  - p.3: the top drawing, vector, 16,875 paths;
  - pp.4-5: callouts 1 to 37;
  - p.5: the front and rear edge drawings, vector;
  - p.27: specs.
- 61 saved files after Step 0:
  - 4 manuals;
  - 16 page texts: numark.com, Serato, DJ TechTools, Digital DJ Tips, Crossfader, Guitar Center, Musician's Friend, 8 VirtualDJ pages and Mixxx;
  - 13 maker images: top, 3/4, front, rear, both ends and feature shots;
  - 4 Guitar Center 2000 px renders: straight top, front, rear and 3/4;
  - 15 other photos: the Serato 1800 px set, review photos, and one real-unit photo from DJ TechTools;
  - 8 diagrams (VirtualDJ, Mixxx) and 1 video thumbnail.
- Published specs:
  - 536 x 246 x 51 mm;
  - USB bus power, 24 bit / 44.1 kHz;
  - 6 in capacitive jogs and 16 pads;
  - software;
  - price: $199 at launch (DJ TechTools) and $229 (Digital DJ Tips, Guitar Center, Musician's Friend);
  - released May 2020, replacing the Mixtrack Pro 3.
- Top panel: 83 controls (left deck 25, right deck 25, mixer 33).
  - By type: 39 keys, 16 pads, 15 knobs, 2 encoders, 2 jogs, 2 pitch faders, 2 channel faders, 1 crossfader, 2 meters and 2 FX paddles.
  - Position and size are all `drw` (about 0.3 mm).
  - Height is `photo` for the browse knob only (checked on the rear render). The other 82 keep the parent's values as `est`, with src "parent mixtrack-platinum-fx, not confirmed".
  - There are 81 printed graphics, including 5 `brand_mark` zones that are left blank: the top wordmark, the partner logo, the model name and both jog-centre logos.
- Front: 6.35 mm and 3.5 mm headphone jacks.
- Rear: mic jack, USB-B, and RCA L and R in a recessed plate, plus a wordmark zone.
- Positions on both edges were measured on the straight-on Guitar Center front and rear renders (3.716 px/mm) and cross-checked against the bumps on the p.3 drawing (about 1 mm). Socket sizes are the parent's.
- Body:
  - the top face is 536.0 x 241.4 mm;
  - the upper shell runs from 13.2 to 34.3 mm (this unit's renders give 34.6 and 33.4 mm, not perspective-corrected);
  - the shell at the ends is 13.0 / 12.6 mm;
  - 6 feet, 25 mm wide and 2.3 mm high, at x 48.3, 268.7 and 489.3;
  - 5 face screws.
  - The swept lower body, the edge radius and the module colours are the parent's.
- Templates: 37 in components.json (20 keys, 3 knobs, 2 encoders, 5 sockets, and 1 each of jog, pad, pitch fader, channel fader, crossfader, meter and paddle).
- Checks:
  - Drawing scale: x is 1.611933 mm/pt (width set to the published 536 mm). The jog circles are 0.14 % taller than wide, so y uses 1.609676 mm/pt.
  - Jog: 152.2 mm against 6 in (152.4 mm), 0.13 %.
  - Depth with the RCA jacks: 241.4 + 5.1 = 246.5 mm against 246 mm, 0.2 %.
  - Pitch scale: 99.15 mm (one retailer gives 100 mm for the parent).
  - Against the parent drawing: 265 matched outlines, mean offset -0.04 / +0.09 mm.
  - The layout was drawn back over the drawing and two maker top renders (verification/). Orthographic fits on 41 lit keys and pads give 0.18 and 0.19 mm.

## Not obtainable
- No underside view anywhere. Feet x comes from the edge renders; feet y and size are the parent's. Screws under the unit and the rating label are unknown.
- No real top-down photo, and no real straight-on edge photo. The used-unit photos the download run found (Reverb, 8 photos) were removed in Step 0. The only real photo left (DJ TechTools) is a low rear 3/4 view taken outdoors.
- Hint corrections:
  - The edge drawings are on p.5, not p.6.
  - The DJ TechTools photo is not a top view.
  - Straight-on end renders do exist (numark_side_left/right_web.jpg).
- No teardown, service manual, schematic or spare-part listing for this unit. No FCC ID (wired, no radio).
- No MIDI chart from the maker. The Mixxx and VirtualDJ pages were saved instead. User Guide v1.0 and v1.3 return 404.
- No 3D model of this unit.
- Blocked: zZounds, Perfect Circuit, Thomann, DJKit and Reverb (removed).
- Estimates:
  - every control height except the browse knob;
  - socket sizes;
  - housing colours (the parent's; the only real photo has a blue sky cast);
  - lit colours (as seen in the maker renders).
- Published numbers disagree; all are recorded in dossier.json:
  - weight: 2.3 kg / 5.0 lb (this guide p.27, and the Guitar Center and Musician's Friend spec line) against 2.4 kg / 5.35 lb (numark.com, the Guitar Center weight block), 5.3 lb (DJ TechTools) and 2.2 kg (Digital DJ Tips). The Platinum FX guide gives 2.4 kg, so the two guides swap the figures;
  - price: $199 against $229;
  - depth: 246 mm includes the RCA jacks (the top face is 241.4 mm);
  - height: 51 mm is the 34.3 mm top face plus about 17 mm of knobs.

## 3D model (model/)
The model is generated from dossier.json with the shared engine and model/extra.js. No downloaded model and no logos were used. The page title is "In the style of a 2-channel DJ controller".

Renders are in model/renders/: top, front, rear, left, right, hero, and close-ups of the jog, pads and mixer. No console errors.

Comparisons and 50/50 overlays are in model/comparisons/. The cameras were solved from known control positions (work/cameras/):

| Camera | Points | Error |
| --- | --- | --- |
| Maker top (Serato 1800 px, orthographic) | 41 | 0.53 px (0.18 mm) |
| Maker top (Guitar Center 2000 px, orthographic) | 41 | 0.72 px (0.19 mm) |
| Maker 3/4 (numark_angle_web) | 48 (41 lit points refined) | 1.06 px |
| Real unit, low rear 3/4 (DJ TechTools, 4032 px) | 9 | 6.58 px |

extra.js is the parent's, plus one new block for this unit: the jog centre print. It draws the following on a canvas laid over a near-black gloss jog top:
- the thin inner ring;
- 114 radial ticks;
- the outer line;
- the white double-bar needle marker at 12 o'clock.

The logo disc is left blank.

Still different:
- The body and plates read a little lighter grey than in the maker renders. The colours are the parent's, from its real photo. The maker renders are darker studio images.
- The jog-centre logo is blank. The needle follows the renders (a white double bar at 12 o'clock). The guide drawing shows it as a single line.
- Pads, keys and meters are shown lit red as in the maker renders. An unpowered unit has grey pad rims.
- EQ knobs are black with a grey top. The maker shows grey-bodied knobs.
- The FX paddles are flat grey blocks in a dark well, not chrome levers.
- Jog grooves are raised tear-drops, and the knob grips are approximate (as on the parent).
- Control heights are the parent's.

## Engine wishes (from this device)
- A dossier-driven jog centre print: `centre_print` with rings, a tick count, a needle and a logo zone, so that extra.js is not needed for it.
- Carried over from the parent:
  - a swept lower body;
  - pads with a lit rim and a dark centre;
  - round-key cap colour and dome;
  - jog grooves as cut shapes;
  - the `--extend` hook timing.
