# DJM-250MK2 · two-channel mixer

## Measurement

I used the private operating instructions DRI1443B to measure the top (page 5) and rear (page 4). The page 5 outline starts at 60.22, 72.35 points. Its 381.35 × 505.70 pt span scales to 230 × 305 mm. The physical depth published by the maker is 320 mm including projections. The rear ground post projects about 13.6 mm, the headphone jack about 1 mm. Page 4's rear outline starts at 75.44, 101.86 pt and spans 379.84 pt. Rear positions use the mirrored top frame. The top plate sits about 87.4 mm above the desk. The largest filter knobs take this to the published 108 mm.

The independent top render spans 950 px, with 289 px between the channel strips (70.0 mm), 186 px across the fader's marked interval (45.0 mm) and 217 px vertically along its slot (52.5 mm). The corresponding drawing reads 70, 45 and 52.7 mm. The exact mechanical end stops remain unverified. The top control tolerances are inferred from the drawing's scale. Front jack centres and fasteners use the press image and front review photo.

- 31 top controls, including three meter assemblies, 21 rear fittings and two front jacks.
- 25 component templates. The channel faders and crossfader have separate moving caps and machined plate slots.
- The shared Blender factory builds this model from the dossier. The dedicated mixer250 module builds grip shoulders, scalloped dials, illuminated controls' surrounding artwork, slide switches, fasteners and chassis print. The three key legends are material textures on their actual caps. Manufacturer marks are omitted.
- The builder's audio engine maps 19 actions, including the two channel strips, cue, filter selection, master output and crossfader. The parameter knob controls filter resonance on this hardware. It stays unassigned pending equivalent processing. Physical input selectors, wiring and microphone I/O are visual.

## Image checks

The table reports inspection/grade.py measurements from the exported Blender GLB. Hand-marked coordinates and local image hashes are in verification/references.json. The two perspective views use ten calibration locations and ten separate scoring locations each. Every fit uses native pixels. The local top assembly drawing and photo references remain outside the repository.

| Source | Scored locations | RMS error | Target |
| --- | ---: | ---: | ---: |
| Press render, top | 23 | 0.950 px | under 5 px |
| Press render, front right | 10 | 4.123 px | under 5 px |
| Bonedo photo 00, near overhead | 10 | 4.055 px | under 10 px |

The 90th percentile top error is 0.333 mm among the marked locations. Camera calibration residuals are 4.361 px on the angled render and 3.918 px on the review photograph. Individual points can exceed the RMS target. Capturing all three views does not validate the entire product.

## Remaining differences

The manufacturer render shows lit meters. In the model they start dark and respond to builder playback. The cap profiles, collar gloss, switch heights, rear relief and foot spacing are inferred. Top and wall screws are illustrative. The font, input symbols, crossfader diagrams, pin legends, mic nut and tiny standby details differ from the hardware. Panel and wall studies do not establish mechanical or electrical fit. No internal assembly, verified bore depths, connector contacts or hardware tolerances were available.
