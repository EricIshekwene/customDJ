# Pioneer DJ XDJ-700

## Measurement

The [maker](https://www.pioneerdj.com/en/product/dj-players-turntables/xdj-700/) and quick start guide DRH1384D p11 specify 238 × 307.8 × 106.3 mm and 2 kg with the stand, 78.8 mm height and 1.7 kg without it. The exported envelope is 238 × 307.770 × 106.302 mm. The plan is 238 × 303.99 mm and includes a 9.04° upper panel. The body stands 87.42 mm tall at the deck. The deck height, rake and control elevations are estimates checked against side and angled references.

The generator uses DRI1271B p12 for the top and p13 for the back. Each control lists its original vector path and, when needed, a range of subpaths. I measured the LINK shield separately from the larger recess in the manual, using the official rear photograph. The jog measures 140.43 mm across its fluted rim and has twenty finger wells and three rows of studs. The nominal seven-inch touch panel has a smaller estimated visible aperture of 150.12 × 80.57 mm. The X stand is a separate model group. Its clips and hidden surfaces are approximate and there is no switch to remove it in the editor.

## Comparisons

| Reference | Calibration points | Held-out points | Calibration RMS | Test RMS | Worst |
| --- | ---: | ---: | ---: | ---: | ---: |
| Official top | Outline | 13 | — | 2.711 px | 3.866 px |
| Official oblique | 8 | 12 | 2.074 px | 2.534 px | 5.210 px |
| Bonedo photograph | 8 | 12 | 6.954 px | 5.715 px | 10.680 px |
| Official front tilt | 9 | 13 | 1.477 px | 3.134 px | 6.728 px |

The top comparison covers the horizontal controls and has 0.849 mm error at the 90th percentile. The screen is pitched and the jog is raised. Those areas are checked in perspective. The front tilt is an additional comparison. I used the visible USB light and front edge tangencies for that camera because the apparent center of the unmarked jog ellipse shifts in a low view. The pitch fader target is its raised white stripe. Individual points can exceed the RMS threshold. Use tools/dossier.py to regenerate the source files and tools/check.py with the GLB directory to replay the path and image checks. The underlying photographs and guides remain private.

## Inspection and controls

First-pass issues were obscured rear bores, a reversed LINK and USB orientation, weak contrast on the silver transport faces, an unsupported arrow glyph and a LINK socket that moved during case conversion. I cut through the mounting rail, aligned both ports, outlined the colored ink directly on the metal discs, drew the back arrow in strokes and measured the actual LINK shield. The final model has 22 upper and seven rear parts in 21 templates. All seven rear fittings and six required print checks passed. Four marks are classified as integral. I inspected three Cycles sheets, three browser sheets and two more rear sheets. Glass glare can obscure the LCD from the rear left. The tag key and black power button have low contrast.

Twelve performance controls are routed in addition to the touchscreen. The two waveforms, position and BPM follow the deck. A local file picker, cue call, memory, sync, beat loop, slip, quantize and three hot cues are accessible from the glass. I checked a pair of players with a DJM-450, independent waveforms, both seek gestures and conversion to a custom case. The Three scene kept a live screen and working fader after moving the pitch rail or dropping BACK. The browser, vinyl mode, master tempo, media door, physical ports and USB controls are visual approximations. This is a custom playback interface. It does not implement the original firmware, networking, onboard library or electronics.
