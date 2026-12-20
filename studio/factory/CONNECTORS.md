# Enclosure and connector checks

Each instrument uses its own panel coordinates in millimetres. The shell, end walls, controls and labels belong to one assembly. The Performer shown in the studio uses the separately generated Twin. The factory also produces a comparison Performer, so the check accepts the published Twin path explicitly.

## Changes and evidence

* The first factory pass after the FLX10 corrections still had 115 normal sight lines intercepted by the chassis across 37 factory exports. Among those, 66 were balanced outputs, 26 were combination microphone sockets and 23 were AC inputs. The original generic Performer accounted for five of them. Its published Twin already had clear apertures.
* Connector-local cutters now remove material through the pan, printed skin and lower tray where needed. The same transforms seat the inserts. New profiles cover data connectors, vertical hosts, the C8 two-pin inlet, MIDI, DC and other sockets. The Reloop survey gives a 17 × 8.5 figure-eight mouth. The Xone entry turns the IEC insert through a quarter turn. The DDJ-REV1 USB profile leaves space for the boss above it. A separate sleeve, insulator and annular contact sit inside each phono barrel.
* Standard wall artwork registers to the actual face size and the printed records in each dossier. The original full-width texture had been squeezed onto shortened faces. Text, frames, group labels, separators, scales, markings and icons now use the same origin as their sockets. The Four front and rear labels also reference the control positions in the manufacturer's straight-on views. The Four seam lines terminate at the plate. The sloping OPUS nose has its own angled print surface. See [FLX10 details](FLX-HOUSING.md) for the dedicated housing.
* The first post-cut assembly check found the folded DJM-A9 aerial across MIC 1. The operating pose in DRH1701A and DRI1785B places the antenna tip 140.7 above the desk. The original specification of 107.9 refers to the folded state. The PLX-CRSS12 indicator lenses now use the heights reported by their records. Its centre spindle remains under the fitted clamp.

## Check the actual export

From the studio directory, supply the existing Blender Python path as BP, the instrument GLB directory as MODELS and a private review folder as SCR. Filenames match the device IDs. A separate Twin file can be selected with `--revised-performer`. Pass one or more device IDs at the end of the check for a partial pass.

```sh
node catalog/build.mjs "$SCR/catalog.json"
"$BP" factory/io_check.py --models "$MODELS" --catalog "$SCR/catalog.json" \
  --report "$SCR/ports.json" --strict
METAL=1 PROOF_FAST=1 SAMPLES=3 BOUNCES=2 "$BP" factory/io_proof.py \
  "$MODELS/rane-four.glb" "$SCR/ports.json" "$SCR/views/rane-four" --ppm 6
```

Omit METAL on machines without an Apple GPU. The proof tool checks the GLB digest against the report before rendering. It imports the full assembly, renders each occupied wall from the front and both sides of its normal and crops those images at each component. Each part has three standalone JPGs and one row of a labelled contact sheet. The JSON index records the corresponding row, source hash and camera settings.

The geometric check reads raw exported triangles. A normal and two rings of eight sight lines at 29° and 58° are aimed toward each side control origin. The check includes the shell and mounted side controls and excludes top controls. The strict gate requires the first normal intersection to belong to the named control. It also checks triangle intersections between distinct controls on a common wall where the bounding boxes overlap by at least 0.001 mm in every axis. An adjacent jack obscuring a slanted view is reported separately. In the scratch replay, 1,369 of 1,369 normals reached the intended parts, no pair overlapped, and 22,792 of 23,273 sight lines reached the intended part. Only 1,060 parts were visible from all 17 sampled directions.

The recorded datum compares with a flat nominal panel. The angled front of the OPUS and the lowered tension recess under the Performer lip use independent offsets. The projected envelope includes mounting ears and fasteners, whereas measured panel sizes often describe an aperture alone.

## Recessed panel replay

