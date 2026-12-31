# Midi Fighter 3D: build brief

A flat black box, 150 mm square, with 16 round Sanwa arcade buttons in clear rings that light up in any colour, four long clear bank keys at the rear, a silicone skin with three soft side buttons on each end, and four sloping corner feet.

Body 150 x 150 mm, top face 48.6 mm above the desk. Read `parts.json` for every piece, `assembly.json` for where each goes, `images.json` for reference pictures.

## Start from

Nothing measured before shares this case. The Midi Fighter Spectra uses the same Sanwa 24 mm buttons, but another case: one flat clear bottom, no sloping edges, no corner feet. Take over only arcade_ring, arcade_plunger and arcade_switch.

## New shapes

- arcade_ring: clear ring with eight blocks inside; it needs real refraction to look right.
- foot: a corner block with two upright inner and two sloping outer faces.
- skin: a rubber band round the case that stands 0.3 mm proud, with six domes in one piece.
- bank_key: clear bar with a long hollow, one of the four lit.

## Pieces

| piece | count | size (mm) | height | colour and finish | look at |
| --- | --- | --- | --- | --- | --- |
| Lower case (`bottom_case`) | 1 | 149.4 photo ±0.4 x 149.4 photo ±0.4 | 31.7 photo ±0.3 | #1c1c20; fine texture on the sloping edge, underside flat, smooth and glossy black | [WSIDE](https://cdn.shopify.com/s/files/1/0017/2972/files/Midi-Fighter-3D-White-Side_-DJ-TechTools.jpg?v=1691698586), [LOW](https://djtechtools.com/wp-content/uploads/2012/02/Midi_Fighter_3D.jpg), [STANDREAR](https://cdn.shopify.com/s/files/1/0017/2972/products/3D_stand_rear.png?v=1663342951) |
| Corner foot, moulded with the lower case (`foot`) | 4 | 17.2 photo ±0.7 x 17.2 photo ±0.7 | 12.05 photo ±0.4 | #1a1a1d; fine texture, satin; no rubber pad was seen | [LOW](https://djtechtools.com/wp-content/uploads/2012/02/Midi_Fighter_3D.jpg), [GOLD2](https://d16rm6ap8dyyo6.cloudfront.net/product_images/images/000/003/623/original/gold3d_2.jpg?1519244847), [GOLD1](https://d16rm6ap8dyyo6.cloudfront.net/product_images/images/000/003/622/original/gold3d_1.jpg?1519244843) |
| Silicone skin round the four sides (`skin`) | 1 | 150 photo ±0.4 x 150 photo ±0.4 | 27.85 photo ±0.3 | #17171a; matt, soft, a little dust shows on it | [WSIDE](https://cdn.shopify.com/s/files/1/0017/2972/files/Midi-Fighter-3D-White-Side_-DJ-TechTools.jpg?v=1691698586), [CORNER](https://djtechtools.com/wp-content/uploads/2012/02/MD_3D_Controller_DJ.jpg), [STANDREAR2](https://cdn.shopify.com/s/files/1/0017/2972/products/3D_stand_product_rear.png?v=1663342951) |
| Upper case: frame with the sloping upper edge (`top_case`) | 1 | 149.4 photo ±0.4 x 149.4 photo ±0.4 | 4.25 photo ±0.3 | #1e1d21; fine texture on the sloping edge, smooth upright band | [GOLD](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_wide_2000px-e1519329029859.jpg), [CORNER](https://djtechtools.com/wp-content/uploads/2012/02/MD_3D_Controller_DJ.jpg), [MACRO](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_Button_2000px.jpg) |
| Top plate with the button holes (`top_plate`) | 1 | 140 photo ±0.3 x 140 photo ±0.3 | 2 est ±1 | #252528; matt, smooth, no printing at all | [TOP](https://cdn.shopify.com/s/files/1/0017/2972/files/3D_black_top.jpg?v=1691698572), [GOLD](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_wide_2000px-e1519329029859.jpg), [CORNER](https://djtechtools.com/wp-content/uploads/2012/02/MD_3D_Controller_DJ.jpg) |
| Arcade button housing with the clear ring (`arcade_ring`) | 16 | 27.2 drw ±0.1 dia | 2.8 drw ±0.1 | #dfe5ec; polished, fully see-through; light bends in its curved edge | [MACRO](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_Button_2000px.jpg), [SANWA](https://cdn.shopify.com/s/files/1/0399/1689/6418/products/OBSF-24_54f4b26d-fdb2-48d4-839c-6c7cfeba24bf.png?v=1774754108), [CLOSE](https://djtechtools.com/wp-content/uploads/2012/02/Midi_fighter_3D_Close-Up.jpg) |
| Arcade button plunger (`arcade_plunger`) | 16 | 19.5 drw ±0.1 dia | 5.8 drw ±0.1 | #151316; glossy black, sharp reflections; gold mirror finish (#e0c27a) on the 2018 edition, white on the white edition | [MACRO](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_Button_2000px.jpg), [SANWA](https://cdn.shopify.com/s/files/1/0399/1689/6418/products/OBSF-24_54f4b26d-fdb2-48d4-839c-6c7cfeba24bf.png?v=1774754108), [TOP](https://cdn.shopify.com/s/files/1/0017/2972/files/3D_black_top.jpg?v=1691698572) |
| Switch block under the arcade button (`arcade_switch`) | 16 | 15 drw ±1.5 x 8 est ±2 | 13.8 drw ±0.3 | #1b1b1c; matt, hidden inside the case | [SANWA](https://cdn.shopify.com/s/files/1/0399/1689/6418/products/OBSF-24_54f4b26d-fdb2-48d4-839c-6c7cfeba24bf.png?v=1774754108), [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARDBACK](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/back.png) |
| RGB LED for the ring light (`rgb_led`) | 32 | 3.5 3p ±0.2 x 2.8 3p ±0.2 | 1.9 est ±0.3 | #e9e9e4; hidden; only its light is seen through the ring | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [CLOSE](https://djtechtools.com/wp-content/uploads/2012/02/Midi_fighter_3D_Close-Up.jpg) |
| Bank key, clear (`bank_key`) | 4 | 22 photo ±0.3 x 5.8 photo ±0.3 | 1.2 photo ±0.2 | #c9ced2; see-through, a little frosted | [TOP](https://cdn.shopify.com/s/files/1/0017/2972/files/3D_black_top.jpg?v=1691698572), [GOLD](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_wide_2000px-e1519329029859.jpg), [STANDING](https://djtechtools.com/wp-content/uploads/2012/04/Midi_Fighter_3D-4.jpg) |
| White LED under a bank key (`bank_led`) | 4 | 3.2 3p ±0.2 x 1.6 3p ±0.2 | 1.1 est ±0.3 | #eceade; hidden under the clear key | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [STANDING](https://djtechtools.com/wp-content/uploads/2012/04/Midi_Fighter_3D-4.jpg) |
| Tact switch under a bank key (`tact_switch`) | 4 | 6 3p ±0.1 x 6 3p ±0.1 | 4.3 est ±1 | #1a1a1a; matt, hidden | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png) |
| Side button: dome of the skin (`side_key`) | 6 | 12.3 photo ±0.6 dia | 0.85 photo ±0.15 | #17171a; matt like the skin, no sign on it, no light | [WSIDE](https://cdn.shopify.com/s/files/1/0017/2972/files/Midi-Fighter-3D-White-Side_-DJ-TechTools.jpg?v=1691698586), [CORNER](https://djtechtools.com/wp-content/uploads/2012/02/MD_3D_Controller_DJ.jpg), [STANDREAR2](https://cdn.shopify.com/s/files/1/0017/2972/products/3D_stand_product_rear.png?v=1663342951) |
| Tact switch behind a side button (`side_switch`) | 6 | 7.5 3p ±0.2 x 6.8 3p ±0.3 | 7.2 est ±0.8 | #1a1a1a; matt, hidden | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png) |
| Hard frame round the USB socket (`usb_frame`) | 1 | 16.4 photo ±0.3 x 15.7 photo ±0.3 | 3 photo ±0.8 | #1a1a1d; satin, a little smoother than the skin | [HEAD](https://djtechtools.com/wp-content/uploads/2018/02/mf3d_gold-header.jpg), [PRESS](https://djtechtools.com/wp-content/uploads/2012/02/Midi_Fighter_3D_press_color_usb.jpg), [GOLD2](https://d16rm6ap8dyyo6.cloudfront.net/product_images/images/000/003/623/original/gold3d_2.jpg?1519244847) |
| USB type B socket (`usb_b`) | 1 | 12 photo ±0.15 x 10.9 photo ±0.2 |  | #d5d2c6; bright metal front, dark inside, grey tongue; the shell looks pale gold on the gold edition | [HEAD](https://djtechtools.com/wp-content/uploads/2018/02/mf3d_gold-header.jpg), [GOLD2](https://d16rm6ap8dyyo6.cloudfront.net/product_images/images/000/003/623/original/gold3d_2.jpg?1519244847), [GOLD](https://djtechtools.com/wp-content/uploads/2018/02/MF3d_Gold_wide_2000px-e1519329029859.jpg) |
| Circuit board (`pcb`) | 1 | 136 3p ±0.2 x 135 3p ±0.2 | 1.6 est ±0.1 | #101418; solder lacquer, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [BOARDBACK](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/back.png) |
| Main chip ATmega32U4 (`chip_main`) | 1 | 10 3p ±0.1 x 10 3p ±0.1 | 1.1 est ±0.2 | #18181a; matt, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [SCHEMATIC](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/re-mf3d-schematic.pdf#page=1) |
| LED driver TLC59461 (`chip_led_driver`) | 3 | 9.7 3p ±0.1 x 4.4 3p ±0.1 | 1.1 est ±0.2 | #18181a; matt, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [SCHEMATIC](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/re-mf3d-schematic.pdf#page=1) |
| Key reader 74HC165 (`chip_key_reader`) | 3 | 5 3p ±0.1 x 4.4 3p ±0.1 | 1.1 est ±0.2 | #18181a; matt, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [SCHEMATIC](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/re-mf3d-schematic.pdf#page=1) |
| Turn sensor ITG-3200 (`chip_gyro`) | 1 | 4 3p ±0.1 x 4 3p ±0.1 | 0.9 est ±0.2 | #18181a; matt, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [SCHEMATIC](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/re-mf3d-schematic.pdf#page=1) |
| Tilt sensor MMA8453Q (`chip_motion`) | 2 | 3 3p ±0.1 x 3 3p ±0.1 | 0.9 est ±0.2 | #18181a; matt, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [SCHEMATIC](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/re-mf3d-schematic.pdf#page=1) |
| 16 MHz crystal (`chip_crystal`) | 1 | 11.4 3p ±0.1 x 4.7 3p ±0.1 | 4 est ±0.2 | #c8c8c4; matt, hidden inside the case | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png), [SCHEMATIC](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/re-mf3d-schematic.pdf#page=1) |
| Screw M3 for the circuit board (`screw_m3`) | 4 | 5.6 pub ±0.3 dia | 2.4 pub ±0.2 | #b9bbbd; bright, hidden | [KICAD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/PCB/re-mf3d.kicad_pcb), [BOARD](https://raw.githubusercontent.com/Zokhoi/mf3dre/master/img/front.png) |

