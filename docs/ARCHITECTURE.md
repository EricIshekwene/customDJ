# Architecture

How the gear builder is put together. Everything here was checked against the code in `app/src/`.
If the code and this page disagree, the code wins: fix this page.

## 1. The model in one picture

```
 Build  (plain JSON, schema 1: base, chassis, look, system, modules[], engravings[])
   │      core/types.ts · lives in core/store.ts · saved to localStorage
   │
   │  resolveBuild(build)                                   core/resolve.ts
   │    for each PlacedModule: look up its ModuleDef in the registry,
   │    fill default params, call def.layout(params, ctx)
   ▼
 ResolvedBuild  (derived, never stored)
   ├─ modules[]      placed + def + filled params + layout + bounds
   ├─ primitives[]   flat list: button, pad, knob, encoder, fader, jog,
   │                 screen, meter, touchstrip, switch, label
   ├─ deckCaps / channelCaps / globalCaps   what the build can do
   └─ unknown[]      modules whose type is not registered
   │
   ├──► validate(r)   core/rules/index.ts     → Verdict  (issues, checklist, score)
   ├──► priceBuild(r) core/pricing/engine.ts  → PriceBreakdown (lines, total, kg, W)
   └──► <Stage/>      three/Stage.tsx         → chassis + one mesh group per primitive
```

Three consumers read the same `ResolvedBuild`. None of them knows what a "jog section" or a "channel strip"
is. Rules read capabilities and primitives. Pricing reads primitives, chassis and system. The 3D scene
draws primitives. A new catalog module therefore needs no change in rules, pricing or 3D, as long as it
only emits existing primitive kinds.

The derived values are memoised per build object by three hooks in `core/store.ts`:
`useResolved()`, `useVerdict()`, `usePrice()`.

## 2. Vocabulary

| Term | Meaning | Type |
|---|---|---|
| Base | What the unit is: `controller`, `player` or `mixer`. Sets default chassis, default system and which rules apply. | `BaseKind` |
| Module | A section taken from real gear (jog, transport, tempo, pads, channel strip, crossfader ...). Any module can go on any base. | `ModuleDef` |
| Placed module | One instance on the faceplate: position, rotation, deck or channel number, param overrides. | `PlacedModule` |
| Primitive | One physical control or printed label. The atom that is drawn and priced. | `Primitive` |
| Capability | Something the build can do, e.g. `deck.play`, `mix.eq`, `browse.encoder`. | `Capability` |
| Scope | Where a module's capabilities count: `deck`, `channel` or `global`. | `Scope` |
| Fix | A change the store can apply, stored as data so issues stay serialisable. | `Fix` |

## 3. Files in `app/src/core/`

