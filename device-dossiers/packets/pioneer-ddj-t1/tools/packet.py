"""Pioneer DDJ-T1 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
The T1 has the case, feet, jogs, knobs and keys of the DDJ-S1 (measured before); its own manual gives the same outline to 0.1 mm.
New here: every place on the top, the 4-channel mixer, the effect panels, the rear sockets, colours and words."""

import copy, json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from derive import Derived
from quick import paint, see

ID = "pioneer-ddj-t1"
P = Derived("pioneer-ddj-s1", ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT, sister="DDJ-S1", planes=False)
f2 = lambda v: round(float(v), 2)
# ==== 1. SOURCES
M = "manual/8de338e0-8079-4d8c-a64f-a0836c8b1e40.pdf"
for k, p, t in (
    ("T15", 15, "line drawing from above, 1.973 mm per pt"),
    ("T13", 13, "line drawing of the rear, 1.713 mm per pt"),
    ("T14", 14, "line drawing of the front, 1.713 mm per pt"),
):
    P.source(k, M, page=p, title=f"DDJ-T1 operating instructions p.{p}: {t}", tag="drw", tol=0.15)
P.source("T30", M, page=30, title="DDJ-T1 operating instructions p.30: specifications")
for n, k, t in ((1, "T_TOP", "straight from above, lit, 7.6 px per mm"), (2, "T_REAR", "rear"), (3, "T_FRONT", "front")):
    P.source(k, f"photo/pioneerdj_ddj-t1_{n}.png", title="Maker picture of the DDJ-T1: " + t, tag="photo", tol=0.5)
DJ = "photo/djworx_review-pioneer-ddj-t1-traktor-controller-"
for n, t in (
    ("01", "whole unit"),
    ("03", "with a laptop docked"),
    ("04", "edge of the end, close"),
    ("05", "part of the top"),
    ("09", "close up"),
    ("11", "close up"),
    ("12", "rear sockets, close"),
    ("13", "rear"),
    ("17", "close up"),
    ("19", "close up"),
    ("20", "close up"),
    ("21", "close up"),
    ("25", "right deck"),
    ("26", "close up"),
    ("27", "close up"),
    ("31", "mixer keys, close"),
    ("32", "close up"),
    ("35", "close up"),
    ("36", "close up"),
    ("37", "close up"),
    ("38", "close up"),
    ("45", "close up"),
    ("47", "close up"),
    ("48", "from the front"),
    ("51", "close up"),
    ("52", "right end"),
):
    P.source("TR" + n, DJ + n + ".jpg", title="Real DDJ-T1, review photo: " + t, tag="photo", tol=1)
for k, f in (
    ("TU1", "1e2b105a-b982-4ae8-bb38-28a6954abfe1"),
    ("TU2", "303a6e85-578c-45e6-8a70-04270c3675a8"),
    ("TU3", "3fa2d27d-d451-4aca-bec5-3f2163bcfdcb"),
    ("TU4", "4271e026-deb9-45da-a561-e10c5c9c94bc"),
    ("TU5", "76e00404-947c-4045-b933-1c5348779a86"),
    ("TU6", "84fcd4dc-ab98-4da4-927d-caf198c9739d"),
    ("TU7", "f542348a-8e3a-4f7a-8e92-ec78ab186b65"),
    ("TU8", "f5c46bf0-3a4c-4fb0-89e4-da4f356fd0ac"),
):
    P.source(k, f"photo/marktplaats_{f}.jpg", title="Used DDJ-T1", tag="photo", tol=1.5)
