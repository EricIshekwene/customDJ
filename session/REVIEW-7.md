# REVIEW-7: round 14 (linked parts), independent review

Reviewer: REVIEW7, 2026-12-18 06:00 to 06:45 UTC. Scope: `git diff HEAD` plus the untracked round 14 files, against
`session/ROUND14-BRIEF.md`, `session/LINKED-PARTS.md` and `app/src/core/BODY.md` section 26. No source file was edited.
Another agent was editing core files during the review. Every finding below was re-run against the working tree at
about 06:11 UTC (after its FIX14 changes to `settle`, `commit` and `endGesture`).

Probes are throwaway vitest files under `/tmp/review7/` (not in the repo). Run them from `app/` with
`npx vitest run --config /tmp/review7/vitest.config.ts --silent=false /tmp/review7/pN.test.ts`.
The round 14 suites (`pins.test.ts`, `links14.test.ts`, `round14.test.ts`, `settle.test.ts`, `band.test.ts`) pass:
69 of 69.

Not repeated here because they are already known: Keep it my way vs deck 2; Put it back in line and the band between
stops; setRaisedRear inside forcing(); slider out-and-back through the store; Duplicate's Edit field; spots.ts
twoRowWidth; scratch probe files.

Counts: **4 blocker, 7 should-fix, 8 nice.**

---

## R7-1 (blocker): any param pin, even a Finish colour, freezes the part for every repair and follower. Flow rank is never used

**Where:** `core/links/pins.ts:90-91` (`covers`), `core/links/links.ts:76` (`movable`), `links.ts:495` (mirror-partner),
`links.ts` strip-set and deck-group (`movable(made, ctx, x.id)`).

**What is wrong:** `movable()` asks `ctx.protects(b, 'part:<id>')`. `covers(pin, target)` returns true when the target
is the bare owner (`'part:x'`) and the pin is any field of that part (`'part:x.labelColor'`). So one colour, LED or
label choice on a part makes it protected as a whole:
- a repair can never move it,
- mirror-partner never matches it,
- deck-group never carries it,
- strip-set never updates it.

The brief's order is "pins in flow order". `rankOf` is consulted only when both parts are movable, which means
neither is pinned. Pins therefore never compete by chapter. A later-chapter pin (Finish) beats an earlier-chapter edit
(the jog size), which is the opposite of "the earlier decisions they make are more important".

**Repro** (`/tmp/review7/p6.test.ts`, Simple mode, ctl-essentials):
1. `setModuleParam(deck2Jog, 'labelColor', '#ff0000')`.
2. `setModuleParam(deck1Jog, 'size', '7in')`.

Result: **refused**, "Not done: jog wheel (deck 1) runs into the tempo fader (deck 1)". Without step 1 the same edit
gives "Deck 2's jog wheel matched deck 1, and 2 more".

**Fix:**
- `movable` should test only `part:<id>.place`. A resize repair should also test the size field it would change.
- In `protects`, a field pin must not cover the bare owner. Keep the owner-covers-fields direction only.
- When a repair has to move a part whose only pins are of a later chapter than the current edit, let it move
  (`rankOf(pin) > rankOf(edit target)`), keeping the pinned field itself.
- Add a P1 variant that includes colour and text params (P1 filters them out today, `properties.test.ts:89`).

## R7-2 (blocker): "Put it back in line" is refused for every part-level override

**Where:** `core/store.ts:2107` (`putBackInLine` passes `ids: [...o.ids]`), `core/links/pins.ts:244`
(`if (edit.ids?.includes(id)) return true`).

**What is wrong:** The put-back edit names the override's own parts as the current edit, so `settleCtx.protects`
makes exactly those parts untouchable. FIX14 now treats the freed breach as new (`index.ts:127-130`), but
controls-clear, on-body and walls cannot move either part, so settle refuses. Only the band case works, because the
band is not a part.

**Repro** (`/tmp/review7/p10.test.ts`, Advanced mode):
1. `moveModule(loop, jog.x, jog.y)`, a forced drag that leaves controls-clear overrides.
2. `putBackInLine(0)`.

