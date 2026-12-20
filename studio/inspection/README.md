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

### Additional camera checks

All 62 instruments have three registered references, including 27 views where the initial automatic search had too few usable landmarks. The new measurements combine direct labels, additional rectified images and other photographs selected from the local collection. Each score comes from the original image resolution. A source cropped to 1,024 pixels for labeling is mapped back through its saved scale and vertical offset. The S3 photograph has the measured 0.985 vertical pixel aspect from its device report. Sparse horizontal turntables can include tangent intersections of outer plate edges as camera anchors. These come from the exported plate corners and never count as tested controls.

The initial complete run produced 15 failed views on 12 devices. Their original camera and model records are in review-baseline.json. The follow-up examined all 12 angled images in full-resolution crops centered on each saved observation. The inspection grid was spaced at 10 native pixels and showed no model projection. Where a sidewall, illuminating ring or coarse click biased the center, the offset to the visible top face is recorded in capFaceOffsetsPx. Each set retains the identical calibration and test labels. The correction is manual, typically uncertain by 1–3 native pixels and more on indistinct chamfers. It was performed after discovering failures and is not a new independent test. The original observations stay in references.json and --remeasure reproduces the automatic stage before applying the saved manual marks. AngleOriginal preserves the unadjusted result on the current mesh. Changes in either direction remain visible in changes.csv.

### Turntable reference conflicts

- The dial and lock on five tonearms use h as total height above the plate. The earlier build counted base_z twice. The PLX-1000 drawing gives a top deck 89.67 mm above the desk and a dial at 108.0 mm. A 12.1 mm base plus a 6.2 mm dial matches this. In a separate maker rear image, the edge is near row 359, the dial top near row 239 and the scale about 6.65–6.87 pixels per mm. This is compatible with the drawing after perspective correction. The other turntable estimates remain uncertain. Front image magnification changes across the body, and the principal point of a cropped image is unknown.
- PLX-1000 and SL-1200GR2 have raised lamps in the reference renders. The factory now uses the documented 26.6 and 25.5 mm positions. Top measurements on two images of each use the radial highlight pattern of the metal cap. The grader estimates the intersection of highlight lines in a fixed annulus around the hand-marked tip. It withholds the view if the result is unstable. PLX-1000 top RMS changed from 12.064 to 4.518 pixels. SL-1200GR2 top RMS worsened from 3.836 to 4.671 during that step and remains under review for center error.
- The CRSS12 photo is cropped to 3,361 × 2,622 from a 4,032 × 3,024 phone capture. The visible lamp cap is displaced from its black sleeve. The earlier notes call it flush. Its real extension is unclear. A fixed centered pinhole projection leaves a 57.9 pixel lamp residual. The angle agrees much better. We retain both scores and leave the lamp at the maker's 26.9 mm raised position.

### Remaining discrepancies

The LP140XP, PLX-1000, MK7 and GR2 have sparse top observations. With six test landmarks, two misaligned controls can dominate the 90th percentile. In the angled images the dial centers and speed keys remain uncertain even after physical mount corrections. The RP-8000 MK2 has a visible mismatch on speed keys and its shell anchors also miss target. A later independent drawing check below addresses several dial and speed-key discrepancies. The remaining ones are unresolved. The DJM-900NXS2 beat keys, XDJ-AZ cue and XDJ-XZ left pads show oblique discrepancies while the top views pass. One angle does not separate height error from lens, crop and perspective effects. The AZ now uses front and side measurements. The other two cap heights remain estimates.

### Independent elevations

A later pass extracted vector coordinates on the rear elevations in the private manuals. For the turntables the scale is the published plate width divided by its measured span in PDF points. Each reported height is relative to the adjacent top plate. Absolute numbers in the documents and photo calibration are independent evidence. The scans do not establish thousandth-millimetre tolerances.

| Device | Page | Dial top above plate | Model choice |
|---|---:|---:|---|
| MK7 | 8 | 20.053 mm | 20.05 mm. Rear-view X gives 416.894 mm, adopted as 416.9 mm. |
| GR2 | 11 | 20.054 mm | 20.05 mm. X difference of 0.5 mm remains within the image uncertainty. |
| LP140XP | 6 | 19.539 mm | 19.54 mm. The top drawing supplies the existing X. |
| PLX-1000 | 10 | 18.374 mm | 18.3 mm retained. |

The shared turntable-measures.json retains the measured coordinates and the V3 overrides. The MK7 dial's measured X improves the main top, angled and real-photo views. The alternate retailer top regresses from 1.305 to 1.687 mm at p90 with the corrected key positions held fixed. The motor speed keys on MK7 and GR2 also showed short or inconsistent spacing. Hand-identified gradient peaks on four top images locate both sides of each cap. A 0.3 mm shift compensates for approximate outward parallax at the caps' two-millimetre elevation. The deprojected manual plans support widths near 21.4 mm and depths near 6 mm. The uncertainty allowance is 0.7 mm. These observations informed the revision, so the matching images are in-sample. Independent photos retain their original marks.

The AZ addendum is at 1:1 scale. Front and side drawings give 1.987 and 1.988 mm for the performance pads. The central spun transport faces sit at 1.5 mm on both drawings, with a 2.0 mm illuminated lip. The camera checks use the metal center. The model now uses these profiles. Its oblique RMS moved from 7.893 to 7.023 pixels and still exceeds the target.

