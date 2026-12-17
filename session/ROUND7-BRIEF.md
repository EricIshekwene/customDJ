# Round 7 shared brief: likeness, guided editing, review fixes (read fully before you start)

Read session/ROUND5-BRIEF.md (the app, pipeline, naming rule, copy rules, checks) and the "owner's words" and
"reference pictures" parts of session/ROUND6-BRIEF.md first. State now: 369 real units load as starting points, 47 of
them hand-laid (tools/library/flagships/, FORMAT.md, checker `node tools/library/check-flagship.mjs <id>`), parts have
`spacing` (app/src/core/catalog/SPACING.md), every part type is in app/src/core/catalog/extra/READY.md, the body shell
is shaped (app/src/three/Body.ts) with modelled sockets, the right panel is floating cards.

## What the owner said since (his words)
1. On likeness, with photos of a Rane Performer beside ours: "there is a strong issue, i am looking at the models you
   created in 3d and they almost look nothing like the real thing". His photos are in
   session/ref-photos/rane-performer/ (real-top.png, real-angle.png, photo-a.png front view, photo-b.png rear view,
   ours-before-top.png). LOOK AT THEM. What makes the real unit recognisable and ours not:
   - Silhouette: three sections (deck, mixer, deck) with seams; the mixer's lower fader area is a recessed panel;
     black end rails on both sides; four feet; a front lip that carries the mic and headphone knobs and sockets.
   - Platters: motorized, black vinyl on a slipmat, a silver ribbed strobe rim, a round colour screen in the centre.
     Ours were silver disc jogs.
   - Control blocks in their real places: a 4 x 4 grid of knobs with white pointer lines at the top of the mixer, a
     row of four blue-lit encoders, effect paddles with a small display, then four channel faders and the crossfader
     on the recessed panel; per deck a 2 x 4 pad grid low, a mode-button row above it, a column of SYNC, CUE and a big
     square START/STOP at the lower left, the pitch fader right of the platter.
   - Colour and light: near-black body, RGB pads each a different colour, white and blue backlit keys, one green key.
   - Printed legends everywhere (small white text and tick marks).
2. On editing: "When I'm going through the flow and editing each piece, the piece I'm editing should be shown to me
   with a more animated, guided user feel. For example, if I'm editing the controller pads, it should zoom in on
   that. Or maybe it slowly rotates around a certain axis. The editing experience should be calculated for whatever
   I'm using. Going through the turntable, it asked how many controllers I want on a turntable. It seemed like what
   you did there was lazy, like it just put a form there, which is pretty bad. The whole user experience for every
   user flow and build needs to be tailored ... When I'm building a controller, my experience needs to be refined
   for each part and thing that I'm currently building."
3. "adding engravings doesnt let me choose where the engravings go".
4. Standing: every front-end component gets a Mobbin reference BEFORE it is built; nothing from the downloaded 3D
   models is imported (they are pictures to learn from); brand names only as "in the style of / based on" with the
   disclaimer, never printed on the model.

## Round goal
A. The Rane Performer becomes the proof that our engine can look like a real unit: build the missing building
   blocks into the engine (not a one-off), rebuild it from his top photo, show ours beside the real one.
B. Guided editing with camera focus and flows tailored per kind of gear; tap-to-place engravings.
C. Fix REVIEW-4 (session/REVIEW-4.md) and the user test's round 5 findings
   (/mnt/project-files/gear-builder/user-testing/FINDINGS.md, section "Round 5").

## Who owns which files (edit ONLY yours; eight engineers share this tree)
- CORE-BODY: app/src/core/types.ts (everything EXCEPT the Primitive types and ModuleDef), defaults.ts, sanitize.ts,
  store.ts (+store.test.ts, review3.test.ts, fixes.test.ts), place.ts (+test), resolve.ts, primitives.ts, system.ts,
  describe.ts, arrange.ts (+test), templates.ts (+test)
