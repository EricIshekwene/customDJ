# Shapes and places: what the packet, the checker and the Blender builder understand

Examples: `packets/pioneer-dj-plx-500/tools/packet.py` (a turntable: every word below is used there) and
`packets/pioneer-dj-ddj-sb3/tools/packet.py` (a controller).

## Shapes: `profile=dict(kind=..., c='drw', src='FRONT_D', tol=.2, base='what height 0 is', ...)`

All in mm and in the piece's own axes: x right, y toward the player, z up from the piece's own base. A piece without a profile is
made from its size and kind (box, cylinder, knob, fader cap, pad, socket). `rz`, `inset`, `xy`, `pts`, `wide` + `narrow` and `path` can stand
directly in the profile and then use the piece's own `w`, `d`, `h` or `dia`; `box`, `cyl` and `ball` only go inside `solids`.

| word | what it makes | fields |
| --- | --- | --- |
| `rz` | turned on a lathe | `[[radius, height], ...]` from bottom to top; an outline that ends where it began is a ring with a hole |
| `inset` | rounded box with stepped, bevelled or leaning sides | `[[inset, height], ...]` with `w`, `d`, `r` (corner radius) |
| `box` | rounded box | `[w, d, h]`, `r`, `bevel` (top edge) |
| `cyl` | cylinder | `[dia, h]`, `bevel` |
| `ball` | ball | `dia` |
| `xy` | outline seen from above, pulled up | `[[x, y], ...]`, `h`, `holes=[[[x, y], ...], ...]` |
| `pts` | outline seen from the front `[x, height]`, pulled along the depth | `d` (half to each side) |
| `wide` + `narrow` | cap seen from the front and from the side: the body both outlines share | two outlines |
| `side` | a case (kind `chassis`) seen from its end `[y, height]`, y toward the player, pulled along the width; with `pts` as well: the body both outlines share. In any other piece and inside `solids`: y counted from the middle of the piece | outline, inside `solids` also `w` |
| `path` | round tube | `[[x, y, z], ...]`, `dia` |
| `dots` | rows of raised round dots | list of `dict(r, count, dia, top_dia, z, lean_deg, rise, first_deg)` |
| `solids` | several of these as one piece | list, see below; goes together with `dots` |

Every entry of `solids` may also have: `at=[x, y, z]`, `turn` (degrees, clockwise seen from above), `axis=[x, y, z]` (where its height
points), `cut=True` (taken away from everything that stands before it in the list), `within=dict(box=...)` (only the body it shares with that other shape is kept),
`round=.75` (every sharp edge rounded), and its own look: `colour`, `metal=True`, `glow=1.0`, `alpha=.4`. Examples:

```
solids=[dict(pts=FRAME, d=9.85, round=.75), dict(pts=WINDOW, d=30, cut=True), dict(cyl=[12, 27.8], at=[-17, 0, 11.7], axis=[1, 0, 0], metal=True)]
solids=[dict(inset=[[0, 0], [0, 1.5], [.4, 1.9]], w=21.8, d=6.3, r=.3), dict(box=[3.9, 1.4, .1], at=[7.2, 0, 1.9], colour='#ff1a4d', glow=1.0)]
```

**A panel with grooves, slots or small holes** (side walls, vents, speaker covers): put flat layers on each other, each an outline with holes. It
needs no cutting, so hundreds of holes are no problem:

```
solids=[dict(xy=FIELD, holes=ROUND_HOLES, h=1.0), dict(xy=FIELD, holes=GROOVES, h=.9, at=[0, 0, 1.0]), dict(xy=EDGE, holes=[FIELD], h=2.4)]
```

## Places

- `P.put(part, id, at, group, name, ...)`: controls and sockets, seen by the studio.
- `P.place(part, id, x, y, z, parent=..., rot=..., face=..., axis=..., shown=...)`: everything else; z = the lowest point above the desk.
  `rot` = degrees clockwise seen from above. `face='rear'` for a piece that points out of a wall: x, y, z is then the middle of its base, and
  its own x runs to the right and its own y down as you look at that wall. `axis=(dx, dy, dz)` for a piece that points anywhere else, such as a
  tonearm weight. `mirror=True` for the same piece as a mirror image (the other end cheek). `shown=False` for a loose piece in the box (record
  adapter, spare weight, cable).
- A panel that fills a whole wall is a case piece: `P.place(..., face='left')`. As a control (`P.put`) the studio refuses it.
- `P.control_of([ids of placed pieces], id, (x, y), group, name, type, ...)`: one studio control made of several placed pieces (platter,
  tonearm).
- `opening_dia`, or `opening_w` and `opening_d`, in a part's `dims` cuts the top plate where that part stands, also for `P.place`.
- A case with an outline (`pts` as seen from the front, `side` as seen from the end): either its heights count from the desk and the piece is placed at
  z 0, or they count from its own lowest point and it is placed at that height. Not both, or it stands too high and covers the keys.
- `bottom_opening_w` and `bottom_opening_d` in the `dims` of the case open it from below. The bottom plate is then a piece of its own.
- A top made of several plates: one `kind='plate'` each, with `w`, `d`, `h`, placed side by side. Every plate gets its openings and its print by itself.
- After every build read the lines `MISSING` (a piece without a shape) and `HIDDEN` (a control that another piece covers).

## Tops that slope

Most effect units, synths and all-in-one systems lean toward the player. Say it once, before `P.body` and before the drawings are used:

