# Portable 2-deck standalone DJ system (prime-go-plus) dossier: what we got and what we could not (2026-12-18)

Verdict: every visible control is in the dossier. All 79 top controls were measured on the maker's GO+-specific vector top drawing (quickstart guide v1.1, page 4). The 3D model, built only from the dossier, lines up with the maker's top and 3/4 renders and with a real photo of the unit. The rear panel comes from the GO+ rear vector (quickstart p.9, no Link port). The end vents, seam step and cable clamp are modelled.

## Got
- Manuals: 15 files.
  - GO+ quickstart v1.1: p.4 vector top, p.8 front, p.9 GO+ rear vector.
  - Engine OS user guide v4.0.0 to v5.4.0: p.18 top and p.22 front and rear, all vector; p.105 and p.106 hold the technical data.
  - Original PRIME GO guides and quickstart (sibling).
  - Press release PDF.
- Saved files: 319 in all.
  - 66 web pages, 59 maker images, 95 retailer photos (one 800 px underside photo of a real GO+), 43 other photos, 25 diagrams, 16 internals and spare-part images.
  - 23 more links recorded without files.
- Published specs:
  - size 411 x 274 x 53 mm; weight 3.68 kg / 8.11 lb; shipping 5.11 kg in a 535 x 390 x 169 mm box;
  - 7 in touchscreen; battery up to 4 h, recharge up to 2 h; 19 V 3.42 A DC in, 30 W max;
  - audio figures (guide p.105); network (Wi-Fi; Ethernet only on the original);
  - release 2024-10-17; price $999 / 1,099 EUR / 811 GBP; box contents.
- Top panel: 79 controls.
  - By section: mixer 20, each deck 17, right upper plate 13, left upper plate 11, screen 1.
  - By type: 38 keys, 15 knobs, 8 pads, 5 encoders, 5 meters, 2 jogs, 2 pitch faders, 2 channel faders, 1 crossfader and 1 screen.
  - Position and size: all from the drawing (`drw`). Height: 52 estimated (`est`), 27 from photos (`photo`).
  - 147 printed graphics. Fader and pitch scales, the main-level frame, legends and dot scales are included. The 4 top logos (maker, model, software, Bluetooth) are `brand_mark` zones and are not drawn; the front, rear and end lettering is marked the same way.
- Front: 6 items (1/4 in and 3.5 mm headphone jacks, cue mix, level and aux knobs, SD slot), placed from the maker front render (`photo`).
- Rear: 17 items (XLR and RCA main outs, mono switch, booth TRS, aux RCA, 2 mic combo jacks, USB-B, USB-A, DC in, power, cable clamp, lock slot), from the GO+ rear vector (`drw`).
- Ends: no controls. Each end has 10 diagonal vent slots and a stepped diagonal seam (`end_features`).
- Body:
  - the top face is 52.6 mm above the desk (measured on the front, left and rear renders);
  - six plates: two light upper plates, a black screen glass, two brushed deck plates and the mixer;
  - four 24 x 26 mm square feet (from the underside photo);
  - colours and materials.
- Variant: the original PRIME GO (2020) is recorded in `identity.variants`. Differences:
  - black finish instead of gun-metal grey;
  - it has the rear Ethernet / Link port;
  - older EQ knobs without the white base ring;
  - about 25 % less battery life and no secure boot;
  - MASTER and 1 / 2 legends instead of MAIN and A / B, and no TALKOVER or SLIP prints.
- Templates: 40 in components.json (12 key, 3 encoder, 2 knob, 3 meter, 12 socket, 1 switch, plus pad, jog, pitch fader, channel fader, crossfader, display and terminal).

## Not obtainable
- No teardown, service manual or schematic for the GO or the GO+. No GO+ internal photos, PCB or processor name.
- FCC ID: the GO+ label in the 800 px underside photo seems to read Y4O-JP11, the original's ID, but it cannot be read with certainty. The FCC mirrors answered 403 or a challenge, and apps.fcc.gov answered 503.
- No 3D model of this unit anywhere (Sketchfab, CGTrader, TurboSquid, GrabCAD).
- The underside exists only at 800 px. There is no straight side photo of a real unit.
- No maker figure for fader travel; 45 mm comes from bonedo (`3p`) and the drawing.
- No maker battery capacity. Spare-part data gives 14.8 V 3350 mAh, but that is for the original pack.
- Not measured: feet height (about 1 mm, estimated) and how deep the screen glass sits.
- Most cap heights are estimates.
- Published figures that disagree, all kept side by side:
  - weight 3.68 kg (maker) vs 3.7 kg (Thomann, bonedo);
  - shipping weight 11.27 lb vs 11.13 lb;
  - recharge time 2 h (maker) vs 3 h (bonedo test);
  - Serato: listed on the maker product page, but the maker support article says VirtualDJ only;
  - Bluetooth version: the guide lists both 4.2 and 5.0.

