# Maschine MK3: build brief

A flat black metal wedge, 320 mm wide, 41 mm high at the rear and 22 mm at the front, its whole top one plate that leans 3.8 degrees to the player. Rear right: a mirror-black glass, open to the rear edge, with two colour screens and eight milky keys over them; under it eight slim fluted knobs. Right: sixteen large milky pads that glow in any colour. Left: columns of flat black keys whose words light up, one wide fluted encoder with four light dots, a sunk touch strip with 25 light dots, eight small group pads. All sockets, three small knobs and the round power key are in the rear wall.

Body 320 x 291.76 mm, top face 41.45 mm above the desk at the rear. The top slopes toward the player: from y 0 to 291.76 it goes from 41.45 to 22.07 mm above the desk (3.8 degrees). Every piece on it leans with it (`tilt_deg` in `assembly.json`), and its height counts square to the slope. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

The packet of the Maschine Mikro MK3 shares pads, keys, strip and encoder; compare before you model them twice. Older Maschine units have other pads and knobs: do not reuse them.

## New shapes

- Rounded pad 32.05 mm with a soft edge, light from below.
- Black key with light-through words.
- Slim knob with 24 round grooves that run through the chamfer, on a cone collar in a round opening.
- Encoder cap with a hollow top, thin rim and 43 grooves.
- Sunk touch strip with flat end ramps.
- Glass panel with eight key openings, open at the rear edge.
- Rear wall that leans with the plate.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Top plate (`top_cover`) | 1 | 320 drw ±0.3 x 291.76 drw ±0.3 | 1.6 est ±0.4 | #232428; satin paint with a very fine even grain; soft wide reflections | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg), [DRAW](https://www.native-instruments.com/fileadmin/ni_media/downloads/manuals/maschine_276/MASCHINE_MK3_2.7.6_0518_Getting_Started_French.pdf#page=168), [OBR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642041.jpg) |
| Case walls (`case_walls`) | 1 | 322.4 photo ±0.4 x 294.1 photo ±0.5 | 38.9 photo ±0.3 | #26282d; satin paint, very fine grain; in light that grazes it the walls shine grey-blue (#636a74 in OBR) | [OBR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642041.jpg), [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [LEC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12556151.jpg) |
| Bottom plate (`bottom_plate`) | 1 | 318.1 photo ±0.3 x 290.8 photo ±0.4 | 1.2 est ±0.4 | #1b1b1e; 2017 to 2019: black, brushed across the width, silky shine; later units: matt black paint with a coarse fine-dotted grain | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642076.jpg), [YBOT](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-17878290128854pvzmpp118567.jpg), [UBOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101096/20261127_130635.jpg) |
| Rubber foot (`foot`) | 4 | 29.8 photo ±0.4 x 22.6 photo ±0.4 | 2.55 photo ±0.3 | #19191b; matt | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642076.jpg), [B80](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2017/10/ni_maschine_mk3_IMG_7480-1024x614.jpg), [UBOT](https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101096/20261127_130635.jpg) |
| Screw of the bottom plate (`bottom_screw`) | 12 | 5.35 photo ±0.2 dia | 0.9 est ±0.3 | #17171a; satin black; bare metal glints in used slots | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642076.jpg), [LAB1](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-17878290130171im078l118567.jpg), [GCB](https://media.guitarcenter.com/is/image/MMGS7/L92346000000000-01-2000x2000.jpg) |
| Type label (`type_label`) | 1 | 98.1 photo ±0.3 x 47 photo ±0.3 | 0.12 est ±0.05 | #0d0d0f; glossy | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642076.jpg), [LAB1](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-17878290130171im078l118567.jpg), [LAB2](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/34d8e2b2484dc352c38cc5926de6bfed14a7d94c91c44aaafe61901742bf3188/i-img1080x1080-17852066919226cc7zjl9817.jpg) |
| Round seal over one screw (`round_sticker`) | 1 | 18 photo ±0.4 dia | 0.1 est ±0.05 | #0d0d0f; glossy black, white words | [BOT](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642076.jpg), [YBOT](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-17878290128854pvzmpp118567.jpg), [LAB1](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-17878290130171im078l118567.jpg) |
| Security slot (`security_slot`) | 1 | 6.9 photo ±0.2 x 3 photo ±0.15 | 0 est ±0.1 | #0b0b0c; dark | [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [LEC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12556151.jpg), [YL](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/34d8e2b2484dc352c38cc5926de6bfed14a7d94c91c44aaafe61901742bf3188/i-img1200x1200-17852066918849aplxhp9817.jpg) |
| Performance pad (`pad`) | 16 | 32.05 photo ±0.08 x 32.05 photo ±0.1 | 2.15 photo ±0.2 | #dbe5ea; matt, very smooth; takes dust and lint; old pads turn yellow | [YPAD](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0209/user/7d2219602b0f51fbc799cf8bedda19d59d8342b9a96eb83020412ee4a6980b47/i-img756x756-17904815161594fn0s1a34.jpg), [PDC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642061.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg) |
| Group key A to H (`group_pad`) | 8 | 24.4 photo ±0.1 x 14.3 photo ±0.1 | 2.2 photo ±0.15 | #cfdbe3; matt, smooth | [PDC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642061.jpg), [G1](https://www.native-instruments.com/cdn/shop/files/MASCHINE_overview_04_gallery_01_n.png?v=1772644554&width=1400), [G5](https://www.native-instruments.com/cdn/shop/files/MASCHINE_overview_04_gallery_05_n.png?v=1772644559&width=1400) |
| Button 1 to 8 over the screens (`soft_key`) | 8 | 24 photo ±0.15 x 8 photo ±0.15 | 2.9 photo ±0.3 | #c6d3dc; smooth, half matt; old keys turn yellow | [YSCR](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0209/user/7d2219602b0f51fbc799cf8bedda19d59d8342b9a96eb83020412ee4a6980b47/i-img756x756-17904815582336l99aee124398.jpg), [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [RAB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642036.jpg) |
| Small key (`key_small`) | 21 | 24.2 photo ±0.1 x 8.16 photo ±0.1 | 1.96 photo ±0.15 | #1f1f23; satin, very fine grain, a trace lighter and smoother than the plate | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg), [G5](https://www.native-instruments.com/cdn/shop/files/MASCHINE_overview_04_gallery_05_n.png?v=1772644559&width=1400) |
| Large key (`key_large`) | 16 | 24.2 photo ±0.1 x 14.16 photo ±0.1 | 1.96 photo ±0.15 | #1f1f23; satin, very fine grain, a trace lighter and smoother than the plate | [PDC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642061.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg), [B82](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2017/10/ni_maschine_mk3_IMG_7482-1024x614.jpg) |
| NOTE REPEAT key (`key_repeat`) | 1 | 24.2 photo ±0.1 x 20.16 photo ±0.1 | 1.96 photo ±0.15 | #1f1f23; satin, very fine grain, a trace lighter and smoother than the plate | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [OBL](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642046.jpg) |
| Wide key over the pads (`key_wide`) | 4 | 32.2 photo ±0.1 x 8.16 photo ±0.1 | 1.96 photo ±0.15 | #1f1f23; satin, very fine grain, a trace lighter and smoother than the plate | [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg), [OBR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642041.jpg), [RAB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642036.jpg) |
| Smart Strip (`touch_strip`) | 1 | 107.2 photo ±0.3 x 13 photo ±0.2 | 1.6 est ±0.4 | #232428; same fine satin grain as the plate | [PDC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642061.jpg), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [NSTRIP](https://www.native-instruments.com/cdn/shop/files/MASCHINE_whats_new_06_smart_strip_for_new_ways_to_play.png?v=1779815943&width=3840) |
| Light of the Smart Strip (`strip_light`) | 25 | 1.05 photo ±0.1 dia | 0.6 est ±0.4 | #3a1214; off it is a black hole | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [PDC](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642061.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg) |
| Display knob, endless and touch sensitive (`knob`) | 8 | 11.4 photo ±0.1 dia | 16.11 photo ±0.1 | #1d1d20; satin, even fine grain; lower ends of the grooves catch the light as a ring of bright dots | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [RAB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642036.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg) |
| 4-D encoder: turn, push, four ways (`encoder`) | 1 | 20.8 photo ±0.12 dia | 13.9 photo ±0.12 | #1d1d20; satin, fine grain; the hollow top looks a little lighter (#3a393e in OFF) | [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [G3](https://www.native-instruments.com/cdn/shop/files/MASCHINE_overview_04_gallery_03_n.png?v=1772644555&width=1400), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg) |
| Direction light of the encoder (`encoder_light`) | 4 | 1.05 photo ±0.2 dia | 0.6 est ±0.4 | #2a3036; off it is a dark hole | [G3](https://www.native-instruments.com/cdn/shop/files/MASCHINE_overview_04_gallery_03_n.png?v=1772644555&width=1400), [KNB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642056.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg) |
| Glass over screens and Buttons (`glass`) | 1 | 235.7 photo ±0.3 x 95.3 photo ±0.5 | 1.5 photo ±0.2 | #0a0a0c; high gloss: sharp mirror images of the knobs and keys | [RAB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642036.jpg), [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg) |
| Colour screen 480 x 272 (`display`) | 2 | 94.7 photo ±0.3 x 53.9 photo ±0.3 | 0.3 est ±0.1 | #6c7078; off: dark grey, clearly lighter than the glass round it (#767a81 in studio light) | [NSCR](https://docs.native-instruments.com/online-guides/maschine-mk3-manual/en/image/uuid-c43c5be0-a4b6-e92e-e907-6f114bacdc11.jpg), [TOP](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642071.jpg), [AFD](https://medias.audiofanzine.com/images/normal/1919319.jpg) |
| 6.35 mm jack socket (`jack`) | 7 | 8 photo ±0.15 dia | 0 photo ±0.2 | #c9cacb; bright metal ring, black inside | [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg), [AFR](https://medias.audiofanzine.com/images/normal/native-instruments-maschine-mk3-7038428.jpeg) |
| MIDI socket, 5-pin DIN (`midi`) | 2 | 14 photo ±0.2 dia | -3 photo ±0.7 | #2c2e33; satin; the walls of the deep opening shine in side light | [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [AFR](https://medias.audiofanzine.com/images/normal/native-instruments-maschine-mk3-7038428.jpeg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg) |
| USB type B socket (`usb_b`) | 1 | 9.9 photo ±0.4 x 8.6 photo ±0.4 | -4.5 photo ±1.5 | #d4512f; satin orange, bright metal edge | [AFR](https://medias.audiofanzine.com/images/normal/native-instruments-maschine-mk3-7038428.jpeg), [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg) |
| Power socket 15 V (`dc_jack`) | 1 | 9.7 photo ±0.2 x 11.6 photo ±0.2 | 0 photo ±0.2 | #17181a; satin black, bright pin | [AFR](https://medias.audiofanzine.com/images/normal/native-instruments-maschine-mk3-7038428.jpeg), [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg) |
| Power key (`power_key`) | 1 | 11.35 photo ±0.15 dia | 3 photo ±0.8 | #212226; satin | [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [AFR](https://medias.audiofanzine.com/images/normal/native-instruments-maschine-mk3-7038428.jpeg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg) |
| Rear level knob (`rear_knob`) | 3 | 7.9 photo ±0.15 dia | 7.2 photo ±0.3 | #1f2023; satin, fine grain | [RAB](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642036.jpg), [RLA](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642051.jpg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg) |
| Pad sensor sheet (inside) (`sensor_sheet`) | 1 | 140 photo ±3 x 140 photo ±3 | 0.5 est ±0.3 | #121214; matt black on clear film | [SENS](https://cdn11.bigcommerce.com/s-dl6a9h3u/images/stencil/1280x1280/products/2014/4850/NI-MK3-PADSENS__47625.1648047758.jpg?c=2), [SENS2](https://cdn11.bigcommerce.com/s-dl6a9h3u/images/stencil/1280x1280/products/2014/3856/IMG_20200430_155824__79666.1588643435.jpg?c=2) |
| Power supply from the box (`power_supply`) | 1 | 43 est ±6 x 75 est ±8 | 32 est ±6 | #141416; satin black | [PSU](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0208/user/148b4aa9aa4ce764c7a994534e734ca60077297821fc662b8117b39e17482ca0/i-img1200x1200-178782901222572qw3hn118567.jpg), [REAR](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/12642081.jpg) |
| USB cable from the box (`usb_cable`) | 1 | 4.5 est ±0.8 dia |  | #141416; satin black | [CABLE](https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0207/user/34d8e2b2484dc352c38cc5926de6bfed14a7d94c91c44aaafe61901742bf3188/i-img1200x1200-17852066897675tz9unp9817.jpg), [OFF](https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/16954895.jpg) |