```
P.slope([(0, 71.2), (214, 44.6)], 'SIDE')                      # one slope: [y, z] at the rear and at the front edge
P.slope([(0, 57), (96, 41.5), (140, 36), (157, 31)], 'SIDE')   # a bend or a curve: more points, 3 to 8 short straight runs
P.body(W, D, 71.2, FOOT, ...)                                  # H = the height of the first point
```

- y is in plan (seen from straight above, 0 = rear edge), z above the desk. It is the line of the face the controls stand on. Read it from a straight
  side picture or an end drawing; prove it with two solved pictures (`camera.py meet` on printed letters at the rear, middle and front).
- Controls (`P.put`) then stand on that line and lean with it by themselves; x, y = their foot in plan, h counts square to the surface. For a case piece
  that stands on the top (a display frame, a hinge, a screw in the panel) use `P.place(..., on_top=True)`: z then counts from the surface.
- A picture or drawing that looks **square onto the panel** instead of straight down shows y stretched: read it with
  `P.drawing(path, src, along=True)` and its places are turned into plan. Which one is it? Compare its depth with the published depth.
- The case: `profile=dict(side=[[0, 4], [0, 71.2], [214, 44.6], [214, 4]], c='drw', src='SIDE', ...)`; add `pts` when the front view is no plain box.
  `pocket_w`, `pocket_d`, `pocket_depth` follow the slope; `pocket_y0` = rear edge of the pocket when it is not in the middle.
- An end cheek or any other piece with an outline seen from the end: `solids=[dict(pts=[[y, z], ...], d=thickness, turn=90)]`, y counted from its
  middle toward the player.
- `camera.py flat` and `solve` find out by themselves whether the straight picture looks straight down or square onto the panel and print it; say it with
  `--seen above` or `--seen panel` when the box is not clean. In `points` and `marks` a place on the top face is `[x, y]`, one h mm above it
  `[x, y, "+h"]`. `pic.py wall --face top` lays the bent face flat in plan; `--draft 5` is for a wall that leans inward by 5 degrees.
- One line for the whole width. A raised deck or a sunk field is a piece of its own on that line; a screen or bay that leans more than the rest is a face of its own:

## Faces that lean by themselves

A raised screen, a display housing, a module bay. Give the face a name once, after `P.body`, then say `on=` with everything that lies on it:

```
P.plane('screen', (70, 20, 80), 17.4, (160, 73.4), 'SIDE', 'the raised screen housing')
        # its rear left corner (x, y, z above the desk); degrees down toward the player; its width and its length measured down the face
P.put('key', 'back', SHAPE, 'Screen', 'BACK', on='screen')               # x and y in plan, as every drawing or picture from straight above shows them
P.put('key', 'menu', None, 'Screen', 'MENU', on='screen', uv=(10, 45))   # or measured on the face itself: u from its left edge, v down the face
P.place('glass', 'glass', 150, 50, -0.4, on='screen')                    # z then counts square to the face
P.text('BACK', SHAPE, on='screen');  P.print('printed_line', None, 'CLOSEUP', on='screen', uv=[2, 67, 158, 67.5], color='#ff8800')
```

- The kit works out the height, the lean and the other one of the two places; `assembly.json` gets the face as `faces.screen`, and the Blender check prints on it.
- The housing itself is a piece: `solids=[dict(side=[[-35, 0], [35, 0], [35, 8], [-35, 30]], w=160)]` (seen from its end, y from its middle toward the player).
  Its openings for glass and keys are `cut` solids or its own `dims`; only the flat top cover is cut by itself.
- For the marks of a camera: `P.spot('screen', x, y)` gives [x, y, z] of a point of the face; prove the lean with two solved pictures (`camera.py meet`).

## Printing

`P.print(kind, [x0, y0, x1, y1], source, ...)` with `color` and, where it is not on the top face, `level=` mm above the top face
(a print on a knob or a dial) or `face=` (front, rear, left, right).

| kind | fields |
| --- | --- |
| `printed_text` | `text`, `size_mm` = height of a capital. Write each line of a label as its own text; the kit joins the lines for the studio when together they are the `label` of a control |
| `printed_line` | one straight bar: `points` of its two ends and `line_mm`, or the bar as `rect` alone |
| `printed_path` | one bent stroke: `points`, `line_mm` (the kit gives a bent `printed_line` this name, because the studio fills the whole `rect` of a `printed_line`) |
| `printed_lines` | several separate strokes: `points=[[x0, y0, x1, y1], ...]`, `line_mm` |
| `printed_frame` | `line_mm`, `corner_r`, `title` |
| `printed_dots` | `points`, `dot_mm` |
| `printed_arc` | `centre`, `r_outer`, `arcs=[dict(a0, a1, w0, w1)]` |
| `printed_arc_text` | `centre`, `r_mm`, `from_deg`, `to_deg`, `size_mm`; letters stand on that circle. `reads='from outside'` turns their tops to the middle; `reads='upright at 270'` is for the figures of a dial that are upright once they are turned to that place (`r_mm` is then the middle of the figure) |
| `printed_ticks` | the scale round a knob: `centre`, `r0`, `r1`, `marks=[[degrees, line width], ...]` |
| `printed_icon` | `icon` = what it shows; with `outline=[[x, y], ...]` or `outlines=[[...], ...]` its true shape (filled, or drawn with `line_mm`) |

Degrees on a circle always count from the rear edge, clockwise seen from above.
