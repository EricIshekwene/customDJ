# NS4FX dossier: what we got and what we could not (2026-12-18)

Verdict: the maker's User Guide v1.3 has the top panel (p.4) and the front and rear panels (p.7) as to-scale vector drawings. All 102 top controls and the 20 front and rear parts are placed from them. Five checks against published sizes agree to within 0.3 %. The 3D model is built only from the dossier. It lines up part for part with the maker's orthographic top render, the maker's 3/4 render, a real review photo, and the maker's straight-on front and rear renders. The three solved cameras are off by 0.48 to 1.38 px.

## Got
- **Manual:** User Guide v1.3, the only one the maker offers. It has callouts for the top, front and rear, the specs on p.42, the display legend on p.6 and the power notes on p.7. Its p.4 and p.7 are vector drawings, about 24,000 and 8,700 paths.
- **Saved files, 119 in all:**
  - 1 manual and 29 page texts (maker, FAQ, Serato, VirtualDJ, djay, Mixxx, 7 reviews, 2 launch news, retailers);
  - 19 maker and software-partner renders, including orthographic top, front, rear, left and right at 1200 x 750 and a top-down at 1800 x 1200;
  - 24 retailer images;
  - 35 other photos: 20 bonedo review photos, one of them the underside, plus review and used-unit photos;
  - 11 diagrams: the VirtualDJ layout images and the Serato DJ Lite quick start.
  - 17 more links are recorded.
- **Published specs:**
  - size 597 x 274 x 61 mm, weight 3.0 kg / 6.6 lb, power 12 V DC 2.0 A from an adapter (not bus powered), 24-bit / 44.1 kHz;
  - 6 in capacitive jogs with round displays, 16 pads lit white only, 100 mm pitch fader (bonedo) with 8 / 16 / 50 % ranges;
  - 4 decks via LAYER keys, mixer channels in the order 3 1 2 4, 6 FX keys and 2 paddles;
  - software: Serato DJ Lite / Pro, VirtualDJ, djay Pro AI, Mixxx;
  - outputs: XLR main, RCA booth, 6.35 mm and 3.5 mm phones; inputs: RCA aux and 2 mics;
  - release April 2022, prices.
- **Top panel: 102 controls.**
  - By section: left deck 28, right deck 27 (the left has the Mic 1 / Line switch and knobs, the right has Booth and Main), mixer 47.
  - By type: 43 keys, 27 knobs, 16 pads, 4 channel faders, 2 jogs, 2 pitch faders, 2 encoders, 2 FX paddles, 2 meters, 1 switch, 1 crossfader.
  - Tags: position and size are `drw` for all 102, to about 0.3 mm. Height is `drw` for 27 (knobs, browse and jogs, from the p.7 front elevation) and `est` for 75.
  - Prints: 121 graphics, including 3 `brand_mark` zones that are left blank. More blank zones are on the front, the rear and both ends.
- **Front: 9 parts**, all `drw` from p.7: 6.35 mm and 3.5 mm phones, 4 crossfader-assign switches (A / off / B), and the Mic 2 jack with its level and tone knobs.
- **Rear: 11 parts**, all `drw`: power key, DC in, cable restraint, USB-B, XLR L and R, booth RCA, aux RCA, Mic 1.
- **Body:**
  - The top face is 597 x 256.5 mm, 40.95 mm above the desk, with a 4.3 mm corner radius and a 2.1 mm edge.
  - The upper shell starts at 18.2 mm. The lower body is swept in at both ends (7 measured steps).
  - The deck and mixer plates are two-tone brushed grey.
  - There are 6 square feet, 26.5 mm, placed from the underside photo and p.7. The underside has about 20 screws, a centre rating label and an embossed logo; these are noted, not measured.
- **Templates:** 42 in components.json: 20 keys, 3 knobs, 2 encoders, 2 switches, 7 sockets, and 1 each of jog, pitch fader, pad, channel fader, crossfader, meter, paddle and terminal.
- **Checks:**
  - The p.4 scale is 1.788282 mm/pt.
    - Pitch fader scale: 99.95 mm, against 10 cm in the bonedo review.
    - Overall depth from the cable restraint to the Mic 2 knobs: 274.9 mm, against 274 mm (0.3 %).
    - Jog crown: 152.5 mm, against 6 in (152.4 mm).
    - Jog flat top: 137.9 mm on p.4 and 137.7 mm on p.7, so the two pages agree (0.15 %).
  - The body aspect ratio is 2.3260 on the drawing, 2.3264 on the maker's orthographic top render and 2.3325 on the Serato top-down render.
  - Drawn circles are round (91.62 x 91.68 pt).
  - The right deck is the left deck moved 391.42 mm, not mirrored.
  - The front crossfader-assign switches on p.7 line up with the channel strips on p.4 within 0.1 mm.
  - The p.7 heights match the maker's straight-on front render: the 50/50 overlay shows no double edges at the knobs, browse or jogs. They are not exaggerated.
  - The layout was drawn back over the p.4 drawing, the Serato top-down render, the maker's orthographic top and a real bonedo top photo (verification/). It sits on the controls on all four; the photo shows small knob-top parallax.

