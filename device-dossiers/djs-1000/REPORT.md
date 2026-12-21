# DJS-1000 sampling player

The exported instrument is 320 × 421.6 × 110.1 mm, including the front headphone knob, rear hood and feet. The published weight is 5.4 kg. The flat case is 399 mm deep and the plate is 87.49 mm above the desk. There are 87 top items, three on the front wall and 13 on the rear, mapped to 41 templates.

## Measurement

The main source is DRI1489A page 6. The 247.848 pt body width on path 5 defines the 320 mm scale. Separate subpaths provide pad pockets 32.39 mm wide, 37.47 mm pitch, step keys at 20.08 mm pitch, and a 100 mm tempo stroke. The pads run from the lower left across, then upwards. Step keys start on the row farthest from the listener. Page 8 rear path 4 gives the height at 110.11 mm and the wall coordinates. Front path 1447 gives the headphone pair and level control. The published depth takes precedence over small drawing rounding differences.

The manufacturer top and angle images informed dimensions, materials and switch heights. The measurements use dial crowns, moving fader cap centres and the top faces of pads. Heights are estimates from the front drawing and the oblique render. A second pass lowered the steps, fader and touch pads and increased the height of the lower-right switch group. An initial cut missed the lower tray and its rear wall. The final tray has clear openings for the mains inlet and lock.

## Registration

| View | Camera anchors | Separate checks | RMS px | Maximum px |
| --- | ---: | ---: | ---: | ---: |
| Top render | 34 | 34 | 2.620 | 7.309 |
| Oblique render | 11 | 15 | 3.161 | 5.079 |
| Bonedo physical unit | 12 | 17 | 4.911 | 9.975 |

A simple silhouette scale on top gave 17.649 px RMS and 2.452 mm at the 90th percentile. The camera fit gave 0.442 mm at the 90th percentile. These are projection errors. The two maker views guided the build, so their held-out points measure the fit of the camera and shape together. The third view checks against a physical unit. The three source checksums and coordinates are in references.json. No private imagery is included.

## Builder and checks

The mounting study has 65 cuts. Separate upper and lower rear walls carry the printed connector groups. All 16 exterior controls were probed through the exported mesh. No connector was obstructed and no item had to shift when converted to the standard enclosure. The print audit found 20 expected cap inscriptions, 24 integral surfaces and zero errors. The controls test routed 47 parts and found no blocked item or overlapping pair.

The live display paints a local track as 16 equal-position slices. Tap any cell or pad to audition its short sample. Tap a step to place the selected slice or tap it again to remove it. Play runs the programmed bar on the Web Audio clock. Record enters the current step. Mute bypasses the pattern, Stop returns to zero and Sampling selects a local track. A new track resets the pattern. Effects, pitch bend, sync and the phones control use existing editor functions. The grid and audio belong to the assigned deck when two units are mounted together.

Run tools/dossier.py with Python, then run factory/build.sh djs-1000 from studio with its CAD and Blender environments. The matching procedural tools are factory/djs.py and web/sampler.js.

The first mounted review caught upward MIDI contacts and thin dark seams at the corners of illuminated keys. The revised model rotates the two DIN inserts and carries the cap colour around each edge. A second ten-view pass checked all 103 mounted parts on nine sheets, plus two larger transport views to inspect the brushed surface and printed glyphs.
