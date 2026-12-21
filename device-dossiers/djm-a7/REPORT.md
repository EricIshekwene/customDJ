# AlphaTheta DJM-A7

## Survey

The [maker announcement](https://alphatheta.com/en/information/djm-a7-4-channel-mixer-introduction/) and the English section of DRH1890B identify a 331 × 387.8 × 107.9 mm, 6.7 kg mixer. The released GLB spans 331 × 387.86 × 107.90 mm. The 0.06 mm difference includes the modeled pairing key and ground post.

I scaled the DRI2067A manual page 10 outline to the published width. Its top frame starts 13.9 mm inside the back of the ground post. The control plate ends at 368.5 mm, with 5.4 mm of front edge beyond it. The page 12 rear plate puts the deck at 87.5 mm above the desk. The front pairing key was measured from the orthographic maker view. This model has 86 top components, 29 rear fittings and one front control in 51 templates. It uses a CAD mounting study and procedural Blender surfaces, without imported product meshes or logos.

All 86 top centers were checked against 86 groups of drawing paths. The repeated input strips have 43 mm pitch. The channel faders have 20.8 × 9 mm caps and the crossfader a wider 11.8 × 20.8 mm cap. All five scales span 44 mm. The two computer USB-C ports share one closed sliding cover. The separate mobile port has its own cover.

## Evidence

| View | Test points | Calibration RMS | Test RMS | Goal |
| --- | ---: | ---: | ---: | ---: |
| AlphaTheta top | 13 | Split contours | 0.348 px | <5 px |
| AlphaTheta angle | 24 | 2.247 px | 3.867 px | <5 px |
| Resident Advisor booth photo | 24 | 3.254 px | 4.514 px | <10 px |
| AlphaTheta front tilt | 24 | 2.030 px | 3.293 px | <5 px |

The three perspective fits used nine manual calibration points each. My first pass mistook a few EQ knobs and frequency keys for neighboring controls in the booth and angled views. I enlarged both source crops, marked the correct parts and replayed the fits. The frontal tilt served as an extra check. The top 90th percentile error is 0.271 mm across the detected button contours. These results assess the chosen points, not all surface detail. Photos and overlays remain private.

Run tools/dossier.py to regenerate the survey. Run tools/check.py with the directory containing djm-a7.glb to check the drawings and replay all four views. It uses the private reference files, PyMuPDF and the studio inspection environment. The catalog uses the first three views.

The second model pass corrected the crossfader markings, quantize lens, source and dial scales, booth jack nuts and panel screws. I opened all ten Cycles and ten final WebGL sheets. Each renderer showed three views per installed part. Additional checks covered all eight port sheets and four oblique views of the narrow meters. The initial straight overhead light obscured silver dial indices in the browser. The angled softbox restored their contrast and the dark LCD background. All 116 parts mapped, the envelope checker flagged none and all 27 print checks passed. There were no blocked picks or overlapping footprints. The assembly has 55 assigned controls and a live FX display. The two dedicated lab tests cover stock reloading and a hybrid between two player decks.

## Limits

Heights, materials, screw details, typefaces, curve symbols, connector relief and the front pairing panel are approximate. The ground post partially hides its label from one side. The rear power switch and attenuator have low contrast in browser lighting. The LCD follows the builder effect, tempo, beat and depth with a simplified layout. Analog routing, wireless pairing, mic trim, master texture, split filter, delay, tap, frequency isolation, several switches and USB connections are visual only. No internal harness, electronics or fabrication tolerances have been verified.
