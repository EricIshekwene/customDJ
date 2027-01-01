"""Vestax PDX-3000 (first version, 2007) packet.  Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
The PDX-3000 has the case, feet, keys, faders and arm of the PDX-2000 (measured before): its own manual draws the same outline to 0.3 mm.
New here: strobe platter, height gauge and cone base of the arm, black finish with lower-case words, MIDI socket."""

import copy, json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from derive import Derived
from quick import paint, ink

ID = "vestax-pdx-3000"
P = Derived("vestax-pdx-2000", ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT, sister="PDX-2000", planes=False)
f2 = lambda v: round(float(v), 2)
# ==== 1. SOURCES
M, M2 = "manual/ve-pdx-3000-manual-pdf.pdf", "manual/ve-pdx-3000mkii-manual-pdf.pdf"
P.source(
    "K5",
    M,
    page=5,
    title="PDX-3000 owner's manual p.4 (pdf page 5): line drawings from above and from the rear",
    tag="drw",
    tol=0.3,
)
P.source("K15", M, page=15, title="PDX-3000 owner's manual p.14: specifications")
P.source("K6", M, page=6, title="PDX-3000 owner's manual p.5: platter, mat and headshell")
P.source(
    "K2", M2, page=5, title="PDX-3000MKII owner's manual p.4: the same drawings as in the PDX-3000 manual", tag="drw", tol=0.3
)
U = "photo/imageflux_2026_10_10_17_"
for k, n, t in (
    ("U27", "51_27", "whole unit"),
    ("U31", "51_31", "front left corner"),
    ("U35", "51_35", "front right corner"),
    ("U37", "51_37", "control field"),
    ("U39", "51_39", "platter edge and light socket"),
    ("U42", "51_42", "start keys"),
    ("U44", "51_44", "power switch"),
    ("U48", "51_48", "arm from above"),
    ("U50", "51_50", "arm base"),
    ("U52", "51_52", "arm end and rest"),
    ("U02", "52_02", "platter slope, turning"),
    ("U18", "52_18", "arm from the rear"),
    ("U33", "52_33", "rear"),
    ("U35R", "52_35", "rear panel, left half"),
    ("U37R", "52_37", "rear panel, right half"),
    ("U42R", "52_42", "arm base, gauge and lock"),
    ("U45", "52_45", "platter middle"),
):
    P.source(k, U + n + ".jpg", title="Used PDX-3000MKII (same case and arm): " + t, tag="photo", tol=1)
P.source("H1", "photo/8thstreet_69195_hr1.jpg", title="Shop picture of the PDX-3000MKII straight from above", tag="photo", tol=1)
P.source(
    "BLK",
    "photo/djworx_REVIEW-Vestax-PDX-3000.jpg",
    title="First PDX-3000, close: black finish with a checker pattern, name print",
    tag="photo",
    tol=1,
)
P.source(
    "MIX",
    "photo/djworx_vestax-pdx3000-21.jpg",
    title="First series, PDX-3000Mix (other arm): prints and finish of the control field",
    tag="photo",
    tol=1,
)
for n in ("06", "07", "08", "09", "10"):
    P.source("C" + n, f"photo/co_20170118003{n}.jpg", title="Used PDX-3000MKII from Japan, view " + n, tag="photo", tol=1)
P.source(
    "AF", "photo/audiofanzine_vestax-pdx-3000-mkii-104413.jpg", title="PDX-3000MKII, whole unit at an angle", tag="photo", tol=1
)
T, R = P.drawing("work/top.json", "K5"), P.drawing("work/rear.json", "K5")
dr = lambda v, how="read on the drawing", tol=0.3: drw(f2(v), "K5", how, tol)
ph = lambda v, src="U27", how="solved photo", tol=1: photo(f2(v), src, how, tol)
es = est
# ==== 2. WHAT IT IS
P.identity = dict(
    brand="Vestax",
    model="PDX-3000",
    maker="Vestax Corporation",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=pub(2007, "K5", "the manual is dated May 2007"),
    status="discontinued",
    naming='Show as "in the style of a direct drive scratch turntable with a straight arm"; never as the maker\'s product.',
    colours=["black with a faint checker pattern"],
    versions=[
        dict(name="PDX-3000 (measured here)", print="small letters, name between two lines"),
        dict(name="PDX-3000Mix", differs="S-shaped arm, otherwise the same"),
        dict(
            name="PDX-3000MKII (2010)",
            differs="dark grey metallic without checker pattern; words in capitals; red lines at the ends of the pitch scale; same case, keys, platter and straight arm",
        ),
    ],
)
B = P.bodyd["published"]
for k, v in (
    ("width_mm", pub(454, "K15")),
    ("depth_mm", pub(365, "K15", "does not fit the drawing (375.0)")),
    ("height_mm", pub(162, "K15", "state of the arm is not said")),
    ("weight_kg", pub(9.5, "K15")),
):
    B[k] = v.tag() if hasattr(v, "tag") else dict(v=float(v), c="pub", src="K15")
