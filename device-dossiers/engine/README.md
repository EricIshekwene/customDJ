# Device engine

One three.js engine that builds the 3D model of ANY device from its `dossier.json`. No per-device code is
needed: the body, every top control, the face I/O and the printed legends all come from the dossier. This is
the base the gear-builder editor will grow from: every part type below is also a pickable template
(`../build_components.py`).

```
node build.mjs <dossier.json> <out.html> [--title "In the style of ..."] [--extend extra.js] [--assets <private dir>]
node shoot.mjs <out.html> '[{"q":"view=top","w":1600,"h":900,"out":"top.jpg"}]'
```
Dependencies: `three@0.170` and `esbuild` (`npm i` in this folder, or set `ENGINE_NODE_MODULES`). Headless renders
use Playwright Chromium with `--use-angle=swiftshader` (in `shoot.mjs`).

Viewer options (URL query): `view=hero|top|front|rear|left|right|persp`, `shot=1`, `w=` (ortho width mm),
`cx= cz= cy=`, `fov= pos=x,y,z look=x,y,z up=x,y,z`, `dpr=`, `bg=`, `exp=`. In three.js space x = panel x - W/2,
z = panel y - D/2, y = height above the desk.

## What the engine reads

- `top_panel.size_mm` [W, D]; `body.measured.top_face_above_desk_mm`; `body.feet` (centres, `diameter_mm` or `size_mm`, `height_mm`).
- `body.silhouette_top.corner_radius_mm`; `body.modules[]` with an optional `color` (a silver mixer plate, a grey deck plate).
- `body.seams[]` with `x` (and `y0 y1`) or `y` (and `x0 x1`): dark grooves on the top.
- Drafted shells: `body.measured.wall_draft_mm` plus `top_plate_lip_mm` (Reloop Ready style).
- `top_panel.controls[]`, `top_panel.panels_and_prints[]`, `top_panel.wells[]` (dark recessed wells, `rect`, `r`).
- `front_panel`, `rear_panel`, `left_panel`, `right_panel`: `controls[]` and `prints[]`; `body.side_insets[]`.
- `materials[]`: the first hex colour is the body colour unless `body.engine.body_color` is set.

### `body.engine` (optional hints, engine-only)
| key | meaning |
| --- | --- |
| `body_color`, `face_color`, `top_color` | hex colours of the shell, the vertical faces and the printed top base |
| `legend_color`, `legend_dim_color` | main legend colour and the colour of scales and ticks |
| `top_tilt` `{rear_z, front_z}` | the top face slopes: heights above the desk at the rear and front edges |
| `profile_yz` `[[y, z], ...]` | side profile of the shell (rear edge y = 0), extruded across the width; for wedges, lips and stepped fronts |
| `edge_round_mm` | edge rounding of a profile shell |
| `top_plate_mm`, `top_plate_color`, `top_plate_inset_mm`, `top_plate_metal` | a separate plate on top of the shell |
| `cheeks` | end cheeks: `thickness_mm`, `color`, `ribs`, `rib_h_mm`, `rib_pitch_mm`, `rib_z0_mm`, `front_projection_mm`, `front_bumper {width_mm, depth_mm}`, `overlap_mm` |
| `top_roughness`, `top_metalness`, `body_roughness`, `body_metalness` | finish |

## Part types and styles

Every control needs `type`, `x`, `y` and its size. `style` is free text; the engine looks for the words below.