| File | Responsibility |
|---|---|
| `types.ts` | The contract. Every shared type: `Build`, `ModuleDef`, the eleven primitive kinds, `ResolvedBuild`, `Issue`, `Fix`, `Verdict`, `PriceBreakdown`. Change it only together with its consumers (see `docs/EXTENDING.md`). |
| `registry.ts` | A `Map<type, ModuleDef>`. `registerModules`, `getModuleDef`, `allModuleDefs`, `clearRegistry` (tests). |
| `resolve.ts` | `resolveBuild`, `resolveModule`, `fillParams`, `rotateLocal`, `footprint`, `hasCap`, `rectsOverlap`. |
| `primitives.ts` | `primExtent(p)`: the faceplate area a primitive occupies. `isControl(p)`: true for everything except labels, meters and screens. Screen area and diagonal helpers. |
| `arrange.ts` | `autoArrange`, `fitChassis`, `findFreeSpot`, `snap`, and the constants `MODULE_GAP = 6`, `EDGE_MARGIN = 10`, `GRID = 2`. |
| `system.ts` | `deriveConnectors(system)`: the sockets a `SystemSpec` implies, with the panel face (`rear` / `front`) and a label. Used by pricing and by the 3D panels. |
| `defaults.ts` | `uid`, `DEFAULT_LOOK`, `defaultChassis(base)`, `defaultSystem(base)`, `emptyBuild(base)`. |
| `templates.ts` | The nine starting builds, `TEMPLATES`, `DEFAULT_TEMPLATE`, `buildFromTemplate(base, id?)`. |
| `store.ts` | The zustand store `useBuilder`: the build, undo/redo, UI state, all actions, `applyFix`, persistence, and the three derived hooks. |
| `catalog/helpers.ts` | Param readers (`num`, `str`, `bool`, `colorOr`), param builders (`select`, `range`, `toggle`, `color`, `text`, `opt`), `mirrorLayout`, `r05`, and the role vocabulary in its header comment. |
| `catalog/testkit.ts` | `checkModuleDef(def)`, `paramSweep`, `layoutProblems`: the layout sanity sweep used by both catalog test files. |
| `catalog/index.ts` | `loadCatalog()`: registers deck and mixer modules once. |
| `catalog/deck/*` | Ten deck-scope modules plus `shared.ts` (`finish`, `btn`, `clamp`, `oneOf`, `PAD`, `GAP`, `LEG`). |
| `catalog/mixer/*` | `channel-strip`, `crossfader`, `master`, `mic`, `master-meter`, `fx-unit`, `browse`, `main-display`, nine `single-*` modules, plus `kit.ts` (`item`, `hgroup`, `vgroup`, `finish`, `pick`, `presetOr`, shared params). |
| `rules/index.ts` | `RULES`, `runRules`, `validate`. |
| `rules/completeness.ts`, `system.ts`, `fit.ts`, `ergonomics.ts` | The rules, grouped by concern. |
| `rules/checklist.ts` | The guided checklist per base and the 0..100 score. |
| `rules/util.ts` | `rule`, `issue`, `addFix`, capability lookups, thresholds (`MIN_MODULE_GAP`, `MAX_WIDTH`, `MIN_PAD` ...). |
| `rules/testkit.ts` | Synthetic test modules and build helpers for rules and pricing tests. Not imported by the app. |
| `pricing/engine.ts` | Formulas only: `pricePrimitive`, `priceBuild`, `estimatePowerW`, `estimateWeightKg`. |
| `pricing/costTable.ts` | `COST`: every number the engine uses. |
| `pricing/anchors.ts` | `ANCHORS`: real market prices shown as reference points. |
| `dev/fixture.ts` | Two fake modules that emit every primitive kind. Used by the 3D dev harness, and by `main.tsx` only if the catalog registered nothing. |

Outside `core/`:

| Path | Responsibility |
|---|---|
| `src/main.tsx` | Calls `loadCatalog()`, mounts `<App/>`. In dev it exposes the store as `window.__builder`. |
| `src/App.tsx` | Layout: `<StageArea/>` (3D, left) + `<Panel/>` (options, right) + `<Toast/>`. |
| `src/three/Stage.tsx` | Canvas, lights, chassis, module groups, camera, drag. |
| `src/three/Prims.tsx` | One component per primitive kind and the `PrimView` dispatcher. |
| `src/three/textures.ts` | All canvas textures: faceplate, skins, engravings, module print layer, glyphs, screens, jog tops, sockets. |
| `src/three/shared.ts` | Geometry and material caches, the `live` eased values, LED and halo materials. |
| `src/three/dev.tsx` + `three-dev.html` | Harness that mounts only the stage with the fixture build. |
| `src/ui/Panel.tsx` | The six steps (Base, Layout, Look, Engrave, Connect, Review), the build-check pill, the price ticker, the catalog and issue sheets. |
| `src/ui/steps/*`, `Inspector.tsx`, `CatalogSheet.tsx`, `BuildCheck.tsx`, `PriceTicker.tsx` | The step bodies and their parts. |
| `src/ui/uiState.ts` | A second small store for sheets and the toast, plus motion presets and `usd()`. |
| `src/ui/buildCode.ts` | `parseBuildCode(text)`: validates a pasted build code before it reaches the store. |
| `src/ui/Welcome.tsx` | The first-visit card. |
| `src/ui/useShortcuts.ts` | Keyboard shortcuts, and "selecting a module jumps to the Layout step". |
| `src/play/store.ts`, `transport.ts`, `engine.ts` | Play mode: control mapping, pure deck logic, synthesized sound (section 12). |

## 4. Coordinates and rotation

- Units are **millimetres** everywhere. One three.js unit is one millimetre.
- Faceplate coordinates: origin at the **top-left corner as the DJ sees it**, `+x` to the right, `+y` toward
  the DJ (the front edge).