P.checks.clear()
P.check("depth of the top drawing at the published width against the PDX-2000", 375.02, 375.3, "MT", 0.4)
P.check("strobe slots counted on the drawing: one each 2 degrees", 180, 180, "K5", 0.1)
P.check("distance of the two RCA sockets, rear drawing against the PDX-2000", 14.0, 14.0, "MR", 0.2)
P.check("height of the case top in the rear drawing", 85.8, 85.8, "MR", 0.4)
BLK_, SIL, WHT = "#1b1b1d", "#b9bbbe", "#e8e8e8"
FIN = "black paint, satin, with a faint checker pattern of squares about 5.5 mm: every second square is a little lighter"
P.materials = [
    dict(part="case and top", material="moulded plastic and metal (est)", finish=FIN, color=BLK_, src="BLK"),
    dict(
        part="platter",
        material="cast aluminium",
        finish="black, silver top edge, bright strobe slots",
        color="#18181a",
        src="U39",
    ),
    dict(part="tonearm", material="aluminium", finish="satin dark grey to black", color="#2a2b2d", src="U48"),
]
P.specs = dict(
    motor="direct drive, quartz",
    start_time_s=0.5,
    starting_torque_kgcm=2.7,
    speeds=["33 1/3", "45"],
    fine_pitch="+-10 %, 100 mm fader",
    ultra_pitch="+-50 %, 45 mm fader",
    power="AC 120 V or AC 230 V, 10 W",
    weight_kg=9.5,
    arm_height="9 mm range",
    stylus_pressure="0 to 7 g",
)
P.io = [
    dict(panel="rear", what="OUTPUT RCA", count=2),
    dict(panel="rear", what="ground", count=1),
    dict(panel="rear", what="REMOTE mini jack", count=1),
    dict(panel="rear", what="MIDI in", count=1),
    dict(panel="rear", what="mains cord, fixed", count=1),
    dict(panel="top", what="socket for the stylus light", count=1),
]
P.bodyd["engine"].update(body_color=BLK_, face_color=BLK_, top_color=BLK_, legend_color=WHT, top_roughness=0.5, top_metalness=0.1)


# ==== 3. COLOURS
def col(c, fin, *ids):
    for i in ids:
        P.parts[i]["colour"] = c
        P.parts[i]["finish"] = fin


col(
    BLK_,
    FIN,
    "case",
    "top_cover",
    "skirt",
    "platter_collar",
    "arm_platform",
    "sunk_dish",
    "pot_dish",
    "ultra_well",
    "hinge_holder",
    "headshell_stand",
    "light_jack",
    "rest_post",
    "power_frame",
)
col("#c9cbce", "satin silver", "start_cap", "speed_key", "small_key")
col("#2e2f31", "satin, dark grey", "gimbal_block", "counterweight", "arm_tube", "arm_neck")
col("#232426", "satin black, fine knurl", "pressure_ring")
col("#c6c8cb", "satin silver; black line across the ridge", "fine_cap")
col("#19191b", "matt black felt", "slip_mat")
col("#d0cdc2", "bright", "gimbal_screw")
for i in ("arm_tube", "locking_nut", "headshell", "rear_shaft"):
    P.parts[i]["colour"] = P.parts[i]["colour"] if i != "rear_shaft" else "#2a2b2d"
P.parts["light_jack"]["profile"]["solids"][1]["colour"] = "#b9b4a8"
for s in P.parts["ultra_well"]["profile"]["solids"]:
    s.pop("colour", None) if s.get("colour", "").lower() in ("#9fa1a4", "#b4b6b9") else None
P.parts["slip_mat"]["size"].update(dia=dr(284.5, "edge of the black field"))
# ==== 4. PLATTER
n_ = math.hypot(14.0, 12.5)
slots = []
for i in range(180):
    a = math.radians(2 * i)
    r = 158.2
    slots.append(
        dict(
            box=[2.4, 13.9, 0.25],
            r=1.19,
            at=[f2(r * math.sin(a)), f2(-r * math.cos(a)), 8.16],
            axis=[round(14.0 / n_ * math.sin(a), 4), round(-14.0 / n_ * math.cos(a), 4), round(12.5 / n_, 4)],
            colour="#dfe1e2",
            metal=True,
        )
    )
