# XDJ-1000MK2

The 27 top items and eight rear controls and connections use 23 templates. The finished envelope measures 305 × 382.5 × 110.002 mm. Published dimensions are 305 × 382.5 × 110 mm. The upper plate is 361.1 mm deep and the hood extends a further 21.4 mm rearward.

## Measurement and checks

The scale comes from the 305 mm outer contour in DRI1396B page 13 and the 110 mm rear projection on page 15. The top render and the manual place the four curved selector keys differently. The final caps follow the optical survey of the top render. The jog diameter follows the published 206 mm size. The pitch rail has 100 mm travel.

The maker top image has visible perspective. A single outline scale leaves 27.612 px RMS across 25 marks and produces opposing lateral errors on the elevated controls. The inspection therefore uses the existing perspective registration. It fits a camera from alternating controls and scores only the other IDs. The original outline score stays in the report. The matching coordinates are the centers of visible cap surfaces. For the jog the datum is the actual Pixels:jog.wheel disk below the lens, distinct from the rim at the top of the assembly.

| Image | Camera anchors | Other points checked | RMS px | Largest error px |
|---|---:|---:|---:|---:|
| Maker top | 13 | 12 | 2.718 | 4.399 |
| Maker angle | 10 | 11 | 4.175 | 9.184 |
| Physical unit | 10 | 11 | 4.614 | 13.443 |

Top p90 is 0.425 mm. The first run exposed disagreement between the jog center in the angled render and the photograph. A 6.09 mm LED plane elevation is an estimate informed by both. The angled and physical views are refinement checks. Both largest perspective-view errors occur on the recessed hub.

## Build

Run tools/dossier.py, build xdj-1000mk2 with the studio factory, then run lab/xdj-1000mk2.test.mjs. CAD generates the plate and separate drilled study. The factory makes the beveled body, silver dampers, optical housing, keyed sockets, machined transport faces and knob assembly. Integral legends stay on their molded parts. The player shares the compact touch interface with the XDJ-700 and the segmented hub painter with the CDJ-2000NXS2. The local audio engine drives both. The dual-player test around a DJM-750MK2 checks that a right overview seek only repaints the right deck and that the saved assembly reloads with the same openings. Fifteen physical items are routed, with additional actions available on screen. The 35 instances passed mounted and interaction checks, and all eight rear items passed wall checks. Original photos and overlays stay in the private work area.
