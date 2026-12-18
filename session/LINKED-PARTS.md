# Linked parts: keeping the controller coherent (LINK12, round 12)

Design only. No code was changed. Pictures are in `/tmp/link12-agent/` (not in the repo).

## 0. In one minute

- **His example, found.** "Screen band" is the player's **Raised screen band** (Body chapter). "How far it is" is its
  **How far forward** slider (`chassis.rearRiseDepth`). The slider moves only the band. The 3D view lifts a part onto
  the band only when the part's centre is on it. So the band's front edge usually runs through the deck screen or a row
  of buttons: 11 of 12 values from 10 % to 60 % cut a part on the Club-style player. Even the default from tapping "Step"
  (28 %) cuts the screen. 3 of the 4 library units with a band also cut a part.
- **Why it keeps happening.** Relationships (panels follow parts, make room for a bigger part, mirror deck 2) are
  wired into some edit paths and not others. The guide's tiles get most of them. The part inspector, raw body sliders,
  rotate and the band get few or none.
- **Recommendation.** One **settle pass** after every edit, inside the store's `commit`. It walks a list of named
  **links**, and each link can spot and repair its own breach. Who wins: buildable > the current edit > the person's
  earlier choices in flow order (Body first) > followers > defaults. Simple mode never leaves anything incoherent.
  Advanced mode keeps a deliberate override, draws it as set and marks it. Each edit gets one toast and one Undo.
- **Build order.** Day 1: the band fix alone. Next: wrap today's code in `settle` without changing behaviour. Then
  three engineers in parallel: links, pins and priority, UI and 3D. Property tests last.

## 1. His example: the band edge cuts the waveform screen

**Conclusion: core never links the band to the parts on it. The 3D view decides per part, by its centre.**

Repro with real clicks: Club-style player, Build, Body, Raised screen band, **Step**, drag **How far forward**.
Pictures: `owner-example-band-20pct-top.png` (the edge crosses the middle of the waveform screen),
`owner-example-band-10pct-side.png` (the screen stays low and the shelf rises through it),
`owner-example-band-22pct-side.png` (the screen is lifted and its front third hangs in the air),
`owner-example-ramp-12pct-side.png` (Ramp: the slope runs into the screen).

Measured with `resolveBuild`. The body is 462 mm deep. Parts by depth: screen 10 to 147 mm, browse 84 to 148, hot cues
154 to 177, navigation and loop 182 to 226, jog 232 to 450.

| How far forward | what the edge cuts |
|---|---|
| 10 to 25 % | the screen (left low or hanging over), browse |
| **28 % (the default)**, 30 % | screen and browse hang 18 mm over the step |
| 35 to 45 % | hot cue row, then navigation and loop |
| 50 % | nothing (the only clean value tested) |
| 55, 60 % | jog and tempo fader |

Library: the CDJ-3000 style (hot cues), CDJ-2000NXS2 style (hot cues, navigation) and SC6000 style (browse) cut a part.
The XDJ-1000MK2 style is clean. That part is a data fix for LIB12.

Cause in the code:
1. The slider (`setChassis({ rearRiseDepth })` in ui/guide/Body.tsx) and `setRaisedRear` (core/store.ts) only clamp
   the number. `withChassis` handles size, panels and walls but not the band. Core rules, resolve, arrange, place and
   room never mention it.
2. three/Stage.tsx puts a part on the band when `bounds.y + bounds.h / 2 < depth * rearRiseDepth`. That is a centre
   test. The shell (`riseOf`, three/Body.ts) is drawn from the number alone.
3. The tile sets `rearRiseDepth: 0.28` whatever parts are there.

Also found in the same lines (read, not photographed): `const drop = wall || rise ? 0 : ...`. As soon as there is a
band, every part ignores its panel's recess, so parts float above a recessed fader panel.

## 2. Inventory: what is linked today

**Conclusion: about half the relationships exist, but only on some edit paths.** Guide tiles go through
`setParamMakingRoom`. The inspector (`setModuleParam`), `rotateModule` and `setModuleAssign` go through a bare
`commit`, which only runs `withScaledSections`, `keepEngravings` and `styleLeft`. The body sliders (`setChassis`)
add panels and walls, nothing more.