The original wall used the upper enclosure height as its bottom edge on every device. On eight instruments that measurement describes the underside of a slab above a second box. A socket in the empty space below the slab could pass a visibility test even though it had no surrounding plate. The revised assembly uses the corresponding lower box or base from each dossier. The plate covers both heights and transfers the rear legends into the same plane as the connectors. On three XDJs and the CDJ the feet use the diameter and finish of each layer in the elevation records. Desk heights and top positions stay fixed.

| Assembly | Rear inset | Basis | Recessed controls | Clear axial rays | All rays before → after |
|---|---:|---|---:|---:|---:|
| CDJ-3000 | 3 mm | Rear photographic estimate | 7 | 8 / 8 | 134 → 134 |
| PRIME 2 | 10 mm | Rear three-quarter photo estimate | 17 | 24 / 24 | 408 → 408 |
| PRIME 4+ | Flush | Side and rear renders | 0 | 38 / 38 | 646 → 646 |
| SC LIVE 2 | Flush | Rear and underside images | 0 | 14 / 14 | 213 → 213 |
| SC LIVE 4 | Flush | Rear and underside images | 0 | 20 / 20 | 306 → 306 |
| XDJ-AZ | 4.7 mm | Dimension drawing, right view | 17 | 22 / 22 | 359 → 354 |
| XDJ-RX3 | 16 mm | Rear three-quarter photo estimate | 23 | 26 / 26 | 411 → 401 |
| XDJ-XZ | 16 mm | Rear photo estimate | 27 | 30 / 30 | 490 → 480 |
| Twelve MKII | 113 mm to recessed wall | User guide p8 | 6 fixed chassis items | 6 / 6 | 0 → 59 |

All 91 recessed catalog controls preserve their depth on an original unit. Moving a part into a blank shell uses the new wall. Retaining the original camera angles with raised overhangs hides some oblique rays on the XDJs. The lower views still reach all 188 service and panel components head-on. The adjudication recorded 3,001 hits on 3,196 rays, no intersections between the controls, and a maximum placement difference of 0.000016 mm across 1,366 catalog controls. This measures consistency with the input coordinates. Photo estimates remain less precise.

The CDJ rear view confirms blue mounting ears on the AC socket, a two-level USB receptacle, white label strips under each section and a stepped metal apron. The first apron replay placed the legend surface 0.008 mm behind the lower tray. Only two letters of AUDIO OUT were visible. The printed skin now projects 0.13 mm beyond the tray. A separate close-up verifies the four section labels, AC legend and lock marking. The grille has raised hexagonal webs over a dark backing. The other vents remain a combination of surface details and artwork.

The Twelve MKII dossier gives six additional items under the chassis. They appear in the exported model under the exact names in the underside record. They do not change the 7,402 transferable items in the builder. The pocket footprint and connector X positions are drawing measurements. The 40 mm cavity depth, vertical placements and switch profiles are estimates. The six normal rays begin inside the pocket. The lip and feet obstruct some oblique views. The three dedicated proof cameras look upward into the pocket and include the torque, audio and mains legends.

Run a complete proof replay using the published GLB directory and the matching audit. Every updated export needs a fresh audit before the renderer accepts it. The compact index, crop files and full sheets are generated together.

```sh
METAL=1 PROOF_FAST=1 SAMPLES=3 BOUNCES=2 "$BP" factory/io_series.py \
  "$MODELS" "$SCR/ports.json" "$SCR/views"
```

A rebuild of only the camera or lighting requires `--force`, since default caching keys on the GLB hash. Use `--device` to select a single assembly.

## Turntable and media player replay

The GR2 manual p11 gives the tapered lower case, crown, platter shield and feet. Rear photographs show slotted cover receivers, a PHONO terminal bracket and an open-bottom AC cable recess. The simulated bracket setback (3 mm), inlet setback (18 mm), internal passage and screw placement are estimates. The dark AC opening has no assigned pin layout. The PLX-1000 and PLX-CRSS12 terminal blocks sit in 14 mm and 4 mm recesses respectively, estimated from the source views. The SC6000 rear and front touch points sit 75 mm and 22 mm inside the lid outline. The stock model and the catalog use those positions, while transplanting the connectors uses the recipient wall. Rebuild the catalog when introducing these four new cases.