old = P.parts["platter"]
import re

ref = old["references"][:1]
plat = dict(
    kind="solids",
    base="90.1 above the desk",
    c="drw",
    src="K5",
    tol=0.4,
    solids=[
        dict(
            rz=[
                [0, 14.7],
                [138, 14.7],
                [138, 4],
                [150, 0],
                [163.6, 0],
                [164.0, 0.4],
                [164.0, 1.7],
                [151.5, 15.7],
                [151.5, 16.5],
                [150.6, 18.2],
                [148.6, 19.7],
                [145.0, 20.7],
                [0, 20.7],
            ]
        ),
        dict(cyl=[24.5, 14], at=[-37.9, -57.7, 12], cut=True),
        dict(cyl=[24.5, 14], at=[39.5, 62.3, 12], cut=True),
    ]
    + slots
    + [
        dict(
            rz=[
                [142.3, 20.5],
                [145.0, 20.72],
                [148.65, 19.72],
                [150.65, 18.22],
                [151.55, 16.5],
                [151.5, 16.3],
                [142.3, 20.3],
                [142.3, 20.5],
            ],
            colour="#d5d7d9",
            metal=True,
        )
    ]
    + [
        dict(rz=[[q, 20.6], [q + 0.9, 20.6], [q + 0.9, 20.73], [q, 20.73], [q, 20.6]], colour="#0c0c0d")
        for q in (94, 106, 116, 127)
    ],
)
P.drop("deck.platter", "deck.platter_screw_1", "deck.platter_screw_2")
P.part(
    "strobe_platter",
    "Platter with strobe slots",
    "platter",
    dict(dia=dr(328.0, "rim"), h=dr(20.7, "rim to top")),
    dims=dict(
        slots=dr(180, "counted: 2 degrees apart", 0),
        slot_w=dr(2.4, "slot", 0.2),
        slot_len=dr(13.9, "slot, along the slope", 0.2),
        hole_dia=ph(24.5, "U27", "finger hole", 1.2),
        slope_top_dia=dr(303, "slope"),
    ),
    look=dict(type="turntable_platter"),
    profile=plat,
    material="cast aluminium",
    colour="#1c1c1e",
    finish="black, satin; silver ring on the edge; slots bright",
    motion=dict(kind="rotate", axis="z"),
    refs=[
        ("K5", "top and rear drawing"),
        ("U39", "slots, close"),
        ("U44", "slots and ring, close"),
        ("U27", "top without the mat"),
        ("U45", "middle and grooves"),
    ],
    detail=[
        "180 rounded slots stand on the slope, one each 2 degrees.",
        "Top: four thin grooves, two finger holes opposite each other, two screws beside the spindle.",
    ],
    build=["Turned body as on the PDX-2000.", "Slots: flat rounded bars on the slope.", "Silver ring round the top edge."],
)
P.place("strobe_platter", "deck.platter", 192.0, 177.3, 90.1, parent="body")
P.part(
    "platter_bolt",
    "Screw of the platter",
    "screw",
    dict(dia=ph(6.2, "U45", "against the spindle 7.1", 0.8), h=es(1.0, "sunk", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.1, 0], [3.1, 0.5], [2.5, 0.9], [0, 1.0]]),
            dict(box=[3.4, 0.8, 0.05], at=[0, 0, 1.0], colour="#222222"),
            dict(box=[0.8, 3.4, 0.05], at=[0, 0, 1.0], colour="#222222"),
        ],
        base="platter",
        c="photo",
        src="U45",
        tol=0.8,
    ),
    material="steel",
    colour="#c9c9c9",
    finish="bright",
    refs=[("U45", "close"), ("U27", "places")],
    build=["Flat head with a cross."],
)
for i, (x, y) in enumerate(((181.0, 162.8), (204.5, 199.0))):
    P.place(
        "platter_bolt", f"deck.platter_bolt_{i + 1}", ph(x, "U27"), ph(y, "U27"), f2(110.8), face="top", parent="deck.platter"
    )
# ==== 5. ARM BASE
P.drop(
    "tonearm.base",
    "tonearm.base_screw_1",
    "tonearm.base_screw_2",
    "tonearm.height_lock.screw",
    "tonearm.column",
    "tonearm.collar",
)
PX, PY = 387.3, 87.3


def pocket(f):
    return [[f2(a - 387.4), f2(b - 87.0)] for a, b in T.F[f]["pts"]]


