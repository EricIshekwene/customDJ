# Preset geometry factory

This directory builds detachable instrument assemblies from the calibrated layouts in `../../device-dossiers`. Inputs are the numeric dossiers, the evidence-backed overrides in `../inspection/turntable-measures.json` and code in this tree. It requires no reference images, manuals, downloaded meshes, network access or vendor graphics. The geometry library in `../model` supplies common turned solids, cap profiles and connector designs. The Performer shipped by the studio comes from the separate V2 build. Its parallel factory output is for regression coverage.

## Rebuild

Use Node 22 or newer on PATH and the two existing V2 Python environments. The verified setup used Python 3.13, CadQuery 2.8.0 in `cad`, Blender's Python package `bpy` 5.3.1 plus Pillow 13.0.0 in `bp`, and NumPy 2.5.5 in both. On a fresh checkout these environments can be created locally from this directory.

```bash
export SCR="$PWD/.build/env"
export FACTORY_OUT="$PWD/.build"
python3.13 -m venv "$SCR/cad"
python3.13 -m venv "$SCR/bp"
"$SCR/cad/bin/python" -m pip install cadquery==2.8.0 numpy==2.5.5
"$SCR/bp/bin/python" -m pip install bpy==5.3.1 Pillow==13.0.0 numpy==2.5.5
```

For existing environments export `SCR` as the absolute directory containing `cad` and `bp`, or export `CAD` and `BP` as the two Python executable paths. Use an absolute `FACTORY_OUT` for generated files. By default the font comes from the macOS supplemental Arial Narrow Bold installation. Set `FACTORY_FONT` to a local condensed TrueType font on other platforms. Different fonts will change the artwork and checksums.

```bash
./build.sh rane-four cdj-3000 djm-s11
./build.sh
```

The first command builds just three devices. Omitting IDs builds every dossier. The script stops on any unsuccessful stage. Use `BLENDS=1` to preserve packed Blender projects for every device. The default keeps those listed in `datum.PRIMARY`. Use `PREVIEWS=0` to skip thumbnails.

## Stages

1. `mill.py` makes a CadQuery top plate, tessellates it and exports a separate slotted mounting study. `headshell.py` machines cartridge slots and lightening holes for the five turntables whose dossiers include a headshell. Each STEP file is reopened and checked for a single valid solid.
2. `forge.py` assembles the blank, housing, fixtures and independent controls in Blender. `ink.py` generates markings, `housings.py` handles deck slopes and raised display planes, and `arms.py` follows the recorded arm centerlines. `four.py` and `club.py` contain the measured device-specific details for the Four, CDJ-3000 and DJM-S11. `rims.py` builds grip patterns, motorized platter stacks, deck lighting and passive center artwork. `surfaces.py` builds diffuser inserts, meter lenses, FX windows and device-specific buttons.
3. `validate.py` reads each released GLB directly, checks embedded images, the root scale, control IDs, axis alignment of the slider centers, cap positions, moving platters, display meshes and select device-specific details. It uses `../inspection/geometry.py` to read actual vertices. A full run writes `assembly-checks.csv`. It also checks the rotating diameter and upper envelope of every wheel using vertices from the final glTF. Those measurements go to `wheel-audit.json`. The Four check also writes `rotor-dimensions.json` using every rotor vertex, including all four rows of grip dots.
4. `preview.py` imports the released GLB into a clean Blender scene, fits an orthographic camera and renders a 768 × 512 Cycles image for the catalog. The V2 Performer has its own thumbnail. `review.py` adds larger stable review views. `FROM_GLB=1` ensures these inspect the release asset, even when a local Blender project exists.

```bash
export BP="$SCR/bp/bin/python" FROM_GLB=1 SAMPLES=12 PIXELS=1200
VIEWS=top,hero,front,rear "$BP" review.py rane-four cdj-3000 djm-s11
VIEWS=transport,jog "$BP" review.py rane-four
VIEWS=cdj,hood "$BP" review.py cdj-3000
VIEWS=paddle,meter "$BP" review.py djm-s11
VIEWS=bearing,headshell,lamp "$BP" review.py plx-1000
VIEWS=wheel "$BP" review.py ddj-flx10 ddj-grv6 prime-4-plus traktor-s4-mk3
"$BP" rotor.py --all
```

The output tree contains `build/<id>/` for STEP studies, intermediate meshes and optional packed Blender files, `dist/<id>.glb` and `dist/<id>.json` for assemblies, `preview/<id>.jpg` for catalog renders and `check/` for review renders. Keep checkpoints under a distinct output path before revising an assembly. When validating a single changed model, run `validate.py` again without IDs to refresh the full CSV.

## Assembly contract

The glTF world unit is a metre. The only root, `Instrument`, scales local millimetres by 0.001. Its children are `Chassis` and one object per original control ID. The top datum is centered horizontally. X points right, Y up and Z toward the DJ. Source layout coordinates increase right and toward the DJ, measured from the top left. Front and rear face heights in the dossier are relative to the desk.

