# ---- 6. proof, gaps, words for the builder ---------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TP", "work/flat.json", note="places from the maker's vector drawing laid over the maker's photo from straight above"
    )
for k, name in (
    ("PP", "pp"),
    ("AB1", "ab1"),
    ("AB2", "ab2"),
    ("BA", "ba"),
    ("FR", "fr"),
    ("B_ANGLE", "b11"),
    ("B_TRIM", "b21"),
    ("B_KEYS", "b22"),
    ("B_HALF", "b14"),
):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(k, f"work/cam-{name}.json")
P.gaps = [
    "Depth of the wall prints: their level comes from the wall depths of this packet. The front wall is proved on two solved photos (0.4 mm); the rear wall, 9.13 behind the edge, is the sister mixer's value, this mixer's photos say 8.0 to 9.9.",
    "Sides: the front view draws a second small screw head at 30.3 above the desk at both sides; the rear view and the side photos of the sister mixer do not show it, so it is left out.",
    "BA, a maker's photo, shows no word DC IN beside the 5 V socket; the drawing and the photos of real units (B_REAR) do, so it is given.",
    "Rear wall print: on the maker's photo BA the lower ends of the frames MIDI, CONTROL, BOOTH and MASTER 1 stand about 0.7 mm lower than in the drawing, all else agrees within 0.2 mm; the drawing is given.",
    "Bottom: no picture from below was found. Side photos of the sister mixer RMX-33i with the same case show four feet and no opening at a flat angle; screws and a label below are not known.",
    "Left and right: no straight photo of this mixer's own sides was found; its left side is seen at an angle in AB2, its right side in PP and AB1. The row of dished screws under the plate and the places of the feet from front to rear come from the sister mixer.",
    "Inside: no service manual, exploded view or picture of the opened mixer was found.",
    "Weight: the manual says 3.25 kg, the maker's page 4 kg.",
    "The inner size of the 5 V plug is given nowhere.",
]
P.brief = dict(
    summary="Battle mixer with two channels and effects: one plate of brushed metal, 254 x 353 mm, black in its rear part and bare warm silver in front, on a smaller black box (214 x 334 mm); champagne print; black fluted knobs with pale blue rings, two gold knobs, brushed metal fader caps, pale blue rubber keys that light green and white.",
    start_from="The RMX-22i packet of the same maker has the same case, knobs, sockets, levers and slide switches; plate, print, keys, caps, trimmers and the USB part of the rear wall are new.",
    new_shapes=[
        "One brushed plate in two colours with a sharp straight border at y 208.05.",
        "Gold DYNAMIC FX knobs with a white ring.",
        "Metal fader caps with a black line in a groove.",
        "Ribbed fader curve trimmers.",
        "Raster of dots 0.555 wide, 1.555 apart, on the effect strip.",
        "USB-B port with a bright orange-red inside.",
    ],
    walls="The printing of the front wall lies on the case at y 343.46, that of the rear wall on the rear panel at y 9.13, not at the edge of the plate (y 352.99 and 0). Every wall print carries this as its level, counted from the edge of the plate: -9.53 at the front, -9.13 at the rear.",
    extras="New units carry black rubber caps on the four PHONO sockets; the box holds a 5 V supply, a USB cable, a manual and a paper.",
)
P.play = [
    "Input lever of each channel: PHONO, LINE or USB; of the AUX / MIC section: AUX, MIC or TLK OVR (the voice lowers the music).",
    "GAIN, HIGH, MID, LOW: level and equaliser of the channel. EQUALIZER PRESET chooses KILL (down to silence) or CLASSIC.",
    "DYNAMIC FX: one gold knob for each channel; the four keys choose PHASE / FLANGE, WHITE NOISE, LPF/HPF FILTER or GATE / CRUSH; the green lamp beside the word shows that the effect is on.",
    "CUE sends the channel to the headphones; CUE MIX mixes cue and master.",
    "Channel faders and crossfader; XF REVERSE swaps the sides of the crossfader; the two trimmers set the curves.",
    "Rear: SOURCE chooses what the USB port records from each channel (phono or line); ALL CONTROLS makes all controls send MIDI; FADER START starts a CD player by fader over CONTROL.",
]
