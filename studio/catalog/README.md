# V3 component catalog and concept CAD

## Local inventory

The compiler reads every dossier with a matching components file in the local project. The build contains 62 devices, 2,574 unique component templates and 7,402 named placements. The browser indexes 2,604 variants by template and face because some templates occur on several faces. There are 6,033 top, 334 front, 1,008 rear, 15 left and 12 right placements.

The separate V1 library in `app/src/core/library/data.json` holds 369 market references. Its 12 hidden entries, 60 hand-laid layouts and 297 other visible layouts are separate from these measurements. The historical source counts vary by revision. Applying that checkout's module expansion and parameter de-duplication gives 4,551 visible instances and 2,961 distinct per-device settings. The V3 measured library has no fallback entries from this collection.

Run these commands from `studio` with Node 22.23 or later and the studio packages installed. Keep the sibling `device-dossiers` folder and `app/src/core/pricing/costTable.ts` in place.

```sh
node catalog/build.mjs dist/catalog.json
node --test catalog/*.test.mjs
```

## Coordinates and provenance

The JSON has schema 1. All lengths are millimetres. Device width and depth measure the working top surface, and height runs from desk to top. Full published dimensions in `published` may include raised displays or protruding connectors. For an array of conflicting values the compiler prefers the first maker-published value, stores the other numeric possibilities under `published.alternatives` and preserves its evidence tag.

Part IDs are unique within a device. The pair of `device` and `id` identifies the exact original part. `template` groups repeated controls. `name`, `type`, `style`, `face`, `section`, `shape` and optional legends describe the intended usage. A saved design references source IDs and keeps the destination's playback role during a swap.

- Top x runs right and y runs toward the DJ from the rear left. Top z is zero. Other faces use z relative to the top surface, so vertical controls have negative z. Rear x stays in the unit frame.
- Width and depth are the cap footprint. For a vertical panel, depth is the vertical extent. Height is the panel-normal projection. An unknown projection uses 0 with an estimate flag. Some meter footprints derive from segment counts and pitch. Three missing PLX-CRSS12 lever, clamp and rest outlines use PLX-1000 analogues with explicit estimate flags.
- Fader positions are slot centers. Home is 0 at the left or rear stop and 1 at the right or front stop. Source X and Y retain the original cap position, even when the pose lies beyond the stated stroke. Unverified travel uses an estimate tag. Missing travel uses the source slot length as a conservative bound. The signed `homeDelta` in mm is the photographed or drawn cap center minus its travel-limited position. Five DJ-808 faders have a −1.20 mm offset and four S4 Mk3 faders have a −1.05 mm offset. Both retain the nominal 45 mm stroke and measured visual positions.
- The NS4FX guide gives two 95.39 mm slots with 100 mm nominal travel. The maker top image measures 162 px for each slot across a 902 px body. At 597 mm full width this gives 107.22 mm, with ±1.3 mm photo uncertainty. The catalog preserves the guide value in `guideSlotLength`, uses `slotSource: photo` and preserves the original slot centers.
- Confidence tags retain the dossier's measured, published or inferred status and applicable tolerance fields. Explicit holes and swept paths remain separate. Performer uses the same survey and profile overrides as the V2 Blender master in `model/common.py`.
- Device photos, manual pages, raw overlays and source URLs are excluded from the compiled data.

## Layout checks

`checkLayout(compiled)` validates edits against each placement's original geometry. `checkLayout(device, nextParts)` does the same for a raw catalog device and a candidate placement list. `checkSwap(compiled, targetID, donor)` limits issues to the selected control. Issues include severity, code, display message and involved IDs. A result marked `ok` has no new blocking layout issue. It provides no physical compatibility guarantee.

The footprint includes skirts, known openings, slot and cap travel. Circles are checked against circles and axis-aligned rectangles by signed distance. Other shapes use bounding boxes. The fit check works on individual faces and has no hidden-volume or multi-plane collision solver. Inherited overlap inside one stock instrument or one unedited translated group does not block unrelated edits. The group's pair must still come from the same original device, preserve two distinct IDs and retain its relative offsets within 0.02 mm. A tilted display may project onto other controls. Unresolved apertures are reported separately.

`nearestFree(device, part, x, y)` returns a nearby checked top position. New placements should have a fresh ID. It prefers a 1 mm gap, then tries zero margin. It samples candidate tangencies and an expanding grid. A null result means this search found no placement. Check a final build separately after a move.

## Cost scope

`estimate(compiled)` in `price.js` uses the project's USD small-batch worksheet version 0.2.0 dated 2026-12-17. The output includes itemized cost lines, assembly and parts subtotals, the original planning margin of 1.85, and a rounded low and high band of 0.88 and 1.18 times the midpoint. See `knowledge/07-pricing-and-costs.md` in the full repository for the background.

