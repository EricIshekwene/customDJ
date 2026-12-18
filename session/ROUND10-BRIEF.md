# Round 10 brief: polish found while taking screenshots for the owner

Read first: `session/ROUND8-BRIEF.md` (working rules, browser-check recipe), `session/ROUND9-BRIEF.md`, and
`app/src/core/BODY.md`. Round 9 is pushed and deploying from main. Dev server at http://localhost:5190 (do not start
or stop it). The parent owns git. Be economical: your own tests while you work, `npx tsc -p tsconfig.app.json
--noEmit` and `npx vitest run` (from app/) once at the end. Deadline 45 minutes. Every fix gets a test or a looked-at
picture. Screenshots the parent took are in `/tmp/shots9/` (LOOK at 03, 04 and 07).

**CORE10**: app/src/core/** except core/library/**, app/src/play/**, and app/src/ui/guide/sizing.ts.
1. Size tile prices look wrong on Two-deck essentials > Platters and jogs (`/tmp/shots9/03-guided-size-cost.png`):
   Mini 60 mm and Compact 100 mm both say "−$108 est.", 5 inch "−$85", 7 inch "+$108". Trace `previewParamChange`
   and the tile text; the numbers must be the real change of the estimate's total, monotonic with size, and the
   same number the toast quotes after the tap. Test across the jog, tempo fader and pad size options.
2. Auto-arrange on a real unit: the Performer comes out 810 x 596 mm instead of 783 x 376. Auto-arrange on a layout
   that fits must keep the body size (arrange inside it, keep panels with their parts); grow only when the parts truly
   do not fit, and say so. Test on the Performer, Rane Four, FLX10 and CDJ-3000 styles.
3. Add `ChassisSection.frontExtend` (0 to 20 mm, the mixer nose) and `chassis.feetWidth` to the types, sanitize
   (kept, clamped, round-trip test) and BODY.md.

**THREE10**: app/src/three/**.
1. Guided camera framing puts the model under the floating panel (`/tmp/shots9/03`, `04`: the focused part and half
   the unit sit behind the right-hand panel). The canvas spans the window behind the floating cards: frame inside the
   VISIBLE stage area (read the rectangles of the panel, header card and toolbar from the DOM, or a rect the UI
   publishes; use `camera.setViewOffset` or shift the target) for every focus, Fit, Top, Front and Back, at 1440x900,
   1024x768, 800x600 and on a phone (where the panel is below). Pictures LOOKED AT.
2. Dark mode: white backlit keys bloom into blobs (`/tmp/shots9/07`): lower white emitters, threshold the bloom so
   legends stay readable, keep pads and rings glowing; the frame loop must settle (an earlier check saw 30 fps still at
   11 to 14 s after a change in dark mode: trace it and stop it, `wake()` only while something animates).
3. Rear sockets drawn in two rows when `socketsFit(build).rear.rows === 2` (from core/system).
4. Brushed metal shows heavy streaks from above (CDJ-3000 and Mixtour Pro styles, and the Two-deck essentials top in
   `/tmp/shots9/01`): fix the texture scale or anisotropy so it reads as fine brushing.
5. Draw `frontExtend` (mixer nose) and `feetWidth` once CORE10 adds them (read defensively).

**UNITS10**: app/src/core/library/**, tools/library/**, tools/compare/**, session/ref-photos/**,
session/LIBRARY-COVERAGE.md.
1. `buildRecord` (or the library load path) applies `getModuleDef(type).upgrade?.(params)` so library jogs show their
   real centre display in the editor; keep the round-trip test meaning "sanitize changes nothing" (upgrade at
   conversion time in `tools/library/convert.mjs`, so data.json already holds upgraded params).
2. The Performer's mixer section gets `frontExtend: 7`; check other hand-laid units with a nose.
3. Size outliers still open: TX-6, GO-DJ, KAOSS DJ, DJControl Mix, DJControl Starlight, DJ2GO2 Touch (and any other
   unit over 1.3x its carried size): smaller parts, pocket spacing, or correct the carried size with an honest grade.
4. `node tools/library/convert.mjs`; library and round-trip tests; re-shoot `tools/compare/performer.sh` and the
   Rane Four comparison at the end and LOOK at them (private pictures stay git-ignored).

Final report at most 150 words: per task DONE (how verified) / PARTLY / NOT DONE, needs in other files, picture paths.
