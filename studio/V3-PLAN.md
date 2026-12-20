# CustomDJ V3 plan

Build one instrument by combining geometry and working controls from several devices. Retain the original editor, the Round 15 branch, Performer V1 and Performer V2 as independent rollback points. V3 starts at Performer V2 commit a93f63e.

## Parallel work

1. **Catalog** — inventory measured presets and individual templates. Normalize dimensions to millimetres. Keep the source, original instance, component type, style, footprint, intended action, movement and estimates. Distinguish measured devices from entries with only market metadata.
2. **Geometry** — prepare repeatable Blender assemblies from the device dossiers. Start with the Performer, Four, FLX4, S11 and CDJ-3000. Extend the factory across controllers, mixers, players and turntables. Reuse original meshes and generated artwork, never redistribute private references.
3. **Builder** — load a complete instrument or an empty panel. Inspect a part, audition a donor, swap or move it, change finishes, add controls and combine sections. Carry the action with the target when a part is replaced. Provide independent undo, saved designs, a dimensioned layout and 3D export.
4. **Playback** — share one audio clock between the model and the deck controls. Expose the assignment on each playable part. Keep unsupported physical functions explicit.
5. **Review** — independently compare exported models with the reference data, exercise the editor and audio, fix issues and rerun. Save original renders at milestones. Keep failures in a review queue, separate from models with evidence.

## Acceptance criteria

- Preserve all 187 Rane Four controls across the three faces and the two published 215.9 mm jogs as benchmark checks. Its recorded median 0.17 mm and p90 0.53 mm errors apply to the original lit keys and pads. Use the actual uncertainty of each other source.
- Follow the dossier method for three independent reference views with six or more landmarks per view. Aim below five pixels for maker renders and ten for photographs. Report missing views separately. A good camera fit alone cannot establish surface finish, product authenticity or manufacturability.
- Grade geometry using the actual exported assemblies. Check finite extents, unique IDs, complete placement, mapped controls, fader travel and available reference measurements. Keep original and recomputed evidence separate.
- Check transverse swaps at their real size, including edge clearance. Flag new collisions. Keep limits on unmeasured mounts, cap travel, source clearances, wiring and CAD fit in the report.
- Exercise save, reload, undo, switching presets, assembly, playback and exports. Verify that V2 and earlier work still open. Package only local code and original outputs.

## Scope

Local work only. No production deployments, customer communications or changes to other projects. Stop work at 70% weekly usage so 30% remains. Save checkpoints with remaining gaps. No model receives a physical production sign-off from a visual test.
