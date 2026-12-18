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