Result: returns **false**, "Not done: loop controls (deck 1) runs into the jog wheel (deck 1)". The override stays.

The test `pins.test.ts:271` passes only because it checks that the override list emptied. It never checks that the
breach was repaired.

**Fix:**
- Put back with `ids: []`, or have `protects` ignore `edit.ids` when `edit.field` starts with `override:`.
- Let the repair move the part of the override with the higher rank.
- Assert in the tests that the breach is gone after put-back, for controls-clear and on-body (not only for the band).

## R7-3 (blocker): a slider drag never gets the release settle. Simple mode can leave the body too low for its parts

**Where:**
- `ui/controls/Slider.tsx:65`: every drag value is `scrub.transient()`.
- `ui/controls/useScrub.ts`: "Nothing is committed at the end".
- `core/store.ts` `endGesture` (about line 2042): closes history but does not settle.
- `links.ts:310` (`height-needs`) and `links.ts:547` (`strip-set`) are not `cheap`.

**What is wrong:** LINKED-PARTS 4.3 says to run the cheap links while scrubbing and all of them on release. With the
real Slider there is no release commit, so for any slider drag:
- the non-cheap links never run: `height-needs`, `strip-set`, `deck-has-strip`, and `style-left` (release only);
- the controls-clear `pushApart` never runs (`links.ts`: `if (ctx.edit.scrub ...) return null`);
- the Simple-mode clamp in `commitNumber` never runs (it only runs on `!transient`).

**Repro** (`/tmp/review7/p3.test.ts`, Simple and Advanced):
1. `beginGesture()`.
2. `setChassis({ height: 40, 30, 20, 12, 10 }, true)`, one call per value, as the Exact height slider does.

Result: height is **10 mm** and `breachesOf` gives `height-needs`, with no override and no message. "Exact height" sits in
the Body chapter with no mode guard (`ui/guide/Body.tsx:403`).

P1 misses this because its `scrub()` helper always follows the gesture with an extra non-transient
`setChassis` / `setTilt` call (`properties.test.ts` cases 0 and 4), which the real Slider never makes.

**Fix:** In `endGesture`, settle the gesture's last edit as a release: the same path as `commitNumber`, from
`gesture.base` to the last value, with `scrub: false`, so it clamps or refuses in Simple mode and keeps overrides in
Advanced. The alternative is for Slider to send `onChange(last, false)` on pointerup. Either way, drop the extra commit
from P1's scrub helper.

## R7-4 (blocker): inspector part edits skip the make-room ladder and silently grow real units' bodies

**Where:** `core/store.ts` `setModuleParam` (about line 1750; non-number values go straight to `commit`),
`core/links/links.ts` on-body repair (`fitChassisRaw`) and controls-clear (`pushApart`), `core/links/pins.ts`
(`bodyPinned` and `settleCtx` ignore `inspiredBy`).

**What is wrong:** LINKED-PARTS 4.1 says "setParamMakingRoom and previewParamChange keep their API, and the inspector
now gets the same behaviour". LINKED-PARTS 4.2 says "A real unit (inspiredBy) pins its body and layout". Neither
holds.

**Repro** (`/tmp/review7/p5.test.ts`, `/tmp/review7/p8.test.ts`, Simple mode):

