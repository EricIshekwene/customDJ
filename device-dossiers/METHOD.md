# How one device dossier and model is made (batch method, v1, 2026-12-18)

The bar is the Rane Four and the Reloop Ready (`rane-four/`, `reloop-ready/`): a full dossier, every top control placed
to about 1 mm or better, every part a pickable template with editable settings, an interactive 3D model, our render
side by side with real photos, and a plain list of what could not be found. Read `SCHEMA.md`, `engine/README.md`,
`reloop-ready/dossier.json`, `reloop-ready/REPORT.md` and `reloop-ready/raw/NOT-FOUND.md` before starting.

Folder: `device-dossiers/<id>/` with `raw/` (downloaded on Eric's Mac, private), `dossier.json`, `components.json`,
`layout-top.csv`, `REPORT.md`, `verification/`, `tools/` (device-only scripts), `work/` (private scratch), `model/`.

## 1. Inventory
- `raw/sources.json` lists every saved file. Look at every image of the top, the faces and the underside.
- Find vector drawings: `python3 -I ../tools/pdf_vectors.py scan raw/manuals/*.pdf raw/diagrams/*.pdf`. A page with
  hundreds or thousands of paths and few images is usually a to-scale vector drawing.

## 2. Measure the top
Pick the best source and say which in the report:
1. **Vector manual drawing (tag `drw`, about 0.3 mm).** `pdf_vectors.py dump <pdf> <page> work/pN.json --png work/pN.png`.
   Find the body outline, scale it so one published size matches (width or depth), then read every control from its
   paths: circles for knobs, encoders and round keys; rounded rects for keys and pads; long thin rects for fader slots;
   printed scales; text spans for legends. Check the scale against two or three other published sizes (jog diameter,
   fader travel, pad size). Not every line drawing is to scale: if the checks disagree by more than 1 %, fall back.
2. **Straight-on top render (tag `photo`, about 1 mm).** The maker top view or the software partner's top-down-flat
   render. Scale so the body width equals the published width. Find lit keys and pads by colour threshold, knobs by circle
   fit (OpenCV HoughCircles), slots by dark runs; read the rest off a 10 mm grid drawn on the image.
3. Otherwise a near-top real photo with its perspective removed from the 4 body corners (tag `photo`, wider tolerance).
Draw the layout back over every source (`../tools/overlay_layout.py`) and correct until it sits on the controls. Save the
overlay images in `verification/` (they contain maker images: keep them out of the repo, except plain layout drawings).

## 3. Everything else in the dossier
- Faces: every socket, switch and knob on the front, rear and ends with `x`/`y` and `z`, size and style (manual
  drawings, maker face renders). Heights above the desk from side drawings or front/rear renders.
- Body: published vs measured size (published sizes often include knobs, bumpers, feet: record the conflict, never force
  it), corner radius, top tilt or wedge profile, modules, seams, cheeks, feet (count, size, centres from the underside
  photo), materials and colours sampled from real photos (not CGI).
- Specs (full table), io, internals (part numbers, teardowns, FCC photos), models_3d (exact model or null, nearest,
  technique refs), reference_files, reference_links, gaps.
- Tag every value (`pub`, `3p`, `drw`, `photo`, `est`, `mem`) with its `src`. Check every third-party number against the
  saved page text in `raw/pages/`; drop anything that is not there.
- Controls follow SCHEMA.md. Use the engine's type and style words (`engine/README.md`) so the model draws them right.
  Add `body.engine` hints when the shell is not a plain box (top tilt, profile, cheeks, top plate, colours).
- `python3 -I ../build_components.py dossier.json components.json` (templates) and
  `python3 -I ../tools/layout_csv.py dossier.json layout-top.csv`.

## 4. Model
- `node ../engine/build.mjs dossier.json model/index.html --title "In the style of a <kind of device>"` (no brand or
  model names in the page). If the engine lacks a shape, write `model/extra.js` and pass `--extend model/extra.js`;
  do not edit the shared engine or tools (report what you needed instead).
- Renders with `node ../engine/shoot.mjs model/index.html '[...]'` into `model/renders/`: top, front, rear, left, right,
  hero, and close-ups of the jog, the pads and the mixer.

## 5. Prove the likeness
- For at least three reference images (the maker top view, a maker 3/4 view, a real photo; more if they exist), mark 6+
  known points (control centres or top corners) and solve the camera: `python3 -I ../tools/solve_camera.py dossier.json
  work/cam-<name>.json`. Aim for under 5 px reprojection error on renders and under 10 px on photos.
- `python3 -I ../tools/compare.py work/compare.json` writes side-by-side and 50/50 overlays into `model/comparisons/`
  (private). Look at them. Fix the dossier (positions, sizes, colours, cap shapes, jog look, body shape) until parts line
  up and the model reads as the real unit at a glance. Note every remaining difference in the report.

## 6. Report
- `REPORT.md` in the Reloop Ready format: Got / Not obtainable / Checks / 3D model / still different.
- `raw/NOT-FOUND.md`: add what you looked for in the files and did not find.
- Return a short summary: controls placed and how (drw/photo), checks, reprojection errors, templates, gaps.

## Rules
- Reference photos, manuals, logos and anything traced from them stay private (`raw/`, `work/`, `verification/` photo
  overlays, `model/comparisons/`). The repo gets dossier.json, components.json, layout-top.csv, REPORT.md, model code,
  our own renders and plain layout drawings only.
- Never draw a maker or partner logo; mark `brand_mark` zones. No brand names in the model page.
- Never import a downloaded 3D model. The cloud cannot download from maker sites: work from `raw/`. Reading a page's text
  with WebFetch to check a fact is fine; record it in sources.
- Files under `/mnt/project-files` are on a network mount: keep node_modules and big scratch in `/home/user` or `/tmp`.
