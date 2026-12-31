# ---- 6. proof, gaps, words for the builder ---------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TP",
        "work/flat.json",
        note="places from the manual's drawing laid over the maker's photo from straight above; the caps, levers and slide knobs stand in other places there than in the packet",
    )
for k, name in (
    ("PP", "hero"),
    ("AB1", "low"),
    ("BA", "rear"),
    ("TH_3Q", "th82"),
    ("TH_LOW", "th72"),
    ("TH_REAR", "th77"),
    ("B_FRONT", "b94"),
    ("B_REAR", "b95"),
):
    P.camera_file(k, f"work/cam-{name}.json")
P.gaps = [
    "Bottom: no picture from below was found, neither of this mixer nor of its sister RMX-33i with the same case. Two side photos of a used RMX-33i show the bottom at a flat angle: four feet, one screw near each rear corner, no opening. Other screws and a label below are not known.",
    "Left and right: no straight photo of this mixer's own sides was found; its left side is seen at an angle in AB1 and TH_LOW, its right side in PP and TH_3Q. The row of dished screws under the plate comes from the sister mixer.",
    "Inside: only the maker's guide to changing the crossfader shows an opened mixer of this family; no service manual, exploded view or spare part list was found.",
    "The inner size of the 5 V plug is given nowhere.",
]
P.brief = dict(
    summary="Black steel club mixer with 2+1 channels, 254 x 353 mm plate on a smaller box (214 x 334 mm); white, grey and light blue print with fields of small dots; black fluted knobs with white, grey or light blue rings; four effect keys and two amber CUE keys.",
    start_from="The RMX-44 BT packet of the same family has the same knobs, fader cap and slide switches; the RMX-33i is the same case with one channel more.",
    new_shapes=[
        "Plate with four rack notches that are open to the left and right edge.",
        "Input levers: black round levers that lean 31 degrees in long slots.",
        "Two small fader curve trimmers with a white dot.",
        "Printed fields of dots 0.28 wide, 0.70 apart.",
    ],
    printings="Two printings of the panel exist. This packet describes the current one, as in the maker's photos TP, PP, AB1 and BA: maker's name at the top right, model name between the faders, light blue effect print, and on the rear the maker's name at the left end of the rules box, five approval signs, ASSEMBLED IN PRC. First printing (test photos of 2015, Thomann, used units): model name at the top right, the maker's old sign in a box between the faders, whitish effect print; rear with the maker's name on the other side of the rules box, bin and CE only, ASSEMBLED IN CHINA. Sizes and places are the same.",
)
P.play = [
    "Input lever of each channel: PHONO, CD or iPAD; of the microphone channel: MIC, AUX or iPAD (S).",
    "GAIN, HIGH, MID, LOW: level and equaliser of the channel. EQ CURVE chooses KILL (down to silence) or CLASSIC.",
    "INSTANT FX: one knob for each channel, left and right of the middle; the four keys choose WHITE NOISE, FILTER, BIT CRUSH or GATE, one at a time; the small lamp lights when the knob leaves the middle.",
    "CUE sends the channel to the headphones; CUE MIX mixes cue and master.",
    "Channel faders and crossfader; XFADER REVERSE swaps the sides of the crossfader; the two trimmers set the curves.",
    "iPAD split: the cable's left side goes to channel 1, its right side to channel 2; (S) is the stereo signal on the microphone channel.",
    "Rear: CONTROL with the two fader start switches starts a CD player by fader.",
]
