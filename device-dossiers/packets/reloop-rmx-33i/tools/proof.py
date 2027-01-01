# ---- 6. proof, gaps, words for the builder ---------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "HEN",
        "work/flat.json",
        note="places from the manual's drawing laid over the maker's straight photo HEN; tall caps, levers and slide knobs look moved there, because they are seen in perspective or stand in other places than in the packet",
    )
for k, name in (("PP", "hero"), ("AB1", "low"), ("BA", "rear")):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(k, f"work/cam-{name}.json")
P.gaps = [
    "Bottom: no picture from below was found. Two side photos of a used unit show it at a flat angle: four feet, one screw near each rear corner, no opening. Other screws and a label below are not known; the two bottom screws are placed by guess.",
    "Left and right: only two hand-held photos of a used unit show the whole sides (places good to about 0.6 mm); on the maker's photos the plate hides the row of dished screws.",
    "Inside: DW_OPEN shows this mixer with its plate taken off (grey carrier plate, two channel faders on brackets, the crossfader and its spare, brass bushes of the trimmers), but no size can be read there; no service manual, exploded view or spare part list was found. How the levers turn under the plate is not visible; channel 3 has another switch than the other channels.",
    "The SG/PK lamps are not lit in any picture: their lit colour is not known.",
    "The inner size of the 5 V plug is given nowhere.",
    "The outline of the fader cap, knobs and slide knobs comes from the maker's CAD of the sister mixer RMX-44 BT; their heights and outlines were checked on this mixer's photos PP and AB1. The depth of the steps of the front and rear sockets was first read on photos of the two-channel sister mixer RMX-22i and only looked over on PP, AB1 and BA.",
    "The front words and signs lie 0.2 to 0.5 mm farther left on the photos PP and AB1 than in the manual's drawing; the packet has the places of the drawing.",
    "Not reached, because the sites turned the tool away or gave no page: Thomann, B&H, Adorama, Gear4music, Musician's Friend, Musicstore, Juno, Scan, Digitec, Elevator.",
]
P.brief = dict(
    summary="Black steel club mixer with 3+1 channels, 254 x 353 mm plate on a smaller box (214 x 334 mm); white, grey and light blue print with fields of small dots; black fluted knobs with white, grey or light blue rings; four effect keys and three amber CUE keys.",
    start_from="The RMX-22i packet: the same case, plate, pieces and places, one channel less. The third column stands 40.0 mm right of channel 2.",
    new_shapes=[
        "Plate with four rack notches that are open to the left and right edge.",
        "Input levers: black round levers in long slots; three places on MIC, CH-1 and CH-2, two places on CH-3.",
        "Two small fader curve trimmers with a white dot.",
        "Printed fields of dots 0.28 wide, 0.70 apart.",
        "Walls that stand back under the plate: the words of the front wall lie at y 343.46 and those of the rear wall at y 9.13, not at the edge of the plate.",
    ],
    printings="Only one printing of this mixer was seen: the maker's photos, the DJWORX test of 2015 and a used unit show the same print. Model name left of the faders, maker's sign in a box in front of the middle screw, rear ASSEMBLED IN CHINA. The manual's drawing differs in two points: it shows a GND post on channel 3 and names a crossfader assign switch; the real mixer has neither, its switch there is XFADER REVERSE.",
)
P.play = [
    "Input lever of each channel: PHONO, CD or iPAD on channels 1 and 2; LINE or CD on channel 3 (two places); MIC, AUX or iPAD (S) on the microphone channel.",
    "GAIN, HIGH, MID, LOW: level and equaliser of the channel. EQ CURVE chooses KILL (down to silence) or CLASSIC.",
    "INSTANT FX: one knob for each of the three channels; the four keys choose WHITE NOISE, FILTER, BIT CRUSH or GATE, one at a time; the small blue lamp lights when the knob leaves the middle.",
    "CUE sends the channel to the headphones; CUE MIX mixes cue and master.",
    "Three meters: channel 1, master, channel 2. Channel 3 and the microphone channel have only a SG/PK lamp.",
    "Channel faders and crossfader; the crossfader works between channels 1 and 2 (manual p.14), XFADER REVERSE swaps its sides; the two trimmers set the curves.",
    "iPAD split: the cable's left side goes to channel 1, its right side to channel 2; (S) is the stereo signal on the microphone channel.",
    "Rear: CONTROL with the two fader start switches starts a CD player by fader.",
]
