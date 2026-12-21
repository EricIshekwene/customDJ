# Xone 23C measurement and build

AP9433 issue 5, page 22 shows a 240 × 300 mm waisted top plate and a 190 mm wide lower pan. This is a scaled raster drawing. I used the dimension lines to derive the worktop positions and checked markings against the top and rear photos. The labelled extensions add 9.6 mm behind and 4.6 mm in front. Height adds 4.2 mm feet, 84 mm body and a maximum 17.93 mm control. These totals differ from rounded product listings. The GLB measures 240 × 314.214 × 106.13 mm.

The CAD plate has four open rack bores, inward-sloping shoulders and a microphone bore. The pan, pressed wall details, orange-spined faders, two sizes of rotary grip and seven illuminated key faces are built in the studio factory. HPF and LPF curves share the key surface with their lettering. A first render exposed an extra microphone latch and an input marker touching its caption. Both were corrected. I also checked the fader axis and refined rear wall markings.

| View | Calibration marks | Test points | RMS | Target |
|---|---:|---:|---:|---:|
| Top | Plate edges | 25 | 2.519 px | 5 px |
| Maker angle | 10 | 16 | 3.837 px | 5 px |
| Independent photo | 9 | 17 | 4.504 px | 10 px |

The top uses the guide-ring and key centres. The 90th percentile of tested top centre error was 0.653 mm. Camera calibration and test sets are disjoint within each perspective. The same photographs informed estimated cap heights, so the measurements are checks against the reference set.

All 59 parts passed exported geometry checks. There are 33 top, two front and 24 rear parts. Three throws and 26 wall fittings passed their checks. The live mapping uses the two primary gains, both three-band EQs, two channel cues, the three faders, master and headphone controls. The custom enclosure respects the whole top width. Its 90.2 mm desk-to-plate height allows for the standard floor and feet. It needs 25 wall openings and keeps the external cable hook without a cutout. The two-player assembly test covers all 33 top controls.

Run `python3 tools/dossier.py` in this directory and the studio factory with slug `allen-heath-xone-23c`. Private sources stay outside the repository.

I inspected all five final Cycles sheets, covering 59 installed parts in three views each. I checked the outer input captions in the full top render where the individual crops ended at the lettering.
