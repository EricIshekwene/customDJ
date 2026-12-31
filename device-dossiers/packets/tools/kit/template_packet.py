"""<MODEL> packet. Copy this file to device-dossiers/packets/<id>/tools/packet.py, fill it in, then run it:
     python3 tools/packet.py            (from the packet folder)
It needs the private raw folder $RAW_ROOT/<id>/ (see fetch.py). Every number is one of:
     T['F12'].w                      read from a drawing or a snapped picture (keeps tag, source and tolerance by itself)
     pub(482.6, 'SPEC')              stated by the maker          tp(…) stated by someone else (shop, review)
     drw(9.1, 'M9f', 'what')         read off a drawing by you    photo(6.6, 'REAR', 'what', .2)   measured on a picture
     est(2.0, 'why this value', .7)  an estimate: always say why, always give the +- in mm
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "brand-model"  # the id from the batch list, also the folder name
P = Packet(ID, raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID), kit=KIT)

# 1. SOURCES: key, file in the raw folder (or url= for a page you only read), title. tol = how far off a reading can be, in mm
P.source("TOP", "manual/<file>.pdf", page=6, title="Manual p.6: top view drawing", tag="drw", tol=0.3)
P.source("FRONT_D", "manual/<file>.pdf", page=9, title="Manual p.9: front view drawing", tag="drw", tol=0.2)
P.source("SPEC", "manual/<file>.pdf", page=30, title="Manual p.30: specifications")
P.source("HERO", "<part of file name>.png", title="Maker render, three-quarter view")
P.source("FLAT", "<part of file name>.jpg", title="Straight-on top picture", tag="photo", tol=0.5)
P.source("KNOBSHOP", url="https://…", title="Spare part: the knob on its own", kind="page")
T, F = P.drawing("work/top.json", "TOP"), P.drawing("work/front.json", "FRONT_D")  # vec.py read, or pic.py snap

# 2. BODY
W, D = pub(482.6, "SPEC"), T["F7"].h
H, FOOT = F["F144"].z1, F["F145"].h  # H: desk to top face (not to the knob tops)
# P.slope([(0, 71.2), (214, 44.6)], "SIDE")   # only for a top that leans toward the player: see SHAPES.md, "Tops that slope"
P.identity = dict(
    brand="",
    model="",
    maker="",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2018, "SPEC"),
    status="current",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(3, "TOP", "F7.r"),
    published=dict(width_mm=W, depth_mm=pub(272.4, "SPEC"), height_mm=pub(58.5, "SPEC"), weight_kg=pub(2.1, "SPEC")),
    feet=dict(count=4, dia_mm=12, centres_mm=None),
    engine=dict(
        body_color="#141415",
        face_color="#161617",
        top_color="#1b1b1d",
        legend_color="#d9d9d9",
        top_roughness=0.42,
        top_metalness=0.0,
    ),
)
P.materials = [dict(part="top cover", material="ABS (est)", finish="matt", color="#1b1b1d", src="HERO")]
P.specs = dict(power="USB bus", weight_kg=2.1)
P.io = [dict(panel="rear", what="USB type B", count=1)]
P.check("overall height", 58.36, 58.5, "SPEC", 0.5)  # what, measured, published, source, allowed % (give at least three)

# 3. PIECES: one entry for each different physical piece, whatever you would have to model once
P.part(
    "bottom_case",
    "Bottom case",
    "chassis",
    dict(w=W, d=D, h=H - FOOT),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161617",
    finish="fine texture",
    refs=[("FRONT_D", "outline"), ("HERO", "walls")],
    build=["…"],
    unknown=["wall thickness"],
)
P.part(
    "top_cover",
    "Top cover",
    "plate",
    dict(w=W, d=D, h=est(2, "usual wall of a moulded cover", 0.7)),
    look=dict(type="plate"),
    colour="#1b1b1d",
    finish="matt",
    refs=[("TOP", "outline and openings"), ("FLAT", "finish")],
    build=["Cut one opening for every control."],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=F["F145"].w, h=FOOT),
    look=dict(type="foot"),
    colour="#0d0d0d",
    finish="matt",
    refs=[("FRONT_D", "width and height")],
)
KN = F.revolve("F4", axis=102.85, base=H + 1.3)  # side outline of a round piece as [[radius, height], …]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(dia=F["F4"].w, h=F["F4"].z1 - H, top_dia=drw(9.1, "FRONT_D", "flat top")),
    look=dict(type="knob", style="pointer", cap_color="#101012", body_color="#0c0c0d"),
    dims=dict(pointer_w=F["F11"].w),
    profile=dict(kind="revolve", rz=KN, base="underside of the skirt", c="drw", src="FRONT_D", tol=0.2),
    material="plastic",
    colour="#0c0c0d",
    finish="satin, white pointer",
    maker_part=None,
    detail=["12 flutes."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "end marks", 3)),
    mount="push fit on a 6 mm shaft (est)",
    refs=[("FRONT_D", "side profile"), ("TOP", "plan"), ("KNOBSHOP", "the spare part")],
    build=["Revolve the profile.", "Cut the flutes.", "Add the pointer."],
    unknown=["shaft bore"],
)
P.part(
    "key_play",
    "PLAY key",
    "button",
    dict(dia=T["F20"].w, h=F["F15"].z1 - H),
    dims=dict(opening_dia=T["F21"].w),
    look=dict(type="button", style="transport", light="#7be31a"),
    light=dict(colour="#7be31a", where="lettering"),
    colour="#1b1b1c",
    finish="satin",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=[("TOP", "plan"), ("HERO", "edge")],
)
P.part(
    "fader_cap",
    "Channel fader cap",
    "fader_cap",
    dict(cap=dict(w=T["F40"].w, d=T["F40"].h, h=F["F41"].z1 - H, color="#0e0e0f", line=True, line_color="#f0f0f0")),
    look=dict(type="channel_fader"),
    motion=dict(kind="slide", travel_mm=drw(45, "TOP", "scale")),
    refs=[("TOP", "plan"), ("FRONT_D", "profile")],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=est(12, "shared part usb-b-receptacle", 0.3), hgt=est(11, "shared part usb-b-receptacle", 0.3)),
    look=dict(type="socket", style="usb_b"),
    standard="usb-b-receptacle",
    refs=[("HERO", "rear")],
)  # sizes: standard-parts.json

# 4. PLACES: controls and sockets with put (at = a drawing shape or (x, y); (x, z) on front and rear), chassis pieces with place
P.place("bottom_case", "body", float(W) / 2, float(D) / 2, 0)
P.place("top_cover", "cover", float(W) / 2, float(D) / 2, H - 2.0)
for i, x in enumerate((30, 450)):
    for j, y in enumerate((25, 240)):
        P.place(
            "foot",
            f"foot_{i}{j}",
            est(x, "seen on the angled picture", 5),
            est(y, "seen on the angled picture", 5),
            0,
            parent="body",
        )
P.put(
    "key_play",
    "deck_left.play",
    T["F20"],
    "deck_left",
    "Play / pause",
    cap_icon="play_pause",
    label="PLAY/PAUSE",
    manual_ref="deck c",
)
P.put("knob", "mixer.hi_1", T["F30"], "mixer", "HI, channel 1", label="HI", scale=dict(dots=11, centre_mark=True, r_mm=9.8))
P.put(
    "fader_cap",
    "mixer.fader_1",
    T["F40"],
    "mixer",
    "Channel fader 1",
    slot=dict(x=T["F42"].x, y0=T["F42"].y0, y1=T["F42"].y1, w=T["F42"].w),
    scale=dict(x0=195.9, x1=221.7, y0=175.5, y1=214.6, ticks=11, major_every=5),
)
P.put("usb_b", "rear.usb", (147.9, 14.4), "rear", "USB", face="rear", label="USB")  # x as on the top, z above the desk

# 5. PRINTING: words by the box round their letters, lines and frames by kind; maker logos only as blank zones
P.text("HI", T.box(206, 52, 212, 56))
P.print("printed_frame", [10.8, 15.8, 117.5, 34.1], "TOP", title="FX1", color="#c4202c", line_mm=0.4, corner_r=1.2)
P.brand([214, 223, 270, 231], "TOP", "maker logo")

# 6. PROOF AND WORDS
P.flat_file("FLAT", "work/flat.json", note="")  # camera.py flat
for k in ("hero",):
    P.camera_file(
        k.upper(), f"work/cam-{k}.json"
    )  # camera.py solve; or P.camera('HERO', {'deck_left.play': (812, 640), …}, test=('mixer.hi_1',))
P.gaps = ["What you looked for and did not find, one line each: bottom picture, inside picture, …"]
P.brief = dict(
    summary="One sentence: what it is and how it looks.",
    start_from="Which measured device or packet shares its shapes.",
    new_shapes=["Shapes nobody has built yet."],
)
P.play = ["PLAY/PAUSE: starts and stops the deck."]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
