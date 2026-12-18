# 2-deck standalone DJ system with speakers (sc-live-2) dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control is in the dossier. All 104 top controls were measured on the maker's to-scale vector top drawing (Engine OS user guide v5.4.0, page 28). The 3D model, built only from the dossier, lines up with the maker's top and 3/4 renders and with a real photo of a used unit. The tilted touchscreen pod, both speaker grilles, the two-tier base and the block under the mixer are modelled.

## Got
- Manuals: every revision of the combined user guide that covers this unit (v2.3.3 to v5.4.0, 16 files including two Amazon-hosted copies).
  - Page 28 (v5.4.0) is a vector top drawing of the whole unit, pod included, with 11,624 paths.
  - Page 29 lists the callouts, page 32 has raster front and rear views, page 109 holds the technical data.
- 252 saved files: 16 manuals, 61 web pages, 140 photos (maker renders, retailer photos, one 800 px underside photo, one side view through a clear cover), 28 diagrams and 7 internal/spare-part photos. 101 more links are recorded.
- Published specs:
  - size 26.7 x 15.4 x 3.9 in (678.2 x 391.2 x 99.1 mm, product page) against 25.7 in / 65.2 x 39.1 x 9.8 cm (user guide); both kept, see Checks;
  - weight 10.1 lb (product page), 10.6 lb / 4.8 kg (guide), 10.14 lb / 4.6 kg (retailers); kept side by side;
  - 7 in multi-touch screen, capacitive jogs with no jog display (6 in is a third-party figure, Equipboard), 2 mixer channels, built-in stereo speakers;
  - 12 V 3 A power, Wi-Fi and Bluetooth 5.0, audio figures, prices and box contents.
- Release: announced 2022-11-02 (DJTechTools; bonedo test 2022-11-03; Thomann "available since November 2022"). devices.json says 2023; recorded side by side.
- Top panel: 104 controls (mixer 37, each deck 29, screen pod 9).
  - By type: 59 keys, 16 knobs, 8 pads, 5 encoders, 5 meters, 3 switches, 2 pitch faders, 2 jogs, 2 channel faders, 1 crossfader and 1 screen.
  - Position and size: all 104 from the drawing (`drw`). Height: 79 estimated (`est`), 23 from photos (`photo`), 2 from the drawing.
  - 176 printed graphics (legends, frames, scales, REV/FWD arcs, grille dot patterns, jog centre rings). The 3 maker logos on top are marked as `brand_mark` zones and not drawn.
- Front: 2 headphone jacks (1/8 in and 1/4 in). Rear: 12 items (mic, 2 XLR, 2 RCA, SD, 2 USB-A, USB-B, DC in, cable hook, power button) plus the legend strip, vents and 2 logo zones. Both ends are plain apart from one logo zone each (8 `brand_mark` zones in all).
- Body:
  - top face 651.7 x 334.2 mm, 55.0 mm above the desk; upper shell from 22.3 mm; a lower base set back 44 to 47 mm at the front and ends, flush at the rear;
  - a block under the mixer that comes forward to the front, with two screws;
  - screen pod as a tilted slab (19.7 degrees), 25.5 mm thick, overhanging the rear by 57 mm, rear top edge 99.1 mm above the desk;
  - four 56 mm corner feet and two 40 mm centre pads; materials and finishes.
- Internals: the SC LIVE 2 main PCB photo (board INM-JP20) and five parts shared with the 4-deck sibling (LCD, speaker, foot, IEC lead, adapter).
- Templates: 43 in components.json (16 key, 3 encoder, 2 knob, 3 switch, 2 meter, 10 socket, plus pad, pitch fader, jog, channel fader, crossfader, display and terminal).
- Nothing in the dossier comes from memory (`mem` count 0). Tag counts across the whole dossier: 401 `drw`, 101 `est`, 84 `photo`, 32 `pub`, 20 `3p`.

## Not obtainable
- No teardown, service manual, schematic or exploded view.
- FCC ID not confirmed: probably Y4O-JP20 from the board marking, but the FCC mirrors answered 403 and the FCC site 503.
- No 3D model of this unit anywhere searched (Sketchfab, CGTrader, TurboSquid, GrabCAD, Thingiverse).
- No MIDI chart and no standalone quickstart PDF.
- Only one side elevation, and it is through a clear dust cover (800 px). There is no right-side elevation; the ends are treated as mirror images.
- Only one underside image (800 px), so the base insets, the mixer block and the feet carry about 4 mm tolerance.
- No published fader travel and no published pod tilt or pod height; the front and rear views in the guide are raster only.
- Most cap heights are estimates.
- Weight is not settled (10.1 / 10.14 / 10.6 lb); all three are kept.