## Not obtainable
- No teardown, PCB or spare-part photos, and no schematic. The service manual is only on a third-party site, so it is a link only and was not downloaded. The internals are the manual's I/O list only.
- Older User Guide revisions (v1.0 to v1.2) are not linked anywhere, and the Wayback fetches failed.
- No MIDI chart from the maker and no firmware page. The VirtualDJ and Mixxx mappings were saved instead.
- No left-end or right-end photos of a real unit. The ends come from the maker's orthographic end renders.
- No 3D model of this unit on Sketchfab, GrabCAD, CGTrader, Thingiverse or Printables.
- Blocked or gone, given up after one plain load each: Sweetwater, zZounds, Music Store, Equipboard, Reverb, Trustpilot, Guitar Center used, Juno Daily, DJ Mag, DJ Kit, DJ Box, Serato support. Thomann shows the unit as discontinued.
- **Estimates:**
  - key, pad and fader cap heights, 1.5 to 15 mm, from the sister model;
  - knob grip detail;
  - lit colours, from the Serato render and the reviews.
- **Published figures that disagree**, all recorded in dossier.json:
  - Depth 274 mm is the overall depth. The body outline is 256.5 mm, plus the cable restraint (9.7 mm) and the Mic 2 knobs (8.8 mm).
  - Height 61 mm: the top face (40.95 mm) plus the browse knob (18.9 mm) gives 59.8 mm on p.7 and 59.7 mm on the maker front render, 1.2 mm short.
  - Digital DJ Tips and DJ Life give rounded figures.
  - The Guitar Center figure is the boxed size and was ignored.
- **Rear jack heights disagree** between p.7 and the maker's rear render by 1.5 to 1.8 mm (booth 19.3 against 17.8, aux 27.9 against 26.3, Mic 1 25.8 against 27.6). The p.7 values are kept; the render values are recorded as `z_conflict`.

## 3D model (model/)
The model is generated from dossier.json with the shared engine and model/extra.js. No downloaded model and no logos were used. The page title is "In the style of a 4-deck DJ controller", and the page has no brand or model names.

The model shows the powered look of the bonedo review photos: displays on, white pad rims, and red and green transport legends.

Renders in model/renders/: top, front, rear, left, right, hero (dpr 2), closeup-jog, closeup-pads, closeup-mixer. There were no console errors.

The cameras were solved from known control positions (work/cams/). Side-by-side and 50/50 overlays are in model/comparisons/.

| Camera | Points | Error |
| --- | --- | --- |
| Maker orthographic top | 11: 4 corners, both LAYER keys, TAP, CUE 3 and 4, number boxes 3 and 4 | 0.48 px (f 16182 px, near-orthographic) |
| Maker 3/4 front | 11: rear corners, boxes 3 and 4, LAYER L and R, TAP, SYNC L and R, pads 5 L and 8 R | 1.26 px |
| Real unit, bonedo photo 12 (1600 px) | 12: LAYER and SHIFT L and R, SCRATCH L, CUE 3 and 4, LOAD L and R, boxes 3 and 4, TAP | 1.38 px |
| Maker rear elevation (orthographic fit) | 9 socket centres from p.7 | 1.95 px rms (1.2 mm); the rest is the jack-height conflict above |
| Maker front elevation (orthographic) | used for the height check | no double edges in the 50/50 overlay |

The front-maker and rear-maker cameras are orthographic fits of scale and offset, not solved cameras.

extra.js adds what the engine lacks:
- the upper shell and the lower body swept in at both ends, a rounded top edge with brushed plates, and front and rear face prints that follow the sweep;
- pads with a lit white rim, a dark centre and printed legends and icons;
- grey dome LAYER and SHIFT keys;
- a jog crown with 27 tear-drop grooves and a dark display surround;
- the grey power key and the knurled cable restraint at the rear.

Still different:
- The jog displays show our own generic readout, not the deck, BPM and key information.
- The jog grooves are raised dark tear-drops, not cut recesses. The bright platter edge ring is thinner than in the maker renders.
- The faders are at their default positions: channel faders up and the crossfader at the left. The review photo has them down and centred.
- The crossfader-assign switches are dark; the real ones have silver tips.
- The headphone icon on the front and the dip in the BROWSE rule are not drawn. Some small legends sit at the Serato render's positions.
- The plate colour follows the real photo (warm gunmetal). The maker renders show it darker and more neutral.
- Knob grips are approximate. The display glass is flat and round.
- The engine's floor shadow shows as a grey band behind the unit in near-top views.

## Engine wishes (from this device)
- A swept lower body (an x-inset by height) with a rounded top edge, and front and rear faces that follow it.
- Pads with a lit rim, a dark centre and cap text.
- A grey or white dome option for round keys.
- Jog side grooves as cut shapes, and a display recess height below the platter top.
- Icons on face prints, such as the headphone symbol.
- `scale_labels` on knob scales.
- Fix: `sublabel_tag: true` prints the word "true".
