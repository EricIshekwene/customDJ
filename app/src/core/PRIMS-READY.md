# New primitives for the 3D stage (data only, all sizes in mm)

Written by CORE-GEAR for THREE. Types are in `core/types.ts`. Coordinates are the same as every other primitive:
`x`, `y` = centre on the faceplate (after resolve: `fx`, `fy`), `rot`/`frot` in degrees clockwise seen from above.
Unknown kinds must be skipped quietly by any switch (use a `default`).

## 1. `jog` with record platter fields (turntable platter)

The `platter` module emits a normal `JogPrim` with `record: true`. Old fields keep their meaning:
`diameter` (platter outer diameter: 332 for 12 inch, 280 for 10 inch, 200 for 7 inch), `height` (platter top above
the faceplate, 14 to 22), `top: 'vinyl'`, `side: 'smooth'`, `ring: 'none'`, `center: 'none'`, `motorized: true` for
direct drive and belt (it turns by itself either way), `color` (platter metal colour, omitted = silver aluminium).

New optional fields (all undefined on a controller jog, so nothing changes for old builds):

| field | type | meaning | sensible drawing |
|---|---|---|---|
| `record` | boolean | this is a turntable platter, not a controller jog | heavy cast aluminium disc, slightly tapered side wall, no touch plate |
| `strobeDots` | number | rows of strobe dots cast in the rim. 0/undefined = plain rim. Real decks have 4 rows | small raised dots (1.2 mm, about 180 per row) around the side wall, rows stacked 2.5 mm apart |
| `platterMat` | `'slipmat' \| 'rubber' \| 'cork' \| 'none'` | what lies on the platter | slipmat: 2 mm felt disc, diameter = platter - 4 mm; rubber: 4 mm black ribbed mat; cork: 3 mm tan; none: bare metal with concentric lathe rings |
| `slipmatColor` | css hex | mat colour. Omitted = `#141416` | flat matte felt |
| `spindle` | number | spindle diameter, 7.2 on every deck. 0/undefined = none | polished steel pin, 7.2 mm wide, 10 mm above the mat, rounded tip |
| `recordOn` | boolean | a record lies on the mat | black disc: 302 mm on a 12 inch platter (otherwise platter diameter - 30), 1.5 mm thick, fine grooves, label 100 mm wide |
| `labelColor` | css hex | record label colour when `recordOn`. Omitted = build accent | |
| `drive` | `'direct' \| 'belt'` | motor type | same drawing; belt drive: thinner rim (platter height about 12) |

A 45 adaptor, target light and strobe lamp are separate primitives (a round `button` with role `tt-adaptor`, a
`button` role `tt-target-light`, a `button` role `tt-strobe`), so nothing extra to draw.
While a deck plays the platter turns at 33.3 or 45 rpm (play engine drives it like a motorized jog).

## 2. `tonearm` (TonearmPrim)

`x`, `y` = the PIVOT, the centre of the round bearing base. The arm is drawn PARKED on its rest.

Arm frame (before `rot`): "forward" F = from the pivot to the headshell, "outer" O = the side away from the platter.
The `tonearm` module always emits `rot: 180`, and for that value, in faceplate axes (+x right, +y toward the DJ):
**F = +y (the headshell points at the DJ), counterweight toward -y (the back), O = +x (right), platter side = -x (left).**
For `rot: 0` everything is turned half a circle (F = -y, O = -x); 90 and 270 follow the same clockwise rule as every
other primitive. In three.js terms at `rot: 180`: tube along +Z from the pivot, counterweight along -Z.

| field | type | meaning | sensible sizes |
|---|---|---|---|
| `shape` | `'s' \| 'straight' \| 'j'` | tube shape | s: two gentle bends, the tube swings up to 18 mm toward the platter side and back; straight: no bends, headshell in line; j: straight tube, one 22 degree bend toward the platter side 45 mm before the headshell |
| `length` | number | pivot to stylus along F | 200 (short straight), 230 (9 inch, standard), 250 (long). The headshell reaches 14 mm past the stylus |
| `baseDiameter` | number | round base plate | 60 with height ring, 44 without. Base plate 4 high, pivot tower 30 wide and 40 high on it |
| `counterweight` | boolean | round weight behind the pivot | cylinder 30 across, 28 long, centred 45 mm behind the pivot (toward -F), on a stub that ends 62 mm behind the pivot |
| `antiSkate` | boolean | small dial on the base plate | knob 14 across, 6 high, centred 19 mm toward O and 10 mm behind the pivot (inside the base circle) |
| `heightRing` | boolean | knurled ring around the base | ring = `baseDiameter` across, 12 high, knurled side |
| `cueLever` | boolean | lift lever on the base plate | lever 18 long, 5 wide, centred 20 mm toward O and 12 mm toward F from the pivot, pointing along F |
| `cartridge` | `'headshell' \| 'integrated' \| 'none'` | pickup | headshell: 18 x 50 plate with a finger lift and a 17 x 22 x 16 cartridge body under it; integrated: one-piece 14 x 34 plug-in body; none: empty headshell plate |
| `swing` | number (deg) | 0 = parked on the rest. Positive turns the arm about the pivot toward the platter side (at `rot: 180` the headshell moves toward -x) | parked 0; first groove about 16, last groove about 30 |
| `color` | css hex | tube colour. Omitted = silver `#c9cbd0` | tube 9 mm across, 34 mm above the faceplate |

Also draw the arm rest (a post 10 across, 30 high, with a clip) under the tube at 62 % of `length` from the pivot: it
is part of this primitive. `primExtent` is the `baseDiameter` square (the base only). The module footprint reserves
the room of the whole parked arm: `baseDiameter / 2` toward O, 26 mm (14 for straight) toward the platter side,
68 mm behind the pivot and `length + 14` in front. Do not draw outside that box when `swing` is 0.

## 3. `xypad` (XYPadPrim)

A flat touch surface for effects. `x`, `y` = centre, `w` x `h` outer size.

| field | type | meaning | sensible sizes |
|---|---|---|---|
| `w`, `h` | number | outer size | small 60 x 60, medium 90 x 70, large 110 x 90, wide 130 x 70 |
| `surface` | `'none' \| 'grid' \| 'screen'` | none: plain matte touch plate; grid: LED dots glowing through; screen: a colour touch screen (draw like `screen` with `content: 'fx'`) | plate sits 1 mm proud, 3 mm bevel frame |
| `ledCols`, `ledRows` | number | LED dots when `surface` is `grid` | 8 x 8 typical, up to 16 x 16; dot 2 mm, evenly spread with a 6 mm margin |
| `color` | css hex | glow colour, omitted = build accent | |
| `crosshair` | boolean | printed centre lines | 0.4 mm lines in the legend colour |

## 4. Nothing else is new

The bank modules (`knob-bank`, `encoder-bank`, `fader-bank`, `button-grid`) only emit existing primitives
(`knob`, `encoder`, `fader`, `button`, `pad`), up to 128 of them in one module. Two existing unions gained values:
none. Roles new this round (for labels and colours only): `tt-start`, `tt-33`, `tt-45`, `tt-78`, `tt-reverse`,
`tt-target-light`, `tt-strobe`, `tt-adaptor`, `tt-pitch`, `tt-reset`, `tt-tonearm`, `tt-platter`, `bank-<n>`, `xy`.