## How each piece is built

- **Lower case**: Rounded box 149.4 x 149.4, corner radius 11.7, from 12.05 to 15.9 above the desk; slope the lower 2.25 mm in by 2.3 mm on every side. Trim the corners of the slope with the second body in within= so that the underside ends in a radius of 14. Let the wall behind the skin stand back to 146.8 and run it up to 43.75 above the desk; hollow it out. Cut the USB opening through the front wall and join the four feet to the underside.
- **Corner foot, moulded with the lower case**: Pull the side outline along the depth, and the same outline turned by 90 degrees along the width; keep the body both share. Round the sloping corner edge with radius 10.5 (the leaning outline in the list), the upright edge above it with 8.1. Fill the two inner angles under the case with radius 5.35. This drawing is the front right foot. Turn it by 90, 180 and 270 degrees for front left, rear left and rear right.
- **Silicone skin round the four sides**: Band 150 x 150, corner radius 12, 27.85 high, edges rounded by 0.35. Cut the window for the USB frame in the front wall: middle x 75, 30.1 above the desk. Put the six domes on the ends.
- **Upper case: frame with the sloping upper edge**: Rounded box 149.4 x 149.4, corner radius 11.7, 1.05 mm upright, then 45 degrees in by 3.25 mm. Cut the square opening 140.7 with corner radius 7.5 through it. Add a ledge 2 mm under the rim that carries the plate (est).
- **Top plate with the button holes**: Plate 140 x 140, corner radius 7.15; its top is the highest flat face, 48.6 above the desk. Sixteen round holes of 24 mm, pitch 30.0 both ways, first one at x 30, y 34.6. Four long openings 22.5 x 6.8 near the rear edge.
- **Arcade button housing with the clear ring**: Turn the ring profile. Use glass with refraction 1.58, not a grey plastic. Put the eight blocks inside it, 39 degrees wide, 45 degrees apart, the first 22.5 degrees off the axis. Add the round body 23.5 x 18.2 under the plate. Turn the finished button by 15 degrees counter-clockwise.
- **Arcade button plunger**: Turn the profile. Keep the groove sharp: it catches a thin line of light all round. Press travel 1 mm straight down.
- **Switch block under the arcade button**: Hidden: a plain block with two tabs is enough. The tabs pass through the board.
- **RGB LED for the ring light**: Two for each arcade button, 9 mm to the left and 9.5 mm to the right of its middle, on the board. In Blender let the ring itself glow, brighter at these two sides.
- **Bank key, clear**: Clear bar 22.0 x 5.8 that stands 1.2 mm over the plate; sink the hollow 0.9 mm deep. Lit key: white glow from inside; the other three: glass look. The lever plate under it is hidden.
- **White LED under a bank key**: One under each bank key; let the key glow instead of the LED.
- **Tact switch under a bank key**: Hidden: plain body with a round button.
- **Side button: dome of the skin**: Ball cap 12.3 mm wide and 0.85 mm high, joined to the skin. Three on each end: middles 20 mm apart, 29.8 above the desk.
- **Tact switch behind a side button**: Hidden: plain body; the round button points to the outside.
- **Hard frame round the USB socket**: Frame 16.4 x 15.7 with an opening 14.6 x 14.0, level with the skin. Leave 0.15 mm of dark gap to the skin.
- **USB type B socket**: Metal front 12.0 x 10.9 with the type B opening, cut corners up. Black inside, grey tongue 5.6 x 3.18, its middle 0.8 over the middle of the opening.
- **Circuit board**: Outline from the list, 1.6 thick, all parts on the upper side. Hidden: only needed for an exploded or cut view.
- **Main chip ATmega32U4**: Plain block on the board, one. Only needed for an exploded view.
- **LED driver TLC59461**: Plain block on the board, three. Only needed for an exploded view.
- **Key reader 74HC165**: Plain block on the board, three. Only needed for an exploded view.
- **Turn sensor ITG-3200**: Plain block on the board, one. Only needed for an exploded view.
- **Tilt sensor MMA8453Q**: Plain block on the board, two. Only needed for an exploded view.
- **16 MHz crystal**: Plain block on the board, one. Only needed for an exploded view.
- **Screw M3 for the circuit board**: Four in a 60 mm square through the board. Hidden.

## What each control does

- Arcade button: press 1 mm down, its clear ring lights up; the plunger stays black.
- Bank key: changes the bank; the key of the chosen bank is white, the other three are clear.
- Side button: press the soft dome toward the middle.
- Tilting and turning the whole unit sends movements.

## Leave blank

- Maker and partner logos (`brand_mark` zones).
