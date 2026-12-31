# RDM20 (Revision B): build brief

Small rotary DJ mixer: satin black end plates like a frame, a steep light grey face with four knobs, three toggles and two VU meters, a gently sloping light grey face with eleven knobs, bright bare strips between them, black grained shell behind and in front, sockets in a recess at the rear.

Body 300 x 237.9 mm, top face 143.45 mm above the desk at the rear. The top slopes toward the player: from y 0 to 69.47 it goes from 143.45 to 159.51 mm above the desk (-13.0 degrees); from y 69.47 to 99.63 it goes from 159.51 to 78.97 mm above the desk (69.5 degrees); from y 99.63 to 237.9 it goes from 78.97 to 53.77 mm above the desk (10.3 degrees). Every piece on it leans with it (`tilt_deg` in `assembly.json`), and its height counts square to the slope. The steep upper printed face with the two meters (`faces.upper` in `assembly.json`) leans 69.47 degrees toward the player; pieces and prints with `on: upper` lie on it at `uv`. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

ecler-warm2 for knobs with skirts, rodec-mx-modular for the two leaning faces.

## New shapes

- Fluted black knob on a polished skirt with an upright rim and a cone
- VU meter with a visible moving coil and a red jewel
- grained shell with a fold over the printed face

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| End plates and bottom, one bent sheet (`tray`) | 1 | 300 pub ±0.7 x 237.9 photo ±0.8 | 157.04 photo ±0.8 | #161618; smooth satin black powder coat | [SIDE](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Side.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| Rear wall and roof, one bent sheet with a coarse grain (`shell`) | 1 | 296.6 photo ±0.4 x 68.4 photo ±0.8 | 104 photo ±1 | #121213; powder coat with a coarse leather-like grain, half gloss: grains about 0.6 to 1.2 mm wide | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg), [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg) |
| Front wall with a coarse grain (`front_wall`) | 1 | 296.6 photo ±0.4 x 1.5 est ±0.5 | 48.3 photo ±0.8 | #121213; same coarse grain as the rear shell, half gloss | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S1](https://45rpm.ch/content/images/2023/03/RDM20_Rev.B_Web_2.jpg) |
| Upper printed face (`upper_face`) | 1 | 296.4 photo ±0.4 x 74.5 photo ±0.4 | 2 est ±0.7 | #d6d6d4; light grey satin paint with black print | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [BON1](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/01_Varia_Instruments_RDM20_Revision_B-55691.jpg) |
| Lower printed face (cover plate of the sloping part) (`lower_face`) | 1 | 296.4 photo ±0.4 x 131.43 photo ±0.5 | 2 est ±0.7 | #d6d6d4; light grey satin paint with black print | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S2](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_scene_2_full.jpg) |
| Bright strip at the upper end of the upper face (`strip_top`) | 1 | 296.4 photo ±0.4 x 7.9 photo ±0.4 | 0.3 est ±0.3 | #c9cacc; bare metal with fine lines along the width, like a brushed or finely turned profile; white where it mirrors the light, darker toward the right in the front photo | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S1](https://45rpm.ch/content/images/2023/03/RDM20_Rev.B_Web_2.jpg) |
| Bright strip where both faces meet (`strip_mid`) | 1 | 296.4 photo ±0.4 x 8.6 photo ±0.4 | 0.3 est ±0.3 | #c9cacc; bare metal with fine lines along the width, like a brushed or finely turned profile; white where it mirrors the light, darker toward the right in the front photo | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S1](https://45rpm.ch/content/images/2023/03/RDM20_Rev.B_Web_2.jpg) |
| Bright strip at the front end of the lower face (`strip_front`) | 1 | 296.4 photo ±0.4 x 8.4 photo ±0.4 | 0.3 est ±0.3 | #c9cacc; bare metal with fine lines along the width, like a brushed or finely turned profile; white where it mirrors the light, darker toward the right in the front photo | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S1](https://45rpm.ch/content/images/2023/03/RDM20_Rev.B_Web_2.jpg) |
| Foot (`foot`) | 4 | 8 est ±2 dia | 3.3 photo ±0.6 | #0d0d0e; matt | [SIDE](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Side.jpg), [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg) |
| Large knob: fluted black body on a bright aluminium skirt (`knob_big`) | 5 | 36.7 photo ±0.3 dia | 16.6 photo ±0.6 | #17171a; body satin black with upright flutes; skirt polished aluminium with a turned shine; disc in the top spun aluminium with a sunburst | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [KN33](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2021/03/33_Varia-Instruments_RDM40-1024x614.jpg), [KN30](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2021/03/30_Varia-Instruments_RDM40-1024x614.jpg) |
| Small knob: fluted black body on a bright aluminium skirt (`knob_small`) | 10 | 23.7 photo ±0.3 dia | 16 photo ±0.6 | #17171a; body satin black with upright flutes; skirt polished aluminium with a turned shine; disc in the top spun aluminium with a sunburst | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [KN33](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2021/03/33_Varia-Instruments_RDM40-1024x614.jpg), [KN30](https://cdn-image.bonedo.de/wp-media-folder-bonedo//var/www/html/web/app/uploads/2021/03/30_Varia-Instruments_RDM40-1024x614.jpg) |
| VU meter with a square black frame (`vu_meter`) | 2 | 35.2 photo ±0.3 x 35.2 photo ±0.3 | 7 photo ±1.2 | #141416; satin black frame; clear flat window | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S1](https://45rpm.ch/content/images/2023/03/RDM20_Rev.B_Web_2.jpg) |
| Socket cap screw in the corner of a meter (`screw_vu`) | 8 | 4.6 photo ±0.4 dia | 2 est ±1 | #1b1b1e; satin black, hexagon socket | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg) |
| Toggle switch with its nut (`toggle`) | 3 | 11.7 photo ±0.4 dia | 14.5 photo ±1.5 | #cfd1d4; polished | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [SIDE](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Side.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg) |
| Headphone jack 6.35 mm with nut and washer (`jack_front`) | 1 | 16 photo ±0.4 dia | 6 photo ±1.5 | #d6d2ca; bright nickel | [FRONT](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Front.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [S1](https://45rpm.ch/content/images/2023/03/RDM20_Rev.B_Web_2.jpg) |
| Plate with the sockets, set back in a recess (`socket_plate`) | 1 | 296.4 photo ±0.5 x 2 est ±0.7 | 48.5 photo ±1 | #b9b3a9; brushed along the width | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg) |
| Printed ledge below the sockets (`rear_ledge`) | 1 | 296 photo ±0.5 x 12.5 photo ±1.5 | 1.5 est ±0.5 | #c2beb6; brushed, words printed in black; nearly level, so it can be read from above | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg) |
| Name plate (`name_plate`) | 1 | 100 photo ±0.4 x 80.8 photo ±0.5 | 1.5 est ±0.5 | #b6b6b6; matt silver-white, black print; model, revision, serial number, power and voltage mark are stamped by hand and stay colourless | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg), [BON3](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/03_Varia_Instruments_RDM20_Revision_B-55673-1024x602.jpg) |
| Black socket cap screw (`screw_m3`) | 13 | 5.5 photo ±0.2 dia | 3 est ±0.2 | #1a1a1c; satin black, hexagon socket | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| Sunk Torx screw in the end plates (`screw_torx`) | 6 | 5.6 photo ±0.2 dia | 1.8 est ±0.3 | #26241f; satin black with a brown tone, six-lobe socket | [SIDE](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Side.jpg), [ISOF](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricFront.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| Mains inlet with switch and fuse drawer (`mains_module`) | 1 | 47.4 photo ±0.3 x 28.4 photo ±0.3 | 3 photo ±1 | #141416; satin | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg), [BON3](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/03_Varia_Instruments_RDM20_Revision_B-55673-1024x602.jpg) |
| XLR socket, male, HOUSE output (`xlr_male`) | 2 | 21.7 est ±0.4 dia | 2.7 est ±0.3 | #b7b2a8; satin nickel, sandy face, bright rim | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| RCA socket, gold, black washer (upper row) (`rca_black`) | 7 | 14.9 photo ±0.4 dia | 13.8 photo ±1.5 | #d9a63c; polished gold | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| RCA socket, gold, red washer (lower row) (`rca_red`) | 7 | 14.9 photo ±0.4 dia | 13.8 photo ±1.5 | #d9a63c; polished gold | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| BOOTH output jack 6.35 mm with nut (`jack_booth`) | 2 | 13.6 photo ±0.6 dia | 6 photo ±2 | #cfcdc8; bright nickel | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |
| Ground socket (`ground_socket`) | 2 | 9.4 photo ±0.5 dia | 13 photo ±1.5 | #c6c3bc; bright nickel, fine cross knurl on the rear half | [REAR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_Rear.jpg), [BON4](https://cdn-image.bonedo.de/wp-media-folder-bonedo/DJ_B/Test/NEWS_Varia_Instruments_RDM20_Revision_B/Bilder/04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg), [ISOR](https://www.varia-instruments.com/images/rdm20/revb/RDM20_B_HiRes_IsometricRear.jpg) |

