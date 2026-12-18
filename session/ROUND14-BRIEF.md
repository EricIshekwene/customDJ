# Round 14 brief: linked parts (second half)

Read first: `session/LINKED-PARTS.md` (the design; this round builds section 7 step 3 and the property tests of step
4), `session/ROUND8-BRIEF.md` (top part: standing rules, Mobbin rule, browser-check recipe), `session/ROUND13-BRIEF.md`,
`app/src/core/BODY.md` (section 26 "Linked parts": the types LINK13 published: `Edit`, `SettleReport`, `Breach`, `Link`,
`settle`, `SETTLE_STEPS`, `bandStops`, `snapBand`, `bandEdge`, `bandLiftAt`, `panelUnderBand`). Repo
`/home/user/gear-builder`, app in `app/`. Round 13 is committed locally. Dev server at http://localhost:5190 (do not
start or stop it; never kill a process you did not start). The parent owns git. The repo is PUBLIC: no photos of real
products, maker logos, manuals or third-party screenshots in tracked files.

Be economical: focused tests while you work, then `npx tsc -p tsconfig.app.json --noEmit` and `npx vitest run` (from
`app/`) ONCE at the end. Others work in parallel; a failure in a file you do not own is theirs, say so. Deadline 75
minutes. Final report at most 200 words: per task DONE (how verified) / PARTLY / NOT DONE, exports others need, changes
needed in files you do not own, picture paths, any Mobbin `ai_usage_notice` text word for word.

