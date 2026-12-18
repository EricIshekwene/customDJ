# Device dossiers

Everything we could find and measure about a real DJ unit, recorded so the builder can rebuild it one-to-one and so every
part can be picked on its own ("the jog wheel from unit X"). Two capability tests are done:

| Unit | Controls | Accuracy | Main source | Templates |
| --- | --- | --- | --- | --- |
| `rane-four/` | 187 (top 153, front 14, rear 20) | about 1 mm | straight-on maker renders | 48 |
| `reloop-ready/` | 73 (top 63, left end 4, right end 6) | about 0.3 mm | the maker's to-scale vector drawing in the manual | 26 |

Parts are shown in the builder "in the style of" a unit, never as official or affiliated parts.

![Our 3D models of every device with a dossier so far, each built by the shared engine from its dossier.json](media/dossier-models.jpg)

Every model above is our own render, generated from that unit's `dossier.json` by the engine (no downloaded 3D models,
no maker photos). Each unit has more angles in `<unit>/model/renders/` (top, front, rear, sides, close-ups), and
`<unit>/model/index.html` is a viewer you can orbit. Two of them up close:

| | |
|---|---|
| ![Rane Four style model, hero render](rane-four/model/renders/hero.jpg) | ![Reloop Ready style model, hero render](reloop-ready/model/renders/hero.jpg) |
| `rane-four/`, 187 controls to about 1 mm | `reloop-ready/`, 73 controls to about 0.3 mm |

Batch 1 (2026-12-18), ten devices built in parallel with the shared engine below. Each model was checked against real
photos and maker renders from solved cameras (0.3 to 5.5 px reprojection error); the side-by-sides stay private.

| Unit | Controls | Accuracy | Main source | Templates |
| --- | --- | --- | --- | --- |
| `ddj-flx4/` | 88 (top 79, front 1, rear 8) | about 0.3 mm | manual vector drawing p.11 | 35 |
| `ddj-flx10/` | 190 (top 162, front 2, rear 26) | about 0.3 mm | manual vector drawing p.10 | 65 |
| `ddj-rev7/` | 168 (top 125, front 18, rear 25) | about 0.3 mm | manual vector drawings p.12, p.13 | 59 |
| `rane-performer/` | 191 (top 155, front 15, rear 21) | about 0.5 mm | guide vector drawings p.6, 19, 22, 23, joined on the maker top render | 50 |
| `rane-one-mkii/` | 158 (top 116, front 19, rear 23) | about 0.3 mm | guide vector drawings p.6, 13, 14 | 39 |
| `mixtrack-platinum-fx/` | 89 (top 83, front 2, rear 4) | about 0.3 mm | guide vector drawings p.3, p.5 | 37 |
| `inpulse-500/` | 108 (top 94, front 3, rear 11) | about 1 mm | partner top render (manual drawing not to scale) | 30 |
| `sc-live-4/` | 157 (top 137, front 2, rear 18) | about 0.3 mm | guide vector drawing p.23 | 46 |
| `traktor-s4-mk3/` | 185 (top 156, front 8, rear 21) | about 1 mm | manual raster overview p.22 (no vector drawing exists) | 34 |
| `xdj-rx3/` | 173 (top 147, front 2, rear 24) | about 0.3 mm | manual vector drawing p.19 | 70 |

## Every device: the roadmap

`roadmap/ROADMAP.md` lists every device in the controller library (366 to go) in batches of about 10: popular current
controllers first, then the club booth, all-in-ones, more controllers, battle gear, mixers, players, starter units and pad
controllers, then the rest by family. Units that share a parent's chassis are marked "variant" and only need the
differences measured. `METHOD.md` is the step-by-step method each device follows.

## One engine for every model

`engine/` builds the 3D model of any device from its `dossier.json`: body, every top control, face I/O and printed
legends, with no per-device code. Part types and style words are listed in `engine/README.md`; a device that needs an
unusual shape adds a small `model/extra.js`. `tools/` has the shared measuring and checking scripts: vector drawings in
manuals (`pdf_vectors.py`), layout overlays (`overlay_layout.py`), camera solving from known control positions
(`solve_camera.py`), side-by-side and 50/50 comparisons (`compare.py`), and `layout_csv.py`.

## Files

- `SCHEMA.md`: the dossier format (v1.1). Millimetres, origin at the rear-left of the top face, a source and a confidence tag
  on every number (`drw` = measured on the maker's to-scale drawing, `photo`, `pub`, `3p`, `est`).
- `build_components.py`: turns a `dossier.json` into `components.json`, one pickable template per distinct part with its
  measured size, where it sits, and the settings a user may change.
  `python3 -I build_components.py <unit>/dossier.json <unit>/components.json`.
- `<unit>/dossier.json`, `layout-top.csv`, `components.json`, `REPORT.md` (what we got, what could not be found, conflicts).
- `<unit>/model/`: the three.js model generated from the dossier (source, build and screenshot scripts, our own renders).
- `<unit>/model/extra.js`: the few device shapes the engine does not draw yet (platters, screen housings, edge-lit pads).
  Build any unit with `node engine/build.mjs <unit>/dossier.json out.html --extend <unit>/model/extra.js`.
- `<unit>/tools/`: that unit's measuring scripts (they read the private `raw/` folder).
- `reloop-ready/tools/`: measuring the manual's vector drawing (`measure/`, `redraw.py`), building the dossier, layout
  overlays and the pad check, texture and comparison scripts.

## What is not in this repo

The repo is public, so maker photos, manuals, saved web pages, the comparisons and overlays that contain them, and the
textures traced from the maker's manual stay in the private project folder (`.gitignore` blocks them here). To rebuild the
Reloop Ready viewer you need that private `raw/` folder: run `tools/redraw.py` and `tools/make_textures.py` (see their
headers) to make `model/assets/*.png`, then run `npm ci` and `node build.mjs ../dossier.json` in `model/`, which writes
`dist/index.html`. The Rane Four model needs no private files: its textures are drawn
from the dossier at run time.

Fonts: Barlow Condensed, SIL Open Font License (`model/assets/OFL-BarlowCondensed.txt`).