- A `PlacedModule` stores the **top-left** of its footprint (`x`, `y`) and `rot` in `0 | 90 | 180 | 270`.
- A primitive stores its **centre** (`x`, `y`), local to the module's top-left corner before module rotation.
- Rotation is in degrees, **clockwise seen from above**. `rotateLocal(x, y, w, d, rot)` maps a local point
  into the rotated footprint: at 90° the result is `(d - y, x)`, at 180° `(w - x, d - y)`, at 270° `(y, w - x)`.
  `footprint()` swaps width and depth at 90° and 270°.
- After resolving, each `ResolvedPrimitive` has `fx`, `fy` (centre on the faceplate) and `frot` (module
  rotation plus the primitive's own `rot`). Its `key` is `` `${moduleId}:${primitive.id}` ``.
- `ResolvedModule.bounds` is the axis-aligned footprint after rotation.
- 3D mapping: `X = x - width/2`, `Z = y - depth/2`, `Y` is up. The scene applies `rotation.y = -rot` so that
  clockwise stays clockwise.
- Positions set through the store snap to a 2 mm grid (`snap`, `GRID`).

## 5. How a module turns params into primitives

A `ModuleDef` has a list of `ParamDef` (what the inspector shows) and one pure function:

```ts
layout(params: Params, ctx: LayoutContext): ModuleLayout
// ModuleLayout = { w, d, primitives, provides }
```

1. `PlacedModule.params` holds only the user's overrides. `fillParams` adds every default, so `layout`
   always receives a complete set.
2. `ctx` carries `base`, `deck`, `channel` and `mirrored`.
3. `layout` reads params with `num` / `str` / `bool` / `colorOr`, clamps anything that came from user data,
   and builds primitives. It also returns `provides`: the capabilities this configuration gives.
   `provides` depends on the params. Example: `catalog/deck/jog.ts` adds `deck.scratch` only for a
   motorized platter, or a vinyl or touch-metal top of 127 mm or more.
4. The module never hand-computes its footprint. It calls a `finish()` helper:
   - Deck modules (`catalog/deck/shared.ts`): place primitives around any local origin, then
     `finish(prims, provides, ctx, keepOrder?)` measures the real extent including legend room, adds 6 mm
     padding, translates everything, and mirrors when `ctx.mirrored` is set. `keepOrder` lists id groups
     whose left-to-right reading order must survive mirroring.
   - Mixer and single modules (`catalog/mixer/kit.ts`): build a tree of `Item`s with `item()`, `hgroup()`,
     `vgroup()`, then `finish(root, provides, ctx, { minW?, mirror? })`.
5. `layout` runs on every param change and on every drag frame, so it must be fast, pure and deterministic.

`ParamDef.level` is `basic` or `advanced`. The inspector (`ui/Inspector.tsx`) hides advanced params in
Simple mode. `visibleIf` hides a param until another param has one of the listed values.

`ModuleDef.unique` means "at most one per deck / channel / build". The store does not enforce it. The
catalog sheet disables a taken slot, and the rule `workflow.duplicate` warns and offers to remove the copy.

## 6. Capabilities and scopes

`resolveBuild` sorts each module's `provides` by the module's scope:

| Scope | Goes into | Keyed by |
|---|---|---|
| `deck` | `deckCaps[n]` | `placed.deck ?? 1` |
| `channel` | `channelCaps[n]` | `placed.channel ?? 1` |
| `global` | `globalCaps` | — |

`decks` and `channels` are the sorted numbers that have at least one module. A deck exists as soon as one
deck-scope module is assigned to it.

Rules read these through helpers in `rules/util.ts`: `deckHas(r, deck, cap)`, `channelHas(r, ch, cap)`,
`anyChannelHas(r, cap)`, `r.globalCaps.has(cap)`, and `decksOf(r)` (a non-empty player counts as deck 1 even
before a deck section is placed). Some rules read primitives directly, for example `ergo.small-pads` looks at
`PadPrim.size` and `ergo.play-top` looks at where the primitive with role `play` sits.

Not every capability in `types.ts` is read by a rule yet. Roughly half are declared and provided by the
catalog but only informational today (for example `deck.loop`, `mix.filter`, `fx.beatFx`).

## 7. The rules engine

- A `Rule` is `{ id, bases, check(r) => Issue[] }`. `RULES` in `rules/index.ts` is the concatenation of
  completeness, system, fit and ergonomics rules (52 rules today).
- `runRules` skips rules whose `bases` do not include the build's base, catches a throwing rule (it reports
  nothing rather than breaking the UI), drops duplicate issue ids, and sorts errors, then warnings, then info.
