# CustomDJ assembly review

Printed lettering belongs to a physical surface. Build its artwork into the material of the actual cap, dial, lens, or panel. Preserve the finish across the whole face. Keep illumination inside the measured glyphs or light windows. Moving parts carry their own markings through travel, swapping and export. Never place a separate rectangle, disc, floating text mesh or image plane over a part to simulate print.

Check the source drawing and oblique photos for the shape, colour, relief and location of each marking. Only model a separate badge or light pipe when the reference shows a separate part. Record the reason and measured construction. Functional screens can have an active layer behind their cover. Preserve blank faces where specified. Avoid repeating a cap legend on the chassis, including on custom layouts. Keep line breaks in artwork out of material names.

## Required evidence

1. Validate the exported GLBs with factory/validate.py and lab/print-check.mjs. Use the regular packer and editor export path for assembled builds. Run npm test. Never bypass a failure by renaming a surface or deleting an expected marking.
2. Take matching before and after close-ups. For transport keys use inspection/dial_views.py with --mode transport. Keep the private reference material outside the repository.
3. Run lab/evidence.mjs and take all ten camera views of each changed assembly, including hybrid examples. Use lab/browser-shots.mjs on loopback and lab/process-shots.py for WebGL, or lab/angles.py, lab/visibility.py and tests/visual/sheets.py for Cycles. Refresh lab/evidence.mjs. Inspect the assembled model in the live editor too. The editor changes some lighting and materials during playback.
4. Open each numbered sheet. Review three views for every installed part and additional angles for hidden or uncertain surfaces. Check for clipped text, solid colour patches, blank symbols, duplicates, glare, floating controls, incorrect placement and motion. Rebuild and repeat if any issue is found. Record the sheets actually inspected with lab/record-review.py and the WEBGL=1 flag for browser sheets. Mention unresolved issues. A changed model or changed sheet needs fresh review.
5. Report image coverage, visual findings, landmark matches, and automated checks separately. A generated screenshot, a passing camera fit or a textured mesh alone cannot establish visual approval. Only claim a complete visual review when each part in that assembly has current inspection evidence and all findings are resolved.
