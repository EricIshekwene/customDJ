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

## Places

- `P.put(part, id, at, group, name, ...)`: controls and sockets, seen by the studio.
- `P.place(part, id, x, y, z, parent=..., rot=..., face=..., axis=..., shown=...)`: everything else; z = the lowest point above the desk.
  `rot` = degrees clockwise seen from above. `face='rear'` for a piece that points out of a wall. `axis=(dx, dy, dz)` for a piece that points
  anywhere else, such as a tonearm weight. `shown=False` for a loose piece in the box (record adapter, spare weight, cable).
- `P.control_of([ids of placed pieces], id, (x, y), group, name, type, ...)`: one studio control made of several placed pieces (platter,
  tonearm).
- `opening_dia`, or `opening_w` and `opening_d`, in a part's `dims` cuts the top plate where that part stands, also for `P.place`.

## Printing

`P.print(kind, [x0, y0, x1, y1], source, ...)` with `color` and, where it is not on the top face, `level=` mm above the top face
(a print on a knob or a dial) or `face=` (front, rear, left, right).

| kind | fields |
| --- | --- |
| `printed_text` | `text`, `size_mm` = height of a capital |
| `printed_line` | `points`, `line_mm` |
| `printed_frame` | `line_mm`, `corner_r`, `title` |
| `printed_dots` | `points`, `dot_mm` |
| `printed_arc` | `centre`, `r_outer`, `arcs=[dict(a0, a1, w0, w1)]` |
| `printed_arc_text` | `centre`, `r_mm`, `from_deg`, `to_deg`, `size_mm`; letters stand on that circle. `reads='from outside'` turns their tops to the middle; `reads='upright at 270'` is for the figures of a dial that are upright once they are turned to that place (`r_mm` is then the middle of the figure) |
| `printed_icon` | `icon` |

Degrees on a circle always count from the rear edge, clockwise seen from above.
