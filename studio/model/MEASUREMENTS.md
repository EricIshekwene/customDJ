# Performer control survey

The survey covers 191 positions. The geometry comes from the vector drawings in the local v1.5 user guide. The earlier model supplies names for correspondence. No earlier coordinates enter the measurements.

## Reproduction

Run from this directory in a Python 3.11+ environment with PyMuPDF 1.28.2, numpy and opencv-python-headless. The original files remain in the private reference library.

```sh
raw="$HOME/code/gear-builder-assets/dossiers/rane-performer/raw"
python measure_performer.py "$raw/manuals/performer-user-guide-v1.5.pdf"
python check_centers.py "$raw/photos-official/rane-top-b760c8.jpg"
```

The survey script checks the PDF digest and path counts before using manually identified path indices. It writes positions to `measurements.json` and selected dimensions to `measured_details.json`. V2 also saves the corresponding plan extents in `outlines.json` and guide radii in `record.json`. The second deck reuses the first drawing. Supply `--compare path/to/dossier.json` to compare IDs and positions after computing the survey. All lengths use millimetres. Three decimal places preserve repeatability and do not represent manufacturing tolerances.

## Registration

The face datum is 783.3 × 376.9. X runs right from the DJ's left, Y runs toward the DJ from the back, and Z rises from the desk. Center estimates use the extents of a perimeter, opposing edges, or the ends of a light column.

- Page 6 gives 42 deck controls. Scaling uniformly by face depth gives a width of 278.673. The second deck repeats the orientation and shifts to the other edge.
- Page 19 gives 71 mixer controls. The scale comes from the depth to the line before the front lip. The mixer is centered on the body with a panel width of 224.597. The seam is at Y 231.967 and the lip projects to Y 383.668.
- Pages 22 and 23 give 15 front and 21 rear controls. The body outline sets the width on each page. Rear X is reversed. The drawings omit feet, so the face height above the desk is estimated at 90.868 from the mean of two silhouette ratios multiplied by body width. The spans from the top of the body to the feet were 200 of 1729 pixels in width in `rane-rear-89e415.jpg` and 183 of 1573 pixels in `serato-front-xl.jpg`. This datum introduces shared uncertainty in Z.

The platter outer circle measures 217.507 across. The pad strip bezel measures 132.439 × 15.050. The illuminated area is smaller. The pitch scale spans 100.332. Slot edges and scale marks are recorded separately. The channel cap hides the upper slot, so the visible interval is incomplete. No mechanical stops were tested.

## Independent image check

An official 1648 × 803 top image was held out of the survey. The projected bounds use median dark shell edges at X 59.5 to 1575.5 and Y 21.5 to 748.5 pixels. No control points were used to fit the image. The check segmented bright keys by color and size and compared each projected center to a unique nearest bright component within eight pixels. All 89 selected keys and pads matched.

| Region | Count | Mean px | Median px | 95th percentile px | Max px | Mean equivalent mm |
|---|---:|---:|---:|---:|---:|---:|
| Left deck | 33 | 1.796 | 1.860 | 2.428 | 4.449 | 0.928 |
| Right deck | 33 | 1.414 | 1.450 | 2.110 | 3.794 | 0.732 |
| Mixer | 23 | 0.610 | 0.600 | 0.934 | 1.270 | 0.316 |
| Total | 89 | 1.348 | 1.290 | 2.307 | 4.449 | 0.697 |

The largest discrepancy is the left Stem Split key. Bright printed details can shift the detected centroid. This test excludes framed transport keys, dark controls, slots and connectors. It does not test a rendered camera, surface detail, cap height or physical tolerances.

## Change from the earlier layout

All 191 identifiers matched. The Euclidean distances below measure changes from the previous positions. They do not establish which layout is more accurate.

| Region | Count | Mean mm | Median mm | Maximum mm |
|---|---:|---:|---:|---:|
| Left deck | 42 | 0.765 | 0.702 | 3.571 |
| Right deck | 42 | 0.604 | 0.453 | 3.961 |
| Mixer excluding channel caps | 67 | 0.384 | 0.386 | 0.666 |
| Front | 15 | 0.385 | 0.383 | 0.416 |
| Rear | 21 | 0.364 | 0.381 | 0.531 |

The rear difference comes from reversing the two XLR IDs after checking the labels. The two pad display bezels account for the largest deck changes. Page 19 places the four moving channel caps at Y 271.246. Compared with the earlier pose, channel 1 moved 1.174, channel 2 moved 1.277, channel 3 moved 41.054 and channel 4 moved 41.064. The earlier pose had lowered the outer two caps. These offsets should never be applied to their slots.
