# Mixstream Pro+ dossier: what we got and what we could not (2026-12-18)

Verdict: the maker's user guide (v5.4.0) has the top panel (p.6) and the front and rear (p.9) as to-scale vector drawings. All 69 top controls are placed from p.6, and three sizes on it match published figures to within 0.3 %. The 3D model is built only from the dossier. It lines up part for part with the maker's top render, the maker's 3/4 render, and two photos of a real unit. There are 4 solved cameras, with errors of 0.4 to 2.6 px.

## Got
- Manuals:
  - 14 Pro / Pro+ / Pro Go user guide revisions (v2.4.0 to v5.4.0). The callouts are on pp.6-9 and the specifications on pp.44-45.
  - 3 sibling Mixstream Pro guides and the Pro quickstart v1.4.
  - 5 Serato quickstarts.
- 400 saved files and 66 more links:
  - 78 page texts (maker, Engine DJ, Numark support, Serato, news, reviews, retailers, Mixxx and VirtualDJ manuals, spare-part pages);
  - 43 maker images;
  - 79 retailer images, including the zZounds 4657 x 2394 top, the straight-on front and rear, and 14 Thomann photos of a real unit (one is the underside);
  - 143 other photos;
  - 25 diagrams;
  - 9 internals files.
- Published specs:
  - size 566 x 284 x 74 mm, 3.68 kg;
  - DC 12 V 3.0 A;
  - 7 in / 178 mm touchscreen;
  - Wi-Fi a/b/g/n/ac and Bluetooth 5.0;
  - full audio specs, media and file formats;
  - streaming and lighting partners, software;
  - price $699 / EUR 899 at launch (January 2023).
- Top panel: 69 controls (left deck 21, right deck 21, mixer 27).
  - By type: 34 keys, 8 pads, 14 knobs, 1 encoder, 2 jogs, 2 pitch faders, 2 channel faders, 1 crossfader, 2 meters, 2 FX toggles and the screen.
  - Position and size are all `drw` (about 0.3 mm).
  - Height is `drw` for 29 controls (p.9 front elevation), `photo` for 11 and `est` for 29.
  - 88 printed graphics, including 6 `brand_mark` zones that are left blank: the two wordmarks, two partner marks and the two jog-centre emblems.
- Front: 6.35 mm and 3.5 mm headphone jacks, a 6.35 mm mic jack and the mic level knob. Also the printed brackets, MIC and MIN / MAX.
- Rear (12 items):
  - XLR L / R;
  - RCA L / R;
  - SD slot;
  - 2 USB-A ports and a USB-B port;
  - power adapter restraint post, DC in and power button;
  - a blank where the Pro Go has its charge LED;
  - 26 vent slots;
  - the printed OUTPUTS / SOURCES frames.

  Measured on the zZounds straight-on rear render (8.314 px/mm) and checked on the p.9 drawing.
- Body:
  - Top face 566.0 x 283.1 mm, 56.0 mm above the desk. It is a flat slab with no screen hood.
  - The lower body sweeps in at both ends below z 17.3 (8 measured steps).
  - Perforated speaker grilles in the top plate and on the front of both end blocks, with a brushed front middle panel.
  - Ribbed carry recesses under both ends (from the sibling end renders).
  - 6 square feet placed from the real underside photo.
- Variants:
  - Mixstream Pro (2021): "practically identical", and only the plus-free model print differs. On the Pro drawing key 7 is SOURCE / EJECT, the mixer print reads BUILT-IN WiFi, and the older software mark is used.
  - Mixstream Pro Go: battery, 19 V supply, charge LED, grey / blue finish.
- Internals: part numbers only, taken from the same-chassis Pro and Pro Go spare-part lists.
  - Boards: top PCBs, rear PCB and antenna.
  - Display OTUMOH9522MD-T, wheel plate NP311MAR280, and knob and key parts.
  - FCC ID Y4O-NH08 is read from the underside label.
- Templates: 40 in components.json:
  - 18 keys and 3 knobs;
  - 9 sockets and 1 terminal;
  - 1 each of jog, pad, pitch fader, channel fader, crossfader, meter, FX toggle, encoder and display.
- Checks:
  - Drawing scale is 1.159955 mm/pt (width 487.95 pt = 566 mm).
  - Platter 152.2 mm against 6 in (152.4 mm). Screen 151.5 x 94.5 mm, a 178.6 mm diagonal against 178 mm. Depth 283.1 mm against 284 mm.
  - The right deck is the left deck moved 369.5 mm. The upper buttons, filters, corner knobs and grilles are mirrored about x 283.05.
  - The layout was drawn back over the drawing, the zZounds top render and Thomann's real top photo (verification/). It sits on the controls on all three. On the zZounds render the 8 pads fit 2.839 px/mm in x and in y.