| case | inspector (`setModuleParam`) | guide tile (`setParamMakingRoom`) |
|---|---|---|
| DDJ-FLX4 style, jog size 12in | body 482×273 → **1242×660**, 25 parts moved, toast only "Deck 2's jog wheel matched deck 1, and 4 more" (no growth, no price) | body to 822×440, "Body grew 340 mm wider ... +$650 est." |
| CDJ-3000 style, jog size 12in | body 329×453 → 440×540, 20 parts moved | refused |
| pinned body (ctl-essentials), jog 10in | refused, "jog wheel runs into the tempo fader". No retidy, no "8 inch fits this body" (the brief's "body first, then a 10 inch jog") | retidy, smaller version, then the grow tile |

**Fix:**
- Route the inspector's size-changing params through `paramMakingRoom` with `grow: false`. On a pinned body, offer
  "Body grows N mm" as a toast action (that tap is the yes).
- Treat `inspiredBy` as `body.size` plus layout pins in `settleCtx.protects`.
- When the body grew, `report.said` should say so first, with the price ("Body grew 760 mm wider · +$… est., and
  deck 2's jog matched").

## R7-5 (should-fix): hovering a choice tile writes pins. No gesture and no history entry, so they cannot be undone

**Where:** `ui/guide/Choices.tsx:135` and `:145` (hover preview: `setModuleParam(id, key, value, true)` and back), and
`core/store.ts` `settleEdit` (`withPins(..., editTargets(e))` runs on transient commits).

**Repro** (`/tmp/review7/p7.test.ts`): preview `ring = 'halo'` on both jogs, then restore the old values, exactly as
`startPreview` / `endPreview` do. Result: `build.pins = ["part:<jog>.ring"]`, `past.length = 0`.

The person never chose anything, yet with R7-1 that part is now frozen. This is not the known "no-op gesture" case:
there is no gesture at all, so a fix in `endGesture` will not catch it.

**Fix:** Write pins only on non-transient commits (and on the release of a gesture, R7-3). Never write them from a
transient frame.

## R7-6 (should-fix): actions ignore commit's 'refused'. A phantom part gets selected, and toasts announce things that did not happen

**Where:** `core/store.ts` `addModule` (about line 1637), `addBundle`, `duplicateModule`, `setParamMakingRoom`
(about 1772), `setDeckSymmetry` (about 1827), `applyFix` (about 1943, through `layoutAction`).

**What is wrong:** `fn` runs inside `commit` and sets `newId` / `res` before settle refuses. The action then reports
success.

**Repro** (`/tmp/review7/p2.test.ts`, Simple mode):
1. `setChassis({ height: 22 })`, which pins `body.height`.
2. `addModule('jog', { params: { motorized: true } })`.

Result: the call returns `m_...`, but **no such module exists**. `selectedModuleId` is that phantom id, and
`lastLayout.message` is overwritten with '' (commit's "Not done: the body is too low for the motor" is lost).

Knock-on effects:
- `ui/guide/actions.ts:25/47/64` counts the phantom as added ("Added …").
- `setParamMakingRoom` returns `how: 'tidied' | 'grown'` from `paramMakingRoom` even when settle refused. `applySize`
  then shows "The parts around it moved to make room" with an **Undo that would take back the previous edit**.
- `setDeckSymmetry` sets "now mirrors" after a refused commit.

**Fix:** Have commit's result flow back to the action. On 'refused', return null / `how: 'refused'`, keep commit's
`lastLayout`, and skip selection and messages.

## R7-7 (should-fix): mirror-partner copies all of deck 1's options onto deck 2, not just the one that changed

**Where:** `core/links/links.ts:497`:
`const params = JSON.stringify(m.params) === JSON.stringify(p.params) ? p.params : { ...m.params };`

**Repro** (`/tmp/review7/p7.test.ts`):
1. Load a build where deck 2's jog has `labelColor: '#ff0000'` (deck 1 has none).
2. `setModuleParam(deck1Jog, 'size', '7in')`.

Result: deck 2's `labelColor` becomes **undefined**. Deck colours and per-deck text (a "2" on deck 2) are wiped by any
deck 1 edit.

**Fix:** Copy only the keys in `ctx.edit.field`, and skip keys pinned on the partner (`part:<p>.<key>`).

## R7-8 (should-fix): holding the band between stops takes two Undos

**Where:** `ui/guide/Body.tsx:162-171` (`done` → `forceBand` after the scrub frames), and `core/store.ts` `commit`'s
`reuse`, which applies only when `build === gesture.base`.

**Repro** (`/tmp/review7/p8.test.ts`, Advanced mode, player with a step band at 0.3268):
1. `beginGesture`, then transient `setRaisedRear` frames, which snap to 0.4957.
2. `forcing(() => setChassis({ rearRiseDepth: 0.37 }))`.

Result: **2** new history entries. One Undo gives 0.4957, not the 0.3268 the person started from. The typed number
in the band's NumberField behaves the same after any drag. This breaks LINKED-PARTS P6 ("one Undo restores before").

**Fix:** Commit the forced value into the open gesture's entry: reuse it whenever `gesture` is open and its base is
on top of `past`, or commit from `gesture.base`.

## R7-9 (should-fix): typed numbers are not forced in Advanced mode

**Where:** `ui/controls/Slider.tsx:59` (`onCommit={(v) => onChange(v, false)}`). `forcing()` is called only by
`ui/links.ts` `forceBand`.

**What is wrong:** The brief (PINS14 3) and LINKED-PARTS 4.5 list "a typed number" as forced. In Advanced mode a typed
width, depth, height or part number is clamped or refused like a keyboard step, instead of being kept as an override.

**Fix:** In `NumberField.onCommit`, wrap the call in `useBuilder.getState().forcing(...)` when mode is advanced. Test it
through the Slider.

## R7-10 (should-fix): a build code can switch off a required link, also in Simple mode

**Where:**
- `core/sanitize.ts:433` keeps `{ link, ids: [] }`.
- `core/sanitize.ts:395`: `LINK_ID` accepts any id, not just ids from `LINKS`.
- `core/links/pins.ts:181-183` and `index.ts:86`: an empty-ids override covers the whole link.
- `pruneOverrides` never ends an empty-ids override on a part edit.

**Repro** (`/tmp/review7/p1.test.ts`, third case, Simple mode):
1. `loadBuild` with `overrides: [{ link: 'controls-clear', ids: [] }]`.
2. Drag deck 1's loop onto its jog.

Result: **accepted**, with the overlap left (`controls-clear` breaches on both decks). The public build code is a sharing
path. Simple mode also hides all override UI, so the person cannot see why, or Put it back.

**Fix:**
- Allow empty ids only for body-level links (`height-needs`, `tilt-limit`, `band-*`).
- Require at least one live id for part links, and drop link ids that are not in `LINKS`.
- Decide whether Simple mode honours overrides at all. Suggested: overrides on the parts a Simple edit touches end,
  which is already true for non-empty ids, but not for empty ids.

## R7-11 (should-fix, perf): the clamp search costs 0.5 to 0.7 s on release, and P8 does not measure what the store runs

**Where:** `core/store.ts:1546` (`commitNumber`: one refused commit, 10 binary-search probes, a reason probe and the
final commit, each a full `settleEdit`). The P8 test is `core/links/properties.test.ts` (P8).

**Measured** on the Rane Performer style (80 parts), from `/tmp/review7/p4.test.ts` and `/tmp/review7/p9.test.ts`:

| action | time | budget |
|---|---|---|
| inspector jog `diameter` past the room | **677 ms** Simple, **560 ms** Advanced | 40 ms |
| width −200 mm | 71 ms | 40 ms |
| corner 60 | 69 ms | 40 ms |
| store-level drag frame (`moveModule(..., true)`) | **median 8.5 ms, max 30 ms** (Simple) | 8 ms |

P8 calls `settle(b, made)` with the same `b` every iteration. `breachesOf(b)` is cached after the first call, so
P8's figures leave out the `had` scan and `settleEdit`'s pins and overrides work that every real frame pays.

**Fix:**
- Probe with the cheap links only, and run a full settle on the final value alone.
- Cap the search at about 6 steps, or search the option list for select params.
- Make P8 time the store actions (`moveModule` transient, `setChassis` release, `setModuleParam` refused).

## R7-12 (nice): clamp toast wording

**Where:** `store.ts` `commitNumber`, the line building `` `Stopped at ${…}` ``.

The probe gave "Stopped at 235: button grid runs into the button grid". It has no unit, and a share prints as
"Stopped at 0.33". Two parts with the same name read as one ("button grid runs into the button grid").

**Fix:** Format with the field's label and unit ("Jog wheel width stopped at 235 mm: …"), and add deck or channel to
same-named parts in `nameOf`.

## R7-13 (nice): `REFUSE_EXEMPT` and the second `bad` are dead code

**Where:** `store.ts:1425` and `:1488`.

`settle` already refuses every non-load kind (it returns `before`). When it does not refuse, `report.left` holds only
forced or overridden breaches, which the `overridden()` filter removes, so `bad` is always empty there. The comment
says fixes and arranges are exempt, but `settle` refuses them too, so they are not.

**Fix:** Pass an exemption into `settle`, or delete the branch and the comment.

## R7-14 (nice): round 14 UI tests check source text, not behaviour

**Where:** `ui/round14.test.ts`.

Examples: `expect(toast).toMatch(/keepable\(entry, s\.mode\) && canKeep\(\)/)` and
`expect(inspector).toMatch(/advanced && overridesOn\(build, id\)\.length > 0/)`. A rename breaks these tests, while a
behaviour change passes them.

The same file also lacks:
- a test that Simple mode renders no "Keep it my way", amber outline or "set your way" row;
- a test that one Undo after "Keep it my way" restores `before`.

## R7-15 (nice): the 3D socket rows re-implement core instead of calling it

**Where:** `three/textures.ts:1270` (`packedRows`) and `:1289` (`socketsNaturalWidth` keeps the old half-split width).

`core/system.ts` `socketRows(build, face)` already returns the slots. The copy differs from core in three ways:
- unknown connectors fall back to h = 20;
- it returns null where core says rows = 2 with nothing short enough to stack;
- the strip is sized by the half split, so wider packed rows are squeezed (sockets drawn smaller than their
  cut-outs).

**Fix:** Draw from `socketRows(...).slots`. This is separate from the known spots.ts issue.

## R7-16 (nice): the store's `setParamMakingRoom` defaults to `grow: true`

**Where:** `store.ts` about line 1776 (`{ grow: opts?.grow ?? true }`). `RoomOpts` says "Default false".

Any future caller that leaves out `opts` (a fix, a command-bar action) grows a pinned body without the tap. Only
`applySize` passes it explicitly today.

**Fix:** Default to false.

## R7-17 (nice): "Jog wheels needs the body to grow …"

**Where:** `core/room.ts` `partLabel` and the message in `paramMakingRoom`.

The plural name takes a singular verb.

**Fix:** "need" when `ids.length > 1`.

## R7-18 (nice): renaming the build runs the full settle on every keystroke

**Where:** `store.ts` `setName`, `moveEngravingToSurface` and `removeEngraving` pass no `Edit`.

They settle as `'other'`, which runs every link. That is about 5 ms per keystroke on the Rane Performer style
(`/tmp/review7/p9.test.ts`).

**Fix:** Pass `{ kind: 'look' }` / `{ kind: 'engraving', ids }`.

## R7-19 (nice): tile previews do not predict settle's refusals

**Where:** `core/room.ts` `previewParamChange` runs `paramMakingRoom` only.

A tile can read "fits" or show a price, then the tap is refused by settle. Examples: a pinned height plus a motor
jog ("the body is too low for the motor under the platter"), or a pinned band that no stop can carry.

**Fix:** Run `settle` (cheap and required links) inside the preview. Mark such a tile with the reason, as "No room on
this body" tiles are marked.

---

### What I checked and found sound

- The owner's rules hold in the UI. The amber outline is unlit and not emissive. The flash is the calm highlight
  colour, not an LED glow. "Keep it my way", the outline, "N set your way" and the Review and inspector lists are all
  gated on Advanced mode.
- No images or third-party screenshots were added. DESIGN-REFS links only.
- Sanitize keeps pins and overrides at the end of `sanitizeBuildReport`, with no early return.
- `withLivePins` drops the pins of parts that are gone.
- `removeModule` ends the overrides that include the removed part.
- The FIX14 `freed` change in `settle` now ends stale drag overrides, and a forced height override ends on a later
  height edit. Both were confirmed by re-running the probes.
- Settle's follow rounds are bounded (4 rounds, 8 fixes each), so it cannot loop. Settle twice = once is covered by
  P4; I did not probe it separately.
