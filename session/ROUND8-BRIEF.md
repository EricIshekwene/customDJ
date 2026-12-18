# Round 8 brief (read fully before you touch anything)

Read first: `session/ROUND5-BRIEF.md` (how to run the app, browser checks, working rules), `session/ROUND7-BRIEF.md`
(contracts from last round), `app/src/core/BODY.md`, `app/src/core/catalog/extra/READY.md`, `session/DESIGN-REFS.md`.
Repo `/home/user/gear-builder`, app in `app/`, dev server already running at http://localhost:5190 (do not start or stop
it; never kill processes you did not start). The parent owns git: do not stage, commit, branch or push.
The site is now live from this repo's main branch, so nothing half-done may break the build: `npx tsc -p
tsconfig.app.json --noEmit` and `npx vitest run` (both from `app/`) must pass when you hand back.

Standing rules: plain beginner-friendly words in the UI, sentence case, no brand names except in the "in the style of"
real-gear list, every price reads "est.", no network at runtime, all 3D procedural, reduced-motion respected, split
layout (model left, all editing right) from 720 px, phone layout below. Every front-end component gets Mobbin references
BEFORE it is built (owner's rule): tools `mcp__Mobbin__search_screens` / `search_flows` via ToolSearch; task_intent
exactly "Redesign the front end of a 3D product configurator web app for custom hardware in a clean Apple-like style";
one locked reference and two considered per slot, appended to the END of `session/DESIGN-REFS.md` in its table format.
If a Mobbin result carries `ai_usage_notice`, copy its `text` word for word into your final report.
Check everything in a real browser with real clicks (Playwright, `page.routeWebSocket(/.*/, () => {})` before goto,
chromium args `--use-gl=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`, localStorage
`gear-builder.welcome.v1` = `1`), save pictures under `/tmp/<your-name>-agent/` and LOOK at them with the Read tool.

## The owner's words (Eric, 5:34 to 5:40 PM, using the app)

1. (picture of a trash icon and an up-chevron in a part card header) "this collapse button isnt working on the editor"
2. "there is no way in the layout for me to edit the body or the chassis like adding legs or how slim it is or things
   like that" then: "actually i found the place for me to edit the body it is in look but that seems so disconnected
   from layout, cant these two be combined into one, and even engrave"
3. "we need to add dark mode for led glow as well"
4. "for the engraving it should allow me to select a surface to engrave i should be able to engrave most surfaces here
   just not smaller button or things like that"
5. "tilt just lifts the controller it doesnt make it slanted like it should"
6. "the bpm should change with tempo sliders"
7. "i should be able to change the display in the middle of the jog wheel in general the jogwheel need to be way more
   editable"
8. "i also need a search feature to be able to edit something directly"
9. "if i right click on something it should show me options depending on the thing to auto arrange delete or edit or
   things like that"

Earlier the same day, still binding: editing must feel guided and animated (camera goes to the piece being edited), no
generic forms, every flow tailored to the kind of gear; a loaded real unit must look like the real thing.

## Decisions the parent already made (build to these)

- ONE editing step. The steps become: **Start** (base or real gear) → **Build** → **Connect** → **Review**. Build holds
  everything that was Layout, Look and Engrave as chapters of one guided sequence: **Body** first (size, how slim,
  tilt, raised rear, feet and legs, end rails or cheeks, panels), then the part chapters for that kind of gear (as in
  `ui/guide/flows.ts`), then **Finish** (colours, materials, skins, lighting colour), then **Engraving**, then
  **All parts**. The chapter rail must make Body, Finish and Engraving reachable in one click from anywhere in Build.
- Dark mode is one switch (sun and moon) on the stage toolbar, remembered. It turns the room dark, makes every LED, pad,
  ring, screen and backlit key glow, and switches the app chrome (cards, panel, sheets, toasts) to a dark theme so the
  white panel does not blind the scene. It replaces the old "club" lighting switch if they overlap.
- Engraving surfaces: top panels (each section), front wall, rear wall, left side, right side, cheeks or end rails, and
  large part faces (platter or jog top, a mixer or deck panel plate, a screen surround). Not on keys, pads, knobs,
  fader caps or anything under about 30 x 12 mm. Data: `Engraving.surface` = `'top' | 'front' | 'rear' | 'left' |
  'right' | { part: moduleId }` (CORE owns the type; old engravings read as `'top'`).
- Tilt means the whole unit slopes: rear edge higher than the front, front edge stays on the desk, and rear legs or a
  wedge visibly hold it up. Height limits and "published height" maths use the slanted shape.
- Search: one field, opened with Cmd/Ctrl+K, `/`, or a search button in the panel header. It finds parts on the board
  ("deck 2 pads"), settings ("jog colour", "tilt", "feet"), actions ("auto arrange", "dark mode", "add fader"),
  catalog parts and real gear. Enter jumps to that chapter and control with the camera on it, or runs the action.
- Right-click (long-press on touch) on a part: Edit, Duplicate, Move to front wall or back to top (when allowed),
  Engrave this (when large enough), Nudge to grid, Delete. On the body or empty faceplate: Edit body, Add a part here,
  Auto arrange, Fit body to parts, Engrave here, Reset view. On an engraving: Edit, Move, Delete. Same menu from a
  "more" button on list rows and with Shift+F10 or the menu key.

## File ownership (stay inside yours; report needs in other files, do not edit them)

- **CORE**: `app/src/core/*.ts` at the top level (types, defaults, sanitize, store, place, resolve, primitives,
  arrange, describe, system, templates and their tests), `app/src/core/rules/**`, `app/src/core/BODY.md`,
  new `app/src/core/search.ts`, new `app/src/core/menu.ts`.
- **PARTS**: `app/src/core/catalog/**`, `app/src/core/pricing/**`, `app/src/play/**`; in `types.ts` only the
  Primitive types and ModuleDef (small exact edits, CORE edits the rest).
- **THREE**: `app/src/three/**`.
- **UX-BUILD**: `app/src/ui/Panel.tsx`, `ui/StageArea.tsx`, `ui/steps/**`, `ui/guide/**`, `ui/uiState.ts`,
  `ui/css/29-guide.css`, new `ui/css/31-build.css`.
- **UX-TOOLS**: every other file under `app/src/ui` (Inspector, CatalogSheet, Toolbar, Toast, BuildCheck, library/,
  controls/, useShortcuts, icons, ...), new `ui/command/**`, `ui/menu/**`, `ui/theme/**`, new `ui/css/32-tools.css`
  and `ui/css/33-dark.css`, `tools/verify.cjs`. Add your css @imports at the end of `ui/ui.css` (UX-BUILD adds
  its own line there too: edit only your own line).
- **UNITS**: `app/src/core/library/**`, `tools/library/**` (including all flagship files), `tools/compare/**`,
  `session/ref-photos/**`, `session/LIBRARY-COVERAGE.md`.
- **REVIEWER**: read only; writes `session/REVIEW-5.md`.

## Contracts (so nobody waits)

- `Engraving.surface` as above, plus `x`, `y` in mm in that surface's own top-left frame. CORE exports
  `surfacesOf(build): Array<{ id, label, kind, w, h, part? }>` and `surfaceSize(build, surface)` from defaults.ts
  within the first 10 minutes, and writes them into BODY.md.
- THREE exports from `three/drop.ts`: `clientToSurface(e) → { surface, x, y } | null` (already there for walls: extend
  to sides and large part faces) and from `three/shared.ts` a tiny zustand store `useStagePointer` with
  `context: { kind: 'part' | 'body' | 'engraving', id?, surface?, x, y, clientX, clientY } | null` set on right-click
  and long-press (and cleared by the UI), plus `hoverSurface` set while engraving placement is active.
- Dark mode state lives in `ui/uiState.ts` as `dark: boolean` with `setDark` (UX-BUILD adds it in the first
  10 minutes, persisted under localStorage `gear-builder.dark.v1`, default: follows the system setting). THREE reads
  it through a prop already passed for club lighting (`club`): UX-BUILD passes `dark` to the stage the same way;
  THREE must treat `club || dark` until the old switch is removed. The root element gets `data-theme="dark"`.
- Play BPM: PARTS exports from `app/src/play` a `useDeckBpm(deck)` hook and `deckBpm(deck)` getter: base BPM x the
  tempo fader position within the selected range; 3D screens and the jog display read it (THREE), the Play hint may
  show it (UX-BUILD).
- CORE `search.ts`: `buildSearchIndex(build)` and `searchBuild(index, query)` returning ranked
  `{ kind: 'part' | 'setting' | 'action' | 'catalog' | 'gear', id, title, subtitle, chapter?, moduleId?, param?, run? }`;
  catalog and settings entries come from the ParamDefs so every editable option is findable. `menu.ts`:
  `menuFor(build, target)` returning the item list (id, label, enabled, reason when disabled, danger) for the
  right-click menu, and `runMenu(id, target)` calling store actions. UX-TOOLS renders both.
- Jog: PARTS documents every new jog param at the top of READY.md under "New in round 8" within 15 minutes
  (`display`, `displaySize`, `displayContent`, `displayColor`, `sideDots`, and so on) so THREE and UX can build to it.

## Hand-back

Final report, at most 220 words: per task DONE (how you verified it) / PARTLY / NOT DONE, exports others need, changes
needed in files you do not own, and the paths of your most telling pictures. Deadline: 60 minutes after you start.

---

# RESUME (2026-12-18, 00:15 UTC): read this part carefully

The first round 8 engineers were cut off about halfway by a usage limit. Everything they did is in the local commit
`3b849bb` ("Round 8 checkpoint"); the tree compiles and 687 tests pass. You are the replacement for one of them.
**Start by finding out what is already done in your files**: `git -C /home/user/gear-builder show --stat HEAD`,
`git -C /home/user/gear-builder diff HEAD~1 HEAD -- <your files>`, and the docs they updated (BODY.md section 9 and
the tilt section, READY.md "New in round 8", DESIGN-REFS.md end, `/tmp/uxbuild-agent/VERIFY-CHANGES.md`,
`/tmp/uxbuild-agent/COLLAPSE.md`, pictures in `/tmp/three8-agent/`, `/tmp/uxbuild-agent/after/`). Do not redo finished
work; verify it, then finish what is missing. Usage is limited: be economical (no repeated full-suite runs while you
work; run your own tests, then the whole suite once at the end).

Ownership is unchanged (see "File ownership" above; `ui/steps/Build.tsx`, `ui/guide/Body.tsx`, `Engraving.tsx`,
`Finish.tsx`, `goTo.ts` belong to UX-BUILD; `ui/command/**`, `ui/menu/**`, `ui/theme/**`, `controls/Grouped.tsx`,
`controls/optionArt.tsx` to UX-TOOLS; `core/body.ts`, `core/search.ts`, `core/menu.ts` to CORE; `catalog/wording.ts`,
`catalog/extra/round8.ts` to PARTS; `three/Surfaces.tsx`, `three/tilt.ts` to THREE; `tools/library/flagships/*.cjs`
to UNITS).

## Full task list per owner (the original prompts, condensed; plus the round 7 user-test findings)

User-test findings are in `/mnt/project-files/gear-builder/user-testing/FINDINGS.md`, section "Round 7" (ids R7-1 to
R7-6; pictures in `/mnt/project-files/gear-builder/user-testing/round7/`).

**CORE** (types, defaults, sanitize, store, place, resolve, primitives, arrange, describe, system, templates, rules,
BODY.md, body.ts, search.ts, menu.ts)
1. Engraving surfaces end to end (`Engraving.surface`, `surfacesOf`, `surfaceSize`, sanitize, store actions
   `addEngraving({surface,x,y})`, `updateEngraving`, `moveEngravingToSurface`, deleting a part moves its engravings to
   'top' with a note, round-trip test per surface).
2. Tilt honest in data (`tiltRise`, overall height, limits clamp with a note, rear support / legs documented).
3. Body editable like a product: `setSlimness`/`slimnessOf`, feet, rear legs, end caps, corners, `sectionPreset`,
   undoable store actions with transient variants.
4. `search.ts` (`buildSearchIndex`, `searchBuild`: parts on the board, every param, body/finish/lighting/engraving/
   connection settings, actions, catalog, real gear; synonyms; typo tolerance; jump hints) with tests.
5. `menu.ts` (`menuFor`, `runMenu` for part, body, engraving targets; enabled flags with reasons) with tests.
6. Leftovers: resolve routes `layout.providesFor` into channel/deck caps; primitives pad size; `addCost` uses
   `addedPrice`; real types for the rich verdict fields; a fix that removes its own problem is never refused because a
   different, already-true problem surfaces; `fit.sockets` rule.
7. NEW from the user test: **R7-1** a size change made from the guide (bigger platter, longer fader, bigger pads) must
   make room for itself: export `setParamMakingRoom(moduleIds, key, value)` (or extend `setParam` with an option) that
   nudges neighbours, re-tidies that deck or grows the body, and reports in `lastLayout` ("Body grew 40 mm wider,
   +$30 est."); export `previewParamChange(build, moduleIds, key, value) → { grows, issuesAfter, priceDelta }` so a
   tile can show the cost before the tap. A guided choice must never leave new errors. **R7-2** changing the deck
   count must be reversible: 2 → 4 → 1 → 2 returns the same layout, body and price as the start (re-fit the body when
   decks are removed, re-tidy); 4 decks adds the matching channel strips (or the decks-to-channels rule says why not).
   **R7-3** "Mirrored" and "Same both sides" must actually move the parts (deck 2 mirrored = deck 1's layout reflected
   about the deck centre line; same = translated copy), export `deckSymmetry(build) → 'mirrored' | 'same' | 'custom'`
   for the tick. **R7-5 / B10** the pill and the sheet must never disagree: one status line derived from the same
   verdict (if the headline is "Playable, with limits" the status may not say just "Complete"; pick consistent words,
   document them in knowledge/05-validity-rules.md and tell UX-TOOLS in your report); role banks on channels 2+ must
   count as channel strips (Performer: "Deck 2 has no channel strip" while four strips are drawn) and a headphone
   section on the front wall counts as headphone cue.

**PARTS** (catalog, pricing, play; Primitive types and ModuleDef only in types.ts)
1. The jog wheel as a custom-shoe-builder part: grouped params (Size, Top, Centre display, Rim, Lights, Feel) with
   beginner names and help, each resolved to the jog primitive, priced; old params still read; platter shares what
   makes sense.
2. BPM follows tempo: `useDeckBpm(deck)`, `deckBpm(deck)` in app/src/play, live BPM = base x tempo position x range
   (down is faster), pitch bend, 33/45, audio follows; fader drags on the model in Play drive it; tests.
3. Performer gaps: flat paddles in a well, edge-lit and white backlit keys, meter colours, second legend line and
   colour, tick scales, mixed knob sizes and empty bank cells, knob caps to 18 mm, headphone and mic sockets as
   front-wall parts, pad-strip text param, `engravable` flag.
4. Per-kind wording (no "the usual controller length" on a turntable), jargon sweep; **R7-4** "J-shaped" and every
   choice option has a one-line description.
5. Pricing for all of it plus body keys from BODY.md; templates keep their prices to the cent.
6. Un-skip the role-bank test once resolve routes `providesFor`.

**THREE** (app/src/three/**)
1. Tilt: the whole unit slopes about the front bottom edge, rear legs or wedge reach the desk, shadows, drag at 15°.
2. Dark mode with real LED glow (bloom or a cheap fallback), 400 ms fade, light mode unchanged.
3. Engravings on every surface (top sections, walls, sides, cheeks, round jog tops that spin in Play), hover highlight
   in placement mode (`useStagePointer.hoverSurface`), ghost text, drag across surfaces, `clientToSurface`.
4. `useStagePointer.context` on right-click and long-press (kind, id, surface point, client coords; not after drags).
5. Draw every new jog field; the centre display and every deck or mixer screen show the LIVE BPM from
   `useDeckBpm`/`deckBpm` (redraw only when the rounded value changes); fader drags in Play reach the play store.
6. Performer leftovers: wall parts on hand-laid units, flat paddles, edge-lit keys, meter colours, second legends,
   tick scales, lit fader pills, the mixer nose (`sections[].frontExtend`), ribbed rails, feet to 70 mm.
7. Leftovers: `case 'midi-din'` in Body.ts; overlap highlight same face only; `endGesture()` after drag end; Top+Fit
   padding for tall units; calm highlight tone for guided focus; **R7-4** the zoomed model must not sit under the
   build title card (focus framing must leave room for the header card and the floating panel; measure their
   rectangles); the brushed texture shows as heavy streaks in top view (CDJ-3000, Mixtour Pro): fix the anisotropy or
   scale.
Budget report and pictures as before.

**UX-BUILD** (Panel, StageArea, steps/**, guide/**, uiState, 29-guide.css, 31-build.css)
1. One Build step (Start → Build → Connect → Review), chapters Body → parts → Finish → Engraving → All parts with the
   grouped rail; nothing from Look or Engrave lost; dark state, `goTo` in uiState.
2. Body chapter visual and tailored per kind of gear with camera moves; Finish chapter with "See it in the dark";
   Engraving chapter surface first (diagram plus tap on the model), quick spots per surface, styles.
3. Collapse buttons that work everywhere (see COLLAPSE.md), real click test.
4. Start step wording "Start from gear you know"; Play hint `playHints(build).message` and live BPM.
5. NEW: **R7-1** guided size choices use CORE's make-room path and show the cost on the tile before the tap
   (`previewParamChange`), with a toast after; **R7-3** the Mirrored / Same tiles show the true state from
   `deckSymmetry` and change it; **R7-4** platter size tiles must show different sizes (draw to scale), a chapter is
   ticked only when its "done" criterion holds (not when opened), jumping to a later chapter or step does not tick the
   ones skipped; **N22** phone editing area (228 of 664 px is too small: give the panel more room on phones).
6. Real browser walk of every chapter for five bases and 'rane-performer' at 1440x900, 800x600, 390x664.

**UX-TOOLS** (all other ui files, command/**, menu/**, theme/**, 32-tools.css, 33-dark.css, tools/verify.cjs)
1. Search palette (Cmd/Ctrl+K, "/", search button) on `core/search.ts`, grouped results, Enter → `goTo`.
2. Right-click / long-press menu on `core/menu.ts` and `useStagePointer.context`, plus a "more" button on rows.
3. Dark mode switch and full dark theme for the chrome (every step, sheet, palette, menu, toast) at 1440 and 390.
4. Grouped part editor in the Inspector (tabs from ParamDef `group`, visual tiles, swatches, sliders, text) with
   camera focus; automatic groups for big ungrouped parts.
5. Leftovers: `partName` in Toast, Add cards disabled when full, no deck pickers / deck chips on single-deck bases,
   gear picker unsearchable state and "Works with" badge.
6. NEW: **B10 / R7-5** the pill shows the same words as the sheet (use CORE's status line; never "issue" for an item
   that is only "worth a look"); the toast must not cover the Design / Play switch at 800x600 (or any size);
   **R7-6** one line in the gear picker explaining the badges (Hand-laid, Approximate, and what no badge means: give
   every row a badge), and every place that names a real unit says "In the style of", never "Based on".
7. tools/verify.cjs updated for the new flow (VERIFY-CHANGES.md) plus palette, menu and dark mode checks; run it.

**UNITS** (core/library/**, tools/library/**, tools/compare/**, session/ref-photos/**, LIBRARY-COVERAGE.md)
1. Hand-laid units keep `face`, sections, endCaps, feet and new body fields; overlap checks use real footprints.
2. Finish the Performer (front-lip headphone and mic controls on `face: 'front'`, 15 mm mixer knobs, white meters,
   flat paddles, edge-lit transport, pad-strip text, second legends, fader pills, nose, ribbed rails, feet), re-run the
   comparison, honest scorecard. **R7-5**: the Performer must load with zero warnings and headphone cue satisfied.
3. Rane Four from the dossier via `gen-from-dossier.cjs` (general, documented in FORMAT.md), checker PASS, comparison,
   NOTES-rane-four.md scorecard. Privacy rule above (no photos, logos or manuals in the repo).
4. Building blocks on the next ten hand-laid units (FLX10, REV7, CDJ-3000, DJM-900NXS2, SL-1200MK7, ONE MKII,
   XDJ-AZ, SC6000, FLX4, Xone:96), checker PASS, top views.
5. NEW from the user test: the 12 size outliers (Reloop Mixtour, TX-6, GO-DJ, Intech Grid, NS7, Mixtour Pro,
   Jogvision, DJControl Mix and Starlight, KAOSS DJ, Sixty-One, DJ2GO2 Touch); sibling-derived sizes that look wrong
   (NS7 ~760 wide, Sixty-One and Sixty-Two ~254 x 360 battle mixers, Kontrol Z2 a full two-channel mixer, XDJ-AERO and
   XDJ-R1 ~620 wide, DN-HC4500 a 19 inch rack unit, Jogvision): fix from the best source you have and grade it
   honestly ('mem' when from memory); Push 3 (one 8 x 8 grid with screen and encoders across the top), Xone:K2
   (faders above the button matrix), Mixtour Pro (too busy), battle mixer pads not all white, ONE MKII not white;
   **R7-6** the stage subtitle and any library text say "In the style of", never "Based on", and keep the word
   "approximate" where the layout is approximate; the Performer row's "real unit 783 x 402" vs build 783 x 376 must be
   explained or consistent (published size includes protrusions: say "top 783 x 376, overall 783 x 402" or similar).
6. `node tools/library/convert.mjs` at the end, library and round-trip tests pass, data.json under 700 kB,
   LIBRARY-COVERAGE.md updated.

**REVIEWER**: as in the original prompt: independent review of rounds 6 and 7 (commits `c697dde` and `f256742`),
read only, writes `session/REVIEW-5.md`.

## New deadline
75 minutes from your start. Final report at most 220 words, as above.