## Not obtainable
- FCC exhibits for Y4O-NH08 (internal photos). fccid.io, fcc.report and the FCC site were blocked or down for the download run.
- No service manual, schematic or written teardown. No spare-part list names the Pro+ itself.
- No straight-on end view of the Pro+ itself. The end sweep is measured on the p.9 front elevation and the front render. The carry recess comes from sibling Mixstream Pro end renders of the same chassis.
- The underside is only 800 px. Feet are about +/- 2 mm, and screw positions are not recorded.
- No published speaker driver size or amplifier power. The speaker "20 Hz - 20 kHz" figure is implausible and is recorded as printed.
- Fader travel is not published; it is measured on the drawing (45 mm class).
- No 3D model of this unit (Sketchfab, CGTrader, TurboSquid, GrabCAD, Thingiverse, Printables).
- Estimates: key, pad and button heights (2.0 to 3.9 mm) and lit colours (as seen in the maker renders).
- Published numbers disagree; all are recorded in dossier.json:
  - weight: 3.68 kg / 8.11 lb (maker) against 3.7 kg (Thomann, bonedo) and 8.16 lb (Amazon);
  - Amazon gives 11.7 x 22.2 x 2.95 in;
  - Digital DJ Tips rounds to 57 x 28 x 7 cm;
  - the drawing depth is 283.1 mm against the published 284 mm;
  - 74 mm height = 56.0 mm top face + 16.6 mm knobs + feet.

## 3D model (model/)
The model is generated from dossier.json with the shared engine and model/extra.js. No downloaded model and no logos were used. The page title is "In the style of a 2-deck standalone DJ system with speakers".

Renders are in model/renders/: top, front, rear, left, right, hero, and close-ups of the jog, pads and mixer. The page loads with no console errors.

Comparisons (side by side) and 50/50 overlays are in model/comparisons/. The cameras were solved from known control positions (work/cam-*.json, work/cameras_solved.json):

| Camera | Points | Error |
| --- | --- | --- |
| Maker top (zZounds, downscaled to 1600 px) | 20 | 0.38 px |
| Maker 3/4 (Amazon PT13, 1000 px) | 14 | 1.87 px |
| Real unit 3/4 (Thomann 162, 800 px) | 12 | 2.62 px |
| Real unit top (Thomann 142, 800 px) | 20 | 0.43 px |

extra.js adds what the engine lacks:
- the slab with ends swept in along the whole depth, and a rounded top edge;
- front and rear face prints cut to that outline, with the end-face prints hidden;
- perforated grilles painted into the top and front prints, and a brushed grain on the mixer plate and the front middle panel;
- ribbed carry recesses on the swept ends;
- rear vent slots;
- pads with a lit red rim and a dark centre;
- silver transport keys with large legends, and a grey SHIFT key;
- a gear icon on the Control Center key;
- chrome FX levers and black screen glass;
- platters with 27 oval scallops, a matte black top, a ticked centre ring with a plain centre disc, and a red glow at the front.

Still different:
- The jog-centre emblem, wordmarks and partner marks are left blank (brand marks).
- The screen shows our own generic drawing.
- Faders and the crossfader sit at one position: channel faders at the top, pitch faders and the crossfader at the centre. The photos show other positions.
- Fader scale ticks are fainter and shorter than the real white ticks.
- The scallops are raised dark ovals, not cut recesses.
- The grilles are painted holes, not real perforations.
- The body colour is a neutral dark grey. The maker renders are nearly black and the real unit is dark grey.
- Knob grips are approximate.
- The rear power adapter restraint post is drawn as a generic round terminal.
- The FX levers are simple blocks.

## Engine wishes (from this device)
- An end sweep (x-inset by height along the whole depth), and face planes that follow it. This is the same need as for the Mixtrack Platinum FX, so two devices now need it.
- A `printed_pattern` with staggered round holes, usable on faces too, for speaker grilles.
- Keys with a light cap and a large coloured legend (silver transport keys), and a grey key with a coloured legend.
- Pads with a lit rim and a dark centre.
- Round-key icons: gear and Wi-Fi.
- Jog: a ticked centre ring, a plain centre disc, a partial under-glow, and a `gloss` top that honours `top_color`.
- build.mjs drops `body.front_fascia`, so face-layout hints had to go in `body.engine`.