P.part(
    "cone_base",
    "Cone base of the arm with six pockets",
    "other",
    dict(dia=dr(82.8, "rim"), h=dr(15, "rim to the sleeve")),
    dims=dict(pockets=dr(6, "counted", 0)),
    look=dict(type="arm_height_ring"),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [41.4, 0],
                    [41.4, 2.3],
                    [36.5, 5.2],
                    [31, 7.4],
                    [25.5, 9.0],
                    [20.5, 10.1],
                    [16.0, 10.8],
                    [15.2, 11.2],
                    [15.0, 15.0],
                    [0, 15.0],
                ]
            )
        ]
        + [dict(xy=pocket(f), h=12, at=[0, 0, 2.6], cut=True) for f in ("F298", "F299", "F300", "F301", "F302", "F303")],
        base="88.0 above the desk",
        c="drw",
        src="K5",
        tol=0.6,
    ),
    material="cast metal",
    colour="#242527",
    finish="satin dark grey, slightly rough",
    refs=[("K5", "top and rear drawing"), ("U50", "from above"), ("U18", "from the rear"), ("U42R", "from the left")],
    detail=["Each pocket has one steep side and a flat floor."],
    unknown=["Depth of the pockets is an estimate (floor just over the rim)."],
    build=["Turned cone, six pockets cut into it."],
)
P.place("cone_base", "tonearm.base", PX, PY, 88.0, parent="tonearm.ring_plate")
P.part(
    "base_screw",
    "Screw in the arm base",
    "screw",
    dict(dia=ph(5.2, "U50", "against the base", 0.8), h=es(1.0, "flat head", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.6, 0], [2.4, 0.8], [0, 1.0]]),
            dict(box=[3, 0.7, 0.05], at=[0, 0, 0.95], colour="#0a0a0a"),
            dict(box=[0.7, 3, 0.05], at=[0, 0, 0.95], colour="#0a0a0a"),
        ],
        base="pocket floor",
        c="photo",
        src="U50",
        tol=0.8,
    ),
    material="steel",
    colour="#4a4a4c",
    finish="black, worn",
    refs=[("U50", "right rear"), ("H1", "front"), ("U18", "rear")],
    build=["Flat head with a cross."],
)
for i, (x, y) in enumerate(((0, 36), (31.2, -18), (-31.2, -18))):
    P.place(
        "base_screw",
        f"tonearm.base_screw_{i + 1}",
        ph(PX + x, "H1" if i == 0 else "U50"),
        ph(PY + y, "H1" if i == 0 else "U50"),
        90.6,
        parent="tonearm.base",
        face="top",
        rot=20 * i,
    )
