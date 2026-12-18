# BODY.md: the round 7 body contract (CORE-BODY)

Everything is millimetres. All fields are optional; a build without them looks exactly as before. `sanitizeBuild`
keeps and validates every field below, and a build that already obeys the limits comes back deep-equal with no notes.

Read the fields through the helpers, never raw: old builds have none of them and pasted codes can hold anything.

```ts
import { bodyShape, sectionsOf, sectionAt, dropAt, wallSize, faceOf, faceAllowed,
         MAX_SECTIONS, DROP_LIMITS, WALL_MARGIN, END_CAPS, FEET, FULL_MESSAGE } from 'core/defaults';
import { onFace } from 'core/resolve';
import { deriveConnectors, socketsFit, batteryPack, SOCKET_SIZE } from 'core/system';
```

## 1. Fields

### `chassis.sections?: ChassisSection[]` (type exported from core/types)

| field | unit | default | limits (sanitize) | meaning |
|---|---|---|---|---|
| `id` | text | made up when missing | unique, at most 40 characters | stable key (React key, `ResolvedModule.sectionId`) |
| `x`, `y` | mm from the faceplate's top-left (+x right, +y toward the DJ) | required | clipped to the faceplate | top-left of the panel |
| `w`, `h` | mm | required | clipped to the faceplate; a panel under 4 mm after clipping is dropped | size of the panel |
| `drop` | mm | 0 (flush, seam only) | -20 to 20 | positive = recessed below the main plate, negative = raised above it |
| `color` | css hex `#rgb` / `#rrggbb` | the faceplate colour (`chassis.faceColor`) | anything else is removed | panel colour |
| `finish` | `ChassisFinish` | the faceplate finish (`chassis.faceFinish`) | anything else is removed | panel finish |

- At most 12 sections (`MAX_SECTIONS`); precision 0.01 mm; missing or `[]` = one plain plate.
- A visible seam runs along every section border (also at `drop: 0`).
- Sections may overlap; the LATER one in the list wins (`sectionAt` returns it) and is drawn on top.
- The faceplate outside every section is the main plate at height 0.
- A part whose CENTRE lies in a section sits at that section's height.
- Sections never affect rules. Round 12: each section is priced as a separate cut plate (`COST.chassis.section`, line `chassis:panels`).
- Sections move WITH THEIR PARTS (round 9, R5-3; `withScaledSections` in core/arrange does it, and the store runs it
  on every change). A section's parts are the top parts whose centre lies in it before the change. Then:
  - a drag or a nudge (one part moved, same body) leaves every section where it is (the part may change section);
  - when all parts moved by one offset (size sliders keep the layout centred, a body grown at the left or back edge
    shifts the board), every section shifts by that offset;
  - after a relayout, a section whose parts all moved alike shifts with them; any other is rebuilt around its parts
    (their bounds plus the margins it had), and overlaps are settled so every part stays in its own section;
  - only sections at the body's edges stretch: one that touched an edge still reaches it and the new far edge;
  - never scaled: a recessed fader panel keeps its size. Invariant (tested in core/round9.test.ts on the Performer,
    FLX6 and Prime 4 styles): no part's `sectionAt` changes after a resize, an add, a bundle or auto-arrange.
  The layout report says so when sections changed with a new body size (`report.sectionsScaled`, message ends
  "Panels resized to match.").
- Auto-arrange on a body whose sections are side-by-side columns (deck | mixer | deck, full depth) arranges each
  column's parts on its own (a section inside a column, such as the fader panel, as its own block) and sets the
  columns side by side again (`arrangeInSections`); otherwise it arranges as before and the sections follow. It never
  creates, deletes or re-orders sections.
- Adds never re-lay a real unit (`inspiredBy`) or a layout placed by hand (`build.handArranged`, set by drags and
  moves, cleared by auto-arrange): free spot near its own deck or section, else the body grows at one edge, else
  "No room here: make the body bigger or drag it where you want it" (R5-1).

### `chassis.endCaps?: 'none' | 'rails' | 'handles'` (default `'none'`)
Black rails or grab handles on the left and right ends. Separate from `sideCheeks` (both may be set; cheeks are the
outer slab, end caps sit over the top and front edge of each end). They do not change `width`: draw them within the
outline of the body ends, proud of the faceplate by a few mm, in near black whatever the body colour.

### `chassis.feet?: 'round' | 'wedge' | 'tall'` (default `'round'`)
Shape of the four feet. Height stays `chassis.feetHeight` (mm, default 4, 0 to 30); `'tall'` is a style (a slim leg),
it does not add height by itself.

### `PlacedModule.face?: 'top' | 'front' | 'rear'` (default `'top'`, type `ModuleFace`)
- `'top'`: as always, `x` / `y` = top-left of the footprint on the faceplate.
- `'front'` and `'rear'`: `x` = mm from the body's LEFT edge as the DJ sees it (also on the rear wall: x never flips,
  so a rear part at x = 20 is behind the left deck), `y` = mm DOWN from the top edge of that wall, `rot` is 0.
  The footprint on the wall is the part's layout `w` (along the wall) by `d` (down the wall).
- Only parts whose `ModuleDef.faces` includes the face may go there (missing `faces` = top only): `faceAllowed(def, face)`.
- Each face is its own surface: parts on different faces never collide, and the arranger, add, drop, fit and the
  free-spot search only ever compare parts of one face.
- A wall part is kept inside `wallSize(chassis, face)` (clamped by sanitize, by `moveModule` and after every body
  size change). Positions on a wall keep half-millimetre precision.

### `system.power` gains `'battery'`
A built-in rechargeable pack, charged over USB. `deriveConnectors` adds no mains or DC inlet for it; when the unit has
no USB socket at all it adds one `usb-c` labelled `CHARGE`. The Connect step's data shape (`SystemSpec`,
`PanelConnector`) is unchanged.

### `system.midiPorts` are now real connectors (REVIEW-4 R4-10)
`Connector` gains `'midi-din'`. `deriveConnectors` returns one rear `midi-din` per port, labelled `MIDI IN`,
`MIDI OUT`, `MIDI THRU`, then `MIDI 4` and up.

## 2. Example: three sections, a recessed fader panel, end rails, front-lip controls

A controller 816 x 402 mm, shell 40 mm tall. Deck | mixer | deck, the mixer's lower fader area 3 mm recessed.

```jsonc
"chassis": {
  "width": 816, "depth": 402, "height": 40, "corner": 4, "color": "#0e0e10", "faceColor": "#141416",
  "endCaps": "rails", "feet": "round", "feetHeight": 8,
  "sections": [
    { "id": "deck-l",  "x": 0,   "y": 0,   "w": 290, "h": 402 },
    { "id": "mixer",   "x": 290, "y": 0,   "w": 236, "h": 402 },
    { "id": "deck-r",  "x": 526, "y": 0,   "w": 290, "h": 402 },
    { "id": "faders",  "x": 290, "y": 250, "w": 236, "h": 152, "drop": 3, "finish": "matte", "color": "#101012" }
  ]
},
"modules": [
  { "id": "xf",  "type": "crossfader", "x": 368, "y": 350, "rot": 0, "params": {} },
  { "id": "mic", "type": "mic-section",   "face": "front", "x": 40,  "y": 6, "rot": 0, "params": {} },
  { "id": "hp",  "type": "phones-section", "face": "front", "x": 640, "y": 6, "rot": 0, "params": {} }
]
```

- `faders` comes after `mixer`, so it wins where they overlap: `dropAt(chassis, 408, 370)` is 3, `dropAt(chassis, 408, 100)` is 0.
- The crossfader's centre is inside `faders`: `resolveBuild` gives it `drop: 3`, `sectionId: 'faders'`, `face: 'top'`.
- The two front parts get `face: 'front'`, `drop: 0`; their `bounds` are in front-wall millimetres.
  (The type names above are placeholders: use the front-face variants listed in catalog/extra/READY.md.)

