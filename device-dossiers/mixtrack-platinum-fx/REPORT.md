# Mixtrack Platinum FX dossier: what we got and what we could not (2026-12-18)

Verdict: the maker's user guide (v1.2, page 3) has the top panel as a to-scale vector drawing. All 83 top controls are placed from it, and four of its sizes match published figures to within 1 %. The 3D model is built only from the dossier. It lines up part for part with the maker's orthographic top render, the maker's 3/4 render and two photos of a real used unit (4 solved cameras, 0.9 to 2.4 px).

## Got
- Manuals: User Guide v1.1 and v1.2 (callouts 1 to 38, the jog display legend, specs on p.31; p.3 top drawing and p.5 front and rear drawings, both vector). Serato DJ Lite and DJ Pro quickstarts (3 PDFs).
- 110 saved files: 5 manuals, 37 page texts (maker, Serato, news and review sites, retailers, a Mixxx mapping), 14 maker images (top, 3/4, both ends), 7 retailer images (Gear4music), 34 other photos (Perfect Circuit used unit at 2200 px, DJ TechTools, the Serato-hosted maker renders including the straight-on front and rear), 11 diagrams (including the Serato-hosted 1800 px orthographic top render) and 2 spare-part photos. 37 more links recorded.
- Published specs: 536 x 246 x 51 mm, 2.4 / 2.3 kg, USB bus power, 24 bit / 44.1 kHz, 6 in capacitive jogs with colour displays, 16 pads, 100 mm pitch (one retailer), 4 decks, software, firmware 1.10, box contents, prices.
- Top panel: 83 controls (left deck 25, right deck 25, mixer 33): 39 keys, 16 pads, 15 knobs, 2 encoders, 2 jogs, 2 pitch faders, 2 channel faders, 1 crossfader, 2 meters, 2 FX paddles. Position and size are all `drw` (about 0.3 mm). Height is `photo` for 52 controls and `est` for 31. There are 79 printed graphics, including 3 `brand_mark` zones that are left blank.
- Front: 6.35 mm and 3.5 mm headphone jacks. Rear: mic jack, USB-B, and RCA L and R in a recessed plate. All from the p.5 drawing and the straight-on edge renders.
- Body: top face 536.0 x 241.2 mm. The upper shell runs from 13.2 to 34.3 mm. The lower body is swept in at both ends (8 measured steps). Edge radius 4.2 mm, two-tone deck and mixer plates, and 6 feet placed from the edge renders.
- Variants: Mixtrack Pro FX (no jog displays, 2 decks, same chassis) and the silver Special Edition (MTPFXSE).
- Internals: part numbers only (main PCB TWPC19C01901, function PCB TWPC19C02001 with photo, browse knob PT1110649601).
- Templates: 37 in components.json (20 keys, 3 knobs, 2 encoders, 5 sockets, and 1 each of jog, pad, pitch fader, channel fader, crossfader, meter and paddle).
- Checks:
  - Drawing scale is 1.615723 mm/pt. Jog 152.2 mm against 6 in (152.4 mm). Depth with RCA jacks 246.3 mm against 246 mm. Pitch scale 99.0 mm against 100 mm. Maker top render aspect within 0.3 %.
  - The layout was drawn back over the drawing, the maker top render (Serato-hosted copy; lit keys and pads 0.52 mm median, p90 1.15 mm) and a real top photo (verification/). The fit is about 1 mm on all three.
  - Front and rear heights, sockets and wordmarks were first measured on the zZounds hi-res copies of the maker edge renders and re-checked on the Serato-hosted copies: sockets within 0.8 mm, heights within 1 mm.

## Not obtainable
- No underside view anywhere. Feet come from the edge renders (about 3 mm). Screws and the rating label are unknown.
- No teardown, service manual or schematic. No FCC ID (wired, no radio).
- No MIDI implementation chart from the maker; the Mixxx community mapping was saved instead. No firmware release notes. User Guide v1.0 was not found.
- No 3D model of this unit (Sketchfab, GrabCAD, CGTrader, TurboSquid, Thingiverse).
- Blocked or gone: Thomann (discontinued), Sweetwater, B&H, Adorama, Juno, Music Store, Scan, Walmart, and Guitar Center used listings.
- Estimates: key and pad heights (1.4 to 2.8 mm), knob grip detail, lit colours (as seen in maker renders).
- Published numbers disagree; all are recorded in dossier.json:
  - weight 2.4 kg / 5.35 lb (manual, Gear4music) against 2.3 kg / 5.0 lb (numark.com, reviews);
  - height 51 mm: the drawing and renders give 34.3 mm top face + 16.2 mm knobs = 50.5 mm, and the browse knob reaches 52.6 mm;
  - depth 246 mm includes the RCA jacks (top face 241.2 mm);
  - release May 2020 against June 2020.
- Removed on 2026-12-18 because they were fetched past a block (listed in raw/NOT-FOUND.md): 50 files and 1 link from Reverb (22, through its API), Guitar Center (9, including the Silver edition page and images), Amazon (9), zZounds (5, including the hi-res top, front and rear renders), Woodbrass (2) and one each from Musician's Friend, DJ Mag and MusicRadar. Redone: the maker-top camera, its comparison and the top overlay (now on the Serato-hosted top render); the front and rear values re-checked on the Serato-hosted edge renders; the Silver edition now cites the maker's gallery image; three prices dropped. The fader-cap part number CALE431-03 had only the Reverb listing as a source and is now an empty `est` entry.

## 3D model (model/)
The model is generated from dossier.json with the shared engine and model/extra.js. No downloaded model and no logos were used. The page title is "In the style of a 4-deck DJ controller".

Renders are in model/renders/: top, front, rear, left, right, hero, and close-ups of the jog, pads and mixer.

Comparisons and 50/50 overlays are in model/comparisons/. The cameras were solved from known control positions (work/cameras/):

| Camera | Points | Error |
| --- | --- | --- |
| Maker top (Serato-hosted orthographic render) | 44 lit keys and pads | 1.72 px |
| Maker 3/4 | 16 | 1.62 px |
| Real unit 3/4 (Perfect Circuit 03) | 28 | 2.41 px |
| Real unit top (Perfect Circuit 01) | 13 | 0.92 px |

extra.js adds what the engine lacks:
- the stepped upper and lower body with swept ends, and a rounded top edge;
- face prints trimmed to the shell;
- pads with a lit rim, a dark centre and printed legends;
- silver transport caps and a grey dome SHIFT key;
- a jog crown with 27 tear-drop grooves;
- the rear screw.

Still different:
- Jog displays show our own generic readout (the maker shows deck info, the real unit is off).
- Pads, keys and meters are shown lit red as in the maker renders. The unpowered real unit has grey pad rims, white keys with black legends and dark meters.
- Jog grooves are raised dark tear-drops, not cut recesses.
- Mode and FX key text is red, not white.
- Knob grips are approximate.
- The top plate is less brushed.
- The paddle wells are flat prints.
- The display glass is round; the real one is slightly squarer.

## Engine wishes (from this device)
- The `--extend` hook is set after main.js reads it. extra.js registers itself as a workaround.
- A stepped or swept lower body (an x-profile by height), a rounded top edge, and face planes that follow it.
- Pads with lit rim, dark centre and cap_text when unlit.
- Keys with a light cap and a coloured legend (the `framed` style forces the lit colour on the text).
- Round-key cap colour and dome.
- Jog side grooves as cut shapes.