P.part(
    "side_screw",
    "Slotted screw at the rear of the arm base",
    "screw",
    dict(dia=dr(5.0, "circle"), h=es(1.5, "head", 0.6)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.0, 4.5], at=[0, 0, -3]), dict(box=[0.8, 5.0, 0.06], at=[0, 0, 1.5], colour="#222")],
        base="wall of the rear pocket",
        c="drw",
        src="K5",
        tol=0.6,
    ),
    material="brass, plated",
    colour="#cfc5a2",
    finish="bright",
    refs=[("K5", "rear drawing"), ("U33", "real unit")],
    build=["Round head with one slot."],
)
P.parts["side_screw"]["profile"]["solids"][1]["colour"] = "#222222"
P.place(
    "side_screw",
    "tonearm.side_screw",
    dr(387.3),
    es(65.0, "inner wall of the pocket", 3),
    dr(93.8),
    axis=(0, -1, 0),
    parent="tonearm.base",
)
P.part(
    "hub",
    "Hub of the arm with the pointer of the height gauge",
    "other",
    dict(dia=dr(32.7, "foot of the hub"), h=dr(7.0, "hub")),
    dims=dict(pointer_len=dr(27, "from the middle to the gauge"), pointer_t=es(2.2, "plate", 0.8)),
    look=dict(type="other", style="arm hub"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [16.35, 0], [16.35, 0.5], [15.3, 7.0], [0, 7.0]]),
            dict(pts=[[-8, 0], [8, 0], [8, 2.2], [-8, 2.2]], d=24, at=[-18, 9.5, -1.6], turn=-61),
        ],
        base="hub foot",
        c="drw",
        src="K5",
        tol=0.8,
    ),
    material="cast metal",
    colour="#2a2b2d",
    finish="satin dark grey",
    motion=dict(kind="slide", axis="z", range_mm=9),
    refs=[("K5", "rear drawing, hub"), ("U42R", "pointer plate"), ("U50", "from above")],
    detail=["A flat plate reaches from the hub to the gauge; its edge shows the height on the rings."],
    build=["Short cone, flat plate to the gauge."],
)
P.parts["hub"]["profile"]["solids"][1] = dict(
    xy=[[-10, 13], [-16, -3], [-30.5, 9.0], [-32.0, 13.5], [-30, 18.5], [-25, 20.0], [-21, 18.5]], h=2.2, at=[0, 0, -4.6]
)
P.parts["hub"]["profile"]["solids"].append(dict(cyl=[31, 5.5], at=[0, 0, -5]))
UPZ = 2.5  # the arm of the measured unit stands 2.5 mm over the lowest place, which the manual draws
P.place("hub", "tonearm.hub", PX, PY, ph(99.8 + UPZ, "U27", "block 108.9 to 138.5 on the solved photo", 1), parent="tonearm.base")
P.part(
    "gauge",
    "Height gauge",
    "other",
    dict(dia=dr(9.8, "circle"), h=ph(22.5, "U33", "against its width", 1.5)),
    dims=dict(rings=ph(5, "U42R", "white rings", 0), ring_pitch=ph(2.5, "U33", "pitch", 0.3)),
    look=dict(type="other", style="post with rings"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [4.9, 0], [4.9, 22.1], [4.5, 22.5], [0, 22.5]])]
        + [
            dict(rz=[[4.0, q], [4.95, q], [4.95, q + 0.5], [4.0, q + 0.5], [4.0, q]], colour="#efefef")
            for q in (9.3, 11.8, 14.3, 16.8, 19.3)
        ],
        base="arm base",
        c="photo",
        src="U33",
        tol=1,
    ),
    material="plastic",
    colour="#101011",
    finish="gloss black, white rings",
    refs=[("U42R", "close"), ("U33", "from the rear"), ("K5", "place")],
    build=["Cylinder with five white rings."],
)
P.place("gauge", "tonearm.height_gauge", dr(360.3), dr(102.0), ph(88.8, "U33", "top at 111", 1.5), parent="tonearm.base")
kn = [
    dict(
        path=[
            [f2(6.35 * math.cos(math.radians(a))), f2(6.35 * math.sin(math.radians(a))), 12.5],
            [f2(6.35 * math.cos(math.radians(a))), f2(6.35 * math.sin(math.radians(a))), 24.6],
        ],
        dia=0.6,
    )
    for a in range(0, 360, 10)
]
P.part(
    "height_bolt",
    "Thumb screw for the arm height",
    "screw",
    dict(dia=dr(12.9, "head, from both views", 1), h=dr(25, "shank and head", 1.5)),
    dims=dict(head_len=dr(13, "from both views", 1), shank_dia=dr(4.9, "shank", 0.4), slot_w=ph(1.2, "U42R", "slot", 0.3)),
    look=dict(type="tonearm_lock", metal=True),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.45, 0], [2.45, 12.0], [5.9, 12.1], [6.4, 12.6], [6.4, 24.5], [5.9, 25.0], [0, 25.0]])]
        + kn
        + [dict(box=[14, 1.2, 1.6], at=[0, 0, 24.0], cut=True)],
        base="inner end",
        c="drw",
        src="K5",
        tol=1,
    ),
    material="brass, nickel plated",
    colour="#c9c3ad",
    finish="bright, knurled",
    motion=dict(kind="rotate", axis="own axis"),
    refs=[("K5", "top and rear drawing"), ("U42R", "close"), ("U33", "from the rear")],
    build=["Shank, knurled head with a slot in its end."],
)
P.place(
    "height_bolt",
    "tonearm.height_lock.screw",
    ph(370.5),
    ph(77.7),
    ph(89.9),
    axis=(-0.705, -0.577, 0.41),
    rot=35,
    parent="tonearm.base",
)
# arm: same pieces as the PDX-2000; the solved photo gives their height and lean
SL = 0.0245
az = lambda y: 122.3 + SL * (y - PY)
ax = lambda y: PX - 0.0225 * (y - PY)
V, Rv = (-0.0225, 0.9994, SL), (0.0225, -0.9994, -SL)
for i, y, a in (
    ("neck", 100.0, V),
    ("tube", 92.7, V),
    ("rear_shaft", 78.4, Rv),
    ("counterweight", 58.5, Rv),
    ("pressure_ring", 63.6, Rv),
    ("locking_nut.nut", 217.5, V),
):
    q = P.item("tonearm." + i)
    q.update(x=ph(ax(y)), y=ph(y), z=ph(az(y), "U27", "line through block, rest and nut on the solved photo", 1), axis=list(a))


