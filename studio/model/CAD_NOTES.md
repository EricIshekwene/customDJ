# V2 enclosure fit

All 15 individually named solids passed validation after reopening the exported STEP. None of the 105 distinct pairs share material in the V2 check. The same checker found all 14 reported overlaps in the V1 file.

| Parts tested | Pairs | V1 common volume per pair, mm³ | V2 closest surface gap, mm |
|---|---:|---:|---:|
| Pan and side rails | 2 | 4,313.46 | 0.200 |
| Pan and front or rear sections | 6 | 415.31–498.61 | 0.200 |
| Pan and corner bumpers | 2 | 1.77 | 4.000 |
| Rails and corner bumpers | 2 | 270.89 | 0.950 |
| Front outer sections and bumpers | 2 | 2,208.34 | 0.200 |

## Joint changes

The 3.4 mm thick pan now measures 769.7 × 369.3 mm. It fits between the original rail and wall inner faces with 0.20 mm of nominal clearance at each straight edge. The pan elevation, bottom fillets and plan corner radii stay in place.

Both bumpers keep their original forward limit, width, height and corner radii. The back of each bumper now stops 0.20 mm in front of the front wall. A 7 × 44 mm tongue with 1.5 mm corner radii projects 1.6 mm into a 7.4 × 44.4 mm blind pocket. The 1.8 mm deep pocket leaves 1.8 mm of wall behind it. Its 1.7 mm corner radii leave the same 0.20 mm nominal clearance around the key as at the tip. The tongue is part of the bumper solid.

These changes preserve all part names, enclosure datums, top plate outlines and seams. The new joints are design estimates. They have no measured factory tolerances. A physical assembly would also need attachment design, process tolerances and structural review.

## Reproduce

Use the studio directory and the CadQuery environment. The test used CadQuery 2.8.0. Set BUILD to an output directory to isolate the generated files.

```sh
export BUILD="$(mktemp -d)"
python model/case.py
python model/check_fit.py "$BUILD/Enclosure.step" --csv "$BUILD/fit.csv"
```

The checker uses the STEP file alone. It applies assembly placements and requires exactly one valid, positive-volume solid for each of the 15 expected names. A failed check returns a nonzero exit code. Supplying V1 instead reproduces the earlier failures.

- Exactly 101 V2 pairs have disjoint bounding boxes. The remaining four pairs were tested by computing their common solid volumes. The original audit threshold was 0.001 mm³. All four V2 intersections returned zero volume.
- The CSV distinguishes true boundary distances from conservative lower bounds. The checker measures every reworked joint directly. It also checks the closest unmodified parts against a nominal 0.05 mm minimum with a 0.00001 mm rounding allowance. Top plates still have 0.05 mm of nominal separation above the wall edges.
- The volume test runs before the boundary distance test. Open Cascade's solid distance shortcut reported one right-hand tongue vertex as inside the wall, despite the empty Boolean intersection. The checker measures shell boundaries directly. Six independent longitudinal section lines at X ±379.4 and Z 35.25, 55.75 and 76.25 confirmed the tip at Y −186.85, pocket floor at −186.65 and wall back at −184.85 mm on both sides.

The test covers only the 15 enclosure solids. Blender control meshes, connector internals, alternative modular cases, and the motion path of the exploded view are outside this result.
