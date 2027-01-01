# Packets: measured devices that wait for their model

A packet holds everything needed to build one unit at 1:1 in Blender: each different physical piece with its sizes, the place
of each piece, and an online picture to check it against. `INDEX.md` lists them. They live in this folder, and not next to the
finished dossiers, because the editor's catalog and its tests read every folder directly under `device-dossiers/`. Move a
packet up when you build it.

## Build a unit from its packet

1. Read `<id>/MODEL-BRIEF.md`: what the unit looks like, which built unit to start from, the new shapes, the list of pieces.
2. Fetch the private pictures and manuals, then open `gallery.html`:
   `python3 -I device-dossiers/packets/tools/fetch_refs.py <id>`. They go to `$RAW_ROOT`, never into this repository.
3. Put the unit together from its piece list: `"$BP" device-dossiers/packets/tools/kit/assemble.py device-dossiers/packets/<id> <out>
   --camera auto --raw $RAW_ROOT/<id> --overlay <out>/overlay.jpg` (`$BP` is the factory's Python with `bpy`). In less than a minute you
   have a `.blend` with every piece at its place and its size, named by its id, with the holes cut and the printing on it, and a
   picture that lies over the maker's own. Use it as the starting scene, and run the overlay again while you model.
4. Move the packet: `git mv device-dossiers/packets/<id> device-dossiers/<id>`.
5. From `studio/`, make the first automatic build: `bash factory/build.sh <id>`. The Blender factory reads `dossier.json` as it
   is and writes a GLB. The generic factory does not know the special shapes of a unit yet, so a check may stop the script. The last
   column of `INDEX.md` says what to expect: most stops are the label check on a generic jog wheel ("thin overlay on Machined
   record"), after the GLB is written. A turntable stops at pieces that are drawn only for units named in `turntable_io.py` and
   `arms.py`. Those messages go away as you model the unit; they are not faults in the packet.
   `assemble.py` prints `UNSURE CUT <piece>` when Blender may have cut a piece wrongly: look at that piece in the `.blend`.
6. Model the pieces in `parts.json` one by one. Use `profile` for the side outline and `build` for the order of the steps, then
   follow `../../studio/AGENTS.md` for lettering, views and review.
7. Continue with "Adding another measured preset" in `../../studio/V3-PLAN.md`. `node device-dossiers/packets/tools/studio_check.mjs
   studio device-dossiers/<id>` prints the row for `studio/catalog/inventory.json`.

## What the first factory build leaves out

The generic factory reads every `dossier.json` here, but it does not know every word in it yet. `tools/kit/assemble.py` draws all of
these, so compare with its picture, and copy its drawing code when you add one of them to `ink.py`.

- Printing on the top: `printed_path` (a stroke that bends; `printed_line` is always one straight bar that fills its rectangle),
  `printed_lines`, `printed_dots`, `printed_ticks`, `printed_arc` with `arcs`, `printed_arc_text`, `printed_icon` with `outline` or
  `outlines`, `printed_pattern` and `recess_ring`. They all carry their points, radii and widths in mm.
- A round control without its own `scale` gets the factory's generic ring of ticks. The measured ring of the unit is in the prints,
  so switch the generic one off for the unit.
- Faces that lean by themselves (a raised screen, a sloped connector bay, a tilted fader panel). `assembly.json` lists them under
  `faces`: `origin_mm`, `u_axis`, `v_axis` and `normal` in unit coordinates, `tilt_deg` and `size_uv_mm`. A piece or a print on such a
  face has `on` with the name of the face and `uv`, its place in the plane of the face. Its `x`, `y`, `z` are the same place in unit
  coordinates. A top face that slopes as a whole is `engine.top_tilt` or `body.top_profile` in `dossier.json`.
- A round key with lettering lower than about 0.7 mm stops the last check with "thin overlay". The GLB is there already.
- `mill.py` stops when touching keys (a cursor cross, for example) cut an island out of the drill plate, because it wants one solid.
  `forge.py` builds the unit without that step. The true outlines of such keys are in `parts.json` under `look.outline_xy`.

## Files

| File | What it holds |
| --- | --- |
| `MODEL-BRIEF.md` | the short version for the modeller: summary, pieces, places, what is not known |
| `parts.json` | one entry for each different piece: size, detail dimensions, side outline, material, colour, finish, light, motion, build steps, online references |
| `assembly.json` | one entry for each placed piece: `part`, `x`, `y`, `z`, turn, parent, slot or opening, how the place is known |
| `dossier.json`, `components.json`, `layout-top.csv` | the format of all other dossiers (`../SCHEMA.md`), made from the same numbers |
| `images.json` | every online picture that was found: link, page, side, real photo or render |
| `references.json` | solved cameras of the maker's pictures, to lay a render over them |
| `sources.json` | each source key used in the other files: document, page, link |
| `REPORT.md` | checks against published sizes, camera errors, gaps |
| `tools/packet.py` | the script that made the packet; it needs the private raw folder |

## How to read the numbers

- Millimetres. The origin is the rear-left corner of the top face. `x` runs right, `y` toward the DJ, `z` up from the desk.
  In Blender: `X = x - W/2`, `Y = D/2 - y`, `Z = z`.
- `h` is the height above the top face. `x` and `y` are the centre of a piece.
- `z` of a piece on the top is the level it stands on. A piece on the front, rear or an end is given by its centre on that wall.
  A case piece is given by its lowest point.
- `orientation: "horizontal"` on a control turns its piece by 90 degrees when the unit is put together. Such a cap is drawn like a channel
  fader cap, long side along `x`. A crossfader without `orientation` has its cap drawn as it stands on the mixer.
- A control on an end wall gives its size on the wall as `w` and `hgt`, and how far it stands out as `protrude`.
- `slot` and `opening` are cut through the top cover at that place.
- `profile.rz` is the side outline of a round piece: radius and height, from the bottom to the top. `pts`, `wide` and `narrow`
  are front and side outlines in the same way. Their heights count from the level the piece stands on (0 is the top face for a
  control). Only the outline of the case counts from the desk, with x from the left edge.
- Every number carries `c`, how it is known, and `src`, where to look it up. `pub` is published, `3p` a third party, `drw` measured
  on the maker's true-to-scale drawing, `photo` measured on a picture, `est` an estimate with its reason in `how`. `tol` is the
  expected error. Check an `est` number on a real unit before you rely on it.
- `brand_mark` zones stay blank: never draw a maker logo.

## Tools

- `tools/kit/`: the measuring kit. `vec.py` reads vector drawings in manuals, `pic.py` measures straight pictures and draws a packet
  over them (`pic.py wall` lays the front, the rear or an end flat from an angled picture), `camera.py` and `zoom.py` solve and use the
  camera of an angled picture, `assemble.py` puts the unit together in Blender, `fetch.py` keeps the record of sources, `kit.py`
  writes the packet, `check_packet.py` is the check that every packet passes. `METHOD.md` in the same folder explains the order.
  `SHAPES.md` explains the shape words in `parts.json` (`rz`, `inset`, `xy`, `solids`, `dots` and the others) and how pieces and
  printing are placed. Read it before you write your own importer for a packet.
- One more look at a detail while you model: `camera.py look <packet> <camera.json> <picture> <x,y,z> <out.jpg>` shows the maker's
  picture around any point in mm, and `camera.py meet` turns the same mark in two pictures into x, y and z.
- `tools/kit/derive.py` and `quick.py`: a packet that starts from a sister device already measured here (`Derived`), or takes single
  finished pieces from one (`borrow`). `autocam.py`, `match.py` and `flatten.py` solve the camera of a picture that looks too
  different from the drawing for `camera.py`, and lay a slanted face flat.
- `tools/fetch_refs.py`: downloads the pictures and manuals of a packet.
- `tools/studio_check.mjs`: asks the studio's own import code whether a packet fits.
- `tools/kit/SPARES.md`: spare part shops that show each knob, key, cap, pad, socket and screw on its own, device by device. A piece in
  `parts.json` with `maker_part_no` has such a picture under `references` ("spare part"). The same part number in two units is the same
  piece: `INDEX.md` lists those, so model them once.
- `parts/`: 138 bought-in parts (sockets, screws, switches, faders, lights) with sizes and sources, for all devices.