The owner's words that drive this (17 Dec): "if I'm editing one component, I need to make sure that another component
is also being edited so the controller continues to make sense ... if the user does something really unusual, then we
show their unusual thing ... the earlier decisions they make are more important. For example, if I select a body in the
beginning and later do something bigger than the body, then maybe that component is too large or should automatically
change." Simple mode never leaves anything incoherent; the current edit gets what it asks while the unit stays
buildable; earlier pinned choices (Body first) beat later ones; a later edit that would break a pin first fits around
it (retidy, the smaller version of the part, CORE12's `smallerVersions` in `core/fitpart.ts`), and only then offers
"Body grows N mm" as a tile the person taps. One toast, one line, one Undo per edit.

## Contract (first 15 minutes, PINS14 publishes, LINKS14 reads)

PINS14 adds to `core/links/types.ts` (append only) a `SettleCtx` with `protects(build, target): boolean` (target = a
module id + field, or 'body.size', 'body.band', ...), `rankOf(target): number` (flow order: Body, then the part chapters
in `ui/guide/flows.ts` order, then Finish, then Engraving; more recent wins inside a chapter), `forced(linkId, ids)`, and
`edit: Edit`. Until it lands, LINKS14 codes against that shape.

## PINS14 (pins, priority, overrides): `core/store.ts`, `core/links/pins.ts` (new), `core/links/types.ts` (append only), `core/types.ts` (`Build.pins?`, `Build.overrides?`), `core/sanitize.ts` (keep them), `core/room.ts`, `core/fitpart.ts`.

1. `build.pins?: string[]` ('body.size', 'body.band', 'body.feet', 'part:<id>.<param>') written by the body controls,
   the inspector and guide tiles through the store actions (every action passes its `Edit` into `commit`); template
   values are not pins; Start over clears them; auto-arrange clears layout pins; old builds have none (behave as today).
2. The make-room ladder in `room.ts` is gated by pins: a pinned body is never grown by a later part edit; the order
   becomes retidy inside, the smaller version of the part, then refuse with the tile offering "Body grows N mm" (the
   tap on that tile is the yes and unpins the size). `previewParamChange` shows exactly that on the tile.
3. Clamp or refuse: in Simple mode an edit that would leave a required breach is clamped to the nearest buildable value
   (search between old and new) or refused with the reason; in Advanced mode a forced edit (drag on the model, typed
   number, slider held between stops, "Keep it my way") is stored in `build.overrides?: Array<{ link, ids }>` and
   left alone by settle until "Put it back in line" or until those parts change. Overrides survive sanitize and the
   build code.
4. User test R10-7 leftover: `setDeckCount` 4 -> 4 separate says strips were added for decks 3 and 4 when they were
   already there; say what really happened.
5. Tests: P2, P3, P6, P7 of LINKED-PARTS.md section 6, and "body first, then a 10 inch jog": the 8 inch is offered, the
   body never grows without the tap.

## LINKS14 (the links and the property tests): `core/links/**` except `pins.ts` (and append-only `types.ts`); `core/rules/**`; `core/resolve.ts`; `core/system.ts`; `core/arrange.ts`, `core/place.ts`.

1. Turn LINK13's settle steps into named links with `breaches` and `repair` (LINKED-PARTS 4.1): `on-body` (corners
   counted: a round corner never clips a part, add the corner check to `fit.out-of-bounds`), `controls-clear`,
   `band-whole-parts`, `band-hugs` (the band edge follows when the screen grows or a part on it moves), `walls`,
   `height-needs`, `tilt-limit`, `engravings`, `panels-follow`, `mirror-partner` (an inspector change or a drag on deck
   1 happens on deck 2, mirrored), `strip-set` (strips share options, the crossfader re-centred), `deck-group` (a moved
   jog takes its deck's parts with it), `deck-has-strip` (also when Duplicate makes a new deck). Repairs move the
   lowest-priority thing via `SettleCtx` and never the current edit or a pin. Only links that watch what changed run;
   a scrub runs only the cheap geometric ones.
2. `socketsFit` uses `packSocketRows` (core/defaults) for `rows` and `minWidth` (Xone:92 style needs two rows); tell
   UI14 how the two rows split so the 3D strip draws the same split.
3. Property tests P1, P4, P5, P8: 200 seeds x 30 random edits on every starter and 12 library units in Simple mode, no
   required breach outside overrides after any edit; settle twice = once; a slider out and back ends deep-equal;
   under 8 ms a scrub frame and 40 ms on release on the biggest unit (measure in vitest, report the numbers).

## UI14 (what the person sees): `app/src/ui/**`, `app/src/three/**`.

1. The toast takes its line from the `SettleReport` ("Deck 2's jog matched deck 1, and 1 more"); the moved parts light
   up for about 1.2 s (`setHighlight` or the existing glow of guided parts, NOT an LED glow: dark mode has no glow).
2. Advanced mode: "Keep it my way" on the toast after a repair (makes it an override), a thin amber outline on parts
   in an override (three), "1 set your way" in the status, overrides listed in Review and the inspector with "Put it
   back in line". Simple mode shows none of this.
3. The band in Advanced mode: the slider shows the stops as ticks and snaps; holding between stops for 0.6 s and
   letting go there forces it.
4. A tile that would grow a pinned body reads "Body grows N mm" and the smaller fitting option reads "Fits this body".
5. Rear sockets in two rows drawn with the same split as LINKS14's `socketsFit`.
Mobbin references first for the override outline, "Keep it my way" and the Review list (rule in ROUND8-BRIEF.md), one
locked and two considered per slot, appended to session/DESIGN-REFS.md. Browser checks with real clicks; pictures
under `/tmp/ui14-agent/`, LOOKED at. Desktop stays model left, editing right from 720 px.

## LIB13 (real units): `app/src/core/library/**`, `tools/library/**`, `session/LIBRARY-COVERAGE.md`.

1. The CDJ-3000, CDJ-2000NXS2 and SC6000 styles: their raised band cuts a part (`fit.band-cuts`, BODY.md section 26).
   Set each band to the stop that matches the real unit (snap with `snapBand` / `bandStops`), regenerate, and make
   `core/library/round7.test.ts` pass without allow-listing. LOOK at a side view of each.
2. Rane Four style fader plate colour `#272a31` reads blue: about `#24262b`.
3. Kontrol S8 and Twitch styles: set the new `stripNudge` and tempo `control: 'encoder'` where the real units have them.
4. FLX4 style: deck 2 has no SYNC button (the real unit has one on each deck).
Regenerate with `node tools/library/convert.mjs`, run the library, round-trip and outlier tests.