- Severity: `error` = cannot work, `warning` = works but a DJ will regret it, `info` = unusual but valid.
- Issue ids are `ruleId` or `` `${ruleId}:${subject}` `` (for example `deck.play:2`). Titles are clamped to
  60 characters by `issue()`.
- `validate(r)` returns a `Verdict`: `issues`, `errors`, `warnings`, `buildable` (no errors), `checklist`
  and `score`. An empty build reports only `build.empty`.
- The checklist (`rules/checklist.ts`) lists eight or nine items per base. An item is done when its
  precondition holds and none of its rules reports an error or warning. The score is the share of done
  items, with required items counting double.
- A fix is data: `addModule`, `removeModule`, `moveModule`, `setParam`, `setSystem`, `setChassis`,
  `autoArrange`, `fitChassis`. `useBuilder.getState().applyFix(fix)` maps each kind to a normal store
  action, so a fix is undoable like any other edit. `addFix()` returns `undefined` when that section already
  exists for the same deck or channel.
- The rulebook `knowledge/05-validity-rules.md` documents every rule. Keep it in step with the code.

## 8. The store (`core/store.ts`)

One zustand store holds both the build and the UI state.

**History.** Every build change goes through `commit(fn, transient)`. A normal commit pushes the previous
build onto `past` (capped at 80) and clears `future`. `undo` and `redo` move builds between `past`,
`build` and `future`. `newBuild` and `loadBuild` go through `commit` too, so loading a template can be undone.

**Transient updates and `beginGesture`.** A drag or a slider scrub produces many updates. Pass
`transient = true` to `moveModule`, `setModuleParam`, `setChassis`, `setSkin`, `setLook` or
`updateEngraving`: the build changes but no history entry is written. Call `beginGesture()` **once before**
the gesture: it pushes the current build onto `past`. One gesture is then one undo step. `three/Stage.tsx`
does this when a drag passes 3 px of movement.

**Persistence.** Every commit (transient ones included) writes the build to `localStorage` under
`gear-builder.build.v1`. On start the store loads it if `schema === 1` and `modules` is an array; otherwise
it starts from `buildFromTemplate('controller')`. There is no migration code yet.
The Review step can also copy the build as text and paste one back in; pasted text is checked by
`parseBuildCode` in `ui/buildCode.ts` (shape and `schema === 1`) and then goes through `loadBuild`.

**UI state.** `step`, `mode` (`simple` / `advanced`), `view` (`orbit` / `top` / `front` / `back`),
`stage` (`studio` / `club`), `selectedModuleId`, `selectedEngravingId`, `hoveredModuleId`,
`highlightModuleIds` (set while an issue is hovered), `dragging`, and two counters the camera watches:
`frameNonce` (re-frame the whole build) and `focusNonce` (ease in on the selected module). UI state is not
part of history and is not persisted.

**Adding a module.** `addModule(type, opts)` resolves the new module to get its footprint, places it with
`findFreeSpot` unless `x` and `y` are given, then calls `fitChassis(build, false)` so the chassis grows if
the module landed outside it. Deck-scope modules default to deck 1, channel-scope modules to channel 1.

## 9. Auto-layout (`core/arrange.ts`)

`autoArrange(build)` lays a build out the way real gear is laid out. It resets every module to `rot: 0`.

1. Modules are split into **zones**: one per deck, plus a centre zone for everything that is not deck scope.
2. Odd decks go left (3, then 1), the centre zone goes in the middle, even decks go right (2, then 4).
3. Inside a **deck zone** the rows are, top to bottom: deck display · hot cues, search, loop, deck select
   and a horizontal tempo fader · jog with a vertical tempo fader on its right · stems · transport and
   pads · anything else. A tall stacked transport sits left of the jog when the deck has no pads.
4. Inside the **centre zone**: main display · browse, low FX units and a wide mic section · mic, channel
   strips in channel order, master, master meter and tall FX units · crossfader · anything else.
5. On a `player` base the browse section, main display and `single-*` controls stay with the first deck.
6. `packZone` centres each row. Rows marked as wrapping break into lines that fit the zone width.
7. Zones are aligned at the front edge and spaced `2 × MODULE_GAP` apart. Then `fitChassis(build, true)`
   sizes the chassis to content plus `EDGE_MARGIN`.

