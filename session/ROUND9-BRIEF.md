# Round 9 brief: fix round (review 5, leftovers from round 8)

Read first: `session/ROUND8-BRIEF.md` (how to work, ownership rules, standing rules, browser checks; the RESUME part
explains the current state), `session/REVIEW-5.md` (the independent review: findings R5-1 to R5-15), and the docs your
files rely on (`app/src/core/BODY.md`, `app/src/core/catalog/extra/READY.md`). Round 8 is committed and live at
https://customdj.vercel.app (the deploy is from the repo's main branch; the parent pushes). Dev server is running at
http://localhost:5190 (do not start or stop it). The parent owns git: do not stage, commit or push. Usage is limited:
be economical, run your own tests while you work and the whole suite once at the end
(`npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run` from `app/`). Deadline: 60 minutes from your start.
A test that skips itself counts as a failing test (R5-4). Every fix gets a test that would have caught it.

## Owners and tasks

**FIX-CORE**: `app/src/core/**` except `core/library/**` (so: top-level core files, rules, catalog, pricing,
BODY.md), plus `app/src/play/**`.
1. **R5-1 BLOCKER**: adding one part to a real unit (or any hand-arranged layout) must never re-lay the whole board.
   Order: local free spot, then grow the body at one edge (the drop path's grow), then refuse with "No room here:
   make the body bigger or drag it where you want it". Never take placeTidy's full re-tidy when `inspiredBy` is set
   or the layout is not what the arranger itself produced (`isTidy`). Test: a single add of each small part type on
   every hand-laid unit moves no existing part.
2. **R5-3**: sections move with their parts: shift by the same offset, stretch only edge sections; after any relayout,
   rebuild each section's rectangle from its member parts' bounds. Test: no part's `sectionAt` changes after resize,
   add, bundle or auto-arrange on the Performer, FLX6 and Prime 4 style units. Update BODY.md.
3. **R5-6**: the fix check must not run synchronously on every change: list issues first, check fixes lazily (when
   the sheet opens or in idle time), cached by build fingerprint. Budget test: `validate` without the fix check
   under 30 ms on the Performer in Node.
4. **R5-7**: rear-wall socket WIDTH as well as height (one or two rows as the height allows), one socket table,
   `socketsFit` imported with its real type; fix "Make the body N mm wider" or "Fewer outputs". The three mixer
   templates must then either fit (adjust their sockets or body) or not read Complete: make the templates fit.
5. **R5-13**: colour params validated as hex; `system.software` capped; sanitize idempotent (clean sections after
   scaling). **R5-14**: move the five env-gated generator "tests" in `core/catalog` to `tools/` scripts with
   `npm run gen:*` entries (app/package.json scripts are yours for this). **R4-14**: `inspiredBy` is cleared (with a
   note in the layout report) when fewer than a third of the unit's original parts remain.
6. **R5-5 (core half)**: a store action that applies several adds or removals as ONE history entry
   (`batch(fn)` or `beginGesture`/`endGesture` that the guide can call), so one Undo reverts one guided action.
7. Round 8 leftovers: `sanitizeBuild`, `newBuild` and `buildFromTemplate` apply `getModuleDef(type).upgrade?.(params)`
   (jogs from templates and the library then show their real centre display in the editor, and "Nothing" removes
   it); the layout message of `setParamMakingRoom` must quote the same price change as `previewParamChange` (today
   "+$19" vs "+$108": decide which is right, both must use the estimate's total delta); status strings never say
   "issue" (check every path; the pill, the sheet and Review must read the same words: export one
   `checkWords(verdict)` from core/rules if it is not there and tell FIX-UI); search setting titles include the part
   name as subtitle; a 332 mm platter is not "13 inch" (sizes in inches rounded honestly or shown in mm).

**FIX-UI**: everything under `app/src/ui/**`, `tools/verify.cjs`, `app/index.html`.
1. `ui/guide/flows.ts` asks the hidden jog param `center`: use `JOG_GUIDE_CHOICES` from `core/catalog/deck/jog`.
2. `steps/Review.tsx` shows `verdict.status`: use the shared check words (from core/rules `checkWords` or
   `statusLine`); pill, sheet and Review always agree, and "issue" is never shown for "worth a look".
3. The "more" (three dots) button with the right-click menu on every part row and engraving card in Build
   (`MoreButton` exists in ui/menu).
4. Dark mode: one engineer's test said the app switch left `data-theme="light"`; check with real clicks at 1440 and
   390 that the toolbar switch, the Finish chapter's "See it in the dark", the keyboard shortcut and a reload all agree,
   and that the stage goes dark with them.
5. Connect step tailored per kind of gear: a turntable is not asked about "Controller" or decks; a mixer talks about
   inputs and outputs; an add-on about USB and power. Use the base and the parts on the board.
6. **R5-5 (UI half)**: every guide action that adds or removes several parts (deck count, channel count, add-on kind
   off, AddOffer on all decks) commits as one history entry (FIX-CORE's batch action) with one toast whose Undo
   restores the build exactly. Test or real-click proof.
7. **R5-10** remove `aria-pressed` from the switch tiles; **R5-11** last output cannot be switched off (disabled with
   the reason), the power tiles show battery and USB bus power when the build has them; **R5-12** keep the current
   chapter in the list until the person leaves it; **R4-19** `27-float.css` must not select on an inline style, and
   `index.html` gets `viewport-fit=cover` with safe-area padding on phones; **R4-7** gear rows say "In the style of"
   once per list and the row title is the unit; show `sizeNote` from the library entry in the row (`gearMeta`).
8. The size tile hover preview: preview the cost on hover/focus, never apply the size before the tap.
9. `tools/verify.cjs`: keep it green; run it at the end (`node tools/verify.cjs` from the repo root).

**FIX-THREE**: `app/src/three/**`.
1. Performer and Rane Four likeness leftovers: the mixer nose (`sections[].frontExtend`), ribbed end rails, feet up to
   70 mm, wall parts (front-lip knobs and sockets) drawn on hand-laid units; meters drawn as dotted LED ladders;
   record platters drawn; the deck 1 jog screen must never render blank while its texture redraws (keep the old
   texture until the new one is ready). Compare with `node tools/compare/compare.cjs rane-performer ...` (see
   tools/compare/performer.sh) and LOOK at the result.
2. Dark mode: bloom must not wash out close-ups (scale the bloom strength with camera distance or use a threshold so
   only emitters bloom); check close-ups of pads, jog screen and meters.
3. **R5-9** the orbit drift ends after about 8 s or when the panel is idle, and the dt comment matches the code.
4. Leftovers: `case 'midi-din'` in Body.ts; the overlap highlight compares parts on the same face only;
   `endGesture()` after a drag end (one "Moved ..." toast); Top then Fit leaves room for the title and toolbar on tall
   units; a calm highlight tone for guided focus (warning tone only for problems); brushed metal must not show heavy
   streaks in top view (CDJ-3000 and Mixtour Pro styles).
5. Budget: Performer and the eleven templates in light and dark, before and after.

## Hand-back
Final report at most 200 words: per task DONE (how verified) / PARTLY / NOT DONE, changes needed in files you do not
own, picture paths.