def lift(i, dz, axis=None):
    q = P.item(i)
    q["z"] = ph(float(q["z"]) + dz)
    if axis:
        q["axis"] = axis


lift("tonearm.block", -11.7)
lift("tonearm.bearing_screw_l", -11.7)
lift("tonearm.bearing_screw_r", -11.7)
S_ = [0.0, -0.0121, 0.9999]
lift("tonearm.headshell.shell", 0.4, S_)
lift("tonearm.headshell.finger_lift", 3.9)
lift("tonearm.headshell.nut_l", 3.7, S_)
lift("tonearm.headshell.nut_r", 3.7, S_)
lift("tonearm.cartridge", 3.6)
lift("tonearm.arm_rest.saddle", -2.2)
lift("tonearm.arm_clamp.strap", -2.2)
P.parts["rest_post"]["profile"]["solids"][1]["box"][2] = 5.2
P.parts["rest_post"]["size"]["h"] = ph(30.5, "U27", "arm height at the rest", 1)
for q in P.items:
    if q.get("parent") in ("tonearm.column", "tonearm.collar"):
        q["parent"] = "tonearm.hub"
for g in P.groups:
    m = g["control"].get("made_of")
    if m:
        g["control"]["made_of"] = [
            ("tonearm.hub" if i in ("tonearm.collar", "tonearm.column") else i)
            for i in m
            if i not in ("tonearm.base_screw_1", "tonearm.base_screw_2") and not (i == "tonearm.column")
        ]
# ==== 6. REAR
P.part(
    "midi_din",
    "MIDI socket, five poles",
    "socket",
    dict(dia=ph(15.0, "U33", "against the RCA sockets", 1), protrude=es(0.8, "shell edge", 0.4)),
    look=dict(type="socket", style="din5"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[6.4, 0], [7.5, 0], [7.5, 0.6], [7.0, 0.8], [6.4, 0.8], [6.4, 0]], colour="#8d8f92", metal=True),
            dict(cyl=[12.9, 0.2], colour="#0a0a0b"),
        ]
        + [
            dict(
                cyl=[1.5, 0.25],
                at=[f2(4.3 * math.cos(math.radians(a))), f2(-4.3 * math.sin(math.radians(a))), 0],
                colour="#b9a26a",
            )
            for a in (0, 45, 90, 135, 180)
        ],
        base="rear panel",
        c="photo",
        src="U33",
        tol=1,
    ),
    material="steel and plastic",
    colour="#111113",
    finish="black, metal shell",
    refs=[("U37R", "close, MKII"), ("U33", "place, MKII"), ("K5", "manual: drawn as a small round socket at x 182")],
    unknown=["Seen on the MKII only; the first version is only drawn, in a simplified way."],
    build=["Ring, dark face, five holes in an arc."],
)
P.put(
    "midi_din",
    "rear.midi",
    (ph(164, "U33", "between remote and mains clamp", 2), ph(60.5, "U33", "against the RCA sockets", 1.5)),
    "rear",
    "MIDI in",
    label="MIDI",
    face="rear",
    face_y=12.7,
)
for i, x in enumerate((156.5, 171.5)):
    P.place("platter_bolt", f"rear.midi_screw_{i + 1}", ph(x, "U33"), 12.7, ph(53.3, "U33"), face="rear", parent="rear.panel")
P.drop_prints(
    lambda p: p.get("kind") not in ("printed_lines",) and not (p.get("text") in ("R", "L", "OUTPUT", "REMOTE")), face="rear"
)
rt = lambda t, x, z, w, h: P.text(
    t, [f2(x - w / 2), f2(z - h / 2), f2(x + w / 2), f2(z + h / 2)], src="U33", face="rear", color=WHT
)
rt("MIDI", 164, 48.9, 8.5, 2.3)
rt("MODEL NO. PDX-3000", 129.5, 61.3, 33, 2.0)
rt("50/60Hz", 129.5, 57.8, 14, 2.0)
rt("SERIAL NO.", 194, 69.3, 14, 1.8)
P.print(
    "printed_fill",
    [172, 59.0, 215, 66.6],
    "U33",
    face="rear",
    color="#f2f2ef",
    note="white sticker for the serial number; leave empty",
)
P.print("printed_frame", [221.5, 40.5, 279.5, 66.4], "U33", face="rear", line_mm=0.4, corner_r=3, color=WHT)
P.print("printed_frame", [109, 55.6, 150, 68.6], "U33", face="rear", line_mm=0.4, corner_r=0.8, color=WHT)
P.brand([112, 62.8, 147, 67.8], "U33", "maker logo", face="rear")
for p in P.prints["rear"]:
    if p.get("color"):
        p["color"] = WHT if p["kind"] != "printed_fill" else p["color"]