- Baseline materials are an ABS body and steel faceplate. Callers can supply worksheet material keys in `materials.body` and `materials.faceplate`. Changing a visual paint swatch does not change the physical material.
- Type, style and recorded dimensions determine part proxies. Motor and display evidence can add to a jog's interpolated diameter cost. Faders use carbon by default, with a contactless proxy when metadata identifies a magnetic or contactless model. Fitting, calibration, testing, packaging and board costs come from the worksheet.
- The optional interface assumes basic two-output audio where analog connectors are recorded. The compute allowance follows the player or standalone preset category. A custom panel with no configured ports lacks those allowances. Additional hardware, engineering and optional finishes may add cost.
- 126 of the 7,402 source placements lacked a cost analogue in this build. The estimate lists the unpriced IDs. These omissions, tooling, moulds, certification, taxes, duty, shipping and software licensing are excluded. The result is an indicative per-unit scenario for approximately 100 units. It cannot establish an order price or supplier availability.

## STEP design study

The Node wrapper validates a saved V3 JSON recipe, compiles it against the local catalog and checks the layout. The top openings come from the browser's shared `lab/plate.js`. The adapter hands fixed numeric geometry to the CadQuery process without executing uploaded code. Example commands from `studio` follow.

```sh
export CAD_PYTHON="$PWD/.build/cad/bin/python"
node catalog/export.mjs --recipe design.json --output study.step --report study.json
node catalog/export.mjs < design.json > study.step
node catalog/export.mjs --recipe rig.json --output rig.step --auxiliary displays.step --report rig.report.json
node catalog/export.mjs --display < rig.json > displays.step
node catalog/export.mjs --recipe rig-io.json --output rig.step --vertical walls.step --auxiliary displays.step
node catalog/export.mjs --walls < rig-io.json > walls.step
CAD_PYTHON="$CAD_PYTHON" node --test catalog/*.test.mjs
CAD_ALL=1 CAD_PYTHON="$CAD_PYTHON" node --test catalog/cad.test.mjs
```

The interpreter needs CadQuery 2.8.0. With no file arguments the recipe goes to stdin, the STEP stream goes to stdout and diagnostics go to stderr. Invalid designs return nonzero. The report includes cutout locations, inferred sizes, omitted controls, layout warnings and independent reimport checks. The STEP axes start at the center of the desk footprint, +X right, +Y rear, +Z up.

A 1.6 mm pierced top plate sits above a pan, rails, front and rear walls and four tapered feet with recessed washers. Across 14 named solids all 91 pairs are checked for shared material. The exporter reads its STEP file back, compares volumes, validates body extents and checks every top opening's center and extents within 0.001 mm of the generated plan. This is a numerical round trip. The tolerance does not describe measurement accuracy.

Use `--auxiliary path.step` for a design with raised display plates. This saves the main chassis and the separate display file. Use `--display` to return just the display file. If there are multiple display plates, the exporter lays them flat side by side with 10 mm gaps. The report records each plate's projected rear, front, left edge and angle. The ten housing profiles come from the factory study and cover original and grouped panels with their displays still in place. A single added donor screen stays on the main plate.

## Opening evidence and verification

Each top placement contributes one or more holes, shares a host, or appears in `skippedTop`. Each plate has its own `holes`, `shared` and `unresolved` lists. The 0.4 mm edge and 0.08 mm opening clearances are unchanged. Exact arcs resolve cases where only the rectangular bounding boxes intersected.

- A recorded cut uses the source opening or slot dimensions. Any inferred profile carries `est: true`. These include active display areas, combined carrier outlines and individual LED apertures. A measured active region or cap size still needs a separate machining allowance.
- Five LED meter placements use 68 individual emitter openings. One placement ID may appear several times in `holes`. The planner accepts an entire array or reports that placement as unresolved.
- Grouped parts keep their source relationships when unchanged and translated together. The 95 shared controls include 60 tonearm accessories, seven coaxial spindle or clamp parts, four strobe lamps in the power towers, two integrated indicator dots, one illuminated USB surround, 20 curved browse keys and one speed key. Their host and rationale are listed individually. A common estimated carrier represents each encoder and its four curved keys. The speed keys use the drawing's full shared bezel outline. The accessory grouping omits individual fasteners and wiring.
- The original pass skipped 132 placements. Of these, 47 now have apertures on separate displays, nine have apertures on the main plates and 76 are shared with their hosts. An additional 19 previously independent openings were reclassified as shared. No stock placement remains unresolved. Custom builds can still require review for skipped openings.