Run the independent height check with PyMuPDF and the same model directory. It verifies PDF digests, re-reads path endpoints near the measured coordinates, checks GLB heights and compares the eight stored edge pairs with the Technics key positions.

```sh
python elevations.py --models "$MODELS" --out "$OUT/elevations.json"
```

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
## Surface diagnostics

Use the existing Blender Python with Cycles, PyMuPDF, OpenCV, NumPy and Tesseract English. These tests keep camera registration, light rig and color transform fixed for both exported GLBs. Keep the render folders separate.

```sh
export FOUR="$MODELS/rane-four.glb"
python finish.py --four "$FOUR" --twin "$TWIN" --out "$OUT/finish"
mkdir -p "$OUT/base"
for phase in base finish
do
    a="$FOUR"
    b="$TWIN"
    if [ "$phase" = finish ]
    then
        a="$OUT/finish/rane-four.glb"
        b="$OUT/finish/rane-performer.glb"
    fi
    "$TOOLS/bp/bin/python" surface_render.py "$a" "$OUT/$phase/rane-four.png"
    "$TOOLS/bp/bin/python" surface_render.py "$b" "$OUT/$phase/rane-performer.png"
    python surface.py --four "$a" --twin "$b" --renders "$OUT/$phase" --out "$OUT/$phase/surface.json"
done
```

The appearance trial is opt-in. The original and the preview have identical binary chunks, images, nodes, transforms, mesh data and animations. Changes are confined to glTF material declarations and extension names. Reusing the Four's existing UV-mapped RGB diffuser textures preserves their spatial falloff. The Performer pad meshes have no UVs. The uniform emission adjustment cannot recreate the spatial profile. A viewer can supply that gradient using local X/Z positions divided by 13.889 and 10.479 mm respectively. Aim for a brighter center and softer edge using the observed per-pad ranges. Keep those adjustments separate from the canonical models. The two platter surfaces also lack UVs. A directional reflection under moving light needs an appropriate anisotropic shader or lighting environment.

Each surface.json includes these measurements.

- Front and rear profiles use the first continuous body row and the observed case span. Each mixer column uses the median of a 6 mm strip through the highest visible knob. The camera sees the envelope of several overlapping knobs. Small camera tilts affect this measure. The Four's six mixer columns have median source minus mesh heights of −0.21 to −1.11 mm depending on the image. The Performer measures +0.69 and +0.76 mm on its rear images. These images alone do not establish individual cap heights.
- At 2 samples/mm the finish test uses luma Y′ on sRGB code values from 0 to 255. It samples the full image with fixed physical crops and records the 5th, 50th and 95th percentiles. The pad test uses the maximum of absolute X and Y distance normalized by 14 and 10.25 mm. Its center is below 0.25, middle 0.44 to 0.55 and edge 0.72 to 0.84. Each deck's platter is split into 36 angular sectors. Disc radii are 48–85 mm. Fine texture RMS measures the residual after a 1 mm Gaussian blur. These figures depend on color management, lighting and LED states. A product photo does not establish absolute reflectance, light output or surface roughness.
- OCR is a single fixed pass on both decks' SYNC, CUE, ACAPELLA and INSTRUMENTAL legends. At 4 samples/mm Tesseract recognized all eight on each base GLB. At 2 samples/mm it read six on Four and three on Performer. At the same pitch it missed all eight on both compressed product images. OCR is a check on the pipeline's resolution sensitivity. It does not measure human reading accuracy.
- The revised Performer paint layer removes duplicate PARAMETER, PITCH BEND and KEY ADJUST labels. Both decks' six regions in the exported GLB were checked against the corrected artwork at native resolution. A before/after comparison found no image changes outside those six regions in the source print layer.

After both surface checks, compare them and save the numeric report. The two models must use the same camera, test image digests and control envelopes. The command checks the original and preview model digests against the measurement records and verifies the supplied preview bytes.

```sh
python finish.py --out "$OUT/finish" --compare "$OUT/base/surface.json"
```

The initial run is preserved in finish-report.json. Values below are measured sRGB luma codes under this one light rig. The source photos and exports differ in lighting and in the active pad colors. The data used for tuning were reused to assess the effect. These figures describe that setup only.

| Metric | Source | Base | Material trial |
|---|---:|---:|---:|
| Four bare plate median | 45.1 | 60.2 | 45.2 |
| Four pad centers | 203.0 | 168.4 | 195.6 |
| Four pad center to edge drop | 22.6 | 20.3 | 17.4 |
| Four left jog fine texture RMS | 5.76 | 15.1 | 6.93 |
| Four right pitch fader 95th percentile | 250.8 | 189.7 | 158.7 |
| Performer bare plate median | 51.1 | 55.7 | 50.7 |
| Performer pad centers | 221.4 | 163.4 | 184.4 |
| Performer pad center to edge drop | 50.8 | 0 | 0 |
| Performer left disc sector median | 18.1 | 43.1 | 26.1 |
| Performer right disc sector median | 22.1 | 34.1 | 21.5 |

The preview improves the measured plate tone, central pad brightness and Performer disc tone. The Four's anisotropic highlights remain missing. The Four left jog brightness distribution and right pitch fader highlights regress. The Performer pads remain flat and their outer edges are too bright. The two preview files therefore remain separate from the benchmark GLBs. A viewer that overrides materials, uses another light environment or applies another tone curve will give different results.
