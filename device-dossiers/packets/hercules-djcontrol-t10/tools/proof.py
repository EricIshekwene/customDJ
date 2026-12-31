# ---------------------------------------------------------------- 7. proof and words
P.flat_file(
    "S_TOP",
    "work/flat.json",
    note="The picture has 1.66 px per mm, and most pieces have two or three edges within 1.5 mm (frame, gap, cap, light bar), so the search often stops on a neighbour edge. Seen by eye on the overlay at 3x every outline sits on its own edge within about 0.5 mm; the printing, read on its own, agrees with the drawing to 0.3 mm.",
)
P.camera_file(
    "S_ANG",
    "work/cam-S_ANG.json",
    note="three-quarter view from the front left, tested on 58 marks that were kept out; the picture itself is warped by up to 2 mm at its far left end",
)
P.camera_file("S_FRONT", "work/cam-S_FRONT.json", note="straight front view, each mark left out once for the test")
P.camera_file("T_FPAN", "work/cam-T_FPAN.json", note="real photo of the front recess, each mark left out once for the test")
P.camera_file("S_REAR", "work/cam-S_REAR.json", note="straight rear view, each mark left out once for the test")
P.gaps = [
    "No straight picture of the left end was found (shops, reviews, maker and support pages were searched); the left end is seen at an angle only, and the right end in one photo from below. Both ends are the same piece in the elevation of the manual.",
    "Inside: no still picture of the parts under the removable centre plate, of the belt drive or of the case halves could be opened. The support page has videos on taking off the plate and the platter; review pictures of the opened fader bay are links only (hosts closed from here). The fader module is a labelled block with the space of an Innofader; its real size and shape are open.",
    "Total height: the maker says 92.5 mm with the legs folded, the elevation in the manual gives 94.4 mm (95.0 with the small round pips), and shops say 95. The model follows the elevation. With the legs out the elevation gives 129.2 mm, the maker 130.",
    "Our list said 800 x 400 x 100 mm. That is wrong: the unit is 950 x 353 mm (maker, Sonovente, drawing), Thomann rounds to 950 x 350 x 95; the box is 1050 x 470 x 190 mm.",
    "The groups of small controls on the left deck are drawn 0.57 mm too far right on page 6; they were moved to the place that two pictures show. The Serato top picture shows all other pieces up to 1 mm further out than the drawing, which comes from its own perspective.",
    "Angled picture: warped by up to 2 mm at its far left end, and its right platter lies about 1 mm lower than the left one. Heights were read between x 100 and 950 only.",
    "Rear sockets: the page 8 drawing and the rear picture differ by up to 0.9 mm along x; the mean was not taken, the picture was used.",
    "Side of the platter: four silhouettes in the straight front and rear pictures agree within 0.2 mm on a straight cone of 37.7 degrees; the elevation draws it up to 1.6 mm wider near its top. The silhouettes were used.",
    "Top of the disc: 17.85 mm above the deck in the elevation and in the angled picture, 16.8 in the straight front picture. The first was used.",
    "Thickness of the plates, the disc, the slipmat and the slipsheet is not published and not seen from the side: estimates.",
    "Height of the small round pips on the underside, how flush the folded legs lie, and the depth of the wells, pockets and screw holes are estimates from shading in one photo.",
    "The screws of the end panels are seen in small angled pictures only: place good to 2 mm. The type of the plate and case screws (thread, length) is not known.",
    "XFADER FEELING wheel: only a 12 mm wide piece of its rim is seen in its slot. Its diameter is an estimate.",
    "Rating label: its frame is measured, its small text cannot be read in the 800 px photo.",
    "The lit colour of the small light bars in the prepare, range, slip, vocal, instrumental, sync and mode keys is taken from the maker pictures (white or grey); software may change it.",
    "The number of flutes on the filter, autoloop and front knobs was counted on small pictures: 20, 16 and 12, good to 2.",
]
P.brief = dict(
    summary="Battle-style two-channel controller with two 10 inch motor platters, 950 x 353 mm. Black brushed plates on a black case with grey end panels, a glossy FX strip above eight lit pads per side, three rows of bright triangles on the platter cone, white light showing through the slots of the platter.",
    start_from="The DJControl Inpulse T7 build (same maker, motor platter with record, slipmat and light under the edge) for the platters, and the RANE ONE MKII or DDJ-REV7 for the battle layout: mixer in the middle, pads under the FX paddles, tempo fader next to the platter.",
    new_shapes=[
        "Platter: straight 37.7 degree cone from 290 mm at the plate to 253 mm at the top, three rows of raised triangles (120, 130, 140), two kidney finger slots through which the light ring shows, four round holes.",
        "Three upper housings with an open V seam between them, plates let in flush, end panels with a chamfered edge.",
        "Swing-out legs: four plates of 46 mm that fold flat into wells of the underside; feet for a stand over a mixer or a laptop.",
        "FX paddle: saddle-shaped lever in a chamfered frame, a light line across its middle, holds when pushed, springs back when pulled.",
        "Recess along the whole front of the mixer with sockets, REVERSE switch and two knobs; recess behind the rear edge with the main sockets.",
        "Rotary knobs with copper rings (filter, autoloop) and the wide browser encoder with a black top and a light ring.",
    ],
)
P.play = [
    "Platter: the motor turns it at 33 1/3 or 45 rpm (keys -33 and +45 at the tempo fader choose and bend). The disc on the slipmat is scratched by hand while the platter turns on under it.",
    "Light ring: white, seen under the edge and through the finger slots; it shows circling light during slip release (manual p.35).",
    "SLIP and the arrows beside it: slip mode and slip release over 1/2 to 4 beats. VOCAL and INSTRUMENTAL cut one stem.",
    "ALIGN window: lights up toward the middle when the beats of both decks lie on each other.",
    "FX paddle: push away = stays on (HOLD), middle = off, pull = on while held. FX 1 to 6 choose the effect, TAP and beat - + set its length.",
    "AUTOLOOP knob: press = loop on or off, turn = length; IN and OUT set a loop by hand and flash while it runs.",
    "Pads: eight modes on four mode keys (second mode with SHIFT). The parameter arrows change the mode's setting.",
    "BROWSER knob: turn = scroll, press = load. Its ring lights red on beat 1 and blue on 2 to 4 in Serato, or shows the energy of the track in DJUCED.",
    "TEMPO window: green word when the tempo matches the other deck, red arrow up or down when it does not. RANGE changes the span of the fader.",
    "Mixer: gain, high, mid, low, filter per channel; channel faders 45 mm; crossfader with CUT-LAG and CURVE knobs, REVERSE switch and a FEELING wheel (light to heavy) under the centre plate.",
    "USB 1-2 switches: each channel takes computer 1 or 2, so two DJs can change over.",
    "AUX and MIC rings: off, green, red with the input level (manual p.48).",
    "Four legs swing out of the underside and lift the unit by 35 mm.",
]
