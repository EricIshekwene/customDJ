# FLX10 housing and connector review

The assembled, uncompressed GLB was checked against the original manual vector elevations DRI1822D pages 58 and 61, the local maker rear and front renders, and three end and base photographs. No reference pixels, logos or downloaded meshes are used in the model. All units below are mm.

The original and revised back views showed why a center check alone is insufficient. The old DMX component was a solid rectangle. Its center was visible on every ray despite the wrong geometry. Both master XLRs and MIC 1 had the opposite problem. The shared wall covered the actual modeled recesses. The second build exposed a folded section of trim and the next revealed a frame cutting across the left master RCA, the DMX latch over its title, and a MIC mounting screw obscuring the legend. The revised shell adjusts the rear draft, places the dividing line at 207.4 from path 431 and gives the latch and screws separate space.

## Part inspection

The table records rays reaching each tagged part before and after these changes. Each set includes the normal plus two rings of eight rays inclined at 29° and 58° toward the part center. Exterior checks use the bottom shell, front, rear, side pieces and their mounted parts. They exclude the controls on the upper deck. A clear ray means the first triangle belongs to that component, not a claim about cable fit.

| Part | Before | After | Observation and change |
| --- | ---: | ---: | --- |
| front.phones_6_35 | 17 | 17 | Silver generic rim changed to a plated 6.35 bore, recessed contact and molded surround. |
| front.phones_3_5 | 17 | 17 | Silver generic rim changed to a dark 3.5 bore and isolated contact. |
| rear.kensington | 17 | 17 | Replaced the protruding block with low shadow and slot edging. |
| rear.master1_r | 0 | 17 | Cut wall through the shield and exposed the three brass output pins. |
| rear.master1_l | 0 | 17 | Cut wall and located the opposing corner ears separately. |
| rear.master2_r | 16 | 17 | Fitted the red insulating sleeve inside a plated barrel. |
| rear.master2_l | 16 | 17 | Fitted the white sleeve and cleared the printed booth boundary. |
| rear.booth_r | 17 | 17 | Added recessed 6.35 plated sleeve and hexagonal retaining nut. |
| rear.booth_l | 17 | 17 | Matched pair and verified the balanced output grouping. |
| rear.signal_gnd | 17 | 17 | Modeled the visible screw, thread and insulation within 6.0 projection. |
| rear.line_phono_sw_ch4 | 16 | 17 | Moved the ribbed switch actuator off center to one selector position. |
| rear.ch4_r | 16 | 17 | Added plated barrel, red insert and socket well under channel 4. |
| rear.ch4_l | 16 | 17 | Added white insert and positioned the shared clamp between sockets. |
| rear.ch2_r | 16 | 17 | Red barrel under the channel 2 line input. |
| rear.ch2_l | 16 | 17 | White barrel and shared screw under the line input. |
| rear.ch1_r | 16 | 17 | Red barrel in the maker’s 4, 2, 1, 3 input order. |
| rear.ch1_l | 16 | 17 | White barrel and common clamp in channel 1. |
| rear.ch3_r | 16 | 17 | Red barrel aligned under the line and phono legend. |
| rear.ch3_l | 16 | 17 | White barrel clear of the selector and frame. |
| rear.line_phono_sw_ch3 | 17 | 17 | Rebuilt two-position slot and ribbed actuator at 2.0 projection. |
| rear.dmx_out | 17 | 17 | Replaced rectangular blank with drilled three-hole insert, spring, release and mounting ears. |
| rear.usb_b | 17 | 17 | Moved the square placeholder off the screw to the measured lower port. Formed an obround shield, tongue, contacts and strain relief. |
| rear.usb_a | 17 | 17 | Applied the independent path 676 location and corrected the A legend position. |
| rear.mic2 | 17 | 17 | Changed generic silver lip to a plated 6.35 jack and hexagonal lock. |
| rear.mic1 | 5 | 17 | Opened the wall behind the combined jack and XLR insert. Checked spring contacts and lugs. |
| rear.power | 17 | 17 | Built the 11 × 7.6 rubber cap, guarded bezel and separate actuator. |
| rear.dc_in | 17 | 17 | Replaced open audio jack with insulated power barrel and center pin. |
| rear.cord_hook | 17 | 17 | Rebuilt the hook, open channel, keeper and screw to the 9.16 front-to-back projection. |

The former USB Z coordinate of 24.27 came from the fixing screw. The socket rim centers are at 17.43 above the desk. Both original and amended values remain in the grading report. The corrected 28 centers agree with the GLB within 0.0001 mm. This is a data-to-output check. The original drawing and photography are far less precise.

The two ends have recessed handholds with three molded ribs per side. The front grooves step down by 2.05 and up by 3.95 across the mixer section. Five feet remain at the original drawing coordinates. Base screw placement, chamfer transition, material response, contact depth, spring detail and unmarked rating patch are estimates. The underside shows the 22 identifiable screw locations from the photo. The unavailable fixing pattern under the patch, safety lettering and internal electronics are omitted. Interior cable and mounting space require separate engineering review.

## Reproduce

After building the model, run these commands from studio with the existing bpy Python environment and a scratch folder. The rendering script makes 17 Cycles views, including the two ends, the underside, both grips and reverse oblique closeups of each connector group. Use an earlier model folder with the same checker to compare before and after.

```sh
node catalog/build.mjs "$SCR/catalog.json"
"$BP" factory/io_check.py --models "$FACTORY_OUT/dist" --catalog "$SCR/catalog.json" --report "$SCR/ports.json" --strict ddj-flx10
"$BP" factory/flx_proof.py "$FACTORY_OUT/dist/ddj-flx10.glb" "$SCR/walls"
```
