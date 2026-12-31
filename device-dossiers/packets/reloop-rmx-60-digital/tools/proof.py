# ---- 6. proof, gaps, words for the builder ---------------------------------------------------------------------------------
P.flat_file("TP", "work/flat.json", note="layout from the manual's drawing laid over the maker's photo from straight above")
CAMERAS = [
    ("PP", "pp"),
    ("TP", "tp"),
    ("BA", "ba"),
    ("TH_FRONT", "thfront"),
    ("TH_FR", "thfr"),
    ("TH_FL", "thfl"),
    ("TH_BACK", "thback"),
    ("TH_REAR", "threar"),
    ("TH_TOP", "thtop"),
    ("TH_L1", "thl1"),
    ("TH_L2", "thl2"),
    ("TH_R1", "thr1"),
    ("TH_R2", "thr2"),
    ("TH_FXON", "thfxon"),
    ("TH_RL", "thrl"),
    ("TH_RR", "thrr"),
    ("BO_LEFT", "bo09"),
    ("BO_FRONT", "bo10"),
    ("BO_REAR", "bo11"),
    ("BO_REAR2", "bo12"),
    ("BO_FILTER", "bo13"),
    ("BO_FX", "bo15"),
    ("BO_FXON", "bo17"),
]
for k, name in CAMERAS:  # solved on the picture without its lens distortion: a picture point is first moved, see the note
    c_ = json.load(open(f"{P.raw}/work/cam-{name}.json"))
    P.camera_file(
        k,
        f"work/cam-{name}.json",
        note=f"real lens: with x, y = (px - centre) / focal length, the picture shows a point at x, y times 1 + {c_['lens'][0]:g} r2 + {c_['lens'][1]:g} r4 (r2 = x*x + y*y); take that out of the picture first, then this camera fits",
    )
P.gaps = [
    "Bottom: no picture of the underside was found. Feet are drawn in the front and rear view (x and size); their y is taken from the RMX-44 BT, whose underside is drawn; two screw heads are drawn below the case, others are not known.",
    "Front: no picture from straight in front; the front wall was laid flat from the shop's photo from the front above and from the drawing in the manual.",
    "Inside: only the maker's guide to changing the crossfader shows an opened mixer of this family; no service manual or exploded view was found.",
]
P.brief = dict(
    summary="Black steel club mixer, 4+1 channels, 320 x 387 mm; white, grey and light blue print; black fluted knobs with white, grey or light blue rings; amber keys; a glossy display window at the right.",
    start_from="The RMX-44 BT and RMX-95 packets of the same family: same knobs, fader caps, slide switches, rear sockets and case construction.",
    new_shapes=[
        "Glossy display window 46 x 128 mm with a negative LCD.",
        "FX ON key in a sloping black ring.",
        "Input levers: grooved black pins in long slots.",
        "Two tiny trimmers with a white dot.",
    ],
)
P.play = [
    "Input lever: CD or LINE/PHONO for each channel.",
    "GAIN, HIGH, MID, LOW: level and equaliser of the channel; EQ CURVE chooses KILL or CLASSIC.",
    "FILTER: low-pass to the left, high-pass to the right; its lamp lights when the knob is off the middle.",
    "CUE: sends the channel to the headphones; CUE MIX mixes cue and master, SPLIT puts them on one ear each.",
    "Channel faders and crossfader; THRU/A/B sends a channel to one side of the crossfader.",
    "CH START and XF START: fader start; the trimmer below each sets the fader curve.",
    "BEATFX chooses the effect, CH SELECT the channel, TIME the length (press: tap the tempo), the arrow keys the beat, LEVEL/DEPTH the amount, FX ON switches it on.",
    "Microphone switch: off, on or talk-over.",
]
