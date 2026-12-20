# Design review

This optional review adapts the guided checks in `knowledge/05-validity-rules.md` and `app/src/core/rules` to V3 recipes. It uses the current placement types, connector identifiers and live playback assignments. A display that only shows track information cannot substitute for a Play control. The review cannot determine sound card availability, wiring, actual motor power, regulatory compliance or physical manufacturing tolerances from the catalog.

## Scope

- An empty design gets one starting suggestion. A spacing error takes priority over completeness checks. The review can propose moving a control if that single change resolves all layout errors.
- Existing presets retain their instrument category. The reference checks look for missing functions the source supported. A mixer with hot cues or loop controls does not need transport buttons. A player can work without a central mixer. A digital record controller does not need a tonearm.
- A custom build infers its purpose from the active controls. The instrument selector overrides this for ambiguous layouts and review scenarios. The selection stays in the panel and does not silently change the recipe.
- The checks cover start and cue, hand timing, tempo and hot cues, two player groups accidentally routed to one deck, channel levels and trim, crossfader and master control, physical turntable assemblies, add-on controls, effect selection and triggering, display and media access and optional onboard audio openings.
- Host audio is valid by default. Choose **Plan onboard audio** to check physical output and headphone space. An all-in-one review includes these checks. Port recognition uses known physical socket styles and source identifiers. A valid pair reserves space for connectors. It establishes no electrical connection.

## Integration

`review(db,recipe,options)` returns the detected and chosen intent, a checklist, counts and issues with stable subject IDs. Options are `intent`, `onboard`, `available(deviceId)` and `fixes`. Use `fixes: false` for a fast summary. `createAdviceEditor` receives the catalog index, a recipe getter, app-level apply and optional selection, notification and donor-availability callbacks. Open the modal from Checks.

A proposed fix starts from a fresh recipe copy. Existing controls with cleared assignments and removed source parts are considered first. New parts are sourced from available presets and placed with the shared nearest-free search. The proposed result must pass V3 validation and the full layout check. Any newly unresolved aperture on a main, raised or vertical plate disqualifies the proposal. The app applies one recipe per confirmed fix. The modal offers immediate undo and the regular history keeps earlier changes. A stale suggestion must be reviewed again if the underlying recipe has changed.

Run `node --test advice/*.test.mjs` in the studio folder. The suite checks all 62 presets, intentional mixer/player/add-on configurations, missing controls, role repairs, deck duplication, stereo pairs, spacing and undo-safe recipe copies.