## 3. How a renderer reads it

```ts
const shape = bodyShape(build.chassis);          // every body field with its default filled in
shape.sections                                   // cleaned list ([] = plain plate), draw in list order, later on top
shape.endCaps, shape.feet, shape.feetHeight

for (const m of resolved.modules) {
  if (m.face === 'top') {
    // as today, then lower the whole part by m.drop mm (negative = lift it). Do not look the section up again.
    y3d = faceplateY - m.drop;
  } else {
    // wall part. m.bounds = { x: from the body's left edge, y: down from the wall's top edge, w, h } on that wall.
    // 3D (1 unit = 1 mm, X = x - width/2, Y up, Z = y - depth/2 on the faceplate):
    //   front wall: X = b.x + b.w/2 - width/2, Y = wallTopY - (b.y + b.h/2), Z = +depth/2, part faces +Z
    //   rear wall:  X = b.x + b.w/2 - width/2 (NOT mirrored), Y = rearWallTopY - (b.y + b.h/2), Z = -depth/2, part faces -Z
    // a primitive inside it: local (prim.x, prim.y) = (along the wall from the part's left as the DJ sees it, down the wall).
    // On the rear wall "left as the DJ sees it" means the part reads mirrored for someone standing behind the unit;
    // ResolvedPrimitive.fx / fy are already in wall millimetres (same frame as bounds).
  }
}
```

- `sectionAt(chassis, x, y)`: the section a faceplate point lies in, or `null`. `dropAt(chassis, x, y)`: its drop in mm (0 outside).
  Use these for engravings and for anything that is not a module (an engraving at (x, y) sits at `dropAt`).
- `wallSize(chassis, 'front' | 'rear')` returns `{ width, height, x0, y0, fullWidth, fullHeight }`: wall parts live in
  `x0 .. x0 + width` and `y0 .. y0 + height`. The usable band leaves 2 mm (`WALL_MARGIN`) at the top and the ends (the
  corner radius when larger), stops above a bottom tray that is set in (`trayInset > 0`: the lower `trayHeight` share),
  and keeps a finger's room over the table when the feet are under 4 mm. The rear wall includes `rearRise`.
- `onFace(resolved, 'top')`: the resolved modules of one face. `resolved.modules` holds the parts of ALL faces.
- Seams: draw a 0.6 to 1 mm dark groove along each section's border, clipped to the faceplate. A recessed panel has
  a wall of `drop` mm around it; a raised one a step up.

## 4. For the rules engineer (CORE-RULES)

- `resolved.modules` now includes wall parts, whose `bounds` are in wall millimetres. Every faceplate rule (overlap,
  off the body, crowding, reach) must compare parts of the same face only: `onFace(r, 'top')`, or
  `a.face === b.face` in pair loops. A wall part is "off the body" when it leaves `wallSize(chassis, face)`.
- `socketsFit(build)` (core/system) answers R4-15: `{ fits, minHeight, front: { needed, available, tallest }, rear: {...} }`.
  `needed` = the tallest socket on that wall (`SOCKET_SIZE[connector].h`), `available` = `wallSize(...).height`,
  `minHeight` = the `chassis.height` at which everything fits (offer `{ kind: 'setChassis', patch: { height: minHeight } }`).
  The rule itself is yours.
- `'battery'` power: treat it like `dc-adapter` for the USB power-budget rules (it does not draw from the laptop).
- `FULL_MESSAGE` ("A build can hold 80 parts. Remove one to add another."): add fixes are refused at `MAX_MODULES`.

## 5. For the pricing engineer (CORE-PARTS)

- Battery: `batteryPack(powerW)` (core/system) returns `{ cells, wh, weightKg, hours }` for the build's power draw
  (4 hours of play, 12 Wh and 48 g per cell, at least 2 cells). Please price these keys:
  - `COST.electronics.power.battery`: the charger and protection board (suggest 14), and
    `COST.electronics.batteryCell`: per cell (suggest 4.5), times `batteryPack(powerW).cells`.
    Line label: "Rechargeable battery".
  - `COST.weight.powerSupply.battery`: 0.05 (board and wiring) plus `batteryPack(powerW).weightKg`.
- MIDI: `COST.io['midi-din']` (suggest 1.2) and `CONNECTOR_LABEL['midi-din'] = ['MIDI socket', 'MIDI sockets']`.
  The engine already walks `deriveConnectors`, so nothing else is needed.
- `ModuleDef.faces` is read as `(def as { faces?: string[] }).faces` through `faceAllowed(def, face)`.

## 6. For the 3D engineer (THREE-SHAPE)

- `Body.ts` socket switch needs `case 'midi-din'` (5-pin DIN: 15 mm round shell, see `SOCKET_SIZE`).
- The drag overlap check in `Stage.tsx` (`rectsOverlap(rm.bounds, o.bounds)`) must add `o.face === rm.face`.

## 7. Store actions (core/store)

| action | what it does |
|---|---|
| `setSections(sections, transient?)` | replace the panels (cleaned exactly as sanitize does); one undo step |
| `setModuleFace(id, face)` | move a part to another face; refused (returns false, `lastLayout.message` says why) when its `ModuleDef.faces` does not allow it or the wall has no room. It lands in free space on that face |
| `addModule(type, { face })` | add straight onto a wall (same permission check) |
| `moveModule(id, x, y)` | keeps `face`; a wall part is clamped inside its wall |
| `autoArrange()` | top parts as before (per column with `arrangeInSections` when the sections are columns); front and rear parts are laid in a row along their wall when they overlap or hang off it, otherwise left where they are; sections follow their parts (see above) |
| `fitChassis()` | never ends narrower or lower than the wall parts need |

Pure versions for tools and tests: `setModuleFaceInBuild(build, id, face)`, `cleanSections(list, chassis)` (core/sanitize),
`wallSpot(build, face, w, h, near?)`, `settleWalls(build)`, `wallNeeds(build)` (core/arrange).

## 8. Other exports from this round (core)

| export | from | for |
|---|---|---|
| `isFull(build)`, `FULL_MESSAGE`, `bundleCount(build, parts, deck)` | core/store | disable Add cards at 80 parts; every add path refuses with `lastLayout.message = FULL_MESSAGE`; a bundle that would cross the limit adds nothing |
| `dragReport(before, after)` | core/store | set as `lastLayout` (`drag: true`, `moved: 'XY touch pad'`, `message: 'Moved XY touch pad to 120 mm from the left, 84 mm from the back'`) when a drag gesture ends |
| `partName(name, capital?)` | core/place | a part name inside a sentence that keeps abbreviations: "XY touch pad", "FX unit", "Play and cue". Use it where `plainName` lower-cases |
| `shortName(name, max = 80)` | core/defaults | the one name limit: cut at a word boundary with an ellipsis. `setName` and sanitize both use it |
| `POWER_LABEL` | core/system | plain name of each `system.power` value, `battery` included |
| `describeBuild(r).portable`, `.power` | core/describe | true and "Rechargeable battery" for a battery unit |
| `moveTarget(build, part, x, y)` | core/store | where a moved part ends up (grid on the faceplate, clamped to the wall on a wall): use it for drag previews of wall parts |
| `scaleSections`, `withScaledSections`, `topOnly`, `joinFaces`, `faced` | core/arrange | building blocks for tools that lay out a faceplate and must keep wall parts and panels in step |

Behaviour notes:
- A fix that adds a part never leaves the body narrower or shallower than it was (no more "Body trimmed" after "Add a tempo fader").
- A full-deck bundle added to a layout the user arranged by hand goes beside it as one block (`tidied` is false and
  nothing else moves, apart from the uniform shift when the body grows to the left or the back). A layout that is
  still exactly what auto-arrange gives is handled as before.

---

# Round 8 additions (CORE)

## 9. Engraving surfaces

