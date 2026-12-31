"""Pioneer DJ DDJ-SZ2 packet.  Run from the packet folder:  python3 tools/packet.py
It needs the private raw folder (manual, maker pictures, converted drawings); see sources.json. The DDJ-SZ and DDJ-RZ share the case size.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "pioneer-dj-ddj-sz2"
P = Packet(ID, raw=os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID), kit=KIT)

# ==== 1. SOURCES ==========================================================================================================
M, Q = "manual/DDJ-SZ2_DRI1425A_manual.pdf", "manual/DDJ-SZ2_DRH1411A_quickstart_manual.pdf"
for k, p, t in (
    ("M10", 10, "deck section and browser section, seen from above"),
    ("M18", 18, "mixer section, seen from above"),
    ("M26", 26, "mixer section with headphones, seen from above"),
    ("M14", 14, "effect section, seen from above; front panel detail; jog display"),
    ("M8", 8, "front panel drawing"),
    ("M7", 7, "rear panel drawing"),
):
    P.source(k, M, page=p, title=f"Operating instructions p.{p}: {t}", tag="drw", tol=0.15 if p in (7, 8) else 0.1)
P.source("M12", M, page=12, title="Operating instructions p.12: what the mixer controls are called")
P.source("Q14", Q, page=14, title="Quick start guide p.14: specifications")
P.source("FLAT", "photo/pioneerdj_ddj-sz2_1.png", title="Maker picture, straight from above, 3584 px", tag="photo", tol=0.15)
P.source("HERO", "photo/pioneerdj_ddj-sz2_2.png", title="Maker picture, three-quarter view from the front right, 3500 px")
P.source("FRONT", "photo/pioneerdj_ddj-sz2_3.png", title="Maker picture, straight from the front, 3500 px", tag="photo", tol=0.15)
P.source("REAR", "photo/pioneerdj_ddj-sz2_4.png", title="Maker picture, straight from the rear, 3500 px", tag="photo", tol=0.3)
P.source("HIGH", "photo/pioneerdj_ddj-sz2_5.png", title="Maker picture, from the front and above, 3500 px")
P.source(
    "REAL",
    "photo/pioneerdj_pro-ddjszflt_1.png",
    title="Maker studio photo of the real unit in its flight case, lights on, 4291 px",
    tag="photo",
)
P.source("DARK", "17BBF3BD-63A0-4897-9F4A-8FFDC8D93289.jpg", title="Maker photo in the dark, straight from above, all lights on")
P.source("CU_USB", "A7F51B3C-76E6-4B37-8296-64C7702D7104.jpg", title="Maker close-up: USB keys, input switch, FX keys")
P.source("CU_XF", "679CC81A-47DA-4BC3-9E62-B9E54C18C9DC.jpg", title="Maker cutaway: crossfader with its cap")
P.source("CU_FLIP", "7D423F89-7F3B-4069-89A1-E8D746395B37.jpg", title="Maker close-up: pads, mode keys, SLOT, FLIP")
P.source("CU_LOOP", "81D3B8E3-538A-4B7F-A0C2-DBF5D22747C9.jpg", title="Maker close-up: loop keys and end of the tempo slot")
P.source("CU_OSC", "298B3237-3FE1-471B-8010-2F04A0DB41BE.jpg", title="Maker close-up: oscillator keys and knobs, fader cap")
P.source("CU_JOG", "92B7FED2-A617-42F9-85E2-FE2A5ACC894E.jpg", title="Maker close-up: right jog from above")
P.source("CU_JOG2", "326AF17C-C594-4EB9-82ED-C34672F12C0E.jpg", title="Maker close-up: right jog at an angle")
P.source("CU_PADS", "850371A3-C00B-4DC6-9EEA-8550959BBF2F.jpg", title="Maker close-up: right pads at an angle")
P.source("CU_KEY", "C2AEE8D9-5D5E-49CF-863B-26A7B10897D0.jpg", title="Maker close-up: CENSOR, SLIP, KEY UP, needle search")
P.source("CU_FX", "A5692E03-AA49-4C6A-B3B0-62B9F7C3172F.jpg", title="Maker photo: FX knobs, ON and TAP keys, needle search strip")
P.source("CU_COLOR", "6339DBB1-F8F0-4D41-8679-5A2D1CC8C93D.jpg", title="Maker close-up: ECHO, JET, PITCH, FILTER")
P.source("CU_METER", "DE3CA947-A664-4A59-9529-6A4A539859BE.jpg", title="Maker close-up: master level meter, KEY keys, deck keys")
for k, f, t in (
    ("USED_R", "reverb_tt0j9amz5vwmfohkodfu", "right end"),
    ("USED_L", "reverb_fsjtv7uaocjn854atz3q", "left end"),
    ("USED_REAR", "reverb_bhyjq39vwht8mbef9wmi", "rear wall from above"),
    ("USED_PADS", "reverb_fjj7kdpps66av0fi75pl", "right pads, not lit"),
    ("USED_MIX", "reverb_guw78so7twnn8m5nfvmr", "upper mixer"),
    ("USED_MID", "reverb_bx9hlrqe8zkohwq3ku6s", "middle of the mixer"),
    ("USED_LOW", "reverb_ejarnfyteg3cpxulozjs", "lower mixer"),
    ("USED_DECK", "reverb_cepq7b5acxvwk4z38baq", "upper left deck"),
    ("USED_DECK2", "reverb_xjgxuiuybin1ther1e5d", "upper right deck"),
    ("USED_JOG", "reverb_auhxt34d4vhnht6yl2xb", "right jog"),
    ("USED_LEFT", "reverb_og1z73klxnsy43a5kqac", "left deck, lower part"),
):
    P.source(k, f + ".jpg", title=f"Real used unit, photo from a sold listing: {t}")
P.source("SM", "service/DDJSZ2.pdf", title="DDJ-SZ2 service parts list with exploded views", kind="manual")
T, X, F, R = (
    P.drawing("work/deck.json", "M10"),
    P.drawing("work/mixer.json", "M18"),
    P.drawing("work/front.json", "M8"),
    P.drawing("work/rear.json", "M7"),
)
f2 = lambda v: round(float(v), 2)

# ==== 2. BODY =============================================================================================================
W, D = drw(870.0, "M10", "case edge to case edge", 0.1), drw(
    409.94, "M10", "case without the rear sockets and the front knob; the same in five drawings", 0.1
)
H, FOOT = drw(78.03, "M8+M7", "line of the top face in the front and in the rear drawing", 0.1), drw(
    2.03, "M8", "underside of the bottom tray above the desk", 0.1
)
DX, DP = 558.00, 558.72  # right deck = left deck + DX (controls); plate edge, its screws + DP
TOTAL = drw(98.43, "M7", "pointer of the FX knobs", 0.15)
P.identity = dict(
    brand="Pioneer DJ",
    model="DDJ-SZ2",
    maker="Pioneer DJ Corporation (now AlphaTheta)",
    category="controller",
    decks=4,
    mixer_channels=4,
    year_released=pub(2016, "M10", "the manual is (c) 2016"),
    status="discontinued",
    naming='Show as "in the style of a 4-channel DJ controller"; never as the maker\'s product.',
    colours=["black DDJ-SZ2", "gold DDJ-SZ2-N"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(1.25, "M10", "the vertical corners are cut at 45 degrees, 1.25 mm"),
    published=dict(
        width_mm=pub(870, "Q14"),
        depth_mm=pub(419.5, "Q14", "includes 3.6 mm of rear sockets and 5.9 mm of the front knob"),
        height_mm=pub(98.4, "Q14", "desk to the top of the knob pointers"),
        weight_kg=pub(10.7, "Q14"),
    ),
    measured=dict(
        overall_height_mm=TOTAL,
        front_wall_lower_edge_z=drw(22.03, "M8", "lower edge of the front wall and of both ends"),
        rear_wall_lower_edge_z=drw(10.12, "M7", "the rear wall reaches lower than the front wall"),
        top_edge_r=drw(6.1, "M8", "round edge along both ends"),
        bottom_edge_r=drw(3.0, "M8", "lower edge of both ends"),
    ),
    feet=dict(count=5, shape="oblong pads: four outer ones carry the unit, one in the middle hangs 0.5 mm above the desk"),
    engine=dict(
        body_color="#1b1b1c",
        face_color="#141415",
        top_color="#232324",
        legend_color="#f2f2f2",
        legend_dim_color="#b4b4b4",
        top_roughness=0.38,
        top_metalness=0.75,
    ),
    modules=[
        dict(id="deck_left", x=[8.14, 303.1], finish="brushed black aluminium, hairlines left to right"),
        dict(id="mixer", x=[305.11, 564.87], finish="brushed black aluminium, hairlines left to right"),
        dict(id="deck_right", x=[566.87, 861.8], finish="brushed black aluminium, hairlines left to right"),
    ],
    seams=[dict(x=304.1), dict(x=565.9)],
)
P.materials = [
    dict(
        part="three top plates",
        material="aluminium, brushed and black",
        finish="fine hairlines along x, satin; looks light grey where it mirrors a lamp",
        color="#232324",
        src="REAL",
    ),
    dict(part="upper case", material="moulded plastic (est)", finish="fine matt black", color="#1b1b1c", src="REAL"),
    dict(
        part="front and rear sheet", material="printed sheet let into the wall", finish="satin black", color="#141415", src="REAL"
    ),
    dict(part="jog plate", material="aluminium", finish="spun", color="#b9bbbe", src="REAL"),
]
P.specs = dict(
    power="AC 110 to 240 V, 50/60 Hz, 30 W, 0.4 W standby",
    audio="24 bit / 44.1 kHz, two USB audio interfaces",
    weight_kg=10.7,
    jog="206 mm, touch, adjustable feeling",
    pads="16 velocity sensitive RGB pads",
    crossfader="contactless (Magvel), feeling adjustable through the hole beside it",
    software="Serato DJ",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("AC IN, IEC C14 inlet", 1),
        ("USB type B", 2),
        ("MIC 1, combo XLR / 6.35 mm", 1),
        ("MIC 2, 6.35 mm TRS", 1),
        ("SIGNAL GND post", 2),
        ("CH3 and CH4 PHONO + LINE, RCA pairs", 4),
        ("CH1 and CH2 CD, RCA pairs", 2),
        ("BOOTH out, 6.35 mm TRS", 2),
        ("MASTER 2 out, RCA pair", 1),
        ("MASTER 1 out, XLR", 2),
        ("Kensington slot", 1),
        ("power switch", 1),
    )
] + [dict(panel="front", what="PHONES 6.35 mm", count=1), dict(panel="front", what="PHONES 3.5 mm", count=1)]
P.check("case width in the front drawing", F["F2309"].x0 * 0 + 870.0, 870, "Q14", 0.2)
P.check("overall height, desk to knob pointer", TOTAL, 98.4, "Q14", 0.5)
P.check("depth with the rear sockets and the front knob", 409.94 + 3.6 + 5.9, 419.5, "Q14", 0.2)


# ==== helpers =============================================================================================================
def runs(D_, a, b):
    return [f for f in D_.F.values() if a <= int(f["id"][1:]) <= b and f.get("pts")]


def side(D_, a, b, axis=None, base=None, eps=0.04, half="both", cut=None):
    """side outline [[radius, height], ...] of a round piece that the line art draws as many small strokes (a run of ids)"""
    base = float(H if base is None else base)
    S = runs(D_, a, b)
    if axis is None:
        axis = (min(f["x0"] for f in S) + max(f["x1"] for f in S)) / 2
    seg = [(p, q) for f in S for p, q in zip(f["pts"], f["pts"][1:]) if abs(p[1] - q[1]) > 1e-6]
    Z = []
    for z in sorted(p[1] for f in S for p in f["pts"]):
        if not Z or z - Z[-1] > 0.004:
            Z.append(z)
    out = []
    for z in Z:
        if cut is not None and z < cut:
            continue
        for e in (-0.002, 0.002):
            h = [p[0] + (q[0] - p[0]) * (z + e - p[1]) / (q[1] - p[1]) for p, q in seg if (p[1] - z - e) * (q[1] - z - e) < 0]
            if h:
                l, r = axis - min(h), max(h) - axis
                v = {"both": (l + r) / 2, "left": l, "right": r}[half]
                if not out or abs(out[-1][0] - v) > 0.01 or abs(out[-1][1] - (z - base)) > 0.01:
                    out.append([v, z - base])
    return simplify(out, eps)


def top(D_, a, b):
    return max(f["y1"] for f in runs(D_, a, b))


# ==== 3. CASE PIECES ======================================================================================================
P.part(
    "upper_case",
    "Upper case (control panel moulding)",
    "chassis",
    dict(w=W, d=D, h=H - drw(10.12, "M7", "lower edge of the rear wall")),
    dims=dict(
        pocket_w=drw(854.72, "M10", "pocket for the three plates, x 7.64 to 862.36"),
        pocket_d=drw(404.95, "M10", "pocket, y 2.48 to 407.43"),
        pocket_depth=est(1.5, "the plates lie level with the rim; as deep as a plate is thick", 0.5),
        pocket_corner_r=drw(1.5, "M10", "pocket corner"),
        end_edge_r=drw(6.1, "M8", "round top edge along both ends"),
        front_edge_bevel=drw(1.25, "M8+M10", "bevel along the front and rear top edge"),
        lower_edge_r=drw(3.0, "M8", "both ends"),
        front_wall_z0=drw(22.03, "M8", "lower edge of the front wall"),
        rear_wall_z0=drw(10.12, "M7", "lower edge of the rear wall"),
        front_recess_x0=drw(7.5, "M8", "recess for the front sheet"),
        front_recess_x1=drw(862.4, "M8", "recess for the front sheet"),
        front_recess_z0=drw(29.28, "M8", "recess"),
        front_recess_z1=drw(70.78, "M8", "recess"),
        rear_recess_x0=drw(14.3, "M7", "recess for the rear sheet"),
        rear_recess_x1=drw(856.2, "M7", "recess for the rear sheet"),
        rear_recess_z0=drw(16.87, "M7", "recess"),
        rear_recess_z1=drw(70.03, "M7", "recess"),
    ),
    profile=dict(
        kind="outline_xz",
        what="front elevation of the body above the bottom tray, from the desk",
        pts=[
            [0, 25.03],
            [0.88, 22.91],
            [3, 22.03],
            [867, 22.03],
            [869.12, 22.91],
            [870, 25.03],
            [870, 71.93],
            [869.5, 74.4],
            [868.2, 76.25],
            [866.3, 77.55],
            [863.9, 78.03],
            [6.1, 78.03],
            [3.7, 77.55],
            [1.8, 76.25],
            [0.5, 74.4],
            [0, 71.93],
        ],
        c="drw",
        src="M8",
        tol=0.2,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#1b1b1c",
    finish="fine matt black",
    detail=[
        "The top rim is 7.6 mm wide at both ends and 2.5 mm at the front and rear; the three plates lie inside it with a dark gap of 0.5 mm.",
        "Front wall: a printed sheet lies in a recess 0.75 mm (est) deep; the recess edge is a dark groove all round.",
        "The rear wall goes down to z 10.1, the front wall and both ends only to z 22; from there the lower tray steps back.",
        "Both ends carry the maker's name in raised letters (blank zone).",
    ],
    refs=[
        ("M8", "front outline"),
        ("M7", "rear outline"),
        ("M10", "plan, corners and pocket"),
        ("REAL", "front wall, edges and right end"),
        ("USED_R", "right end"),
    ],
    maker_part="DNK6681",
    build=[
        "Extrude the front outline along the full depth.",
        "Bevel the top edge at the front and the rear 1.25 mm, cut the four vertical corners 1.25 mm at 45 degrees.",
        "Cut the pocket for the three plates.",
        "Cut the recesses for the front and rear sheets.",
        "Take the rear wall down to z 10.1.",
    ],
    unknown=["wall thickness", "inside ribs"],
)
P.part(
    "bottom_tray",
    "Bottom chassis (lower tray)",
    "chassis",
    dict(
        w=drw(838.4, "M8", "tray at its upper edge, x 15.8 to 854.2"),
        d=est(400, "the front face steps back a few mm under the lip; the depth is not drawn", 8),
        h=drw(20.0, "M8", "z 2.03 to 22.03"),
    ),
    dims=dict(
        front_outline_run=drw(25.9, "M8", "x 15.8 to 41.7: both lower ends slope at 45 degrees and end round"),
        underside_w=drw(786.6, "M8", "flat underside, x 41.7 to 828.3"),
    ),
    profile=dict(
        kind="outline_xz",
        what="front elevation of the tray, height from its underside, x from its own middle",
        pts=[
            [-419.2, 20.0],
            [-404.0, 4.5],
            [-400.6, 1.75],
            [-397.0, 0.4],
            [-393.3, 0],
            [393.3, 0],
            [397.0, 0.4],
            [400.6, 1.75],
            [404.0, 4.5],
            [419.2, 20.0],
        ],
        c="drw",
        src="M8",
        tol=0.3,
    ),
    look=dict(type="chassis"),
    material="moulded plastic (est)",
    colour="#161617",
    finish="matt black",
    detail=[
        "Both lower ends slope inwards at 45 degrees: the unit seems to float.",
        "The front face of the tray steps back in the middle, between x 318 and 552, with sloping flanks.",
    ],
    refs=[("M8", "front outline"), ("M7", "rear outline"), ("FRONT", "front face")],
    maker_part="DNK6475",
    build=["Extrude the outline along the depth.", "Set the middle of the front face back."],
    unknown=["screw holes and vents of the underside"],
)
PLATE = dict(
    material="aluminium", colour="#232324", finish="brushed black, fine hairlines left to right, satin", look=dict(type="plate")
)


def plate(id, name, x0, x1, src, part, note):
    P.part(
        id,
        name,
        "plate",
        dict(
            w=drw(x1 - x0, src, "plate edge to edge"),
            d=drw(403.95, "M10", "y 2.98 to 406.93"),
            h=est(1.5, "usual sheet for a brushed plate", 0.5),
        ),
        dims=dict(corner_r=drw(1.0, "M10", "plate corner"), gap_w=drw(0.5, "M10", "dark gap between plate and case")),
        refs=[
            ("M10" if "deck" in id else "M18", "outline and every opening"),
            ("FLAT", "printing and finish"),
            ("REAL", "brushed surface"),
        ],
        detail=[note],
        maker_part=part,
        build=[
            "Flat plate, corners 1 mm.",
            "Cut the openings from assembly.json.",
            "Anisotropic brushed finish along x.",
            "Print the marks from dossier.json.",
        ],
        unknown=["true thickness"],
        **PLATE,
    )


plate("plate_left", "Left deck plate", 8.14, 303.10, "M10", "DAH3139", "Held by 27 black countersunk screws that can be seen.")
plate("plate_mixer", "Mixer plate", 305.11, 564.87, "M18", "DAH3138", "Held by 18 black countersunk screws that can be seen.")
plate(
    "plate_right",
    "Right deck plate",
    566.86,
    861.82,
    "M10",
    "DAH3140",
    "The same openings as the left plate, 558.0 mm further right, but no PANEL key; its edges and edge screws sit 558.72 mm further.",
)
P.part(
    "front_sheet",
    "Front sheet",
    "panel",
    dict(
        w=drw(852.0, "M8", "sheet x 9.0 to 861.0"),
        hgt=drw(37.0, "M8", "sheet z 31.53 to 68.53"),
        d=est(0.5, "printed sheet", 0.3),
    ),
    dims=dict(sunk_below_wall=est(0.75, "the recess edge is drawn 0.75 mm wide at 45 degrees", 0.3)),
    look=dict(type="panel"),
    material="printed sheet (est)",
    colour="#141415",
    finish="satin black, white print",
    refs=[("M8", "outline"), ("FRONT", "print"), ("REAL", "surface")],
    maker_part="DAH3141",
    build=["Flat sheet, set 0.75 mm behind the wall."],
    detail=["SUNK into the front wall, not raised."],
)
P.part(
    "rear_sheet",
    "Rear sheet",
    "panel",
    dict(
        w=drw(837.0, "M7", "sheet x 16.5 to 853.5"),
        hgt=drw(49.41, "M7", "sheet z 19.12 to 68.53"),
        d=est(0.5, "printed sheet", 0.3),
    ),
    dims=dict(
        sunk_below_wall=est(0.75, "as at the front", 0.3),
        corner_cut_mm=drw(21.1, "M7", "both lower corners are cut at 45 degrees from z 38.5"),
    ),
    look=dict(type="panel"),
    material="printed metal sheet (est)",
    colour="#121213",
    finish="satin black, white print",
    refs=[("M7", "outline"), ("REAR", "print and sockets")],
    maker_part="DAH3142, DAH3143, DAH3145",
    build=["Flat sheet with both lower corners cut at 45 degrees.", "Openings for every socket."],
    detail=["SUNK into the rear wall, not raised."],
)
P.part(
    "foot",
    "Foot, oblong rubber pad",
    "foot",
    dict(w=drw(40.0, "M8", "x 74.6 to 114.6"), d=est(12, "thin oblong pad in the parts drawing", 4), h=FOOT),
    look=dict(type="foot"),
    material="rubber sheet",
    colour="#0d0d0d",
    finish="matt",
    maker_part="DEC3557",
    refs=[("M8", "three across the front"), ("SM", "exploded view, piece 24")],
    build=["Flat oblong pad with round ends."],
    detail=["The parts drawing shows thin oblong pads."],
)
P.part(
    "screw_top",
    "Black countersunk screw, 2.6 x 8",
    "screw",
    dict(
        dia=photo(5.5, "FLAT", "head on the straight top picture", 0.15),
        h=est(0.3, "the head sits level with the plate; its rim stands proud by a hair", 0.2),
    ),
    dims=dict(cross_w=photo(2.7, "FLAT", "cross recess", 0.3), opening_dia=est(5.6, "countersink of the head", 0.3)),
    look=dict(type="screw"),
    material="steel, black zinc",
    colour="#1c1c1d",
    finish="black, small highlights",
    maker_part="CPZ26P080FTB",
    refs=[("FLAT", "every screw"), ("REAL", "heads lie in a shallow countersink")],
    build=["Countersunk head level with the plate.", "Cross recess."],
    detail=["Head lies in a shallow countersink with a bright rim."],
)

# ==== 4. JOG WHEEL ========================================================================================================
JX, JY = T["F1623"].x, T["F1623"].y
P.part(
    "jog_bezel",
    "Ring round the jog wheel",
    "bezel",
    dict(dia=T["F1634"].w, h=est(3.0, "only its slope down to the rim can be seen", 1.5)),
    dims=dict(opening_dia=T["F1634"].w, top_edge_dia=T["F1623"].w, inner_dia=T["F1640"].w),
    look=dict(type="bezel"),
    profile=dict(
        kind="revolve",
        rz=[[102.08, 0], [102.08, 1.0], [105.41, 2.75], [106.0, 3.0], [106.38, 2.9], [106.38, 0]],
        base="underside; its upper edge lies level with the plate",
        c="est",
        src="M10",
        tol=1.0,
    ),
    material="plastic (est)",
    colour="#4a4a49",
    finish="satin grey-black, its outer edge is a thin bright line",
    refs=[("M10", "three circles"), ("REAL", "slope and bright edge"), ("USED_JOG", "ring round the jog")],
    build=["Ring whose top slopes down to the jog.", "Bright outer edge 0.9 mm wide."],
    detail=["It does not rise above the plate: the front drawing shows no line above the top face."],
    unknown=["exact slope"],
)
JOG = [
    [101.04, -3.0],
    [101.04, 0.3],
    [100.72, 0.39],
    [100.72, 0.9],
    [100.45, 1.1],
    [90.19, 13.17],
    [88.0, 15.77],
    [87.6, 16.0],
    [87.09, 16.2],
    [86.2, 16.2],
    [86.2, 14.5],
]
P.part(
    "jog_rim",
    "Jog wheel rim with 24 finger hollows",
    "jog",
    dict(dia=T["F2431"].w, top_dia=T["F2428"].w, h=drw(16.2, "M8", "z 78.03 to 94.23")),
    look=dict(
        type="jog_wheel",
        style="scalloped metal display_centre",
        top_finish="metal",
        top_color="#c9cbcd",
        rim_color="#a9aaab",
        hub_color="#070708",
        scallops=24,
        scallop_len_mm=10.3,
        recess_dia=212.8,
        hub_dia=80.1,
        display_dia=80.1,
    ),
    dims=dict(
        opening_dia=T["F1640"].w,
        base_dia=T["F2431"].w,
        top_rounding_dia=T["F2427"].w,
        gap_to_ring=drw(1.04, "M10", "102.08 less 101.04"),
        scallop_count=drw(24, "M10", "counted", 0),
        scallop_pitch_deg=drw(15, "M10", "360 / 24", 0.05),
        first_scallop_deg=drw(0, "M10", "one hollow points to the rear, one to the player", 0.1),
        scallop_half_angle_bottom_deg=drw(6.0, "M10", "at radius 100.4", 0.05),
        scallop_half_angle_top_deg=drw(4.45, "M10", "at radius 90.2", 0.05),
        scallop_w_bottom=drw(21.0, "M10", "chord at radius 100.4"),
        scallop_w_top=drw(14.0, "M10", "chord at radius 90.2"),
        scallop_corner_r=drw(0.8, "M10", "upper corners"),
        scallop_top_h=drw(13.6, "M8", "upper edge z 91.65"),
        scallop_roof_middle_h=drw(11.1, "M8", "the roof of the hollow comes down to z 89.1 in the middle"),
        scallop_roof_depth=drw(2.5, "M8", "height of the roof face in the middle"),
    ),
    profile=dict(kind="revolve", rz=JOG, base="top face; it goes on below into the ring", c="drw", src="M8", tol=0.15),
    material="plastic, metallic paint",
    colour="#a9aaab",
    finish="fine satin silver-grey",
    maker_part="DNK6272",
    detail=[
        "Cone that leans in at 40 degrees from 202 mm at the foot to 174 mm at the top.",
        "24 hollows: 21 mm wide at the foot, 14 mm at the top, side edges curved, every hollow ends above in a crescent-shaped roof face that is 2.5 mm high in the middle and runs out to nothing at both sides.",
        "At the foot the hollows cut through the lower edge, so the lower edge is wavy.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("M8", "side view with the hollows"),
        ("M10", "plan with 24 hollows"),
        ("REAL", "hollows in studio light"),
        ("CU_JOG2", "at an angle"),
    ],
    build=["Revolve the profile.", "Cut 24 hollows with a cylinder that leans with the cone.", "Round the hollow edges 0.3 mm."],
)
P.part(
    "jog_light",
    "Clear light ring of the jog",
    "ring",
    dict(dia=T["F1726"].w, h=drw(2.05, "M8", "z 94.23 to 96.28")),
    dims=dict(top_dia=T["F1725"].w, inner_dia=T["F2432"].w, chamfer_h=drw(0.68, "M8", "z 95.6 to 96.28")),
    look=dict(type="ring", light="#2b55ff"),
    profile=dict(
        kind="revolve",
        rz=[[82.94, 0], [85.87, 0], [85.87, 1.37], [84.65, 2.05], [82.94, 2.05]],
        base="upper edge of the rim",
        c="drw",
        src="M8",
        tol=0.15,
    ),
    material="clear acrylic",
    colour="#2a2b2e",
    finish="polished; clear and dark when it is off",
    light=dict(
        colour="#2b55ff", where="glows blue all round, strongest at four places; looks violet-white where it mirrors a lamp"
    ),
    refs=[("M8", "side view"), ("M10", "two circles"), ("REAL", "lit"), ("CU_JOG", "from above")],
    build=["Ring with a sloping outer edge, clear, blue emission from inside."],
)
P.part(
    "jog_plate",
    "Jog wheel top plate",
    "jog",
    dict(dia=T["F2432"].w, h=est(0.8, "sheet on the jog dial", 0.3)),
    dims=dict(hole_dia=T["F2433"].w, top_z=drw(96.32, "M8", "highest line of the jog")),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="revolve",
        rz=[[40.07, 0], [82.94, 0], [82.94, 0.7], [82.84, 0.8], [40.17, 0.8], [40.07, 0.7], [40.07, 0]],
        base="underside",
        c="est",
        src="M8",
        tol=0.3,
    ),
    material="aluminium",
    colour="#b9bbbe",
    finish="spun: circular hairlines with bright fan highlights",
    maker_part="DAH2915",
    refs=[("M10", "plate and hole"), ("REAL", "surface"), ("CU_JOG", "from above")],
    build=["Flat ring, radial anisotropy."],
    detail=["Flat ring sheet with an 80 mm hole; the display window lies in the hole."],
)
P.part(
    "jog_window",
    "Jog display window",
    "display",
    dict(dia=T["F2433"].w, h=est(1.0, "smoked disc under the plate", 0.5)),
    dims=dict(
        ring_outer_dia=drw(50.4, "M10", "outer ring of 120 bars", 0.3),
        ring_inner_dia=drw(30.6, "M10", "outer ring of 120 bars", 0.3),
        ring_bars=drw(120, "M10", "bars drawn", 0),
        ring2_outer_dia=drw(29.4, "M10", "ring of 72 bars", 0.3),
        ring2_inner_dia=drw(20.2, "M10", "ring of 72 bars", 0.3),
        centre_dia=T["F2709"].w,
    ),
    look=dict(type="display", style="round lcd"),
    material="smoked acrylic",
    colour="#0b0b0c",
    finish="high gloss, black; the display below is only seen when it is on",
    light=dict(
        colour="#e8e8ee",
        where="outer ring of 120 white bars with one gap that turns with the track, a red ring for the play position, two thin white rings in twelve pieces, blue middle with a word",
    ),
    maker_part="DAH2609",
    refs=[
        ("M10", "rings and bars"),
        ("M14", "what the display shows"),
        ("CU_JOG", "lit"),
        ("USED_PADS", "real, seen through the glass"),
    ],
    build=["Gloss black disc 0.3 mm below the plate.", "Own drawing of the rings as emission; never the maker's words."],
)

# ==== 5. KNOBS ============================================================================================================
KN = side(R, 1569, 1700, 93.15)
KN = [[5.6 / 2, 0], [5.6 / 2, 1.2]] + [q for q in KN if q[1] >= 1.19 and q[0] > 5]
FL = dict(
    flutes=drw(11, "M10", "one every 30 degrees, none at the pointer", 0),
    flute_pitch_deg=drw(30, "M10", "plan", 0.3),
    flute_w=drw(2.1, "M10", "across a flute", 0.15),
    flute_depth=drw(0.35, "M10", "plan", 0.1),
    flute_starts_h=drw(4.15, "M7", "rounded lower end of the flutes"),
)


def knob(id, name, part, finish, colour, refs, skirt=None, pointer=True, style="knob_pointer fluted", extra=(), **kw):
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=drw(16.0, "M7+M8", "skirt", 0.1),
            h=drw(19.9, "M7+M8", "flat top above the panel", 0.15),
            top_dia=drw(10.2, "M7", "flat top"),
        ),
        dims=dict(
            skirt_h0=drw(1.2, "M7", "the skirt floats above the panel"),
            skirt_h1=drw(2.4, "M7", "upper edge of the skirt wall"),
            body_dia_bottom=drw(13.5, "M7", "at 3.0 mm"),
            body_dia_top=drw(11.26, "M7", "at 19.4 mm"),
            collar_dia=drw(5.6, "M7", "shaft collar under the skirt"),
            opening_dia=est(7.0, "hole for the shaft, hidden under the skirt", 1),
            **(
                {}
                if not pointer
                else dict(
                    pointer_w=drw(1.2, "M7", "white bar"),
                    pointer_top_h=drw(20.4, "M7", "the bar stands 0.5 mm above the cap"),
                    pointer_len=drw(7.7, "M10", "from the middle to the edge, then down the side"),
                )
            ),
            **(FL if kw.get("flutes", True) else {}),
        ),
        look=dict(
            type="knob",
            style=style,
            cap_color=colour,
            body_color=colour,
            ribs=12,
            **(dict(skirt_dia=16.0, ring_color=skirt) if skirt else {}),
        ),
        profile=dict(kind="revolve", rz=KN, base="top face; the skirt starts 1.2 mm above it", c="drw", src="M7", tol=0.15),
        material="plastic",
        colour=colour + (f", skirt {skirt}" if skirt else ""),
        finish=finish,
        maker_part=part,
        detail=["Side leans in from 13.5 mm above the skirt to 11.3 mm at the top."]
        + (
            [
                "11 shallow flutes from 4 mm up to the top edge.",
                "White bar from the middle over the edge and down the side to the skirt.",
            ]
            if pointer
            else ["12 shallow flutes."]
        )
        + list(extra),
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M10", "end marks at 210 and 150 degrees", 2)),
        mount="push fit on a 6 mm shaft (est)",
        refs=refs,
        build=["Revolve the profile.", "Cut the flutes."] + (["Add the white bar, 1.2 mm wide."] if pointer else []),
        unknown=["shaft bore"],
    )


knob(
    "knob_fx",
    "Matt knob (FX 1 to 3, oscillator)",
    "DAA1368",
    "matt black, white bar",
    "#141415",
    [("M7", "side view"), ("M10", "plan"), ("CU_FX", "from above"), ("REAL", "oscillator knobs")],
)
knob(
    "knob_beats",
    "BEATS dial, turn and push",
    "DAA1344",
    "matt black, no bar",
    "#141415",
    [("M7", "side view"), ("M10", "plan"), ("CU_FX", "from above"), ("USED_DECK2", "fourth knob of the row")],
    pointer=False,
    style="knob fluted no_pointer",
)
knob(
    "knob_trim",
    "Gloss knob (TRIM, levels, mic EQ)",
    "DAA1333",
    "gloss black, white bar",
    "#101011",
    [("M18", "plan"), ("M8", "same side view"), ("USED_MIX", "close up"), ("REAL", "gloss")],
)
knob(
    "knob_mic",
    "MIC level knob",
    "DAA1210",
    "gloss black, white bar",
    "#101011",
    [("M18", "plan"), ("USED_MIX", "close up"), ("FLAT", "from above")],
)
knob(
    "knob_phones",
    "Headphones knob",
    "DAA1212",
    "gloss black, white bar",
    "#101011",
    [("M8", "side view"), ("M18", "plan"), ("USED_LOW", "close up")],
)
knob(
    "knob_eq",
    "EQ knob with white skirt",
    "DAA1305",
    "gloss black body, white skirt and bar",
    "#101011",
    [("M18", "plan"), ("REAL", "white skirts"), ("USED_MIX", "close up")],
    skirt="#efefef",
    style="knob_pointer fluted white ring",
)
CK = [[8.8, 1.57], [7.75, 16.72], [6.85, 17.7], [0, 17.7]]
P.part(
    "knob_color",
    "SOUND COLOR FX knob, silver",
    "knob",
    dict(dia=drw(17.6, "M8", "widest place, at its foot"), h=drw(17.7, "M8", "z 95.73"), top_dia=X["F15987"].dia),
    dims=dict(
        body_dia_top=drw(15.5, "M8", "below the bevel"),
        pointer_w=X["F15986"].w,
        pointer_len=X["F15986"].h,
        pointer_top_h=drw(18.2, "M8", "bar stands 0.5 mm above the cap"),
        skirt_h0=drw(1.57, "M8", "lower edge above the panel"),
        opening_dia=est(19, "the lit ring round it fills the opening", 1),
        flutes=drw(11, "M18", "one every 30 degrees, none at the pointer", 0),
        flute_pitch_deg=drw(30, "M18", "plan", 0.5),
    ),
    look=dict(
        type="knob", style="knob_pointer fluted metal chrome", cap_color="#c9ccd0", body_color="#b7babd", ribs=12, light="#1f49b8"
    ),
    profile=dict(kind="revolve", rz=[[8.8, 0], [8.8, 1.57]] + CK, base="top face", c="drw", src="M8", tol=0.2),
    material="aluminium look, polished",
    colour="#b7babd",
    finish="bright metal flutes, spun top, white bar",
    maker_part="DAA1309",
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "M18", "ends of the white arc", 3)),
    refs=[("M8", "side view"), ("M18", "plan"), ("REAL", "four in a row"), ("USED_MID", "with blue rings")],
    build=["Revolve the profile.", "Cut the flutes.", "White bar."],
    detail=["Stands in a flat ring that glows blue."],
)
P.part(
    "color_light",
    "Light ring round the SOUND COLOR FX knob",
    "light",
    dict(dia=X["F27"].w, h=est(0.3, "flat clear ring in the plate", 0.2)),
    dims=dict(
        inner_dia=photo(16.6, "FLAT", "inner edge hidden by the knob", 0.6),
        open_from_deg=photo(145, "FLAT", "the ring is open at the front", 3),
        open_to_deg=photo(215, "FLAT", "the ring is open at the front", 3),
    ),
    look=dict(type="led", light="#2f7dff"),
    material="clear acrylic",
    colour="#1d2a4a",
    finish="satin; dark blue-grey when off",
    light=dict(colour="#2f7dff", where="whole ring, open 70 degrees at the front"),
    refs=[("M18", "ring"), ("FLAT", "from above"), ("USED_MID", "lit")],
    build=["Flat ring sector, blue emission."],
)
KS = side(R, 1796, 1872, 253.53)
P.part(
    "knob_small",
    "Small knob (JOG FEELING, STOP TIME, CROSS FADER CURVE)",
    "knob",
    dict(dia=drw(12.4, "M7", "at its foot", 0.2), h=drw(7.2, "M7", "z 85.23", 0.15), top_dia=drw(11.0, "M7", "flat top", 0.2)),
    dims=dict(
        body_dia_top=drw(12.05, "M7", "below the bevel", 0.2),
        skirt_h0=drw(1.5, "M7", "lower edge above the panel"),
        pointer_w=drw(1.0, "M7", "white bar"),
        pointer_top_h=drw(7.7, "M7", "bar"),
        opening_dia=T["F2448"].w,
        flutes=drw(11, "M10", "one every 30 degrees, none at the pointer", 0),
        flute_pitch_deg=drw(30, "M10", "plan", 0.5),
    ),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#18181a", body_color="#111112", ribs=12),
    profile=dict(
        kind="revolve",
        rz=[[4.6, 0], [4.6, 1.5], [6.2, 1.5], [6.05, 5.7], [6.02, 6.7], [5.5, 7.2], [0, 7.2]],
        base="top face",
        c="drw",
        src="M7",
        tol=0.2,
    ),
    material="plastic",
    colour="#111112",
    finish="gloss black, spun top, white bar",
    maker_part="DAA1326",
    motion=dict(kind="rotate", axis="z", range_deg=drw(290, "M10", "end marks", 5)),
    refs=[("M7", "side view"), ("M10", "plan"), ("REAL", "both stand in round wells"), ("USED_DECK2", "close up")],
    build=["Revolve the profile.", "Cut the flutes.", "White bar.", "Round well with a bright edge below it."],
    detail=["Stands in a round black well, 18.6 mm wide, with a bright edge.", "A clear foot shows below the black body."],
    unknown=["depth of the well"],
)
BK = [[9.26, 0.5], [8.95, 11.7], [7.58, 12.89], [0, 12.89]]
P.part(
    "knob_browse",
    "Browse dial, turn and push",
    "encoder",
    dict(dia=drw(18.52, "M7", "at its foot", 0.15), h=drw(12.89, "M7", "z 90.92", 0.1), ring_dia=T["F3348"].w),
    dims=dict(
        top_dia=drw(15.2, "M7", "flat top"),
        chamfer=drw(1.2, "M7", "bevel, 45 degrees"),
        flutes=drw(12, "M10", "counted", 0),
        flute_pitch_deg=drw(30, "M10", "first one 15 degrees from the rear", 0.3),
        flute_w=drw(2.6, "M10", "across a flute", 0.2),
        flute_depth=drw(0.6, "M10", "plan", 0.15),
        opening_dia=T["F3347"].w,
    ),
    look=dict(type="encoder", style="encoder fluted metal", cap_color="#c3c6c9", body_color="#a8abae", ribs=12),
    profile=dict(kind="revolve", rz=[[9.26, 0]] + BK, base="top face", c="drw", src="M7", tol=0.15),
    material="aluminium look",
    colour="#a8abae",
    finish="satin silver, spun bright top, no bar",
    maker_part="DAA1371",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual push travel", 0.4)),
    refs=[("M7", "side view"), ("M10", "plan"), ("USED_DECK2", "close up"), ("FLAT", "from above")],
    build=["Revolve the profile.", "12 round flutes that end 1.5 mm above the foot."],
    detail=["The lower 1.5 mm is a plain band without flutes."],
)
P.part(
    "browse_ring",
    "Dished ring round the browse dial",
    "ring",
    dict(dia=drw(36.04, "M7", "raised edge", 0.15), h=drw(0.5, "M7", "edge above the plate", 0.05)),
    dims=dict(opening_dia=T["F3348"].w, inner_dia=T["F3308"].w, dish_depth=est(5.0, "a dark cone goes down to the dial", 2)),
    look=dict(type="ring"),
    profile=dict(
        kind="revolve",
        rz=[[10.3, -5.0], [17.0, 0.3], [17.5, 0.5], [18.0, 0.24], [18.02, 0], [18.02, -0.5]],
        base="top face",
        c="drw",
        src="M7",
        tol=0.3,
    ),
    material="plastic",
    colour="#101011",
    finish="gloss black",
    maker_part="DNK6312",
    refs=[("M7", "edge"), ("M10", "circles"), ("REAL", "dark funnel"), ("USED_DECK2", "from above")],
    build=["Funnel-shaped ring, gloss black."],
    unknown=["depth of the funnel"],
)

# ==== 6. KEYS =============================================================================================================
TR = dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3))
KH = drw(1.5, "M7+M8", "z 79.53", 0.1)


def key(
    id,
    name,
    D_,
    src,
    opening,
    w,
    d,
    printed=None,
    light=None,
    h=None,
    well=None,
    style="framed",
    colour="black top",
    finish="gloss black print on a clear moulding",
    refs=(),
    detail=(),
    part=None,
    r=0.6,
    off="When off, the sides and the edge are milky white, the lettering light grey.",
    kind="button",
    bevel=0.5,
    where="sides, edge and lettering",
    look=None,
    material="clear plastic, printed top",
    build=(),
    **kw,
):
    o = D_[opening]
    dd = dict(opening_w=o.w, opening_d=o.h, top_bevel=drw(bevel, "M7+M8", "bevel in the side view"))
    if printed:
        q = D_[printed]
        dd.update(print_w=q.w, print_d=q.h)
    if well:
        a, b = D_[well[0]], D_[well[1]]
        dd.update(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=a.r,
            well_floor_w=b.w,
            well_floor_d=b.h,
            key_hole_w=o.w,
            key_hole_d=o.h,
            well_depth=est(well[2] if len(well) > 2 else 2.0, "the slope of the well edge as seen on the photo", 1),
        )
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h or KH, corner_r=est(r, "read by eye", 0.3)),
        dims=dd,
        look=dict(
            dict(type="button", style=style, hole=dict(w=f2(dd["opening_w"]), d=f2(dd["opening_d"]))),
            **({"light": light} if light else {}),
            **(look or {}),
        ),
        material=material,
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=TR,
        refs=list(refs),
        detail=list(detail)
        + ([off] if light else [])
        + (["It stands in a sunk well with a sloping, bright-edged frame."] if well else []),
        maker_part=part,
        build=["Rounded box with a small bevel."]
        + (["Sloping well round it."] if well else ["Opening 0.5 mm larger all round."])
        + list(build),
        **kw,
    )


RED, BLUE, AMBER, GREEN, WHITE_L = "#ff2a1f", "#2f6bff", "#ff9a1f", "#d5e54b", "#f4f4f4"
key(
    "key_panel",
    "PANEL, CENSOR and SLIP key",
    T,
    "M10",
    "F2896",
    drw(14.12, "M7", "side view", 0.1),
    T["F2898"].h,
    "F2899",
    RED,
    well=("F2895", "F2894"),
    refs=[("M10", "plan"), ("M7", "side view"), ("CU_KEY", "lit"), ("USED_DECK", "real")],
)
key(
    "key_on",
    "FX ON and TAP key",
    T,
    "M10",
    "F3290",
    drw(27.8, "M7", "side view", 0.1),
    T["F3292"].h,
    "F3293",
    RED,
    refs=[("M10", "plan"), ("M7", "side view"), ("CU_FX", "lit"), ("USED_DECK", "real")],
    part="DAC2991, DAC2992",
)
key(
    "key_back",
    "BACK and LOAD key",
    T,
    "M10",
    "F3352",
    photo(15.0, "FLAT", "key on the straight picture", 0.2),
    photo(8.6, "FLAT", "key on the straight picture", 0.2),
    "F4354",
    RED,
    well=("F3349", "F3350"),
    refs=[("M10", "plan"), ("REAL", "both keys in their wells"), ("USED_DECK2", "real")],
)
key(
    "key_lock",
    "KEY LOCK key",
    T,
    "M10",
    "F3582",
    photo(15.0, "FLAT", "key on the straight picture", 0.2),
    photo(8.6, "FLAT", "key on the straight picture", 0.2),
    "F4404",
    BLUE,
    well=("F3580", "F3581"),
    refs=[("M10", "plan"), ("REAL", "lit blue"), ("USED_JOG", "real")],
)
key(
    "key_shift_up",
    "KEY UP and KEY DOWN key",
    T,
    "M10",
    "F2906",
    T["F2907"].w,
    T["F2907"].h,
    "F2908",
    BLUE,
    style="lit_full",
    colour="#6c94e3 lit",
    finish="satin, the whole key is lit; dark arrow",
    where="the whole key",
    off="When off it is milky white with a dark arrow.",
    refs=[("M10", "plan"), ("CU_METER", "lit"), ("REAL", "lit")],
    material="milky plastic, dark print",
)
key(
    "key_shift",
    "SHIFT key",
    T,
    "M10",
    "F3705",
    T["F3706"].w,
    T["F3706"].h,
    "F3712",
    None,
    well=("F3704", "F3703"),
    style="rubber",
    colour="#2a2a28",
    finish="satin dark grey, white field with dark letters",
    refs=[("M10", "plan"), ("FLAT", "from above"), ("USED_DECK2", "neighbours")],
    material="plastic",
)
key(
    "key_flip",
    "FLIP REC and START key",
    T,
    "M10",
    "F2500",
    drw(10.1, "M8", "side view", 0.1),
    drw(8.5, "M10", "print and its margin", 0.3),
    "F4350",
    RED,
    refs=[("M10", "plan"), ("M8", "side view"), ("CU_FLIP", "lit"), ("REAL", "lit")],
    detail=["REC lights red, START white."],
)
key(
    "key_autoloop",
    "AUTO LOOP key",
    T,
    "M10",
    "F2499",
    drw(36.8, "M10", "print and its margin", 0.3),
    drw(8.2, "M10", "print and its margin", 0.3),
    "F4007",
    RED,
    refs=[("M10", "plan"), ("CU_LOOP", "lit"), ("REAL", "lit")],
    part="DAC2998",
)
key(
    "key_loop",
    "Loop and parameter key",
    T,
    "M10",
    "F3028",
    drw(15.85, "M8", "side view", 0.1),
    T["F3025"].h,
    "F3998",
    RED,
    refs=[("M10", "plan"), ("M8", "side view"), ("CU_LOOP", "lit"), ("REAL", "lit")],
    part="DAC2998",
)
key(
    "key_mode",
    "Pad mode key",
    T,
    "M10",
    "F2993",
    T["F2995"].w,
    T["F2995"].h,
    "F2996",
    "#35d0e0",
    refs=[("M10", "plan"), ("CU_FLIP", "lit"), ("CU_PADS", "at an angle"), ("REAL", "each in its own colour")],
    part="DAC2996, DAC2997",
    detail=["Light in any colour: on the photo HOT CUE is turquoise, ROLL orange, SLICER green, SAMPLER violet."],
)
key(
    "key_usb",
    "USB A and USB B key",
    X,
    "M18",
    "F16006",
    X["F16007"].w,
    X["F16007"].h,
    "F16005",
    "#b6e000",
    style="lit_full",
    colour="#d5e54b lit",
    finish="satin, the whole key is lit; dark letter",
    where="the whole key",
    off="When off it is milky white with a dark letter.",
    refs=[("M18", "plan"), ("CU_USB", "lit"), ("USED_MIX", "real")],
    part="DAC2994",
    material="milky plastic, dark print",
)
key(
    "key_assign",
    "FX 1 and FX 2 key",
    X,
    "M18",
    "F16029",
    X["F16030"].w,
    X["F16030"].h,
    "F16028",
    RED,
    refs=[("M18", "plan"), ("CU_USB", "lit"), ("USED_MIX", "real")],
    part="DAC2995",
)
key(
    "key_cue_mix",
    "Headphones CUE key (four channels and MASTER)",
    X,
    "M18",
    "F16811",
    drw(28.2, "M8", "side view", 0.1),
    X["F16812"].h,
    "F16810",
    AMBER,
    style="lit_full",
    colour="#ff9f62 lit",
    finish="satin, the whole key is lit; dark letters",
    where="the whole key",
    off="When off it is milky white with dark letters.",
    refs=[("M18", "plan"), ("M8", "side view"), ("REAL", "lit"), ("USED_MID", "real")],
    part="DAC2993",
    material="milky plastic, dark print",
)
key(
    "key_colorfx",
    "SOUND COLOR FX key",
    X,
    "M18",
    "F15994",
    X["F15995"].w,
    X["F15995"].h,
    "F15993",
    "#2c80f1",
    refs=[("M18", "plan"), ("CU_COLOR", "lit"), ("USED_MID", "real")],
    part="DAC2983",
)
key(
    "key_osc",
    "Oscillator key",
    X,
    "M18",
    "F17103",
    X["F17104"].w,
    X["F17104"].h,
    "F17102",
    RED,
    refs=[("M18", "plan"), ("CU_OSC", "lit"), ("REAL", "lit")],
)
P.part(
    "pad",
    "Performance pad",
    "pad",
    dict(
        w=drw(30.0, "M8", "side view", 0.1),
        d=drw(30.0, "M10", "as wide as deep", 0.3),
        h=drw(2.0, "M8", "z 80.03", 0.1),
        corner_r=T["F2920"].r,
    ),
    dims=dict(opening_w=T["F2920"].w, opening_d=T["F2920"].h, top_edge_r=drw(1.0, "M8", "round upper edge")),
    look=dict(type="performance_pad", style="pad_rgb", light="#ff4060", photo_color="#fb546e", hole=dict(w=30.8, d=30.8)),
    material="milky silicone",
    colour="#dfe3e0",
    finish="satin; milky white when off",
    light=dict(colour="any (RGB)", where="the whole pad, brightest in the middle"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "force sensor under the rubber", 0.3)),
    maker_part="DEB2005",
    refs=[("M10", "plan"), ("M8", "side view"), ("REAL", "lit in eight colours"), ("USED_PADS", "not lit")],
    build=["Rounded box, upper edge 1 mm round.", "Emission stronger in the middle."],
)


def round_key(
    id,
    name,
    dia,
    hole,
    h,
    colour,
    light,
    style,
    refs,
    finish,
    dims=None,
    detail=(),
    off=None,
    where="sides, edge and lettering",
    part=None,
    look=None,
    **kw,
):
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=hole, **(dims or {})),
        look=dict(dict(type="button", style=style, hole_dia=f2(hole)), **({"light": light} if light else {}), **(look or {})),
        material=kw.pop("material", "plastic"),
        colour=colour,
        finish=finish,
        light=dict(colour=light, where=where) if light else None,
        motion=TR,
        refs=list(refs),
        detail=list(detail) + ([off] if off else []),
        maker_part=part,
        build=kw.pop("build", ["Low cylinder with a bevel."]),
        **kw,
    )


round_key(
    "key_transport",
    "CUE and PLAY/PAUSE key",
    drw(29.96, "M8", "side view, foot", 0.1),
    T["F2603"].w,
    KH,
    "#a5a7aa",
    AMBER,
    "transport metal_bezel",
    [("M10", "plan"), ("M8", "side view"), ("REAL", "both keys"), ("USED_LEFT", "real")],
    "spun metal face, polished bevel",
    dims=dict(
        top_dia=T["F2604"].w,
        wall_h=drw(0.5, "M8", "upright side below the bevel"),
        ring_outer_dia=T["F2602"].w,
        ring_inner_dia=T["F2601"].w,
    ),
    detail=[
        "The face mirrors light in a fan.",
        "Only the lettering lights: CUE amber, play mark yellow-green.",
        "A thin white ring is printed round the well.",
    ],
    where="lettering only",
    part="DAC2982",
    material="metal cap on a clear moulding",
    off="When off the lettering is dark grey.",
)
round_key(
    "key_sync",
    "SYNC key",
    drw(15.86, "M7", "side view, foot", 0.1),
    T["F2466"].w,
    KH,
    "#a5a7aa",
    RED,
    "transport metal_bezel",
    [("M10", "plan"), ("M7", "side view"), ("CU_OSC", "lit"), ("USED_LEFT", "real")],
    "spun metal face, polished bevel",
    dims=dict(
        top_dia=T["F2607"].w,
        wall_h=drw(0.8, "M7", "upright side below the bevel"),
        ring_outer_dia=T["F1513"].w,
        ring_inner_dia=T["F1512"].w,
    ),
    where="lettering only",
    part="DAC2982",
    material="metal cap on a clear moulding",
    off="When off the lettering is dark grey.",
)
round_key(
    "key_quantize",
    "QUANTIZE key",
    T["F2638"].w,
    T["F2504"].w,
    est(0.55, "the crown shows 0.5 mm above the plate in the front view", 0.2),
    "black top, red ring",
    RED,
    "round_icon",
    [("M10", "plan"), ("CU_JOG", "lit"), ("USED_LEFT", "real")],
    "gloss print",
    dims=dict(ring_dia=T["F2643"].w, top_print_dia=T["F4348"].w),
    off="When off the edge is milky white.",
    material="clear plastic, printed top",
)
round_key(
    "key_deck",
    "DECK key",
    T["F2519"].w,
    T["F2614"].w,
    est(1.5, "as the other keys", 0.4),
    "black top, lit ring",
    "#3f8cff",
    "round_icon",
    [("M10", "plan"), ("CU_METER", "lit"), ("REAL", "right deck"), ("USED_LEFT", "real")],
    "gloss print",
    dims=dict(top_print_dia=T["F3697"].w),
    detail=["The key of the lower deck number (1 or 2) lights blue, the other (3 or 4) white."],
    off="When off the edge is milky white.",
    material="clear plastic, printed top",
)
round_key(
    "key_slot",
    "SLOT key",
    T["F2641"].w,
    T["F2503"].w,
    drw(1.0, "M8", "z 79.03", 0.1),
    "#1a1a1b",
    None,
    "rubber",
    [("M10", "plan"), ("M8", "side view"), ("CU_FLIP", "close up"), ("USED_PADS", "real")],
    "satin black dome",
    dims=dict(ring_dia=T["F2642"].w, inner_ring_dia=T["F2640"].w),
    detail=["Slightly domed; stands in a funnel-shaped ring."],
    material="plastic",
    part="ring DNK6473",
)
P.part(
    "needle_strip",
    "NEEDLE SEARCH strip",
    "strip",
    dict(
        w=drw(149.08, "M10", "smooth field, x 81.48 to 230.56"),
        d=drw(10.43, "M10", "y 62.77 to 73.20"),
        h=est(0.1, "lies below the plate", 0.3),
    ),
    dims=dict(
        opening_w=drw(155.08, "M10", "frame, x 78.48 to 233.56"),
        opening_d=drw(16.39, "M10", "frame, y 60.78 to 77.17"),
        sunk=est(1.5, "the field lies below the plate, sloping edges", 0.7),
        ticks=drw(33, "M10", "white marks", 0),
        tick_pitch=drw(3.913, "M10", "white marks", 0.02),
        tick_w=drw(0.4, "M10", "white marks"),
        tick_len=drw(3.75, "M10", "white marks"),
    ),
    look=dict(type="touch_strip", light="#ffffff", leds=dict(count=33)),
    material="smoked plastic",
    colour="#2b2b2c",
    finish="satin black field",
    refs=[("M10", "plan"), ("CU_FX", "lit"), ("USED_DECK2", "real")],
    build=["Field sunk 1.5 mm with sloping sides.", "White marks printed."],
)

# ==== 7. FADERS, SWITCHES, METERS =========================================================================================
P.part(
    "tempo_well",
    "Tempo slider well",
    "fader_slot",
    dict(
        w=drw(23.99, "M10", "x 271.71 to 295.70"),
        d=drw(127.98, "M10", "y 165.36 to 293.34"),
        h=est(3.0, "floor below the plate, seen on the photo", 1.5),
    ),
    dims=dict(
        opening_w=drw(23.99, "M10", "upper edge"),
        opening_d=drw(127.98, "M10", "upper edge"),
        floor_w=T["F1590"].w,
        floor_d=T["F1590"].h,
        floor_corner_r=T["F1590"].r,
        slot_w=drw(2.0, "M10", "x 282.70 to 284.70"),
    ),
    look=dict(type="fader_slot"),
    material="plastic",
    colour="#161617",
    finish="satin black, bright upper edge",
    refs=[("M10", "plan"), ("REAL", "sunk floor with marks"), ("USED_PADS", "real")],
    build=["Sunk tray with sloping sides.", "Slot 2 mm wide in the middle.", "Marks printed on the floor."],
)
P.part(
    "tempo_cap",
    "Tempo slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=T["F3583"].w,
            d=T["F3583"].h,
            h=drw(8.6, "M8", "z 86.62", 0.1),
            color="#b4b6b9",
            finish="satin metal",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        ridge_d=T["F3584"].h,
        line_d=T["F3585"].h,
        line_w=T["F3585"].w,
        ridge_top_h=drw(8.6, "M8", "z 86.62"),
        scoop_line_h=drw(5.6, "M8", "z 83.63"),
        lip_h=drw(7.86, "M8", "z 85.89"),
        top_corner_r=drw(0.7, "M8", "round upper corners"),
    ),
    profile=dict(
        kind="outline_xz",
        what="cap from the front, x from its centre",
        pts=[[-9.0, 0], [9.0, 0], [9.0, 8.1], [8.75, 8.5], [8.5, 8.6], [-8.5, 8.6], [-8.75, 8.5], [-9.0, 8.1]],
        c="drw",
        src="M8",
        tol=0.15,
    ),
    material="plastic, metallic (est)",
    colour="#b4b6b9",
    finish="satin silver",
    maker_part="DNK6682",
    motion=dict(kind="slide", axis="y", travel_mm=drw(100.0, "M10", "marks y 179.38 to 279.37")),
    refs=[("M10", "plan"), ("M8", "from the front"), ("REAL", "saddle shape"), ("USED_PADS", "real")],
    build=[
        "Saddle: a ridge in the middle, a hollow curve down to a lip at the front and at the rear.",
        "White line on the ridge.",
    ],
    detail=["Ridge 7 mm wide across the middle."],
)
FW = [
    [-10.39, 1.2],
    [10.39, 1.2],
    [9.82, 14.78],
    [9.67, 15.33],
    [9.35, 15.78],
    [8.88, 16.09],
    [8.36, 16.2],
    [-8.36, 16.2],
    [-8.88, 16.09],
    [-9.35, 15.78],
    [-9.67, 15.33],
    [-9.82, 14.78],
]
FN = [
    [-4.51, 1.2],
    [4.51, 1.2],
    [3.9, 6.5],
    [3.16, 14.76],
    [3.09, 15.7],
    [2.51, 16.2],
    [-2.51, 16.2],
    [-3.09, 15.7],
    [-3.16, 14.76],
    [-3.9, 6.5],
]
P.part(
    "fader_cap",
    "Channel fader and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=drw(20.78, "M8", "foot, seen from the front", 0.1),
            d=drw(9.02, "M8", "foot, seen from the side", 0.1),
            h=drw(16.2, "M8", "z 94.23", 0.1),
            color="#a7a9ab",
            finish="satin metallic",
            line=True,
            line_color="#f5f5f5",
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=drw(1.2, "M8", "z 79.23"),
        top_w=drw(16.7, "M8", "flat top between the round corners"),
        top_d=drw(5.0, "M8", "flat top"),
        groove_w_top=drw(1.7, "M8", "groove for the white insert"),
        groove_w_bottom=drw(1.25, "M8", "groove at the foot"),
        insert_w=drw(1.54, "M8", "white insert at the top"),
        insert_top_h=drw(15.8, "M8", "the insert lies 0.4 mm below the top"),
        stem_w=drw(1.2, "M8", "lever seen from the front"),
        stem_d=drw(5.0, "M8", "lever seen from the side"),
    ),
    profile=dict(kind="two outlines", wide=FW, narrow=FN, c="drw", src="M8", tol=0.1),
    material="plastic, metallic paint; white insert",
    colour="#a7a9ab",
    finish="satin silver-grey, white line over the top and down both ends",
    maker_part="DAC2935, DAC2685",
    motion=dict(kind="slide", travel_mm=drw(45.0, "M18", "channel marks 43.98, crossfader marks 44.99")),
    refs=[
        ("M8", "from the front and from the side"),
        ("M18", "plan"),
        ("REAL", "four in a row"),
        ("CU_XF", "crossfader cap"),
        ("USED_MID", "real"),
    ],
    build=[
        "Body both outlines share.",
        "Groove through the middle, 1.7 mm wide at the top.",
        "White insert in the groove, 0.4 mm lower than the cap.",
    ],
    detail=["Two halves with a white insert between them; the groove runs over the top and down both narrow ends."],
)


def slide(id, name, D_, outer, frame, slot, cap, refs, part, note):
    a, b, s, c = D_[outer], D_[frame], D_[slot], D_[cap]
    P.part(
        id,
        name,
        "switch",
        dict(w=a.w, d=a.h, h=est(0.4, "frame level with the plate, cap stands a little proud", 0.4)),
        dims=dict(
            opening_w=a.w,
            opening_d=a.h,
            opening_corner_r=a.r,
            floor_w=b.w,
            floor_d=b.h,
            slot_w=s.w,
            slot_d=s.h,
            cap_w=c.w,
            cap_d=c.h,
            cap_h=est(1.5, "above the floor of the frame, seen on the photo", 1),
            floor_depth=est(2.0, "sunk frame", 1),
        ),
        look=dict(type="switch", style="slide"),
        material="plastic",
        colour="#101011",
        finish="satin black, gloss frame",
        refs=refs,
        maker_part=part,
        motion=dict(kind="slide", axis="x", travel_mm=est(float(s.w) - float(c.w), "slot less cap", 0.5)),
        build=["Sunk rounded frame.", "Slot and cap in it."],
        detail=[note],
    )


slide(
    "switch_3",
    "Slide switch, three places (MIC, CH3, CH4)",
    X,
    "F15970",
    "F15968",
    "F15969",
    "F15983",
    [("M18", "plan"), ("CU_USB", "close up"), ("USED_MIX", "real")],
    None,
    "The cap has a ridge in the middle and slopes to both sides.",
)
slide(
    "switch_2",
    "Slide switch, two places (CH1, CH2)",
    X,
    "F16844",
    "F16843",
    "F16846",
    "F16847",
    [("M18", "plan"), ("FLAT", "from above"), ("USED_MIX", "real")],
    None,
    "The cap has a ridge in the middle and slopes to both sides.",
)
slide(
    "switch_assign",
    "Crossfader assign switch",
    X,
    "F17234",
    "F17236",
    "F17236",
    "F17235",
    [("M18", "plan"), ("REAL", "sunk frame"), ("USED_LOW", "real")],
    "DAC2401",
    "Black cap with a white line across it.",
)
P.part(
    "usb_led",
    "USB indicator",
    "led",
    dict(w=X["F23"].w, d=X["F23"].h, h=est(0.1, "level with the plate", 0.1)),
    look=dict(type="led", style="bar", light="#ffb070"),
    material="clear plastic",
    colour="#ffb98a lit",
    finish="flush window",
    light=dict(colour="#ffb070", where="whole bar"),
    refs=[("M18", "plan"), ("CU_USB", "lit")],
    build=["Flush bar."],
    detail=["Dark when off."],
)
P.part(
    "mic_led",
    "MIC indicator",
    "led",
    dict(w=X["F15967"].w, d=X["F15967"].h, h=est(0.1, "level with the plate", 0.1), corner_r=X["F15967"].r),
    look=dict(type="led", style="bar", light="#ff3020"),
    material="clear plastic",
    colour="#ff3020 lit",
    finish="flush window",
    light=dict(colour="#ff3020", where="whole bar; blinks for talk over"),
    refs=[("M18", "plan"), ("USED_MIX", "real")],
    build=["Flush bar."],
    detail=["Dark when off."],
)
P.part(
    "takeover_led",
    "Takeover arrow light",
    "led",
    dict(w=T["F3011"].w, d=T["F3011"].h, h=est(0.1, "level with the plate", 0.1)),
    look=dict(type="led", style="triangle", light=RED),
    material="clear plastic",
    colour="#e02a1a lit",
    finish="flush window",
    light=dict(colour=RED, where="arrow"),
    refs=[("M10", "plan"), ("REAL", "lit")],
    build=["Flush triangle."],
    detail=["Dark red when off."],
)
P.part(
    "meter",
    "Level meter window",
    "lens",
    dict(w=X["F16842"].w, d=X["F16842"].h, h=est(0.2, "gloss window, a hair above the plate", 0.3)),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(opening_w=X["F16842"].w, opening_d=X["F16842"].h, led_w=photo(1.5, "FLAT", "width of a lit bar", 0.2)),
    light=dict(colour="red, orange, green", count=30),
    material="smoked acrylic",
    colour="#050505",
    finish="gloss black, clear windows",
    refs=[("M18", "windows"), ("CU_METER", "lit"), ("USED_MIX", "real")],
    build=["Narrow gloss window.", "Bars in pairs behind it."],
    maker_part=None,
)
P.part(
    "feeling_hole",
    "Hole of the crossfader feeling screw",
    "other",
    dict(dia=X["F18453"].w, h=est(0.1, "a hole", 0.1)),
    dims=dict(opening_dia=X["F18453"].w),
    look=dict(type="label"),
    material="hole",
    colour="#050505",
    finish="dark",
    refs=[("M18", "hole"), ("REAL", "hole"), ("CU_XF", "screw behind it")],
    build=["Round hole in the plate, screw head below."],
)

# ==== 8. SOCKETS ==========================================================================================================
P.part(
    "xlr_out",
    "XLR output socket",
    "socket",
    dict(dia=R["F4095"].w, protrude=est(0.3, "level with the sheet", 0.3)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(inner_dia=R["F4153"].w, tab_w=R["F4079"].w, tab_h=R["F4079"].h, pins=drw(3, "M7", "pins", 0)),
    material="black plastic, gold pins",
    colour="#161617",
    finish="satin black",
    standard="xlr-male-panel",
    maker_part="DKB1093",
    refs=[("M7", "circles"), ("REAR", "pins and tab")],
    build=["Shared XLR male socket.", "Small tab above it."],
)
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=R["F4171"].w, protrude=drw(2.2, "M18", "metal barrel behind the case edge")),
    look=dict(type="socket", style="rca_red"),
    dims=dict(base_dia=R["F4176"].w, collar_dia=R["F4172"].w, insert_dia=R["F4170"].w, pin_hole_dia=R["F4162"].w),
    material="gold barrel, plastic insert",
    colour="red R, white L",
    finish="gold",
    standard="rca-panel-jack",
    maker_part="DKB1112, DKB1119, AKB7181",
    refs=[("M7", "circles"), ("M18", "how far it stands out"), ("REAR", "gold and colours")],
    build=["Gold barrel, coloured ring, dark hole."],
    detail=["Several sockets stand together on one light grey sheet that joins them."],
)
P.part(
    "jack_635",
    "6.35 mm TRS socket (rear)",
    "socket",
    dict(dia=R["F4205"].w, protrude=drw(2.9, "M10", "rim behind the case edge")),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(bush_dia=R["F4208"].w, hole_dia=R["F4207"].w),
    material="black plastic nut, gold bush",
    colour="#101011, gold #c8a24a",
    finish="gold ring",
    standard="jack-6.35-panel",
    maker_part="DKN1653",
    refs=[("M7", "circles"), ("REAR", "gold bush")],
    build=["Black round nut, gold bush, dark hole."],
)
P.part(
    "gnd_post",
    "SIGNAL GND post",
    "terminal",
    dict(dia=R["F4212"].w, protrude=drw(3.5, "M18", "head behind the case edge")),
    look=dict(type="terminal", style="ground"),
    dims=dict(screw_dia=R["F4216"].w),
    material="steel, plated",
    colour="#c4c5c6",
    finish="satin silver",
    standard="ground-screw",
    refs=[("M7", "circles"), ("REAR", "face with cross slot"), ("USED_REAR", "real")],
    build=["Round head with a dished middle and a cross slot."],
)
P.part(
    "combo",
    "Combo socket XLR / 6.35 mm",
    "socket",
    dict(dia=R["F4103"].w, protrude=drw(0.8, "M18", "rim behind the case edge")),
    look=dict(type="socket", style="combo"),
    dims=dict(ring_dia=R["F4234"].w, core_dia=R["F4231"].w, jack_dia=R["F4236"].w),
    material="black plastic",
    colour="#141415",
    finish="satin black",
    standard="combo-xlr-jack",
    maker_part="DKB1108",
    refs=[("M7", "circles"), ("REAR", "face"), ("USED_REAR", "real")],
    build=["Shared combo socket."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=R["F4360"].w, hgt=R["F4360"].h, recess=est(0.5, "level with the sheet", 0.5)),
    look=dict(type="socket", style="usb_b"),
    material="steel frame, black tongue",
    colour="#a5a5a5",
    finish="plated",
    standard="usb-b-receptacle",
    maker_part="DKN1237",
    refs=[("M7", "frame"), ("REAR", "frame and tongue")],
    build=["Shared USB-B socket."],
)
P.part(
    "power_switch",
    "Power key in its frame",
    "button",
    dict(w=R["F4387"].w, d=R["F4387"].h, hgt=R["F4387"].h, protrude=drw(3.3, "M10", "frame and key behind the case edge")),
    look=dict(type="button", style="rubber"),
    dims=dict(frame_w=R["F4379"].w, frame_h=R["F4379"].h, key_face_w=R["F4389"].w, key_face_h=R["F4389"].h),
    material="plastic",
    colour="#131314",
    finish="satin black",
    maker_part="DAC2306",
    motion=dict(kind="press", axis="y", travel_mm=est(3, "latching switch", 1.5)),
    refs=[("M7", "frame and key"), ("REAR", "key")],
    build=["Frame with a square key."],
)
P.part(
    "iec",
    "Mains inlet",
    "socket",
    dict(w=R["F4094"].w, hgt=R["F4094"].h, recess=est(16, "usual depth of a C14 inlet", 2)),
    look=dict(type="socket", style="iec"),
    dims=dict(opening_inner_w=R["F4058"].w, opening_inner_h=R["F4058"].h),
    material="black plastic, three pins",
    colour="#111112",
    finish="satin black",
    standard="iec-c14-inlet",
    maker_part="DKP3985",
    refs=[("M7", "frame"), ("REAR", "pins")],
    build=["Shared C14 inlet."],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=R["F4157"].w, hgt=R["F4157"].h, recess=est(4, "usual depth of the slot", 1.5)),
    look=dict(type="socket", style="kensington"),
    dims=dict(disc_dia=R["F4156"].w),
    material="opening in a round black disc",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("M7", "slot and disc"), ("REAR", "disc")],
    build=["Slot in a round disc, 23 mm wide."],
)
P.part(
    "screw_rear",
    "Black screw of the rear sheet",
    "screw",
    dict(dia=photo(6.0, "REAR", "head", 0.4), h=est(1.0, "pan head", 0.5)),
    dims=dict(ring_dia=photo(10.6, "REAR", "round dished place in the sheet", 0.4)),
    look=dict(type="screw"),
    material="steel, black",
    colour="#1a1a1b",
    finish="black",
    refs=[("REAR", "heads"), ("USED_REAR", "real")],
    build=["Pan head with a cross slot in a round dish."],
    maker_part="BBZ30P060FTB",
)
P.part(
    "jack_phones",
    "6.35 mm headphone socket (front)",
    "socket",
    dict(dia=drw(10.6, "M18", "ring in front of the case edge"), protrude=drw(0.75, "M18", "ring in front of the case edge")),
    look=dict(type="socket", style="jack_6_35 black"),
    dims=dict(hole_dia=est(6.4, "plug size", 0.2)),
    material="black plastic, gold bush",
    colour="#101011, gold #c8a24a",
    finish="gold ring",
    standard="jack-6.35-panel",
    maker_part="DKN1622",
    refs=[("M8", "circles"), ("FRONT", "gold ring")],
    build=["Black ring, gold bush, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket (front)",
    "socket",
    dict(dia=drw(6.0, "M18", "ring at the case edge"), protrude=est(0.1, "level with the wall", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=est(3.6, "plug size", 0.2)),
    material="black plastic",
    colour="#101011",
    finish="satin black",
    standard="jack-3.5-panel",
    maker_part="XKN3017",
    refs=[("M8", "circles"), ("FRONT", "socket")],
    build=["Black ring, dark hole."],
)

# ==== 9. PLACES ===========================================================================================================
P.place("upper_case", "body", W / 2, D / 2, 0, note="its outline counts from the desk")
P.place("bottom_tray", "tray", W / 2, D / 2, FOOT, parent="body")
for id, x0, x1 in (("plate_left", 8.14, 303.10), ("plate_mixer", 305.11, 564.87), ("plate_right", 566.86, 861.82)):
    P.place(
        id,
        id,
        drw((x0 + x1) / 2, "M10", "middle of the plate"),
        drw(204.955, "M10", "middle of the plate"),
        H - 1.5,
        parent="body",
    )
P.place("front_sheet", "front_sheet", W / 2, D - 0.75, drw(31.53, "M8", "lower edge"), face="front", parent="body")
P.place("rear_sheet", "rear_sheet", W / 2, 0.75, drw(19.12, "M7", "lower edge"), face="rear", parent="body")
for n, x in (("l", 94.6), ("r", 775.5)):
    for m, y in (("rear", 40), ("front", 370)):
        P.place(
            "foot",
            f"foot_{n}_{m}",
            drw(x, "M8", "front view"),
            est(y, "near the front and rear edge as in the parts drawing", 15),
            0,
            parent="tray",
        )
P.place(
    "foot",
    "foot_middle",
    drw(435, "M8", "front view"),
    est(205, "one in the middle in the parts drawing", 60),
    0.53,
    parent="tray",
)
SCREWS = dict(
    left=[
        (13.07, 7.9),
        (298.02, 7.91),
        (114.0, 21.65),
        (197.85, 21.62),
        (13.08, 76.89),
        (298.07, 76.94),
        (122.95, 83.39),
        (188.93, 83.41),
        (93.07, 88.37),
        (218.81, 88.42),
        (52.47, 143.88),
        (259.41, 143.91),
        (13.07, 159.87),
        (298.0, 159.9),
        (12.16, 196.66),
        (44.47, 196.66),
        (12.15, 229.25),
        (52.44, 235.87),
        (259.46, 235.9),
        (118.42, 296.83),
        (193.43, 296.87),
        (13.03, 299.85),
        (297.99, 299.86),
        (155.93, 324.37),
        (13.02, 401.83),
        (155.91, 401.87),
        (297.99, 401.87),
    ],
    right=[
        (571.83, 7.93),
        (856.72, 7.96),
        (671.94, 21.67),
        (755.74, 21.67),
        (571.72, 76.92),
        (856.82, 76.97),
        (680.86, 83.44),
        (746.82, 83.43),
        (650.95, 88.43),
        (776.72, 88.44),
        (610.41, 143.92),
        (817.34, 143.95),
        (571.79, 159.91),
        (856.72, 159.95),
        (570.86, 196.71),
        (602.36, 196.71),
        (570.89, 229.3),
        (857.63, 206.45),
        (857.62, 253.45),
        (610.36, 235.87),
        (817.43, 235.98),
        (676.31, 296.88),
        (751.36, 296.9),
        (571.76, 299.87),
        (856.73, 299.92),
        (713.86, 324.4),
        (571.76, 401.85),
        (713.85, 401.89),
        (856.71, 401.85),
    ],
    mixer=[
        (310.86, 7.88),
        (434.89, 7.94),
        (558.94, 7.9),
        (434.91, 56.54),
        (310.87, 76.93),
        (558.93, 76.91),
        (310.83, 159.92),
        (558.96, 159.9),
        (391.93, 184.81),
        (477.9, 184.83),
        (434.89, 264.86),
        (310.83, 299.89),
        (558.89, 299.86),
        (434.88, 353.45),
        (310.8, 401.88),
        (354.91, 401.88),
        (514.84, 401.85),
        (558.94, 401.86),
    ],
)
for s, L in SCREWS.items():
    for i, (x, y) in enumerate(L):
        P.place(
            "screw_top",
            f"screw_{s}_{i + 1}",
            photo(x, "FLAT", "head on the straight picture", 0.1),
            photo(y, "FLAT", "head on the straight picture", 0.1),
            H,
            parent=f"plate_{s}",
            face="top",
        )

FXX, FXY = (
    93.18,
    135.08,
    176.98,
    218.66,
), 21.69  # middle of the four printed dot rings, fitted on 9 to 12 dots each (rms 0.01 mm); the drawing has the knobs 0.1 mm further back
at = lambda f, dx=0.0, D_=None: ((D_ or T)[f].x + dx, (D_ or T)[f].y)
PADS = ("F2920", "F2929", "F2947", "F2938", "F2956", "F2965", "F2983", "F2974")
PCOL = ("#fb546e", "#f58764", "#4ca3ff", "#fbca62", "#0de588", "#dc94ff", "#4cb9ff", "#ba8dff")
for s, dx, n, m, fx in (("deck_left", 0.0, 1, 3, "FX1"), ("deck_right", DX, 2, 4, "FX2")):
    q = lambda k: dict(manual_ref=f"deck {k}")
    if dx == 0:
        P.put(
            "key_panel",
            f"{s}.panel",
            (photo(28.3, "FLAT", "middle of the key", 0.1), photo(32.45, "FLAT", "middle of the key", 0.1)),
            s,
            "Panel select, wake up",
            cap_text="PANEL",
            sublabel="WAKE UP",
            **q(30),
        )
    P.put(
        "key_panel",
        f"{s}.censor",
        at("F2896", dx),
        s,
        "Censor, reverse with shift",
        cap_icon="censor",
        label="CENSOR",
        sublabel="REVERSE",
        **q(29),
    )
    P.put(
        "key_panel", f"{s}.slip", at("F2902", dx), s, "Slip, jog mode with shift", cap_text="SLIP", sublabel="JOG MODE", **q(28)
    )
    for i, (k, o) in enumerate((("F3118", "F3290"), ("F3177", "F3294"), ("F3236", "F3298"))):
        P.put(
            "knob_fx",
            f"{s}.fx{i + 1}",
            (photo(FXX[i] + dx, "FLAT", "middle of the dot ring", 0.06), photo(FXY, "FLAT", "middle of the dot ring", 0.06)),
            s,
            f"{fx} effect {i + 1} amount",
            sublabel=str(i + 1),
            scale=dict(dots=11, r_mm=10.2),
            manual_ref="effect 1",
        )
        P.put(
            "key_on",
            f"{s}.fx{i + 1}_on",
            at(o, dx),
            s,
            f"{fx} effect {i + 1} on",
            cap_text="ON",
            sublabel="FX SELECT",
            manual_ref="effect 2",
        )
    P.put(
        "knob_beats",
        f"{s}.beats",
        (photo(FXX[3] + dx, "FLAT", "middle of the dot ring", 0.06), photo(FXY, "FLAT", "middle of the dot ring", 0.06)),
        s,
        f"{fx} beats",
        sublabel="BEATS",
        manual_ref="effect 3",
    )
    P.put("key_on", f"{s}.fx_tap", at("F3302", dx), s, f"{fx} tap", cap_text="TAP", sublabel="FX MODE", manual_ref="effect 4")
    P.put("knob_browse", f"{s}.browse", at("F3348", dx), s, "Browse dial, press to load", label="LOAD", manual_ref="browser 1")
    P.place("browse_ring", f"{s}.browse_ring", T["F3348"].x + dx, T["F3348"].y, H, parent=f"{s}.browse")
    P.put(
        "key_back", f"{s}.back", at("F3349", dx), s, "Back", cap_text="—", label="BACK", sublabel="VIEW", manual_ref="browser 2"
    )
    P.put(
        "key_back",
        f"{s}.load_prepare",
        at("F3353", dx),
        s,
        "Load prepare",
        cap_text="—",
        label="LOAD PREPARE",
        sublabel="AREA",
        manual_ref="browser 3",
    )
    P.put(
        "needle_strip",
        f"{s}.needle",
        (drw(156.02 + dx, "M10", "middle of the field"), drw(67.98, "M10", "middle of the field")),
        s,
        "Needle search",
        label="NEEDLE SEARCH",
        **q(3),
    )
    P.put(
        "key_shift_up",
        f"{s}.key_up",
        at("F2906", dx),
        s,
        "Key up",
        cap_icon="arrow_up",
        label="UP",
        sublabel="SYNC",
        group_label="KEY",
        **q(27),
    )
    P.put(
        "key_shift_up",
        f"{s}.key_down",
        at("F2910", dx),
        s,
        "Key down",
        cap_icon="arrow_down",
        label="DOWN",
        sublabel="RESET",
        group_label="KEY",
        **q(26),
    )
    P.put("key_deck", f"{s}.deck_{n}", at("F2614", dx), s, f"Deck {n}", cap_text=str(n), light="#3f8cff", **q(25))
    P.put("key_deck", f"{s}.deck_{m}", at("F2615", dx), s, f"Deck {m}", cap_text=str(m), light="#f4f6ff", **q(24))
    P.put("key_shift", f"{s}.shift", at("F3704", dx), s, "Shift", cap_text="SHIFT", **q(23))
    P.put("key_sync", f"{s}.sync", at("F1513", dx), s, "Sync", cap_text="SYNC", sublabel="SYNC OFF", **q(22))
    P.put("key_quantize", f"{s}.quantize", at("F2504", dx), s, "Quantize", cap_icon="dot in a ring", label="QUANTIZE", **q(31))
    P.put("key_transport", f"{s}.cue", at("F2602", dx), s, "Cue", cap_text="CUE", light=AMBER, **q(21))
    P.put(
        "key_transport",
        f"{s}.play",
        at("F2915", dx),
        s,
        "Play / pause",
        cap_icon="play_pause",
        light="#a6e81a",
        label="PLAY/PAUSE",
        **q(20),
    )
    P.put("knob_small", f"{s}.jog_feeling", at("F2448", dx), s, "Jog feeling adjust", label="JOG FEELING ADJUST", **q(4))
    P.put("knob_small", f"{s}.stop_time", at("F2449", dx), s, "Stop time", label="STOP TIME", **q(5))
    P.put(
        "key_lock",
        f"{s}.key_lock",
        at("F3580", dx),
        s,
        "Key lock",
        cap_text="—",
        label="KEY LOCK / TEMPO RESET",
        sublabel="TEMPO RANGE",
        **q(6),
    )
    P.place("jog_bezel", f"{s}.jog_ring", JX + dx, JY, H - 3.0, parent="plate_left" if dx == 0 else "plate_right")
    P.put("jog_rim", f"{s}.jog", (JX + dx, JY), s, "Jog wheel", **q(2))
    P.place("jog_light", f"{s}.jog_light", JX + dx, JY, drw(94.23, "M8", "upper edge of the rim"), parent=f"{s}.jog")
    P.place("jog_plate", f"{s}.jog_plate", JX + dx, JY, drw(95.52, "M8", "its top is at 96.32"), parent=f"{s}.jog")
    P.place("jog_window", f"{s}.jog_display", JX + dx, JY, est(95.0, "just below the plate", 0.5), parent=f"{s}.jog")
    P.place(
        "tempo_well",
        f"{s}.tempo_well",
        drw(283.705 + dx, "M10", "middle"),
        drw(229.35, "M10", "middle"),
        H - 3.0,
        parent="plate_left" if dx == 0 else "plate_right",
    )
    P.put(
        "tempo_cap",
        f"{s}.tempo",
        at("F3583", dx),
        s,
        "Tempo slider",
        label="TEMPO",
        slot=dict(x=f2(283.70 + dx), y0=175.4, y1=283.3, w=2.0),
        scale=dict(x0=f2(274.70 + dx), x1=f2(292.70 + dx), y0=179.38, y1=279.37, ticks=21, major_every=10),
        **q(8),
    )
    P.put("takeover_led", f"{s}.takeover_minus", at("F3011", dx), s, "Takeover light, minus side", **q(7))
    P.put("takeover_led", f"{s}.takeover_plus", at("F3009", dx), s, "Takeover light, plus side", **q(7))
    P.put(
        "key_flip",
        f"{s}.flip_rec",
        at("F2500", dx),
        s,
        "Flip record",
        cap_icon="record",
        label="REC",
        sublabel="LOOP",
        group_label="FLIP",
        light=RED,
        **q(33),
    )
    P.put(
        "key_flip",
        f"{s}.flip_start",
        at("F2501", dx),
        s,
        "Flip start",
        cap_icon="play",
        label="START",
        sublabel="ON/OFF",
        group_label="FLIP",
        light="#ffffff",
        **q(34),
    )
    P.put("key_slot", f"{s}.flip_slot", at("F2503", dx), s, "Flip slot", label="SLOT", sublabel="SAVE", **q(32))
    P.put(
        "key_autoloop",
        f"{s}.auto_loop",
        at("F2499", dx),
        s,
        "Auto loop",
        cap_text="AUTO LOOP",
        sublabel="LOOP ACTIVE",
        group_label="LOOP",
        **q(9),
    )
    P.put("key_loop", f"{s}.loop_half", at("F3028", dx), s, "Loop half", cap_text="1/2X", sublabel="LOOP SHIFT", **q(10))
    P.put("key_loop", f"{s}.loop_double", at("F3029", dx), s, "Loop double", cap_text="2X", sublabel="LOOP SHIFT", **q(11))
    P.put("key_loop", f"{s}.loop_in", at("F3043", dx), s, "Loop in", cap_text="IN", sublabel="SLOT SELECT", **q(12))
    P.put("key_loop", f"{s}.loop_out", at("F3044", dx), s, "Loop out", cap_text="OUT", sublabel="RELOOP / EXIT", **q(13))
    P.put(
        "key_loop",
        f"{s}.param_left",
        at("F3058", dx),
        s,
        "Parameter left",
        cap_icon="arrow_left",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        **q(14),
    )
    P.put(
        "key_loop",
        f"{s}.param_right",
        at("F3059", dx),
        s,
        "Parameter right",
        cap_icon="arrow_right",
        label="PARAMETER1",
        sublabel="PARAMETER2",
        **q(14),
    )
    for f, i, t, u, col, k in (
        ("F2993", "hot_cue", "HOT CUE", "CUE LOOP", "#35d0e0", 15),
        ("F2997", "roll", "ROLL", "SAVED LOOP", "#ffb03a", 16),
        ("F3001", "slicer", "SLICER", "SLICER LOOP", "#33e08c", 17),
        ("F3005", "sampler", "SAMPLER", "PITCH PLAY", "#5b4dff", 18),
    ):
        P.put(
            "key_mode",
            f"{s}.mode_{i}",
            at(f, dx),
            s,
            f"{t.title()} mode",
            cap_text=t,
            sublabel=u,
            light=col,
            group_label="PAD MODE",
            **q(k),
        )
    for i, f in enumerate(PADS):
        P.put("pad", f"{s}.pad{i + 1}", at(f, dx), s, f"Pad {i + 1}", light=PCOL[i], photo_color=PCOL[i], **q(19))
# mixer
mx = lambda k: dict(manual_ref=f"mixer {k}")
A = lambda f: at(f, 0.0, X)
P.put("mic_led", "mixer.mic_led", A("F15967"), "mixer", "Mic light", **mx(1))
P.put(
    "switch_3",
    "mixer.mic_switch",
    A("F15970"),
    "mixer",
    "Mic off, on, talk over",
    label="OFF ON TALK OVER",
    group_label="MIC",
    **mx(1),
)
P.put("knob_mic", "mixer.mic1_level", A("F15197"), "mixer", "Mic 1 level", label="MIC 1", sublabel="LEVEL", **mx(21))
P.put("knob_mic", "mixer.mic2_level", A("F15198"), "mixer", "Mic 2 level", label="MIC 2", **mx(20))
P.put("knob_trim", "mixer.mic_hi", A("F15910"), "mixer", "Mic EQ high", label="HI", group_label="EQ", **mx(19))
P.put("knob_trim", "mixer.mic_low", A("F15911"), "mixer", "Mic EQ low", label="LOW", group_label="EQ", **mx(19))
P.put("knob_trim", "mixer.sampler_vol", A("F15195"), "mixer", "Sampler volume", label="SAMPLER VOL", **mx(18))
for f, i, t in (
    ("F15985", "mic", "MIC"),
    ("F15987", "ch3", ""),
    ("F15989", "ch1", ""),
    ("F18555", "ch2", ""),
    ("F18557", "ch4", ""),
    ("F18559", "master", ""),
):
    P.place("color_light", f"mixer.color_{i}_light", X[f].x, X[f].y, H, parent="plate_mixer")
    P.put(
        "knob_color", f"mixer.color_{i}", A(f), "mixer", f"Colour, {i}", label="LOW HI", **mx({"mic": 17, "master": 9}.get(i, 29))
    )
for f, i, t in (
    ("F15994", "echo", "ECHO"),
    ("F16003", "jet", "JET"),
    ("F15997", "pitch", "PITCH"),
    ("F16000", "filter", "FILTER"),
):
    P.put("key_colorfx", f"mixer.fx_{i}", A(f), "mixer", f"Colour effect {i}", cap_text=t, group_label="SOUND COLOR FX", **mx(16))
P.put(
    "knob_phones",
    "mixer.phones_mix",
    A("F15668"),
    "mixer",
    "Headphones mixing",
    label="MIXING",
    group_label="HEADPHONES",
    **mx(15),
)
P.put(
    "knob_phones",
    "mixer.phones_level",
    A("F15669"),
    "mixer",
    "Headphones level",
    label="LEVEL",
    group_label="HEADPHONES",
    **mx(14),
)
CH = (
    (3, "F15693", "F15163", "F15165", "F15168", "F16842", "F16811", "F18529", "F17234", ("F16029", "F16032")),
    (1, "F15692", "F15171", "F15174", "F15177", "F16923", "F16814", "F17276", "F17244", ("F16863", "F16866")),
    (2, "F15691", "F15674", "F15180", "F15183", "F16944", "F16817", "F18547", "F17256", ("F16892", "F16895")),
    (4, "F15690", "F15186", "F15189", "F15192", "F16965", "F16820", "F18551", "F17266", ("F16898", "F16901")),
)
KX = {3: 370.50, 1: 413.50, 2: 456.49, 4: 499.48}
LED = dict(
    count=10,
    y0=88.7,
    pitch=7.73,
    w=1.5,
    d=6.2,
    shape="rect",
    colors=["#ff4030", "#ff9a50", "#ff9a50", "#ff9a50", "#8ff01a", "#8ff01a", "#8ff01a", "#8ff01a", "#8ff01a", "#8ff01a"],
)
for c, tr, hi, mi, lo, me, cu, ca, asg, fxk in CH:
    P.put(
        "switch_3" if c in (3, 4) else "switch_2",
        f"mixer.input_{c}",
        A({3: "F16013", 1: "F16844", 2: "F16854", 4: "F16876"}[c]),
        "mixer",
        f"Input switch, channel {c}",
        label="LINE PHONO USB" if c in (3, 4) else "CD USB",
        **mx(22 if c in (3, 4) else 23),
    )
    for i, f in enumerate(fxk):
        P.put(
            "key_assign",
            f"mixer.fx{i + 1}_ch{c}",
            A(f),
            "mixer",
            f"FX{i + 1} to channel {c}",
            cap_text=str(i + 1),
            group_label="FX",
            **mx(24 + i),
        )
    P.put("knob_trim", f"mixer.trim_{c}", A(tr), "mixer", f"Trim, channel {c}", label="TRIM", **mx(27))
    for f, i, t in ((hi, "hi", "HI"), (mi, "mid", "MID"), (lo, "low", "LOW")):
        P.put("knob_eq", f"mixer.{i}_{c}", A(f), "mixer", f"{t}, channel {c}", label=t, group_label="ISO", **mx(28))
    P.put(
        "meter",
        f"mixer.meter_{c}",
        A(me),
        "mixer",
        f"Level, channel {c}",
        sublabel="dB",
        leds=dict(LED, columns=[f2(X[me].x)]),
        **mx(26),
    )
    P.put(
        "key_cue_mix", f"mixer.cue_{c}", A(cu), "mixer", f"Headphones cue, channel {c}", cap_text="CUE", sublabel="TAP", **mx(30)
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (drw(KX[c], "M18", "column of the slot"), drw(301.5, "M18", "cap on the middle line")),
        "mixer",
        f"Channel fader {c}",
        sublabel="CH FADER START",
        slot=dict(x=KX[c], y0=275.95, y1=327.0, w=3.0),
        scale=dict(x0=KX[c] - 12.9, x1=KX[c] + 12.9, y0=279.5, y1=323.48, ticks=11, major_every=10),
        **mx(31),
    )
    P.put(
        "switch_assign",
        f"mixer.assign_{c}",
        A(asg),
        "mixer",
        f"Crossfader assign, channel {c}",
        label="A THRU B",
        group_label="CROSS FADER ASSIGN",
        **mx(32),
    )
for i, f in enumerate(("F16006", "F16009", "F16869", "F16872")):
    ch, u = ((3, "A"), (3, "B"), (4, "A"), (4, "B"))[i]
    P.put(
        "key_usb",
        f"mixer.usb_{u.lower()}_ch{ch}",
        A(f),
        "mixer",
        f"USB {u}, channel {ch}",
        cap_text=u,
        group_label="USB",
        **mx(3),
    )
    P.put(
        "usb_led",
        f"mixer.usb_{u.lower()}_led{ch}",
        A(("F23", "F24", "F25", "F26")[i]),
        "mixer",
        f"USB {u} indicator, channel {ch}",
        **mx(2),
    )
P.put("knob_trim", "mixer.master_level", A("F15199"), "mixer", "Master level", label="LEVEL", group_label="MASTER", **mx(5))
P.put("key_cue_mix", "mixer.cue_master", A("F16988"), "mixer", "Headphones cue, master", cap_text="CUE", **mx(6))
for f, i in (("F16986", "l"), ("F22", "r")):
    P.put(
        "meter",
        f"mixer.meter_master_{i}",
        A(f),
        "mixer",
        f"Master level, {i.upper()}",
        label=i.upper(),
        leds=dict(LED, columns=[f2(X[f].x)]),
        **mx(7),
    )
P.put("knob_trim", "mixer.booth", A("F15196"), "mixer", "Booth monitor level", label="BOOTH MONITOR", **mx(8))
for f, t in (("F17103", "NOISE"), ("F17112", "DROP"), ("F17106", "LASER"), ("F17109", "SIREN")):
    P.put(
        "key_osc",
        f"mixer.osc_{t.lower()}",
        A(f),
        "mixer",
        f"Oscillator {t.lower()}",
        cap_text=t,
        group_label="OSCILLATOR",
        **mx(10),
    )
P.put("knob_fx", "mixer.osc_volume", A("F15670"), "mixer", "Oscillator volume", label="VOLUME", **mx(11))
P.put("knob_fx", "mixer.osc_parameter", A("F15671"), "mixer", "Oscillator parameter", label="PARAMETER", **mx(12))
P.put(
    "switch_assign",
    "mixer.osc_assign",
    A("F17224"),
    "mixer",
    "Oscillator assign",
    label="OSC ASSIGN",
    sublabel="3 4 MASTER",
    **mx(13),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(434.95, "M18", "middle of the slot"), X["F17285"].y),
    "mixer",
    "Crossfader",
    cap=dict(
        w=drw(9.02, "M8", "side view", 0.1),
        d=drw(20.78, "M8", "as the channel fader", 0.1),
        h=drw(16.2, "M8", "z 94.23", 0.1),
        color="#a7a9ab",
        finish="satin metallic",
        line=True,
        line_color="#f5f5f5",
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=387.94, x0=408.5, x1=461.4, w=3.02),
    scale=dict(x0=412.5, x1=457.49, y0=375.03, y1=400.83, ticks=11, major_every=10),
    **mx(33),
)
P.put("feeling_hole", "mixer.feeling_adjust", A("F18453"), "mixer", "Crossfader feeling adjust", label="FEELING ADJUST", **mx(34))

# rear: x as on the top, z above the desk
r = lambda n: dict(face="rear", manual_ref=f"rear {n}")
P.put("kensington", "rear.lock", R["F4156"], "rear", "Security slot", **r(1))
for f, i in (("F4095", "r"), ("F4109", "l")):
    P.put(
        "xlr_out",
        f"rear.master1_{i}",
        R[f],
        "rear",
        f"Master 1 out, {i.upper()}",
        label=i.upper(),
        group_label="MASTER 1",
        **r(2),
    )
z1, z2 = drw(43.32, "M7", "upper row", 0.1), drw(29.35, "M7", "lower row", 0.1)
for i, x, st in (("r", 636.14, "rca_red"), ("l", 622.14, "rca_white")):
    P.put(
        "rca",
        f"rear.master2_{i}",
        (drw(x, "M7", "socket", 0.3), z2),
        "rear",
        f"Master 2 out, {i.upper()}",
        label=i.upper(),
        group_label="MASTER 2",
        style=st,
        **r(3),
    )
for i, x in (("r", 600.05), ("l", 581.05)):
    P.put(
        "jack_635",
        f"rear.booth_{i}",
        (drw(x, "M7", "socket", 0.4), photo(29.3, "REAR", "the drawing has it 0.75 mm higher", 0.3)),
        "rear",
        f"Booth out, {i.upper()}",
        label=i.upper(),
        sublabel="TRS",
        group_label="BOOTH",
        **r(4),
    )
P.put("gnd_post", "rear.gnd_right", R["F4212"], "rear", "Signal ground, CH4 side", label="SIGNAL GND", **r(5))
P.put("gnd_post", "rear.gnd_left", R["F4319"], "rear", "Signal ground, CH3 side", label="SIGNAL GND", **r(5))
for c, x, t in (
    (4, 506.49, "PHONO"),
    (4, 492.51, "LINE"),
    (2, 456.49, "CD"),
    (1, 413.49, "CD"),
    (3, 377.50, "PHONO"),
    (3, 363.50, "LINE"),
):
    for i, z, st in (("l", z1, "rca_white"), ("r", z2, "rca_red")):
        P.put(
            "rca",
            f"rear.ch{c}_{t.lower()}_{i}",
            (drw(x, "M7+M18", "the same in the rear and top drawing", 0.1), z),
            "rear",
            f"Channel {c} {t}, {i.upper()}",
            label=t,
            sublabel=i.upper(),
            group_label=f"CH{c}",
            style=st,
            **r(6),
        )
P.put("combo", "rear.mic1", R["F4103"], "rear", "Mic 1", label="MIC 1", group_label="MIC", **r(9))
P.put("jack_635", "rear.mic2", R["F4204"], "rear", "Mic 2", label="MIC 2", sublabel="TRS", group_label="MIC", **r(9))
P.put("usb_b", "rear.usb_b", R["F4360"], "rear", "USB B", label="USB B", group_label="USB", **r(10))
P.put("usb_b", "rear.usb_a", R["F4342"], "rear", "USB A", label="USB A", group_label="USB", **r(10))
P.put("power_switch", "rear.power", R["F4379"], "rear", "Power", label=None, **r(11))
P.put("iec", "rear.ac_in", R["F4094"], "rear", "Mains inlet", label="AC IN", **r(12))
for i, (x, z) in enumerate(
    ((717.5, 36.3), (435.5, 36.3), (153.3, 36.3), (499.5, 36.33), (370.5, 36.33), (108.3, 34.7), (108.3, 25.3))
):
    P.place(
        "screw_rear",
        f"rear.screw_{i + 1}",
        photo(x, "REAR", "head", 0.3),
        0,
        photo(z, "REAR", "head", 0.3),
        face="rear",
        parent="rear_sheet",
    )
# front
P.put(
    "jack_phones",
    "front.phones",
    (drw(327.51, "M18+M8", "middle"), drw(47.0, "M8", "middle")),
    "front",
    "Headphones 6.35 mm",
    face="front",
    label="PHONES",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_mini",
    (drw(352.5, "M18+M8", "middle"), drw(47.0, "M8", "middle")),
    "front",
    "Headphones 3.5 mm",
    face="front",
    label="PHONES",
    manual_ref="front 1",
)
P.put(
    "knob_small",
    "front.curve",
    (F["F113"].x, F["F113"].z),
    "front",
    "Crossfader curve",
    face="front",
    label="CROSS FADER CURVE",
    protrude=drw(5.9, "M10", "in front of the case edge"),
    manual_ref="front 2",
)

# ==== 10. PRINTING =======================================================================================================
# [x0, y0, x1, y1] of every printed word and field, measured on the straight top picture (8 px per mm, edges at half height, +-0.05); left deck, channel 3 = pattern of the others
BX = {
    "WAKE UP": [22.34, 41.69, 36.16, 43.97],
    "2": [134.12, 37.66, 135.89, 40.44],
    "3": [176.04, 37.69, 177.91, 40.46],
    "BEATS": [212.72, 37.63, 224.83, 40.46],
    "FX SELECT": [85.04, 52.35, 101.79, 54.76],
    "FX MODE": [212.36, 52.49, 226.54, 54.89],
    "CENSOR": [20.45, 56.45, 36.11, 59.32],
    "REVERSE": [21.58, 76.09, 35.41, 78.48],
    "JOG MODE": [50.16, 76.09, 66.54, 78.47],
    "NEEDLE SEARCH": [78.57, 78.98, 109.84, 81.86],
    "LOAD": [250.14, 7.65, 257.77, 10.48],
    "INST DOUBLES": [266.9, 7.65, 289.26, 10.48],
    "BACK": [248.52, 56.42, 258.84, 59.33],
    "LOAD2": [279.12, 52.51, 289.11, 55.35],
    "PREPARE": [275.59, 56.72, 293.0, 59.44],
    "VIEW": [249.68, 76.12, 257.57, 78.46],
    "AREA": [279.38, 76.11, 287.79, 78.47],
    "JOG FEELING": [241.35, 87.61, 264.92, 90.4],
    "ADJUST": [246.74, 91.6, 260.82, 94.31],
    "STOP TIME": [273.59, 91.44, 293.79, 94.29],
    "LIGHT": [239.73, 117.91, 248.36, 120.23],
    "HEAVY": [258.57, 117.98, 268.61, 120.18],
    "FAST": [272.45, 117.59, 279.83, 119.95],
    "SLOW": [287.67, 117.59, 296.43, 119.95],
    "KEY": [271.02, 128.47, 278.11, 131.05],
    "LOCK": [269.96, 132.03, 279.5, 134.77],
    "TEMPO": [285.17, 128.33, 297.87, 131.09],
    "RESET": [285.77, 132.03, 297.31, 134.78],
    "slash": [281.3, 129.37, 283.33, 133.79],
    "key dot": [274.18, 126.15, 274.88, 126.87],
    "key dash": [289.75, 126.15, 292.87, 126.86],
    "KEYt": [24.52, 95.33, 32.38, 98.74],
    "UP": [26.05, 102.4, 31.0, 105.35],
    "SYNCtag": [24.23, 117.51, 32.55, 119.92],
    "DOWN": [22.65, 124.4, 34.07, 127.4],
    "DECK": [22.76, 195.2, 34.0, 198.33],
    "TEMPO well": [277.09, 170.43, 290.22, 173.27],
    "0": [266.43, 227.99, 268.28, 230.76],
    "minus": [266.01, 179.1, 268.72, 179.68],
    "plus": [266.01, 277.95, 268.7, 280.72],
    "QUANTIZE": [62.05, 276.88, 80.77, 279.82],
    "REV minus": [89.76, 288.3, 92.15, 288.73],
    "REV": [87.13, 291.06, 94.44, 293.79],
    "FWD plus": [219.37, 287.18, 222.02, 289.78],
    "FWD": [216.72, 291.13, 225.25, 293.87],
    "SYNC OFF": [35.79, 301.96, 51.01, 304.41],
    "PAD MODE": [144.97, 302.57, 167.11, 305.74],
    "PADline1": [84.82, 303.67, 142.33, 304.62],
    "PADline2": [169.8, 303.67, 227.23, 304.62],
    "CUE LOOP": [91.85, 320.49, 107.71, 322.94],
    "SAVED LOOP": [127.7, 320.49, 147.29, 322.95],
    "SLICER LOOP": [164.48, 320.49, 184.98, 322.95],
    "PITCH PLAY": [203.35, 320.49, 221.08, 322.84],
    "SAVED FLIP": [88.55, 324.75, 109.64, 327.14],
    "VELOCITY SAMPLER": [198.31, 324.68, 225.43, 327.12],
    "FLIPicon": [239.52, 274.55, 243.96, 277.99],
    "FLIP": [246.35, 275.26, 254.03, 278.02],
    "REC": [235.58, 280.51, 241.62, 282.78],
    "START": [249.95, 280.44, 259.44, 282.79],
    "LOOPt": [234.53, 297.68, 242.97, 300.09],
    "SLOT": [233.4, 302.68, 243.85, 305.69],
    "SAVE": [234.75, 322.62, 242.55, 325.01],
    "LOOP2": [266.57, 302.58, 277.79, 305.75],
    "LOOP ACTIVE": [262.27, 320.39, 282.53, 322.84],
    "BEATS2": [266.13, 327.64, 278.11, 330.46],
    "beat left": [257.94, 328.13, 260.24, 330.01],
    "beat right": [283.98, 328.13, 286.33, 330.03],
    "LOOP SHIFT": [263.31, 343.27, 281.36, 345.71],
    "SLOTs": [257.71, 361.55, 265.68, 363.96],
    "SELECT": [255.7, 364.43, 267.39, 366.9],
    "RELOOP/": [275.87, 361.56, 289.51, 363.96],
    "EXIT": [279.31, 364.52, 285.92, 366.88],
    "PARAMETER1": [259.46, 374.2, 284.29, 376.91],
    "PARAMline": [233.76, 383.21, 247.25, 383.62],
    "PARAMETER2": [261.69, 390.04, 282.38, 392.4],
    "PLAY/PAUSE": [31.06, 354.87, 55.44, 357.73],
    "FX SELECT box": [78.99, 52.0, 107.34, 55.34],
    "FX MODE box": [204.78, 52.05, 233.01, 55.36],
    "REVERSE box": [17.19, 75.65, 39.56, 78.91],
    "JOG MODE box": [47.17, 75.66, 69.57, 78.92],
    "VIEW box": [242.57, 75.68, 264.89, 78.93],
    "AREA box": [272.51, 75.67, 294.93, 78.93],
    "TEMPO RANGE box": [271.84, 151.19, 295.64, 154.53],
    "SYNC OFF box": [34.78, 301.55, 51.79, 304.84],
    "SAVED LOOP box": [122.36, 320.07, 152.21, 323.35],
    "SLICER LOOP box": [159.89, 320.07, 189.67, 323.36],
    "LOOP box": [232.19, 297.2, 245.15, 300.49],
    "ON/OFF box": [248.08, 297.2, 260.97, 300.49],
    "SAVE box": [232.19, 322.17, 245.15, 325.45],
    "LOOP ACTIVE box": [253.59, 319.97, 290.63, 323.23],
    "SLOT SELECT box": [253.76, 361.14, 269.65, 367.33],
    "RELOOP box": [274.57, 361.13, 290.47, 367.32],
    "PARAMETER2 box": [253.59, 389.62, 290.62, 392.85],
    "1": [92.54, 37.65, 93.62, 40.39],
    "FX1": [53.86, 44.6, 61.52, 48.1],
    "FX box": [48.11, 42.78, 70.07, 49.76],
    "SYNC box": [19.69, 116.81, 37.19, 120.19],
    "RESETt box": [21.36, 138.81, 35.42, 142.19],
    "CUE LOOP box": [84.88, 320.06, 114.72, 323.35],
    "PITCH PLAY box": [197.5, 320.1, 227.12, 323.34],
    "LOOP SHIFT box": [253.59, 342.85, 290.63, 346.1],
    "4 BEAT": [255.22, 347.25, 267.63, 349.23],
    "SHIFT box": [22.92, 252.5, 33.4, 256.03],
    "join1": [109.61, 45.99, 118.96, 46.46],
    "join2": [151.52, 45.99, 160.86, 46.46],
    "join3": [193.43, 45.99, 202.76, 46.46],
    "kline": [92.91, 31.26, 93.47, 36.27],
    "kline4": [218.49, 33.5, 218.95, 36.27],
    "dash FLIP": [244.94, 288.69, 248.52, 291.19],
    "FX2 box": [605.61, 42.49, 627.57, 49.43],
    "FX2": [611.02, 44.27, 619.53, 47.68],
    "RESETt": [23.57, 139.48, 33.45, 141.81],
    "TEMPO RANGE": [272.38, 151.66, 294.9, 154.14],
    "SHIFT": [23.32, 252.95, 33.08, 255.65],
    "ON/OFF": [248.58, 297.66, 260.43, 300.09],
    "c KLk": [281.09, 142.53, 286.14, 143.64],
    "c UPk": [26.86, 110.21, 29.52, 112.01],
    "c DNk": [26.75, 132.28, 29.48, 134.06],
    "c SYNCk": [38.57, 286.18, 47.91, 288.73],
    "c SLICER": [167.87, 312.47, 181.32, 315.48],
    "c AUTO LOOP": [260.89, 312.47, 283.12, 315.49],
    "c 1/2X": [257.26, 335.51, 265.32, 338.49],
    "c 2X": [280.03, 335.56, 284.74, 338.5],
    "c IN": [259.72, 353.57, 263.11, 356.48],
    "c OUT": [278.42, 353.52, 286.31, 356.49],
    "c P left": [260.09, 382.49, 262.57, 384.51],
    "c P right": [281.49, 382.48, 283.98, 384.51],
    "c RECk": [237.01, 288.44, 240.07, 291.55],
    "c STARTk": [253.01, 288.75, 256.02, 291.22],
    "c ON1": [90.26, 44.75, 95.6, 47.62],
    "c TAPk": [215.0, 44.8, 222.07, 47.63],
    "c CENSORk": [26.17, 64.8, 30.46, 69.6],
    "c HOT CUE": [91.25, 312.45, 107.98, 315.49],
    "c ROLL": [132.28, 312.45, 142.14, 315.49],
    "c SAMPLER": [203.2, 312.46, 221.19, 315.48],
    "c D1": [26.93, 175.83, 28.63, 179.75],
    "c D3": [26.74, 213.73, 29.53, 217.68],
    "c 2d": [584.83, 175.62, 587.51, 179.71],
    "c 4d": [584.66, 213.75, 587.5, 217.68],
    "m MIC": [323.57, 11.81, 331.53, 15.3],
    "m TALK": [333.8, 19.76, 341.08, 21.92],
    "m OVER": [333.56, 22.56, 341.61, 24.9],
    "m OFF": [314.85, 22.56, 320.58, 24.86],
    "m ON": [325.49, 22.57, 329.64, 24.86],
    "m talk mark": [336.1, 16.63, 339.34, 18.72],
    "m MIC 1": [323.18, 48.52, 332.14, 51.41],
    "m MIC 2": [322.52, 79.05, 332.44, 81.9],
    "m inf mic1": [316.71, 73.28, 323.37, 75.47],
    "m 0 mic1": [333.7, 73.27, 335.26, 75.56],
    "m LEVEL mic": [336.93, 77.05, 345.93, 79.25],
    "m inf mic2": [316.71, 103.78, 323.35, 105.96],
    "m 0 mic2": [333.7, 103.79, 335.25, 106.02],
    "m HI mic": [325.91, 109.11, 329.16, 111.81],
    "m -12 mic": [315.89, 134.26, 321.68, 136.5],
    "m +12 mic": [332.73, 134.28, 338.29, 136.48],
    "m EQ": [339.76, 138.01, 343.66, 140.31],
    "m LOW mic": [323.38, 139.52, 331.61, 142.37],
    "m -12 mic2": [315.9, 164.77, 321.71, 166.97],
    "m +12 mic2": [332.76, 164.8, 338.28, 167.03],
    "m SAMPLER VOL": [313.14, 168.94, 342.26, 172.43],
    "m inf samp": [316.69, 195.26, 323.36, 197.4],
    "m 0 samp": [333.68, 195.28, 335.24, 197.58],
    "m MIC color": [309.28, 207.37, 315.15, 209.97],
    "m LOW mcol": [313.79, 232.31, 320.77, 234.78],
    "m HI mcol": [334.66, 232.48, 337.54, 234.55],
    "m SOUND COLOR FX": [309.48, 255.94, 345.22, 259.43],
    "m HEADPHONES": [313.09, 278.98, 341.99, 282.44],
    "m MIXING": [320.96, 285.0, 334.18, 287.9],
    "m CUE ph": [315.97, 310.24, 322.03, 312.64],
    "m MASTER ph": [332.68, 310.26, 344.94, 312.61],
    "m LEVEL ph": [322.04, 319.86, 333.44, 322.57],
    "m inf ph": [316.69, 344.8, 323.34, 347.01],
    "m 0 ph": [333.67, 344.83, 335.23, 347.08],
    "m PROFESSIONAL": [313.33, 389.73, 342.39, 392.59],
    "m DJ CONTROLLER": [312.0, 393.65, 343.57, 396.56],
    "m MASTER": [533.71, 11.84, 550.92, 15.31],
    "m LEVEL ms": [537.06, 18.14, 548.51, 20.83],
    "m inf ms": [531.69, 43.07, 538.33, 45.28],
    "m 0 ms": [548.68, 43.04, 550.25, 45.31],
    "m CUE ms": [538.38, 62.25, 546.16, 65.15],
    "m L": [533.05, 77.79, 534.54, 79.99],
    "m dB ms": [540.56, 77.73, 544.37, 79.99],
    "m R": [550.48, 77.74, 552.26, 79.94],
    "m 15 ms": [540.93, 88.17, 543.76, 90.44],
    "m 12 ms": [540.91, 95.87, 543.84, 98.07],
    "m 9 ms": [541.7, 103.55, 543.18, 105.82],
    "m 6 ms": [541.76, 111.28, 543.27, 113.49],
    "m 0 msm": [541.76, 119.03, 543.29, 121.28],
    "m -6 ms": [538.85, 126.68, 543.42, 128.9],
    "m -12 ms": [538.85, 134.37, 544.32, 136.56],
    "m -18 ms": [538.85, 142.03, 544.32, 144.33],
    "m -24 ms": [538.86, 149.87, 544.51, 152.0],
    "m -30 ms": [538.85, 157.5, 544.66, 159.67],
    "m BOOTH MONITOR": [524.84, 168.91, 560.15, 172.35],
    "m inf bo": [531.68, 195.28, 538.31, 197.4],
    "m 0 bo": [548.67, 195.3, 550.23, 197.59],
    "m LOW bcol": [528.8, 232.31, 535.73, 234.82],
    "m HI bcol": [549.62, 232.51, 552.54, 234.57],
    "m OSCILLATOR": [528.74, 255.95, 555.61, 259.45],
    "m VOLUME": [534.59, 285.19, 550.45, 288.14],
    "m MIN1": [530.83, 310.33, 536.31, 312.47],
    "m MAX1": [548.23, 310.33, 554.7, 312.5],
    "m osc line1": [542.24, 311.46, 542.76, 317.62],
    "m PARAMETER": [530.91, 319.85, 553.76, 322.51],
    "m MIN2": [530.84, 344.91, 536.31, 347.04],
    "m MAX2": [548.24, 344.91, 554.71, 347.05],
    "m osc line2": [542.24, 345.97, 542.76, 353.62],
    "m OSC ASSIGN": [530.92, 356.14, 554.08, 358.97],
    "m 3 osc": [534.24, 378.39, 535.75, 380.63],
    "m 4 osc": [541.62, 378.45, 543.03, 380.51],
    "m MASTER osc": [546.23, 378.42, 558.61, 380.78],
    "m DDJ-SZ2": [526.69, 390.38, 557.95, 395.81],
    "m CROSS FADER ASSIGN": [415.88, 366.03, 453.9, 368.67],
    "m MAGVEL": [368.24, 375.0, 406.17, 377.54],
    "m A arrow": [385.95, 385.94, 387.89, 389.93],
    "m A xf": [390.4, 386.01, 393.96, 389.92],
    "m B xf": [476.52, 386.01, 479.76, 389.92],
    "m B arrow": [481.85, 385.95, 483.76, 389.94],
    "m FEELING": [472.24, 374.72, 484.73, 376.93],
    "m ADJUST": [472.13, 378.04, 483.78, 380.35],
    "m feel icon": [463.61, 375.57, 468.17, 378.99],
    "m feel plus": [461.28, 377.98, 462.45, 378.97],
    "m feel minus": [469.31, 378.26, 470.63, 378.61],
    "m xf bracket L": [359.63, 365.39, 411.92, 367.58],
    "m xf bracket R": [457.95, 365.41, 510.38, 367.58],
    "m line306": [306.2, 7.59, 307.19, 400.81],
    "m line521": [520.54, 7.63, 521.48, 400.8],
    "m line563": [562.86, 7.62, 563.85, 400.82],
    "m LINE3": [356.59, 35.02, 363.07, 37.21],
    "m PHONO3": [365.56, 34.98, 375.83, 37.25],
    "m USB3": [377.77, 34.97, 383.79, 37.28],
    "m LINE4": [485.58, 35.04, 492.04, 37.21],
    "m PHONO4": [494.57, 34.98, 504.83, 37.26],
    "m USB4": [506.77, 34.99, 512.77, 37.27],
    "m CD1": [404.97, 34.96, 409.17, 37.26],
    "m USB1": [417.03, 34.98, 423.06, 37.27],
    "m CD2": [447.92, 34.98, 452.17, 37.26],
    "m USB2": [460.02, 34.97, 466.09, 37.27],
    "m br line3": [360.35, 38.41, 366.03, 39.49],
    "m br usb3": [375.02, 38.36, 380.71, 39.48],
    "m br cd1": [406.88, 38.41, 410.58, 39.47],
    "m br usb1": [416.53, 38.37, 420.27, 39.48],
    "m br line4": [489.36, 38.36, 495.04, 39.49],
    "m br usb4": [504.03, 38.42, 509.72, 39.49],
    "m br cd2": [449.82, 38.38, 453.53, 39.48],
    "m br usb2": [459.5, 38.43, 463.18, 39.48],
    "m usb hdr word L": [369.61, 9.36, 377.96, 12.56],
    "m usb hdr word R": [498.47, 9.41, 506.86, 12.56],
    "m usb icon L": [362.55, 9.13, 367.96, 12.92],
    "m usb icon R": [491.41, 9.13, 496.83, 12.93],
    "m usb line L": [388.94, 18.62, 396.88, 45.43],
    "m usb line R": [473.19, 18.63, 480.56, 45.42],
    "m vl392 a": [391.78, 52.75, 392.29, 180.99],
    "m vl392 b": [391.76, 188.69, 392.26, 275.44],
    "m vl392 c": [391.76, 327.53, 392.25, 360.28],
    "m vl435 a": [434.77, 60.46, 435.29, 261.12],
    "m vl435 b": [434.76, 268.82, 435.26, 275.42],
    "m vl435 c": [434.75, 327.53, 435.26, 349.72],
    "m vl435 d": [434.76, 357.43, 435.24, 360.26],
    "m vl478 a": [477.81, 52.76, 478.28, 181.01],
    "m vl478 b": [477.79, 188.69, 478.26, 275.42],
    "m vl478 c": [477.79, 327.54, 478.25, 360.29],
    "m mic br up": [339.66, 62.74, 341.76, 75.52],
    "m mic br dn": [339.62, 80.79, 341.75, 93.59],
    "m eq br up": [338.06, 123.7, 341.75, 136.52],
    "m eq br dn": [339.67, 141.78, 341.75, 154.59],
    "m f10": [390.33, 278.34, 393.35, 280.66],
    "m f9": [391.24, 282.78, 392.76, 285.02],
    "m f8": [391.23, 287.21, 392.77, 289.47],
    "m f7": [391.3, 291.62, 392.71, 293.77],
    "m f6": [391.18, 295.91, 392.69, 298.23],
    "m f5": [391.26, 300.33, 392.77, 302.62],
    "m f4": [391.24, 304.82, 392.61, 306.96],
    "m f3": [391.25, 309.2, 392.78, 311.49],
    "m f2": [391.27, 313.6, 392.77, 315.87],
    "m f1": [391.43, 318.08, 392.32, 320.12],
    "m f0": [391.25, 322.35, 392.78, 324.65],
    "m g10": [433.36, 278.35, 436.33, 280.64],
    "m g0": [434.26, 322.34, 435.83, 324.66],
    "m h10": [476.35, 278.35, 479.37, 280.65],
    "m h0": [477.25, 322.34, 478.77, 324.65],
    "m fl10a": [357.63, 279.06, 369.0, 280.01],
    "m fl10b": [372.02, 279.06, 383.45, 280.01],
    "m fl9a": [357.65, 283.69, 368.99, 284.16],
    "m fl9b": [372.03, 283.7, 383.43, 284.16],
    "m fl3a": [357.65, 310.08, 369.0, 310.56],
    "m fl0a": [357.63, 323.01, 369.01, 323.95],
    "m fl0b": [372.01, 323.0, 383.44, 323.95],
    "m xf1": [412.07, 375.02, 412.95, 386.45],
    "m xf1b": [412.07, 389.45, 412.96, 400.82],
    "m xf2": [416.77, 375.03, 417.22, 386.43],
    "m xf2b": [416.76, 389.46, 417.22, 400.82],
    "m xf3": [421.27, 375.05, 421.74, 386.44],
    "m xf4": [425.77, 375.03, 426.25, 386.44],
    "m xf8": [443.75, 375.02, 444.24, 386.44],
    "m xf9": [448.27, 375.06, 448.74, 386.44],
    "m xf10": [452.78, 375.04, 453.24, 386.44],
    "m xf11": [457.05, 375.03, 457.94, 386.45],
    "m ch1num": [411.61, 262.75, 414.49, 269.67],
    "m ch2num": [454.3, 262.65, 458.98, 269.76],
    "m ch4num": [496.41, 262.76, 501.33, 269.75],
    "ch FX": [368.24, 54.83, 372.73, 57.81],
    "ch TRIM": [365.99, 79.08, 375.13, 81.87],
    "ch inf tr": [359.72, 103.72, 366.35, 105.97],
    "ch +9": [375.22, 103.72, 379.41, 105.96],
    "ch HI": [368.92, 109.12, 372.13, 111.81],
    "ch inf hi": [360.47, 134.24, 366.33, 136.5],
    "ch +6 hi": [375.72, 134.29, 379.93, 136.5],
    "ch MID": [367.15, 139.54, 373.88, 142.35],
    "ch inf mid": [359.72, 164.77, 366.33, 166.95],
    "ch +6 mid": [375.76, 164.78, 379.93, 167.05],
    "ch LOW": [366.35, 170.02, 374.59, 172.9],
    "ch inf low": [359.7, 195.27, 366.31, 197.4],
    "ch +6 low": [375.78, 195.31, 379.93, 197.57],
    "ch ISO": [383.58, 153.22, 388.42, 155.56],
    "ch 15": [356.42, 88.37, 358.85, 90.35],
    "ch 12": [356.29, 96.04, 358.84, 97.99],
    "ch 9": [356.35, 103.7, 357.75, 105.74],
    "ch 6": [356.34, 111.37, 357.69, 113.42],
    "ch 0": [356.33, 119.12, 357.68, 121.17],
    "ch -6": [355.7, 126.81, 358.72, 128.85],
    "ch -12": [355.74, 134.52, 359.69, 136.49],
    "ch -18": [355.72, 142.2, 359.71, 144.23],
    "ch -24": [355.75, 149.88, 359.8, 151.92],
    "ch -30": [355.72, 157.61, 360.04, 159.66],
    "ch dB": [350.64, 166.08, 354.41, 168.34],
    "ch HIc": [377.6, 232.47, 380.52, 234.55],
    "ch CUEch": [366.41, 246.84, 374.03, 249.7],
    "ch TAP box": [366.12, 254.27, 374.89, 257.64],
    "ch CH box": [357.32, 332.24, 383.72, 335.62],
    "ch CHFS": [358.07, 332.81, 382.94, 335.18],
    "ch A": [361.89, 340.62, 363.78, 342.76],
    "ch THRU": [366.17, 340.58, 374.31, 342.85],
    "ch B": [376.92, 340.59, 378.73, 342.8],
    "ch br A": [362.77, 343.94, 366.2, 344.98],
    "ch br B": [374.77, 343.92, 378.18, 344.96],
    "ch iso up": [383.9, 123.68, 386.06, 151.69],
    "ch iso dn": [383.9, 156.99, 386.05, 185.07],
    "c SLIPk": [53.95, 65.92, 62.08, 68.85],
    "c PANELk": [22.5, 31.0, 33.96, 33.9],
    "c CUEk": [38.57, 328.1, 47.0, 331.4],
    "c CUEbox": [40.07, 336.7, 46.0, 339.7],
    "c CUEmark": [41.5, 337.2, 44.7, 339.3],
    "c PLAYk": [37.7, 378.36, 48.3, 381.6],
    "c STUTbox": [36.0, 386.7, 50.15, 389.8],
    "c STUT": [36.8, 387.3, 49.4, 389.4],
    "c DROP": [547.03, 246.85, 557.98, 249.72],
    "c SIREN": [546.8, 265.55, 557.98, 268.4],
    "c A3": [360.78, 21.91, 363.46, 24.86],
    "c B3": [377.64, 21.89, 379.99, 24.87],
    "c f1 3": [361.09, 62.22, 362.31, 65.16],
    "c f2 3": [377.56, 62.04, 379.57, 65.13],
    "c ECHO": [312.64, 246.79, 322.87, 249.74],
    "c JET": [333.43, 246.87, 340.14, 249.74],
    "c PITCH": [312.34, 265.53, 322.97, 268.4],
    "c FILTER": [331.69, 265.67, 342.48, 268.35],
    "c NOISE": [527.28, 246.81, 538.27, 249.79],
    "c LASER": [527.21, 265.55, 538.42, 268.4],
    "ch TAP": [367.15, 255.69, 373.95, 257.94],
    "m line349": [348.57, 7.61, 349.5, 400.74],
    "ch num3": [367.82, 262.55, 372.68, 269.7],
    "ch num1": [411.61, 262.75, 414.49, 269.67],
    "ch num2": [454.3, 262.65, 458.98, 269.76],
    "ch num4": [496.41, 262.76, 501.33, 269.75],
    "ch LOWc": [357.06, 232.29, 363.79, 234.68],
}
FLIP_ICON = ("3882", "3883")
WHT, GRY, TAGC, INK, REDP = "#f4f4f4", "#9a9a9a", "#b0b0b0", "#161615", "#c0302f"
pt = lambda D_, i, n=None: [[f2(a), f2(b)] for a, b in (D_[i].get("pts") if isinstance(D_[i], dict) else D_.F[i]["pts"])]


def mv(b, dx=0.0, dy=0.0):
    return [f2(b[0] + dx), f2(b[1] + dy), f2(b[2] + dx), f2(b[3] + dy)]


def word(t, b, dx=0.0, color=WHT, src="FLAT", face="top", **k):
    b = mv(BX[b] if isinstance(b, str) else b, dx)
    P.print("printed_text", b, src, face=face, text=t, size_mm=f2(b[3] - b[1]), color=color, **k)


def cap(t, b, dx=0.0, color=WHT, level=1.5, **k):
    """letters on a key: moved back to where they are when seen from right above (the camera stands 6.8 m high)"""
    b = mv(BX[b] if isinstance(b, str) else b, dx)
    q = 1 - level / 6800.0
    b = [f2(435 + (b[0] - 435) * q), f2(205 + (b[1] - 205) * q), f2(435 + (b[2] - 435) * q), f2(205 + (b[3] - 205) * q)]
    P.print("printed_text", b, "FLAT", text=t, size_mm=f2(b[3] - b[1]), color=color, level=level, note="on the key", **k)


def tag(t, box, dx=0.0, words=None, color=TAGC):
    """grey field with dark letters: what the key does together with SHIFT"""
    P.print(
        "printed_box",
        mv(BX[box], dx),
        "FLAT",
        color=color,
        corner_r=0.1,
        note="filled field, dark letters on it: second use of the key with SHIFT",
    )
    for w_, b in words or [(t, box[:-4])]:
        word(w_, b, dx, INK)


def line(pts, mm=0.5, color=WHT, src="FLAT", face="top", **k):
    P.print(
        "printed_line",
        [f2(min(p[0] for p in pts)), f2(min(p[1] for p in pts)), f2(max(p[0] for p in pts)), f2(max(p[1] for p in pts))],
        src,
        face=face,
        points=[[f2(a), f2(b)] for a, b in pts],
        line_mm=mm,
        color=color,
        **k,
    )


def bar(b, dx=0.0, color=WHT, **k):
    """a straight printed line given by its box"""
    x0, y0, x1, y1 = mv(BX[b] if isinstance(b, str) else b, dx)
    if x1 - x0 > y1 - y0:
        line([[x0, (y0 + y1) / 2], [x1, (y0 + y1) / 2]], f2(y1 - y0), color, **k)
    else:
        line([[(x0 + x1) / 2, y0], [(x0 + x1) / 2, y1]], f2(x1 - x0), color, **k)


def ring(cx, cy, r=9.79, dot=1.0, skip=(), color=WHT, angles=range(-120, 121, 30), ends=(7.98, 10.42), mark=None, src="M18", **k):
    """printed scale of a knob: dots on a circle, a dash at each end, sometimes a dash at the middle; degrees from the rear edge, clockwise"""
    P.print(
        "printed_dots",
        [f2(cx - r - dot / 2), f2(cy - r - dot / 2), f2(cx + r + dot / 2), f2(cy + r + dot / 2)],
        src,
        centre=[f2(cx), f2(cy)],
        r_mm=r,
        dot_mm=dot,
        angles_deg=[a for a in angles if a not in skip],
        color=color,
        **(dict(end_dashes=dict(angles_deg=[-150, 150], r0=ends[0], r1=ends[1], w=0.5)) if ends else {}),
        **k,
    )
    if mark:
        line([[cx, cy - mark[1]], [cx, cy - mark[0]]], 0.5, color, src=src, note="middle mark of the scale")


def shape(ids, D_, what, src, dx=0.0, color=WHT, face="top", **k):
    """a printed sign whose true outline is in the drawing"""
    Q = [[[f2(a + dx), f2(b)] for a, b in D_.F[i]["pts"]] for i in ids]
    A = [p for q in Q for p in q]
    P.print(
        "printed_icon",
        [min(p[0] for p in A), min(p[1] for p in A), max(p[0] for p in A), max(p[1] for p in A)],
        src,
        face=face,
        icon=what,
        outlines=[simplify(q, 0.02) for q in Q],
        color=color,
        **k,
    )


def halftone(x0, y0, x1, y1, step):
    P.print(
        "printed_dots",
        [x0, y0, x1, y1],
        "M18" if x0 > 100 else "M10",
        dot_mm=0.3,
        pattern="halftone",
        row_step_mm=step,
        dot_step_mm=f2(2 * step),
        color=WHT,
        note=f"field of round dots: rows {step} mm apart, dots {2 * step:g} mm apart in a row, every second row moved half a step; looks grey from afar",
    )


def arc(cx, cy, r_out, arcs, color=WHT, src="M18", **k):
    P.print(
        "printed_arc",
        [f2(cx - r_out), f2(cy - r_out), f2(cx + r_out), f2(cy + r_out)],
        src,
        centre=[f2(cx), f2(cy)],
        r_outer=r_out,
        arcs=arcs,
        color=color,
        **k,
    )


# ---- both decks
for s, dx, fx, a, b in (("left", 0.0, "FX1", "1", "3"), ("right", DX, "FX2", "2", "4")):
    q = BX["FX box"] if dx == 0 else mv(BX["FX2 box"])
    line(
        [
            [q[0] + 0.17, q[1] + 0.17],
            [q[0] + 19.0, q[1] + 0.17],
            [q[2] - 0.2, (q[1] + q[3]) / 2],
            [q[0] + 19.0, q[3] - 0.17],
            [q[0] + 0.17, q[3] - 0.17],
            [q[0] + 0.17, q[1] + 0.17],
        ],
        0.35,
        REDP,
        note="outline pointed to the right",
    )
    word(fx, "FX1" if dx == 0 else "FX2")
    for i, x in enumerate(FXX):
        ring(
            x + dx,
            FXY,
            skip=(),
            angles=range(-180, 180, 30) if i == 3 else range(-120, 121, 30),
            ends=None if i == 3 else (8.02, 10.5),
            src="FLAT",
        )
    for i, x in enumerate(FXX[:3]):
        line([[x + dx, 31.26], [x + dx, 36.27]], 0.5)
        word(str(i + 1), ("1", "2", "3")[i], dx)
    line([[FXX[3] + dx, 33.5], [FXX[3] + dx, 36.27]], 0.5)
    word("BEATS", "BEATS", dx)
    for i in (1, 2, 3):
        bar(f"join{i}", dx, note="white line that joins the ON keys")
    for i in range(3):
        P.print(
            "printed_box",
            mv(BX["FX SELECT box"], dx + 41.935 * i),
            "FLAT",
            color=TAGC,
            corner_r=0.1,
            note="filled field, dark letters on it",
        )
        word("FX SELECT", "FX SELECT", dx + 41.935 * i, INK)
    tag("FX MODE", "FX MODE box", dx)
    word("CENSOR", "CENSOR", dx)
    tag("REVERSE", "REVERSE box", dx)
    tag("JOG MODE", "JOG MODE box", dx)
    word("NEEDLE SEARCH", "NEEDLE SEARCH", dx)
    for x in (88.8, 223.42):
        line(
            [[x + dx, 66.05], [x + 0.97 + dx, 70.52], [x - 0.97 + dx, 70.52], [x + dx, 66.05]],
            0.1,
            WHT,
            filled=True,
            level=-1.5,
            note="white triangle on the sunk field, points to the rear",
        )
    P.print(
        "printed_lines",
        [f2(93.22 + dx), 66.1, f2(218.83 + dx), 69.85],
        "M10",
        points=[[f2(93.42 + 3.913 * i + dx), 66.1, f2(93.42 + 3.913 * i + dx), 69.85] for i in range(33)],
        line_mm=0.4,
        color="#e8e8e8",
        level=-1.5,
        note="33 white marks on the sunk field",
    )
    P.print(
        "printed_dots",
        mv([247.79, 8.69, 248.53, 9.44], dx),
        "FLAT",
        points=[[f2(248.16 + dx), 9.07]],
        dot_mm=0.74,
        color=WHT,
        note="one dot: press once",
    )
    word("LOAD", "LOAD", dx)
    line([[261.0 + dx, 7.6], [259.65 + dx, 10.45]], 0.3, note="slash")
    P.print(
        "printed_dots",
        mv([263.35, 8.69, 265.75, 9.44], dx),
        "FLAT",
        points=[[f2(263.72 + dx), 9.07], [f2(265.38 + dx), 9.07]],
        dot_mm=0.74,
        color=WHT,
        note="two dots: press twice",
    )
    word("INST. DOUBLES", "INST DOUBLES", dx)
    word("BACK", "BACK", dx)
    word("LOAD", "LOAD2", dx)
    word("PREPARE", "PREPARE", dx)
    tag("VIEW", "VIEW box", dx)
    tag("AREA", "AREA box", dx)
    word("JOG FEELING", "JOG FEELING", dx)
    word("ADJUST", "ADJUST", dx)
    word("LIGHT", "LIGHT", dx)
    word("HEAVY", "HEAVY", dx)
    ring(253.71 + dx, 107.27, 10.5, 0.62, angles=[v for v in range(-120, 121, 24) if v], ends=None, src="M10")
    for sg in (-1, 1):
        line([[253.71 + sg * 5.23 + dx, 114.51], [253.71 + sg * 6.75 + dx, 116.62]], 0.6, src="M10", note="end mark of the scale")
    line([[253.71 + dx, 95.7], [253.71 + dx, 98.72]], 0.6, src="M10", note="middle mark of the scale")
    word("STOP TIME", "STOP TIME", dx)
    word("FAST", "FAST", dx)
    word("SLOW", "SLOW", dx)
    arc(
        283.70 + dx,
        107.27,
        10.79,
        [dict(a0=v + 1.5, a1=v + 28.4, w0=0.62, w1=0.62) for v in range(-150, 150, 30)],
        src="M10",
        note="ten white arcs with gaps of 3 degrees",
    )
    bar("key dot", dx, note="dot: press shortly")
    bar("key dash", dx, note="dash: hold")
    word("KEY", "KEY", dx)
    word("LOCK", "LOCK", dx)
    word("TEMPO", "TEMPO", dx)
    word("RESET", "RESET", dx)
    line([[283.15 + dx, 129.4], [281.45 + dx, 133.75]], 0.4, note="slash")
    tag("TEMPO RANGE", "TEMPO RANGE box", dx)
    halftone(f2(17.77 + dx), 93.57, f2(38.97 + dx), 145.57, 0.55)
    word("KEY", "KEYt", dx)
    word("UP", "UP", dx)
    word("DOWN", "DOWN", dx)
    P.print(
        "printed_box",
        mv([21.35, 116.99, 35.43, 120.22], dx),
        "FLAT",
        color=TAGC,
        corner_r=0.1,
        note="filled field, dark letters on it",
    )
    word("SYNC", "SYNCtag", dx, INK)
    P.print(
        "printed_box",
        mv([21.35, 138.99, 35.43, 142.22], dx),
        "FLAT",
        color=TAGC,
        corner_r=0.1,
        note="filled field, dark letters on it",
    )
    word("RESET", "RESETt", dx, INK)
    shape(["F3693"], T, "arrow bent round the jog wheel, a point at each end, wide field in the middle", "M10", dx, "#a8a8a8")
    word(
        "− SKIP +",
        [69.9, 102.5, 82.9, 115.9],
        dx,
        "#3c3c3c",
        rotate_deg=-46.5,
        height_mm=3.4,
        note="runs along the arrow, square to the radius of the jog; letters 3.4 mm high",
    )
    P.brand(
        mv([46.6, 92.9, 59.9, 112.8], dx),
        "FLAT",
        (
            "software partner logo: word, white disc 13.1 mm across at (53.3, 103.0) with its sign, a line below"
            if dx == 0
            else "the same partner logo"
        ),
    )
    word("DECK", "DECK", dx, level=0.3)
    P.print(
        "printed_arc",
        mv([20.38, 188.74, 36.31, 204.67], dx),
        "M10",
        centre=[f2(28.34 + dx), 196.71],
        r_outer=7.97,
        arcs=[dict(a0=0, a1=360, w0=0.31, w1=0.31)],
        color=WHT,
        level=0.3,
        note="thin circle round DECK",
    )
    word("TEMPO", "TEMPO well", dx, level=-3.0)
    for i in range(21):
        for x in (274.70, 284.70):
            line(
                [[x + dx, 179.38 + 5 * i], [x + 8.0 + dx, 179.38 + 5 * i]],
                1.0 if i in (0, 20) else 0.5,
                "#efefef",
                src="M10",
                level=-3.0,
            )
    bar("minus", dx)
    word("0", "0", dx)
    word("+", "plus", dx)
    P.print(
        "printed_dots",
        mv([266.95, 189.03, 267.55, 269.62], dx),
        "M10",
        points=[[f2(267.25 + dx), f2(189.33 + 2.5 * i)] for i in list(range(15)) + list(range(18, 33))],
        dot_mm=0.6,
        color=WHT,
    )
    word("QUANTIZE", "QUANTIZE", dx)
    shape(["F3749"], T, "arrow bent round the jog wheel, its point to the right", "M10", dx)
    shape(["F3865"], T, "arrow bent round the jog wheel, its point to the left", "M10", dx)
    bar("REV minus", dx)
    word("REV", "REV", dx)
    word("+", "FWD plus", dx)
    word("FWD", "FWD", dx)
    for x, y, d, w_ in ((43.29, 287.55, 24.9, 0.5), (43.29, 329.94, 40.8, 0.5), (43.29, 379.97, 40.8, 0.5)):
        P.print(
            "printed_arc",
            mv([x - d / 2, y - d / 2, x + d / 2, y + d / 2], dx),
            "M10",
            centre=[f2(x + dx), y],
            r_outer=f2(d / 2),
            arcs=[dict(a0=0, a1=360, w0=w_, w1=w_)],
            color=WHT,
            note="white circle round the key",
        )
    tag("SYNC OFF", "SYNC OFF box", dx)
    word("PLAY/PAUSE", "PLAY/PAUSE", dx)
    word("PAD MODE", "PAD MODE", dx)
    bar("PADline1", dx)
    bar("PADline2", dx)
    for w_ in ("CUE LOOP", "SAVED LOOP", "SLICER LOOP", "PITCH PLAY", "SAVE", "LOOP ACTIVE", "PARAMETER2"):
        tag(w_, w_ + " box", dx)
    word("— SAVED FLIP", "SAVED FLIP", dx, GRY, note="long dash: hold the key")
    word("— VELOCITY SAMPLER", "VELOCITY SAMPLER", dx, GRY, note="long dash: hold the key")
    shape(["F" + i for i in FLIP_ICON], T, "round arrow over a dot", "M10", dx)
    word("FLIP", "FLIP", dx)
    word("REC", "REC", dx, REDP)
    word("START", "START", dx)
    P.print("printed_frame", mv([232.01, 284.24, 245.01, 295.64], dx), "M10", line_mm=0.5, corner_r=1.0, color=REDP)
    P.print("printed_frame", mv([248.01, 284.24, 261.01, 295.64], dx), "M10", line_mm=0.5, corner_r=1.0, color=WHT)
    line([[245.7 + dx, 289.94], [247.35 + dx, 289.94]], 0.5, GRY)
    tag("LOOP", "LOOP box", dx, [("LOOP", "LOOPt")])
    tag("ON/OFF", "ON/OFF box", dx)
    word("SLOT", "SLOT", dx)
    P.print(
        "printed_frame",
        mv([248.84, 303.99, 295.39, 370.50], dx),
        "FLAT",
        line_mm=0.4,
        corner_r=1.0,
        color=REDP,
        title="LOOP",
        title_gap=mv([262.8, 303.9, 281.2, 304.3], dx),
        note="red frame, open at the word LOOP",
    )
    word("LOOP", "LOOP2", dx)
    word("BEATS", "BEATS2", dx)
    line(
        [[257.94 + dx, 329.07], [260.24 + dx, 328.13], [260.24 + dx, 330.01], [257.94 + dx, 329.07]],
        0.1,
        filled=True,
        note="white triangle to the left",
    )
    line(
        [[286.33 + dx, 329.07], [283.98 + dx, 328.13], [283.98 + dx, 330.01], [286.33 + dx, 329.07]],
        0.1,
        filled=True,
        note="white triangle to the right",
    )
    tag("LOOP SHIFT", "LOOP SHIFT box", dx)
    word("◄", [258.3, 343.62, 260.25, 345.35], dx, INK)
    word("►", [284.1, 343.62, 286.05, 345.35], dx, INK)
    word("— 4 BEAT", "4 BEAT", dx, GRY, note="long dash: hold the key")
    tag("SLOT SELECT", "SLOT SELECT box", dx, [("SLOT", "SLOTs"), ("SELECT", "SELECT")])
    tag("RELOOP/EXIT", "RELOOP box", dx, [("RELOOP/", "RELOOP/"), ("EXIT", "EXIT")])
    word("PARAMETER1", "PARAMETER1", dx)
    bar("PARAMline", dx, "#8a8a8a")
    word("◄", [258.0, 390.35, 259.95, 392.1], dx, INK)
    word("►", [283.85, 390.35, 285.8, 392.1], dx, INK)
    # letters on the keys
    for w_, k, col, lv in (
        (None, "c CENSORk", RED, 1.5),
        ("SLIP", "c SLIPk", RED, 1.5),
        ("TAP", "c TAPk", RED, 1.0),
        ("SYNC", "c SYNCk", RED, 1.5),
        ("CUE", "c CUEk", AMBER, 1.5),
        ("HOT CUE", "c HOT CUE", "#f4f4f4", 1.5),
        ("ROLL", "c ROLL", "#f4f4f4", 1.5),
        ("SLICER", "c SLICER", "#f4f4f4", 1.5),
        ("SAMPLER", "c SAMPLER", "#f4f4f4", 1.5),
        ("AUTO LOOP", "c AUTO LOOP", RED, 1.5),
        ("1/2X", "c 1/2X", RED, 1.5),
        ("2X", "c 2X", RED, 1.5),
        ("IN", "c IN", RED, 1.5),
        ("OUT", "c OUT", RED, 1.5),
        ("◄", "c P left", RED, 1.5),
        ("►", "c P right", RED, 1.5),
        ("▲", "c UPk", INK, 1.5),
        ("▼", "c DNk", INK, 1.5),
        ("●", "c RECk", RED, 1.5),
        ("►", "c STARTk", "#f4f4f4", 1.5),
    ):
        if w_:
            cap(w_, k, dx, col, lv)
    for i in range(3):
        cap("ON", "c ON1", dx + 41.935 * i, RED, 1.0)
    P.print(
        "printed_icon",
        mv(BX["c CENSORk"], dx),
        "FLAT",
        icon="round arrow that turns back, with a bar across it from lower left to upper right and five dots along its lower right side",
        color=RED,
        level=1.5,
    )
    for c_, col in (([253.85, 67.6], RED), ([283.85, 67.6], RED), ([283.62, 143.09], "#91b7fe")):
        P.print(
            "printed_line",
            mv([c_[0] - 2.5, c_[1] - 0.55, c_[0] + 2.5, c_[1] + 0.55], dx),
            "FLAT",
            points=[[f2(c_[0] - 1.97 + dx), c_[1]], [f2(c_[0] + 1.97 + dx), c_[1]]],
            line_mm=1.1,
            color=col,
            level=1.5,
            note="bar with round ends on the key",
        )
    P.print(
        "printed_box", mv(BX["c CUEbox"], dx), "FLAT", color="#050505", corner_r=0.1, level=1.5, note="black field on the key"
    )
    P.print(
        "printed_icon",
        mv(BX["c CUEmark"], dx),
        "FLAT",
        icon="bar and triangle to the left (back to the start)",
        color="#a8a8a8",
        level=1.5,
    )
    P.print(
        "printed_icon", mv(BX["c PLAYk"], dx), "FLAT", icon="play triangle, slash, two pause bars", color="#a6e81a", level=1.5
    )
    P.print(
        "printed_box", mv(BX["c STUTbox"], dx), "FLAT", color="#050505", corner_r=0.1, level=1.5, note="black field on the key"
    )
    cap("STUTTER", "c STUT", dx, "#bdbdbd")
    P.print(
        "printed_box", mv(BX["SHIFT box"], dx), "FLAT", color="#f4f4f4", corner_r=0.1, level=1.5, note="white field on the key"
    )
    cap("SHIFT", "SHIFT", dx, INK)
for n_, k, dx, col in (
    ("1", "c D1", 0, "#76b5f5"),
    ("3", "c D3", 0, "#f4f4f4"),
    ("2", "c 2d", 0, "#76b5f5"),
    ("4", "c 4d", 0, "#f4f4f4"),
):
    cap(n_, k, dx, col, 1.5)
word("WAKE UP", "WAKE UP")
P.print("printed_frame", [17.93, 40.76, 40.41, 44.76], "M10", line_mm=0.33, corner_r=0.56, color=WHT)
cap("PANEL", "c PANELk", 0, RED)
for i, w_ in (
    (("F4096", "F4097"), "power sign"),
    (("F4105", "F4106", "F4107"), "laptop"),
    (("F4108", "F4101", "F4102"), "laptop"),
):
    shape(i, T, w_ + ": thin outline", "M10", color="#e8e8e8")
word("A", [166.69, 4.64, 169.53, 7.61], src="M10")
word("B", [196.06, 4.64, 198.5, 7.61], src="M10")
for x0, x1, y in ((118.76, 132.73, 7.35), (172.13, 181.1, 6.35), (201.63, 214.6, 6.35)):
    line(
        [[x0, y - 0.15], [x1 - 0.6, y - 0.15], [x1 - 0.15, y - 0.6], [x1 - 0.15, 3.98]],
        0.3,
        GRY,
        src="M10",
        note="thin line that turns to the rear edge: it points at the socket behind",
    )
P.brand([576.4, 15.4, 620.2, 26.0], "FLAT", "software partner logo, raised or printed bright white")

# ---- mixer
for k in ("line306", "line563"):
    bar("m " + k, note="white line, round ends")
for k in ("line349", "line521"):
    bar("m " + k, color="#a6a6a6", note="grey line, round ends")
for k in ("vl392 a", "vl392 b", "vl392 c", "vl435 a", "vl435 b", "vl435 c", "vl435 d", "vl478 a", "vl478 b", "vl478 c"):
    bar("m " + k, color="#7c7c7c", note="thin grey line between two channels; stops at the screws")
for b_ in (
    (308.11, 11.2, 346.91, 15.9),
    (308.11, 168.28, 346.91, 172.98),
    (308.11, 278.32, 346.91, 283.02),
    (308.11, 239.96, 346.91, 275.46),
    (308.11, 206.07, 346.91, 236.06),
    (351.1, 206.07, 389.9, 236.06),
    (394.1, 206.07, 432.89, 236.06),
    (437.09, 206.07, 475.89, 236.06),
    (480.08, 206.07, 518.88, 236.06),
    (523.08, 206.07, 561.88, 236.06),
    (523.08, 11.2, 561.88, 15.9),
    (523.08, 168.28, 561.88, 172.98),
    (525.28, 255.36, 559.68, 260.06),
):
    halftone(*b_, 0.55)
for x in (352.85, 395.85, 438.84, 481.83):
    halftone(x, 52.64, f2(x + 35.3), 72.54, 0.7)
for t, k in (
    ("MIC", "MIC"),
    ("TALK", "TALK"),
    ("OVER", "OVER"),
    ("OFF", "OFF"),
    ("ON", "ON"),
    ("MIC 1", "MIC 1"),
    ("MIC 2", "MIC 2"),
    ("LEVEL", "LEVEL mic"),
    ("HI", "HI mic"),
    ("LOW", "LOW mic"),
    ("EQ", "EQ"),
    ("SAMPLER VOL", "SAMPLER VOL"),
    ("MIC", "MIC color"),
    ("SOUND COLOR FX", "SOUND COLOR FX"),
    ("HEADPHONES", "HEADPHONES"),
    ("MIXING", "MIXING"),
    ("CUE", "CUE ph"),
    ("MASTER", "MASTER ph"),
    ("LEVEL", "LEVEL ph"),
    ("PROFESSIONAL", "PROFESSIONAL"),
    ("DJ CONTROLLER", "DJ CONTROLLER"),
    ("MASTER", "MASTER"),
    ("LEVEL", "LEVEL ms"),
    ("L", "L"),
    ("dB", "dB ms"),
    ("R", "R"),
    ("15", "15 ms"),
    ("12", "12 ms"),
    ("9", "9 ms"),
    ("6", "6 ms"),
    ("0", "0 msm"),
    ("− 6", "-6 ms"),
    ("− 12", "-12 ms"),
    ("− 18", "-18 ms"),
    ("− 24", "-24 ms"),
    ("− 30", "-30 ms"),
    ("BOOTH MONITOR", "BOOTH MONITOR"),
    ("OSCILLATOR", "OSCILLATOR"),
    ("VOLUME", "VOLUME"),
    ("MIN", "MIN1"),
    ("MAX", "MAX1"),
    ("PARAMETER", "PARAMETER"),
    ("MIN", "MIN2"),
    ("MAX", "MAX2"),
    ("OSC ASSIGN", "OSC ASSIGN"),
    ("3", "3 osc"),
    ("4", "4 osc"),
    ("MASTER", "MASTER osc"),
    ("CROSS FADER ASSIGN", "CROSS FADER ASSIGN"),
    ("A", "A xf"),
    ("B", "B xf"),
    ("FEELING", "FEELING"),
    ("ADJUST", "ADJUST"),
    ("LINE", "LINE3"),
    ("PHONO", "PHONO3"),
    ("USB", "USB3"),
    ("LINE", "LINE4"),
    ("PHONO", "PHONO4"),
    ("USB", "USB4"),
    ("CD", "CD1"),
    ("USB", "USB1"),
    ("CD", "CD2"),
    ("USB", "USB2"),
):
    word(t, "m " + k)
for k in ("inf mic1", "inf mic2", "inf samp", "inf ph", "inf ms", "inf bo"):
    word("−∞", "m " + k)
for k in ("0 mic1", "0 mic2", "0 samp", "0 ph", "0 ms", "0 bo"):
    word("0", "m " + k)
for t, k in (("−12", "-12 mic"), ("+12", "+12 mic"), ("−12", "-12 mic2"), ("+12", "+12 mic2")):
    word(t, "m " + k)
shape(["F17293", "F17294", "F17295", "F17319"], X, "lamp that shines: bar with three rays above it", "M18")
for x0, x1 in ((317.35, 337.66), (360.35, 380.71), (489.36, 509.72)):
    y0, m_ = (25.9, (x0 + x1) / 2) if x0 < 340 else (38.4, (x0 + x1) / 2)
    line([[x0 + 0.15, y0], [x0 + 0.15, y0 + 0.95], [x0 + 5.8, y0 + 0.95]], 0.3, note="bracket of the switch")
    line([[x1 - 0.15, y0], [x1 - 0.15, y0 + 0.95], [x1 - 5.8, y0 + 0.95]], 0.3, note="bracket of the switch")
    P.print(
        "printed_dots",
        [f2(m_ - 3.5), f2(y0 + 0.1), f2(m_ + 3.5), f2(y0 + 1.1)],
        "FLAT",
        points=[[f2(m_ + v), f2(y0 + 0.62)] for v in (-3, 0, 3)],
        dot_mm=1.0,
        color=WHT,
    )
for x0, x1 in ((406.88, 420.27), (449.82, 463.18)):
    line([[x0 + 0.15, 38.4], [x0 + 0.15, 39.35], [x0 + 3.7, 39.35]], 0.3, note="bracket of the switch")
    line([[x1 - 0.15, 38.4], [x1 - 0.15, 39.35], [x1 - 3.7, 39.35]], 0.3, note="bracket of the switch")
    P.print(
        "printed_dots",
        [f2((x0 + x1) / 2 - 2.0), 38.5, f2((x0 + x1) / 2 + 2.0), 39.5],
        "FLAT",
        points=[[f2((x0 + x1) / 2 + v), 39.02] for v in (-1.5, 1.5)],
        dot_mm=1.0,
        color=WHT,
    )
for x0 in (353.0, 481.98):
    P.print(
        "printed_box",
        [x0, 8.03, f2(x0 + 35.0), 13.83],
        "M18",
        color="#f6f6f6",
        corner_r=1.9,
        corners="rear corners only",
        level=0.3,
        note="white field across the head of the glossy USB panel",
    )
word("USB", "m usb hdr word L", color="#4d4c4c", level=0.3)
word("USB", "m usb hdr word R", color="#4d4c4c", level=0.3)
for i, dx in ((("F17486", "F17487", "F17489"), 0.0), (("F17486", "F17487", "F17489"), 128.88)):
    shape(i, X, "laptop: thin outline", "M18", dx, "#5e5e5e", level=0.3)
line([[388.6, 18.75], [391.95, 18.75], [391.95, 45.3]], 0.3, "#9a9a9a", note="line from the USB keys to the input switches")
line([[387.2, 45.3], [396.88, 45.3]], 0.3, "#9a9a9a")
line([[480.85, 18.75], [478.05, 18.75], [478.05, 45.3]], 0.3, "#9a9a9a", note="line from the USB keys to the input switches")
line([[473.19, 45.3], [482.8, 45.3]], 0.3, "#9a9a9a")
line([[339.6, 62.89], [341.6, 62.89], [341.6, 75.52]], 0.3, "#c4c4c4", note="bracket MIC 1, LEVEL, MIC 2")
line([[341.6, 80.79], [341.6, 93.44], [339.6, 93.44]], 0.3, "#c4c4c4")
line([[339.6, 123.87], [341.6, 123.87], [341.6, 136.52]], 0.3, "#c4c4c4", note="bracket HI, EQ, LOW")
line([[341.6, 141.78], [341.6, 154.44], [339.6, 154.44]], 0.3, "#c4c4c4")
for x, y, kw in (
    (327.51, 62.88, {}),
    (327.51, 93.37, {}),
    (327.51, 123.87, dict(skip=(0,), mark=(7.98, 10.5))),
    (327.51, 154.37, dict(skip=(0,), mark=(7.98, 10.5))),
    (542.48, 184.86, {}),
    (327.51, 299.94, dict(skip=(0,), mark=(7.98, 10.5))),
    (327.51, 334.44, {}),
):
    ring(x, y, **kw)
ring(327.51, 184.86, color=REDP)
ring(542.48, 32.72, angles=range(-120, 31, 30), note="from 60 to 120 degrees a white arc takes the place of the dots")
arc(
    542.48,
    32.72,
    10.45,
    [dict(a0=60, a1=120, w0=0.62, w1=0.62)],
    note="ends turn inwards 1.2 mm, a small dash points outwards at 90 degrees",
)
for x, k in ((327.51, "mcol"), (542.48, "bcol")):
    word("LOW", f"m LOW {k}")
    word("HI", f"m HI {k}")
for x in (327.51, 370.50, 413.50, 456.49, 499.48, 542.48):
    arc(
        x,
        220.41,
        12.91,
        [dict(a0=-149.4, a1=-2.2, w0=0.62, w1=0.62), dict(a0=2.2, a1=149.4, w0=0.62, w1=0.62)],
        note="white arc round the colour knob, a dark gap 1 mm wide on both sides of it",
    )
for c, x in KX.items():
    o = f2(x - 370.50)
    for t, k in (
        ("FX", "FX"),
        ("TRIM", "TRIM"),
        ("−∞", "inf tr"),
        ("+9", "+9"),
        ("HI", "HI"),
        ("−∞", "inf hi"),
        ("+6", "+6 hi"),
        ("MID", "MID"),
        ("−∞", "inf mid"),
        ("+6", "+6 mid"),
        ("LOW", "LOW"),
        ("−∞", "inf low"),
        ("+6", "+6 low"),
        ("ISO", "ISO"),
        ("15", "15"),
        ("12", "12"),
        ("9", "9"),
        ("6", "6"),
        ("0", "0"),
        ("-6", "-6"),
        ("-12", "-12"),
        ("-18", "-18"),
        ("-24", "-24"),
        ("-30", "-30"),
        ("dB", "dB"),
        ("LOW", "LOWc"),
        ("HI", "HIc"),
        ("A", "A"),
        ("THRU", "THRU"),
        ("B", "B"),
    ):
        word(t, "ch " + k, o)
    word(str(c), f"ch num{c}")
    ring(x, 93.37)
    for y in (123.87, 154.37, 184.86):
        ring(x, y, skip=(0,), mark=(7.98, 10.5))
    line([[383.9 + o, 123.85], [385.95 + o, 123.85], [385.95 + o, 151.8]], 0.3, "#b0b0b0", note="bracket HI, MID, LOW")
    line([[385.95 + o, 156.99], [385.95 + o, 184.9], [383.9 + o, 184.9]], 0.3, "#b0b0b0")
    P.print("printed_box", mv(BX["ch TAP box"], o), "FLAT", color=TAGC, corner_r=0.1, note="filled field, dark letters on it")
    word("TAP", "ch TAP", o, INK)
    P.print("printed_box", mv(BX["ch CH box"], o), "FLAT", color=TAGC, corner_r=0.1, note="filled field, dark letters on it")
    word("CH FADER START", "ch CHFS", o, INK)
    line([[362.92 + o, 343.94], [362.92 + o, 344.8], [366.2 + o, 344.8]], 0.3, "#c0c0c0", note="bracket of the switch")
    line([[378.03 + o, 343.92], [378.03 + o, 344.8], [374.77 + o, 344.8]], 0.3, "#c0c0c0", note="bracket of the switch")
    P.print(
        "printed_dots",
        mv([367.0, 344.32, 374.0, 345.32], o),
        "M18",
        points=[[f2(x + v), 344.82] for v in (-3, 0, 3)],
        dot_mm=1.0,
        color=WHT,
    )
    for i in range(11):
        for x0 in (-12.9, 1.5):
            line(
                [[x + x0, 279.50 + 4.398 * i], [x + x0 + 11.4, 279.50 + 4.398 * i]], 1.0 if i in (0, 10) else 0.5, WHT, src="M18"
            )
    cap("CUE", [366.41, 246.84, 374.03, 249.7], o, INK, 1.5)
    cap("1", "c f1 3", o, RED, 1.5)
    cap("2", "c f2 3", o, RED, 1.5)
for o in (0.0, 42.98, 85.97):
    for i in range(11):
        word(str(10 - i), "m f" + str(10 - i), o)
for o in (0.0, 128.98):
    cap("A", "c A3", o, INK, 1.5)
    cap("B", "c B3", o, INK, 1.5)
cap("CUE", "m CUE ms", 0, INK, 1.5)
for w_ in ("ECHO", "JET", "PITCH", "FILTER"):
    cap(w_, "c " + w_, 0, "#7fb2ff", 1.5)
for w_ in ("NOISE", "DROP", "LASER", "SIREN"):
    cap(w_, "c " + w_, 0, RED, 1.5)
line(
    [
        [523.73, 240.71],
        [560.72, 240.71],
        [561.23, 241.4],
        [561.23, 272.6],
        [542.48, 281.82],
        [523.73, 272.6],
        [523.73, 241.4],
        [523.73, 240.71],
    ],
    0.5,
    REDP,
    src="M18",
    note="red shield: frame whose front edge runs to a point",
)
for y in (299.94, 334.49):
    arc(
        542.48,
        y,
        10.83,
        [dict(a0=-149.9, a1=-2.4, w0=0.7, w1=1.03), dict(a0=2.3, a1=149.9, w0=1.03, w1=1.52)],
        REDP,
        note="red arc that grows wider clockwise; a red dash 3 mm long across its start at -148 degrees",
    )
bar("m osc line1", color="#858585")
bar("m osc line2", color="#858585")
line([[534.81, 377.4], [534.81, 376.5], [538.0, 376.5]], 0.3, "#c8c8c8", note="bracket of the switch")
line([[550.05, 377.4], [550.05, 376.5], [546.9, 376.5]], 0.3, "#c8c8c8", note="bracket of the switch")
P.print(
    "printed_dots",
    [538.98, 375.98, 545.98, 376.98],
    "FLAT",
    points=[[539.48, 376.48], [542.48, 376.48], [545.48, 376.48]],
    dot_mm=1.0,
    color=WHT,
)
line([[359.78, 365.39], [359.78, 366.9], [360.4, 367.43], [411.92, 367.43]], 0.3, "#8a8a8a", note="bracket CROSS FADER ASSIGN")
line([[510.23, 365.41], [510.23, 366.9], [509.6, 367.43], [457.95, 367.43]], 0.3, "#8a8a8a")
line([[387.7, 385.95], [386.1, 387.94], [387.7, 389.93]], 0.6, note="arrow head to the left")
line([[482.05, 385.95], [483.6, 387.94], [482.05, 389.93]], 0.6, note="arrow head to the right")
shape(["F18331", "F18332"], X, "two bent arrows round the hole: turn it", "M18")
word("+", "m feel plus")
bar("m feel minus")
for i in range(11):
    for y0 in (375.03, 389.46):
        line([[412.50 + 4.499 * i, y0], [412.50 + 4.499 * i, y0 + 11.4]], 0.95 if i in (0, 5, 10) else 0.5, WHT, src="M18")
P.brand([400.9, 15.4, 470.2, 25.6], "FLAT", "maker logo, white, in the middle of the rear edge of the mixer")
P.brand(BX["m MAGVEL"], "FLAT", "trade mark of the crossfader")
P.brand(BX["m DDJ-SZ2"], "FLAT", "product name in white letters 5.4 mm high: write the neutral name of your model here")

# ---- front wall (x as on the top, z above the desk)
fz = lambda b: [b[0], f2(98.45 - b[3]), b[2], f2(98.45 - b[1])]
word("PHONES", fz([332.34, 39.59, 347.65, 42.38]), src="FRONT", face="front")
line([[335.47, 46.9], [344.5, 46.9]], 0.5, src="FRONT", face="front")
word("PROFESSIONAL DJ CONTROLLER", fz([389.97, 47.86, 462.45, 51.15]), src="FRONT", face="front")
P.brand(
    fz([467.28, 46.53, 494.27, 51.15]),
    "FRONT",
    "product name in white letters 4.6 mm high: write the neutral name of your model here",
    face="front",
)
word("CROSS FADER CURVE", fz([523.2, 33.6, 563.88, 36.45]), src="FRONT", face="front")
shape(["F7"], F, "cross: slow curve", "M8", face="front")
shape(["F48"], F, "two slopes under a bar: sharp curve", "M8", face="front")
P.print(
    "printed_dots",
    [531.2, 38.2, 553.8, 60.3],
    "M8",
    face="front",
    centre=[542.49, 49.02],
    r_mm=10.77,
    dot_mm=1.0,
    angles_deg=list(range(-120, 121, 30)),
    color=WHT,
    end_dashes=dict(angles_deg=[-150, 150], r0=8.85, r1=11.6, w=0.5),
)
P.brand(fz([97.22, 34.22, 214.59, 62.1]), "FRONT", "software partner logo, large", face="front")
P.brand(fz([629.87, 36.61, 804.47, 61.3]), "FRONT", "maker logo, large", face="front")

# ---- rear wall (x as on the top, z above the desk); read from the straight rear picture, x' = 870 - x
rz = lambda b: [f2(870 - b[2]), f2(98.45 - b[3]), f2(870 - b[0]), f2(98.45 - b[1])]
RW = lambda t, b, **k: word(t, rz(b), src="REAR", face="rear", **k)
P.brand([747.2, 48.8, 843.4, 62.5], "REAR", "maker logo", face="rear")
for (x0, x1, z0, z1, zt), seps, heads in (
    (
        (149.67, 300.05, 77.88, 49.3, 44.33),
        (222.85, 258.85),
        (
            ("MASTER 1", [177.37, 45.63, 195.4, 48.64]),
            ("MASTER 2", [231.42, 45.63, 250.33, 48.64]),
            ("BOOTH", [272.9, 45.63, 285.9, 48.64]),
        ),
    ),
    (
        (348.6, 521.03, 77.95, 39.45, 33.43),
        (391.87, 434.8, 477.84),
        (
            ("CH4", [364.79, 34.41, 375.31, 38.61]),
            ("CH2", [407.63, 34.41, 418.23, 38.61]),
            ("CH1", [450.92, 34.41, 460.5, 38.6]),
            ("CH3", [493.79, 34.4, 504.38, 38.6]),
        ),
    ),
    ((558.63, 624.75, 77.59, 39.45, 33.43), (), (("MIC", [586.78, 34.3, 596.55, 38.49]),)),
    ((640.06, 706.15, 77.59, 39.45, 33.42), (), (("USB", [671.32, 34.31, 682.04, 38.51]),)),
):
    P.print(
        "printed_frame",
        rz([x0, zt, x1, z0]),
        "REAR",
        face="rear",
        line_mm=0.47,
        corner_r=1.5,
        color=WHT,
        corners="the two upper corners only",
        note=(
            "white frame; two thirds of it are open where a screw stands on the line" if x0 in (149.67, 348.6) else "white frame"
        ),
    )
    P.print(
        "printed_box",
        rz([x0, zt, x1, z1]),
        "REAR",
        face="rear",
        color="#f6f6f6",
        corner_r=1.5,
        corners="the two upper corners only",
        note="white head of the frame with dark words" + ("; small notch in its upper edge at each inner line" if seps else ""),
    )
    for v in seps:
        line([[870 - v, 98.45 - z1], [870 - v, 98.45 - z0]], 0.47, src="REAR", face="rear")
    for t, b in heads:
        RW(t, b, color=INK)
for t, b in (
    ("R", [185.59, 51.72, 187.75, 54.38]),
    ("L", [211.67, 51.87, 213.45, 54.52]),
    ("R", [232.48, 56.89, 234.64, 59.6]),
    ("L", [247.33, 56.92, 249.12, 59.64]),
    ("R", [268.68, 57.92, 270.83, 60.62]),
    ("L", [288.07, 57.94, 289.82, 60.67]),
    ("TRS", [276.36, 61.51, 282.2, 63.85]),
    ("SIGNAL", [320.55, 51.14, 334.11, 54.01]),
    ("GND", [323.23, 55.24, 331.31, 58.06]),
    ("SIGNAL", [535.49, 51.14, 549.14, 54.01]),
    ("GND", [538.23, 55.25, 546.25, 58.06]),
    ("PHONO", [356.47, 41.76, 369.82, 44.56]),
    ("LINE", [374.19, 41.89, 382.04, 44.62]),
    ("L", [354.34, 47.67, 356.16, 50.37]),
    ("L", [384.72, 47.68, 386.54, 50.37]),
    ("R", [354.11, 74.23, 356.28, 76.94]),
    ("R", [384.49, 74.22, 386.67, 76.92]),
    ("CD", [410.41, 41.82, 415.61, 44.64]),
    ("L", [421.15, 47.68, 422.93, 50.38]),
    ("R", [421.15, 74.22, 423.27, 76.93]),
    ("CD", [453.47, 41.82, 458.62, 44.64]),
    ("L", [464.08, 47.67, 465.92, 50.38]),
    ("R", [463.92, 74.22, 466.05, 76.93]),
    ("PHONO", [485.47, 41.76, 498.81, 44.56]),
    ("LINE", [503.17, 41.9, 511.12, 44.63]),
    ("L", [483.11, 47.68, 484.88, 50.37]),
    ("L", [513.71, 47.72, 515.55, 50.37]),
    ("R", [482.88, 74.22, 485.06, 76.93]),
    ("R", [513.48, 74.22, 515.67, 76.92]),
    ("MIC 1", [572.57, 41.82, 581.52, 44.63]),
    ("MIC 2", [606.13, 41.82, 615.88, 44.64]),
    ("TRS", [607.98, 56.98, 613.84, 59.25]),
    ("USB", [652.02, 41.82, 659.68, 44.64]),
    ("USB", [686.55, 41.82, 694.22, 44.64]),
    ("B", [653.78, 47.67, 657.89, 52.59]),
    ("A", [688.05, 47.67, 692.68, 52.6]),
    ("AC IN", [767.63, 55.7, 777.39, 58.38]),
    ("1", [150.45, 68.85, 151.15, 70.7]),
    ("GND", [151.35, 68.77, 155.69, 70.63]),
    ("3", [151.17, 75.0, 152.42, 76.86]),
    ("COLD", [153.36, 74.95, 160.1, 76.86]),
    ("2", [162.43, 75.03, 163.61, 76.86]),
    ("HOT", [164.35, 74.93, 169.07, 76.85]),
):
    RW(t, b)
line(
    [[870 - 610.8, 98.45 - 48.33], [870 - 610.8, 98.45 - 53.63]],
    0.4,
    "#b0b0b0",
    src="REAR",
    face="rear",
    note="between MIC 2 and TRS",
)
for b, w_ in (
    ([133.23, 43.53, 136.66, 48.49], "padlock with a letter in it: draw a plain padlock"),
    ([663.05, 34.14, 669.3, 38.54], "laptop, dark on the white head"),
    ([735.81, 44.51, 740.73, 50.08], "power sign: ring open at the top with a bar"),
    ([313.79, 67.62, 320.45, 75.17], "earth sign: line from the post, down, three short strokes that lean"),
    ([528.71, 67.61, 535.4, 75.16], "earth sign: line from the post, down, three short strokes that lean"),
    (
        [152.8, 69.5, 164.3, 74.5],
        "socket seen from the front: circle with three small rings, thin lines to 1 GND, 2 HOT and 3 COLD",
    ),
    ([751.91, 59.05, 755.53, 61.79], "white arrow head that points down to the right, at the upper screw"),
    ([752.18, 74.42, 755.79, 77.15], "white arrow head that points up to the right, at the lower screw"),
):
    P.print("printed_icon", rz(b), "REAR", face="rear", icon=w_, color=INK if "dark" in w_ else WHT)

# ==== 12. PROOF AND WORDS =================================================================================================
P.gaps = [
    "No straight picture of the bottom was found; the parts drawing shows five thin oblong feet.",
    "No straight left or right end picture was found; two photos of a used unit show both ends at an angle.",
]
P.brief = dict(
    summary="Large four-channel club controller: three brushed black aluminium plates in a black case, two 202 mm silver jog wheels with finger hollows and a round display, sixteen lit pads, silver fader caps and silver colour knobs.",
    start_from="Shares its case size with the DDJ-SZ and DDJ-RZ. Jog, knobs and faders are of the CDJ-2000NXS2 and DJM-900NXS2 family.",
    new_shapes=[
        "Jog rim with 24 hollows that end in a crescent-shaped roof.",
        "Two-part silver fader cap with a white insert that runs over the top and down both ends.",
        "Key wells with sloping bright-edged frames.",
        "Saddle-shaped silver tempo cap in a sunk well.",
    ],
)
P.play = [
    "PLAY/PAUSE, CUE, SYNC: transport.",
    "Jog: scratch on the plate, nudge on the rim; JOG FEELING sets how heavy it turns, STOP TIME how fast the record stops.",
    "NEEDLE SEARCH: touch to jump in the track.",
    "HOT CUE, ROLL, SLICER, SAMPLER choose what the eight pads do.",
    "FLIP REC / START / SLOT: record and play a row of cue jumps.",
    "AUTO LOOP, 1/2X, 2X, IN, OUT: loops. PARAMETER: options of the pad mode.",
    "KEY UP / DOWN: transpose; KEY LOCK keeps the key when the tempo changes.",
    "DECK 1/3 and 2/4: which deck this side controls.",
    "FX 1 to 3 with ON, BEATS with TAP: effects of the software.",
    "Mixer per channel: input switch, FX 1/2, TRIM, HI, MID, LOW, COLOR, CUE, fader, crossfader assign.",
    "SOUND COLOR FX: ECHO, JET, PITCH, FILTER on the COLOR knobs. OSCILLATOR: NOISE, DROP, LASER, SIREN.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