The full sweep covered 62 shells with 868 named solids and ten detached display plates. All 5,642 enclosure body pairs passed. Of 6,033 top placements, 5,938 own at least one aperture and 95 share a host. All 6,001 openings matched their generated plans after STEP reimport. Main plates account for 2,982 recorded and 2,919 estimated cuts. Display plates account for another 27 recorded and 73 estimated cuts.

| Study | Top controls | Main recorded | Main inferred | Display recorded | Display inferred | Shared controls |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Four | 153 | 7 | 146 | 0 | 0 | 0 |
| Performer | 155 | 7 | 148 | 0 | 0 | 0 |
| FLX4 | 79 | 58 | 21 | 0 | 0 | 0 |
| CDJ | 61 | 28 | 19 | 6 | 7 | 1 |
| CDJ / S11 / CDJ | 205 | 115 | 62 | 12 | 14 | 2 |

## Vertical controls and wall CAD

Custom builds can move or add a vertical donor on its source face. Store chassis coordinates in the recipe. Front and rear controls use chassis X. Left and right controls use chassis Y. All four use negative Z below the top surface. Use `nearestFree(build, donor, u, z)` to propose a position in chassis coordinates. It returns `{x,y,z}` or null. The top API still accepts X and Y and returns `{x,y}`. Keep the donor ID distinct from existing placements when searching for a new position.

- `wallFrame(build,face)` in `walls.js` describes a face, including an empty one. `wallPoint(frame,p)` gives an outside-view drawing position from upper left. Rear and right drawings are mirrored. `wallPosition(build,face,u,z)` sets a position given chassis U and Z.
- `verticalPanels(build)` in `panels.js` returns all faces with controls and uses the same hole, shared and unresolved arrays as the top planner. Reports include these under `vertical`. Shaft, inlet and visible plug profiles are estimates. Flanges count in placement clearance where the source specifies their dimensions. The standard shell leaves 4.7 mm per side for rails and seams and 1.8 mm for the top and its seam. It also reserves 10 mm foot height and 2.2 mm for the pan and its seam. The planner protects wall edge radii and applies the same 0.4 mm remaining edge clearance and 0.08 mm opening gap as the top.
- The main STEP pierces the walls and rails in place. Reimport checks the center and size of both the outer and inner opening on each wall. `--vertical path.step` also saves flattened copies of the pierced walls. `--walls` returns the flattened copies alone. These use the same geometry as the assembled shell, with 2 mm front and rear walls and 4.5 mm side rails.
- Of 1,369 vertical placements across 62 presets, 1,229 passed the shell study. Four use recorded hole dimensions and 1,225 are inferred. The 140 omissions across 26 presets comprise 137 outside the modular wall clearances and three without a supported attachment pattern. The original coordinates stay intact. `omittedOffPanel` lists each excluded ID, and the corresponding face has a reason in `unresolved`. All 1,366 supported vertical parts fit individually in a 480 × 240 × 72 mm custom chassis during tests.
- The Four and Performer studies include all 34 and 36 vertical placements respectively. The two-player custom example with 26 vertical parts has 177 main, 26 raised display and 26 wall apertures, plus two indicator surrounds sharing their ports. The 60 detached wall files contain 109 duplicate wall solids in total.

The enclosure is a rectangular design study. It excludes actual chassis bevels and profile changes, hinge and mounting hardware, PCB supports and control bodies. Display plates flatten the display and browse wing into one rectangle. RX3 uses a 2 mm extension beyond the wing keys. The STEP model uses true arcs and the browser approximates them. Review the report alongside any CAD model. Further measurement and mechanical design are required before fabrication.

### Rear-elevation dial measurements

The anti-skating dial heights for SL-1200MK7, SL-1200GR2 and AT-LP140XP follow the same rear elevation measurements as the factory model. Their tops are 20.05, 20.05 and 19.54 mm above the deck. Their plinths are 15.0, 15.5 and 14.44 mm. Subtract the plinth height for the exposed cap. The original estimates remain in `originalHeight`, with the source manual page in `elevationPage`. The MK7 dial X coordinate is 416.9 mm from the left edge using the rear drawing. Its photo-derived Y coordinate remains 92.9 mm.

The same local survey in `inspection/turntable-measures.json` provides the 33 and 45 speed key centers, cap sizes and LEDs on both Technics decks. Cap dimensions and positions use photo evidence with a 0.7 mm uncertainty. The shared speed bezel study stays separate from cap measurements.

The XDJ-AZ dimensions drawing addendum on page 1 gives 2 mm for all sixteen performance pads and 1.5 mm for the cue and play button faces, with a 2 mm outer ring. These heights are measured from the local top face. The separate ring height lives in `rimHeight`.
