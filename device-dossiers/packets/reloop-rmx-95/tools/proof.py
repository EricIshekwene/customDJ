# ---- 8. proof and words --------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "TP",
        "work/flat.json",
        note="maker's straight picture of the second edition; the pieces and most of the printing are the same",
    )
CAMERAS = [
    ("cam-ab1", "AB1", "maker's render, front left"),
    ("cam-pp", "PP", "maker's render, front right"),
    ("cam-ba", "BA", "maker's render, from behind"),
    ("cam-real", "REAL", "real unit, front left with the left end"),
    ("cam-th547-3000", "TH_KNOBS", "real unit, close: knobs and meters"),
    ("cam-th552-3000", "TH_CAPS", "real unit, close: fader caps and effect section"),
    ("cam-th557-3000", "TH_DISP", "real unit, close: display and master"),
    ("cam-hero", "TPS_HERO", "real unit from the front"),
    ("cam-fr", "TH_FR", "real unit, front right with the right end"),
    ("cam-fl", "TH_FL", "real unit, front left with the left end"),
    ("cam-back", "TH_BACK", "real unit from behind"),
    ("cam-rear", "TPS_REAR", "real unit, rear wall straight on"),
    ("cam-top", "TPS_TOP", "real unit, straight from above"),
]
for file, key, name in CAMERAS:
    if os.path.exists(f"{P.raw}/work/{file}.json"):
        P.camera_file(key, f"work/{file}.json", name=name)
P.gaps = [
    "edition: two printings exist. This packet describes the first one, seen on every photo of a real unit and in the manual: boxed logo, round AUTO/TAP and TAP keys with a plain black disc, BEATS keys with a shafted arrow, silver selector pins, LPF and HPF at FX FREQUENCY.",
    "second edition, seen only on the maker's current renders (TP, PP, AB1 to AB6, BA): ON on the two round keys, solid triangles on BEATS, black selector pins, LOW and HIGH at FX FREQUENCY, a box RMX 95 at the front left of the top, the crossfader sign at x 204.7 to 224.2, the lower title bars 1.8 mm nearer to the rear, 22 rows of filter squares, EQ PRESET 2 mm nearer to the rear, and WITH 24-BIT DUAL INTERFACE on the front.",
    "left and right: no straight-on picture of an end wall was found. Both ends are seen whole at an angle (left: REAL, TH_FL, AB1; right: TH_FR, PP) and were read with the solved cameras.",
    "inside: no picture of this mixer opened was found; the guide to changing the crossfader (XFGUIDE) shows a sister unit with its crossfader plate taken out. Everything under the top face is an estimate.",
    "thickness of the case sheet (1.2) is an estimate, no cut edge can be measured in the pictures.",
    "The drawing gives the plate as 372.2 deep; the published 387 counts the jacks at the rear (7.1) and at the front (7.8).",
    "The real print differs from the drawing by 0.1 to 0.6 mm in places; every word of the top was read on the real unit (TPS_TOP, 12.3 px per mm), every word of the rear on TPS_REAR (15.3 px per mm).",
    "maker's 3D model or CAD: none is published.",
]
P.brief = dict(
    summary="A black steel box with a 322 x 372 mm top plate: four channel strips, 34 tall fluted knobs (four of them with glowing light blue rings), four line faders and a crossfader, six LED meters and a tall black display window at the right.",
    start_from="reloop-rmx-44-bt shares the knobs, the fader cap, the slide switch and the screws; reloop-rmx-60-digital has the same display idea.",
    new_shapes=[
        "push encoder with a finger hollow",
        "large knob with a glowing ring",
        "display window with two displays at different depths",
        "square filter field printed as small squares",
    ],
)
P.play = [
    "Input selector: USB A, CD, LINE or PHONO, USB B for each channel; the mixer has two USB interfaces, so two computers can share it.",
    "SOUND FILTER: off in the middle, high-pass to the right, low-pass to the left; FILTER RESONANCE sets all four.",
    "EQ PRESET: CLASSIC lowers a band, KILL takes it out.",
    "Crossfader assign: A, THRU or B for each channel; the two trimmers set the curves of the line faders and of the crossfader.",
    "FX SELECT: turn to choose, press to load; the name blinks until it is loaded. FX ROUTING: which channel gets the effect. FX ON: starts it.",
    "TIME or BEATS sets the length; LEVEL / DEPTH goes from DRY to WET; FX FREQUENCY picks the range, full range in the middle.",
    "TAP four times sets the tempo by hand, AUTO / TAP goes back to automatic.",
    "CUE keys send a channel, the master or the effect to the headphones; SPLIT chooses how the headphones play them (mono or stereo split).",
    "TLKOVR lowers the music while somebody speaks; MIC ON opens the microphones.",
]
