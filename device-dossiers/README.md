# Device dossiers

Everything we could find and measure about a real DJ unit, recorded so the builder can rebuild it one-to-one and so every
part can be picked on its own ("the jog wheel from unit X"). Two capability tests are done:

| Unit | Controls | Accuracy | Main source | Templates |
| --- | --- | --- | --- | --- |
| `rane-four/` | 187 (top 153, front 14, rear 20) | about 1 mm | straight-on maker renders | 48 |
| `reloop-ready/` | 73 (top 63, left end 4, right end 6) | about 0.3 mm | the maker's to-scale vector drawing in the manual | 26 |

Parts are shown in the builder "in the style of" a unit, never as official or affiliated parts.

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
