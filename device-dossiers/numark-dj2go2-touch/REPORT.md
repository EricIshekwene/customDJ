# Numark DJ2GO2 Touch

## Measurement and references

The [manufacturer page](https://www.numark.com/product/dj2go2-touch) and User Guide 1.0 p23 list 314 × 86 mm as the two case dimensions and 340 g for weight. The guide labels the short dimension as the width. I used the horizontal orientation in the drawing. Page 3 provides the control paths, which are indexed individually in the dossier and scaled to 314 × 86 mm. The published 16 mm thickness cannot include the controls visible on the side elevations. I measured 22.12 mm from desk to deck, 2.86 mm feet and about 11.5 mm of fader rise from the side photograph. The resulting outside envelope is 315.22 × 86.04 × 33.65 mm including socket lips and faders. Those heights are estimates.

The model has two 45.86 mm capacitive jogs, eight numbered pads, three sliding controls and three side connectors. Pitch travel of 30 mm and crossfader travel of 45 mm are estimates from the visible rails. The master jack is on the left. The headphones and mini USB are on the right.

## Reproducible checks

| Reference | Calibration | Test points | Test RMS | Worst |
| --- | ---: | ---: | ---: | ---: |
| Maker top | Outline | 29 | 1.361 px | 2.141 px |
| Long & McQuade angle | 9 points, 3.564 px | 17 | 3.549 px | 6.098 px |
| Digital DJ Tips image | 9 points, 1.932 px | 17 | 2.659 px | 5.083 px |

The top 90th percentile position error was 0.544 mm. The three slider caps are away from neutral in both oblique images. I left them out of those two camera checks. The test checks all three in the top view and their travel in the exported mesh. Run tools/dossier.py to regenerate the dossier, layout and templates. Run tools/check.py with the directory containing the GLB to repeat the plan and perspective checks.

## Assembly

The first pass had flat silver jogs and a crowded BROWSE legend. I added a procedural radial finish, separated the label from the encoder ring and restored the pad grid and arrows. The two banks have four individual hot cues each. The local load keys, transport, cue routing, channel levels, pitch sliders, crossfader and jogs operate in Play. The browser knob and shared mode key are visual. The model has no manufacturer logos. The real lower chamfer, mini USB profile, concealed mounting hardware and underside are simplified.

I reviewed all 32 mounted parts in three Cycles and three WebGL contact sheets from ten views per renderer. The last pass removed streaks on the walls near the connectors. All three connectors are visible at three additional close-up angles each. The silver finish is still brighter from directly above in WebGL, especially on the gray level knobs. I saw no duplicate or floating pad or transport labels. The interaction check found no blocked controls or overlap pairs.
