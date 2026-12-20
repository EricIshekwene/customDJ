# Performer V2 review

## Physical scale

| Dimension | Published in mm | GLB in mm | Difference in mm |
|---|---:|---:|---:|
| Width | 783.30 | 783.30 | 0.00 |
| Depth | 402.30 | 402.30 | 0.00 |
| Height | 109.70 | 107.79 | −1.91 |

The published dimensions come from [Rane’s FAQ](https://support.rane.com/en/support/solutions/articles/69000851441-rane-performer-frequently-asked-questions). The modeled values are the world-space extents of all mesh vertices reimported from Twin.glb into a blank Blender scene. The width sets the drawing scale. The 11 mm rear ground stud projection was estimated against the overall depth. Neither agreement independently establishes accuracy. The height retains the photo-derived deck elevation. An actual unit would resolve the foot, deck and highest control datums.

## Measurement and construction

The existing V1 survey independently located all 191 positions using four drawings. V2 reads corresponding drawing outlines and the 27 large record grooves. The second deck is a translated copy. The first pad-mode control uses its neighbor’s outline to compensate for a partial edge in the drawing. Individual control heights, fillets, material grain, LED output and lens dimensions still involve estimates.

The new jog has a fixed carrier, gasket, LCD bed and printed aperture below a round cover with a modeled edge. The screen is intentionally rectangular inside the round optic. The record and cue mark rotate around it. Its artwork is original. Browser waveforms sample demo or imported PCM audio. The static exports show an offline demo frame. The controller does not run Serato or reproduce the hardware firmware.

The model includes molded transport keys and pads, rotaries, fader stems and caps, separate FX rockers and all 21 rear assemblies. The builder supports 11 layouts, material edits and selected knob swaps. Two audio decks work. Outer mixer channels, hardware inputs, stem separation and FX processing remain visual. Paddle movement is a preview. The modular layouts are concepts.

## Verification

- 15 valid STEP enclosure solids and 105 pairs. The V1 baseline had 14 overlapping pairs. V2 has zero failures at the 0.001 mm³ threshold. See fit.csv and model/CAD_NOTES.md. This check excludes the controls, internals, modular trays and assembly motion.
- The exported GLB was checked against 82 hand-marked points. Mean projection errors were 1.00 px at the front, 1.52 px at the rear and 2.35 px at an angle. The worst angled point was 5.06 px. These comparisons test alignment, with the same reference landmarks as V1. They cannot assess physical tolerance, textures or optical accuracy.
- All 14 automated tests passed on the delivered build. They cover deck operation, PCM waveform generation, spin and scratch behavior, survey coverage, mapped gestures and the record profile.
- Browser checks included playback, changing display and time, switching modes, Inspect, cube snapping, the left, rear and underside views, keyboard search, the exploded platter and full assembly, two layout widths and the V2 comparison. Physical Mac trackpad pinch feel and Safari gesture handling still need hands-on validation. The browser uses a real-time approximation of the Cycles materials.

## Navigation design

[Camera Controls](https://yomotsu.github.io/camera-controls/classes/CameraControls.html) manages the camera target, distance and movement. The input mapping, part finder and orientation cube are local code. [Autodesk’s ViewCube study](https://www.research.autodesk.com/publications/viewcube-a-3d-orientation-indicator-and-controller/) informed the cube. [Shapr3D navigation presets](https://support.shapr3d.com/hc/en-us/articles/7873881091356-Navigation-Presets) informed adjustable input mapping. The editor exposes named sides and parts so a human or an agent can reach them consistently.

## Next accuracy checks

Measure the loaded feet, faceplate height, rotor and lens with calipers. Photograph both platters, side rails and underside under controlled light. Register close-up views against the same camera, compare silhouettes, adjust the cover reflections and sample the material finishes. Verify control travel and cap clearance on real hardware before treating the part library as a physical system.
