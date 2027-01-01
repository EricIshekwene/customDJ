# ---------------------------------------------------------------- 7. proof and words
P.flat_file(
    "S_TOP",
    "work/flat.json",
    note="The layout was read on this picture of the standard T7. 94 of 121 pieces stop within 0.5 mm of an edge; the rest are round pieces with several rings, knobs beside a white line and the level windows, where the search takes the neighbour edge. On the 1,000 px top picture of the Premium itself (1.3 px per mm) 40 of 92 are within 0.5 mm and most of the others within 1.5; its printed marks agree with the standard T7 to 0.38 mm rms.",
)
HAND = "each mark left out once for the test"
P.camera_file(
    "P_HERO", "work/cam-1.json", note="three-quarter view of the Premium Edition; printed words matched by themselves, " + HAND
)
P.camera_file(
    "P_DECK",
    "work/cam-11.json",
    note="left deck of the Premium Edition from the front; printed words matched by themselves, " + HAND,
)
P.camera_file(
    "P_FRONT",
    "work/cam-PF.json",
    note="straight front view of the Premium Edition (upper half of the picture): case corners, feet, spindle tips by hand, "
    + HAND,
)
P.camera_file(
    "T_FRONT", "work/cam-TF.json", note="real photo, straight front, legs out: case corners, seams, feet by hand, " + HAND
)
P.camera_file(
    "S_FRONT", "work/cam-SF.json", note="straight front, legs folded: case corners, seams, spindle tips by hand, " + HAND
)
P.camera_file(
    "T_REAR",
    "work/cam-TR.json",
    note="real photo, straight rear, legs out: corners, seams, feet by hand, "
    + HAND
    + ". Over 1 mm: use it for looking, not for reading sizes",
)
P.gaps = [
    "Depth: every shop says 350 mm, but the case measures 316.4 mm on the top picture and 316.6 on the underside photo, both at 652 mm width. Nothing on the unit reaches 350. The model follows the measured depth.",
    "Height: published 90 mm. Measured 92.2 mm from the underside to the tip of the spindle with the legs folded, 127.2 mm with the legs out. The height of the case comes from six straight pictures that give 59.9 to 61.7 mm one by one.",
    "Andertons states 330 x 260 x 85 mm. That does not fit any picture and was not used.",
    "The layout of the top was read on the 3,000 px picture of the standard T7, because the straight top pictures of the Premium have 1,000 px or less. Printed marks and the plate were then compared on two Premium pictures: 0.38 mm rms, no control moved. Finish, gold parts, caps, thin slipmat and print were read on Premium pictures.",
    "Underside, rear sockets and the bare end corner were measured on photos of the standard T7; the straight rear picture of the Premium shows the same sockets at the same places. No picture of the underside of a Premium was found.",
    "Inside of the case: no inside picture or teardown was found (shops, reviews, forums and used listings were searched). Only the motor pulley with its belt under the lid and the fader board are seen. Walls, posts, motor and boards are not in the packet.",
    "Channel faders and crossfader: travel 45 mm is published; the slot in the plate measures 42.3 mm and the printed scale 37.5 mm. Which of them the cap really runs was not seen; the model uses the slot.",
    "Maker picture 93189_2 (high front view) is squeezed in height by about a third. No size was read on it.",
    "The straight rear pictures fit only to about 1.2 mm (the Premium one is stretched 1.5 % in height). Socket places come from the common solution of six pictures, about 0.7 mm.",
    "Slipmats: two felt mats and two thin ones are in the box; no thickness is published. Top of the disc over the deck: 14.8 mm on the Premium pictures (thin mat), 16.8 on the Thomann photo (thick mat). Mats, disc and label are split by estimate.",
    "Height of the keys: pads and deck keys were tried at many heights on two Premium pictures and fit between 1.0 and 1.75 mm; FX keys and keys on the gold plate are estimates.",
    "Thickness of the plates, strips and mats is not published and not seen from the side: estimates.",
    "Depth of the leg wells, screw holes, sockets and platter finger holes, and the hinge of the legs, are estimates from shading in one or two photos.",
    "Screws of the end panels are seen at an angle only: place good to 2 mm. Thread types are not known.",
    "Grooves of the gold knobs, dots and triangles of the platter: counted on part of the circle in pictures; the back half is taken as the same.",
    "The dots on the platter side are small triangles in truth. The test build draws them as round dots; model them as triangles as written in the piece.",
    "Bag, adapter and cables: no sizes are published; they are estimates from photos beside the unit. The USB cable is black and red on the maker picture, black and yellow with a used unit.",
    "Rating label: its frame is measured on the standard T7; the small text of the Premium label was not seen.",
    "Colours are read on maker pictures with studio light; the gold tone differs between pictures.",
]
P.brief = dict(
    summary="Two-channel controller with two 7 inch motor platters, 652 x 316 mm. Black brushed deck plates, a gold steel fader plate in the lower middle with three black caps that carry a gold line, gold rings on the filter, autoloop and browse knobs, gold lines on the FX paddles, eight lit pads per side, swing-out legs.",
    start_from="The DJControl Inpulse T7 build: same case, layout, platters and legs. Change to the Premium: gold fader plate with black print, gold knob rings, gold paddle lines and frames, caps with a gold line, PREMIUM EDITION print, thin slipmat with a red edge.",
    new_shapes=[
        "Gold fader plate 138.6 x 120.4 mm with a screw in each corner, two channel slots, a crossfader slot, three key openings and the curve switch.",
        "Fader caps: flat block 22 mm wide with both top edges cut off at a slant and a gold line over the top; the crossfader cap is the same one turned by 90 degrees. The tempo caps keep their white line.",
        "Knobs with a gold ring round a black cap (filter, autoloop, browse); the browse knob stands on a light ring.",
        "Motor platter: sloped side with rows of small bright triangles, disc with groove rings, label with a white cue line, long rounded spindle.",
        "Octagon lid beside each platter over the motor pulley.",
        "FX paddles: saddle lever with a gold line in a frame.",
        "Four slanted swing-out legs with a kinked foot and a grooved inner face; wells in the underside.",
        "Small keys with a lit white triangle in the lower right corner.",
    ],
)
P.play = [
    "Platter: turned by the motor while the deck plays; it cannot be switched off. The record on the felt slipmat is scratched by hand while the platter turns under it. White line on the label = marker.",
    "SHIFT + INSTRUMENTAL: slip mode. SHIFT + VOCAL: quantize. VOCAL and INSTRUMENTAL alone: play only that part.",
    "AUTOLOOP knob: press = loop on or off, turn = length. IN and OUT flash while the platter moves the start or end of the loop.",
    "BROWSER knob: turn = scroll, press = load. Its ring flashes red on beat 1 and blue on beats 2 to 4 in Serato, or shows the energy level in DJUCED.",
    "BEATMATCH GUIDE key (gold plate): switches the red arrows. TEMPO arrows beside the tempo fader say which way to move it; BEAT ALIGN arrows say which way to turn the platter; both off = matched.",
    "RANGE: span of the tempo fader; with SHIFT it locks the musical key.",
    "Pads: mode keys HOT CUE 1, LOOP 2, STEMS 3, SAMPLER 4; with SHIFT the modes 5 to 8.",
    "FX paddle: three positions, HOLD (stays on), middle (off), ON (on while held). Effect keys 1 2 3 choose the effect per deck, DEPTH sets its strength, minus and plus its length.",
    "Mixer: gain, high, mid, low, filter per channel; channel faders; crossfader with a curve switch of three positions: mix, scratch, crossfader off.",
    "Microphone knob ring: off without a signal, green with one, red when it is too loud. Level windows show both channels and the master.",
    "Four legs swing out of the underside and lift the unit by 35 mm.",
]
