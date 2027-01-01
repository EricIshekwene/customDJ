# SP-404MKII: build brief

A slim dark wedge, 177.5 mm wide, 275.8 mm deep, 55.6 mm high at the rear and 41.8 mm at the front, 70.5 mm with the knobs. A dark grey metallic sheet-metal faceplate with bevelled, bent sides lies between two black grained frames and is held by four bright hex screws. The front wall falls back under a sharp lip: from above it can not be seen. Rear part: a long black bar with four plain cone knobs, under it a black island with a round raised display ring and three effect keys at each side. Then three rows of small black keys with orange words, and at the front four rows of five black pads with lit numbers.

Body 177.5 x 275.8 mm, top face 55.6 mm above the desk at the rear. The top slopes toward the player: from y 0 to 275.8 it goes from 55.6 to 41.8 mm above the desk (2.9 degrees). Every piece on it leans with it (`tilt_deg` in `assembly.json`), and its height counts square to the slope. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

None of the older packets shares its case. The keys and pads are plain rounded boxes; the packet of the Akai MPC One has similar rubber pads, but other sizes.

## New shapes

- Octagon case section that leans with the panel, with an S step in its lower edge.
- Bent sheet-metal faceplate with bevel and side aprons.
- Display island: bowed wings, raised round ring, four-sided effect keys.
- Knob bar with valley and four round wells.
- DEL key between two guard ribs.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Upper case (`upper_case`) | 1 | 177.5 pub x 275.8 pub | 37.2 photo ±0.5 | #1d1e21; the two frames: coarse leather-like grain, matt; the bed under the faceplate: smooth glossy black (PREP2) | [SIDE](https://www.musik-produktiv.com/media/a0/a1/ca/1662576143/roland_-_roland_sp-404mkii_-_3.jpg?ts=1741898976), [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [FRONT](https://www.musik-produktiv.com/media/85/a2/e8/1662576142/roland_-_roland_sp-404mkii_-_2.jpg?ts=1741898975) |
| Lower case (`lower_case`) | 1 | 177 photo ±0.5 x 261.2 photo ±0.6 | 35.1 photo ±0.5 | #1b1c1f; even fine grain, matt; the type field and the plate in the battery door are smooth and glossy | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975607.jpg), [SIDE](https://www.musik-produktiv.com/media/a0/a1/ca/1662576143/roland_-_roland_sp-404mkii_-_3.jpg?ts=1741898976), [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976) |
| Rear panel field (`rear_panel`) | 1 | 167.3 photo ±0.5 x 39.1 photo ±0.5 | 1.5 est ±0.6 | #1e1f22; fine grain, matt | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [BBACK](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_05_Back-2048x1229.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| Front panel field (`front_panel`) | 1 | 170.9 photo ±0.5 x 31.1 photo ±0.6 | 1.5 est ±0.6 | #1c1d20; fine grain, matt | [FRONT](https://www.musik-produktiv.com/media/85/a2/e8/1662576142/roland_-_roland_sp-404mkii_-_2.jpg?ts=1741898975), [FRONTP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975567.jpg), [UFR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161942.jpg) |
| Faceplate, flat field (`top_cover`) | 1 | 153.4 photo ±0.5 x 259.75 photo ±0.2 | 1 est ±0.3 | #55545b; dark grey metallic paint, fine even grain, half matt; #6c6b76 in studio light, #46464e turned away | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [MTOP](https://www.musik-produktiv.com/media/1f/c9/bd/1662576142/roland_-_roland_sp-404mkii_-_1.jpg?ts=1741898974), [PREP1](https://articles.roland.com/wp-content/uploads/2021/10/Prep-1-scaled.jpg) |
| Faceplate, bent sides (`faceplate_sides`) | 1 | 177.5 pub x 259.75 photo ±0.3 | 23.2 photo ±0.5 | #55545b; as the flat field; the bevel shines lighter | [SIDE](https://www.musik-produktiv.com/media/a0/a1/ca/1662576143/roland_-_roland_sp-404mkii_-_3.jpg?ts=1741898976), [PREP1](https://articles.roland.com/wp-content/uploads/2021/10/Prep-1-scaled.jpg), [LOW](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975602.jpg) |
| Faceplate screw (`faceplate_screw`) | 4 | 5.95 photo ±0.1 dia | 1.7 photo ±0.25 | #c9c6bd; polished, bright | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [UPAD](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161938.jpg), [PREP4](https://articles.roland.com/wp-content/uploads/2021/10/Prep-4-scaled.jpg) |
| Knob bar (`knob_bar`) | 1 | 134.7 photo ±0.2 x 23.7 photo ±0.2 | 1.3 photo ±0.4 | #24252a; fine leather grain like the frames | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Display island with ring (`display_island`) | 1 | 132.7 photo ±0.2 x 67 photo ±0.3 | 4.2 photo ±0.5 | #212226; fine leather grain; the inner wall of the ring is smooth | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Round display glass (`display_glass`) | 1 | 57.7 photo ±0.3 dia | 0.8 est ±0.4 | #0b0b0d; high gloss; purple reflection at some angles (UKNB) | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [UKNB](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161933.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| OLED display (`oled`) | 1 | 56.8 photo ±0.6 x 28.4 photo ±0.3 | 0.3 est ±0.2 | #07070a; black when off, a little lighter than the black round it | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Knob (`knob`) | 4 | 15.2 photo ±0.4 dia | 15.5 photo ±0.4 | #1f2024; matt, smooth cone without flutes; thin shine on the top edge | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [SIDE](https://www.musik-produktiv.com/media/a0/a1/ca/1662576143/roland_-_roland_sp-404mkii_-_3.jpg?ts=1741898976) |
| Value encoder with push (`encoder`) | 1 | 12.1 photo ±0.4 dia | 12 photo ±0.4 | #1f2024; matt, smooth cone, no pointer | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [SIDE](https://www.musik-produktiv.com/media/a0/a1/ca/1662576143/roland_-_roland_sp-404mkii_-_3.jpg?ts=1741898976), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg) |
| Wide key (`key_wide`) | 14 | 12.4 photo ±0.1 x 8.12 photo ±0.1 | 1.8 photo ±0.15 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [UKEY](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161935.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Small key (`key_small`) | 8 | 8.45 photo ±0.12 x 8.12 photo ±0.1 | 1.8 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [UKEY](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161935.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg) |
| DEL key (`key_del`) | 1 | 8.3 photo ±0.25 x 8.1 photo ±0.15 | 1.75 photo ±0.3 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [UKEY](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161935.jpg) |
| Guard rib of the DEL key (`del_guard`) | 2 | 1.2 photo ±0.3 x 9 photo ±0.3 | 2.2 est ±0.5 | #1b1c1f; smooth, half gloss | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Effect key FILTER+DRIVE (`fx_filter_drive`) | 1 | 24.75 photo ±0.2 x 12.32 photo ±0.2 | 3.45 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Effect key RESONATOR (`fx_resonator`) | 1 | 20.77 photo ±0.2 x 12.43 photo ±0.2 | 3.45 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Effect key DELAY (`fx_delay`) | 1 | 24.95 photo ±0.2 x 12.23 photo ±0.2 | 3.45 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Effect key ISOLATOR (`fx_isolator`) | 1 | 25.06 photo ±0.2 x 12.33 photo ±0.2 | 3.45 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Effect key DJFX LOOPER (`fx_djfx_looper`) | 1 | 20.58 photo ±0.2 x 12.13 photo ±0.2 | 3.45 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Effect key MFX (`fx_mfx`) | 1 | 25.26 photo ±0.2 x 11.93 photo ±0.2 | 3.45 photo ±0.25 | #222327; matt, takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975572.jpg), [BDISP](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_03_Display-2048x1365.jpg) |
| Performance pad (`pad`) | 20 | 20.8 photo ±0.1 x 17.4 photo ±0.12 | 2.1 photo ±0.2 | #26262b; matt, smooth, soft; takes dust | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975577.jpg), [BPAD](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_06_Pads-2048x1229.jpg), [UPAD](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161938.jpg) |
| 6.35 mm socket, rear (`jack_635_rear`) | 4 | 10.65 photo ±0.25 dia | 0.3 est ±0.5 | #19191b; smooth, half gloss | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [UJACK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101073/IMG_20261015_150532.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| 6.35 mm socket, front (`jack_635_front`) | 2 | 10.4 photo ±0.3 dia | 0.5 est ±0.6 | #19191b; smooth, half gloss | [FRONT](https://www.musik-produktiv.com/media/85/a2/e8/1662576142/roland_-_roland_sp-404mkii_-_2.jpg?ts=1741898975), [UFR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161942.jpg), [BFRONT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_05_front.-2048x1229.jpg) |
| 3.5 mm phones socket (`jack_35_front`) | 1 | 6.8 photo ±0.3 dia | 0.3 est ±0.5 | #19191b; smooth, half gloss | [FRONT](https://www.musik-produktiv.com/media/85/a2/e8/1662576142/roland_-_roland_sp-404mkii_-_2.jpg?ts=1741898975), [UFR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161942.jpg) |
| 3.5 mm MIDI socket (`jack_35_rear`) | 2 | 7 photo ±0.3 dia | 0.3 est ±0.5 | #19191b; smooth, half gloss | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [UDC](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101073/IMG_20261015_150529.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| DC socket (`dc_in`) | 1 | 9 photo ±0.25 x 11 photo ±0.3 | 0 est ±0.5 | #1c1c1e; smooth | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [UDC](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101073/IMG_20261015_150529.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| USB Type-C socket (`usb_c`) | 1 | 9.2 photo ±0.25 x 3.4 photo ±0.2 | -0.8 est ±0.5 | #8b8b8e; metal | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [UDC](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101073/IMG_20261015_150529.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| Power switch (`power_switch`) | 1 | 11.3 photo ±0.25 x 6.2 photo ±0.25 | 3.3 photo ±0.5 | #2a2a2d; smooth, five ribs that shine | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [UDC](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101073/IMG_20261015_150529.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| MIC / GUITAR switch (`mic_guitar_switch`) | 1 | 10.5 photo ±0.25 x 5.4 photo ±0.25 | 1.8 photo ±0.4 | #2a2a2d; smooth, five ribs that shine | [FRONT](https://www.musik-produktiv.com/media/85/a2/e8/1662576142/roland_-_roland_sp-404mkii_-_2.jpg?ts=1741898975), [UFR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161942.jpg), [BFRONT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_05_front.-2048x1229.jpg) |
| Input gain knob (`gain_knob`) | 1 | 6.4 photo ±0.25 dia | 2.2 photo ±0.4 | #2a2b2f; grained face, toothed rim | [FRONT](https://www.musik-produktiv.com/media/85/a2/e8/1662576142/roland_-_roland_sp-404mkii_-_2.jpg?ts=1741898975), [UFR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161942.jpg), [BFRONT](https://cdn-image.bonedo.de/wp-media-folder-bonedo/2022/02/Roland_SP-404_MKII_B_05_front.-2048x1229.jpg) |
| Security slot (`lock_slot`) | 1 | 3.3 photo ±0.2 x 7.3 photo ±0.2 | 0 est ±0.1 | #050506; dark | [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976), [UJACK](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101073/IMG_20261015_150532.jpg), [URE](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161947.jpg) |
| SD card slot (`sd_slot`) | 1 | 25.7 photo ±0.4 x 3.7 photo ±0.4 | 0 est ±0.3 | #070708; dark, bright metal edge | [SIDE](https://www.musik-produktiv.com/media/a0/a1/ca/1662576143/roland_-_roland_sp-404mkii_-_3.jpg?ts=1741898976), [USD](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124161954.jpg), [LOW2](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975592.jpg) |
| Rubber foot (`foot`) | 4 | 31 photo ±0.3 x 15.7 photo ±0.3 | 2.2 photo ±0.4 | #4a4b4d; matt grey-black, small raised diamonds, about 1.1 mm apart | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975607.jpg), [ULAB](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124162015.jpg), [REAR](https://www.musik-produktiv.com/media/6d/90/db/1662576145/roland_-_roland_sp-404mkii_-_4.jpg?ts=1741898976) |
| Battery door (`battery_door`) | 1 | 95.2 photo ±0.4 x 63.9 photo ±0.4 | 1.5 est ±0.5 | #1b1c1f; fine grain as the case; the small plate is smooth and glossy | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975607.jpg), [COVER](https://cdn11.bigcommerce.com/s-dl6a9h3u/images/stencil/1280x1280/products/2147/6007/1757624477847__81482.1757624686.png?c=2), [UDOOR](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101060/IMG_20261221_160541.jpg) |
| Type field (`type_field`) | 1 | 104.7 photo ±0.4 x 50 photo ±0.4 | 0.3 est ±0.2 | #101215; glossy, words raised in the same black | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/17975607.jpg), [ULAB](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/201305/IMG20261124162015.jpg) |

## How each piece is built

- **Upper case**: Extrude the octagon section along the panel (it leans 2.86 degrees), cut it with the end outline. The front face is NOT upright: only its top edge reaches y 275.65, all below falls back 0.42 mm per mm, so from above (FRA, OBR, OBL) the front wall is hidden under the lip. Then, round the outer edges 0.6 mm. Sink the bed for the faceplate by its sheet thickness; leave the frames 6.75 mm deep in plan at the rear and front. Sink the rear field and the two front planes inside their frames. Give the frames a coarse grain, the bed none.
- **Lower case**: Loft the rear section into the front section along the S step (y 86.7 to 106.8): the widest line of the lower case follows the split line down; the two facets meet in a fine slanting crease. Here the loft is given as five slices. Cut the rear lower edge with the wide bevel from (y 5.4, z 11.1) to (y 14.8, z 2.2). Drill the seven holes 12 mm deep or more; dark inside.
- **Rear panel field**: Inset the octagon in the rear frame by 4.5 mm, with a small step 1 mm wide round it.
- **Front panel field**: Build it as two planes that meet at z 27.2: from y 273.9 at z 39.1 to y 267.8 at z 27.2, then to y 261.3 at z 8.0 (+-0.8).
- **Faceplate, flat field**: Cut every opening from assembly.json, corner radius 1.4 mm for keys and 2 mm for pads; break the edges by 0.1 mm. Join with faceplate_sides, inner bend radius about 1 mm. Metallic grey, roughness 0.5, very fine noise bump.
- **Faceplate, bent sides**: Extrude the section along the panel, cut the lower edge with lower_edge_y_z, round its two lower corners 3 mm.
- **Faceplate screw**: Button head, bright metal, hex socket dark inside.
- **Knob bar**: Stadium 134.7 x 23.7, edge bevelled inward by 0.8 mm. Sink the valley, then the four wells; the wells are deep black.
- **Display island with ring**: Outline 132.7 mm wide, wings 1.5 mm high with a small bevel at the edge. Turn the ring from profile RING: outer wall rounds over into a top that falls slightly to the glass. Cut the six wells with 1.1 mm air round every key.
- **Round display glass**: Disc under the ring top, front face about 0.9 mm below it.
- **OLED display**: Emission texture 128 x 64 dots, 0.44 mm pitch, clipped by the round window.
- **Knob**: Revolve the profile, inlay the pointer. Set the pointer as you like; in TOP it stands at about 150 degrees (maximum).
- **Value encoder with push**: Revolve the profile; round the top edge 0.5 mm.
- **Wide key**: Rounded box with a soft edge of 0.45 mm. Words as light windows level with the surface.
- **Small key**: As key_wide, narrower.
- **DEL key**: Key between two guard ribs in one shared opening.
- **Guard rib of the DEL key**: Two ribs, one at each side of DEL.
- **Effect key FILTER+DRIVE**: Extrude the outline in dims.corners, top edge rounded 0.45 mm.
- **Effect key RESONATOR**: Extrude the outline in dims.corners, top edge rounded 0.45 mm.
- **Effect key DELAY**: Extrude the outline in dims.corners, top edge rounded 0.45 mm.
- **Effect key ISOLATOR**: Extrude the outline in dims.corners, top edge rounded 0.45 mm.
- **Effect key DJFX LOOPER**: Extrude the outline in dims.corners, top edge rounded 0.45 mm.
- **Effect key MFX**: Extrude the outline in dims.corners, top edge rounded 0.45 mm.
- **Performance pad**: Rounded box 20.8 x 17.4, top edge rounded 0.45 mm. A lit pad throws a thin glow of its colour round the number, none on the panel.
- **6.35 mm socket, rear**: Round nose in a round hole of the case, black air gap round it.
- **6.35 mm socket, front**: Round nose in a round hole of the case, black air gap round it.
- **3.5 mm phones socket**: Round nose in a round hole of the case, black air gap round it.
- **3.5 mm MIDI socket**: Round nose in a round hole of the case, black air gap round it.
- **DC socket**: Block in a square hole with a thin gap; the plug type 5.5 x 2.1 mm is not stated: read off the picture.
- **USB Type-C socket**: Cut the oval dish 0.9 mm deep into the panel, floor smooth, then the socket.
- **Power switch**: Slot in the wall, floor 1.5 mm deep (est), ribbed cap at one end.
- **MIC / GUITAR switch**: Slot in the wall, floor 1.5 mm deep (est), ribbed cap at one end.
- **Input gain knob**: Disc with fine teeth, sunk pointer.
- **Security slot**: Cut through the panel; dark behind it.
- **SD card slot**: Slot parallel to the panel (leans 2.86 degrees), 25.7 x 3.7 mm.
- **Rubber foot**: Stadium 31 x 15.7, diamond bump map.
- **Battery door**: Lid level with the bottom, 0.35 mm gap.
- **Type field**: Emboss the words 0.2 mm; keep serial number blank.

## What each control does

- Pads 1 to 16: play samples; the words under them are their second jobs with SHIFT.
- BANK A/F to E/J: choose a bank; press again for the second letter.
- VOLUME: output level. CTRL 1 to 3: the three values of the running effect.
- FILTER+DRIVE, RESONATOR, DELAY, ISOLATOR, DJFX LOOPER, MFX: switch an effect on.
- BUS FX, HOLD, EXT SOURCE, SUB PAD: effects per bus, hold a sound, hear the input, play the last pad again.
- PATTERN SELECT, PATTERN EDIT, RECORD SETTING: pattern sequencer. REC, RESAMPLE: record.
- START/END, PITCH/SPEED, MARK: edit a sample. BPM SYNC, GATE, LOOP, REVERSE, ROLL: how a sample plays.
- Encoder: turn for values, push to enter. DEL, EXIT, COPY, REMAIN, SHIFT: common keys.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
