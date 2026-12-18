# Round 15 brief: what the final pass found

Candidate base: `f1651e3` (round 14 linked parts + fix 16). Findings to fix, by file:
`session/USERTEST-A-beginner.md` (SF-n), `session/USERTEST-B-body-first.md` (B-n, S-n), `session/USERTEST-C-real-unit.md`
(C-n, called UC-n here so they do not clash with the code critique), `session/CRITIQUE-1-code.md` (C1-n),
`session/CRITIQUE-1-design.md` (its numbered should-fix list, called D-n here), and the user-testing thread (R14-n, below).
Read the findings you own in full (repro steps are there), plus `session/LINKED-PARTS.md` and `app/src/core/BODY.md`.

Standing rules (all agents): the parent owns git (no add/commit/stash/checkout/reset). The dev server on :5190 serves this
tree and :5191 is the parent's; never start, stop or kill a process you did not start. The repo is PUBLIC: no real product
photos, maker logos, manuals or third-party screenshots in tracked files; real gear is "in the style of", never
affiliated. Owner's UI rules: desktop is model left, all editing right (from 720 px); parts dragged from the right onto
the model; guided, tailored editing with the camera moving to the part, no generic forms; Apple first, then Nike and
Resend; every new UI piece gets Mobbin references first (one locked, two considered, appended to session/DESIGN-REFS.md;
copy any `ai_usage_notice` word for word into your report); dark mode is the app's theme only and nothing on the device
glows except the jog's "Glow under the wheel". Linked parts: the unit always makes sense, the current edit gets what it
asks while staying buildable, earlier choices (the body first) win, the body never grows without the person's tap, only
a truly unusual (Advanced, forced) move is shown as is. NORTH STAR (owner): every component is user-made or picked from
an existing device ("the tempo slider from the FLX4").

Work economically: focused tests while you work, then `npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run` from
`app/` ONCE at the end (1,030 passed at f1651e3). Failures in files you do not own are others' in-progress work: name
them. Browser checks with headless Chromium on :5190 (`require('playwright')`, `--use-angle=swiftshader`, slow; wait for
renders; the machine is shared: no speed verdicts from the browser). Pictures under `/tmp/<agent>/`; LOOK at each before
you claim it. Deadline 75 minutes. Final report at most 200 words: per item DONE (test or picture) / PARTLY / NOT DONE,
exports others need, changes needed in files you do not own, test counts.

User-testing thread findings at 21b73ed (some may already be fixed by fix 16; confirm first, then fix what remains):
- R14-1: a body the person set (Width 600, Enter) still grows on "Add an effects unit" (648 wide), the toast says only
  "Added Effects unit · +$70 est.", no "Body grows" offer.
- R14-2: real units do not keep their body: PERFORMER style, Add a component, Hot cue buttons then Loop controls gives
  875 x 406 and shifts all 81 parts; the card says "includes +$39 est. for a bigger body" but nothing asks.
- R14-3: a reload drops Advanced mode: "1 set your way" disappears, the only offer undoes the forced choice, Review has
  no "Set your way" list. Remember the mode (and the step and chapter) across a reload.
- P3: build check says "Fix it in the Layout step" / "in the Engrave step" (no such steps now); nothing shows while the
  band slider is held between stops, only on release; loading a build code whose picture is missing says only "Build
  loaded" (every load path must add the missing-picture note).

## CORE16-A (linked parts, store): `core/store.ts`, `core/links/**`, `core/room.ts`, `core/fitpart.ts`, `core/types.ts`, `core/system.ts`, new core tests

