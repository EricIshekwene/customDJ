# AlphaTheta CDJ-3000X

## Sources and measurements

The [maker specifications and layout](https://alphatheta.com/en/product/player/cdj-3000x/) and DRI1956C p116 give 344.6 × 490.4 × 130.1 mm and 6 kg. The exported envelope is 344.600 × 490.590 × 129.825 mm including the 0.19 mm NFC window. The maker's dimensioned plan gives a 423.8 mm base and 66.6 mm overhang, 259.3 mm display hood and 205.2 mm platter. The visible LCD is 217.2 × 135.58 mm, consistent with the listed 10.1 inch diagonal. The front and rear press elevations were used for the base and wall hardware. The maker's oblique foot drawing shows 67.9 mm feet with 3.6 and 5.3 mm setbacks. Its 286.2 mm clear gap would give an overall depth 7.1 mm longer than the dimensioned slab. I retained the setbacks and used the slab length.

I measured the deck from the 1751 × 2400 pixel press top image, cropped to x 110–1640 and y 110–2289 and scaled to 1034 × 1471 for the survey. The manual's cover drawing did not reproduce the dimensioned hood width accurately enough. The coordinate origin is the rear left of the horizontal slab. The 12.6° rake, switch heights, supports and recess depths are estimates. The script places 58 upper controls, one front window and eight rear elements in 36 templates. It uses no downloaded model, product photos as materials or manufacturer logos.

## Optical comparisons

| Reference | Test points | Calibration RMS | Test RMS | Maximum |
| --- | ---: | ---: | ---: | ---: |
| Maker top | 48 | Outline | 1.329 px | 3.210 px |
| Maker angle | 36 | 1.160 px | 1.782 px | 5.811 px |
| Bonedo photograph | 36 | 4.258 px | 3.829 px | 6.066 px |
| Maker front tilt | 36 | 1.709 px | 1.489 px | 3.143 px |

I marked 48 positions per image. Each perspective uses 12 to solve the camera. The fourth view is separate from the catalog score. Top-view position error at the 90th percentile was 0.784 mm. The screening thresholds apply to RMS, so individual controls can exceed them. Run tools/dossier.py to regenerate the dossier, templates and layout. Run tools/check.py with a directory containing cdj-3000x.glb to repeat the dimension and private image tests.

## Mounted checks

The initial top render caught the display shell masking the BACK and TRACK FILTER keys. The revised browse wing overlaps the return and places its keys above the shell. I shortened the rotary controls after comparing them against the angled references. The revised assembly has a transmitting glass cover, 24 finger cups, radial studs, 60 grooves, chamfered front fold and dark feet. The custom plate study flattens the wing into the tilted auxiliary plate.

All 67 parts passed the pick and dimension checks. The 100 mm tempo fader passed travel. There were no overlapping footprints. The print check passed 28 required markings, eight classified as integral. I inspected six Cycles and six WebGL contact sheets from ten views per renderer and three more sheets of connectors. The steep rear-left Cycles view catches a strong reflection across the glass. The roof masks some high rear views of the analog connectors and LINK jack. Their faces are clear in the separate wall series. The black power, lock, memory and delete controls have low contrast.

## Playback and limits

There are 36 assigned performance parts plus a deck display. Two independent player sections round trip with a DJM-450 and no skipped openings. A direct GLB assembly check kept two live displays after moving the pitch slider or removing BACK. The main waveform, overview, cue bars and times follow the audio engine. BROWSE selects local files. TRACK SEARCH steps through a local multi-file selection, or opens the picker when no list is available. SEARCH nudges by one second per press. The direction lever provides momentary slip reverse. This is a builder interpretation. The original library browser, streaming, NFC, network, alternate screen modes, tempo lock, key matching, full reverse latch and working physical connectors are outside the simulation. Materials, curves, typography and concealed construction are approximations. No internal circuitry or fabrication fit is claimed.