Zone membership is decided by **module type id** (`'jog'`, `'tempo'`, `'channel-strip'` ...). A new module
type lands in the "anything else" row of its zone until you add it to a row here.

`fitChassis(build, shrink)` with `shrink = false` only grows the chassis and shifts modules that sit closer
than the edge margin. `findFreeSpot` scans in 10 mm steps for the first position that keeps `MODULE_GAP`
from every other module, and falls back to a spot below everything.

## 10. Pricing, step by step

All numbers are in `COST` (`core/pricing/costTable.ts`). `core/pricing/engine.ts` holds only formulas.
`knowledge/07-pricing-and-costs.md` gives the source of every number and the calibration arithmetic.

1. **Per primitive** (`pricePrimitive`):

   | Kind | Formula | Table key |
   |---|---|---|
   | button | style + LED | `COST.button` |
   | pad | base + LED + velocity + material | `COST.pad` |
   | knob | pot + detent + light ring + cap | `COST.knob` |
   | encoder | base + push + light ring + cap | `COST.encoder` |
   | fader | `tech.base + tech.perMm × travel` + cap | `COST.fader` |
   | jog | assembly step by diameter + top + side + ring + centre + motor + tension adjust | `COST.jog` |
   | screen | `base + perSqIn × area` (+ `touchPerSqIn × area`) | `COST.screen` |
   | meter | `perSegment × segments` (× `stereoMultiplier`) | `COST.meter` |
   | touch strip | `base + perMm × length` + LEDs | `COST.touchstrip` |
   | switch | by style | `COST.switch` |
   | label | 0 | — |

2. **Merge.** Identical parts share one `PriceLine` with a quantity. Groups: `jogs`, `screens`, `controls`.
3. **Chassis.** Body and faceplate each cost `base + perCm2 × (width × depth / 100)` by material, plus
   feet and hardware (`COST.chassis`).
4. **Finish.** Body finish, faceplate finish, side cheeks (two), a printed skin when the pattern is not
   `none`, and engraving: `setup + perChar × characters` over all faceplate engravings and jog engravings.
5. **Electronics.** Main board, `perControl × controls`, sound card by `system.audio`, the standalone
   computer when the mode is `standalone` or `hybrid`, power supply, network link (`COST.electronics`).
6. **I/O.** One line per connector type from `deriveConnectors(system)`, plus a preamp per phono and per
   mic input when there is a sound card (`COST.io`).
7. **Assembly.** Base + `perControl × controls` + `perJog × jogs` + test + packaging (`COST.assembly`).
8. **Totals.**
   ```
   parts    = sum of every non-assembly line
   assembly = sum of the assembly lines
   total    = round to $10 of (parts + assembly) × COST.margin.multiplier      (1.85 today)
   margin   = total − parts − assembly
   low      = round to $10 of total × COST.margin.lowBand                       (0.88)
   high     = round to $10 of total × COST.margin.highBand                      (1.18)
   ```
9. **Anchors.** The three entries of `ANCHORS` with the same base that are nearest in price, sorted by price.
   The UI shows the generic `label`; `ref` and `source` are internal.
10. **Weight and power.** `estimateWeightKg` and `estimatePowerW` use `COST.weight` and `COST.power`. The
    power figure drives the rules `system.motor-power` and `system.power-budget` (USB limits are
    `COST.power.usb2BusLimit` and `usbCLimit`).

The engine never throws and never returns `NaN`: every table lookup goes through `fin()` / `pick()`.
A "control" for the per-control lines is whatever `isControl()` accepts.

## 11. The 3D stage

`three/Stage.tsx` reads `useResolved()` and draws:

- **Chassis.** A rounded body, a separate faceplate panel on top, optional side cheeks, four feet.
  `surfaceParams(material, finish)` in `three/shared.ts` turns a chassis material and finish into physical
  material parameters. Size changes are eased, not snapped.
- **Faceplate canvas.** One canvas pair (colour + bump) for the whole faceplate, created by
  `createFaceTextures()` in `three/textures.ts`. It is redrawn on the next frame after the size, face
  colour, face finish, skin or engravings change. `drawSkin` paints the skin pattern; `drawEngraving`
  paints each `Engraving` into both the colour and the bump canvas.
- **Legends: one canvas per module.** `drawModulePrint(rm, look, face)` (`face` is the faceplate colour, so the
  print adapts to a light or dark panel) draws contact shadows, printed legends
  and label primitives for one module into one canvas texture, laid flat just above the faceplate. It is
  redrawn when the module or the look changes.