## Checks
The drawing on page 28 is not isotropic: every circle is 0.566 % taller than wide (28 jog rings, 1.0054 to 1.0062). It was scaled so its overall depth (pod rear to front edge) equals the published 391.2 mm (SY = 1.288028 mm per pt, SX = SY x 1.00566). The published width was not used for scale because the two published widths disagree.

| Part | Drawing | Published | Difference |
| --- | --- | --- | --- |
| Width | 651.67 mm | 25.7 in / 65.2 cm (guide) | -0.17 % / -0.05 % |
| Width | 651.67 mm | 26.7 in / 678.2 mm (product page) | -3.9 % |
| Jog | 152.8 mm | 6 in (152.4 mm, `3p` Equipboard) | +0.26 % |
| LCD width | 151.2 mm | 150.8 mm (7 in 16:10 panel) | +0.3 % |
| Pod top above desk | 98.3 to 98.6 mm (front elevation) | 3.9 in (99.1 mm) / 9.8 cm | within 1 mm |

- bonedo measured the unit with a folding rule: "65 x 40 cm" (page line 342). At 678.2 mm wide the jog would measure 159 mm. 26.7 in is most likely a typo for 25.7 in; the model uses 651.7 mm.
- The zZounds 4004 x 2469 maker top render gives 5.954 px per mm at 651.67 mm, the same render scale as the 4-deck sibling's (5.952). Width over body depth is 1.950 in both the drawing and the render.
- Fader scales measure 44.9 (channel), 44.9 (crossfader) and 99.9 mm (pitch).
- The layout was drawn back over the drawing, the zZounds maker top and a near-overhead real photo of a used unit (Reverb). It sits within about 1 mm on the first two and 1 to 2 mm on the photo (`verification/`).

## 3D model (model/)
The page is built from dossier.json with the shared engine and `model/extra.js`. No downloaded model was used and no logos are drawn. The page title is "In the style of a 2-deck standalone DJ system with speakers".

`extra.js` (adapted from the sibling) draws:
- the lower base, the block under the mixer (trapezoid with screws) and the centre pads;
- the tilted pod slab with its rear overhang and underside screws, the print on the pod top, and the tilt of the pod keys;
- the speaker grilles as dark perforated sheets;
- pad light bars, angled jog side fins, and the jog centre graphics (silver ring and 48-bar ring);
- brushed deck plates, the 3-position switch lever in its centre position, and the rear legend strip, vents and square cable hook.

Renders are in `model/renders/`: top, front, rear, left, right, hero (dpr 2), rear 3/4, and close-ups of the jog, pads, mixer and screen. No console errors. Comparisons and 50/50 overlays are in `model/comparisons/`. Cameras:

| View | Method | Points | Mean error | Max |
| --- | --- | --- | --- | --- |
| Maker top (zZounds) | orthographic fit | 12 | 1.88 px | 5.0 px |
| Maker 3/4 (zZounds left angle, 1600 px) | solvePnP | 15 | 2.36 px | 5.3 px |
| Real unit, used listing (Reverb, 800 px) | solvePnP | 19 | 1.16 px | 4.4 px |

The real-photo solve includes the pod keys, which fit at 1.7 px or better; that confirms the pod tilt and height. Front and rear maker elevations were also compared and match in layout.

Still different:
- the block under the mixer reads as a dark box in our 3/4 render; in the maker render it sits in shadow (its size is backed by the underside photo and the front elevation);
- the browse knob top is about 5 px low in the maker 3/4 view, so the knob may be taller than estimated;
- knob and key heights are estimates (about 17 mm for knobs, read off the front elevation);
- the deck plates are a little darker than in the maker render, and the end views are very dark;
- fader caps are at the default positions, not where they sit in the real photo;
- the screen and jog images are generic; whether the jog's bar ring is printed or lit is not confirmed;
- the feet are single-tone cylinders;
- logos are not drawn (deck plates, mixer front, rear, pod and end faces).

## For the engine
What the engine should gain so extra.js is not needed for this family:
- a tilted-slab pod with a rear overhang, instead of the solid wedge;
- a two-tier body: an inset lower base with chamfers, a forward block under one section, and centre pads;
- jog centre graphics (unlit printed rings and segment rings) and angled jog side fins;
- pad light bars;
- prints on tilted pod faces, and pod keys that follow the pod tilt;
- a centre position for 3-position slide switches;
- keys that light only their ring (here done with an `unlit` style word);
- a dark perforated grille material;
- rear legend strips and vents on the base;
- support for drawings with a different x and y scale in `overlay_layout.py` and the solve tools;
- `base_z` support in `solve_camera.py` (points on the pod were passed as xyz by hand).