for i in ("rear.cord_clamp", "rear.mains_cord"):
    q = P.item(i)
    if "ready" in q:
        P.move(i, ph(122, "U37R", "against the MIDI socket", 2), ph(44.5, "U37R", "against the MIDI socket", 2))
    else:
        q["x"] = ph(122, "U37R", "against the MIDI socket", 2)
q = P.item("rear.cord_clamp")
if "ready" not in q:
    q["z"] = ph(44.5, "U37R", "against the MIDI socket", 2)
for t in P.parts["mains_cord"]["profile"]["path"][:3]:
    t[2] = f2(t[2] - 11.3)
for p in P.prints["rear"]:
    d = {"OUTPUT": 3.0, "R": 2.8, "L": 2.8}.get(p.get("text"), 0)
    if d:
        p["rect"] = [p["rect"][0], f2(p["rect"][1] + d), p["rect"][2], f2(p["rect"][3] + d)]
# ==== 7. PRINT ON THE TOP (own manual; the PDX-2000's words and mat print go)
mat = lambda p: p.get("kind") in ("printed_arc_text", "printed_dots") or (p.get("kind") == "printed_icon")
P.drop_prints(
    lambda p: p.get("kind") in ("printed_text", "brand_mark")
    or mat(p)
    or (p.get("kind") == "printed_path" and "groove" not in (p.get("note") or ""))
    or (p.get("kind") == "printed_line" and p["rect"][1] > 310 and p["rect"][0] < 400 if "rect" in p else False),
    face="top",
)
for p in P.prints["top"]:
    p["color"] = "#0b0b0c" if "groove" in (p.get("note") or "") else WHT
box = lambda x0, y0, x1, y1: (
    lambda F: [
        f2(min(f["x0"] for f in F)),
        f2(min(f["y0"] for f in F)),
        f2(max(f["x0"] + f["w"] for f in F)),
        f2(max(f["y0"] + f["h"] for f in F)),
    ]
)(
    [
        f
        for f in T.F.values()
        if "w" in f
        and f["x0"] > x0
        and f["y0"] > y0
        and f["x0"] + f["w"] < x1
        and f["y0"] + f["h"] < y1
        and f["w"] < 6
        and f["h"] < 6.5
    ]
)
for t, b in (
    ("pitch", (414, 222, 428, 228)),
    ("-10%", (424, 228.5, 434.5, 232.7)),
    ("+10%", (423, 334, 434.5, 338)),
    ("ultra pitch", (358, 314.8, 379, 320)),
    ("reverse", (318, 321, 335, 327)),
    ("quartz lock", (340, 321, 363, 327)),
    ("torque", (373, 321, 388, 325.8)),
    ("S.I.M.", (375, 325.7, 387, 329.7)),
    ("break", (392, 321, 405, 325.8)),
    ("adjust", (392, 325.7, 406, 330.3)),
    ("mix", (367, 343.5, 375.5, 348)),
    ("pfm", (385.5, 343.5, 393.5, 348.6)),
    ("33rpm", (52, 321, 66, 326.4)),
    ("45rpm", (77, 326, 92, 331)),
    ("start / stop", (19, 341, 44, 347.5)),
    ("midi(mode)", (43, 346, 67, 352)),
    ("POWER", (29, 19, 45, 24)),
    ("OFF", (16, 33.5, 24, 39)),
    ("ON", (49, 33.5, 56.5, 39)),
):
    r = box(*b)
    dx, dy = (2.4, 3.2) if t in ("POWER", "OFF", "ON") else (0, 0.3)
    P.text(
        t, [f2(r[0] + dx), f2(r[1] + dy), f2(r[2] + dx), f2(r[3] + dy)], src="K5", color=WHT, **(dict(level=0.45) if dx else {})
    )
P.text("PDX-3000", [366.5, 285.7, 398.4, 290.5], src="K5", color="#c9cbcd", note="wide slanted letters")
P.brand([361.5, 274.0, 398.6, 281.6], "K5", "maker logo, red")
P.brand([197, 158, 331, 190], "K5", "maker logo on the slip mat, white")
line = lambda x0, y0, x1, y1, w=0.4, c=WHT: P.print(
    "printed_line",
    [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)],
    "K5",
    points=[[f2(x0), f2(y0)], [f2(x1), f2(y1)]],
    line_mm=w,
    color=c,
)
line(343.9, 283.3, 407.4, 283.3, 0.6, "#d9dadc")
for i in range(11):
    x = 345.1 + 4.8 * i
    line(x, 311.4, x, 314.8 if i % 5 == 0 else 313.6, 1.5 if i % 5 == 0 else 0.45)