- CORE-PARTS: app/src/core/catalog/** (and SPACING.md, extra/READY.md), app/src/core/pricing/**, the Primitive types
  and ModuleDef in app/src/core/types.ts (two engineers edit types.ts: make small exact edits in your own region,
  never rewrite or reformat the file), app/src/play/**
- CORE-RULES: app/src/core/rules/**, knowledge/05-validity-rules.md
- THREE-SHAPE: app/src/three/** (including drop.ts this round)
- PERFORMER: tools/library/flagships/controllers/rane-performer.json and NOTES-performer.md beside it,
  session/ref-photos/rane-performer/** (measurements and comparison pictures), tools/compare/**
- LIBRARY3: app/src/core/library/**, tools/library/** except the two flagship folders, session/LIBRARY-COVERAGE.md
- UX-FLOW: app/src/ui/guide/** (new), app/src/ui/steps/Layout.tsx, steps/Base.tsx, steps/Engrave.tsx, Panel.tsx,
  StageArea.tsx, css/29-guide.css (new; add its @import at the end of app/src/ui/ui.css), session/DESIGN-REFS.md
- UX-FIX: every other file under app/src/ui, tools/verify.cjs
If you need a change in a file you do not own, report it (one line, exact change). Nobody runs git commands that
change anything. No new dependencies. No subagents.

## Contracts (fixed names; the owner of each writes it within the first 10 minutes)
- CORE-BODY, in types.ts, all optional with safe defaults, kept by sanitize, documented in a new file
  app/src/core/BODY.md:
  - `chassis.sections?: Array<{ id: string; x: number; y: number; w: number; h: number; drop?: number;
    color?: string; finish?: ChassisFinish }>`: faceplate panels in mm from the faceplate's top-left. `drop` in mm:
    positive = recessed below the main plate, negative = raised. A visible seam runs along section borders. A part
    whose centre lies in a section sits at that section's height. Sections never affect rules or price.
  - `chassis.endCaps?: 'none' | 'rails' | 'handles'` (black rails or grab handles on the left and right ends;
    separate from `sideCheeks`), `chassis.feet?: 'round' | 'wedge' | 'tall'`, `feetHeight` already exists.
  - `PlacedModule.face?: 'top' | 'front' | 'rear'` (default 'top'). On 'front' and 'rear', x is mm from the body's
    left edge as the DJ sees it and y is mm down from the top edge of that wall; rot is 0. Only parts whose ModuleDef
    says `faces` includes that face may go there (CORE-PARTS adds `faces?: Array<'top' | 'front' | 'rear'>` to
    ModuleDef; default top only). `resolveBuild` passes `face` through on each resolved module.
  - `system.power` gains `'battery'`.
- CORE-PARTS, documented in READY.md: jog `rim: 'plain' | 'dimpled' | 'ribbed' | 'strobe'`, `platterColor`,
  `slipmat`, centre `'screen-round'` (a round colour screen) in addition to today's options, usable with
  `motorized`; pads `led: 'rainbow'` (each pad its own colour) and `modeRow` (a row of small mode keys above);
  transport `style: 'square-stack'` (SYNC, CUE, big square START/STOP in a column); `knob-bank`, `encoder-bank`
  and `fader-bank` take `role` so the engine knows what they do (`'eq'` with rows as trim/high/mid/low per channel,
  `'filter'`, `'fx'`, `'channel-faders'`) and provide those capabilities per channel; encoder caps with a lit ring
  (`ring: 'none' | 'white' | 'blue' | 'rgb'`); `legend` text on any bank cell; knob `tickRing: boolean`; front-face
  variants of the single controls and of mic and headphone sections.
- THREE-SHAPE: `app/src/three/focus.ts` exports a zustand store
  `useStageFocus: { target: FocusTarget | null; setTarget(t: FocusTarget | null): void }` with
  `FocusTarget = { moduleIds?: string[]; rect?: { x: number; y: number; w: number; h: number };
  face?: 'top' | 'front' | 'rear'; orbit?: boolean; pad?: number }`. The stage flies the camera smoothly (about
  700 ms, eased) to frame the target at a pleasant three-quarter angle, dims nothing, and when `orbit` is true drifts
  slowly around the target (a few degrees a second) until the person touches the model; `null` flies back to the whole
  unit. Any manual camera move cancels the drift and marks the focus as user-moved. Respect prefers-reduced-motion
  (jump, no drift).
- PERFORMER writes session/ref-photos/rane-performer/LAYOUT.md within 15 minutes: every control block measured off
  real-top.png in mm on the 816 x 402 mm body (x, y, w, h, what it is, count, colours), the section boundaries, and
  what each needs from the engine. CORE-PARTS, CORE-BODY and THREE-SHAPE read it as their acceptance list.

## Checks and deadline
As in ROUND5-BRIEF.md (tsc, vitest for your files, whole suite before your report, dev server on :5190, short
browser sessions, 4 shared cores; in Playwright call `page.routeWebSocket(/.*/, () => {})` before `goto` so other
engineers' hot reloads do not reset your page). Positions keep half-millimetre precision (sanitize no longer snaps
to 2 mm). Final report by 23:35 UTC; at 23:25 stop starting new things and make everything pass. Report: at most
220 words: per task DONE (how verified) / PARTLY / NOT DONE, exports others must use, changes needed in files you do
not own, where your pictures are.