## How each piece is built

- **Top plate**: Plate 320 x 292.4 mm (measured on the plate), leaning 3.8 degrees; join it with case_walls and round the outer edge by 0.25 mm. Cut the openings from assembly.json; break their edges by 0.1 mm. Material: near black with a trace of blue, metallic 0, roughness 0.55, fine noise bump (grain about 0.15 mm); in studio light it reads #2b2e34, in dim light #1b1b1f.
- **Case walls**: Wedge from the end outline (v, n): (0.1, 0), (0.3, -39.0), (293.14, -19.5), (292.46, 0), turned by 3.8 degrees; end walls lean out by 1.1 to 1.3 mm at the rear and 0.3 to 0.5 mm at the front. Hollow with 1.6 mm walls, open below; cut the openings of the rear wall and the slot; round the upright edges by 0.35 mm.
- **Bottom plate**: Sheet 318.1 x 290.8 x 1.2 mm, corner radius 1, 0.25 mm gap to the walls. Brushed look: anisotropic, lines along the width, roughness 0.35; for a late unit paint with a fine bump instead.
- **Rubber foot**: Block 29.8 x 22.6 x 2.55 mm, lower edges bevelled by 1.2 mm, groove 0.8 mm wide in the middle.
- **Screw of the bottom plate**: Head 5.35 mm in a dish of 6.3 mm; cross slot.
- **Type label**: Sheet 98.1 x 47.0; print from bottom_panel.prints; plain bars where a number or a bar code stands.
- **Round seal over one screw**: Disc 18 mm on the plate, over the inner screw at x 128.4.
- **Security slot**: Opening 6.9 x 3.0 mm with 0.4 mm corners, parallel to the desk; dark pocket behind it.
- **Performance pad**: Rounded box 32.05 x 32.05, corner radius 0.75, top 2.15 mm above the plate, top edge rounded by 0.35 mm. Subsurface or a mix of diffuse and translucent, white with a blue trace; lamp under the middle: the lit pad is brightest in the middle and falls to about 85 % at the rim. A thin coloured glow lies in the gap round a lit pad.
- **Group key A to H**: Rounded box 24.4 x 14.3, corner radius 0.76, 2.2 mm high, edge rounded by 0.35 mm; same shader as the pads.
- **Button 1 to 8 over the screens**: Rounded box 24.0 x 8.0, corner radius 0.8, top 2.9 mm above the plate, edge rounded by 0.3 mm; the opening is cut in the glass.
- **Small key**: Rounded box 24.2 x 8.16, corner radius 0.8, top 1.96 mm above the plate, top edge rounded by 0.2 mm. Words as flush windows in the lacquer: emissive when lit, grey-blue when off.
- **Large key**: Rounded box 24.2 x 14.16, corner radius 0.8, top 1.96 mm above the plate, top edge rounded by 0.2 mm. Words as flush windows in the lacquer: emissive when lit, grey-blue when off.
- **NOTE REPEAT key**: Rounded box 24.2 x 20.16, corner radius 0.8, top 1.96 mm above the plate, top edge rounded by 0.2 mm. Words as flush windows in the lacquer: emissive when lit, grey-blue when off.
- **Wide key over the pads**: Rounded box 32.2 x 8.16, corner radius 0.8, top 1.96 mm above the plate, top edge rounded by 0.2 mm. Words as flush windows in the lacquer: emissive when lit, grey-blue when off.
- **Smart Strip**: Sink a field 107.2 x 13.0 mm into the plate; floor 98.6 x 11.8 mm; ends as flat ramps 4.2 mm long, long sides steep. Same paint as the plate.
- **Light of the Smart Strip**: Hole 1.05 mm through the plate; emissive disc 0.3 mm below the surface.
- **Display knob, endless and touch sensitive**: Turn the outline (radius, height): 7.4 at 0.06, 5.85 at 1.45, 5.66 at 3, 5.56 at 8, 5.44 at 14, 5.42 at 15.28, 4.59 at 16.11. 24 round grooves 0.75 wide and 0.38 deep from 8.15 mm up through the chamfer; lower ends round. Plastic, roughness 0.4, fine bump.
- **4-D encoder: turn, push, four ways**: Turn the outline (radius, height): 12.4 at -0.14, 10.5 at 1.27, 10.37 at 4, 10.24 at 10, 10.2 at 12.99, rim 9.29 at 13.9, then inside down to 6.67 at 13.33 and flat. 43 round grooves 0.75 wide and 0.27 deep from 5.87 mm up through the chamfer.
- **Direction light of the encoder**: Hole 1.05 mm; emissive disc 0.3 mm below the surface.
- **Glass over screens and Buttons**: Clear sheet 0.8 mm (roughness 0.02) over a black layer with two windows; both with the eight key openings. Leave the rear edge open: it is seen from behind as a thin line that lights up behind lit keys.
- **Colour screen 480 x 272**: Emissive picture 480 x 272 at 94.7 x 53.9 mm, 1.3 mm below the glass face; off: grey #1a1b1f to #6c7078 by the light on it.
- **6.35 mm jack socket**: Opening 10.5 mm in the wall; metal ring 8.0 / 7.2 mm flush in it; black between and inside.
- **MIDI socket, 5-pin DIN**: Round opening 17.3 mm; ring 14.0 mm and insert 11.8 mm at 3 mm depth; five keyhole slots on the lower half, notch at the top.
- **USB type B socket**: Opening 13.4 x 12.2 mm; behind it at about 4.5 mm the socket with an orange tongue.
- **Power socket 15 V**: Block 9.5 x 11.4 flush in the wall; hole 6.6 mm, its middle 1.15 mm above the middle of the block; pin 2.1 mm.
- **Power key**: Cap 11.35 mm in an opening of 12.5 mm; dish 15.3 mm wide round it; 3 mm out when off, flush when on.
- **Rear level knob**: Cap 7.9 to 7.8 mm, 7.2 mm out, end edge rounded by 0.45 mm; block 1.3 mm wide at the rim as pointer. The pointer in the pictures stands at about 7 o'clock seen from the rear (all three turned down).
- **Pad sensor sheet (inside)**: Hidden under the pads; only needed for a cut-away view.
- **Power supply from the box**: Not part of the unit; plug end 5.5 mm, plus inside.
- **USB cable from the box**: Type A to type B with a ferrite core; draw as long as the scene needs.

## What each control does

- Pads 1 to 16: play the sounds of a group, notes, chords or steps; with SHIFT the printed function (Undo, Redo and so on).
- PAD MODE, KEYBOARD, CHORDS, STEP: what the pads do.
- SCENE, PATTERN, EVENTS, VARIATION, DUPLICATE, SELECT, SOLO, MUTE: hold or press for that mode; pin it with Button 1.
- Group keys A to H: choose a group.
- Buttons 1 to 8 and Knobs 1 to 8: what the screens show above and below them.
- CHANNEL, PLUG-IN, ARRANGER, MIXER, BROWSER, SAMPLING, FILE, SETTINGS, AUTO, MACRO: pages of the control section; arrow keys: page left and right.
- 4-D encoder: turn to scroll or set, push to confirm, tilt four ways to move; the lit dots show the ways.
- VOLUME, SWING, TEMPO: give the encoder that job.
- NOTE REPEAT / Arp, LOCK / Ext Lock: play tools.
- Smart Strip with PITCH, MOD, PERFORM, NOTES: bend, modulate, effect, strum.
- RESTART, ERASE, TAP, FOLLOW, PLAY, REC, STOP, SHIFT: transport.
- Rear knobs: headphone level, line level, microphone gain. Power key: stands out when off.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