## Checks
The drawing was scaled so its width equals the published 411 mm (1.328292 mm per pt). Published sizes compared with the scaled drawing:

| Part | Drawing | Published | Difference |
| --- | --- | --- | --- |
| Depth | 274.32 mm | 274 mm | +0.12 % |
| Jog (knurl ring) | 80.1 mm | 80 mm (bonedo, 3p) | +0.1 % |
| Fader travel | 45.0 / 45.0 / 44.99 mm | 45 mm (bonedo, 3p) | under 0.1 % |
| LCD window | 151.3 x 94.7 mm | 150.7 x 94.2 mm (7 in 16:10 panel) | +0.4 % |

- The maker top render (zZounds, 7120 x 5061) has a body ratio of 1.5013 against 1.5000. Controls land within about 0.7 mm of the drawing.
  - The render's rim is about 1 mm thinner, its upper plates sit about 1.3 mm further back, and its play-key spacing is 0.6 % smaller. The model follows the drawing.
- The layout was drawn back over three images (`verification/`):
  - the drawing: exact fit;
  - the maker top render: within about 1 mm at panel level;
  - a real Thomann top photo: within about 1 to 2 mm.
- `verification/layout-plain.png` is the layout alone, with no maker image (public).
- EQ ring: a radial profile of the maker top image gives a 15.8 mm white ring around a 13.2 mm knob.

## 3D model (model/)
The page is built from dossier.json with the shared engine and `model/extra.js`. No downloaded model was used and no logos are drawn. The page title is "In the style of a portable 2-deck standalone DJ system".

`extra.js` draws:
- end vent slots with slats and the stepped diagonal seam;
- rear staggered vent holes;
- face screws and the rear cable clamp (bracket, thumbscrew);
- the black screen glass;
- pad light bars;
- lit rings round the auto-loop and browse encoders;
- the jog's knurled rim, inner ring and spun-metal top;
- the four cut-corner browse keys round the browse encoder;
- horizontal brushing on the deck and mixer plates.

Renders are in `model/renders/`: top, front, rear, left, right, hero (dpr 2), and close-ups of the jog, pads and mixer. Comparisons and 50/50 overlays are in `model/comparisons/`. There were no console errors. Cameras (solvePnP with `tools/solve_camera.py`):

| View | Points | Error |
| --- | --- | --- |
| Maker top (zZounds, 1400 px) | 14 | 1.80 px |
| Maker front 3/4 (zZounds hero, 1600 px) | 14 | 3.95 px |
| Real unit front-left 3/4 (Thomann, 800 px) | 10 | 3.51 px |

Fixed after the first comparison:
- the front face and ends were too dark, and the plates too light; recoloured against the maker top and the real photo;
- the EQ white rings were hidden under the knob skirt; they are now visible at 15.8 mm.

Still different:
- Legends use the engine's condensed font. The maker's wide sans legends have the same cap height (about 2 mm) but are about 1.5 times wider.
- The top view shows hard, long knob shadows; the maker render has soft ones.
- The ends render darker than in the real photo (lighting). The real finish has a slight blue cast in the Thomann photo.
- Upper plates are a little lighter than in the maker 3/4 render.
- The screen shows generic content.
- The EQ ring is a flat 0.6 mm ring; the real one is a taller glossy collar.
- Level and mic gain knobs are grey, as in the maker 3/4 render and the real photos; the maker top render shows them dark.
- The browse-key legends and the eject icon (drawn as an up arrow) are approximate.
- The rear vent holes barely show (dark on dark, as in the maker render).
- Cap heights and feet height are estimates.

## For the engine
`extra.js` was needed. The engine should gain:
- end vent slots and stepped end seams;
- wide lit rings round encoders;
- a knurled jog rim and a spun-metal jog top;
- cut-corner (quadrant) keys round an encoder;
- pad light bars;
- plate brushing;
- face screws and a thumbscrew clamp;
- a flush black-glass display option;
- an eject icon;
- a wide legend font option;
- a taller white knob collar for `ring_dia`.
