# spares, gaps, brief, play
SHOPP = "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-mc6000-spare-parts-dn-mc6000/"
C = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
P.spare("side_cover", "941404005120P", C + "380835/116264/941404005120P__34818.1647960592.jpg", SHOPP, "side cover, outside")
P.spare("rack_bracket", "941404005160P", C + "380836/112159/side-rack-denon-part-2__35195.1544686735.jpg", SHOPP, "rack bracket")
P.spare(
    "knob_black",
    "412510031005P",
    C + "380581/112116/knob-eq-mid-low-etc-denon-part-2__48787.1544686701.jpg",
    SHOPP,
    "black knob; the DN-X1700 uses the same one",
)
P.spare(
    "knob_grey",
    "941412005100P",
    C + "380894/112192/knob-miclevel-phones-filter-denon-part-2__09506.1544686751.jpg",
    SHOPP,
    "grey knob",
)
P.spare(
    "fader_cap",
    "00D9587013401",
    C + "381064/112258/knob-fader-channel-cross-denon-part-6__03606.1544686784.jpg",
    SHOPP,
    "fader cap",
)
P.gaps = [
    "Bottom: no picture of the underside was found (looked in shops, reviews, forums, used offers, the makers' pages and video stills). Floor fields, vents, stand-offs and the front-to-back place of the feet come from the small exploded view and carry 2.5 to 8 mm; the label (86 x 209 mm in the parts list) has no known place and is left off.",
    "Inside: no photo of an opened unit was found. The exploded view shows the inner frame, boards and wires; only the frame is given as a flat dark sheet, because its key guides are not measured.",
    "Two prints exist. The maker's studio pictures show an early unit: rear wall without white name bars, SYNC and MASTER side by side, other order of the partner marks, no white AUX and USB tags. The manual and every photo of a unit that was sold agree with each other and are used here.",
    "Colours of the lit keys are read off the maker's studio pictures and are paler than in life; brightness is not measured.",
    "Depth of the flame recesses and dimples of the jog wheel, step height of the pitch cap and all heights behind the panel are estimates with a reason.",
    "Material of the side covers and of the silver ring in the jog plate is not stated anywhere.",
    "The power supply in the box was seen on one owner photo only; its size is an estimate.",
    "Security slot and padlock sign: the manual draws them about 8 mm lower than the review photo and an owner photo show them; the photos are used.",
    "Height of the milky keys: 2.0 mm in the front and in the rear drawing (used). On the review photo of a sold unit the big CUE and PLAY keys read 2.0 mm and the CUE 1 to 4 keys about 1.4 mm, within 0.5 mm. The maker's studio pictures gave less (0.4 to 0.7 mm, within 0.6 mm).",
]
P.brief = dict(
    summary="A flat black four-channel controller, 460 x 255 x 50 mm without its knobs: a bent steel tray with a steel top panel, champagne silver covers with six deep pockets at both ends, two 103 mm jog wheels with flame-shaped recesses and a silver ring, a full mixer in the middle, milky blue-grey rubber keys with dark letters, and a rear wall with white name bars.",
    start_from="DN-X1700 (same knob 412510031005P, same maker's print and rear bars). Case, keys and caps are new.",
    new_shapes=[
        "jog wheel with 8 flame recesses and 8 pairs of dimples on a leaning rim",
        "side cover with six drafted pockets",
        "roof-shaped pitch cap",
        "blade knob made of a round body and two hollow sides",
        "keys LOAD and BACK with a hollow side round the encoder",
    ],
)
P.play = [
    "DECK CHG.: switches a side between deck A and C (left) or B and D (right); the key and the arc before the jog wheel are blue for A and B, red for C and D.",
    "Jog wheel turns without end; VINYL chooses scratch, else it bends the pitch.",
    "CUE 1 to 4 jump to hot cues; with SHIFT they delete; after SAMP. they play samples and the light beside SAMP. is on.",
    "AUTO LOOP sets a loop; - and + halve and double it.",
    "Input knobs click into two or four places; ASSIGN into five.",
    "The two meters show left and right of the source chosen by the slide switch above them.",
    "SEL. turns without end and is pressed to choose; LOAD A and LOAD B load the track.",
    "CF MODE changes the crossfader between sound, picture or both; the two lights show which.",
]
