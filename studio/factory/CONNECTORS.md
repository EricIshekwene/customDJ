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

## Limits

These checks cannot certify cable insertion, PCB clearance, weather sealing, dielectric isolation or electrical safety. Blind depths, flange construction, materials and contacts are estimates unless the survey includes those details. Undefined accessory pinouts, inset cable bays and many side fasteners are incomplete. The GR2 inlet type is unconfirmed. Its representation remains generic. A clear center alone cannot prove the correct socket style, lettering or finish. Use the rendered sheets alongside the local maker references for that review.
