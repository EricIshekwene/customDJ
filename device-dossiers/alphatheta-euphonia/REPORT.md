# AlphaTheta euphonia

## Measurement and construction

The [maker announcement](https://alphatheta.com/en/information/meet-the-euphonia-professional-rotary-mixer/) identifies a four-channel rotary mixer. DRH1777A gives 429.2 × 331 × 119.9 mm and 9.5 kg. The exported model matches that overall envelope to 0.001 mm. The CAD mounting plate study is flat. The Blender assembly adds a 12.47 mm raised bridge, a smooth sloping fold, side cheeks, screw heads, eight scalloped rotary controls with turned copper inserts, three separate SEND keys, a live meter and 41 rear components. There are 69 installed top parts and 32 templates. No product mesh or maker logo is embedded.

The operator's manual DRI1891A shows the top and rear as vectors on pages 7 and 8. I calibrated each page against the published width and used a 10.5 mm rear offset on the top page. That drawing would give 331.46 mm depth if taken literally. I used the published 331 mm including rear hardware. The channel strips have a pitch close to 75.3 mm. All 110 centers have a recorded path check. The send selector's lever projects beyond its circular section. A circle fitted to that section differs from the modeled axis by 0.324 mm horizontally and 0.271 mm vertically. The check allows 0.4 mm per axis there and 0.31 mm for the rest.

## Optical comparison

| Reference | Test points | Calibration RMS | Test RMS | Maximum error |
| --- | ---: | ---: | ---: | ---: |
| Top render | 33 | Outline | 2.205 px | 3.351 px |
| Angled render | 37 | 1.991 px | 2.384 px | 4.496 px |
| Bonedo photograph | 37 | 1.732 px | 2.299 px | 4.029 px |
| Tilted front render | 37 | 1.279 px | 1.577 px | 3.649 px |

I marked the top image by hand because automatic contour matching clustered too tightly. The three perspective checks use 11 calibration centers each and 37 separate test points. The catalog uses the first three views. The fourth is independent. These comparisons assess selected exterior landmarks. Photos, manuals and overlays stay in private storage.

Run tools/dossier.py to regenerate the catalog files. Run tools/check.py with the directory containing alphatheta-euphonia.glb to replay the path and image checks in the inspection environment with the private sources.

## Mounted checks

First-pass renders caught missing crossover curves under the bridge fill, a stepped front lip, poor booth label spacing, incomplete dial indices and clipped XLR pin legends. I rebuilt these and checked all ten Cycles sheets, both sets of ten WebGL sheets and the eleven additional connector sheets. The original overhead softbox washed out the meter, so I moved it off axis for the final captures. There are no flagged part dimensions, blocked picks or overlapping control footprints. All four printed keys passed the print checker. The rocker against the rear wall and the black lock slot have low contrast.

The four rotary faders share the channel volume controls of the builder. The meter uses the audio monitor for its needles and master peaks. There are 31 assigned controls including the display. Tests cover preset loading, lower and upper edits, and metering between two player panels. The assembled GLB retained the original bridge and screen at 99.97 mm after a lower fader move. Moving an upper dial or deleting TAP replaced the raised area with a flat panel at 87.75 mm. None of those cases skipped an opening. Rebuilt and hybrid panels use generated legends.

## Limits

The upper glass reflections, wood, metal turning, knurling, type, switch profiles and aperture depths are approximations. The screen uses the builder's level and effect data. It omits the hardware spectrum trace and alternate display modes. The master isolators, native send circuitry, mic, booth, input selectors and physical I/O are visual. No internal circuitry or fabrication fit has been verified.
