# Model inspection

This directory checks the exported Blender meshes against the local device catalogue and a private image library. It also builds the revised Performer in an isolated directory. All coordinates are in millimetres. Printed decimal precision does not indicate production tolerance.

## Run

Run from studio/inspection with Python 3.11 or newer. The reference run used NumPy 2.5.5 and OpenCV 5.1.0. Set MODELS to the directory of donor GLBs, TWIN to the V3 Performer GLB and OUT to a private scratch path. The default image library is ~/code/gear-builder-assets/dossiers. Pass --raw to use another local directory.

```sh
python -m unittest -v test_inspection.py
python grade.py --models "$MODELS" --revised-performer "$TWIN" --out "$OUT/inspection" --remeasure
python grade.py --models "$MODELS" --revised-performer "$TWIN" --out "$OUT/core" --strict rane-four rane-performer
```

Use a separate output directory for subset checks. The full release report needs a full inventory run. The optional --overlays directory must live outside the repository and the published report. Its files contain private source material. Never distribute or commit these overlays. The default command fails on structural errors. Use --strict to fail also on incomplete evidence or a missed target.

- index.json is the compact, keyed summary for the builder. REPORT.md and summary.csv list every model. REVIEW.md ranks conflicts and names missing views.
- Each device JSON records its source digests, exported GLB digest, dimensions, faders, camera readings and control-level results. residuals.csv distinguishes tests, anchors, unmatched candidates and controls outside a view's scope. ranked.csv lists measured errors. Pixel offsets are observation minus projection.
- Run --remeasure to regenerate automatically obtained camera landmarks and compare them with the saved coordinates. The independent top check always reopens the source. Missing images, changed digests and incomplete registrations keep affected views out of the pass count.
- The completed grade checks appearance at selected landmarks. A passing model may still have approximated materials, artwork, motion, gaps, switch heights, or internals. It does not provide manufacturing clearance or electrical verification.

## Evidence

The five catalogue surfaces are compared against unique nodes in the active GLB scene. Geometry reads binary positions, composes transforms in scene order and measures each subtree including child meshes. Cap centers come from the high surface along the local panel normal. Knob indicators, asymmetric caps, perspective and rounded corners limit precision. Fader checks compare the rail mesh, source span, nominal throw and cap pose. Missing travel or a merged opening is reported separately. The NS4FX photo spans 162 pixels at 902 pixels per 597 mm, resolving the shorter guide slot. Nine photographed Roland and S4 end-stop poses remain slightly outside their nominal stroke. The builder clamps their home positions. Four has an explicit benchmark of 187 controls and two 215.9 mm jog envelopes within 1 mm.

Top image searches start at the original dossier's rough position. Compact contours in brightness, edge and saturation layers are filtered by size and aspect ratio. The reconstructed model never directs detection. Width-scaled silhouette edges establish a fixed reference where clear. Otherwise alternating IDs estimate translation and a uniform scale. Test images retain separate scoring IDs. Some turntables and the Scratch use hand-marked centers instead of sparse automatic contours. At least six test points, a 30% span in each panel axis, matching at least 25% of eligible probes and a p90 of at most 1 mm are required. Unmatched controls remain in the report. Search radii exclude large discrepancies and this test alone cannot establish missing parts.

For documented perspective in the Silver Inpulse render and turntable overhead images, a separate camera fit estimates perspective from alternating IDs. The OPUS-QUAD uses its known 5° deck inclination and 14° screen normal, with translation fitted on separate landmarks. The Performer uses independent scales from the bare case outline, reproducing the V2 survey. The original plan score remains beside each revised measurement. Conversion from image pixels to millimetres in perspective views uses the average width scale.

Angled and photographic correspondence labels come from manual landmarks or closed contours located on a rectified copy of the target image. For automatic labels we used affine variants of SIFT features, nearest-neighbour matching and a robust homography. The saved homography provides a search area only. capture.py locates the actual instrument's key or pad contours there, maps the observed centers to native pixels and reserves widely spaced IDs for calibration. These images can still have low coverage or reused product imagery. A pinhole camera with centered principal point and variable focal length is fitted from at least six anchors. At least six other points test that camera. Both calibration and test RMS must stay below 5 pixels for renders or 10 for photos. Missing images and sub-threshold sample counts are withheld. Alternate top images help diagnose the cause of a discrepancy and do not count as additional camera passes.

## V3 Performer

Set V2 to a V2 Twin.glb and TOOLS to the original studio tools directory with cad/bin/python and bp/bin/python. The studio's Node canvas dependency is needed for baked artwork. The rebuild runs CadQuery, a 105-pair enclosure audit, the original artwork renderer, Blender and glTF metre conversion using an isolated source layout. It leaves V2 untouched.

```sh
python grade.py --models "$MODELS" --performer "$V2" --out "$OUT/base" rane-performer
python performer.py "$OUT/base/rane-performer.json" "$OUT/refit.json"
cmp performer-offsets.json "$OUT/refit.json"
python rebuild.py --tools "$TOOLS" --out "$OUT/performer" --renders
python validate_performer.py "$V2" "$OUT/performer/build/Twin.glb" --out "$OUT/validation.json"
```

The fit uses 24 of 36 mirrored key pairs in two renders. Within each pair the right-minus-left residual cancels a common image crop shift. The half-differences have medians of 0.552 and 0.505 mm. We shifted both complete 36-control key banks outward by 0.528 mm. This preserves key spacing. No fader, platter, rotary, display, mixer or I/O center moved. A more flexible fit reduced render error further but increased residuals on real photos, so it was discarded.

Twelve pairs were held out of the fit and a third top image was reserved for validation. Related product renders may originate from the same CGI model. The independent photo tests below use real devices. The full 118-point third-image p90 improved from 0.960 to 0.778 mm. On the 24 reserved buttons and pads it improved from 1.070 to 0.817 mm. Maker angle RMS changed from 1.722 to 1.682 px. The manually marked 15-point lit photo regressed slightly from 2.169 to 2.198 px. Separate 54-point measurements of an unlit photo and that lit photo improved from 1.381 to 1.349 and 1.399 to 1.364 px. These measurements do not establish a physical tolerance. The original Four's 0.53 mm p90 was specific to lit keys and pads on its own source.
