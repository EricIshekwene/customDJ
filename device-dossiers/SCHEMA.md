# Device dossier schema (v1.1, 2026-12-18)

One folder per device: `device-dossiers/<id>/`. The first one, `rane-four/`, is the capability test.

```
<id>/
  dossier.json        everything below, machine readable
  layout-top.csv      flat list of the top-panel controls (id, type, x, y, size, height, light, labels)
  REPORT.md           what was obtained, what was not, and how far to trust it
  raw/                source files exactly as downloaded (manuals/, photos-*/, diagrams/, internals/, pages/)
  raw/sources.json    one entry per saved file and per useful link (url, page, owner, view, pixels, notes)
  raw/NOT-FOUND.md    what was looked for and not found, with what was tried
  verification/       the measured layout drawn back over the source photos
  model/              the procedural 3D model built from dossier.json, and renders next to the real photos
```

Photos, manuals and logos in `raw/` are private reference material. Never ship or republish them.
Never draw a maker's or partner's logo: `brand_mark` zones exist so a renderer can leave them blank.

## Coordinates (all mm)

- **Top panel:** origin is the rear-left corner of the top face, seen from above with the DJ at the bottom.
  `x` runs right, `y` runs toward the DJ. A control's `x,y` is its centre.
- **Front panel:** `x` as on top (from the unit's left), `z` up from the desk.
- **Rear panel:** `x` is in the same unit frame as the top, so the rear view is mirrored. `x_rear_view`
  is the distance from the viewer's left when looking at the back. `z` up from the desk.
- **Left and right end faces (v1.1):** `left_panel` and `right_panel`. `y` as on top (from the rear edge), `z` up from the desk.
  Use them when the I/O sits on the ends (compact controllers).
- **Heights:** `h` is height above the top face. `body.measured.top_face_above_desk_mm` gives the top face height.

## Confidence tags

Every value that could be wrong carries a tag, either as `{"v": value, "c": tag, "src": source}` or in a
control's `conf` block (`pos`, `size`, `h`, plus `tol_mm`).

| tag | meaning |
| --- | --- |
| `pub` | stated by the maker (manual, spec page, support article) |
| `3p` | stated by a third party (review, dealer part listing) |
| `photo` | measured by us on an orthographic maker render that was scaled by a published dimension |
| `est` | estimate from proportions or standard part sizes |
| `mem` | model memory, not checked |

`src` is a file under the dossier folder or a URL.

## dossier.json sections

| key | content |
| --- | --- |
| `identity` | brand, model, maker, category, naming rule |
| `coordinate_system`, `confidence_tags` | the two sections above, repeated in the file |
| `body` | `published` and `measured` sizes, `silhouette_top` outline, `modules` (plates and what PCB sits under each), `seams`, `end_caps`, `front_fascia`, `feet` (count, size, centres), `underside`, `top_plate_finish` |
| `materials` | per part: material, finish, colour sampled from the photo |
| `specs` | release, price, software, jog, pads, displays, faders, FX, full audio table, power, box contents |
| `io` | every socket by panel, type, count and role |
| `top_panel.controls[]` | every control on the top (see below) |
| `top_panel.panels_and_prints[]` | raised insets, printed frames and icons, removable plates with screw positions, `brand_mark` zones; each has `rect` `[x0,y0,x1,y1]` |
| `front_panel`, `rear_panel` | `controls[]` with `x`, `z`, size, style and label; `prints[]` |
| `internals` | board set with part numbers, mechanical parts, what is under the fader plate, and `not_known` |
| `models_3d` | exact model (or null), nearest models, technique references |
| `reference_files[]`, `reference_links[]` | every saved file and every link, with source URL, owner, view and notes |
| `gaps[]` | plain list of what is missing or weak |

### A top-panel control

```json
{
  "id": "deck_left.slip", "section": "deck_left", "surface": "top",
  "type": "button", "name": "Slip / Vinyl", "manual_ref": "deck 11",
  "x": 169.4, "y": 20.8, "w": 12.0, "d": 12.0, "h": 2.5,
  "shape": "rounded_rect", "style": "rect",
  "light": "#4b8ee8", "label": "SLIP", "sublabel": "VINYL",
  "conf": {"pos": "photo", "size": "photo", "h": "est", "tol_mm": {"pos": 0.5, "size": 0.7, "h": 1.0}},
  "src": "raw/photos-retailer/djkit-top-1.jpg"
}
```

- `type`: `button`, `performance_pad`, `knob`, `encoder`, `rotary_switch`, `switch`, `joystick`,
  `jog_wheel`, `pitch_fader`, `channel_fader`, `crossfader`, `paddle_lever`, `display`, `led_meter`.
- Size: `w` (along x) and `d` (along y) for rectangles, `dia` for round parts.
- `light`: the lit colour as seen in the reference render (hex), or a text description, or null.
- `label` is printed above the control, `sublabel` below it (the Shift function on most keys). `side_label`,
  `group_label` and `cap_text` cover the other printed legends.
- `style` names the look so a renderer can pick a part: for example `white_cap_ring`, `grey_cap_ring`,
  `fx_led_ring`, `blue_lit`, `encoder_small`, `encoder_large`, `selector_pointer`, `framed`, `pad_rgb`.
- Faders add `slot` (the cut-out), `travel_mm`, `cap` (size, colour, finish), `scale` (the printed tick area)
  and `orientation`.
- Jog wheels add `top_dia`, `hub_dia`, `display_dia` and a `profile` description.
- Displays add `oleds[]` (the lit areas). Meters add `leds` (count, pitch, first LED, colours).
- `manual_ref` is the callout number in the maker's user guide section.

## How the Rane Four layout was measured

1. The maker's top render is orthographic. It was scaled so the body width equals the published 783.3 mm.
   Check: the jog then measures 216.4 mm against the published 8.5 in (215.9 mm).
2. Lit keys and pads were found by colour threshold, knobs by circle fit, fader slots by dark runs. Everything
   else was read off a 10 mm grid drawn on the photo.
3. The whole layout was drawn back over the photo (`verification/`) and corrected until it sat on the controls.
4. Front and rear panels were measured the same way on the maker's front and rear renders (about 9.7 px per mm).
5. Heights were read from the front and rear renders, where knobs, jogs and caps stand in silhouette.

## Added in v1.1 (Reloop Ready, 2026-12-18)

- **Tag `drw`:** measured on the maker's own to-scale vector drawing (usually the manual's control overview), scaled by one
  published size. Better than `photo` when the PDF holds real vector paths: read them with PyMuPDF `get_drawings()`.
