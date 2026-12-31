# ---- 7. proof and words ------------------------------------------------------------------------------------------------------
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("TP", "work/flat.json", note="maker's photo from above")
for key, k in CAMERAS:
    if os.path.exists(f"{RAW}/work/cam-{k}.json"):
        P.camera_file(key, f"work/cam-{k}.json")
P.gaps = [
    "bottom: no picture of the underside was found. The four feet are seen from the front and the rear; how far they stand from the front and rear edge (54.7 and 318.9 mm) is taken from two sister mixers with the same feet; vents, label and more screws under the case are not known.",
    "inside: no picture of this mixer opened was found; the maker's guide to changing the crossfader shows an opened sister mixer. Boards, fader bodies and brackets are not described.",
    "left and right: no straight-on picture of an end wall. Both ends are seen at an angle (PP and DSPP the right one, AB1 the left one) and were laid flat with the solved cameras; the right end is taken as the mirror of the left.",
    "piece slide_frame, lever_well: how deep their black floors lie (2.5 and 5 mm) is an estimate from the shade in the photos.",
    "pieces knob_*: no picture shows the shaft; the D-shaped hole of the caps is visible, its size is an estimate.",
    "print: the partner's words and badges and the maker's logo are blank zones (P.brand); the lit words on the text display are those of the maker's photo.",
]
P.brief = dict(
    summary="A flat black steel box with four channel strips and a fifth strip for effects on a mid grey field: 26 small fluted knobs, six large ones (the four SOUND FILTER knobs all silver), two push encoders, six lit CUE keys and one more in the effect section, four faders, a crossfader on a plate of its own and a glossy display window.",
    start_from="reloop-rmx-44-bt and reloop-rmx-60-digital share the knobs, the fader cap and the slide switches.",
    new_shapes=[],
)
P.play = []
