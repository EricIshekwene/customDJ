# Mounted control review

Run from `studio/`. Set `OUT` to the parent directory of `BuilderV3`, `SCR` to a writable scratch directory and `PY` to a Python interpreter with Pillow, NumPy and OpenCV. The camera pass uses a separate Blender Python interpreter `BP` with bpy. The depth and material samplers need a C++17 compiler. The hybrid checks and small screen previews use the project's Node dependencies.

## Produce ten views and numbered sheets

```sh
export SITE="$OUT/BuilderV3"
export VIS="$SCR/review"
OPTICS=1 THREADS=3 METAL=1 "$BP" lab/angles.py ddj-flx4
"$PY" lab/visibility.py ddj-flx4
"$PY" tests/visual/watch.py --site "$SITE" --out "$VIS" --history "$SCR/previous"
"$PY" tests/visual/sheets.py --site "$SITE" --out "$VIS" --number 67 ddj-flx4
```

Omit the assembly ID on the first two commands to run the whole library. Set `OPTICS=1` for a 16-sample rig that moves bright reflections away from the platter displays and gives glass additional transmission bounces. Omit `METAL` for CPU rendering. Rebuild visibility after any camera change.

The watcher runs once by default. Add `--minutes 60` to check every 20 seconds as render workers finish. It requires matching GLB, visibility and view metadata hashes and ten complete views. Each numbered JPEG shows up to 12 mounted controls, in the order of `visibility.json`. Blue corner ticks identify the projected bounds. The index records original image boxes, visible sample counts and source part IDs. Use `--part mixer.smart_cfx` or `--number 67` on a single assembly to extract all ten unannotated crops to `ddj-flx4/crops/067/`. Inspect the visibility count for each direction. Some show only the housing or a neighboring part obscuring the target.

`coverage.json` and `VISUAL.md` report completed and pending assemblies. `measurements.json` and `FINDINGS.md` cover matching peers, printed detail, luminance, rest position offsets and unusually small visible regions. They flag candidates for inspection. Dark custom colors, small printed glyphs, nested parts, perspective and intentional cap offsets can all affect the results. Optional `notes.json` entries use the assembly ID as key and contain `model` (the GLB hash) and `note`. Notes are shown only for the matching revision.

## Compare releases and live controls

```sh
"$PY" tests/visual/deltas.py --out "$VIS" --prior "$SCR/previous" ddj-flx4
"$PY" tests/visual/materials.py --site "$SITE" --out "$VIS" --before "$SCR/old-models" ddj-flx4
"$PY" tests/visual/caps.py --site "$SITE" --out "$VIS/uv.json"
"$PY" tests/visual/readouts.py --models "$SITE/models" --out "$VIS/readouts.png"
node tests/visual/fitted.mjs --site "$SITE" --out "$VIS/fitted.json" --proof "$VIS/faces"
node --test tests/instruments.test.mjs tests/legends.test.mjs lab/routing.test.mjs
"$PY" -m unittest discover -s tests/visual -p 'test*.py'
```

`delta.jpg` compares matched views from two numbered sheet sets, tolerating small registration offsets. `material-delta.jpg` independently compares unlit GLB base color and projected geometry. Supply the previous model directory with matching filenames. That path handles uncompressed factory stock GLBs only, excluding the separate Performer pipeline. It uses the nearest opaque face and omits lighting, transmission and emission. Changes are ranked for inspection in the corresponding JSON files.

The UV audit measures printed texture proportions against actual mesh faces. The readout audit compares five dedicated FX and vinyl display textures with identical starting states rendered by the editor's canvas painter. It checks the embedded pixels before lighting or filtering. The hybrid audit instruments the custom plate painter and flags overlapping lettering, repeated captions and controls whose names could not fit. Inspect the key artwork and neighboring groups before interpreting an unplaced caption as missing. Results can vary with font availability.
