# Rotary assemblies

The part survey covers 962 knobs, encoders and rotary selectors across the 50 devices listed in `dial-report.json`. The separate Performer twin has four additional measurements. It is outside the Blender factory update. All 962 factory measurements have a drawing or photo source tag. Native top references were also reviewed at the component level. Of the 962 projected annuli, 436 have a strong edge consistent with the target. Several sources show a second visible ring, the upper crown, a deep shadow or a printed scale. The strongest edge is ambiguous or absent for the rest. The original dimensions remain authoritative for those changes. The result measures conformity to that data and does not certify photographic likeness.

The first isolated export changed the envelope of 950 controls. A second export finished ten custom assemblies, for a total of 960 corrected envelopes. The 50 GLBs passed the factory validator, including 6,278 control instances, 262 sliders, 76 rotors and 62 displays. No calibrated control center moved. The largest height change of 0.064 mm was pointer relief on a new FLX10 cap. The second pass included six browse clusters and four chrome grips that bypassed the standard shoulder. Two FLX6 merge controls already had a larger light guide, which was retained. The optical or enclosing ring has its own dimension in the full-envelope comparison.

For repeated checks, use a private baseline GLB directory and a separate trial directory. Generate the scope from local evidence.

```sh
python dialsurvey.py --out "$SCRATCH/survey.json"
jq -r 'keys[] | select(. != "rane-performer")' "$SCRATCH/survey.json" > "$SCRATCH/scope"
python dial_compare.py --baseline "$BASELINE" --trial "$TRIAL/dist" --survey "$SCRATCH/survey.json" --out "$SCRATCH/comparison.json"
```

Build only the IDs in the scope file with the factory build script. Set `FACTORY_OUT` to the trial directory. `DIAL_SURVEY=stock` skips these geometry changes, providing a second reproducible comparison with the same other factory settings. The profile test rejects motion of a center over 0.01 mm and unintended height changes over 0.2 mm. Width differences over 0.1 mm are reported for investigation.

The FLX10-specific dial profiles replace the generic base and grip. The Browse crown, socket, Jog Feel skirt, smooth blade selectors and general rotary shoulders use individual measured diameters. Fine flute count, lower taper, indicator thickness and concentric machining are estimates. The other devices keep their established caps and receive a low concentric shoulder. None of the new geometry imports a maker asset. Print spacing and clearance against nearby keys require separate tests.

## Browse controls

The six browse assemblies preserve the individual IDs and notch 22 adjacent key caps. The desktop radii are 14.2, 16.6 and 17.5 mm from the respective Prime 2, Prime 4+ and Prime Go+ source notes. The inclined SC Live 2, SC Live 4 and SC6000 wing cut radii are visual estimates of 16.1, 16.4 and 16.1 mm. The center offsets use distance along each sloped panel. Prime 2's lit bezel and Prime Go+'s retaining lip extend beyond the nominal skirt, to 27.4 and 26.1 mm respectively. The controls on the other four extend to their recorded skirt diameters. New independent cap profiles and curved key closures use estimated small bevels. SC wing legends stay on the housing. The exact shape of each molded transition remains unverified.

`python clearance.py --models "$TRIAL/dist" --out "$SCRATCH/clearance.json"` checks each key against the full encoder sweep. It projects every triangle into its local panel and samples the closest point on every edge. The minimum modeled radial clearance in this build is 0.47 mm. This does not include production tolerances. A second diagnostic measures panel ink underneath the projected footprint of flat-mounted knobs. It flags bright ink under the shoulder, including harmless scale stems. It cannot decide whether the obscured area is a glyph or decoration. The FLX10 EQ controls, for example, cover about half a millimeter of an alignment tick. Their lettering stays clear.

Using the factory Blender Python interpreter, run `dial_views.py --models "$TRIAL/dist" --out "$SCRATCH/closeups" --paired ddj-flx10` to render labeled groups with adjacent components. Use `--mode cluster` and the six IDs above to capture each wing separately. The index in each output folder records the mesh digest, targets, camera scale and view. All rendered imagery comes from the procedural models.

## Stationary liners and the Performer twin

The current factory comparison measures a separate aperture liner or collar independently of its moving grip. An oversized opening cannot compensate for a narrow grip. In the trial set, 31 extra stationary outlines appear on the MX2, OPUS-QUAD and System One. All 962 moving assembly widths and 31 added stationary envelopes are within 0.1 mm of their respective dimension calls.

Run `python performer_dials.py --out "$SCRATCH/performer-dials.json"` against the private archive. The original v1.5 guide, p. 6, contains two concentric circles per deck encoder. Beat Jump Length uses paths 2496 and 3223 at 12.041 and 13.344 mm. Scroll / Load uses 3338 and 3339 at 17.759 and 19.062 mm. Each enclosing stroke spans 0.297 mm, giving widths including stroke of 13.641 and 19.359 mm. The original calls of 13.7 and 19.3 mm are consistent with the enclosing outlines. The smaller inner contours in `model/outlines.json` are retained as grip dimensions. The drawing cannot distinguish an opening from a skirt. Treating the enclosing contour as a low stationary edge and choosing its height are modeling decisions.

In the 1,729 px rear silhouette, the panel begins at row 61. The 11 visible sample strips give apparent heights of 15.86–17.22 mm with a median of 16.76 mm. Overlapping controls and the platters prevent an individual height reading for every grip. The 16.5 mm value in `model/common.py` is a defensible common estimate. The comparison keeps the original heights, differences, drawing dimensions and fixed liner width in separate fields. A missing liner or grip raises a review. The staged twin has 35 rotary grip widths matching their individual outlines within 0.01 mm.
