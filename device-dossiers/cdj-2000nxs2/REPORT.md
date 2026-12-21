# CDJ-2000NXS2

The reference build uses 71 physical items across 39 templates. There are 60 top controls, eight rear connections and switches, and three front details. The final mesh measures 320 × 414.4 × 113.237 mm against a published 320 × 414.4 × 113.2 mm. The 396.72 mm worktop stops 17.68 mm forward of the display overhang.

## Evidence and method

The 320 mm body outline in DRI1290A page 13 sets the plan scale. The front and rear profiles on page 16 set wall coordinates. The maker's top and angled views inform soft key placement, the eject key and estimated heights. The display face follows the inclined panel. Its optical area is separate from the glass. The front edge has a CAD cutout over the recessed optical slot. The rear has a stepped tray, bored connectors and a keyed power inlet.

The initial angled fit failed at 14.15 px. The first model placed the jog LEDs almost at the platter surface and used an oversized browse dial. Rechecking the oblique image at native resolution and measuring the apparent vertical offsets led to physical changes. These include a lower, smaller browse dial, tighter switch profiles, revised speed and adjust dials and a recessed optical assembly. The jog landmark uses the center of the actual Pixels:jog.wheel disc under the lens. The outermost physical mesh is still used for dimensional and fit checks. The LED plane height of 8.94 mm is an estimate from the angled view.

| View | Points scored | Anchor count | RMS px |
|---|---:|---:|---:|
| Maker top | 33 | silhouette | 3.214 |
| Maker angle | 20 | 14 | 4.724 |
| Independent photo | 19 | 15 | 1.955 |

Top p90 error is 0.721 mm. The largest remaining angle error is 11.449 px on Quantize. The angled view informed the shape estimates, so it is a refinement check. Anchor IDs never repeat as test IDs within a view. The separate photo uses the same measurements. Private source files and overlays stay outside the repo.

## Builder

The waveform, position ring and cue index read from the deck state. The idle GLB uses the same painters. Twin-panel tests around a Xone 23C cover serialization, openings, mappings and independent seeking. The 29 routed controls include search, jog feel and cue memory. The 71 mounted instances passed geometry and interaction checks. Eleven front/rear checks passed. Integral art is bound to cap surfaces and the hood print follows the housing. Run tools/dossier.py in this directory, then the studio factory build for cdj-2000nxs2 and lab/cdj-2000nxs2.test.mjs.
