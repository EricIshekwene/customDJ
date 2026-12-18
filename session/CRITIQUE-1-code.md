# CRITIQUE-1-code: staff-engineer read of `app/src` (final pass 1)

Reviewer: CRIT-CODE, read only. Tree as found on 18 Dec 06:46–07:30 UTC, with FIX16 editing engraving code and
`core/store.ts` at the same time. Store line numbers below are from 07:01 and moved by about 40 lines during the run, so
each one is given with its function name. Probes are throwaway vitest files in `/tmp/crit-code/probe*.test.ts`, with
their output in `/tmp/crit-code/probe*.out`. Each probe was copied into `app/src/core/` to run and deleted straight
after.

- `npx vitest run`: 60 files, 1016 tests pass and **1 fails**: `core/links/properties.test.ts` P8, "a scrub frame under 8
  ms" (12.1 ms, see C10). 80.7 s.
- Earlier review items I re-checked and found fixed: R7-10 (`sanitize.ts` `wholeLinkOk`), R7-13 (`REFUSE_EXEMPT` is
  gone), R7-15 (the 3D sockets call core `socketRows`), R7-16 (`setParamMakingRoom` grows only when asked), R7-18
  (`setName` settles as `look`). R7-11 is only half fixed (C10).
- Checked and sound: the sanitize fuzz in probe4 (5,336 mutated templates and real units through sanitize, resolve,
  validate, price and the store load) found no crash, no NaN price and no idempotency break. A 400-part code that
  overlaps itself loads in 236 ms. Fixes that the build check offers are never refused by the store (probe8: 190 fixes,
  0 refused). No HTML injection sinks. Audio nodes are stopped and disconnected. Textures and geometries go through the
  LRU caches or are disposed in effect cleanups.

Counts: **2 blocker, 8 should-fix, 8 nice.**

---

## C1 (blocker): a scrub over several parts keeps the new value on only one of them when you let go

`core/store.ts` `commit` :1577 (`pendingRelease = hook ?? …`), `setModuleParam` :1950 (`releaseHook = …`, one part),
`endGesture` :2280-2290. Callers: `ui/guide/Choices.tsx:211` (every range slider on a chapter's part block, which
applies to every part of that kind), and `ui/guide/Engraving.tsx:428-430` ("one text for every wheel").

**What is wrong.** R7-3's release settle resets the build to the gesture's base and then replays one action:
`pendingRelease`, which is the hook of the last accepted frame. For a part option, that hook is
`setModuleParam(id, key, value, false)` for that frame's single part. `PartChoices` sends one transient
`setModuleParam` per part on every frame (`for (const id of ids) …`). While the slider moves, every part shows the new
value. On release, the build goes back to the base and only the last part gets the value again. Every other part snaps
back, and the history entry holds just that one change.

**Repro** (probe3, same calls as `Choices.tsx:211`): on `rane-performer`, `beginGesture`, then
`setModuleParam(id, k, v, true)` for every part of a type, for two frames, then `endGesture`.
- button-grid `gap` 12.5: all 20 parts read 12.5 during the scrub. After release, 19 of 20 are back to their old
  values (11.5, 12, 3, 14.5, …) and only the last one keeps 12.5.
- button-grid `sizeMm` 26: the same, 1 of 20 kept. single-button `w`: 1 of 12 kept. knob-bank `firstChannel`: 1 of 2
  kept.
- The chapter sliders that really show this are `rows` and `cols` on button-grid and knob-bank, and `count` and
  `travel` on fader-bank (`flows.ts:277`), plus the first four basic ranges of any other kind (`Chapters.tsx:536`).
- Templates hide the bug, because mirror-partner and the strip links copy deck 1 to deck 2. Real units do not.

**Fix.** Let the release replay every part the gesture touched. Two options:
- A gesture keeps a map from `frameSig` to its last hook and runs them all inside one `batch` at release.
- Better: give the store a list action, `setModuleParams(ids, key, value, transient)` (one commit with
  `Edit.ids = ids`), and have `PartChoices` and `JogEngravings` call it.

Add a test: on `rane-performer`, a scrub over every button-grid leaves them all at the released value, and one Undo
restores them all.

## C2 (blocker): text and colour fields open a gesture and never close it. The next unrelated action shares their Undo