1. Every action that can grow the body asks first when the body is set or the unit is real: B1 (Add main screen), B2 and
   S1 (mixer channel count and deck count tiles), R14-1, R14-2, S3 (pad grid "No room on this body" with no way
   forward: offer the smaller grid that fits, or "Body grows N mm"; tapping must never do nothing), UC2 (a smaller jog
   grows the body and the unit's own jog no longer fits). Fit around first, smaller version next, then `offerGrow`.
   Add a property test: on a pinned body and on 6 real units, no store action except the grow tap or an explicit body
   edit changes the body size (all adds, bundles, duplicates, guide tiles, count tiles, inspector, fixes).
2. B3: "Put it back in line" on a pad grid dragged under the jog repairs it (the message about the band edge was wrong).
3. S2: inspector change to deck 1's jog on a mirrored board changes deck 2 (or says why not).
4. C1-1: a slider that sets several parts at once keeps the value on all of them on release. C1-2: text and colour
   fields close their undo step (each finished edit is one Undo, never shared with the next edit). C1-3: the limit
   message names the value the build really has. C1-4 and S4: a slider past its limit clamps and says so (fast or slow
   drag). C1-5: cap a build code's size so it can never exceed storage; a failed save tells the person. C1-10: the
   clamp on a typed number under 40 ms on the Performer, and make the P8 timing test robust (median of several runs).
5. R14-3 / S6: persist the detail mode (store) across reloads; tell UI16 the key so the step/chapter are kept too.
6. S1: after 4 decks the app says the decks "were moved by hand" when nothing was: fix the message.

## CORE16-B (rules, price, place, sanitize, resolve): `core/rules/**`, `core/pricing/**`, `core/place.ts`, `core/sanitize.ts`, `core/defaults.ts`, `core/spots.ts`, `core/resolve.ts`, `core/arrange.ts`

1. C1-6: sanitize clamps every body size to the same limits the rules use; publish one limits table the 3D reads (tell
   THREE16 the export; the 3D lets feet reach 70 mm, rules say 30).
2. C1-7: price, power and weight include the body features the 3D draws (LED strip, ribs, plates, feet, mixer nose),
   at believable cost (knowledge/07 anchors). D-11: the breakdown line "Made-to-order margin" ($440) reads badly; fold
   the margin into the lines or name it plainly ("Assembly and testing"), still labelled an estimate. UC6: the Compare
   copy must agree with its own numbers on players and mixers.
3. C1-9: memoize `resolveBuild`, `validate` and `priceBuild` by build identity (WeakMap) so every component reading
   them on a drag frame costs one computation.
4. SF-1: a dragged pad bank on a two-deck build lands on deck 1 or 2 (the deck it is dropped on), never a new deck 3;
   the build check's fix for a deck-less part offers "Move to deck 1/2" before "Add a deck". UC3: a dragged part lands
   where it is dropped, not in the opposite corner.
5. SF-4: the "Front centre" engraving spot never sits under the crossfader (spots must avoid parts).
6. UC10: the build check on a freshly loaded real unit says which parts share space, and real units should not raise
   it at all where the real unit is like that (mark as the unit's own limit, not a warning).
7. S5 and P3 wording: Review and build check point to steps and chapters that exist ("Build, Layout" is gone: say
   "Build, All parts" or the chapter), and "closer than usual" is wrong when parts fully overlap.

## PARTS16 (NORTH STAR: parts from other units, inspector, right-click): `ui/Inspector.tsx`, `ui/menu/**` (the right-click menus), new `ui/PartPicker.tsx`, new `core/library/parts.ts`, new tests

1. UC1: "Use a part from another unit". For the selected part (or from All parts and the right-click menu), list the
   same kind of part from the real units in the library ("Jog wheel in the style of the PERFORMER", "Tempo fader in the
   style of the FLX4"), grouped by unit, searchable, with a small preview of size and look, and swap it in: the part
   takes that template's settings and goes through the store's make-room path (fit, smaller, offer to grow). The
   build's part remembers where it came from ("from the PERFORMER style") in the inspector. Also from search (tell UI16
   the action id to add). Mobbin first (a picker of variants from a catalogue).
2. D-4: the inspector stops being a generic form: pad grid as tiles not a dropdown, deck choice only among the decks the
   build has, grouped sections, the same tailored controls the guide uses where they exist.
3. UC9: right-click menus fit the thing clicked: a round jog, a channel strip, a knob, a fader, a screen, the body each
   get their own useful actions (e.g. jog: size, ring, centre display, use one from another unit; strip: add EQ band,
   match all strips; body: tilt, feet, fit body).

## UI16 (flow, screens, copy): `ui/**` except Inspector.tsx, `ui/menu/**` and PartPicker.tsx; plus `core/search.ts`

1. Design D-2, D-3: fewer navigation layers before the first choice (phone gets far more than 250 px for options);
   the chapter row never clips, hides on non-part chapters, marks the real current chapter.
2. D-5: Connect becomes tailored, not a text form (show the rear wall with the sockets, tiles per choice). D-6 dark mode:
   tile wells that glare, black swatches that vanish (outline them). D-7 option tiles: less copy, even heights. D-8
   material tiles show the material. D-9 Review: one estimate disclaimer, one build-code card, a proper Start over
   button. D-10 Start: one decision at a time, one primary button.
3. SF-2: Pads chapter with two banks per deck says "Choices apply to all 2 decks" and lists Deck 1 bank 1, bank 2.
   SF-3: Next from All parts goes to the next unfinished chapter, then Finish and Engraving, never skipping to Connect.
   SF-5 and P3: Load a build code on Start and in Ctrl K search; every load path adds the missing-picture note.
4. UC7: search asks before replacing an edited build with a real unit (as the Start list does). UC8: search "top
   colour" lands on the setting, scrolled into view.
5. R14-3: keep the step and chapter across a reload (CORE16-A persists the mode). P3: while the band slider is held
   between stops, say what letting go will do ("Let go to keep 45 %, your way").
6. Add PARTS16's "Use a part from another unit" to search when its action lands.

## THREE16 (3D): `three/**`

1. D-1: chapter close-ups keep the whole part and its deck partner on screen, never under the panel or off the left
   edge; a body that just grew stays in view (frame to the model area left of the panel).
2. C1-8: a colour or glow change must not redraw every part's printed legends every frame (cache textures by content).
3. C1-6 3D half: read the one limits table from CORE16-B (feet up to the rules' limit).
4. D-6 3D half if any (black finishes readable in dark mode without glow: the app background, not the device, changes).

## LIKE16 (likeness of real units): `core/library/**` (except the new parts.ts), `tools/library/**`, `session/LIBRARY-COVERAGE.md`

1. UC4: the CDJ-3000 style reads as a CDJ-3000 in the three places a DJ looks first (see USERTEST-C for which).
2. UC5: the Xone:92 style: right colour, mic and return faders, filter columns.
Regenerate with `node tools/library/convert.mjs`; compare against the private reference photos under
`/mnt/project-files/gear-builder/device-dossiers/<device>/raw/` (network mount: trailing slashes, only the folders you
need; never copy them into the repo) and the dossier layouts (`dossier.json`) where a dossier exists; show ours beside the
real one in `/tmp/like16/` only.
