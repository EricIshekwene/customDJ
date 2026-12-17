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
- Sections never affect rules or price.
- When the body's width or depth changes (size sliders, fit, auto-arrange, an add that grows the body) every section
  rectangle is scaled by the same factor, and the layout report says so (`report.sectionsScaled`, and the message
  ends "Panels resized to match."). Auto-arrange never creates, deletes or re-orders sections.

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
| `autoArrange()` | top parts as before; front and rear parts are laid in a row along their wall when they overlap or hang off it, otherwise left where they are; sections untouched (scaled only when the body size changes) |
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
