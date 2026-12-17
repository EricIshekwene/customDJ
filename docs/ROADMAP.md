# Roadmap

What the foundation does not do yet, in a suggested order, with how each item plugs into what exists.
The second half lists limitations you can verify in the code today.

Sources: the product owner's brief and demo brief (summarised in `session/BRIEF.md` and
`session/SESSION.md`), and a comparison of the catalog with the knowledge base.

## Next steps, in order

The order puts cheap things that unlock feedback first, and things that need outside decisions last.
It is a suggestion, not a commitment.

1. **Public hosting and a shareable link.**
   `npm run build` already produces static files with a relative base, so any static host works. The repo
   has no remote yet; it needs its own private repository (decision D4 in `session/SESSION.md`). For a link
   that opens a specific build, encode the build JSON in the URL fragment and load it at start through
   `parseBuildCode` (`app/src/ui/buildCode.ts`) and `loadBuild`. The `lz-string` package is already a
   dependency but nothing imports it yet; it is the obvious tool for this.

2. **Save a build behind an email address, plus a feedback form.**
   A build is already plain JSON with `schema: 1`, and "Copy build code" already serialises it. What is
   missing is somewhere to send it: a small backend or a hosted database with one table (email, build
   JSON, estimate total, score, free-text feedback, timestamp). The form belongs on the Review step
   (`app/src/ui/steps/Review.tsx`). This is the first feature that needs the network, so the "no network
   at runtime" rule and the content security policy must be relaxed for exactly one endpoint, on purpose.
   Add a schema migration step before real users save builds (see limitations).

3. **Analytics on which crossover features people combine.**
   Every `ModuleDef` has `suggestedFor` and `origin`, and every build has a `base` and a `templateId`. A
   "crossover" is a module on a base outside its `suggestedFor`. Logging the base, the template, the list
   of module types with their non-default params, the estimate and the open issue ids at save time answers
   the product question. It rides on the backend from step 2 and needs a privacy note.

4. **More templates and components.**
   Recipes are in `docs/EXTENDING.md`. Gaps between the catalog and the knowledge base today:
   - *Turntable-style deck.* The jog offers a 12-inch motorized platter, but there is no tonearm, no
     start / stop button and no 33 / 45 speed buttons.
   - *Sampler / drum section.* Pads have a sampler pad mode and there is a single "Sampler trigger"
     button, but no dedicated sampler section with its own volume.
   - *Displays in channel strips.* `channel-strip` has no screen option. Screens exist only as the deck
     display, the main display, the jog centre, the FX status screen and the single screen.
   - *Motorized faders.* `FaderPrim` has no motor field; this needs a type change, a cost and a power
     figure (recipe 3).
   - *Mixer extras from the knowledge base:* send / return, split cue, a second headphone section.
   - *System options:* battery power, wireless, a lighting (DMX) output. `SystemSpec.power` has three
     values and `Connector` has no lighting socket.
   - *Censor.* The capability `deck.censor` exists in `types.ts`, but no deck module provides it.
   - *Templates.* Nine exist. Missing archetypes include a four-deck standalone all-in-one and a
     turntable-style single deck.

5. **Per-control free placement.**
   Today the unit of placement is the module. Two routes, not exclusive:
   - Make the nine `single-*` modules count for a deck. They are `global` scope, so a lone play button
     sets the role `play` but provides no `deck.play`, and the deck rules do not see it. Giving singles a
     deck or channel assignment (scope chosen by the picked job) fixes that inside the existing model.
   - Add per-primitive offsets to `PlacedModule` (for example `overrides: { [primitiveId]: { dx, dy } }`)
     and apply them in `resolveModule` after `layout()`. This is why primitive ids must stay stable. The
     overlap check that the catalog test kit does per module would then also be needed as a build-level
     rule, because the user could drag one control onto another.

6. **Image upload for custom skins.**
   `Chassis.skin` is `{ pattern, colorA, colorB, scale }` and `drawSkin` in `app/src/three/textures.ts`
   paints it onto the faceplate canvas. An uploaded image is one more pattern drawn with `drawImage` on the
   same canvas. Keep the image out of the build JSON (local storage is small and the build code would
   become huge): store it separately and reference it by id. The price line for a printed skin already
   exists (`COST.chassis.skin`).

7. **Deeper play mode.**
   A first version exists (`app/src/play/`, `docs/ARCHITECTURE.md` section 12): synthesized grooves, one
   echo effect, and a mapping from primitive roles to behaviour. Deeper means: load real tracks (which
   needs file access and decoding), drive the screen primitives from the playing deck, give the remaining
   roles a function (key lock, slip, quantize, pad modes, beat FX selection, mic), and add headphone cue as
   a second output. The contract with the 3D scene (`press`, `release`, `turn`, `jogAngle`, `litOverride`,
   `valueOverride`) should not need to change.