- **`left_panel` / `right_panel`:** controls with `y`, `z`, size, `protrude` (how far they stand out of the face).
- **`body.side_insets`:** recessed I/O wells on an end face (`face`, `y0..y1`, `z0..z1`, `holds`).
- **`body.measured.top_plate_lip_mm` and `wall_draft_mm`:** a top plate edge band and walls that lean in toward the bottom.
- **Control extras:** `hole` (panel opening), `face` (flat top of a key), `top` (pad top), `corner_r`, `cap_icon` (record, note,
  arrow_left, arrow_right, headphones), `sublabel_tag` (PRO, PnT), `skirt_dia`, `ring_outer_dia`, `recess_dia`, `scallops`,
  `top_ring`, `centre_print`, `centre_detent`.
- **`panels_and_prints` kinds:** `printed_line`, `printed_box`, `printed_pattern`, `printed_arc`, `printed_text`, `recess_ring`, `brand_mark`.

## How the Reloop Ready layout was measured

The manual's control overview (page 3) is a vector drawing. Every path was read with PyMuPDF and scaled so the drawn body
depth equals the published 220 mm (0.70033 mm per pt). Checks: fader scales 45.1 and 60.0 mm (published 45 and 60), pads 23.0 mm
(published 23 x 23), width 315 mm + 9.9 mm side knobs = published 325 mm, and the maker's top render scales to the same
315 x 220 mm. Tools: `reloop-ready/tools/`.