`Engraving.surface?: 'top' | 'front' | 'rear' | 'left' | 'right' | { part: moduleId }` (type `EngravingSurface`).
Missing = `'top'`: old engravings are untouched. Always read it with `surfaceOf(e)`.
`Engraving.x`, `.y` = the CENTRE of the text in millimetres in the surface's own frame. Every frame has its origin at
the surface's top-left corner **as seen facing that surface from outside**, +x to the viewer's right, +y down
(on the top: toward the DJ). Text reads left to right along +x, so it is never mirrored on any surface.

```ts
import { surfacesOf, surfaceSize, surfaceInfo, surfaceFrame, surfaceOf, surfaceId, surfaceFromId, sameSurface,
         clampToSurface, engravingSizeLimits, partSurface, engravingsOn, onTopSurface,
         BODY_SURFACES, SURFACE_LABEL, MIN_ENGRAVE_SURFACE, ENGRAVABLE_TYPES } from 'core/defaults';

surfacesOf(build)             // SurfaceInfo[]: the five body surfaces (always), then one per part with a large face
surfaceSize(build, surface)   // { w, h, round? } | null (null = that part is gone, too small or not engravable)
surfaceFrame(build, surface)  // { origin, u, v, n } in the body's 3D frame: point = origin + u * x + v * y
```

`SurfaceInfo = { id, surface, label, kind: 'top' | 'wall' | 'side' | 'part', w, h, round?, part?, x0?, y0?, lift? }`.
`id` is a string key (`'top'`, `'front'`, `'rear'`, `'left'`, `'right'`, `'part:<moduleId>'`): `surfaceId(surface)` and
`surfaceFromId(id)` convert.