| relationship | should | today |
|---|---|---|
| **Body size ↔ parts** | shrinking tidies the parts inside or stops; a later part never grows a body the person set without a yes | Partly: tiles grow it; Width and Depth let parts hang off; the inspector does nothing |
| **Raised band ↔ parts** | the edge never cuts a part. The band follows what it carries | **Missing** (his example) |
| **Band ↔ panels** | parts keep their panel's recess under a band | **Missing** |
| **Corner radius ↔ parts** | a round corner never clips a part | Missing (`fit.out-of-bounds` tests a rectangle) |
| **End rails, LED strip ↔ parts at the edges** | parts keep clear | Likely missing for parts. ART12 handles text (R6-3) |
| **Height ↔ sockets, deep controls** | never below `bodyNeeds().minHeight` | Partly: "How slim" respects it. "Exact height" goes to 10 mm with only a rule |
| **Tilt ↔ height, band, rear legs** | rear edge under 330 mm. Legs when tilted | Linked (`maxTilt` clamp, `rearSupport` auto) |
| **Panels ↔ parts** | panels move with their parts | Linked (`withScaledSections` in `commit`) |
| **Wall parts, sockets ↔ walls** | stay inside | Partly: `settleWalls` widens; height is only a rule |
| **Deck parts and deck screen ↔ their jog** | stay together when the jog grows, turns or moves | Partly: `pushApart` on guide taps only; a drag moves the jog alone |
| **Left ↔ right deck** | a change on deck 1 happens on deck 2 | Partly: guide tiles yes; inspector and drags change one side |
| **Strips ↔ strips, crossfader ↔ strips** | strips share options; crossfader centred | Partly: guide only; centring only in auto-arrange |
| **Decks ↔ channels** | each deck has its strip | Linked for `setDeckCount`. Not for duplicate (R10-7) |
| **Engravings ↔ surfaces and parts** | follow their part, keep clear | Linked (`keepEngravings`, `clearSpotFor`; ART12 R10-4) |
| **Real unit, hand-laid layout ↔ edits** | adds never re-lay them | Linked (`styleLeft`, `handArranged`) |

The pattern: relationships belong to edit paths, not to the build, so every new path starts out incoherent.

## 3. What good tools do

**Conclusion: a fixed priority order (must, then the current edit, then the person's earlier choices, then automatic
values), and dependents that move with what they depend on.**