8. **AI assistant that designs from constraints.**
   The foundation was shaped for this. The catalog is machine-readable: `allModuleDefs()` returns every
   component with its params, options and plain-language help. `resolveBuild`, `validate` and `priceBuild`
   are pure functions, so an assistant can run a design loop without the UI: propose a build, resolve,
   read the issues and the price, adjust until the constraints hold (budget, width, "must scratch"). It
   should change the build only through the same store actions the UI uses (`addModule`, `setModuleParam`,
   `setSystem`, `setChassis`, `autoArrange`) and through `applyFix` with the `Fix` payloads the rules
   already emit, so every assistant change is validated, priced and undoable like a human one. It needs
   a model endpoint, so it also depends on the network decision in step 2.

9. **Real pricing quotes.**
   `PriceBreakdown.lines` is already a merged bill of materials with quantities. Replacing estimates with
   quotes means replacing numbers in `COST` with supplier prices per volume tier, and adding what
   `knowledge/07-pricing-and-costs.md` section 6 lists as excluded: certification, tooling, shipping, tax,
   licences. Until then every price must stay labelled as an estimate.

10. **Hardware prototype path.**
    Every primitive carries real millimetre positions and sizes, so a faceplate drawing (cut-outs and
    drill centres from `ResolvedBuild.primitives` and `primExtent`) and a parts list (from the price lines)
    can be exported from a build. `knowledge/06-3d-materials-and-finishes.md` covers materials and how
    custom faceplates, skins and engraving are made. A sensible first prototype is one template, built
    once, to test the cost table against reality.

## Known limitations (verified in the code)

Data and store

- **No schema migration.** `Build.schema` is the literal `1`. `loadSaved` in `core/store.ts` and
  `parseBuildCode` accept only that. Any change to the shape of `Build` needs a version bump and a
  migration, or saved builds are dropped.
- **Module type ids and param keys are permanent.** Builds reference them as strings. A removed type
  becomes an "unknown" module (kept, warned about by `build.unknown-module`, not drawn or priced). A
  renamed param silently falls back to its default.
- **`unique` is not enforced by the store.** `addModule` and `duplicateModule` will add a second jog to a
  deck. The catalog sheet blocks it and the rule `workflow.duplicate` warns, nothing more.
- **Every transient update writes to local storage.** `commit` saves on each drag frame. It works, but it
  is a write per pointer move.
- **Deck and channel counts are capped in the UI only.** The catalog sheet offers decks 1–4 and channels
  1–6; nothing else enforces it.

Layout

- **Placement is per module, on a 2 mm grid, in 90° steps.** Controls inside a module cannot be moved
  individually (roadmap step 5).
- **"Tidy the layout" resets every rotation to 0** and places modules by type id. Module types it does not
  know go in a catch-all row.
- **Fit rules use rectangular footprints.** Two jog sections overlap when their bounding boxes do, even if
  the round platters would clear each other.
- **Single controls do not satisfy deck or channel rules** (they are global scope; roadmap step 5).

Rules

- **About half of the declared capabilities are not read by any rule.** They are provided by the catalog
  and reserved for later rules: for example `deck.sync`, `deck.keylock`, `deck.loop`, `mix.filter`,
  `mix.meter`, `fx.beatFx`, `browse.load`, `display.touch`.
- **A rule that throws is skipped silently** (`runRules`). Good for the UI, easy to miss in development:
  rely on the tests.
- **The brand-name test covers only issue text and price-line labels.** Module names, blurbs, option
  hints and docs are checked by review only.

Pricing

- **Most cost numbers are reasoned estimates**, not prices read from a seller. The evidence level of each
  number is in `knowledge/07-pricing-and-costs.md`.
- **Chassis height, corner radius and tilt do not change the price or the weight.** Both use footprint area
  and material only.
- **A skin costs the same for every pattern, and an engraving costs the same for every style and font.**
- **All-in-one standalone systems are filed under the `controller` base** for market anchors.

3D and UI

- **Everything is procedural.** Parts look generic by design; there are no scanned or licensed models.
- **Play mode is new.** Only the roles listed in `docs/ARCHITECTURE.md` section 12 do something; other
  controls light up or move without effect. Sound is synthesized; no real tracks.
- **Dev-only globals.** `tools/flow.cjs` and `tools/shoot.cjs` need `window.__builder` and
  `window.__stage`, which exist only on the dev server. `tools/shoot.cjs` also reads `window.__templates`,
  which the app never sets (the value is unused).

Repo

- **No remote, no CI.** Tests and the type check run by hand.
- **`app/README.md` is the scaffold's default text**, not project documentation.
- **`lz-string` is installed but unused** (roadmap step 1).
- **Playwright is not in `app/package.json`.** The browser scripts need it available to Node separately.
