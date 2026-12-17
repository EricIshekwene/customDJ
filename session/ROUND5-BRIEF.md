# Round 5 shared brief (read fully before you start)

App: a one-screen configurator for custom DJ hardware ("Nike By You for DJ gear"). React 19 + TypeScript + three.js
(react-three-fiber) + zustand. Repo /home/user/gear-builder, app in app/. Pipeline: Build JSON -> modules
(ModuleDef.layout) -> flat primitives in mm -> rules engine (validate -> Verdict with issues and one-tap fixes) + pricing
(bill of materials x 1.85, always an estimate) + procedural 3D stage. 3D model on the left, all editing in the panel on
the right; phones stack. Docs: README.md, docs/, knowledge/00-INDEX.md, session/DESIGN-REFS.md.

## What the owner asked for (his words, today)
1. "make sure the 3-d builder is capable of making every single one of those controllers, we need to be able to
   replicate them and have our engine work off them so if someone wants to build on top of their favorite controller a
   starting point could be using a controller mixer or dj [unit] that already exists". "Those controllers" = the
   research library at /mnt/project-files/gear-builder/controller-library/ (README.md first; controllers.json has 369
   models with body size, decks, channels, layout summary, sockets and components; most sizes are estimates).
2. About the right panel: "I don't like how blocky it is ... that bottom menu bar, that looks really good ... we can
   sort of unblock it ... it's part of the experience in the background to the left. You can still keep it white but
   have it more rounded. If you want to segment parts, those can have gaps, but the whole blocked-out background isn't
   looking its best ... A Mobbin reference is needed before you make that fix".
3. Standing rules: every front-end component gets a Mobbin reference before it is built (style anchors Apple, then
   Nike and Resend); 3D as realistic as we can make it; parts are dragged from the right menu onto the model; desktop
   is always model left, editing right (split holds from 720 px wide); everything built gets reviewed.
4. Naming rule: never present a brand as affiliated. Real units appear only as "In the style of {brand} {model}",
   with this line near any such list: "Reference layouts are our own approximations from public information. Not
   affiliated with, endorsed by or made by any brand named here." No brand logos, no brand names printed on the 3D
   model, no brand names in our own template or part names.
5. Copy: plain beginner words, sentence case, no em dashes, every price labelled an estimate.

## User-test findings to fix this round
/mnt/project-files/gear-builder/user-testing/FINDINGS.md, sections "Round 4" (line 176 on) and "State for the next
build session (after round 4)". Ids are quoted in each engineer's task list.

## Who owns which files (edit ONLY yours; seven engineers work in this one tree at the same time)
- CORE-GEAR: app/src/core/types.ts, defaults.ts, primitives.ts, resolve.ts, describe.ts, system.ts, arrange.ts (+test),
  templates.ts (+test), catalog/**, rules/**, pricing/**, app/src/play/**
- THREE: app/src/three/** except drop.ts
- LIBRARY: app/src/core/library/**, tools/library/**, session/LIBRARY-COVERAGE.md
- PLACE: app/src/core/store.ts, store.test.ts, review3.test.ts, fixes.test.ts, sanitize.ts, new app/src/core/place.ts
  (+test), app/src/ui/dragPart.tsx, app/src/three/drop.ts
- SHELL: app/src/ui/Panel.tsx, StageArea.tsx, Welcome.tsx, app/src/App.tsx, app/src/index.css, app/src/ui/css/01-shell.css,
  20-mobile.css, 23-narrow.css, 25-phone.css, 27-float.css (new, already imported)
- PICKER: app/src/ui/steps/Base.tsx, app/src/ui/library/** (new), app/src/ui/css/26-library.css (new, already imported)
- UIFIX: every other file under app/src/ui (steps other than Base, BuildCheck, CatalogSheet, Toolbar, Toast, Inspector,
  controls, their css files)
If you need a change in a file you do not own, do not make it: say so in your final report (one line, exact change).
Nobody runs git commands that change anything (read-only log/diff are fine). No new dependencies. No subagents.

## Contracts between engineers (fixed; do not rename)
- `Build.inspiredBy?: { id: string; brand: string; model: string; approximate: boolean }` (CORE-GEAR adds to types.ts
  in its first 5 minutes; PLACE keeps it through sanitize; SHELL shows it under the stage title).
- `BaseKind` gains `'turntable'` and `'addon'` (CORE-GEAR, first 5 minutes; everyone must tolerate the two new values:
  no exhaustive switch without a default).
- New module types (CORE-GEAR, in app/src/core/catalog/extra/): `platter` (record platter, deck scope), `tonearm`
  (deck scope), `knob-bank`, `fader-bank`, `button-grid`, `encoder-bank` (generic banks, rows x cols), `xy-pad`.
  When they are registered and tested CORE-GEAR writes app/src/core/catalog/extra/READY.md listing every type with its
  params and allowed values.
- New primitive kinds for 3D (CORE-GEAR adds to types.ts in its first 10 minutes, then writes
  app/src/core/PRIMS-READY.md describing each field): `tonearm`, `xypad`, and whatever extra optional fields the
  existing `jog` primitive needs to draw a record platter (strobe dots, slipmat, spindle). THREE draws them.
- Library API, app/src/core/library/index.ts (LIBRARY writes the typed stub in its first 5 minutes, real data later):
    export type LibCategory = 'controller' | 'all-in-one' | 'mixer' | 'player' | 'turntable' | 'pads' | 'effects' | 'modular' | 'other';
    export interface LibraryEntry { id: string; brand: string; model: string; year?: number; category: LibCategory;
      base: BaseKind; decks: number; channels: number; width: number; depth: number; height: number;
      sizeKnown: boolean; fidelity: 'detailed' | 'approximate'; parts: number; blurb: string; search: string }
    export function loadLibrary(): Promise<LibraryEntry[]>;            // lazy chunk, cached
    export function searchLibrary(list: LibraryEntry[], query: string, filter?: { category?: LibCategory; brand?: string }): LibraryEntry[];
    export function buildFromLibrary(id: string): Promise<Build>;      // arranged, valid, sets inspiredBy and name
    export const LIBRARY_DISCLAIMER: string;
- Store (PLACE adds in its first 5 minutes): `startFrom(build: Build): void` replaces the current build as ONE
  undoable step, clears selection and highlights, keeps the current step.

## Checks
cd /home/user/gear-builder/app; `npx tsc -p tsconfig.app.json --noEmit`; `npx vitest run <your files>` (run the whole
suite only before your final report); dev server http://localhost:5190 with hot reload is already running (do not start
or stop servers; other engineers' edits can break hot reload for a moment, retry). Playwright is preinstalled
(`require('playwright')`, `chromium.launch({ args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] })`;
install nothing). The machine has 4 cores shared by seven engineers: keep browser sessions short, one page at a time,
close browsers when done. In the browser: set localStorage 'gear-builder.welcome.v1'='1' and reload, wait 5 s;
`window.__builder.getState()` is the store, `window.__stage` the 3D handles. Errors in files you do not own that come
from another engineer's in-progress edit are theirs; type changes YOU make must not break existing code.
The nine built-in templates must still verify with zero errors and zero warnings.

## Deadline
Final report by 21:30 UTC. Check `date -u` often. At 21:20 stop starting new things and make everything you touched
pass. Final report: at most 220 words: per task DONE (how verified) / PARTLY / NOT DONE, new exports others must use,
changes you need in files you do not own, where your screenshots are.