line(343.6, 317.3, 346.6, 317.3, 0.4)
line(345.1, 315.8, 345.1, 318.8, 0.4)
line(392.1, 317.3, 395.1, 317.3, 0.4)
line(67.0, 349.8, 91.5, 349.8, 0.35)
line(67.0, 349.8, 67.0, 347.2, 0.35)
P.print(
    "printed_path",
    [371.6, 329.9, 391.4, 343.5],
    "K5",
    points=[
        [f2(381.5 + 9.3 * math.sin(math.radians(a))), f2(339.3 - 9.3 * math.cos(math.radians(a)))] for a in range(-115, 116, 10)
    ],
    line_mm=0.4,
    color=WHT,
    note="arc round the torque knob, an arrow at each end",
)
for s in (-1, 1):
    a = math.radians(115 * s)
    x, y = 381.5 + 9.3 * math.sin(a), 339.3 - 9.3 * math.cos(a)
    P.print(
        "printed_icon",
        [f2(x - 1.2), f2(y - 1.2), f2(x + 1.2), f2(y + 1.4)],
        "K5",
        icon="arrow head",
        outlines=[[[f2(x - 1.1), f2(y - 0.6)], [f2(x + 1.1), f2(y - 0.6)], [f2(x - 0.4 * s), f2(y + 1.3)]]],
        color=WHT,
    )
for k, n, l in (
    ("deck.start_stop", "Start and stop", "start / stop"),
    ("deck.speed_33", "33 rpm; with 45 rpm: MIDI mode", "33rpm"),
    ("deck.speed_45", "45 rpm; with 33 rpm: MIDI mode", "45rpm"),
    ("pitch.reverse", "Reverse play", "reverse"),
    ("pitch.quartz", "Quartz lock", "quartz lock"),
    ("pitch.start_speed", "Torque", "torque S.I.M."),
    ("pitch.brake_speed", "Brake speed", "break adjust"),
    ("pitch.ultra", "Ultra pitch, 50 %", "ultra pitch"),
    ("pitch.fine", "Pitch, 10 %", "pitch"),
):
    P.change(k, name=n, label=l, sublabel=None)
# ==== 8. CAMERAS, GAPS
P.cameras = {} if hasattr(P, "cameras") else None
P.camera_file("U27", "work/cam-used.json")
for k, f in (("C06", "cam-c06"), ("H1", "cam-h1"), ("U33", "cam-rear")):
    if os.path.exists(f"{P.raw}/work/{f}.json"):
        P.camera_file(k, f"work/{f}.json")
P.gaps = [
    "Only two small pictures of the first PDX-3000 were found (finish and name print). Shapes come from its own manual, from the PDX-2000 (same outline) and from photos of the PDX-3000MKII, whose manual shows the same drawings.",
    "Published depth 365 mm does not fit: the drawing gives 375.0, as for the PDX-2000. Published height 162 mm is not reproduced; it does not say how the arm stands.",
    "The manual draws the arm rest 35 mm nearer to the arm than it is and the power switch 3 mm off: both places were taken from photos.",
    "MIDI socket: the manual draws a small round socket at x 182; the MKII has a five-pole socket at x 164. The five-pole one is shown.",
    "Rear words of the first version are not known; they follow the MKII.",
    "Underside (bottom): pictures were looked for, none found; it is taken from the PDX-2000. Left and right end: no straight picture found; slanted photos show them as on the PDX-2000.",
    "Inside and the back of the platter are not measured.",
    "Checker pattern: its squares are about 5.5 mm; where it ends is not known.",
]
P.brief = dict(
    summary="Direct drive scratch turntable with a straight arm: the case of the PDX-2000 in black with a faint checker pattern, black platter with 180 bright slots, cone-shaped arm base with a height gauge.",
    start_from="vestax-pdx-2000: same case, feet, keys, faders and arm.",
    new_shapes=[
        "Platter with slots on its slope.",
        "Cone base with six pockets, hub with pointer plate, gauge with five rings, slanted thumb screw.",
        "Five-pole MIDI socket.",
    ],
)
P.play = [
    "START / STOP, 33 and 45; both speed keys together switch MIDI mode on.",
    "PITCH fader 10 %, ULTRA PITCH fader 50 %.",
    "REVERSE, QUARTZ LOCK; knobs for torque and brake time.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