| Node | Purpose |
| --- | --- |
| `Chassis/Plate` | CAD blank with a generated `Silkscreen • Plate` material |
| `<control-id>` | Detachable parent with original section, role and mounting surface |
| `Cap:<id>` | Sliding cap under a fixed parent at the midpoint of the opening |
| `Rotor:<id>` | Revolving surface with stationary lens and bezel outside the rotor |
| `Pixels:<id>` | UV-mapped screen for live content in the browser |
| `FX rocker…` | Moving lever with independent stationary housing |
| `LED.mixer.<bank>.<col>.<i>` | Meter segments indexed from bottom to top |
| `Lamp:deck.stylus_light` | Sliding lamp post with `travelMm`, `raised` and `switch` extras on PLX-1000 and SL-1200GR2 |

The S11 has nine segments in each of four columns, in order `ch1_meter.0`, `main_meter.0`, `main_meter.1`, `ch2_meter.0`. The Four has four separate 22.4 × 5.6 mm OLED areas per pad strip. Each uses a quarter of the combined 512 × 32 texture. Its single FX OLED is 128 × 32. The CDJ and S11 preview textures use peak envelopes from the local demo tracks generated by the web application's DeckEngine through `standby.mjs`. They are stills. Interactive behavior depends on the separate runtime and its role assignments.

On the PLX-1000 and SL-1200GR2 the lamp post's local Y ranges from zero when down to the value of `travelMm` when raised. The switch ID points to the neighboring pushbutton. Deck keys and segmented FX banks are separate objects. A meter row, FX legend or track graphic visible in the exported GLB is a modeled physical surface. It becomes interactive when the browser wires it to an audio or control signal.

## How the wheel profiles differ

| Group | Construction |
| --- | --- |
| DDJ-FLX10 and GRV6 | Twenty-four rounded finger pads conform to the rim elevation at their own radii. The underside profile and the visible outline use separate measurements. |
| NS4FX and Mixtrack | Twenty-seven pressed scallops, a thin machined ring and either a segmented red center display or a printed double needle and tick band |
| One, One MKII, System One, Twelve MKII and Inpulse T7 | The drum, slipmat, grooved control disc, cue line, spindle and release puck where present revolve as one assembly. The T7 has triangular strobe marks and a printed center label. |
| Prime, SC Live and SC6000 | Shaped side fins, model-specific trim and grooving. GO Plus uses a short knurled metal wheel. Live 2 has a printed center. |
| Traktor | Slanted rim knurling, a procedural brushed finish, segmented light guides if present and a different contoured rim on MX2 |
| OMNIS-DUO | Diamond cuts on the blue cone, a small lit ring and navy molded buttons with distinct one-ended beat keys |
| Turntables | Arm centerlines, plinths, weight rings, anti-skate dials and separate metal headshell studies where supported by the dossier |

## Evidence and remaining limits

- The 62 original factory GLBs include 7,402 detachable component roots. The assembly audit measures export fidelity relative to the dossier. A tiny coordinate delta does not establish the accuracy of the underlying measurement against hardware. See the independent inspection reports for visual fit.
- Both Four rotors use the published 215.9 mm moving diameter. The catalog keeps the 216.4 mm photographic footprint, allowing 0.25 mm per side. The grip dots fit inside a 207.995 mm envelope. Both pad banks show the same Hot Cue mode visible in an alternate maker view. Other backlight states vary in use.
- The radial and height checks allow 0.10 mm over or under the target envelope for foil edges, strobe trim and shallow record grooves. The spindle or slipmat may be the highest point. The Four has a separate check at 0.001 mm against its published moving diameter.
- The anti-skate tops on the SL-1200MK7, SL-1200GR2 and AT-LP140XP are respectively 20.05, 20.05 and 19.54 mm above the deck. The calibrated plinth heights are 15.0, 15.5 and 14.44 mm. The two Technics models also use a second measurement of the speed buttons. The MK7 anti-skate center is at x = 416.9 mm from the rear drawing. See the shared turntable measurements for drawing pages, scale calculations and image hashes.
- On the NS4FX, the nominal 100 mm pitch travel exceeded the 95.39 mm opening in the manual illustration. In the private 1200 × 750 top image the 597 mm case spans 902 pixels. The openings at columns 430–431 and 1021–1022 both span rows 271–432 inclusive. This gives 107.22 mm, with about 1.3 mm of uncertainty. The slot midpoint and original cap pose are preserved.
- Static Roland DJ-808 and Traktor S4 MK3 caps retain the illustrated end positions. The corresponding nominal stroke limits differ by 1.20 and 1.05 mm. The catalog records the offsets separately and clamps the interactive home positions.
- The trip from loose parts to a usable visual model relies on shared profiles and estimates where dimensions are missing. Examples include unseen enclosure walls, ports, cap heights, microscopic surface texture, underside details and many switches. The speaker grille pattern is procedural artwork. Some legends are omitted. The RP-8000 has an exposed tonearm coupling in its source layout. Stylus and cartridge detail on the PLX-1000 and AT-LP140XP follows their pictured mounted state.
- Mounting studies are for fit review only. The browser assembly keeps the blank uncut so edited layouts can remove and relocate controls cleanly. Clearances for shafts, electronics, wiring and service access need separate mechanical validation before any manufacturing use.