The GR2, both PLX models, SC6000, OPUS-QUAD, PRIME GO+, Ready, SL-1200MK7 and AT-LP140XP replay covered 588 roots and 105 installed panel items. All axial rays reached the intended controls. A total of 1,685 out of 1,785 rays reached those controls across all approach angles. No adjacent panel controls intersected. Moving the SC6000 ray origins from 70 to 110 mm, fully beyond its lid, kept all 16 axial hits and the same 237 total hits.

On PLX-1000, SL-1200MK7 and AT-LP140XP the Blender assembly cuts an opening into the CAD blank and supporting shell. The PLX-1000 shape uses its p9 drawing. Notches on the other two stands and the socket depths on all three are estimates. A vertical center ray must reach the named seat floor below the plate. The measured drop was 8.72 mm on each. Render the three installed views with the matching GLB and audit for each unit.

```sh
PROOF_THREADS=2 PROOF_FAST=1 SAMPLES=5 BOUNCES=2 "$BP" factory/io_proof.py \
  "$MODELS/plx-1000.glb" "$SCR/ports.json" "$SCR/storage" --storage
```

## Integral power keys, dials and FLX4 wall

The SC LIVE 2, SC LIVE 4, SC6000 and PRIME 4+ now carry the standby icon on the top polygon of the power key. A single turned mesh includes the face, radius and return. Each of the six turntables carries its anti-skate scale on the same mesh as its knurl and a recessed central groove. The curved numerals and text follow the orientation of the stationary index. Tick counts, the LP140XP layout and the groove profile remain visual estimates. The proof command below checks that a vertical ray at 60 percent radius strikes the wheel itself at the catalog height. It produces a head-on view and two oblique views with the complete arm installed.

```sh
PROOF_THREADS=3 PROOF_FAST=1 SAMPLES=5 BOUNCES=2 "$BP" factory/io_proof.py \
  "$MODELS/reloop-rp-8000-mk2.glb" "$SCR/ports.json" "$SCR/dials" --dial
```

The FLX4 drawing p34 fixes the chamfer at the ends. Extending that taper all around the case had hidden the USB output rating at 6 mm above the desk. The press rear view shows a continuous upright face below the marking. The revised wall retains the end profile and extends the artwork to the lower edge. The microphone jack uses the measured 6.49 mm opening with a brass lip inside the black moulding. Master output sleeve diameters, switch lever dimensions and USB openings use the drawing. The screw profile, lip thickness, colour and depth of the bevel are visual estimates. All nine panel items passed all 153 approach rays. The wider eleven-device replay covered 877 roots, 133 panel controls and 2,135 of 2,261 rays. Every axial ray reached its intended control.

Three round turntable transport keys now have dedicated integral artwork. PLX-1000 uses a silver turned face, two black lines of text and a blue diffuser. PLX-CRSS12 uses a black face and pale diffuser with the text in white. LP140XP has a domed black key and a dividing line between the two words, with no light ring. The key and aperture diameters follow p9, p15 and p5 of the respective drawings. The brushed highlights, crown profile and lettering are visual approximations from top views. Use `--transport` in place of `--dial` in the same proof command to check the actual cap height at center and render all three views.

## Limits

These checks cannot certify cable insertion, PCB clearance, weather sealing, dielectric isolation or electrical safety. Blind depths, flange construction, materials and contacts are estimates unless the survey includes those details. Undefined accessory pinouts and many side fasteners are incomplete. The GR2 inlet type is unconfirmed. A clear center alone cannot prove the correct socket style, lettering or finish. Use the rendered sheets alongside the local maker references for that review.
