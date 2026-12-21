# DJM-V10-LF | Six-channel mixer

## Dimensions and method

The physical envelope is 437.6 × 467 × 107.9 mm. The modeled horizontal worktop is 437.6 × 447.6 mm, 88 mm above the desk. The difference in depth accommodates protruding connectors and case profiles. The published envelope and the modeled exterior have different measurement boundaries.

- Scaled the manual's page 8 paths to the published width. The drawing spans 251.02 points. The six strips use a 40 mm pitch. Page 9 supplies front and rear projection coordinates.
- 148 top parts, 56 rear and two front. The factory generates 43 templates and 206 individual instances. Six 60 mm faders use left-hand scales. There are no crossfader controls on the LF.
- CadQuery makes the mounting study and bores for the top headphone sockets. Blender builds the plate, wall apertures, connector geometry, cabled-device covers, four-band channel strips, compressor pointers, annular filter inlays and three main isolator controls.
- The manufacturer top photograph shows contrasting rings **inside** the edges of cue and assignment switches. A separate annular guide sits inside a dark shoulder. All 23 printed caps use their own full-depth mesh for their lettering. The screen reads current destination, effect, depth, beat and tempo from the editor engine.

## Independent image checks

These residuals are in the native image pixels of photographs and renders, scored against the exported GLB. The top view has 69 marked control centers. Each perspective fit uses 13 anchors and 14 separate test locations. The 90th percentile of the overhead error is 0.540 mm. Coordinates, file identifiers and hashes are in verification/references.json. Source pixels stay private.

| Reference | RMS | Limit |
| --- | ---: | ---: |
| Manufacturer top | 2.139 px | 5 px |
| Manufacturer front oblique | 2.383 px | 5 px |
| [Audiofanzine user photograph](https://medias.audiofanzine.com/images/normal/pioneer-djm-v10-lf-5971680.jpg) | 4.890 px | 10 px |

The first oblique fit exposed an overly tall master level control. The subsequent 11.2 mm height is inferred from the oblique projection. The native overhead measurements constrain position. They do not establish cap sections or heights.

## Builder behavior and limits

The editor assigns 44 parts to playback roles. It has four playback channels. Hardware channels five and six remain available as parts. The high-mid knob maps to the software mid band, and the low-mid stays unassigned. The second monitor path, isolator, compressor, physical I/O and external send routing do not implement the hardware's electronics. The FX screen visualizes software state without emulating the hardware's touchscreen menus.

Cap tapers, side-wall hardware, vent depth, covers, leg positions, fader and switch mechanics are approximations. The inner service layout, wiring, board coordinates, tolerances, switch detents, unloaded travel feel and precise material finishes were not measured. Maker logos are intentionally absent.

## Visual review

Initial top and oblique comparisons identified excess glow on the key shoulders, overly close FX selector captions, two blocked top jack bores and missing AC mounting ears. Corrected the cap profiles, moved the affected print, drilled the bores, added the keyed blue mounting ears and staggered vent, then repeated the assembly checks. See the version-bound sheet inspection log under studio/lab/reviewed for current coverage.