- **Strengths.** In Cassowary, the solver behind Apple's Auto Layout, "REQUIRED constraints must be satisfied; the
  remaining strengths will be satisfied with declining priority". The dragged value is an *edit variable*. A *stay*
  keeps a value. ([Cassowary](https://cassowary.readthedocs.io/en/latest/topics/theory.html),
  [strengths](https://docs.rs/cassowary/0.3.0/cassowary/strength/index.html))
- **Configurators.** Siebel treats "each item the user selects ... as another constraint". When nothing fits, it
  offers to "undo the current selection or previous selections"
  ([Oracle](https://docs.oracle.com/cd/G30561_01/books/ProdAdm/c-About-Configuration-Constraint-Processing-abu1005156.html)).
  A patent ranks user decisions above automatic ones ([US8458050](https://patents.google.com/patent/US8458050)).
- **Parametric CAD.** Creo keeps "referential integrity": "you cannot place a child feature before its parent". When you
  drag a feature, its dependents come with it
  ([PTC](https://support.ptc.com/help/creo/creo_pma/r9.0/usascii/fundamentals/fundamentals/About_Manip_Order_of_Feat_on_Model_Tree.html)).
  For us, the body is the parent of the parts.
- **Hug or fixed.** Figma sizes are fixed (pinned) or hug their contents
  ([handbook](https://designcode.io/figma-handbook-hug-content-resizing)). Our band and panels should hug their parts.

## 4. The design

### 4.1 Links

**One small, stateless object per relationship, all in one list.**

```ts
// core/links/types.ts
export type Strength = 'required' | 'follow';      // required = buildable; follow = keeps things in step
export interface Breach { link: string; ids: string[]; says: string }   // "The band edge cuts the deck screen"
export interface Link {
  id: string;
  strength: Strength;
  watches: ReadonlyArray<'size' | 'band' | 'panels' | 'parts' | 'params' | 'walls' | 'height' | 'engravings' | 'decks'>;
  breaches(b: Build, r: ResolvedBuild): Breach[];
  /** repair one breach without touching what ctx protects; null = cannot */
  repair(b: Build, breach: Breach, ctx: SettleCtx): { build: Build; said: string } | null;
}
```

Nothing is thrown away: each function that makes room today becomes the repair of one link. `styleLeft` and
`handArranged` stay and act as pins. `setParamMakingRoom` and `previewParamChange` keep their API, and the inspector
now gets the same behaviour.

| link | strength | repair (mostly today's code) |
|---|---|---|
| `on-body` (corners counted), `controls-clear` | required | the make-room ladder of `paramMakingRoom` (retidy, push apart, grow, arrange). Growth is blocked while the body is pinned |
| `band-whole-parts` | required | edge to the nearest stop (4.4) |
| `walls`, `height-needs`, `tilt-limit` | required | `settleWalls`; height up to `bodyNeeds().minHeight`; the `maxTilt` clamp |
| `engravings` | required | `keepEngravings`, `clearSpotFor` |
| `panels-follow`, `band-hugs` | follow | `withScaledSections`; the band is treated as a virtual panel |
| `mirror-partner` | follow | the partner gets the same option and its mirrored place (`withDeckSymmetry` for one pair) |
| `strip-set` | follow | strips share their options; the crossfader is re-centred |
| `deck-group` | follow | a moved jog takes its deck's parts with it (one offset) |
| `deck-has-strip` | follow | `setDeckCount`'s strip logic, also when a duplicate makes a new deck |

### 4.2 Who wins

**The current selection gets what it asks for while the unit stays buildable. It beats anything the person did not
choose. It beats something they chose earlier only with a visible yes.**

1. **Buildable** (required links). Never left broken in Simple mode.
2. **The current edit** keeps the value asked, or the nearest buildable value (as the tilt clamp does today).
3. **Earlier choices, in flow order.** A *pin* is a value the person set themselves: body size, band, feet, a part's
   size. Template values are not pins. A real unit (`inspiredBy`) pins its body and layout (R10-3). Between two pins
   the earlier chapter wins: Body, then the part chapters in `flows.ts` order, then Finish, then Engraving. Inside a
   chapter, the more recent choice wins. A later edit that would break a pin first tries to fit around it: retidy
   inside the body, or offer the smaller version of the part (R10-3's `SmallerVersion`). Only then does the tile read
   "Body grows 52 mm", and tapping it is the yes.
4. **Followers** (`follow` links). 5. **Defaults.**

Data: `build.pins?: string[]` (`'body.size'`, `'body.band'`, `'part:<id>.size'`). Body controls, the inspector and
guide tiles write pins. Start over clears them all. Auto-arrange clears the layout pins. Old builds have none, so they
behave as today.

His other example ("I select a body, later something bigger"): the body size is pinned and a 10 inch jog does not
fit. The deck retidies inside the body. If that fails, the tile offers "8 inch fits this body" and labels the 10 inch
"Body grows 52 mm". The body never grows silently.

### 4.3 The settle pass

**One function inside `commit`, so the inspector, drags, sliders, adds, fixes and deck count all get the same
behaviour.**

```ts
export function settle(before: Build, made: Build, edit: Edit): { build: Build; report: SettleReport }
// Edit = { kind: 'chassis' | 'param' | 'move' | 'add' | 'remove' | 'decks' | 'sections' | 'engraving' | ..., ids?, field?, scrub, forced }
```

1. Run only the links that watch what changed. During a slider scrub, run only the cheap geometric ones. Run all of
   them on release, as `setParamMakingRoom` does today.
2. Take the breaches that are new since `before`. Forced overrides (4.5) are skipped. A loaded build is never changed
   by itself: its breaches show as "worth a look".
3. Repair the required links first, then the follow links. Each repair moves the lowest-priority thing involved (4.2).
   It never changes the current edit or a pin.
4. Repeat until nothing breaks, at most 4 rounds. If a required link still breaks: in Simple mode, clamp the edit to
   the nearest buildable value (search between old and new) or refuse it with the reason. In Advanced mode a forced
   edit stays as an override.
5. Report what moved, the ids to highlight, and one sentence.

Budget: under 8 ms per scrub frame and under 40 ms on release, on the biggest library unit.

### 4.4 The band (the fix for his example)

**The band carries whole parts. Its edge sits only in the gaps between rows of parts.**

- `bandStops(build)` returns the gaps between the top parts' depth ranges, with a 2 mm margin, and names each one.
  On the Club-style player: **151 mm "The screen"**, **180 mm "Screen and hot cues"**, and **229 mm "Everything
  above the jog"**.
- Simple mode replaces the slider with tiles: "What sits on the band". Advanced mode keeps the slider. It shows the
  stops as ticks and snaps to them. If you hold it between two stops for 0.6 s and let go there, that counts as forced.
- Ramp and Step start at the first stop instead of a fixed 28 %.
- `band-hugs`: when the screen grows or a part on the band moves, the edge follows, through `withScaledSections`.
- resolve gives each part `onBand` and `lift`. Stage.tsx draws from those (no centre test) and keeps the panel drop
  under a band.
- A new rule, `fit.band-cuts` ("worth a look"), covers forced and loaded cases. LIB12 fixes the 3 units.

### 4.5 "Really unusual" in code

**Unusual means forced: in Advanced mode the person deliberately overrides a link. We keep it and draw exactly what
they set.**

- Forced: Advanced mode plus a direct action. That means a drag on the model, a typed number, a slider held between
  stops, or "Keep it my way" on the toast. Simple mode never forces anything.
- Stored in `build.overrides?: Array<{ link: string; ids: string[] }>`, which survives a reload and the build code. The settle pass
  leaves it alone until "Put it back in line" (inspector, Review) or until those parts change.
- Shown as set (the band through the screen), with a thin amber outline. The status says "1 set your way" and
  Review lists it. A part hanging off the body stays a "to fix" error, forced or not.

### 4.6 Telling the person

**One toast, one line, one Undo.** The sentence comes from the report, for example "Band now ends just in front of the
screen" or "Deck 2's jog matched deck 1, and 1 more". The moved parts are highlighted for 1.2 s (`setHighlight`).
Undo is the single history entry that `commit` already records, because `settle` runs inside it. During a scrub there is no toast:
the model and the slider's stops show what is happening.

## 5. File plan

- New `core/links/`: `types.ts`, `index.ts` (`settle`, the list), `body.ts` (on-body with corners, band links,
  `bandStops`, height, tilt), `layout.ts` (controls-clear, deck-group, panels, walls, engravings), `pairs.ts` (mirror,
  strips, deck strips), `pins.ts` (pins, overrides, flow rank passed in from `flows.ts`).
- `core/store.ts`: `commit(fn, transient, edit)` calls `settle`. Every action passes its `Edit`. `setRaisedRear` snaps.
- `core/types.ts`, `sanitize.ts`: `pins?`, `overrides?`, `ResolvedModule.onBand` and `.lift`. `core/resolve.ts`
  fills them.
- `core/rules/fit.ts`: `fit.band-cuts`, and a corner check in `fit.out-of-bounds`.
- `three/Stage.tsx`: lift from resolve, and the panel drop under a band.
- `ui/guide/Body.tsx`: band tiles and slider stops. Toast, Inspector, Review: report line, "Keep it my way", amber
  outline, overrides list.
- `core/BODY.md`: a new section, "Linked parts".

## 6. Test plan

**One property: no edit leaves a required breach unless the person forced it.** It runs as a seeded random walk like
round 11's 633-tap test, with no new dependency.

- **P1 coherent:** 200 seeds × 30 random edits on every starter and 12 library units, in Simple mode. After every edit
  there is no required breach outside the overrides. The edits: body size, height, slimness, tilt, corner, band,
  panels, guide taps, inspector params, add, remove, move, rotate, deck count, symmetry, engraving, auto-arrange.
- **P2:** the edited field ends at the value asked or the nearest stop or limit. **P3:** a pinned body changes only on a
  body edit or a grow tile. **P4:** `settle` twice gives the same result as once, and a no-op edit returns the same
  object. **P5:** a slider dragged out and back ends deep-equal. **P6:** one Undo restores `before`. **P7:** overrides
  survive sanitize and the build code. **P8:** the time budgets.
- **Examples:** his band sweep (no cut at any value; stops at 151, 180 and 229 mm), the 3 library units, a 10 inch jog
  on a pinned body (the smaller jog is offered), and the deck 1 jog changed in the inspector on a mirrored board
  (deck 2 follows).
- **Browser:** re-run `/tmp/link12-agent/sweep.cjs` and LOOK.

## 7. Build order (2 or 3 engineers)

**The band fix ships first because it stands alone and fixes his example. Next comes the settle pass as a refactor
that changes no behaviour. Then the work splits in parallel.**

1. **Day 1, one engineer:** `bandStops`, snapping in `setRaisedRear`, tiles that start at the first stop, resolve's
   `onBand` and `lift` read by Stage, and the panel drop under a band. Tell LIB12 about the 3 units.
2. **Half a day, one engineer:** `core/links` with `settle` calling today's functions in today's order. All tests stay
   green. Publish `Edit`, `SettleReport` and `bandStops` the same day.
3. **In parallel:** **A (core links):** band-hugs, corners, height, deck-group, strip-set, mirror-partner,
   deck-has-strip, and the rules. **B (store):** pins, flow rank, overrides, clamp-or-refuse, the on-body ladder
   gated by pins, and every action passing its `Edit`. **C (UI and 3D):** the toast, "Keep it my way", the amber
   outline, Review's list, and the band tiles and stops.
4. **Last:** P1 to P8 (A or B). Then user agents run three stories: "a beginner builds a player", "body first, then a
   big jog", "an advanced user forces the band".