- **Primitives.** `PrimView` in `three/Prims.tsx` dispatches on `prim.kind` to `Button`, `Pad`, `Knob`,
  `Encoder`, `Fader`, `Jog`, `Screen`, `Meter`, `TouchStrip`, `Switch`. Labels render nothing in 3D (they
  are in the print canvas). Each primitive sits in a `Mount` that eases position and rotation and scales in
  when it appears. Geometries and materials are cached by key (`cached`, `std`, `phys`, `lathe`, `rrBox`).
- **Look colours and LEDs.** `Ticker` eases the shared `live` values once per frame. Materials made with
  `lookMat` follow `look.capColor`, `buttonColor` and `padColor`. LED materials made with `useLed` follow
  `look.glow` and the `studio` / `club` stage.
- **Sockets.** `deriveConnectors(system)` is drawn into one texture per panel face (`socketsTex`) and
  placed on the rear and front of the body.
- **Lighting.** A drei `Environment` built from `Lightformer`s (no image file), one shadow-casting
  directional light. The shadow map only refreshes while something moves (`touchShadows`).
- **Camera.** drei `CameraControls`. `view` picks one of four preset angles; the distance is computed so the
  chassis fits the stage. The camera re-frames on `frameNonce`, on chassis or stage size changes, and eases
  in on the selected module on `focusNonce`.
- **Drag.** Pointer down on a module starts a possible drag. After 3 px it calls `beginGesture()`,
  `select(id)` and `setDragging(true)`, then on every move casts a ray onto the faceplate plane and calls
  `moveModule(id, x, y, true)`, clamped to the chassis. While dragging, the outline turns red when the
  module overlaps another one. A pointer-up without a drag selects the module. On touch devices only an
  already selected module can be dragged. In play mode none of this applies (section 12).

Everything is procedural: geometry from code, textures from canvas. No model files, no image files, no
network.

## 12. Play mode

Play mode makes the model on screen playable. It was added at the end of the foundation session, so it has
had less review than the rest. The switch is the Design / Play control in `ui/Toolbar.tsx`.

**The contract between the 3D scene and play mode** is five exports of `src/play/store.ts`. Keep them stable.

| Export | Contract |
|---|---|
| `usePlay` | zustand store: `enabled`, `setEnabled(on)`, `press(key)`, `release(key)`, `turn(key, delta)`. `key` is a `ResolvedPrimitive.key`. `delta` is a fraction of full travel for faders and knobs (−1..1) and radians for jogs. |
| `jogAngle(deck)` | Current platter angle in radians. 0 when play mode is off. |
| `litOverride(key)` | `true` / `false` forces a control's LED on or off; `undefined` means use the design value. |
| `valueOverride(key)` | 0..1 position of a fader or knob moved in play mode; `undefined` means use the design value. |

The three functions are plain, not reactive. The scene calls them every frame, so play mode causes no React
re-render per frame. Every entry point is wrapped so that play mode never throws into the scene or the UI.

**Three files.**

| File | Responsibility |
|---|---|
| `play/store.ts` | Control mapping. Builds an index from primitive key to control (role, kind, deck, channel), cached per build object, and turns a control's `role` into a transport action or a mixer value. |
| `play/transport.ts` | Pure deck logic with no audio: position in beats, play, cue, hot cues, loops, beat jump, sync, pitch bend, jog. Every function takes the clock time, so it can be tested in Node. |
| `play/engine.ts` | The sound. Everything is synthesized with the Web Audio API; there are no audio files. Signal path: deck parts → deck bus → channel strip (trim, EQ, filter, fader) → crossfader → mix bus with an echo send → master → limiter. If Web Audio is unavailable the engine runs silently on the performance clock, so lights, faders and platters still work. |

**How a control gets its behaviour.** Only the primitive's `role` (vocabulary in `catalog/helpers.ts`), its
`kind`, and the module's deck and channel numbers matter. Deck *n* plays through channel *n*; odd channels
are side A of the crossfader, even channels side B.

