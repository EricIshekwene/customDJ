# CustomDJ V3 handoff

The builder lives in `studio/` on `customdj-v3`. The code checkpoint for this review is [50ef3c6](https://github.com/EricIshekwene/customDJ/commit/50ef3c6). The original editor lives in `app/`. Performer V1 (`b2dc5d0`) and V2 (`a93f63e`) remain available in history. Keep those baselines intact when comparing changes.

**Start with the PLX-CRSS12 and AT-LP140XP.** Each has two unresolved views. Check the camera fit before moving controls. A wrong camera can shift the entire reference overlay.

## Open the full build

For a fresh checkout, use the [single-preset walkthrough](../README.md#build-one-preset-on-macos). For an existing build, run the following from `studio/`. Set `OUT` to the **parent** of `BuilderV3`. Keep the working release separate from fresh builds.

```bash
npm ci
npm test
export OUT="/absolute/path/to/outputs"
export CAD_PYTHON="/absolute/path/to/cad/bin/python"
npm run serve:v3 -- "$OUT/BuilderV3"
```

Use the exact loopback host shown below. The server checks the request host and the origin for CAD requests. A static HTTP server cannot perform the STEP exports. If someone is already serving the build, use that instance. Set `PORT` to change the port if needed.

| Local destination | What to try |
| --- | --- |
| [Highline](http://127.0.0.1:5393/#highline) | Check both players, the central mixer and the rear panel. |
| [Part picker](http://127.0.0.1:5393/#pick/ddj-flx4) | Start with a blank case, choose a donor, focus on a part and place it. |
| [FLX10 drums key](http://127.0.0.1:5393/inspect.html#ddj-flx10/fx.part_drums) | Compare the key in multiple views. Inspect the lettering at the edge of the cap. |
| [Build review](http://127.0.0.1:5393/progress.html) | Check review coverage and expand a model to investigate its failed criteria. |

Save an editable JSON recipe before exploring a different layout. Favorites live in the current browser profile. Keep the recipe with any exported GLB so a later session can edit the design.

## Where to make changes

| Area | Start here |
| --- | --- |
| Measured positions, dimensions and confidence | [Device dossiers](../device-dossiers/) and [inspection](../studio/inspection/README.md) |
| Blender meshes, CAD openings and cap artwork | [Factory](../studio/factory/README.md), [lettering](../studio/inspection/LETTERING.md) and [transport](../studio/inspection/TRANSPORT.md) |
| Donor catalog, clearance and STEP export | [Catalog compiler](../studio/catalog/build.mjs), [fit checks](../studio/catalog/fit.js) and [export](../studio/catalog/export.mjs) |
| Part identity, swaps, hybrids and picking | [Project logic](../studio/lab/project.js), [example designs](../studio/lab/editions.js) and [part picker](../studio/lab/part-picker.js) |
| Editor, playback and rendered films | [Editor](../studio/lab/main.js), [audio](../studio/live/) and [Blender motion](../studio/motion/shoot.py) |
| Packaging, evidence and release checks | [Packer](../studio/lab/pack.mjs), [evidence](../studio/lab/evidence.mjs) and [phase checks](../studio/lab/check-phases.py) |

## Review baseline

These numbers describe the prepared workspace at the code checkpoint. Recompute them after changes. A source checkout alone cannot regenerate all the private comparisons.

| Question | Result | Local evidence under `BuilderV3/` |
| --- | --- | --- |
| Which donors are selectable? | 85 measured devices, 3,303 templates, 9,673 installed source parts | `checks/picker.json` |
| Which assemblies have recorded inspections? | 85 presets and 9 hybrids, 940 camera views, 1,000 sheets, 11,491 installed parts including reused parts | `angles/index.json` and `checks/phase-review.json` |
| What responds in Play? | 5,182 routed controls across the reviewed assemblies. No routed control was blocked in the recorded checks. | `checks/interactions.json` and `checks/phase-review.json` |
| How closely do the models match references? | 246 of 257 views passed | `checks/index.json` and `checks/residuals.csv` |
| What remains in the catalog? | 271 editable studies using substitute parts and 12 reference entries | `archive/index.json` and `checks/studies.json` |

The eight revised studies have separate evidence for 486 parts on 43 sheets. Their case sizes and jog centers are documented in [deck-starts.json](../studio/inspection/deck-starts.json). These include the DDJ-SB3, two Party Mix variants and five Hercules models. Keep them classified as studies until the controls, mounting and physical detail have independent measurements and a full review. The T10 height remains an estimate.

## Open reference checks

Eleven views across nine devices missed a threshold. The release check permits these known exceptions and rejects regressions below the recorded pass count per model. Compare the individual views as well. A different failed view can leave the total unchanged.

| Device | View and failing measurement | First landmark to inspect |
| --- | --- | --- |
| AT-LP140XP | Top placement and angled render | 45 adapter and quartz key |
| PLX-CRSS12 | Angled render, camera calibration and photo | 33 rpm button and target light |
| PLX-1000 | Angled render and camera calibration | Anti-skating dial |
| RP-8000 MK2 | Angled render and camera calibration | 33 rpm button |
| DJM-900NXS2 | Angled render | Right beat button |
| SL-1200MK7 | Top placement | EP adapter |
| SL-1200GR2 | Top placement | Stylus light |
| XDJ-AZ | Angled render | Channel selector 1 |
| XDJ-XZ | Angled camera calibration | Left pad 5 |

Check the 90th percentile of top placement error against 1 mm. Root mean square image error must stay below 5 pixels for renders and 10 pixels for photos. Use at least six well-spaced points per view. Preserve independent test landmarks when refitting the camera. The listed landmarks identify where to look first. They do not establish the cause.

## Rebuild and verify

1. Read the [assembly review rules](../studio/AGENTS.md) and [preset import sequence](../studio/V3-PLAN.md#adding-another-measured-preset). Preserve a before image. Check source variant, scale and angles before adjusting the dossier.
2. Keep the original photos, manuals and overlays outside Git. Build in an isolated directory under `$SCR/p34/<device-id>`. The packer reads factory GLBs from `$SCR/factory/dist` and the Performer from `$SCR/inspection/performer/build/Twin.glb`. It can reuse files already in the output folder. Verify the model hash before trusting a preview.
3. Keep the lettering in the material on the moving face. Check for a rectangular background, duplicated text, incorrect key height, glare and clipping. Inspect the assembled model in Design and Play. Repeat after swapping the part and exporting the GLB.
4. Capture all ten assembly angles and inspect at least three views per installed part, including affected hybrids. Open each numbered sheet. Record the specific observation and pages with `lab/record-review.py`. Any changed model or sheet invalidates its earlier review.
5. Import reviewed devices using `bash lab/import-reviewed.sh "$id"`. Verify the inventory against the dossier. Rebuild the evidence and run the release checks below. Retain open failures in the handoff.

Run from `studio/` with the prepared environments. `SCR` holds generated geometry and inspection inputs. `PY` runs the inspection scripts, `BP` runs Blender, and `CAD_PYTHON` runs CadQuery. `RAW_ROOT` can point to the private dossier directory for a source audit. Never commit these environments or their private inputs.

```bash
# Validate existing packaged assets and refresh checks/phase-review.json.
npm test
"$PY" lab/check-phases.py

# After changing models or the builder, regenerate the package and reports.
# This writes to OUT. Use a working copy of the prepared build for experiments.
bash lab/verify-release.sh
```

The checkpoint passed 230 Node tests. A passing test suite cannot confirm the visual appearance of any part. Use the numbered sheets for that. Physical fit, cap travel, wiring, electrical behavior and production tolerances still need independent validation. The STEP files are mounting studies.

## Updating the README media

Use only original renders. The two 1280 × 720 H.264 films come from `BuilderV3/motion/`. The stills come from `BuilderV3/progress/`. Keep the preview and source video in sync. From the repository root, regenerate one looping preview with FFmpeg.

```bash
name=performer  # or four
ffmpeg -i "docs/media/$name.mp4" -filter_complex \
  "[0:v]fps=10,scale=416:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" \
  -loop 0 -y "docs/media/$name.gif"
```

Review both the full clip and the cropped details before publishing. Stage individual files from `docs/media/`. Keep the generated site, private sources and comparison overlays local.