`ui/controls/Inputs.tsx:70` (`TextField`) and `:145` (the custom colour `<input type="color">`): `beginGesture()` runs on
the first change, and `onBlur` only resets a ref (`:54`, `:143`). Nothing ever calls `endGesture()`. Used for engraving
text (`Engraving.tsx:363`), platter text (`:442`, `:446`), inspector text options (`Inspector.tsx:91`) and every custom
colour.

**What is wrong.** The gesture stays open after you leave the field. The next non-transient commit, whatever it is,
reuses the gesture's history entry (`commit` :1583, `reuse = gesture !== null && …`). While the gesture is open:
- `gestureOpen` stays true, so `useVerdict` never vets the offered fixes (`busy`), and `watchSettle`
  (`ui/Toast.tsx:195-205`) says nothing.
- The typed value is only settled with the cheap links. It never gets the release settle (no Simple-mode refusal, no
  pins).

**Repro** (probe10, the TextField's own calls):
1. `addEngraving({ text: 'A' })`.
2. `beginGesture()`, then `updateEngraving(id, { text: 'AB' | 'ABC' | 'ABCD' }, true)`. `gestureOpen` reads true.
3. `setLook({ accent: '#00ff00' })`, an unrelated edit.
4. One `undo()` gives back `accent #ff5a1f` **and** `text 'A'`.

STORY-A types their name and then picks a font or a colour: Undo takes both away.

**Fix.** Call `endGesture()` in both `onBlur` handlers, and on Enter. Better, give both inputs the `useScrub`
start/stop pattern (`ui/controls/useScrub.ts`) so that an unmount closes the gesture too. Add a test: type, blur, make
another edit, Undo once, and only that edit goes.

## C3 (should-fix): the Simple-mode clamp toast names a value the build does not have

`core/store.ts` `commitNumber` :1665-1666 (`shown = label.show(v)`, `said = … stopped at ${shown}`).

**What is wrong.** The toast reports `v`, the value that was probed. The commit's settle can then move the same field
again (here `height-needs` raises the body), and the toast does not notice.

**Repro** (probe7): `startFrom(rane-performer)`, Simple mode, then `setChassis({ height: 10 })`. The toast says
"Height stopped at 23 mm: single knob (5) runs off the front wall", but `chassis.height` is **38**
(`lastSettle.report.changed = ['controls-clear', 'height-needs']`). The search also wastes probes: every value under
38 "passes" only because the repair lifts it.

**Fix.** Word the toast from the build that was committed (`get().build.chassis[k]`, or the part's param). For fields
that a required link repairs upward, start the search at the repaired value. Add a test: for every template and
`rane-performer` × width, depth and height, the number in the toast equals the field.

## C4 (should-fix): a slider's release replays the last accepted frame, not where you let go. A fast flick does nothing and nobody says why

`core/store.ts` `commit` :1561-1564 (a refused transient frame keeps the last good one) and :1577 (`pendingRelease` is
set only for accepted frames), `endGesture` :2280 (`changed` is false when no frame was accepted, so no release runs).

**Repro** (probe7, `rane-performer`, Simple mode, width slider from 783.3 down to 700):
- In 2 mm frames: 8 frames are accepted, and it ends at 767.3 mm with **no message**.
- In 40 mm frames (a quick flick, since browsers coalesce pointer events): 0 frames are accepted, it ends at 783.3 mm
  (nothing changed), with **no message**, and the history entry is removed.
- Typing 700 instead: "Width stopped at 768 mm: button grid (8) hangs off the body".

So R7-3's promise, that the release settles "the Simple-mode clamp or refusal", never fires for a scrub. What you get
depends on how fast your hand moves.

**Fix.** Remember the last value the person *asked for* in the gesture (each setter already sets `releaseHook` before
`commit`). At release, run `commitNumber` from the gesture base to that value even when every frame was refused, so the
clamp finds the furthest value that works and gives its reason.

## C5 (should-fix): a crafted build code can make the build too big for local storage, and after that every save fails silently

`core/sanitize.ts`:
- `sanitizeParams` :48-55 keeps any key and any string length.
- Module `id` :67 and engraving `id` have no length limit.
- `color: str(input.color, …)` :103 takes any string.
- `templateId` :372 takes any string.
- `mergeOver` keeps any string for `look.*`, `chassis.color`, `faceColor`, `cheekColor`, `trayColor` and
  `skin.colorA/B`, which are never checked with `isHexColor` (only sections, `ledStrip` and part colour params are).

`core/store.ts` `flushSave` :245 swallows the `setItem` error.

**Repro**:
- probe1: one module with `params.junk` of 2 MB, an id of 500 KB and an engraving `color` of 2 MB survive sanitize. The
  result is 10.5 MB of JSON.
- probe5 (localStorage stub with a 5 M-character quota):
  1. Save a build named "Before".
  2. `loadBuild` a code with a 6 MB unknown param. It loads with **no notes**.
  3. `setName('After load, my real work')`.
  4. Storage still holds "Before" (2,688 characters). Every later edit is lost on reload, and nothing tells the person.
- The same bloat goes through `fingerprint` (`JSON.stringify` of the whole build, `store.ts` :2403) on every new build
  object, and into texture cache keys (`engravingDecalTex` uses `e.color` in its key).

**Fix.**
- Drop param keys the part's def does not have, or cap them at a few short strings.
- Cap ids at 64 characters, re-minting longer ones, and cap `templateId`.
- Put every colour field through `isHexColor`, falling back to the default with a note.
- Refuse a code over about 256 KB in `parseBuildCode`.
- In `flushSave`, when the write fails, set a store flag (`saveFailed`) and show a toast ("This build is too big to
  keep on this device").

## C6 (should-fix): sanitize leaves the body's numbers unclamped, and the 3D reads them with its own, wider limits

- `core/sanitize.ts:136` `mergeOver` keeps any finite `feetHeight`, `rearRise`, `rearRiseDepth`, `trayInset` and
  `trayHeight`.
- `core/defaults.ts:80` and `:86` (`bodyShape`) clamp feet to 0–30 mm and tilt to 0–15°. The rules, the price, the Body
  chapter slider (`ui/guide/Body.tsx:449`, max 30) and `setFeet` (store, clamp 30) all use those limits.
- The 3D uses `three/tilt.ts:18`, `feetOf = Math.max(bodyShape(ch).feetHeight, num(ch.feetHeight, 0, 70, 0))`, and
  `:16`, `tiltRad` clamped to 0–30°.

**Effect.** A code (or an old saved build) with `feetHeight: 60` draws 60 mm feet. The slider shows 30, and the
overall-height and tilt-room checks (`maxTilt`, `MAX_OVERALL_HEIGHT`) count 30. Every other reader also re-clamps by hand
(`resolve.ts:57` rearRise, `links/edge.ts:19`), so the copies will drift.

**Fix.** Have sanitize write back `bodyShape`'s clamped values for those fields. Have `three/tilt.ts` use `bodyShape` only
(delete the 70 mm and 30° branches). Add a test: `bodyShape(sanitize(x).chassis)` equals `sanitize(x).chassis` on those
keys.

## C7 (should-fix): the price, power and weight leave out body features the 3D draws, e.g. the LED strip

`core/pricing/engine.ts` never reads `ledStrip`, `frontRibs`, `frontPlates`, `capFeet`, `puckFeet`, `feetWidth` or a
section's `frontExtend` (the mixer nose). The `chassis.*` fields the engine does read are `width`, `depth`, `height`,
`material`, `finish`, `faceMaterial`, `faceFinish`, `sideCheeks`, `feet`, `endCaps`, `rearLegs`, `rearRise`, `bevel`
and `skin`. `three/Likeness.tsx:113` draws a lit LED strip (an emissive `Led` registered in `leds`). The other fields
are drawn too: ribs, plates, pucks, cap feet, nose.

**Scope.** `rane-four` (`ledStrip`, `frontPlates`, `puckFeet`) and `rane-performer` (`frontRibs`, `frontPlates`,
`capFeet`, `frontExtend`), which STORY-C loads. Their estimate, weight and power draw leave out real parts you can see
on the model, including a powered light strip with no power line.

**Fix.** Add cost-table lines with labels: LED strip per metre plus driver (power draw too), ribbed front, front plates
per plate, puck feet ×4, cap feet, nose per mm. Add an engine test that toggling each likeness field changes the total.

## C8 (should-fix, perf): any look change (a colour scrub, the glow slider) redraws every part's print canvas and material on every frame

`three/Stage.tsx:620-633`:
- `ModulePrims` runs `useMemo(() => drawModulePrint(rm, look, face), [rm, look, face])`.
- Its memo comparator includes `a.look === b.look`.
- `Modules` passes the whole `r.build.look` (`:964`).

`drawModulePrint` (`three/textures.ts:468-482`) reads only `look.legendColor` and `look.legends`. So a transient
`setLook` frame for `accent`, `capColor`, `buttonColor`, `padColor` or `glow` rebuilds, for every part:
- a canvas up to 2560 px on its long side,
- a `CanvasTexture` and its GPU upload,
- a `MeshLambertMaterial` (with the old ones disposed).

On the Performer that is 80 redraws per frame while the colour picker moves. The shared look materials (`lookMats`,
eased by the Ticker) were built so that a colour scrub would need no re-render, and this undoes that.

**Fix.** Pass `legendColor` and `legends` (not `look`) to `ModulePrims`, and compare those. Key the print in
`cachedBig` by `sig + legendColor + legends + face`.

## C9 (should-fix, perf): each component resolves and validates the build again, on every drag and scrub frame

- `core/store.ts` `useResolved` :2391 is a per-component `useMemo(resolveBuild)`.
- `usePrice` :2461 calls `useResolved` again, so `ui/PriceTicker.tsx` resolves twice (`:66` and `:121`).
- Each `useCheck()` (`ui/check.ts:14` → `useVerdict` → `quickVerdict`) runs `validate(…, { vet: false })` on its own:
  `ui/BuildCheck.tsx:68` and `:269`, `ui/steps/Build.tsx:214`, Review, Connect.
- Stage, Chapters, Body and Engraving each call `useResolved`.

**Measured** (probe2, Node, warm, `rane-performer`): resolve 2.5 ms, validate 1.2 ms, price 0.5 ms. A desktop drag
frame with the Build step open runs about 6 resolves, 2 to 3 validates and 1 price, about 18 ms. That is on top of the
store's own 5.2 ms frame, and phones are 3 to 5 times slower.

**Fix.** Make it one selector-level cache keyed on the build object:
- `resolvedOf(build)`, `quickVerdictOf(build)` and `priceOf(build)` in `WeakMap`s, the way `Toast.tsx` `estimateOf`
  already does.
- `useResolved` becomes `useBuilder((s) => resolvedOf(s.build))`.

## C10 (should-fix): the Simple-mode clamp still costs 120 to 180 ms per typed number on the Performer, and P8 measures something else and is flaky

`core/store.ts` `commitNumber` :1609, `core/links/properties.test.ts:303-323`.

- probe6 (`rane-performer`, Simple mode): `setChassis({ width: 300 })` 176 ms, `depth: 200` 123 ms, `height: 10`
  167 ms. That is better than R7-11's 0.5 to 0.7 s, but still a dropped frame or more on desktop and about 0.5 s on a
  phone.
- P8 still times `settle()` alone, not `commit`/`commitNumber`, which R7-11 already pointed out.
- P8 uses a wall-clock limit of 8 ms against a median of about 6 ms. It failed in the full parallel run (12.1 ms) and
  once on its own.

**Fix.**
- Time the store path (`setChassis` on the Performer through `commitNumber`, and a `moveModule` frame).
- Make the timing tests opt-in (`process.env.PERF`), or compare against a baseline measured in the same run (for
  example, settle ≤ 3 × resolve), so a shared machine cannot fail them.
- Cut the clamp cost: probe the six search steps with `cheap` only, and stop the search once a step changes the value
  by less than `step`.

---

## C11 (nice): Undo or Redo pressed during a drag leaves a half-settled build with no history entry, and an old frame on the Redo stack

`core/store.ts` `undo` :2353 and `redo` :2365 set `gesture = null` but leave the drag running and keep
`pendingRelease`. Probe9:
1. `beginGesture`, then move (transient).
2. `undo()`.
3. Move again (transient), then `endGesture`.

The part ends 20 mm away, but the release settle never ran (cheap links only, no Simple-mode refusal) and the layout is
not marked `handArranged`. The future stack still holds the mid-drag frame, which Redo then brings back.

**Fix.** Ignore Undo and Redo while `gestureOpen || dragging` (`ui/useShortcuts.ts:77` and the toolbar buttons), or close
the gesture first.

## C12 (nice): "how many decks" is worked out three different ways

- `ui/Panel.tsx:65`, `ui/CatalogSheet.tsx:238`, `ui/Inspector.tsx:143` and `ui/StageArea.tsx:168` count modules with an
  explicit `deck` field. They skip a deck part saved without one, which means deck 1, and they count a global single
  assigned to a deck.
- `core/store.ts` `decksIn` (:674) counts deck-scope types with `deck ?? 1`.
- `resolve.ts` `r.decks` counts decks that receive `deck.*` capabilities. The price class (`pricing/engine.ts:339`) and
  the checklist use this one.

`singleDeck(base, n)` (`ui/guide/flows.ts:432`) therefore gets a different `n` from what the rules see.

**Fix.** Have the UI use `decksIn` (or `r.decks`), not a copy.

## C13 (nice): dead code and an unused dependency

- `lz-string` is in `package.json` but imported nowhere.
- `core/store.ts` `useVettedVerdict` has no caller, although its comment says the build-check sheet and Review use it.
  They use `useVerdict`.
- `applyFixSafely` is used only by tests.
- Exported and used nowhere, not even in their own file:
  - `three/textures.ts` `jogCenterTex`, `dotTex`, `floorGlowTex`, `faceColorHiddenBySkin`
  - `three/drop.ts` `clientToWall`, `surfaceToClient`
  - `core/library/fit.ts` `fitRecord`, `positionsOf`
  - `core/rules/policy.ts` `hasDeckDuties`
  - `core/rules/util.ts` `deckOfModule`
  - `core/room.ts` `deckPartsOf`
  - `core/defaults.ts` `engravingsOn`
  - `core/artwork.ts` `isArtEngraving`
  - `ui/guide/sizing.ts` `previewSize`
  - `ui/guide/focus.ts` `hasFocus`
  - `ui/pointerWords.ts` `tapWord`
  - `ui/icons.tsx` `IconJog`, `IconKnob`, `IconPad`, `IconScreen`, `hasOwnGlyph`

**Fix.** Delete them, or use `useVettedVerdict` where its comment says it is used.

## C14 (nice): core imports the UI

`core/links/pins.ts:16` imports `flowFor`, `BODY`, `ENGRAVING`, `FINISH` and `FINISH_PARAMS` from
`../../ui/guide/flows`. Flow rank, a core rule, now depends on a UI file, and a copy change in the guide can reorder pin
ranks. **Fix.** Move the chapter order table to `core/` and have `ui/guide/flows.ts` import it.

## C15 (nice): tests that check source text, not behaviour

`three/round12.test.ts:35-41` regex-matches `Stage.tsx`/`Parts.tsx` source (`not.toMatch(/bloom/)`, `toMatch(/darkBoost/)`).
`three/round13.test.ts:56` asserts the literal text `setTimeout(() => reframeAfterResize(before), 260)`. These break on a
rename and pass on a behaviour change (R7-14 named the same pattern in `ui/round14.test.ts`). The store contract under C1
and C2 had no test of the kind "one gesture over N parts / a text edit then another edit, one Undo".
**Fix.** Assert on scene contents (`cacheStats`, a traversal for AdditiveBlending materials) and on store state.

## C16 (nice): the store keeps any number of pins and overrides, but a reload keeps only 400 pins and 120 overrides

`core/links/pins.ts` `withPins` :108 has no cap. `core/sanitize.ts:397-398` keeps the newest 400 pins and the first 120
overrides. Pin order is flow rank ("inside a chapter the more recent pin wins"), so a long session that passes the cap
settles differently after a reload or a code round trip. `engraving:<id>` pins are also never checked against the
engravings that still exist (`partOk` covers parts only, `sanitize.ts:408`). **Fix.** Apply the same caps and the same
liveness check in `withPins`/`withLivePins`.

## C17 (nice): "Estimate up $X" never fires after a slider or a drag

`ui/Toast.tsx:174` returns when `s.past === prev.past`. A gesture's release commit reuses the gesture's entry, so `past`
does not change, and a jog-size slider that adds $300 is never announced. A tile tap is. **Fix.** Compare
`estimateOf(build)` with the gesture base inside `endGesture` (or announce on `gestureOpen` true → false).

## C18 (nice): Remove clears the selection even when the removal was refused

`core/store.ts` `removeModule` :1877 deselects without checking `commit`'s result. In Simple mode, a removal that settle
refuses leaves the part on the model but no longer selected (the settle toast says why), so the person has to find it
again. **Fix.** Keep the selection when `commit` returns 'refused'.
