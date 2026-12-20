# Rotary assemblies

The part survey covers 962 knobs, encoders and rotary selectors across the 50 devices listed in `dial-report.json`. The separate Performer twin has four additional measurements. It is outside the Blender factory update. All 962 factory measurements have a drawing or photo source tag. Native top references were also reviewed at the component level. Of the 962 projected annuli, 436 have a strong edge consistent with the target. Several sources show a second visible ring, the upper crown, a deep shadow or a printed scale. The strongest edge is ambiguous or absent for the rest. The original dimensions remain authoritative for those changes. The result measures conformity to that data and does not certify photographic likeness.

The first isolated export changed the envelope of 950 controls. The 50 GLBs passed the factory validator, including 6,278 control instances, 262 sliders, 76 rotors and 62 displays. No calibrated control center moved. The largest height change of 0.064 mm was pointer relief on a new FLX10 cap. Six browse clusters and four chrome grips bypassed the standard shoulder and are marked for a separate pass. Two FLX6 merge controls already had a larger light guide, which was retained. The optical or enclosing ring has its own dimension in the full-envelope comparison.

For repeated checks, use a private baseline GLB directory and a separate trial directory. Generate the scope from local evidence.

```sh
python dialsurvey.py --out "$SCRATCH/survey.json"
jq -r 'keys[] | select(. != "rane-performer")' "$SCRATCH/survey.json" > "$SCRATCH/scope"
python dial_compare.py --baseline "$BASELINE" --trial "$TRIAL/dist" --survey "$SCRATCH/survey.json" --out "$SCRATCH/comparison.json"
```

Build only the IDs in the scope file with the factory build script. Set `FACTORY_OUT` to the trial directory. `DIAL_SURVEY=stock` skips these geometry changes, providing a second reproducible comparison with the same other factory settings. The profile test rejects motion of a center over 0.01 mm and unintended height changes over 0.2 mm. Width differences over 0.1 mm are reported for investigation.

The FLX10-specific dial profiles replace the generic base and grip. The Browse crown, socket, Jog Feel skirt, smooth blade selectors and general rotary shoulders use individual measured diameters. Fine flute count, lower taper, indicator thickness and concentric machining are estimates. The other devices keep their established caps and receive a low concentric shoulder. None of the new geometry imports a maker asset. Print spacing and clearance against nearby keys require separate tests.