| surface | label | w x h (mm) | origin (seen from outside) | +x runs | +y runs | in faceplate / body terms |
|---|---|---|---|---|---|---|
| `'top'` | Top panel | `width` x `depth` | rear-left corner of the faceplate, seen from above | to the DJ's right | toward the DJ | faceplate mm, as always. The text sits at the section height there: `dropAt(chassis, x, y)` |
| `'front'` | Front wall | `width` x `height` (`wallSize(c, 'front').fullWidth / .fullHeight`) | top-left of the front wall, standing in front (where the DJ stands) | to the DJ's right | down the wall | body X = x - width/2, at Z = +depth/2 |
| `'rear'` | Back wall | `width` x (`height` + `rearRise` when raised) | top-left of the back wall, standing BEHIND the unit | to that viewer's right = toward the DJ's LEFT | down the wall | body X = width/2 - x, at Z = -depth/2. NOTE: mirrored against wall PARTS, whose x never flips: part x = width - engraving x |
| `'left'` | Left side | `depth` x `height` | top-rear corner of the left side, standing at the DJ's left | toward the front (the DJ) | down | faceplate y = x, at body X = -width/2 |
| `'right'` | Right side | `depth` x `height` | top-front corner of the right side, standing at the DJ's right | toward the rear | down | faceplate y = depth - x, at body X = +width/2 |
| `{ part: id }` | part name + deck or channel | a disc: `w` = `h` = diameter, `round: true`; a plate: the part's footprint after rotation | top-left of the face seen from above; `x0`, `y0` = that corner on the faceplate | to the DJ's right | toward the DJ | faceplate point = (`x0` + x, `y0` + y), raised by `lift` mm (the jog's height), lowered by the section drop under the part |

- Side walls are the full depth by the shell height (cheeks, when set, are that same face: draw on the cheek).
  Rails and handles (`endCaps`) are not surfaces of their own.
- The frame of a part surface does NOT turn with the part: it is always aligned with the faceplate, so rotating a
  part leaves its engraving upright and moving a part carries the engraving along (its x, y are relative).
- Which parts have a surface (`partSurface(build, placedModule)`): parts on the top face only, whose catalog entry
  says `engravable: true`, or whose type is in `ENGRAVABLE_TYPES` (`jog`, `platter`) unless the catalog says
  `engravable: false`. A part with a jog primitive gives a disc (the platter top); any other marked part gives its
  footprint (a deck or mixer plate, a screen surround). Nothing under 30 x 12 mm (`MIN_ENGRAVE_SURFACE`): keys, pads,
  knobs and fader caps never qualify.
- Text size: `engravingSizeLimits(surfaceSize(...))` = `[min, max]` cap height; 3 to 40 mm on big surfaces, never
  more than 60 % of the surface's short side (a 40 mm tall front wall takes 3 to 24 mm text).
- Keeping a point on a surface: `clampToSurface(size, x, y)` (inside the rectangle; inside the circle on a disc).
- `surfaceFrame` is before tilt and feet: Y = 0 at the underside of the shell, the faceplate at Y = `height`. Apply
  the same tilt transform you apply to the body.

Engine behaviour:
- `sanitizeBuild` keeps `surface`, drops unknown values to `'top'`, clamps the centre onto its surface and the text
  size into that surface's limits. An engraving whose part no longer exists (or is no longer engravable) goes to
  `'top'` at the place the part face was (centre of the faceplate when the part is unknown), with the note
  "1 engraving was on a part that is gone and was moved to the top panel".
- Deleting a part (`removeModule`, a remove fix) never asks: its engravings move to `'top'` at the same spot and
  `lastLayout.message` says "Moved 1 engraving from Jog wheel to the top panel."
- Rules: `fit.engraving-off-plate` and `fit.engraving-hidden` look at `'top'` engravings only. Engravings on other
  surfaces cannot leave their surface (the store and sanitize clamp them).
- Price: unchanged, one line per engraving whatever the surface (no new pricing key).

Store (core/store):

| action | what it does |
|---|---|
| `addEngraving({ surface, x, y, ...rest })` | new engraving on that surface (default `'top'`, free space as before); returns the id. On another surface: at (x, y) clamped onto it, or its centre; the text size starts inside that surface's limits |
| `updateEngraving(id, patch, transient?)` | as before; x, y and size are clamped to the engraving's surface (the faceplate keeps its old freedom: the rules flag text off the plate) |
| `moveEngravingToSurface(id, surface, at?)` | move to another surface: centred there (or at `at`), size clamped; returns false with a `lastLayout.message` when that surface does not exist ("Too small to engrave") |
| `engravingFootprint(e, build?)` | the rectangle the text covers, in ITS surface's frame |

Pure versions: `placeOnSurface(build, engraving, surface, at?)`, `engravingsToTop(build, moduleId)` (core/store).

## 10. Tilt and rear legs (round 8)

`chassis.tilt` (degrees, 0 to 15, `TILT_LIMITS`) is the slope of the WHOLE unit: it turns about the front bottom edge.
The front edge stays on the desk (front feet at `feetHeight`), the rear edge is lifted by
`tiltRise(chassis)` = depth x tan(tilt) mm. Nothing else moves: parts, walls and engravings tilt with the body.

```ts
import { tiltRise, tiltForRise, overallHeight, maxTilt, rearSupport, MAX_OVERALL_HEIGHT, TILT_LIMITS, REAR_LEGS } from 'core/defaults';
import { describeSize } from 'core/describe';

tiltRise(chassis)            // mm the rear edge is lifted (0 when flat). Also bodyShape(chassis).tiltRise
overallHeight(chassis, tallest?)  // { front, rear, overall, rise }: feet + shell (+ raised rear + tilt rise at the rear)
maxTilt(chassis)             // largest tilt before the rear edge passes MAX_OVERALL_HEIGHT (330 mm)
rearSupport(chassis)         // { kind: 'none' | 'legs' | 'wedge', height, needed, held }
describeSize(build)          // { footprint, front, rear: "Rear sits 38 mm higher", support: "on rear legs", text, ... }
shellHeightFrom(published, { tallest, feet, rearRise, tiltRise })  // a tilted real unit is measured at its rear edge
```

**`chassis.rearLegs?: 'auto' | 'legs' | 'wedge' | 'none'`** (missing = `'auto'`). Decision: the feet style (`feet`)
stays what it is, the four feet; the rear support is its own field, and it fits itself:

| `rearSupport(c).kind` | when | draw |
|---|---|---|
| `'none'` | flat (`tilt` 0), or the person chose `'none'` | nothing (when tilted with `'none'` the rule `body.tilt-support` warns, with fixes "Add rear legs", "Use a wedge", "Make it flat") |
| `'legs'` | tilted with `'auto'` or `'legs'` | two fold-out legs under the rear edge, in place of the two rear feet, about 12 % of the width in from each end. Each is `rearSupport(c).height` tall (tilt rise + feet height), vertical to the desk, with the same tip as the feet |
| `'wedge'` | tilted with `'wedge'` | one full-width wedge under the body: zero at the front feet, `height` at the rear edge |

Limits: sanitize, `setChassis` and `setTilt` clamp tilt to `maxTilt(chassis)` (note / `lastLayout.message`:
"Tilt limited to 9° so the rear edge stays under 330 mm"). Loaded builds keep at most 15°.

## 11. Body like a product (round 8)

Every field a beginner edits, its range, and the store action (all one undo step; `transient` = slider scrub
between `beginGesture()` and `endGesture()`):

| what | field(s) | range, default | action |
|---|---|---|---|
| How slim | `height`, `trayHeight`, `bevel` together | 0 (chunky, 120 mm) to 1 (as slim as the parts allow) | `setSlimness(v, transient?)`; read `slimnessOf(build)`, `slimRange(build)`, `bodyNeeds(build)` (core/body) |
| Height | `height` | 10 to 220 mm | `setChassis({ height })` |
| Edge bevel | `bevel` (NEW) | 0 to 12 mm, default 0: chamfer along the top edges of the shell | `setBevel(mm, transient?)` |
| Corner radius | `corner` | 0 to 60 mm | `setCorner(mm, transient?)` |
| Feet | `feet`, `feetHeight` | round / wedge / tall; 0 to 30 mm, default 4 | `setFeet({ style?, height? }, transient?)` |
| Tilt | `tilt` | 0 to 15° | `setTilt(deg, transient?)`, or `setRearLift(mm, transient?)` ("rear leg height") |
| Rear legs | `rearLegs` (NEW) | auto / legs / wedge / none | `setRearLegs(kind)` |
| Raised rear | `rearRise`, `rearRiseDepth`, `rearRiseShape` | 0 to 80 mm; 0 to 0.6 of the depth (0.3 when first raised); wedge / step | `setRaisedRear({ rise?, depth?, shape? }, transient?)` |
| End caps | `endCaps` | none / rails / handles | `setEndCaps(kind)` |
| Side cheeks | `sideCheeks`, `cheekColor` | none / wood / aluminum / color | `setChassis` |
| Panels | `sections` | presets below, or by hand | `setSectionPreset(preset)`, `setSections(list)` |

`setSlimness(build, v)` (core/body, pure): height runs from 120 mm (v = 0) down to `bodyNeeds(build).minHeight`
(v = 1): the tallest socket must fit its wall, wall parts must fit, and the deepest control needs room under the
faceplate (a motorized platter 38 mm, a jog 22, faders 20, a screen 16, anything else 12). Tray share 0.5 to 0.3,
bevel 8 to 2 mm. `bodyNeeds(build).reason` says what holds it ("the sockets on the back").

Panel presets (core/body): `sectionPreset(build, 'none' | 'three-panel' | 'mixer-recess' | 'decks-raised')` returns
the build with `chassis.sections` generated from where the parts are (`sectionsForPreset` gives just the list,
`sectionPresetOf(build)` says which one is on, or `'custom'`, `SECTION_PRESETS` has labels and hints).
Three panels = `deck-l`, `mixer`, `deck-r`: the mixer panel spans the parts that belong to no deck and each seam
runs halfway to the nearest deck part (thirds when there is no such split). `mixer-recess` adds `faders`
(drop 3) from 6 mm above the faders to the front edge; `decks-raised` gives both deck panels drop -2.

For pricing (PARTS): nothing here needs a key to keep working. If rear legs and bevel should cost something:
`COST.chassis.rearLegs` (suggest 6 for legs, 4 for a wedge, read `rearSupport(chassis).kind`) and
`COST.chassis.bevel` (suggest 3 when `bodyShape(chassis).bevel > 0`).

## 12. Search and the right-click menu (round 8, for UX-TOOLS)

```ts
import { buildSearchIndex, searchBuild, attachGear, withGear, runSearchAction, SETTINGS, ACTIONS } from 'core/search';
const index = useMemo(() => buildSearchIndex(build), [build]);       // about 1 ms
const hits = searchBuild(index, query, 12);                          // well under 5 ms on an 80-part build
// hit: { kind: 'part' | 'setting' | 'action' | 'catalog' | 'gear', id, title, subtitle, chapter?, moduleId?, param?, run?, score }
// jump:  goTo({ chapter: hit.chapter, moduleId: hit.moduleId, param: hit.param })   (chapter 'engraving': moduleId is the engraving id)
// run:   const r = runSearchAction(hit.run)  ->  { done: true, moduleId?, engravingId?, message? }
//                                             |  { done: false, request: 'darkMode' | 'play' | 'savePicture' | 'startOver' }
//                                             |  { done: false, request: 'loadGear', gearId }
attachGear(index).then(setIndex)   // optional, lazy: real gear names (kind 'gear'), always listed last
```

`param` of a body setting is written with its owner (`chassis.tilt`, `chassis.slim`, `chassis.rearLegs`,
`look.accent`, `skin.pattern`, `system.power`, `engraving.surface`): the full list is `SETTINGS`. Controls should
carry `data-param` with the last word. A part setting's `param` is the ParamDef key and `moduleId` the part.

```ts
import { menuFor, runMenu, FULL_REASON, TOO_SMALL_REASON } from 'core/menu';
menuFor(build, { kind: 'part', id })                    // edit, duplicate, move-front | move-rear | move-top (only when faceAllowed), engrave, rotate, nudge, delete
menuFor(build, { kind: 'body', surface?, x?, y? })      // edit-body, add-part, auto-arrange, fit-body, engrave-here, reset-view
menuFor(build, { kind: 'engraving', id })               // edit, move, move-to (children: surface:<surfaceId>), delete
// item: { id, label, enabled, reason?, danger?, divider?, children? }
runMenu(item.id, target)
//  { done: true, goTo?, message?, moduleId?, engravingId? }      the store did it; jump with goTo, toast message
//  { done: false, request: 'addPart', x, y, face }               open the catalog sheet, then addModule(type, { x, y, face })
//  { done: false, request: 'moveEngraving', id }                 start placement, then moveEngravingToSurface(id, surface, { x, y })
//  { done: false, request: 'resetView' }                         (store.frame() was already called)
//  { done: false, refused: 'Too small to engrave' }              a disabled item, with its reason
```

## 13. Other round 8 changes in core

- `resolveBuild` routes `layout.providesFor` to `channelCaps[e.channel]` / `deckCaps[e.deck]`.
- `primExtent` of a pad is `w x h` when the pad has them.
- `addCost` (toasts, catalog cards) works from `addedPrice` (unrounded): a single knob never reads "+$0 est.".
- core/types: `ChecklistItem.state`, `.note`, `Issue.rows`, `Verdict.tone`, `.headline`, `.summary`, `.limits`,
  `.optional`, `VerdictTone`, `ChecklistState` are real fields now. `RichVerdict` is `Verdict` plus `strictness`;
  `RichChecklistItem` is an alias of `ChecklistItem`; `useVerdict()` returns the rich verdict, so
  `useVerdict() as RichVerdict` in ui/check.ts can lose its cast.
- A fix that adds a part or a socket is accepted when it removes a problem and every newly listed problem is about
  something missing (never about the layout): problems are compared by id, not counted.
- `fit.sockets` is `socketsFit(build)` and nothing else; new rule `body.tilt-support`.

## 14. Choices that make room, deck count, left and right (round 8, user test R7-1 to R7-3, R7-5)

```ts
import { previewParamChange, paramMakingRoom, deckSymmetry, withDeckSymmetry, isTidy, MIRROR_FIXED_TYPES } from 'core/room';
import { withDeckCount, decksIn, DEFAULT_DECK } from 'core/store';
import { statusLine } from 'core/rules';

// R7-1: one option on several parts (both jogs) as ONE undo step, making room for itself
useBuilder.getState().setParamMakingRoom(ids, 'size', '7in');   // -> RoomResult { build, how, message }
//   how: 'none' (fitted as it was) | 'tidied' (a tidy layout arranged again) | 'nudged' (neighbours pushed out,
//        body grown) | 'grown' (body only) | 'refused' (no room even in the largest body: nothing changes) | 'same'
//   lastLayout.message: "Body grew 52 mm wider, +$40 est." / "Moved 3 parts to make room" / "Tidied the layout to make room"
previewParamChange(build, ids, key, value)
//   -> { build, grows: '52 mm wider' | '', growText, issuesAfter, newIssues: string[], priceDelta, bodyDelta,
//        fits, note: '+$108 est., body grows 52 mm wider' | 'No room' | '', how }
//   about 5 to 15 ms a tile, remembered per build object and choice.

// R7-2: n decks, reversible (2 -> 4 -> 1 -> 2 gives back the same layout, body and price)
useBuilder.getState().setDeckCount(4);   // "Now 4 decks, with channel strips for deck 3 and 4. Body grew 300 mm wider · +$420 est."

// R7-3: left and right
deckSymmetry(build)                       // 'mirrored' | 'same' | 'custom' (from where the parts are) -> the tile's tick
useBuilder.getState().setDeckSymmetry('same')   // really moves deck 2 (4, 6); false + lastLayout.message when it cannot
```

Rules of the game:
- A guided choice never leaves a new layout problem (overlap, off the body, crowding, past the size limits). Order of
  tries: a layout that is exactly what auto-arrange gives (`isTidy`) is arranged again first, so a smaller choice gives
  its space back; then the value as it is; then the changed parts grow about their centre and every faceplate part
  they run into is pushed outward (pairs that already shared space are left alone), and the body grows; then the body
  grows alone; then a full arrange. Completeness changes (a part that loses its cue button) are the person's choice and
  are not blocked: `newIssues` names them for the tile.
- Deck count: removing keeps the lowest-numbered decks and, when every deck had its own strip, removes the strips of
  the removed decks; adding copies deck 1 (options included) and, when every deck has a strip, copies strip 1 to the
  new decks' channels (up to 8; otherwise `mix.channels-per-deck` says why). A tidy layout is arranged again; a layout
  arranged by hand keeps its shape (new decks as a block beside it, removed decks give their space back by a trim).
- Symmetry: pairs are decks 1-2, 3-4, 5-6 (odd on the left). Mirrored = the left deck's layout reflected about the
  right deck's centre line, with each moved part's own `mirrored` flag on (never for `MIRROR_FIXED_TYPES`: tempo, pads,
  deck screen, browse, main screen); same = a straight copy, flags off. Auto-arrange always mirrors; the store's
  `autoArrange` keeps a board that was "same" the same.
- Status words for the pill (R7-5, B10): see knowledge/05-validity-rules.md section 5 (`statusLine`): "Nothing here
  yet", "N to fix", "N worth a look", "With limits", "Complete", never "issue".

---

# Round 10 additions (CORE10)

## 15. Mixer nose and feet width

| field | unit | default | limits (sanitize) | meaning |
|---|---|---|---|---|
| `chassis.sections[].frontExtend` | mm | missing = 0 (flush) | 0 to 20 (`FRONT_EXTEND_LIMITS`), 0.01 mm; not a number = removed | how far that panel stands proud of the front wall (the mixer "nose" of a Performer or Rane Four). Drawn only on a panel that reaches the front edge (`y + h` = `depth`); it does not change `depth`, the walls, rules or price |
| `chassis.feetWidth` | mm | missing or 0 = automatic | 0 to 70 (`FEET_WIDTH_LIMITS`), 0.1 mm; not a number = removed | width of each of the four feet. Automatic = the round foot, or wide blocks on bodies 600 mm and wider on feet 12 mm and taller (THREE's `footWidthOf`). Height stays `feetHeight` |

- Both are kept by `sanitizeBuild` exactly when valid (no note, deep-equal after a reload); out of range they are
  clamped with a note ("Feet width limited to 70 mm", "1 faceplate panel was corrected ..."). A build without them
  comes back without them. Tested in core/round10.test.ts.
- Read them defensively in the renderer (old builds and pasted codes have none): `noseOf` / `noseAt` and
  `footWidthOf` in three/shared.ts already do.
- Example: `{ "id": "mixer", "x": 278.5, "y": 0, "w": 226.5, "h": 376, "frontExtend": 7 }`, `"feetWidth": 68`.

## 16. Auto arrange keeps a body that fits (round 10)

`autoArrange()` (store) first asks whether the layout already fits its body: `layoutFits(build, controlsCollide)`
(core/arrange: every faceplate part on the body, every wall part inside its wall, no two parts' CONTROLS colliding;
keys tucked beside a round platter are fine).

| the layout | what auto arrange does | message |
|---|---|---|
| fits, and the usual arrangement ends at the same body size | the usual arrangement (templates: nothing moves) | "Layout tidied, body size unchanged" or none |
| fits | `arrangeKeepingBody(build)`: each side-by-side panel arranged on its own at its own size, panels exactly where they were (`arrangeInSections(build, { keep: true })`), else the whole faceplate arranged at the body's size (`arrangeToTarget(build, size, { asIs: true })`; panels then follow their parts, and the result is taken only when no part lands on another panel). The parts keep their own spacing (never made compact or tight to fit) | "Layout tidied, body size unchanged" |
| fits, and neither of those lands inside the body (hand-laid real units: the real layout is denser than the arranger) | nothing moves, the body keeps its size | "Every part already fits the 783 × 376 mm body, so the layout was kept. Make the body bigger first to arrange it from scratch." |
| does not fit (parts overlap or hang off) | as before: arranged and the body grows | "Body grew to 810 × 596 mm. The parts did not fit the 783 × 376 mm body." |
| does not fit even the largest body | refused, unchanged | "These parts do not fit in the largest body. The layout was left as it is." |

`ArrangeOpts.asIs` (with `target`): never change the parts' spacing to reach the target.

## 17. One price for a size choice (round 10)

`estimateDelta(before, after)` (core/place) = the change of the shown estimate (`priceBuild(...).total`, rounded to
$10). `previewParamChange(...).priceDelta` and `.note`, the store's `setParamMakingRoom` message and the guide's toast
after the tap (ui/guide/sizing.ts `applySize`) all quote it, so the tile, the toast and the header move by one number.
`bodyDelta` stays the body's unrounded share. The jog assembly price (`COST.jog.assembly`) is now straight lines
between points instead of steps (`jogAssemblyCost`, core/pricing/engine), so a bigger wheel always costs more: the
named sizes 100, 127, 152, 178 and 206 mm keep their old price; 60 mm is cheaper than 100 mm; 216, 254 and 305 mm
rise 150, 158, 165 (216 and 254 were 165).

---

# Round 11 additions (CORE11)

## 18. Every guide choice makes room for itself

Every choice tile tap (selects and switches) goes through `applyChoice(ids, key, value)` (ui/guide/sizing.ts) =
the store's `setParamMakingRoom`: any option that changes a part's footprint (`choiceResizes(build, ids, key, value)`,
core/room) makes room like a size; an option that keeps every footprint is taken as it is. `previewParamChange(...)`
now carries `resizes` (show the cost / body line, never try it on the model before the tap). Every tile names the
problems it would add before the tap ("Adds a problem: Deck 1 has no cue button", from `newIssues`) and a refused
option reads "No room on this body" with `aria-disabled`. Engraving problems never refuse a choice (they are named).
core/round11.test.ts taps all 633 options of every chapter on every base starter, the Performer, FLX4 and CDJ-3000
styles: zero silent breaks.

## 19. Engravings keep clear of sockets and controls

```ts
import { clearSpotOn, surfaceObstacles, socketStrip, engravingCovers, engravingBox, CLEAR_GAP } from 'core/spots'; // clearSpotOn, surfaceObstacles also from core/store
clearSpotOn(build, surface, w, h, near?, { except?: engravingId, engravings?: boolean })  // centre {x, y} or null
```
Obstacles in the surface's own frame: top = parts; front / back wall = the socket strip where the 3D scene draws it
(rear centred, plus the lock slot; front at the right-hand end) and the wall parts (back wall mirrored); sides =
none; a part face = the controls over it and a jog's centre display or record label. `fit.engraving-hidden` covers
every surface ("\"KAI\" sits on the sockets", fix "Move it to a clear spot" or "Shrink it and move it to a clear
spot"). `addEngraving` and `moveEngravingToSurface` on a wall, side or part face land on the nearest clear spot to
the point asked for (`clearSpotFor`, core/store); the top keeps its own free-space search. A picture engraving
(`art`) is a square of its `size` until core knows its proportions.

## 20. Artwork prices

`COST.chassis.artworkSkin` { setup 7, perCm2 0.006 } (line `finish:artwork-skin`, "Your picture, UV printed on the
top panel"; no `skin.art`, no line) and `COST.chassis.engraving.picture` { engraved 4, inlay 5.5, printed 6 } per
picture (line `finish:engraving-art`, "Your picture, laser-cut" / "UV printed"; the name in `text` is never charged
by its letters). Sources in knowledge/07 §3.7; §3.5 now matches `COST.jog` and a test keeps it so.

# Round 11 additions (LIKE11, round 11 likeness)

## 21. Likeness details of real bodies

| field | default | sanitize | meaning (drawn by `three/Likeness.tsx`, `<BodyLikeness r={r} />` inside ChassisBody) |
|---|---|---|---|
| `chassis.frontRibs` | missing = plain | `true` kept, anything else removed | anthracite horizontal ribs across the front wall, on the deck panels (sections named `deck...`) or the whole wall, never on a nose or behind a plate |
| `chassis.frontPlates` | missing = none | as above | a framed plate behind each group of front-wall parts on a deck panel (mic, headphones) |
| `chassis.capFeet` | missing = no | as above | end-cap brackets at the four corners reach the desk as feet; the stage's own feet move inside them |
| `chassis.puckFeet` | missing / 0 = usual feet | 30 to 100 mm (`PUCK_FEET_LIMITS`), 0.1 mm, note when clamped | round puck feet of that diameter, centred r + 17 mm in from the ends and r + 14 mm from the front and back (the measured Four) |
| `chassis.ledStrip` | missing = none | css hex kept, anything else removed | a lit strip along the front edge of the top in that colour; glows in dark mode |

None of them affects rules, price or size. `bodyShape(ch)` fills them in (`false`, `0`, `''`). Used by the Performer
(`frontRibs`, `frontPlates`, `capFeet`) and the Four (`puckFeet: 70`, `frontPlates`, `ledStrip`). Tested in
three/round11.test.ts.

# Round 12 additions (CORE12)

## 22. Mini fader (pocket mixers)

Published for LIB12 (TX-6) and THREE12. A part param, not a body field:

| part | param | values | primitive |
|---|---|---|---|
| `channel-strip` (when `level: 'fader'`), `crossfader`, `single-fader`, `fader-bank` | `faderSize` | `'standard'` (default, 16 mm) or `'mini'` | `FaderPrim.mini: true` |

A mini fader has a 10 mm body and 5 mm of slot past each end of the travel (`MINI_FADER_BODY`, `MINI_FADER_END`;
read `faderBody(p)` and `faderEnd(p)` from `core/primitives` instead of `FADER_BODY` / `FADER_END`). Its extent is
10 x (travel + 10) mm. Pair it with a short length (`travel: '30'`, or `'custom'` with `travelMm` 20 to 30) and
`knobSize: 'pocket'`, `width: '28'` on the strip. A mini crossfader keeps 12 mm of hand room each side (24 for the
standard one). Example, a pocket strip: `{ type: 'channel-strip', params: { width: '28', knobSize: 'pocket',
faderSize: 'mini', travel: 'custom', travelMm: 25, meter: 'none' } }` is 28 mm wide. Price: same as its fader type.
THREE: draw the cap smaller (about 8 x 6 mm) and the slot `faderEnd(p)` long when `p.mini`.

## 23. Four decks, adds on real units, the part cap (round 12, R10-2, R10-3, R10-5)

- `MAX_MODULES` is 120 (was 80): the largest real units (Performer and Rane Four styles, 80 parts) take 40 more.
  `FULL_MESSAGE` follows it. Rule time on the Performer style at 120 parts: under 10 ms.
- `deckSetupOf(build): { decks, jogs, switched }` (core/store): how a build plays its decks. A deck with a
  `deck-select` part also runs a second deck (1/3 left, 2/4 right), so the Four-channel performance template is
  `{ decks: 4, jogs: 2, switched: true }`. **UI: count decks with this, not from the parts' deck numbers.**
- `setDeckCount(n, layout?: 'switch' | 'separate')` / `withDeckCount(b, n, layout)`: 4 decks defaults to `'switch'`
  (two jogs, a deck switch on each, channel strips 3 and 4 copied from strip 1; nothing grows deeper). `'separate'`
  gives every deck its own jog; the arranger now counts depth past 500 mm three times as costly as width past 800 mm,
  so four jogs sit side by side (essentials: 1128 x 396 mm) and the message says "Only N separate jogs fit side by
  side in the largest body" when they do not all fit. Back from 4 to 1 or 2 removes the switches and the strips of
  decks 3 and 4. Messages: "Now 4 decks on 2 jogs with a deck switch, with channel strips for deck 3 and 4 · +$310 est."
  The price in deck-change toasts is the move of the shown (rounded) estimate, `estimateDelta`.
- Adds to a real unit or a hand-laid board (`addKeeping`) and drops: when nothing is free near the part's deck or
  group, `smallerVersions(build, def, params, ctx)` (new core/fitpart.ts) offers the same part with one Size or
  Layout setting changed that keeps every control and job (hot cues in two rows, smaller keys; never fewer cues); the
  first that fits near its group is used and `addModuleToBuild` returns it as `smaller` (toast: "Added with
  arrangement set to Two rows so it fits"). Otherwise the body grows where it adds the least faceplate, the part
  next to its group (`dropLanding`: a pointer inside the body tries every edge; outside, the nearest edge as
  before). FLX4 style + hot cues: 482 x 273 -> 482 x 300 mm (was 732 wide). Drops keep "the outline is where it
  lands": no smaller version on a drop.
- A part added to a new deck says "Added as deck 3, a new deck"; Duplicate says "Copied to deck 3, a new deck"
  (`lastLayout.message`, also returned by the right-click menu).

## 24. Limits are named (round 12, R10-7)

`Issue.limit?: string` is set on every suggestion behind the verdict's `limits` (and the `limits` list gains the
titles of suggestions that leave a checklist row optional, e.g. "Channels 1, 2, 3 and 4 have no trim"), so a
"Playable, with limits" headline always comes with named limits. **UI: list items with `limit` under "Limits"
rather than "Suggestions".** `ChecklistItem.because?: string[]` = the ids of the suggestions behind an optional row.
The Xone:96 and Xone:92 styles' trim item is a data problem (LIB12): their per-channel knob columns are generic
`knob-bank`s, not `role: 'eq'` banks, and the strips have `trim: false, eq: 'none'`.

## 25. Body prices, sync, auto-arrange on a real unit (round 12, R10-7)

- Body choices are priced from the sheet-metal evidence in knowledge/07 §2.5 (lines `chassis:tall-body`,
  `chassis:panels`, `chassis:end-caps`, `chassis:rear-rise`; see knowledge/07 §3.7). A body at its base's usual
  height, with no panels, end caps or raised rear, costs what it did.
- Play: Sync widens the deck's tempo range to the next one that reaches the other deck (as club players do).
  `usePlay` gains `note` / `noteId`: "Sync widened deck 2's tempo range to ±10% to reach 114.1 BPM", or "Deck 2
  cannot reach ..." **UI: show `note` as a toast when `noteId` changes.**
- Auto arrange on a real unit: "This is laid out like the real unit and every part already fits the ... body, so the
  layout was kept. ..."

# Round 13 additions (LINK13)

## 26. Linked parts

Design: `session/LINKED-PARTS.md`. Round 13 built its steps 1 and 2; round 14 (links, pins and priority, UI and 3D)
starts from these. Everything below is exported from `core/links` (index) unless a file is named.

| export | file | what |
|---|---|---|
| `Edit`, `EditKind` | core/types.ts | `{ kind, ids?, field?, scrub?, forced? }`: what a store action changed; `scrub` = commit's `transient` |
| `SettleReport`, `Breach` | core/types.ts | `{ changed: string[], ids: string[], said: string, left: Breach[] }`; `Breach = { link, ids, says }` |
| `Link`, `Strength`, `Watch`, `SettleCtx`, `SettleStep` | core/links/types.ts | the link shape of LINKED-PARTS 4.1 |
| `settle(before, made, edit)`, `SETTLE_STEPS` | core/links/index.ts | the settle pass; `commit(fn, transient, edit?)` in core/store calls it |
| `bandStops`, `firstBandStop`, `snapBand`, `bandCuts`, `nearestBandStop`, `BandStop` | core/links/band.ts | the band's clean edges (needs resolve; import this file directly from rules) |
| `bandEdge`, `bandLiftAt`, `panelUnderBand`, `wholeOnBand`, `edgeCuts`, `BAND_MARGIN` (2 mm), `BAND_SHARE` ([0.1, 0.6]) | core/links/edge.ts | pure chassis maths; resolve and three read it |
| `ResolvedModule.onBand`, `.lift` | core/types.ts, set by `resolveModule` | see below |

**The settle pass (step 2, no behaviour change).** `commit` now runs `settle(before, made, edit)`. Round 13's
`SETTLE_STEPS` are exactly what commit ran in round 12, in that order: `panels-follow` (`withScaledSections`),
`engravings` (`keepEngravings`, now exported from core/store), `style-left` (`styleLeft`, skipped while `edit.scrub`).
A no-op edit returns the same object. `report.said` carries the "no longer in the style of" message, which commit puts
in `lastLayout` as before. Only `setRaisedRear` passes an `Edit` yet (`{ kind: 'band', field: 'rearRiseDepth' }`);
every other action settles as `{ kind: 'other' }` until round 14 threads its own. Note: core/links/index.ts imports
`keepEngravings` and `styleLeft` from core/store (call-time only; never use either at the top level of a module).

**The band (step 1).** `chassis.rearRiseDepth` is unchanged as data. The band carries whole parts:
- `bandStops(build)`: one stop per gap between rows of top parts (their depth ranges, merged where under 4 mm apart),
  at the middle of the gap, kept 2 mm clear of each row and inside 10 % to 60 % of the depth; plus a bare shelf behind
  the parts when that fits. Each stop: `{ edge (mm from the back), share (the rearRiseDepth to set, 4 decimals), label,
  hint, ids }`. Club-style player: 151 mm "The deck screen", 179.5 mm "Deck screen and hot cue buttons", 229 mm
  "Everything behind the jog wheel". No top parts: one stop at 0.3. Empty when every edge in range cuts a part.
- `setRaisedRear({ depth })` snaps: a clean edge is kept as asked; an edge that would cut a part goes to the next stop
  in the direction it moved (arrow keys step stop to stop), else the nearest. Switching a band on (rise > 0 from none)
  with no depth starts at the first stop (was 0.3); Ramp and Step pass the first stop too. `setChassis({ rearRiseDepth })`
  (fixes, raw patches) does not snap.
- `ResolvedModule.onBand`: the part lies wholly on the band (top face). `lift`: mm the part's base sits above the main
  plate: on the band `bandLiftAt(chassis, bounds.y)` (the rise on a step, the ramp height under the part's back edge on
  a wedge, where the part is also tipped); in front of it `-drop`, except in a panel the band reaches over
  (`panelUnderBand`, drawn flush): 0; rear wall: the rise; front wall: 0. three/Stage.tsx draws parts from `lift` (no
  centre test) and keeps recessed panels in front of the band recessed (their opening is cut in the front piece).
- Rule `fit.band-cuts` (warning, "worth a look"): the band's edge runs through a top part (loaded builds; from round 14
  forced ones). Fix "Move the band edge to 151 mm" = `setChassis({ rearRiseDepth: nearest stop })`. Library units that
  trip it today: CDJ-3000 style (hot cue buttons, a single button), CDJ-2000NXS2 style (hot cues, track navigation),
  SC6000 style (browse and load); the XDJ-1000MK2 style is clean.
- UI (ui/guide/Body.tsx): Simple mode shows the stops as "What sits on the band" tiles; Advanced keeps "How far forward"
  with a tick under the track at each stop.

**The links (round 14, LINKS14).** `settle(before, made, edit, ctx?)` now runs the named links of LINKED-PARTS 4.1
(`LINKS` in core/links/links.ts; each a `LinkSpec`: `Link` plus `cheap`, `on` and, for follow links, `follow`).
`ctx` is PINS14's `settleCtx` (core/links/pins.ts; the store passes it); without one `defaultCtx(before, edit)`
protects only the current edit. Order: rounds of (follow links on the change, then required repairs of every breach
new since `before`), at most 4, until nothing changes; then round 13's `SETTLE_STEPS` on the result (so panels follow
every part that moved). A new required breach nothing could repair refuses a non-forced edit: `build` is `before`
itself, `report.left` lists the breaches and `report.said` is "Not done: ...". A forced one is kept and listed in
`report.left` (the store makes it an override). `load` edits run the steps only. Breaches a build already had stay.

| link | strength | watches | what it keeps / its repair |
|---|---|---|---|
| `on-body` | required, cheap | size, parts, params | top parts inside the faceplate, round corners counted on the real controls (`partCornerClip`, core/links/corner.ts). Drag: clamped onto the body. Part edit: the body grows (`fitChassisRaw`) unless `body.size` is protected, else a free part moves in. Body edit (width, depth, corner): the whole layout (panels, top engravings too) shifts inside on release; a scrub only shifts up to 4 mm (re-centring drift) and a corner scrub never, else the frame is refused |
| `controls-clear` | required, cheap | parts, params, walls, height, band | no two parts' controls collide (walls: rectangles). Never during a scrub or for a dragged part (the drag stops short). Else `pushApart` around the higher-priority part (protected, else lower `rankOf`); a protected body: `arrangeKeepingBody`; a repair that would move a protected part is dropped. Walls: `settleWalls` |
| `walls` | required, cheap | walls, size, parts, height, params, band | wall parts inside their wall: `settleWalls` (not when it would widen a protected body) |
| `band-whole-parts` | required, cheap | band, parts, params, size | the band edge cuts no part (`bandCuts`): to the stop that carries what it carried, else (band edit or band not pinned) the nearest stop |
| `height-needs` | required | height, params, parts, walls, band | `height >= bodyNeeds().minHeight`: set to it (a pinned height set earlier is not changed: refused) |
| `tilt-limit` | required, cheap | height, size, band | `tilt <= maxTilt`: clamped (a pinned tilt: refused) |
| `mirror-partner` | follow, cheap | params, parts (param, move, rotate) | one part of deck 1 (2) changed when the decks were mirrored or the same (`symmetryOf`): its partner (same type, same index on the paired deck) takes the options and the mirrored (or copied) move of each edge |
| `deck-group` | follow, cheap | parts (move) | a jog that moved (the dragged one or its mirrored partner) takes its deck's top parts with it, one offset |
| `strip-set` | follow | params, parts (param) | channel strips that matched take the new option; the crossfader, centred under the strips before, is re-centred |
| `deck-has-strip` | follow | decks, parts (`add` with `field: 'duplicate'`) | Duplicate that makes a new deck gives it the first channel's strip when every deck had one |
| `band-hugs` | follow, cheap | parts, params, size | the band edge follows what it carries (a screen that grows or moves): the stop carrying all of it and the least else |

`WATCHED` maps each `EditKind` to the `Watch` values it touches (`other` = all; `look`, `load` = none); `runs(link,
edit)` is the filter (a scrub runs only `cheap` links). `breachesOf(build, links?)` (cached per build object) and
`breachKey` are what the property tests use. Report lines: "Deck 2's jog wheel matched deck 1, and 1 more", "Band now
ends 180 mm from the back, with its parts", "Body set to 34 mm tall, what the parts need".

Rule `fit.out-of-bounds` adds one row per part a round corner clips ("The round corner clips Pads (deck 1)", fix
"Make the corner smaller" = the largest whole radius that clears it); a note (info) on a real unit.

**Sockets in rows (round 14).** `socketsFit` takes `rows` and the needed width from `packSocketRows`: one row when the
sockets fit side by side, else two when the wall is tall enough to stack the short ones; `minWidth` is the narrowest
packing (`packSocketRows` with no width). `socketRows(build, face)` (core/system) returns the same split for drawing:
row 0 holds every socket too tall to stack (taller than the wall height less the tallest socket and SOCKET_GAP); the
short ones go widest first to the narrower row (row 1 when level). Inside a row the `deriveConnectors` order, left to
right, centred on the wall with SOCKET_GAP between; row 0 at the wall's top margin (`y0`), row 1 SOCKET_GAP under row
0's tallest socket. Each `SocketSlot` = `{ connector, w, h, row, x, y }` in the wall frame (mm).

**Property tests (core/links/properties.test.ts).** P1: 200 seeds x 30 random store edits (body sliders, band,
panels, tiles, inspector, add, remove, drag, rotate, decks, symmetry, auto-arrange, duplicate, engraving) in Simple
mode over the 11 starters and 12 library units: no new required breach. P4: settle twice = once. P5 (settle level):
width, depth, height, tilt, corner, band and a drag out and back end deep-equal; the store-level run is measured
only (`/tmp/links14/p5-store.txt` when that folder exists). P8: on the Rane Performer style (80 parts), median settle
of a scrub frame and a release, asserted under 8 ms and 40 ms.

Library units with a required breach at load (left alone, "worth a look"; real units, library data not changed):
height-needs, 27 (shell lower than `bodyNeeds` asks; slim real units): akai-midimix, akai-apc-mini-mk2,
novation-launchpad-pro-mk3, novation-launchpad-x, novation-launchpad-mini-mk3, teenage-engineering-tp-7,
teenage-engineering-tx-6, kmi-k-mix, monome-grid, ik-multimedia-irig-mix, soundswitch-control-one, korg-nanokontrol2,
stanton-scs-3m-damix, denon-dj-prime-go-plus, denon-dj-prime-go, denon-dj-mc6000mk2, reloop-beatpad-2, reloop-neon,
reloop-mixon-4, numark-mixtrack-platinum-fx, numark-mixtrack-pro-fx, numark-nv-ii, numark-dj2go2-touch, mwm-phase,
audio-innovate-innofader-pro-2, jesse-dean-jddx2rs, ortofon-concorde-mkii. on-body, 14 (a round corner over a part's
controls): alphatheta-ddj-flx2, novation-launchpad-mini-mk3, novation-dicer, stanton-scs-3d-dascratch, monster-go-dj,
akai-apc-mini-mk2, denon-dj-dn-mc6000, hercules-djcontrol-inpulse-200-mk3, hercules-djcontrol-mix-ultra, reloop-ready,
reloop-buddy, numark-ns4fx, numark-dj2go2, vestax-vci-400.

**REVIEW-7 fixes (CORE15, round 14).** Tests: core/links/review7.test.ts.
- *Pins use flow rank (R7-1).* A pin protects only what it names: `'part:x.labelColor'` never covers `'part:x'`, its
  size or its place (a whole-owner pin still covers its fields). A repair may move a part unless `part:<id>.place` is
  protected; a place pinned in a LATER chapter than the current edit's (its earliest target) gives way, keeping its
  other pins. `rankOf('part:x')` is the best rank of any pin on x, so a repair moves the part the person cared least
  about. A real unit (`inspiredBy`) counts as `body.size` pinned (`bodyPinned`) and each part's place pinned at its
  chapter's rank.
- *Put it back in line (R7-2).* The override's own parts are not protected during that settle: controls-clear makes room
  as if the part that gives way had just arrived, on-body brings a part back on, and a mirror-partner override
  re-matches the even deck's part to the odd deck's (`override:mirror-partner`).
- *Release settle (R7-3).* While a gesture is open each accepted transient frame records its release (the action
  again, not transient; numbers through their clamp). `endGesture` puts the build back to `gesture.base` and runs it,
  into the gesture's history entry: every link, the Simple-mode clamp or refusal, overrides when forced. Refused: the
  gesture is taken back and `lastLayout` says why.
- *Inspector part edits (R7-4).* `setModuleParam` with a value that changes the part's room (`choiceResizes`) makes
  room through `paramMakingRoom` with `grow: false` (with the mirrored partner when the decks match and its key is not
  pinned). A real unit's ladder never re-lays or nudges without the yes. When only a bigger body would do,
  `lastLayout` is refused with `offerGrow: { ids, key, value, label: 'Body grows N mm …', price?: '+$N est.' }`; the
  toast's action calls `setParamMakingRoom(ids, key, value, false, { grow: true })`. A body that grew is said first,
  with the price ("Body grew 52 mm wider, +$110 est., and deck 2's jog wheel matched deck 1"). `RoomResult.price`.
- *Pins only on a release (R7-5):* never written by a transient frame (tile hover previews write nothing).
- *Refused actions (R7-6):* `addModule` / `duplicateModule` return null, `addBundle` [], `setParamMakingRoom`
  `how: 'refused'`, `setDeckSymmetry` false, `applyFix` a refused report; commit's `lastLayout.message` is kept and
  nothing is selected.
- *Mirror-partner (R7-7)* copies only `edit.field`'s keys that changed, never a key pinned on the partner; the place
  follows only when the partner's place may move.
- *One Undo (R7-8):* a non-transient commit while a gesture is open goes into the gesture's entry.
- *Overrides from a build code (R7-10):* sanitize drops unknown link ids (`KNOWN_LINKS`) and part-link overrides with no
  ids (`wholeLinkOk`: only height-needs, tilt-limit, band-*). In Simple mode a no-ids override covers nothing; a later
  height (tilt) edit ends a no-ids height-needs (tilt-limit) override.
- *Clamp (R7-11, R7-12):* the search probes with the cheap links only (`settle(..., { cheap: true })`, release
  semantics), 6 steps; a full search runs only when a non-cheap link refuses its result. Toast: "Width stopped at 573
  mm: …", "Jog wheel exact width stopped at 235 mm: …". Same-named parts get their deck, channel or a number.
- *Other:* `REFUSE_EXEMPT` is gone (settle refuses every non-forced edit itself, R7-13); `setParamMakingRoom` defaults
  to `grow: false` (R7-16); "Jog wheels need" (R7-17); `setName` settles as `look`, engravings as `engraving` (R7-18);
  `previewParamChange` returns `refused?: string` when settle (required and cheap links) would refuse the tap (R7-19).