| Role | In play mode |
|---|---|
| `play`, `cue`, `sync`, `pitch-bend-minus` / `-plus` | Transport of that deck. |
| `hotcue-<n>` | Sets or jumps to hot cue *n* (up to 8). |
| `pad-<n>` | Pads 1–4 are hot cues when the deck has no dedicated hot cue buttons; every other pad is a drum hit. |
| `loop-auto`, `loop-in`, `loop-out`, `reloop`, `loop-half`, `loop-double`, `beatjump-back` / `-fwd` | Looping and jumping. |
| `stem-<n>` | A button mutes the part; a knob or fader sets its level. |
| `jog` | Turning nudges or scrubs the deck. |
| `tempo` | Tempo of that deck, ±8 %. |
| `channel-fader`, `trim`, `filter`, `eq-*` | That channel's strip. |
| `xfader`, `xfader-reverse`, `master-level` | Crossfader and master. |
| `fx-on`, `fx-paddle`, `fx-depth`, `fx-param-<n>` | The echo. |
| `cue-select`, `mic-on` | Latching lights only. |
| anything else | A button lights while held; a knob or fader moves but drives no sound. |

**In the 3D scene.** While play mode is on, `three/Stage.tsx` removes the per-module hit volume (no
selecting, no dragging) and `three/Prims.tsx` adds an invisible `PlayHit` volume over each control that
calls `press`, `release` and `turn`. The `Ticker` applies `litOverride` to LED materials.

In dev builds `window.__play` exposes the store and a `debug` object (engine state, output level).

## 13. Testing layers

Run `npx vitest run` in `app/`. At the time of writing: 7 test files, 176 tests, all passing.

| Layer | File | What it proves |
|---|---|---|
| Catalog sweep | `core/catalog/testkit.ts`, called from `catalog/deck/deck.test.ts` and `catalog/mixer/mixer.test.ts` | For every module, every select option, every range min and max and every toggle (one at a time, plain and mirrored): positive footprint, unique primitive ids, nothing outside the footprint, no two controls closer than 1.5 mm, deterministic output, at least one capability (except `single` category). The test files also feed junk params. |
| Rules | `core/rules/rules.test.ts` with `rules/testkit.ts` | Each rule fires and stays quiet when it should, on small synthetic modules so the tests do not depend on the real catalog. Every verdict also passes hygiene checks: unique ids, sort order, title length, no brand names. |
| Rules + real catalog | `core/rules/catalog.integration.test.ts` | A default two-deck controller from the real catalog has zero errors and a sensible price. |
| Pricing | `core/pricing/engine.test.ts` | Line merging, totals, no `NaN` on broken input, materials, standalone, sockets, anchors, power, weight. |
| Templates | `core/templates.test.ts` | Every template builds, has no unknown modules, no errors and no warnings, scores 100, and prices above $100. |
| Play mode | `play/engine.test.ts` | The pure transport (play, tempo, cue, hot cues, loops, beat jump, sync, jog), note scheduling, mixer maths, the engine running without Web Audio, and the role mapping through the store. |
| Browser flow | `tools/flow.cjs` (Playwright) | Against a running dev server: remove a section, apply the fix from the issue list, drag a module with real mouse events, undo, change deep options, look, review, price popover, phone viewport. Writes screenshots. |
| Screenshots | `tools/shoot.cjs` (Playwright) | Screenshots of templates in a chosen view and stage. |

Type check: `npx tsc -p tsconfig.app.json --noEmit`. The config uses `verbatimModuleSyntax` (write
`import type` for types) and `erasableSyntaxOnly` (no enums, no constructor parameter properties).

## 14. Build and hosting

- `npm run build` runs `tsc -b` and `vite build` and writes static files to `app/dist/`. There is no server.
- `vite.config.ts` sets `base: './'`, so the built app works from any folder or host path.
- The app is meant to run under a strict content security policy with **no network at runtime**. What that
  means in code, and must stay true:
  - no `fetch`, no remote fonts, no remote images, no remote environment maps;
  - system font stacks only (`three/shared.ts`, `ui/ui.css`);
  - every texture is drawn on a canvas, every shape is built in code;
  - the lighting environment is rendered from `Lightformer`s inside the scene.
- Browser features used: `localStorage` (the build, and a flag that the welcome card was dismissed), the
  clipboard (copy build code), and Web Audio (play mode). Each is wrapped so that a browser that blocks it
  does not break the app.
- `window.__builder`, `window.__stage` and `window.__play` exist only in dev builds
  (`import.meta.env.DEV`). The Playwright scripts rely on the first two, so they need the dev server, not
  the production build.
