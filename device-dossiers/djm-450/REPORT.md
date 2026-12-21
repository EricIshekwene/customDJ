# DJM-450 · two-channel mixer

## Measurements and model

The [manufacturer's product page](https://www.pioneerdj.com/en/product/dj-mixers/djm-450/) identifies the two-channel mixer. The quick start guide DRH1395C, page 13, gives maximum dimensions of 230 × 319.5 × 107.9 mm and a mass of 3.2 kg. The released mesh spans 230 × 319.56 × 107.9 mm, including its projecting ground terminal and front jacks. The 0.06 mm depth difference is smaller than the uncertainty of the port relief.

I scaled the outer plate path on page 5 of operating instructions DRI1406B to 230 mm. The resulting worktop is 305 mm deep. The two input channel axes are 70 mm apart. Channel fader caps measure 20.82 × 9.07 mm. The guide shows the faders at the upper end of their 45 mm scales. The model starts them at the midpoint as shown in the overhead product view. The rear sockets use the outer lip on page 4, scaled separately from the narrower shell and mirrored to the top frame. The front jacks use the Bonedo 004 straight-on review photograph.

There are 52 top components, 21 rear fittings and two front jacks. The 37 reusable templates include two filter dials, covered top USB, four meter columns and an effects display. CadQuery generates the slotted mounting study. Blender builds the assembly from the measured dossier and the shared compact mixer profiles. The chassis and caps carry their own artwork. The grouping bars above the rear RCA sockets are printed in the panel material. No maker logo or external model is used.

## Validation

The first angled render check missed the 5 px goal at 5.27 px. I revised the relative heights of the EQ, effect and color knobs after comparing the angled image and review photo. Those two views influenced the revision. The booth image is a separate check on the revised geometry. Errors are root mean square distances at the native image resolution. Each perspective fit used nine anchors and 17 different test locations.

| Local reference | Test points | Calibration | Test error | Goal |
| --- | ---: | ---: | ---: | ---: |
| AlphaTheta support overhead | 10 | Split contours | 1.57 px | <5 px |
| AlphaTheta support angle | 17 | 3.06 px | 3.32 px | <5 px |
| Bonedo 00 review photo | 17 | 6.84 px | 7.95 px | <10 px |
| Bonedo 110 booth photo, supplemental | 17 | 2.54 px | 3.76 px | <10 px |

The top-view 90th percentile error among the ten test points was 0.505 mm. The largest individual error on the first Bonedo photo was 14.43 px at the Beat FX depth knob. The catalog uses the first three rows. The four-view replay checks the private images by their hashes. Keep the source photos, manuals and overlays outside this repository.

The initial Blender build showed repeated R labels underneath the upper RCA sockets. I grouped the labels by input and moved the headings above the lips. I also revised the trim legend gap, color dials, indicator marks, covered USB, exposed fasteners and idle display. All 23 front and rear fittings were reviewed in three views each. The tall grounding post partly hides its own legend at an oblique angle. It reads clearly head-on.

The export maps all 75 controls. All three fader travel checks pass. All ten required key markings passed the print check. The browser engine's interaction test found 30 assigned controls and one screen, no blocked controls, no overlapping footprints and no interaction errors. A mixed-layout test between two CDJ decks also checks that Beat FX depth and beat changes redraw the display.

## Reproducing the checks

From this folder, use Python with PyMuPDF, NumPy, Pillow and OpenCV. Set MODELS to the folder containing the Blender factory export and run the following commands.

```sh
python3 tools/dossier.py
python3 tools/check.py "$MODELS"
```

The first command rebuilds the numeric dossier, template inventory and CSV. The second checks all 52 top components against the vector drawing, including each meter's eleven cells. It then tests the actual GLB against the three registered views in references.json and the additional live booth view in booth.json. Studio's lab/djm-450.test.mjs covers the editable assembly and the display.

## Limits

The printed typography, symbols, slide relief, fader end stops, knob heights, fasteners, connector depths and foot locations include estimates. The display uses the builder's effect bank, target and tempo. Its layout differs from the segmented hardware LCD. The meters begin dark and follow playback. Sweep, color parameter, tap, external send and return, analog source switching and several physical switches have no equivalent playback action. The virtual controller does not model electrical continuity, wiring, internal boards or forces. Validate hardware and mounting holes before fabrication.