| type | size fields | style words and extra fields |
| --- | --- | --- |
| `button` (rect) | `w d h`, `corner_r` | `framed` (dark cap, lit frame and legend), `framed_icon`, `rect` / `lit_full` (whole cap lit), `rubber` / `unlit` (dark rubber), `grey`; `light` hex, `cap_text`, `cap_icon` (play, play_pause, pause, cue text, record, note, headphones, arrow_left/right/up/down, loop, lock, mic, power), `cap_color`, `hole` `{w,d}` |
| `button` (round) | `dia h`, `hole_dia` | `transport` (big rubber key with a lit ring), `metal_bezel`, `round_icon`; `cap_text`, `cap_icon`, `light` |
| `performance_pad` | `w d h corner_r` | `pad_rgb` (lit, uses `photo_color`), `unlit` / `rubber_grey` (`cap_color`); `cap_text` |
| `knob`, `rotary_switch` | `dia h`, `skirt_dia`, `ring_dia` | `white`, `grey`, `cap`, `lit` (+`light`), `chrome`, `metal`/`alu` (body), `rubber`, `ring` (metal ring skirt), `fx_led_ring`, `smooth` (no ribs), `no_pointer`; `cap_color`, `body_color`, `angle_deg`, `scale` `{dots, ticks, arc, centre_mark, gap_mm}` |
| `encoder` | `dia h`, `ring_dia`/`skirt_dia` | `large`, `lit_ring` (+`light`), `metal`, `pointer` |
| `joystick` | `dia h` | |
| `switch` | `w d h` | toggles by default; `slide` (or `shape: slide`); `position` 0/1 |
| `jog_wheel` | `dia` (at the panel), `top_dia`, `h`, `hub_dia`, `display_dia`, `recess_dia` | `scalloped` (+`scallops`, `scallop_len_mm`), `static_display`/`cone` (grooved top), `metal` / `display_centre` (silver top), `platter` (motorised: `vinyl_dia`, `slipmat_color`, `platter_color`, `strobe_dots`, `label_color`); `top_finish` metal/grooved/satin/gloss, `top_color`, `rim_color`, `rim_ribs`, `ring_count`, `top_ring {inner_dia, outer_dia, color, lit}`, `led_ring {dia, count, color, z}` or `{inner_dia, outer_dia, color}`, `hub_color`, `display_accent`, `centre_cap_dia` |
| `pitch_fader`, `channel_fader`, `crossfader` | `slot {x,y0,y1,w}` or `{y,x0,x1,w}`, `cap {w,d,h,color,finish,shape,line,line_color}` | cap `shape` `fin` or flat (default); `orientation`; `scale {x0,x1,y0,y1,ticks,labels,major_every}` printed |
| `paddle_lever` | `w d h`, `cap {color}` | `light` |
| `display` | `w d`, `screen {x,y,w,d}`, `oleds[]` | `lcd` (default), `oled`, `segment`; `accent`; a raised, tilted screen: `raise_mm` (housing height at the front edge), `tilt_deg` (rear edge up), `housing {w,d,color}`. Screens show our own generic drawing, never a maker UI |
| `led_meter` | `leds {count, pitch, y0, dia, colors[], columns[], lit, shape}` | `orientation` |
| `touch_strip` | `w d` | `light`, `leds {count}` |

Face parts (front/rear/left/right `controls[]`, placed by `x`/`x_rear_view`/`y` and `z`): `socket` and `terminal`
with style words `rca_red|white|black`, `xlr_female|male`, `combo`, `jack_6_35` (`hex`, `black`), `jack_3_5`,
`usb_a|usb_b|usb_c` (`orange`, `blue` inserts), `rj45`, `iec` (`c8` figure-8), `dc`, `kensington`, `ground`, `sd`,
`din`; also `knob` (uses `protrude`), `switch`, `button`.

Printed layer (`panels_and_prints[].kind`): `raised_inset`, `removable_plate` (+`screws`), `printed_fill`, `printed_box`
(+`text`), `printed_frame` (+`title`), `printed_line`, `printed_lines`, `printed_pattern` (`step_mm`, `dot_mm`),
`printed_arc` (+`text`), `printed_icon` (+`icon`), `printed_text` (`text` string or list, `align`, `rotate`),
`recess_ring`, `recess`, `brand_mark` (never drawn). Any print can take `rot_deg` (turns it about its `rect` centre, or
`centre`). `printed_lines`: `x` = list of x positions with `y` = [y0, y1] (or a `rect`), and/or `y_list` with `x` = [x0, x1]. Control legends come from `label` (above), `sublabel` (below),
`side_label` / `side_labels`, `group_label`; `legend_color`, `legend_mm`, `label_gap_mm`.

## Device-specific shapes
If a device needs a shape the engine does not have, do not fork the engine. Write `model/extra.js`:
```js
export default function extend(group, dossier, THREE, { panel, K, X, Z, W, D, TOP, FOOT }) { /* add meshes */ }
```
and pass `--extend model/extra.js`. Add the feature to the engine later if two devices need it. (Since 2026-12-18 the build
registers the hook before the viewer starts; the `window.__EXTEND__ = extend` line batch 1 put at the end of each extra.js
is no longer needed but does no harm.)

Solved cameras: with `shot=1` the near and far planes follow the camera distance, so a far-away near-orthographic camera
no longer clips or z-fights.

## Rules
- Never draw a maker or partner logo. `brand_mark` zones stay blank.
- Screens show our own generic content.
- Private textures traced from a manual (`--assets`) are for private comparison pages only, never the repo.