## How each piece is built

- **End plates and bottom, one bent sheet**: Cut the outline, round the corners, bend it to the bottom with an outer radius of 2.8 mm.
- **Rear wall and roof, one bent sheet with a coarse grain**: Bend the outline, give it a leather-like bump of about 0.15 mm depth, no colour change.
- **Front wall with a coarse grain**: Plate between the end plates, set back 0.9 mm behind their front edges.
- **Upper printed face**: Flat plate leaning back 20.5 degrees from upright; the paint ends at the bright strips.
- **Lower printed face (cover plate of the sloping part)**: Flat plate, slope 10.3 degrees; the paint ends at the bright strips.
- **Bright strip at the upper end of the upper face**: Bare band beside the paint; a dark hairline separates both.
- **Bright strip where both faces meet**: Bare band beside the paint; a dark hairline separates both.
- **Bright strip at the front end of the lower face**: Bare band beside the paint; a dark hairline separates both.
- **Foot**: Low round foot.
- **Large knob: fluted black body on a bright aluminium skirt**: Turn the skirt, set the fluted body on it, sink the bright disc. Print the triangle on the cone of the skirt. Everything turns together.
- **Small knob: fluted black body on a bright aluminium skirt**: Turn the skirt, set the fluted body on it, sink the bright disc. Print the triangle on the cone of the skirt. Everything turns together.
- **VU meter with a square black frame**: Square frame, raised ring, sunk white dial, needle, bridge and lower cover, clear disc on top.
- **Socket cap screw in the corner of a meter**: Cylinder with a hexagon socket.
- **Toggle switch with its nut**: Washer, six-sided nut, threaded bush, tilted lever with a round end.
- **Headphone jack 6.35 mm with nut and washer**: Washer, six-sided nut, threaded bush, dark bore.
- **Plate with the sockets, set back in a recess**: Flat plate at the bottom of the recess.
- **Printed ledge below the sockets**: Bright strip on the bottom of the recess with the names of the sockets.
- **Name plate**: Rounded plate held by four socket cap screws.
- **Black socket cap screw**: Cylinder head with a hexagon socket.
- **Sunk Torx screw in the end plates**: Sunk head, almost level with the plate.
- **Mains inlet with switch and fuse drawer**: Frame, rocker, drawer, inlet with three flat pins.
- **XLR socket, male, HOUSE output**: Ring with a rounded outer edge, black insert, three gold pins; a small notch at the upper right of the opening.
- **RCA socket, gold, black washer (upper row)**: Washer, nut, stepped sleeve, white insulator.
- **RCA socket, gold, red washer (lower row)**: Washer, nut, stepped sleeve, white insulator.
- **BOOTH output jack 6.35 mm with nut**: Washer, six-sided nut, bush with a dark bore.
- **Ground socket**: Knurled ring, smooth front ring, dark bore with a slotted spring inside.

## What each control does

- CH A and CH B: level of each channel.
- Channel isolators BASS, MID, TREBLE: from silence to +9 dB; straight up is neutral.
- Master isolator: the same for the sum, steeper.
- Input switches: phono or one of two line inputs.
- PFL: channel A or B to the headphones; PFL MIX fades between cue and master.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
