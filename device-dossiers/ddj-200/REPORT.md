# DDJ-200

The published case envelope is 378 × 208 × 48.2 mm at 1.2 kg. Model controls include 44 top items, the USB-B port and the vertical security slot. The grouping yields 14 templates. This is a Bluetooth MIDI controller with no audio ports.

## Measurement

The top drawing in DRI1596C page 7, path 236, scales to 378 × 207.97 mm. The rear outline is 27.03 mm tall on page 12, path 221. With a 19.18 mm pointer height the published overall height leaves about 2.1 mm for the feet. The jog diameter is 105.3 mm within a 112.79 mm recess. The silver land starts at 84.24 mm and the pad insert is 13 mm square. The unit uses integral cap printing, an edge diffuser on each pad and a separate case print. An initial render exposed a silver pitch control and missing jog decoration. The revised model uses black pitch caps, a white ring and hub ticks on both platters, and device-specific scales.

## Comparison

The manufacturer top view gave 2.799 px RMS over all 44 controls, with a 90th percentile of 0.384 mm. The oblique render gave 2.532 px on 14 test points. This second check uses the cap faces instead of the visible walls, with jog centres, key faces and illuminated pad interiors measured in the original frame. It informed the model. A first trial with a smaller preview was unreliable at full resolution. The right pitch control and lower right pad lacked a clear centre in that trial. They remain in the top check.

The Bonedo photographed unit and a manufacturer desk scene gave 1.846 and 1.346 px on 16 test points each. A separate exploratory 6000 × 4000 Audiofanzine photo gave 20.958 px, above target. It showed systematic differences around the EQ knobs and switches and is excluded from the four passing views. Its camera and lens effects remain unresolved. These projection scores do not prove manufacturing fit.

## Builder

The exported geometry includes two rotors and five moving slider caps. The interaction pass reports 40 routed items, no blocked controls and no overlap. The print test found all twelve expected integral surfaces. Both rear ports passed the mesh probes. Run tools/dossier.py then factory/build.sh ddj-200 from the studio build environment.