P.source(
    "TYA",
    "photo/yimg_i-img1000x1000-179859926620043iw9ys36.jpg",
    title="Used DDJ-T1 from Japan: whole unit from the front",
    tag="photo",
    tol=1,
)
P.source(
    "TYL", "photo/yimg_i-img1000x1000-17985992662246jb9eem36.jpg", title="Used DDJ-T1 from Japan: left deck", tag="photo", tol=0.5
)
P.source(
    "TYR",
    "photo/yimg_i-img1000x1000-179859926624523qjfvr36.jpg",
    title="Used DDJ-T1 from Japan: right deck",
    tag="photo",
    tol=0.5,
)
P.source(
    "TBOT",
    "photo/yimg_i-img1000x1000-17985992663001f0r2l536.jpg",
    title="Used DDJ-T1 from Japan: whole underside",
    tag="photo",
    tol=2,
)
P.source(
    "TBOT2",
    "photo/yimg_i-img1000x1000-17985992663186uehjdc36.jpg",
    title="Used DDJ-T1 from Japan: foot and serial label",
    tag="photo",
    tol=2,
)
P.source("T_LAP", "photo/pcdn_DDJ-t1_with_laptop-560x370.jpg", title="Maker picture of the DDJ-T1 with a laptop docked")
T, R, FR = P.drawing("work/top.json", "T15"), P.drawing("work/rear.json", "T13"), P.drawing("work/front.json", "T14")
dr = lambda v, src="T15", how="read on the drawing", tol=0.2: drw(f2(v), src, how, tol)
H = 76.0
# ==== 2. WHAT IT IS
P.identity = dict(
    brand="Pioneer",
    model="DDJ-T1",
    maker="Pioneer Corporation (now AlphaTheta)",
    category="controller",
    decks=2,
    mixer_channels=4,
    year_released=pub(2011, "T30", "shown January 2011"),
    status="discontinued",
    naming='Show as "in the style of a large 4-channel DJ controller with a laptop dock"; never as the maker\'s product.',
    colours=["gunmetal grey"],
)
P.bodyd["published"] = dict(
    width_mm=pub(680, "T30"),
    depth_mm=pub(318, "T30", "with the cord hook"),
    height_mm=pub(95.2, "T30"),
    weight_kg=pub(4.9, "T30"),
)
P.bodyd["published"] = (
    json.loads(json.dumps(P.bodyd["published"], default=lambda o: o.tag() if hasattr(o, "tag") else float(o)))
    if False
    else P.bodyd["published"]
)
GUN, DARKF, LIGHT = "#4b4a4d", "#2c2b2b", "#e4e4e4"
P.bodyd["engine"].update(
    body_color=GUN, face_color=GUN, top_color=GUN, legend_color=LIGHT, top_roughness=0.45, top_metalness=0.25
)
P.checks.clear()
P.check("depth of the top drawing at the published width, without the cord hook, against the DDJ-S1", 308.11, 308.06, "M9", 0.3)
P.check("height of the feet and case: rear drawing of the T1 and of the S1, case 40 mm", 40.0, 40.0, "M8R", 0.3)
P.check("width of the lower field at the rear, T1 rear and front drawing", 656.17, 656.17, "T14", 0.2)
P.check("distance of the decks", 410.0, 410.0, "M9", 0.1)
P.materials = [
    dict(
        part="upper shell",
        material="ABS (est)",
        finish="gunmetal grey paint with fine sparkle; the mixer field has a coarse grain",
        color=GUN,
        src="T_TOP",
    ),
    dict(part="front and rear panel", material="ABS (est)", finish="black, fine grain", color="#232223", src="T_REAR"),
    dict(part="bottom plate", material="steel sheet", finish="galvanised grey, dark printed band", color="#b9c0bd", src="TBOT"),
    dict(
        part="jog plate", material="metal sheet (est aluminium)", finish="circular grooves, bright", color="#a3a3a6", src="T_TOP"
    ),
]
P.specs = dict(power="AC adapter 5 V or USB", weight_kg=4.9, software="Traktor Pioneer DDJ-T1 Edition")
P.io = [
    dict(panel="rear", what="MASTER OUT 1, 6.3 mm TRS", count=2),
    dict(panel="rear", what="MASTER OUT 2, RCA", count=2),
    dict(panel="rear", what="AUX IN, RCA", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN", count=1),
    dict(panel="front", what="PHONES 6.3 mm and 3.5 mm", count=2),
    dict(panel="front", what="MIC 6.3 mm", count=1),
]
# ==== 3. CASE: same shell, other rear and front openings
LOWT = sorted(
    [[f2(a), f2(b)] for a, b in R["F95"].pts] if hasattr(R["F95"], "pts") else [[f2(a), f2(b)] for a, b in R.F["F95"]["pts"]]
)
cx = lambda x: f2(float(x) - 340)
HD = 154.03
half = [q for q in LOWT if q[0] < 340]
half = [[11.9, -1.0]] + sorted(half)
LOW = half + [[f2(680 - x), z] for x, z in half[::-1]]
us = P.parts["upper_shell"]["profile"]["solids"]
us[1]["pts"] = [
    [-336.0, -1],
    [-336.7, 11.0],
    [-333.5, 16.2],
    [-325.3, 28.2],
    [-320.0, 36.0],
    [320.0, 36.0],
    [325.3, 28.2],
    [333.5, 16.2],
    [336.7, 11.0],
    [336.0, -1],
]
us.insert(3, dict(cut=True, box=[630.0, 300.0, 10.0], at=[0, 0, 32.0]))
us[-2]["pts"] = [[cx(x), z] for x, z in LOW]
us[-1]["pts"] = [[cx(x), z] for x, z in LOW]
ch = P.parts["chassis"]
old = ch["profile"]["solids"]
FLD = [[f2(cx(x) * 0.9995), max(f2(z - 0.15), 0)] for x, z in LOW]
hole = lambda x, z, d: dict(cut=True, cyl=[d, 14], at=[cx(x), -HD + 12, f2(z)], axis=[0, -1, 0])
box_ = lambda x, z, w, h: dict(cut=True, box=[w, h, 14], at=[cx(x), -HD + 12, f2(z)], axis=[0, -1, 0])
ch["profile"] = dict(
    kind="solids",
    c="drw",
    src="T13+T14",
    tol=0.3,
    base="lower edge of the case",
    solids=[
        dict(pts=FLD, d=3.0, at=old[0]["at"]),
        dict(pts=FLD, d=3.0, at=old[1]["at"]),
        old[2],
        old[3],
        *[q for q in old if q.get("cut") and q.get("pts")][:2],
    ]
    + [hole(x, 14.75, 10.1) for x in (587.0, 573.1, 555.5, 541.6)]
    + [hole(x, 14.7, 10.4) for x in (632.5, 613.5)]
    + [
        hole(523.5, 14.7, 8.4),
        box_(110.5, 13.7, 10.4, 9.6),
        box_(89.5, 13.1, 14.2, 10.0),
        box_(69.5, 13.4, 9.4, 9.7),
        box_(140.5, 14.1, 3.3, 7.3),
    ]
    + [dict(cut=True, box=[1.4, 28, 2.4], at=[cx(x), -HD + 2.78, 14.0], axis=[0, -1, 0]) for x in (169.2, 510.7)]
    + [
        dict(
            cut=True,
            rz=[[10.95, 0], [11.15, 0], [11.15, 2], [10.95, 2], [10.95, 0]],
            at=[cx(140.5), -HD + 2.58, 14.1],
            axis=[0, -1, 0],
        )
    ],
)
ch["size"] = dict(w=dr(656.2, "T13"), d=ch["size"]["d"], h=dr(28.0, "T13", "field at the front and rear"))
ch["dims"] = {k: v for k, v in ch["dims"].items() if k in ("joint_w", "insert_w", "insert_h", "wall")}
ch.update(
    colour="#232223",
    finish="black, fine grain",
    maker_part_no=None,
    detail=[
        "Front: a field round the PHONES sockets and one round INPUT SELECT, VOL and MIC.",
        "Rear: two upright joints part the middle with the maker logo and the type label from the sockets.",
        "A thin ring, 22 mm, surrounds the security slot.",
    ],
)
ir = P.parts["insert_right"]
ir["name"] = "Field round INPUT SELECT, VOL and MIC"
ir["profile"]["solids"] = [
    ir["profile"]["solids"][0],
    dict(cut=True, cyl=[11.8, 8], at=[23.0, 4, 11.58], axis=[0, -1, 0]),
    dict(cut=True, cyl=[8.9, 8], at=[-1.5, 4, 11.58], axis=[0, -1, 0]),
    dict(cut=True, box=[14.3, 10.1, 8], at=[-21.5, 4, 10.1], axis=[0, -1, 0]),
]
for k in ("insert_left", "insert_right"):
    paint(P, k, colour="#1f1f20")
    see(P, k, ("T14", "outline and openings"), ("T_FRONT", "surface"))
for k in ("upper_shell", "top_cover"):
    P.parts[k].update(
        colour=GUN,
        material="ABS (est)",
        finish="gunmetal grey paint with fine sparkle; mixer field with a coarse grain",
        maker_part_no=None,
    )
    see(P, k, ("T15", "outline, 308.1 mm deep"), ("T_TOP", "colour"), ("TR31", "grain"), ("TR04", "edge"))
P.parts["top_cover"]["detail"] = [
    "One piece with the end cheeks at the maker: no joint may show at x 23.6 and 656.4.",
    "Two fine joints, 1 mm wide, part the mixer from the decks.",
]
P.parts["upper_shell"]["detail"] = [t for t in P.parts["upper_shell"]["detail"] if "XLR" not in t and "maker word" not in t] + [
    "The maker word on both ends is a blank zone."
]
paint(P, "bottom_plate", colour="#b9c0bd")
see(P, "bottom_plate", ("TBOT", "the same plate on this unit"))
see(P, "foot_left", ("TBOT2", "on this unit"), ("T_REAR", "outline"))
see(P, "foot_right", ("TBOT", "on this unit"))

# ==== 4. WHAT GOES AWAY
keep_top = ("rear.", "front.")
for i in [i["id"] for i in P.items if i.get("face") == "top"] + [
    i["id"] for i in P.items if i.get("face") is None and i["id"].startswith(("mic1.", "mic2.", "deck_", "browser.", "mixer."))
]:
    pass
KEEP = {
    k: copy.deepcopy(P.parts[k]) for k in P.parts
}  # dropping a control also drops its piece: put the pieces that are used again back
gone = [
    i["id"]
    for i in P.items
    if i.get("face") == "top" or (i.get("face") is None and i["id"].startswith(("mic1.", "mic2.", "deck_", "browser.", "mixer.")))
] + [g["control"]["id"] for g in P.groups]
P.drop(
    *gone,
    "rear.master1_l",
    "rear.master1_r",
    "rear.master_att",
    "screw_rear_1",
    "screw_rear_2",
    "screw_rear_3",
    "screw_rear_4",
    "front.mic_aux_thru",
    "rca_plate_1",
    "rca_plate_2",
)
P.drop_prints(lambda f: True)


def again(old, new=None, **k):
    p = copy.deepcopy(KEEP[old])
    p["id"] = new or old
    P.parts[new or old] = p
    if k:
        paint(P, new or old, **k)
    return p


# ==== 5. PIECES
AMB, RED, GRN = "#ffc53a", "#ff5a63", "#8df06a"
for k in (
    "key_wide_amber",
    "key_wide_black",
    "key_small_amber",
    "key_small_black",
    "key_small_red",
    "key_shift",
    "shift_frame",
    "key_loop",
    "key_play",
    "key_cue",
    "knob_l",
    "knob_s",
    "knob_auto",
    "auto_dish",
    "browse_dish",
    "browse_knob",
    "fader_cap",
    "crossfader_cap",
    "tempo_cap",
    "tempo_field",
    "switch_two",
    "needle_pad",
    "jog_well",
    "jog_dial",
    "jog_plate",
):
    again(k)
    see(P, k, ("T15", "outline on this unit"), ("T_TOP", "look on this unit"))
again("key_wide_amber", "key_wide_green", name="Key 11.4 x 6.4 mm, green light (DECK)", colour=GRN, light=GRN)
again("key_small_black", "key_small_grey", name="Key 6.4 mm square, clear grey", colour="#6c6b70")
again("knob_l", "knob_l_grey", name="Knob with pointer, large, grey", colour="#87878a")
again("lamp_talk", "lamp_small", name="Small lamp beside a key", colour=AMB, light=AMB)
for k in ("knob_l_grey",):
    P.parts[k]["look"].update(cap_color="#8e8e91", body_color="#77777a")
paint(P, "knob_auto", colour="#77777a")
paint(P, "key_loop", colour=AMB)
P.parts["knob_auto"]["look"].update(cap_color="#8e8e91", body_color="#77777a")
for k in ("key_small_amber", "key_wide_amber", "key_small_red"):
    P.parts[k]["name"] = {
        "key_small_amber": "Key 6.4 mm square, yellow light",
        "key_wide_amber": "Key 11.4 x 6.4 mm, yellow light",
        "key_small_red": "Key 6.4 mm square, red light",
    }[k]
P.parts["key_small_black"]["name"] = "Key 6.4 mm square, black"
P.parts["key_wide_black"]["name"] = "Key 11.4 x 6.4 mm, black (LOAD)"
paint(P, "jog_dial", light="#ff3b3b", where="thin ring between dial and plate, red")
P.parts["jog_dial"]["light"] = dict(colour="#ff3b3b", where="thin ring between dial and plate, red", off="dark ring")
P.part(
    "deck_frame",
    "Sunk frame round the two DECK keys",
    "panel",
    dict(w=dr(19), d=dr(30), h=est(0.8, "seen on the maker picture, as the frame of SHIFT", 0.5)),
    dims=dict(opening_w=dr(19), opening_d=dr(30)),
    look=dict(type="panel"),
    profile=dict(
        kind="solids",
        c="drw",
        src="T15",
        tol=0.3,
        base="floor of the sunk place",
        solids=[dict(box=[18.95, 29.95, 0.8], r=1.0), dict(inset=[[1.0, 0.12], [0, 0.81]], w=18.9, d=29.9, r=1.0, cut=True)],
    ),
    material="part of the top cover",
    colour="#555457",
    finish="as the top cover, bright lower edge",
    refs=[("T15", "two outlines"), ("T_TOP", "shade")],
    build=["Shallow tray with leaning sides."],
)
P.part(
    "fx_panel",
    "Dark effect panel",
    "panel",
    dict(w=dr(167.9), d=dr(51.5), h=est(0.1, "printed field, level with the top", 0.1)),
    look=dict(type="panel"),
    profile=dict(kind="solids", c="drw", src="T15", tol=0.2, base="top face", solids=[dict(box=[167.88, 51.51, 0.05], r=0.5)]),
    material="paint",
    colour=DARKF,
    finish="smooth satin dark grey",
    refs=[("T15", "outline"), ("T_TOP", "colour"), ("TR25", "real unit")],
    build=["Flat field."],
)
P.part(
    "fx_field",
    "Dark field round the two FX keys",
    "panel",
    dict(w=dr(28), d=dr(14), h=est(0.1, "printed field", 0.1)),
    look=dict(type="panel"),
    profile=dict(kind="solids", c="drw", src="T15", tol=0.2, base="top face", solids=[dict(box=[28, 14, 0.05], r=0.4)]),
    material="paint",
    colour=DARKF,
    finish="smooth satin dark grey",
    refs=[("T15", "outline"), ("T_TOP", "colour"), ("TR31", "real unit")],
    build=["Flat field."],
)
MET = "#b9babc"
P.part(
    "jack_trs",
    "6.3 mm socket with a hexagon nut",
    "socket",
    dict(dia=dr(17.0, "T13", "washer"), protrude=est(3.0, "nut and thread", 1)),
    dims=dict(nut_flats=dr(13.2, "T13"), nut_corners=dr(15.2, "T13"), bush_dia=dr(10.3, "T13"), hole_dia=dr(6.1, "T13")),
    look=dict(type="socket", style="jack_6_35 metal"),
    profile=dict(
        kind="solids",
        c="drw",
        src="T13",
        tol=0.3,
        base="line of the ends; the panel lies 2.2 mm behind it",
        solids=[
            dict(cyl=[17.0, 0.8], at=[0, 0, -2.2], metal=True),
            dict(
                xy=[[7.6, 0], [3.8, -6.6], [-3.8, -6.6], [-7.6, 0], [-3.8, 6.6], [3.8, 6.6]], h=2.4, at=[0, 0, -1.4], metal=True
            ),
            dict(
                rz=[[3.05, 0], [5.15, 0], [5.15, 1.9], [4.9, 2.2], [3.8, 2.2], [3.05, 1.6], [3.05, 0]],
                at=[0, 0, -0.2],
                colour="#c9a548",
                metal=True,
            ),
            dict(cyl=[6.1, 0.1], at=[0, 0, 1.0], colour="#050505"),
        ],
    ),
    material="plated steel nut, brass bush",
    colour=MET,
    finish="bright",
    refs=[("T13", "circles and nut"), ("T_REAR", "photo"), ("TR12", "real unit, close")],
    build=["Washer, hexagon nut, brass bush, dark hole."],
)
op = R.F["F1163"]["pts"]
rp = R.F["F720"]["pts"]
P.part(
    "trs_plate",
    "Plate of the two MASTER OUT 1 sockets",
    "other",
    dict(w=dr(46.8, "T13"), hgt=dr(21.3, "T13"), protrude=est(0.8, "sheet", 0.4)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        c="drw",
        src="T13",
        tol=0.3,
        base="rear panel",
        solids=[dict(xy=[[f2(-(a - 619.7)), f2(-(b - 14.7))] for a, b in op], h=0.8)],
    ),
    material="steel sheet",
    colour=MET,
    finish="bright",
    refs=[("T13", "outline"), ("T_REAR", "photo"), ("TR12", "real unit, close")],
    build=["Flat plate with one ear for a screw."],
)
P.part(
    "rca_plate_t",
    "Plate of a pair of RCA sockets",
    "other",
    dict(w=dr(26.3, "T13"), hgt=dr(17.3, "T13"), protrude=est(0.5, "sheet", 0.3)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        c="drw",
        src="T13",
        tol=0.3,
        base="rear panel",
        solids=[dict(xy=[[f2(a - 580.0), f2(-(b - 17.2))] for a, b in rp], h=0.5)],
    ),
    material="steel sheet",
    colour=MET,
    finish="bright",
    refs=[("T13", "outline"), ("T_REAR", "photo"), ("TR12", "real unit, close")],
    build=["Flat plate with an ear for a screw above the middle."],
)
P.part(
    "switch_input_t",
    "INPUT SELECT switch",
    "switch",
    dict(w=dr(14.2, "T14"), hgt=dr(10.0, "T14"), protrude=est(0.5, "slide level with the field", 0.5)),
    dims=dict(window_w=dr(8.2, "T14"), window_h=dr(5.4, "T14")),
    look=dict(type="switch", style="slide_horizontal", positions=2),
    profile=dict(
        kind="solids",
        c="drw",
        src="T14",
        tol=0.4,
        base="line of the ends; the field lies 2.2 mm behind it",
        solids=[
            dict(box=[14.1, 9.9, 0.8], at=[0, 0, -3.0]),
            dict(box=[8.2, 5.4, 0.05], at=[0, 0, -2.2], colour="#050505"),
            dict(box=[2.5, 3.0, 1.0], at=[1.0, 0, -2.2], colour="#2c2c2e"),
        ],
    ),
    material="plastic",
    colour="#161617",
    finish="satin black",
    motion=dict(kind="slide", axis="x", positions=2),
    refs=[("T14", "outline"), ("T_FRONT", "photo")],
    build=["Frame, dark window, small slide."],
)
for k in (
    "rca",
    "rca_red",
    "knob_vol",
    "usb_b",
    "dc_jack",
    "switch_power",
    "cord_hook",
    "kensington_slot",
    "jack_635",
    "jack_35",
):
    see(
        P,
        k,
        ("T13" if k != "jack_635" and k != "jack_35" else "T14", "on this unit"),
        ("T_REAR" if k[:4] != "jack" else "T_FRONT", "on this unit"),
    )


def recolour(part, **m):
    for s in P.parts[part]["profile"]["solids"]:
        if s.get("colour") in m.values():
            pass
        for a, b_ in m.items():
            if s.get("colour") == "#" + a[1:]:
                s["colour"] = b_


recolour("key_wide_green", _ffc92e=GRN)
recolour("key_small_grey", _26272a="#6c6b70")
for k in ("knob_l_grey", "knob_auto"):
    recolour(k, _0d0d0e="#56565a")
for s in P.parts["needle_pad"]["profile"]["solids"][1:]:
    s["colour"] = "#77777b"
P.part(
    "slot_floor",
    "Dark strip under a channel fader slot",
    "other",
    dict(w=est(6, "hidden", 2), d=est(54, "hidden", 2), h=est(0.5, "hidden", 0.3)),
    look=dict(type="other"),
    profile=dict(kind="solids", c="est", src="T_TOP", tol=2, base="underside", solids=[dict(box=[6, 54, 0.5])]),
    material="foam or plastic (est)",
    colour="#060606",
    finish="matt black",
    refs=[("T_TOP", "the slots look black"), ("TR31", "real unit")],
    build=["Flat strip; only stops the view into the case."],
)
# ==== 6. PLACES (all from the drawing of page 15)
pl, put = P.place, P.put
S0 = lambda i, dx=0: (drw(f2(T[i].x + dx), "T15", i, 0.15), drw(f2(T[i].y), "T15", i, 0.15))
P.move("joint_1", dr(245.0), dr(154.05))
P.move("joint_2", dr(435.0), dr(154.05))
SC = lambda n=9: dict(dots=n, r_mm=9.05)
for S, dx, A, n in (("deck_left", 0, "AC", "1"), ("deck_right", 410.0, "BD", "2")):
    c = lambda part, i, f, name, **k: put(
        part, f"{S}.{i}", S0(f, dx) if isinstance(f, str) else (dr(f[0] + dx), dr(f[1])), S, name, **k
    )
    fx = f"fx{n}"
    e = lambda part, i, f, name, **k: put(part, f"{fx}.{i}", S0(f, dx), fx, name, **k)
    pl("fx_panel", f"{fx}.panel", dr(122.9 + dx), dr(41.3), H - 0.02, parent="top_cover")
    e("key_small_grey", "mode", "F481", "Effect mode: advanced or chained", label="ADVANCED", sublabel="CHAINED")
    for j, f in (("advanced", "F515"), ("chained", "F514")):
        pl("lamp_small", f"{fx}.lamp_{j}", *S0(f, dx), H - 0.0, parent="top_cover")
    for i, k, q, t in (
        ("dry_wet", "F14", "F453", "DRY/WET"),
        ("knob_1", "F130", "F467", "1"),
        ("knob_2", "F198", "F469", "2"),
        ("knob_3", "F266", "F471", "3"),
    ):
        e("knob_l_grey", i, k, "Effect " + t.lower(), label=t, scale=SC())
        e("key_wide_amber", i + "_key", q, "Effect key " + t.lower(), light=AMB)
    for j, f in enumerate(("F495", "F493", "F479")):
        e("key_small_grey", f"select_{j + 1}", f, f"Select / back {j + 1}", cap_text=str(j + 1), group_label="SELECT/BACK")
    pl("deck_frame", f"{S}.deck_frame", *S0("F500", dx), H - 0.8, parent="top_cover")
    for j, f in enumerate(("F475", "F477")):
        c("key_wide_green", f"deck_{A[j].lower()}", f, f"Deck {A[j]}", cap_text=A[j], group_label="DECK", light=GRN)
    c("knob_l_grey", "filter", "F334", "Filter", scale=SC())
    c("key_wide_amber", "filter_on", "F473", "Filter on", cap_text="FILTER", light=AMB)
    c("key_small_red", "function", "F483", "Function of the touch strip", label="FUNCTION", light=RED)
    c("needle_pad", "needle_search", "F529", "Needle search", label="NEEDLE SEARCH")
    c("key_loop", "loop_in", "F447", "Loop in", label="IN", sublabel="IN ADJUST", light=AMB)
    c("key_loop", "loop_out", "F450", "Loop out", label="OUT", sublabel="OUT ADJUST", light=AMB)
    c("key_wide_amber", "active", "F455", "Loop active", cap_text="ACTIVE", light=AMB)
    c("key_small_grey", "move_mode", "F485", "Move or hot cue", label="MOVE", sublabel="HOT CUE")
    c("key_small_amber", "mode", "F487", "Mode / delete", label="MODE", sublabel="DELETE", light=AMB)
    for j, f in (("move", "F531"), ("hot_cue", "F533")):
        pl("lamp_small", f"{S}.lamp_{j}", *S0(f, dx), H - 0.02, parent="top_cover")
    for j, (f, t) in enumerate((("F459", "size down"), ("F461", "size up"), ("F463", "backward"), ("F465", "forward"))):
        c(
            "key_wide_amber",
            f"hot_cue{j + 1}",
            f,
            f"Move: {t}; hot cue {j + 1} / {j + 5}",
            label=str(j + 1),
            sublabel=str(j + 5),
            light=AMB,
        )
    x, y = S0("F399", dx)
    pl("auto_dish", f"{S}.auto_dish", x, y, H - 2.2, parent="top_cover")
    c("knob_auto", "auto_loop", "F399", "Auto loop / move grid", label="AUTO LOOP", sublabel="MOVE GRID")
    c("key_small_red", "key_lock", "F489", "Key lock", label="KEY LOCK", light=RED)
    c("key_small_grey", "tempo_range", "F491", "Tempo range", label="TEMPO RANGE")
    x, y = S0("F502", dx)
    pl("shift_frame", f"{S}.shift_frame", x, y, H - 0.8, parent="top_cover")
    c("key_shift", "shift", "F457", "Shift", cap_text="SHIFT", z_base=H - 0.8)
    c("key_cue", "cue", "F440", "Cue", cap_text="CUE", light="#ffb21a")
    c("key_play", "play", "F432", "Play / pause", label="PLAY/PAUSE", light="#6fe03a")
    x, y = S0("F537", dx)
    pl("tempo_field", f"{S}.tempo_field", x, y, H - 2.6, parent="top_cover")
    c(
        "tempo_cap",
        "tempo",
        "F642",
        "Tempo slider",
        label="TEMPO",
        z_base=H - 2.6,
        slot=dict(x=f2(227.0 + dx), y0=178.0, y1=282.0, w=2.0),
        scale=dict(x0=f2(218 + dx), x1=f2(236 + dx), y0=180.0, y1=280.0, ticks=51, major_every=5),
    )
    x, y = S0("F403", dx)
    pl("jog_well", f"{S}.jog_well", x, y, H - 4.0, parent="top_cover")
    c("jog_dial", "jog", "F403", "Jog wheel", light="#ff3b3b")
    pl("jog_plate", f"{S}.jog_plate", x, y, H + 10.6, parent=f"{S}.jog")
b = lambda part, i, f, name, **k: put(part, f"browser.{i}", S0(f), "browser", name, **k)
for L, f in (("C", "F1777"), ("A", "F2112"), ("B", "F2481"), ("D", "F3022")):
    b("key_wide_black", f"load_{L.lower()}", f, f"Load deck {L}", label="LOAD", cap_text=L)
b("key_small_black", "tree", "F3078", "Tree", label="TREE")
b("key_small_black", "rec", "F3081", "Favorites / rec", label="FAVORITES", sublabel="REC")
x, y = S0("F3084")
pl("browse_dish", "browser.dish", x, y, H - 2.6, parent="top_cover")
b("browse_knob", "browse", "F3084", "Browse, push: view", label="BROWSE", sublabel="VIEW")
m = lambda part, i, f, name, **k: put(
    part, f"mixer.{i}", S0(f) if isinstance(f, str) else (dr(f[0]), dr(f[1])), "mixer", name, **k
)
for L, x, gn, eq, f1, f2_, fc, cue, sy, ma, sw in (
    ("C", 267.0, "F1775", ("F1828", "F1896", "F1964"), "F1818", "F1820", "F1816", "F3143", "F1821", "F1823", "F2031"),
    ("A", 308.0, "F2110", ("F2197", "F2265", "F2333"), "F2187", "F2189", "F2185", "F3145", "F2190", "F2192", "F2400"),
    ("B", 372.0, "F2479", ("F2532", "F2600", "F2668"), "F2522", "F2524", "F2520", "F3147", "F2525", "F2527", "F2941"),
    ("D", 413.0, "F3020", ("F2738", "F2806", "F2874"), "F3063", "F3065", "F3061", "F3149", "F3066", "F3068", "F3070"),
):
    k = f"ch_{L.lower()}."
    m("knob_s", k + "gain", gn, f"Gain {L}", label="GAIN", scale=dict(dots=6, r_mm=8.0))
    for f, t in zip(eq, ("HI", "MID", "LOW")):
        m("knob_l", k + t.lower(), f, f"{t.capitalize()} {L}", label=t, group_label="EQ", scale=dict(dots=8, r_mm=9.05))
    pl("fx_field", f"mixer.{k}fx_field", *S0(fc), H - 0.02, parent="top_cover")
    m("key_small_amber", k + "fx1", f1, f"Effect 1 on {L}", cap_text="1", group_label="FX", light=AMB)
    m("key_small_amber", k + "fx2", f2_, f"Effect 2 on {L}", cap_text="2", group_label="FX", light=AMB)
    m("key_wide_amber", k + "cue", cue, f"Headphone cue {L}", cap_text="CUE", light=AMB)
    m("key_small_amber", k + "sync", sy, f"Sync {L}", label="SYNC", light=AMB)
    m("key_small_red", k + "master", ma, f"Tempo master {L}", label="MASTER", light=RED)
    pl("slot_floor", f"mixer.{k}slot_floor", dr(x), dr(223.6), H - 7.0, parent="top_cover")
    m(
        "fader_cap",
        k + "fader",
        (x, 225.5),
        f"Channel fader {L}",
        label=L,
        slot=dict(x=x, y0=199.6, y1=247.6, w=3.0),
        scale=dict(x0=x - 12.5, x1=x + 12.5, y0=203.5, y1=247.6, ticks=11, major_every=10),
    )
    m("switch_two", k + "fader_start", sw, f"Fader start {L}", label="OFF ON", group_label="CH FADER START")
m("knob_s", "main_volume", "F1702", "Main volume", label="VOL", group_label="MAIN", scale=dict(dots=6, r_mm=8.0))
m("knob_s", "phones_mix", "F1559", "Headphones mix", label="MIX", group_label="HEADPHONES", scale=dict(dots=6, r_mm=8.0))
m("knob_s", "phones_volume", "F1632", "Headphones volume", label="VOL", group_label="HEADPHONES", scale=dict(dots=6, r_mm=8.0))
m(
    "crossfader_cap",
    "crossfader",
    (340.0, 285.5),
    "Crossfader",
    orientation="horizontal",
    slot=dict(y=285.5, x0=318.4, x1=366.5, w=3.0),
    scale=dict(x0=318.5, x1=361.5, y0=273.0, y1=298.0, ticks=11, major_every=10),
)
# rear and front
zz = lambda z: f2(z + 36)
for i, x in (("rear.master2_l", 573.1), ("rear.master2_r", 587.0), ("rear.aux_l", 541.6), ("rear.aux_r", 555.5)):
    P.move(i, dr(x, "T13"), dr(zz(14.75), "T13"))
P.move("rear.aux_vol", dr(523.5, "T13"), dr(zz(14.7), "T13"))
for j, x in ((1, 580.05), (2, 548.55)):
    pl("rca_plate_t", f"rca_plate_{j}", dr(x, "T13"), 2.2, dr(zz(17.2), "T13"), parent="chassis", face="rear")
    P.move(f"screw_rca_{j}", dr(x, "T13"), 1.7)
    next(i for i in P.items if i["id"] == f"screw_rca_{j}")["z"] = dr(zz(22.0), "T13")
pl("trs_plate", "trs_plate", dr(619.7, "T13"), 2.2, dr(zz(14.7), "T13"), parent="chassis", face="rear")
pl(
    "screw_socket",
    "screw_rear_1",
    photo(600.0, "T_REAR", "ear of the plate", 1),
    1.4,
    photo(zz(13.0), "T_REAR", "ear of the plate", 1),
    parent="trs_plate",
    face="rear",
)
for i, x in (("l", 613.5), ("r", 632.5)):
    put(
        "jack_trs",
        f"rear.master1_{i}",
        (dr(x, "T13"), dr(zz(14.7), "T13")),
        "rear",
        f'Master out 1, {"left" if i == "l" else "right"}, TRS',
        face="rear",
        label="MASTER OUT 1 (TRS)",
    )
put(
    "switch_input_t",
    "front.input_select",
    (dr(563.5, "T14"), dr(zz(12.6), "T14")),
    "front",
    "Input select: aux or mic",
    face="front",
    label="INPUT SELECT",
)
put("knob_vol", "front.mic_vol", (dr(583.5, "T14"), dr(zz(14.1), "T14")), "front", "Microphone volume", face="front", label="VOL")
P.change("front.mic2", label="MIC", name="Microphone, 6.3 mm")
P.item("front.mic2")["name"] = "Microphone, 6.3 mm"

# ==== 7. PRINT: every filled mark of the drawing in its true outline, every word at its true size
from collections import defaultdict

INV = ("F692", "F688", "F689", "F690", "F691", "F3111", "F646")
KNOB = [
    (
        f'{i["id"]}',
        float(i["a"] if not hasattr(i["a"], "v") else i["a"].v),
        float(i["b"] if not hasattr(i["b"], "v") else i["b"].v),
    )
    for i in P.items
    if i.get("face") == "top" and i["part"].startswith("knob_")
]
skip = (
    {
        "F3100",
        "F539",
        "F1803",
        "F2138",
        "F2507",
        "F3048",
        "F2172",
        "F3115",
        "F3116",
        "F3117",
        "F3118",
        "F3119",
        "F3120",
        "F693",
        "F435",
        "F436",
        "F437",
        "F438",
    }
    | {f"F{n}" for n in range(647, 685)}
    | {"F685", "F686", "F687"}
)
TWIN = [(f["x"], f["y"], f["w"], f["h"]) for i, f in T.F.items() if i in skip]
groups = defaultdict(list)
INVB = []
for i, f in T.F.items():
    x, y, w, h = f["x"], f["y"], f["w"], f["h"]
    if f["fill"] not in ("#231f20", "#010202") or not (0 < y < 308) or not f.get("pts") or len(f["pts"]) < 2:
        continue
    if (
        i in skip
        or any(abs(x - 410 - a) < 0.3 and abs(y - b) < 0.3 and abs(w - c) < 0.2 and abs(h - d) < 0.2 for a, b, c, d in TWIN)
        or x < 24
        or x > 656
        or 340 < y
    ):
        continue
    if i in INV or any(abs(x - 410 - T[j].x) < 0.3 and abs(y - T[j].y) < 0.3 and abs(w - T[j].w) < 0.2 for j in INV):
        INVB.append((x, y, w, h))
        continue
    if w > 200 or h > 200:
        continue
    near = min(KNOB, key=lambda q: math.hypot(q[1] - x, q[2] - y))
    r = math.hypot(near[1] - x, near[2] - y)
    if r < 7.0:
        continue
    fd = [q for q in (267, 308, 372, 413) if abs(x - q) < 14] if 200 < y < 250 else []
    key = (
        f"scale of {near[0]}"
        if r < 11.5 and max(w, h) < 3
        else (
            f"lines of the channel fader at x {fd[0]}"
            if fd
            else (
                f"lines of the tempo slider at x {227 if x < 340 else 637}"
                if 178 < y < 283 and min(abs(x - 227), abs(x - 637)) < 10.9
                else "lines of the crossfader" if 272 < y < 299 and abs(x - 340) < 23 else f"mark {i}"
            )
        )
    )
    if f["kind"] == "line":  # only a middle line and a width
        a, b_ = f["x0"], f["y0"]
        groups[key].append([[a, b_], [f["x1"], b_], [f["x1"], f["y1"]], [a, f["y1"]]])
    else:
        groups[key].append([[float(a), float(b_)] for a, b_ in f["pts"]])
for k, L in groups.items():
    X = [p[0] for o in L for p in o]
    Yy = [p[1] for o in L for p in o]
    P.print(
        "printed_icon",
        [f2(min(X)), f2(min(Yy)), f2(max(X)), f2(max(Yy))],
        "T15",
        icon=k,
        outlines=[[[f2(a), f2(b_)] for a, b_ in o] for o in L],
        color=LIGHT,
        **(
            {"level": -2.15}
            if k.startswith("lines of the tempo")
            else {"level": 0.05} if max(Yy) < 66 and (39 < min(X) and max(X) < 207 or 449 < min(X) and max(X) < 617) else {}
        ),
    )
for x, y, w, h in INVB:
    P.print(
        "printed_box",
        [f2(x - w / 2), f2(y - h / 2), f2(x + w / 2), f2(y + h / 2)],
        "T15",
        color="#d6d6d6",
        corner_r=0.3,
        **({"level": 0.05} if y < 30 and not 240 < x < 440 else {}),
    )
for dx in (0, 410.0):
    P.print(
        "printed_frame", [f2(49.2 + dx), 55.0, f2(70.0 + dx), 63.0], "T15", line_mm=0.4, corner_r=0.1, color=LIGHT, level=0.05
    )
    for a, b_ in ((57.9, 65.0), (57.9, 76.0)):
        pass
    P.print(
        "printed_box",
        [f2(38.24 + dx), 182.88, f2(47.76 + dx), 186.13],
        "T15",
        color="#d6d6d6",
        corner_r=0.2,
        level=1.5,
        note="on the key",
    )
    o = [T.F[i]["pts"] for i in ("F435", "F436")] + [
        [[T[i].x0, T[i].y0], [T[i].x1, T[i].y0], [T[i].x1, T[i].y1], [T[i].x0, T[i].y1]] for i in ("F437", "F438")
    ]
    P.print(
        "printed_icon",
        [f2(39.9 + dx), 278.4, f2(50.1 + dx), 281.6],
        "T15",
        icon="play arrow, stroke, two bars",
        outlines=[[[f2(a + dx), f2(b_)] for a, b_ in q] for q in o],
        color="#57d62e",
        level=1.5,
        note="on the key, lit",
    )
    # touch strip
    P.print(
        "printed_icon",
        [f2(79.0 + dx), 76.5, f2(191.0 + dx), 84.5],
        "T15",
        icon="scale of the touch strip: two arrow tips, four long and 36 short lines",
        outlines=[[[f2(a + dx), f2(b_)] for a, b_ in T.F[i]["pts"]] for i in ("F647", "F648")]
        + [
            [
                [f2(T[f"F{n}"].x0 + dx), f2(T[f"F{n}"].y0)],
                [f2(T[f"F{n}"].x1 + dx), f2(T[f"F{n}"].y0)],
                [f2(T[f"F{n}"].x1 + dx), f2(T[f"F{n}"].y1)],
                [f2(T[f"F{n}"].x0 + dx), f2(T[f"F{n}"].y1)],
            ]
            for n in range(649, 688)
        ],
        color=LIGHT,
        level=-1.58,
    )
for x0, y0, x1, y1, yy in ((324.0, 52.5, 356.0, 87.7, 57.7), (324.0, 91.3, 356.0, 155.1, 96.4)):
    P.print("printed_frame", [x0, y0, x1, y1], "T15", line_mm=0.4, color=LIGHT)
    P.print("printed_line", [x0, yy - 0.2, x1, yy + 0.2], "T15", points=[[x0, yy], [x1, yy]], line_mm=0.4, color=LIGHT)
for x in (287.5, 392.5):
    P.print(
        "printed_frame",
        [x - 4.8, 16.7, x + 4.8, 26.3],
        "T15",
        line_mm=0.8,
        corner_r=1.2,
        color="#f4f4f4",
        note="white ring round the key",
    )
WKEY = {"FILTER": 1.5, "ACTIVE": 1.5, "CUE": 1.5, "SHIFT": 1.5}
nw = 0
for t in T.data["text"]:
    x, y, w, cap, s = t["x"], t["y"], t["w"], t["size_mm"] * 0.716, t["text"].replace("  ", " ").replace("/ ", "/").strip()
    if t["size_mm"] > 10 or not 0 < y < 308 or not s:
        continue
    if s == "FX1" and x > 340:
        s = "FX2"
    on = None
    col = LIGHT
    if s in ("FILTER", "ACTIVE", "SHIFT") or s == "CUE" and 160 < y < 170:
        on, col = 1.5, "#5b4410" if s != "SHIFT" else "#39393b"
    elif s == "CUE" and y > 235:
        on, col = 1.5, "#ff9d1c"
    elif s in "ABCD" and len(s) == 1 and y < 40:
        on, col = 1.5, ("#2c6a20" if x < 240 or x > 440 else "#f2f2f2")
    elif s in "123" and len(s) == 1 and (abs(x % 410 - 112.5) < 1 and y < 62 or 146 < y < 150):
        on, col = 1.5, ("#dcdcde" if y < 62 else "#5b4410")
    elif s in ("BACK", "REC", "MOVE GRID") or s in "5678" and len(s) == 1 and 129 < y < 131:
        on, col = (0.06 if s == "BACK" else None), "#343436"
    elif s == "TEMPO" and y > 280:
        on = -2.15
    elif (
        s in ("FX1", "FX2", "DRY/WET", "SELECT/", "ADVANCED", "CHAINED")
        or (16 < y < 62 and (39 < x < 207 or 449 < x < 617))
        or s == "FX"
    ):
        on = 0.05
    P.text(
        s,
        [f2(x - w / 2), f2(y - cap / 2), f2(x + w / 2), f2(y + cap / 2)],
        src="T15",
        color=col,
        **({"level": on} if on is not None else {}),
    )
    nw += 1
P.brand([258.0, 292.5, 295.5, 299.5], "T15", "maker logo")
P.brand([369.5, 292.5, 412.5, 299.5], "T_TOP", "logo of the DJ software")
P.text("DJ CONTROLLER", [564.5, 7.1, 595.9, 8.9], src="T_TOP", color=LIGHT)
P.brand([598.5, 5.6, 622.5, 9.6], "T_TOP", "product name: write the neutral name of your model here")
P.brand([2.0, 64.0, 15.0, 244.0], "T15", "maker word, grey, along the left end, read from the left", level=-20)
P.brand([665.0, 64.0, 678.0, 244.0], "T15", "maker word, grey, along the right end", level=-20)
P.print(
    "printed_icon",
    [85.0, 3.8, 93.2, 10.1],
    "T15",
    icon="sign of the power switch on the rear: pressed and not pressed",
    outlines=[[[a, 3.9], [a + 0.5, 3.9], [a + 0.5, 10.0], [a, 10.0]] for a in (88.15, 90.4)]
    + [[[86.0, 9.6], [88.4, 9.6], [88.4, 10.0], [86.0, 10.0]], [[90.4, 9.6], [93.0, 9.6], [93.0, 10.0], [90.4, 10.0]]],
    color=LIGHT,
)
for D_, src, face in ((R, "T13", "rear"), (FR, "T14", "front")):
    for t in D_.data["text"]:
        if t["y"] > 36:
            continue
        s = " ".join(t["text"].split())
        cap = t["size_mm"] * 0.716
        P.text(
            s,
            [f2(t["x"] - t["w"] / 2), f2(t["y"] + 36 - cap / 2), f2(t["x"] + t["w"] / 2), f2(t["y"] + 36 + cap / 2)],
            src=src,
            face=face,
            color="#d8d8d8",
        )
P.brand([290, 42.0, 390, 57.2], "T13", "maker logo", face="rear")
P.print(
    "printed_frame",
    [174.0, 44.0, 243.5, 61.0],
    "T_REAR",
    face="rear",
    line_mm=0.3,
    color="#c8c8c8",
    note="type label: put your own data here",
)
for x in (78.0,):
    P.print(
        "printed_line",
        [90.8, 51.0, 101.0, 51.4],
        "T14",
        face="front",
        points=[[90.8, 51.1], [101.0, 51.1]],
        line_mm=0.4,
        color="#d8d8d8",
    )
P.print(
    "printed_line",
    [589.6, 50.0, 600.2, 50.3],
    "T14",
    face="front",
    points=[[589.6, 50.1], [600.2, 50.1]],
    line_mm=0.4,
    color="#d8d8d8",
)
P.print(
    "printed_line",
    [529.6, 50.6, 533.8, 51.0],
    "T13",
    face="rear",
    points=[[529.6, 50.8], [533.8, 50.8]],
    line_mm=0.4,
    color="#d8d8d8",
)

# ==== 8. CAMERAS, GAPS, BRIEF
P.cams.clear()
for k, f in (("TYL", "cam-y3"), ("TYR", "cam-y4"), ("TYA", "cam-y2")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Inside: pictures were looked for, none found; see the exploded views of the DDJ-S1.",
    "No large maker picture at an angle was found for this unit, so the angled views are photos of a used unit from Japan; heights rest on its own front and rear drawing and on the DDJ-S1, whose case, jogs, knobs and keys are the same pieces.",
    "The depth of the sunk frames (DECK, SHIFT), of the tempo field and of the jog well was estimated, as on the DDJ-S1.",
    "Left and right end: pictures were looked for; only slanted photos exist (TR52, TU2, TR04). Their curve comes from the front and rear drawing.",
    "Underside: two sale photos show the same steel plate and the same feet as the DDJ-S1; its measures were taken from there.",
    "Rear label and radio signs are small brand and law marks: their places are blank zones.",
    "The maker picture was coloured brightly; real photos show a darker grey. The colour here lies between the two.",
]
P.brief = dict(
    summary="Large gunmetal grey controller on two trough-shaped feet: two decks with 132 mm jogs, a four-channel mixer with coarse grain between two fine joints, a dark effect panel over each deck.",
    start_from="Case, feet, jogs, knobs, keys and sliders are those of the DDJ-S1 packet.",
    new_shapes=[
        "Dark effect panels and FX fields.",
        "Sunk DECK frames.",
        "Two 6.3 mm sockets with hexagon nuts on a bright plate.",
    ],
)
P.play = [
    "DECK keys choose which of two decks each side controls (A or C, B or D).",
    "PLAY/PAUSE, CUE, jog and TEMPO slider: transport.",
    "IN, OUT, ACTIVE and AUTO LOOP: loops. MODE with the four keys: size, move or hot cues.",
    "FX panel: dry/wet and three effect knobs with keys.",
    "Mixer: GAIN, HI, MID, LOW, FX 1 and 2, CUE, SYNC, MASTER, fader for four channels; crossfader.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
