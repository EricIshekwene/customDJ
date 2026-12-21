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

## Phase 3 and 4 checkpoint

The local release contains 85 measured presets with 9,673 installed parts across 3,303 templates. There are nine mixed builds. Of the remaining 283 roadmap entries, 271 open as studies with substitute parts and 12 are references. Only measured presets supply physical parts. The live counts and individual limitations are in progress.html. Nine older presets still need additional calibrated views.

Open #pick/ddj-flx4 to start with a blank case. In Design, open Add a part or Swap part and choose Pick on model. Switch camera to see the front or rear. Choose Save part to keep a part in this browser. Link A + B to edit both sides. In Combine, choose Whole panel for each source to include the front and rear connections. Use Share for a standalone demo and save the editable JSON for later changes.

### Adding another measured preset

From studio, set SCR to the existing build scratch directory, OUT to the output directory, PY to the inspection Python and BP to the Blender Python. Use a separate scratch directory under $SCR/p34 for each slug. Keep originals outside source control. Follow AGENTS.md for assembly inspection, changes and before/after images.

1. Prepare the dossier, factory files, native model, mounting study, ten angles and mounted part sheets. Open every sheet. Check the live editor and all opaque or occluded surfaces.
2. Record only the pages inspected with a concrete finding. For example, for pages one through three, run `SCR="$SCR/p34/$id" "$PY" lab/record-review.py "$id" 1-3 "$observation"`. Repeat after any rebuild.
3. Run `bash lab/import-reviewed.sh "$id"`. This checks the sheet hashes and part identities, grades the references, builds selection maps and checks wall fittings and printed surfaces.
4. Verify counts against the source before adding the inventoryRow from catalog/inventory.mjs to catalog/inventory.json. Update the corresponding hardware expectations in catalog/cad.test.mjs and tests/mechanics.test.mjs.
5. Run `bash lab/verify-release.sh`. Review checks/phase-review.json alongside progress.html and the individual part views. Calibrations and geometry checks do not prove manufacturing tolerances. Current playback uses four audio decks and only assigned functions respond.

### Library and navigation follow-up

- Inspect any control, then choose Pick for a new design to open the exact installed donor in a blank case. Focus part or double-click zooms to the visible pixels of that control. Choosing a saved part or a part by name automatically picks a clear angle. Fit restores the entire view.
- Blank cases accept depths from 86 mm. Enclosures under 108 mm use smaller feet with a recess around each washer. The desktop STEP exporter checks for collisions after reimport. The dimensions of an actual instrument still require a physical check.
- For a private source audit, run `node lab/source-queue.mjs` with PY and SCR configured. RAW_ROOT can point to the private dossier directory. Only aggregate image and manual counts per device go into checks/sources.json. A label such as top can be wrong. Verify the model variant, lens and angle visually.
- The first eight batch-nine studies with outstanding presets have measured jog centers and revised case dimensions. Run `"$PY" inspection/deck-starts.py` after the source audit and inspect the overlays under SCR/sources. Image digests, manual page numbers and measured positions are tracked. Radius seeds select a circular edge, so they cannot be used as outer diameters. Case height, fine details and other controls are still approximate. The original editor retains its layouts.
- The two smallest studies use 340 × 100 mm cases. The T10 uses 950 × 353 mm from the manual on page 106, with the feet retracted. Its study case height is still an estimate. The two Party Mix models use different Y positions to leave space above the mixer on the Live.
