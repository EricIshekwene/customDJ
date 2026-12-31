# 4-deck standalone DJ system (sc-live-4) dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control is in the dossier. All 137 top controls were measured on the maker's to-scale vector top drawing (user guide v5.4.0, page 23). The 3D model, built only from the dossier, lines up with the maker's top and 3/4 renders and with two real photos. The touchscreen pod and both speaker grilles are modelled.

## Got
- Manuals: every revision of the combined user guide that covers this unit (v2.3.3 to v5.4.0, 15 files). Page 23 is a vector top drawing with about 15,360 paths. Page 27 has raster front and rear views with callouts. Pages 107 and 108 hold the technical data.
- 308 saved files: 15 manuals, 58 web pages, 18 maker images, 87 retailer photos (including one underside photo), 77 other photos, 37 diagrams and 16 spare-part photos. 67 more links are recorded. 55 Reverb files (54 listing photos and one page) were removed on 2026-12-18 because Reverb refused plain requests and they came through a headless load (raw/NOT-FOUND.md); no value, camera or comparison used them.
- Published specs:
  - size 718.8 x 403.9 x 99.1 mm (28.3 x 15.9 x 3.9 in);
  - weight 12.8 lb / 5.8 kg (guide p.108);
  - 7 in touchscreen, 2.2 in jog displays, 6 in jogs;
  - 12 V 3 A power, Wi-Fi and Bluetooth 5.0;
  - audio figures, prices and box contents.
- Top panel: 137 controls (mixer 60, each deck 34, screen pod 9).
  - By type: 64 keys, 27 knobs, 16 pads, 8 meters, 6 switches, 5 encoders, 4 channel faders, 2 pitch faders, 2 jogs, 1 crossfader, 1 rotary and 1 screen.
  - Position and size: all from the drawing (`drw`). Height: 97 estimated, 38 from photos, 2 from the drawing.
  - 125 printed graphics; the 3 maker logos are marked as `brand_mark` zones and not drawn.
- Front: 2 headphone jacks. Rear: 18 items (sockets, switch, power, SD slot, cable hook). Both ends are plain apart from the logo zones.
- Body:
  - main top face 718.8 x 345.4 mm, 56 mm above the desk, on a lower base inset 45 mm;
  - screen pod tilted 19 degrees, overhanging the rear, with its top 99.1 mm above the desk;
  - a front lip under the mixer, six feet, and materials.
- Variant: the WHITE edition (announced 2025-06-04, mixdown) is the same unit in a white finish.
- Templates: 46 in components.json (17 key, 3 encoder, 2 knob, 3 switch, 2 meter, 11 socket, plus pad, pitch fader, jog, channel fader, crossfader, rotary, display and terminal).

## Not obtainable
- No teardown, service manual or schematic.
- FCC ID not confirmed: the label shows none, and the FCC mirrors answered 403 or a bot check.
- No 3D model of this unit (only a sibling unit on CGTrader, not downloaded).
- No MIDI chart and no standalone quickstart PDF.
- No straight side elevations, so the pod's side profile is inferred from the 3/4 views.
- No published fader travel.
- The rear view on page 27 is raster only.
- Most cap heights are estimates.
- Weight is not settled: 12.8 lb (maker, guide p.108, Thomann, Guitar Center) against 13.6 lb (Amazon "Item Weight"). Both are kept side by side.

## Checks
The drawing was scaled so its width equals the published 718.8 mm (1.405938 mm per pt). Published sizes compared with the scaled drawing:

| Part | Drawing | Published | Difference |
| --- | --- | --- | --- |
| Depth | 404.07 mm | 403.9 mm | +0.04 % |
| Jog | 152.68 mm | 6 in (152.4 mm) | +0.2 % |
| LCD width | 151.2 mm | 150.8 mm | 0.3 % |
| Jog display | 56 mm | 2.2 in (55.9 mm) | under 0.2 % |

- Fader scales measure 44.9, 44.9 and 99.9 mm.
- The zZounds 4432 x 2558 maker top (5.952 px per mm) puts the controls within about 0.5 mm of the drawing.
- The layout was drawn back over the drawing, the maker top and a real Thomann top photo; it sits within 1 to 2 mm (`verification/`).

## 3D model (model/)
The page is built from dossier.json with the shared engine and `model/extra.js`. No downloaded model was used and no logos are drawn. The page title is "In the style of a 4-deck standalone DJ system".

`extra.js` draws:
- the base and front lip;
- the tilted pod housing and the controls on it;
- pad light bars and the jog side ribs;
- the brushed plates and the rear label strip.

Renders are in `model/renders/`; comparisons and 50/50 overlays are in `model/comparisons/`. Cameras:

| View | Method | Points | Error |
| --- | --- | --- | --- |
| Maker top | orthographic fit | 11 | 1.55 px |
| Maker 3/4 (Serato) | solvePnP | 17 | 3.58 px |
| Real 3/4 (Thomann) | solvePnP | 12 | 3.86 px |
| Real top (Thomann) | orthographic fit | 4 | 0.67 px |

Front and rear elevations were also compared.

Still different:
- the rear render is too dark;
- the jog side fins are smaller than the real blades;
- the pod top is greyer than the real near-black;
- the grille perforation is invisible at full view;
- the screen and jog images are generic;
- the feet are plain cylinders;
- the pod side shape is a solid wedge;
- the vertical USB-A ports are drawn with the wrong orientation;
- most cap heights are estimated.

## For the engine
The engine bug and the items it should gain are listed in the batch summary:
- the extend hook ordering bug;
- a pod or housing profile;
- a two-tier body;
- pad bars and jog fins;
- prints on tilted faces and below the shell;
- a centre position for 3-position switches;
- rear lighting;
- an orthographic option in solve_camera.
