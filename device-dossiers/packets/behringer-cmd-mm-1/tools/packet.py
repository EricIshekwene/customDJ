"""Behringer CMD MM-1 packet. Run from the packet folder:  /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/behringer-cmd-mm-1/. x right from the left side, y from the rear edge toward the player, z above the desk.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "behringer-cmd-mm-1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
G = "manual/301381.pdf"
P.source("GUIDE", G, page=11, title="Quick start guide p.11 (pdf page): specifications")
P.source("GUIDE8", G, page=8, title="Quick start guide, pdf page 8: MM-1 top and rear drawings", tag="drw", tol=0.6)
P.source("GUIDE9", G, page=9, title="Quick start guide, pdf page 9: power and USB connections")
P.source(
    "GUIDE10",
    G,
    page=10,
    title="Quick start guide, pdf page 10: underside of a CMD module and the mounting plate",
    tag="drw",
    tol=0.5,
)
P.source(
    "BROCH",
    "manual/download_252523.pdf",
    page=1,
    title="CMD MM-1 product brochure: 60 mm channel faders, 45 mm crossfader, 4-port hub",
)
P.source("TOP", "CMD-MM-1_Top_XL.png", title="Maker picture, straight from above, 904 x 2000 px", tag="photo", tol=0.15)
P.source(
    "UNDER",
    "CMD-MM-1_Rear_XL.png",
    title="Maker picture, the whole underside straight on (the file is called Rear), 893 x 2000 px",
    tag="photo",
    tol=0.5,
)
P.source(
    "REAR",
    "CMD-MM-1_Other_XL.png",
    title="Maker picture, rear wall straight on (the file is called Other), 2000 x 969 px",
    tag="photo",
    tol=0.1,
)
P.source(
    "LEFT",
    "CMD-MM-1_Left_XL.png",
    title="Maker picture, three-quarter view from the front left, 1665 x 2000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "RIGHT",
    "CMD-MM-1_Right_XL.png",
    title="Maker picture, three-quarter view from the front right, 1665 x 2000 px",
    tag="photo",
    tol=0.3,
)
P.source(
    "REAL",
    "bonedo_Behringer_CMD_MM-1_1_Teaser.jpg",
    title="bonedo review photo of a real MM-1, unlit, 3891 x 2289 px",
    tag="photo",
    tol=0.6,
)
P.source(
    "REALREAR",
    "djworx_behringer-cmd_44.jpg",
    title="DJWORX review photo: real MM-1 from behind with cables",
    tag="photo",
    tol=0.6,
)
P.source(
    "REALKNOB", "djworx_behringer-cmd_39.jpg", title="DJWORX review photo: real MM-1, upper half close up", tag="photo", tol=0.6
)
P.source(
    "REALUNDER",
    "djworx_behringer-cmd_1.jpg",
    title="DJWORX review photo: undersides of joined modules, mounting plates and the MM-1 rating label",
    tag="photo",
    tol=1,
)
P.source("REALTOP", "djworx_behringer-cmd_mm-1.jpg", title="DJWORX review photo: the whole MM-1, lit", tag="photo", tol=1)
P.source("REAL46", "djworx_behringer-cmd_46.jpg", title="DJWORX review photo: MM-1 close-up", tag="photo", tol=1)
P.source("REAL48", "djworx_behringer-cmd_48.jpg", title="DJWORX review photo: MM-1 close-up", tag="photo", tol=1)


def top(v, how="read on the straight top picture", tol=0.15):
    return photo(v, "TOP", how, tol)


def rear(v, how="read on the straight rear picture, 12.79 px per mm", tol=0.1):
    return photo(v, "REAR", how, tol)


def under(v, how="mean of the maker underside picture and the guide drawing", tol=0.5):
    return photo(v, "UNDER", how, tol)


# ---- body ----------------------------------------------------------------------------------------------------------------
Wf, Df, Hf, F0, LID = 152.4, 304.8, 42.0, 4.05, 3.1
W = top(Wf, "published 6.0 in; the box in the picture is exactly 1 : 2")
D = top(Df, "twice the width in the picture; the published 308 mm includes the cable clamp at the rear", 0.3)
H = rear(Hf, "top face")
FOOT = rear(F0, "foot height")
CLAMP = 4.1
P.identity = dict(
    brand="Behringer",
    model="CMD MM-1",
    maker="Behringer (Music Group, now Music Tribe)",
    category="modular controller",
    decks=0,
    mixer_channels=4,
    year_released=None,
    status="discontinued",
    naming='Show as "in the style of a 4-channel modular DJ mixer controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top(4.8, "corner of the lid", 0.3),
    published=dict(
        width_mm=pub(152, "GUIDE", "6.0 in"),
        depth_mm=pub(308, "GUIDE", "12.1 in, with the cable clamp"),
        height_mm=pub(57, "GUIDE", "2.2 in"),
        weight_kg=pub(0.9, "GUIDE", "2.1 lbs"),
    ),
    measured=dict(
        overall_height_mm=rear(58.05, "desk to the top of the fader caps"),
        overall_depth_mm=Df + CLAMP,
        body_bottom_above_desk_mm=FOOT,
        wall_draft_deg=rear(1.95, "1.17 mm on 34.4 mm, both ends", 0.15),
    ),
    feet=dict(
        count=4,
        w_mm=37.7,
        d_mm=38.3,
        centres_mm=[[22.4, 26.1], [130.1, 26.1], [22.4, 282.0], [130.1, 282.0]],
        note="large flat pads with a round screw well near the outer corner",
    ),
    engine=dict(
        body_color="#3a3b3c",
        face_color="#3a3b3c",
        top_color="#232324",
        legend_color="#e6e6e6",
        top_roughness=0.45,
        top_metalness=0.35,
    ),
)
P.materials = [
    dict(
        part="top cover",
        material="dark metal look, hairlines run front to back",
        finish="brushed, matt",
        color="#232324",
        src="REAL",
    ),
    dict(part="case", material="plastic (est)", finish="fine matt texture, dark grey", color="#3a3b3c", src="REAL"),
    dict(part="knobs", material="rubber-like plastic", finish="matt", color="#3b3e40", src="REAL"),
    dict(
        part="keys", material="milky translucent plastic with a printed black window", finish="satin", color="#b9bcc4", src="REAL"
    ),
]
P.specs = dict(
    power="external adapter 100-240 V, 50/60 Hz, max 12 W; the unit is marked 12 V DC 1000 mA",
    weight_kg=0.9,
    computer="USB 2.0 type B",
    hub="4 x USB 2.0 type A",
    channel_fader_travel_mm=60,
    crossfader_travel_mm=45,
)
P.io = [
    dict(panel="rear", what="DC IN, coaxial power socket", count=1),
    dict(panel="rear", what="USB 2.0 type B to the computer", count=1),
    dict(panel="rear", what="USB 2.0 type A hub sockets", count=4),
    dict(panel="rear", what="Kensington security slot", count=1),
]
P.check("width: rear picture at the scale of the 25.4 mm control pitch", 152.4, 152, "GUIDE", 0.5)
P.check("depth: body in the top picture plus cable clamp", Df + CLAMP, 308, "GUIDE", 0.5)
P.check("height: desk to the top of the fader caps", 58.05, 57, "GUIDE", 2)
P.check("channel fader travel: first to last mark of the scale in the top picture", 60.09, 60, "BROCH", 0.5)
P.check("crossfader travel: first to last mark of the scale in the top picture", 45.04, 45, "BROCH", 0.5)


# ---- shape helpers -------------------------------------------------------------------------------------------------------
def soft(pts, r, n=5):
    """rounds the corners of a closed outline; r = one radius or one for each corner"""
    out, N = [], len(pts)
    for i, p in enumerate(pts):
        q = r[i] if isinstance(r, (list, tuple)) else r
        a, b = pts[i - 1], pts[(i + 1) % N]
        if not q:
            out.append([round(p[0], 3), round(p[1], 3)])
            continue
        la, lb = math.dist(p, a), math.dist(p, b)
        q1, q2 = min(q, la * 0.48), min(q, lb * 0.48)
        A = [p[k] + (a[k] - p[k]) * q1 / la for k in (0, 1)]
        B = [p[k] + (b[k] - p[k]) * q2 / lb for k in (0, 1)]
        for j in range(n + 1):
            t = j / n
            w = 1 / math.sqrt(2)  # a circle arc for right angles
            c = ((1 - t) ** 2, 2 * t * (1 - t) * w, t * t)
            s = sum(c)
            out.append([round((c[0] * A[k] + c[1] * p[k] + c[2] * B[k]) / s, 3) for k in (0, 1)])
    return out


def bite(x0, x1, y0, y1, c, R, r, rc, side):
    """a rounded box with a round bite of radius R about c out of its right (side 1) or left (-1) end"""
    e = x1 if side > 0 else x0
    o = x0 if side > 0 else x1
    dy = math.sqrt(max(0, R * R - (e - c[0]) ** 2))
    up, lo = c[1] - dy, c[1] + dy
    t0 = math.atan2(up - c[1], e - c[0])
    t1 = math.atan2(lo - c[1], e - c[0])
    if side > 0:
        t0 = t0 if t0 > 0 else t0 + 2 * math.pi
        t1 = t1 if t1 > 0 else t1 + 2 * math.pi
    N = 16
    arc = [[c[0] + R * math.cos(t0 + (t1 - t0) * i / N), c[1] + R * math.sin(t0 + (t1 - t0) * i / N)] for i in range(N + 1)]
    pts = [[o, y0], [e, y0]] + arc + [[e, y1], [o, y1]]
    rad = [r, rc] + [rc] + [0] * (N - 1) + [rc] + [rc, r]
    return soft(pts, rad)


rel = lambda pts, x, y: [[round(a - x, 3), round(b - y, 3)] for a, b in pts]
bar = lambda x0, z0, x1, z1: [[x0, z0], [x1, z0], [x1, z1], [x0, z1]]

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
DR, CH = 1.17, 34.4  # draft of each wall and height of the lower case (4.05 to 38.45 above the desk)
RD = photo(2.0, "UNDER", "step at the lower edge of the rear wall, allowing for perspective", 0.4)
BAY0, BAY1 = photo(114.6, "LEFT+RIGHT", "rear step on both end walls laid flat; the guide drawing says 114.8", 0.5), photo(
    191.2, "LEFT+RIGHT", "front step on both end walls laid flat; the guide drawing says 190.7", 0.5
)
BAYH = photo(5.3, "LEFT+RIGHT", "edge of the bay at z 9.6 on both end walls laid flat, less a small round edge", 0.5)
lean = math.hypot(DR, CH)
CASE = [
    dict(inset=[[DR + 0.9, 0], [DR + 0.25, 0.3], [DR - 0.03, 1.0], [0, CH], [0.65, CH], [0.65, CH + 0.45]], w=Wf, d=Df, r=4.8),
    dict(
        box=[Wf + 4, float(BAY1) - float(BAY0), float(BAYH) + 2], at=[0, (float(BAY0) + float(BAY1)) / 2 - Df / 2, -2], cut=True
    ),
    dict(pts=[], d=6, at=[0, -Df / 2 + DR + float(RD) - 3, 0], axis=[0, -DR, CH], cut=True),
]
CASE[2]["pts"] = [[a - 76.2, b] for a, b in ((22.0, -2), (129.9, -2), (129.4, 35.9 - F0), (22.8, 35.9 - F0))]
P.part(
    "case_base",
    "Lower case: floor and four walls",
    "chassis",
    dict(w=W, d=D, h=rear(CH, "underside of the case at 4.05 to the groove at 38.45")),
    dims=dict(
        corner_r=photo(4.8, "TOP+UNDER", "corner seen from above and from below", 0.3),
        width_at_bottom=rear(150.05),
        draft_each_side=rear(DR),
        bottom_edge_r=rear(1.0, "lower corners", 0.3),
        groove_h=rear(0.45, "dark joint under the lid"),
        groove_depth=rear(0.65, "dark joint under the lid", 0.15),
        bay_y0=BAY0,
        bay_y1=BAY1,
        bay_depth=BAYH,
        rear_recess_x0=rear(22.8, "upper edge"),
        rear_recess_x1=rear(129.4, "upper edge"),
        rear_recess_x0_bottom=rear(22.0),
        rear_recess_x1_bottom=rear(129.9),
        rear_recess_top_z=rear(35.9),
        rear_recess_depth=RD,
        wall_thickness=est(2.5, "usual wall of a moulded case; no picture shows the inside", 1),
    ),
    profile=dict(
        what="tapered box with a bay across the underside and a sunk rear panel, heights from the underside of the case",
        c="photo",
        src="REAR+UNDER",
        tol=0.4,
        solids=CASE,
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour="#3a3b3c",
    finish="fine matt texture, dark grey",
    detail=[
        "All walls lean 1.95 degrees inward toward the bottom.",
        "A dark joint 0.45 mm high and 0.65 mm deep runs all round under the lid.",
        "The middle of the underside is a bay across the whole width; the mounting plate lies in it.",
        "The rear wall has a sunk panel for the sockets, open toward the bottom; its side walls lean, so they show as a band 0.6 mm wide below and 1.05 mm wide above.",
        "The real unit is hollow; the solid shape here only gives the outside.",
    ],
    refs=[
        ("REAR", "outline of the rear wall, draft, joint, sunk panel"),
        ("UNDER", "whole underside"),
        ("LEFT", "left wall with the bay"),
        ("RIGHT", "right wall and front"),
        ("REAL", "colour and texture on a real unit"),
        ("GUIDE10", "drawing of the underside"),
    ],
    build=[
        "Rounded box 152.4 x 304.8, corners 4.8; scale the lower edge so that each wall leans in 1.17 mm.",
        "Round the lower edge 1 mm.",
        "Cut the bay across the width.",
        "Cut the sunk rear panel, parallel to the wall.",
        "Cut the openings for the sockets and the security slot.",
        "Hollow it out to the wall thickness.",
    ],
    unknown=["wall thickness and everything inside", "whether the floor is a piece of its own"],
)
P.part(
    "top_cover",
    "Lid (top panel)",
    "plate",
    dict(w=W, d=D, h=rear(LID, "lid from 38.9 to 42.0")),
    dims=dict(
        corner_r=top(4.8, "outer corner", 0.3),
        rim_w=top(1.0, "from the outer edge to the fine dark line"),
        edge_r=rear(0.5, "upper edge", 0.15),
        draft_each_side=rear(0.2),
    ),
    look=dict(type="plate"),
    material="brushed metal look (metal or foil: est)",
    colour="#232324",
    finish="brushed, hairlines run front to back, matt; the 1 mm rim is smooth",
    detail=[
        "A fine dark line runs all round 1.0 mm inside the outer edge: the brushed face ends there.",
        "Upper edge rounded 0.5 mm.",
        "The slots go right through, with round ends (radius 1.16); their walls are black.",
    ],
    refs=[
        ("TOP", "outline, rim line and every opening"),
        ("REAR", "thickness and edge"),
        ("REAL", "finish on a real unit"),
        ("REALKNOB", "hairlines close up"),
    ],
    build=[
        "Plate 152.4 x 304.8 x 3.1 with 4.8 mm corners.",
        "Cut the slots, the meter window and the key openings.",
        "Round the upper edge 0.5 mm; engrave the rim line 1 mm inside.",
        "Brushed texture runs along y.",
    ],
    unknown=["whether the brushed face is aluminium or a printed foil"],
)
FX, FY = (22.4, 130.1), (26.1, 282.0)
P.part(
    "foot",
    "Foot pad with a screw well",
    "foot",
    dict(w=rear(37.7, "width at the top of the foot, two feet"), d=drw(38.29, "GUIDE10", "F2 to F5", 0.4), h=FOOT),
    dims=dict(
        corner_r=under(9.0, "maker underside picture", 0.8),
        taper_each_side=rear(0.4),
        sole_edge_r=rear(0.7, "lower corner of the outline", 0.2),
        well_dia=under(8.0, "maker underside picture", 0.4),
        well_from_outer_end=under(8.9, "well centre to the outer end of the pad", 0.5),
        well_from_near_edge=under(9.3, "well centre to the edge next to the rear or the front", 0.5),
        well_depth=est(4.0, "through the pad; the screw head sits deeper in the case", 1.5),
    ),
    profile=dict(
        what="rounded pad, heights from the desk; the well is cut near one corner",
        c="photo",
        src="REAR+UNDER",
        tol=0.4,
        solids=[
            dict(inset=[[1.1, 0], [0.6, 0.25], [0.4, 0.7], [0, F0]], w=37.7, d=38.3, r=9.0),
            dict(cyl=[8.0, 6], at=[-9.95, -9.85, -1], cut=True),
        ],
    ),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#2c2d2e",
    finish="matt",
    detail=["Four alike; each is turned or mirrored so that its screw well lies toward the outer corner of the unit."],
    refs=[
        ("UNDER", "all four from below"),
        ("REAR", "two feet from behind"),
        ("GUIDE10", "drawing"),
        ("REALUNDER", "real feet at the top of the photo"),
    ],
    build=[
        "Rounded square, corners 9 mm, sides lean 0.4 mm.",
        "Round the lower edge 0.7 mm.",
        "Cut the round well for the case screw.",
    ],
    unknown=["whether it is glued or held by the case screw"],
)
P.part(
    "case_screw",
    "Case screw in the foot well",
    "screw",
    dict(dia=under(5.7, "head in the maker underside picture", 0.3), h=est(2.2, "usual pan head", 0.6)),
    dims=dict(cross_w=under(3.0, "cross recess", 0.4)),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black",
    refs=[("UNDER", "four heads deep in the wells"), ("GUIDE10", "the same four in the drawing")],
    build=["Pan head with a cross recess at the bottom of the well."],
    unknown=["thread and length"],
)
PT = 1.2


def plate():
    w, d = 138.2, 75.45
    ring = soft([[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]], 5.0)
    slot = soft([[-39.9, -2.1], [39.9, -2.1], [39.9, 2.1], [-39.9, 2.1]], 2.0)
    rib = lambda y: [dict(inset=[[0, 0], [0.5, 0.9], [1.6, 1.5]], w=115.5, d=8.5, r=4.2, at=[0, y, PT])]
    return [dict(xy=ring, holes=[slot], h=PT)] + rib(-20.25) + rib(20.25)


P.part(
    "mounting_plate",
    "Mounting plate for joining modules",
    "panel",
    dict(
        w=drw(138.16, "GUIDE10", "F46"),
        d=drw(75.45, "GUIDE10", "F46"),
        h=est(PT, "steel sheet, seen at an angle in the DJWORX photo", 0.4),
    ),
    dims=dict(
        corner_r=under(5.0, "maker underside picture", 0.6),
        slot_w=drw(4.2, "GUIDE10", "F47", 0.3),
        slot_len=drw(79.9, "GUIDE10", "F47", 0.5),
        rib_len=under(115.5, "maker underside picture, scale corrected", 1),
        rib_w=under(8.4, "maker underside picture", 0.4),
        rib_pitch=under(40.0, "maker underside picture", 0.6),
        rib_h=est(1.5, "raised beads seen at an angle in the DJWORX photo", 0.6),
    ),
    profile=dict(
        what="sheet with one long slot and two pressed ribs, seen from its outer side",
        c="drw",
        src="GUIDE10",
        tol=0.5,
        solids=plate(),
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#1d1e1f",
    finish="black powder coat, slightly glossy",
    detail=[
        "It is held by two screws that stand in one long slot, so it can be pulled out sideways to hold the next module.",
        "Two pressed ribs with round ends run across the width.",
        "The slot is open: the case floor shows through it.",
    ],
    refs=[
        ("UNDER", "plate in its place on the MM-1"),
        ("REALUNDER", "two real plates close up"),
        ("GUIDE10", "drawing and how it is used"),
    ],
    build=["Sheet with 5 mm corners.", "Cut the slot, press the two ribs outward."],
    unknown=["sheet thickness"],
)
P.part(
    "plate_screw",
    "Screw of the mounting plate",
    "screw",
    dict(dia=drw(8.5, "GUIDE10", "F48 and F51", 0.3), h=est(2.6, "dome head seen at an angle in the DJWORX photo", 0.8)),
    dims=dict(cross_w=under(4.2, "cross recess", 0.5)),
    profile=dict(
        what="dome head with a cross recess",
        c="drw",
        src="GUIDE10",
        tol=0.4,
        solids=[
            dict(rz=[[4.25, 0], [4.25, 0.6], [3.9, 1.3], [3.1, 2.0], [1.8, 2.5], [0, 2.6]]),
            dict(box=[4.2, 1.0, 2], at=[0, 0, 1.3], cut=True),
            dict(box=[1.0, 4.2, 2], at=[0, 0, 1.3], cut=True),
        ],
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#141415",
    finish="black",
    refs=[("REALUNDER", "two heads close up"), ("UNDER", "both screws in place"), ("GUIDE10", "drawing")],
    build=["Dome head with a cross recess."],
    unknown=["thread and length"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=drw(102.68, "GUIDE10", "F1"), d=drw(64.17, "GUIDE10", "F1"), h=est(0.2, "printed film", 0.1)),
    dims=dict(corner_r=under(1.6, "maker underside picture", 0.3), sunk=est(0.3, "it lies in a shallow field of the case", 0.2)),
    look=dict(type="label"),
    material="printed film",
    colour="#141414",
    finish="satin black with white print",
    refs=[("UNDER", "whole label of the MM-1"), ("REALUNDER", "real label close up"), ("GUIDE10", "same outline on the LC-1")],
    detail=[
        'White print. From top to bottom: maker sign and name (leave blank), "DJ CONTROLLER CMD MM-1", "CONCEIVED AND DESIGNED BY BEHRINGER GERMANY", a framed class B note, approval marks, a framed serial number and date code field, a framed maker address, "MADE IN CHINA".'
    ],
    build=["Flat film; leave the maker sign, the name and the approval marks blank."],
)

# ---- control pieces ------------------------------------------------------------------------------------------------------
SK = [
    [5.605, 1.05],
    [5.565, 3.31],
    [5.535, 4.56],
    [5.51, 5.81],
    [5.475, 6.44],
    [5.435, 7.06],
    [5.38, 7.69],
    [5.315, 8.31],
    [5.235, 8.94],
    [5.145, 9.56],
    [5.045, 10.19],
    [4.93, 10.82],
    [4.6, 11.44],
    [4.4, 11.6],
    [4.05, 11.76],
    [3.6, 11.91],
    [3.05, 12.07],
    [2.4, 12.22],
    [1.4, 12.38],
    [0, 12.45],
]
EK = [
    [7.175, 0.5],
    [7.17, 2.05],
    [7.14, 3.6],
    [7.12, 5.2],
    [7.09, 7.5],
    [7.01, 9.1],
    [6.93, 9.9],
    [6.85, 10.66],
    [6.76, 11.44],
    [6.66, 12.2],
    [6.5, 13.0],
    [6.39, 13.32],
    [6.3, 13.48],
    [6.17, 13.63],
    [6.0, 13.79],
    [5.84, 13.95],
    [5.55, 14.1],
    [5.0, 14.26],
    [4.43, 14.42],
    [3.87, 14.57],
    [2.95, 14.73],
    [1.5, 14.86],
    [0, 14.9],
]


def knob(id, name, prof, dia, h, z0, collar, dot, refs, kind="knob", style="knob_dot", motion=None, detail=(), unknown=()):
    s = [dict(rz=prof)] + [dict(cyl=[a, b - c], at=[0, 0, c], colour="#101011") for a, c, b in collar]
    if dot:
        s.append(
            dict(
                cyl=[dot[0], 0.4],
                at=[0, round(-dot[1] + 0.34 * 0.27, 3), round(dot[2] - 0.33, 3)],
                axis=[0, -0.28, 1],
                colour="#f2f2f2",
            )
        )  # leans with the dome
    dims = dict(
        skirt_above_panel=rear(z0),
        collar_dia=rear(collar[0][0], "dark collar under the knob", 0.4),
        collar_h=rear(collar[0][2] - collar[0][1], "dark collar under the knob", 0.15),
        dome_h=rear(h - (10.82 if h < 14 else 13.0), "domed top above the edge"),
        edge_dia=rear(9.86 if h < 14 else 13.0, "where the side turns into the dome", 0.15),
    )
    if dot:
        dims.update(
            dot_dia=photo(dot[0], "REAL", f"white dot of the real unit; the maker render draws it smaller, {dot[3]} mm", 0.3),
            dot_radius=top(dot[1], "white dot from the axis", 0.2),
        )
    P.part(
        id,
        name,
        kind,
        dict(dia=dia, h=rear(h, "top of the dome above the lid")),
        dims=dims,
        look=dict(type="encoder" if kind == "encoder" else "knob", style=style, cap_color="#3b3e40", body_color="#36393b"),
        profile=dict(
            what="turned outline from the straight rear picture, heights from the lid; the first solid is the knob",
            c="photo",
            src="REAR",
            tol=0.12,
            solids=s,
        ),
        material="rubber-like plastic",
        colour="#393c3e",
        finish="matt, soft",
        detail=list(detail),
        motion=motion,
        mount="push fit on a shaft (est)",
        refs=refs,
        build=["Revolve the outline.", "Dark collar under it."] + (["White dot, flush in the dome."] if dot else []),
        unknown=["shaft bore"] + list(unknown),
    )


TURN = dict(kind="rotate", axis="z", range_deg=est(300, "usual range of a potentiometer; nothing is printed round the knobs", 20))
knob(
    "knob_small",
    "Small knob with a white dot",
    SK,
    rear(11.21, "skirt width of four knobs"),
    12.45,
    1.05,
    [(8.8, 0.4, 1.05), (6.0, 0, 0.4)],
    (1.65, 3.4, 11.97, 0.92),
    [
        ("REAR", "side outline"),
        ("TOP", "from above with the dot"),
        ("REAL46", "two real knobs close up"),
        ("REALKNOB", "real knobs from above"),
    ],
    motion=TURN,
    detail=["Smooth, no grip ribs.", "The dot is a white disc flush with the dome."],
)
knob(
    "knob_browse",
    "Browse encoder knob",
    SK,
    rear(11.21, "the same outline as the small knob"),
    12.45,
    1.05,
    [(8.8, 0.4, 1.05), (6.0, 0, 0.4)],
    None,
    [("TOP", "from above, no dot"), ("REAR", "side outline"), ("REALKNOB", "between LEFT and RIGHT on a real unit")],
    kind="encoder",
    style="encoder_plain",
    motion=dict(kind="rotate", axis="z", range_deg=None, push_mm=None),
    detail=["The same shape as the small knob, without a dot."],
    unknown=["whether it can be pushed: no source says so", "detents per turn"],
)
knob(
    "knob_eq",
    "EQ / FX knob with a white dot",
    EK,
    rear(14.35, "width at the skirt, columns 2, 3 and 4"),
    14.9,
    0.5,
    [(9.7, 0, 0.5)],
    (2.1, 4.7, 14.35, 1.25),
    [("REAR", "side outline"), ("TOP", "from above with the dot"), ("REAL", "sixteen real knobs"), ("REALKNOB", "close up")],
    motion=TURN,
    detail=["Smooth, no grip ribs.", "The dot is a white disc flush with the dome."],
)

KEYH = photo(3.05, "REAR+LEFT+RIGHT", "3.0 seen from behind, 3.1 through both solved cameras", 0.1)
MILK, WIN, AMBER, BLUE = "#b9bcc4", "#1b1b1c", "#ff7a2e", "#2a35ff"
LIGHT = dict(colour=AMBER, second_colour=BLUE, where="the whole milky body and the lettering; it can also light blue", off=MILK)


def key(id, name, body, win, size, dims, refs, build=(), detail=()):
    P.part(
        id,
        name,
        "button",
        dict(size, h=KEYH),
        dims=dict(dict(top_edge_r=photo(0.7, "LEFT+RIGHT", "round upper edge at an angle", 0.25)), **dims),
        look=dict(type="button", style="framed", light=AMBER, cap_color=WIN),
        profile=dict(
            what="milky body with a round upper edge and a printed black window, heights from the lid; it goes on down into its opening",
            c="photo",
            src="TOP+REAR",
            tol=0.2,
            solids=[
                dict(xy=body, h=float(KEYH) + 1.5, at=[0, 0, -1.5], round=0.7, colour=MILK),
                dict(xy=win, h=0.06, at=[0, 0, float(KEYH) - 0.02], colour=WIN),
            ],
        ),
        material="milky translucent silicone or plastic (est) with a printed window",
        colour=MILK,
        finish="satin body, flat black print",
        light=LIGHT,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual travel of such a key; nothing published", 0.4)),
        refs=refs,
        detail=[
            "Unlit: light grey body, black window with grey lettering.",
            "Lit: orange-red or blue; the maker pictures show the orange state.",
        ]
        + list(detail),
        build=["Pull the outline up and round the upper edge.", "Print the black window, leave the lettering clear."]
        + list(build),
        unknown=["gap between the key and its opening", "what is below the lid"],
    )


sq = lambda w, d, r: soft([[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]], r)
GAP = lambda v: est(v, "key size plus 0.2 mm each side: the gap is too narrow to see in the pictures", 0.4)
key(
    "key_small",
    "Square key",
    sq(11, 11, 2.0),
    sq(7.7, 7.66, 0.7),
    dict(w=top(11.0), d=top(11.0), corner_r=top(2.0, "corner", 0.3)),
    dict(
        window_w=top(7.7),
        window_d=top(7.66),
        window_corner_r=top(0.7, "corner", 0.2),
        opening_w=GAP(11.4),
        opening_d=GAP(11.4),
        opening_corner_r=GAP(2.2),
    ),
    [
        ("TOP", "nine keys from above"),
        ("LEFT", "shape at an angle"),
        ("REAL", "nine real keys, unlit"),
        ("REALTOP", "both light colours"),
    ],
    detail=["Eight carry a 1 or a 2; the ninth, between the lowest EQ knobs, has an empty window."],
)
key(
    "key_cue",
    "CUE key",
    sq(24.47, 9.53, 2.0),
    sq(20.98, 5.95, 0.7),
    dict(w=top(24.47), d=top(9.53), corner_r=top(2.0, "corner", 0.3)),
    dict(
        window_w=top(20.98),
        window_d=top(5.95),
        window_corner_r=top(0.7, "corner", 0.2),
        opening_w=GAP(24.87),
        opening_d=GAP(9.93),
        opening_corner_r=GAP(2.2),
    ),
    [("TOP", "four keys from above"), ("RIGHT", "shape at an angle"), ("REAL", "four real keys, unlit"), ("REALTOP", "lit")],
)
BX, BY = 76.2, 28.6


def side_key(side):
    x0, x1 = (55.63, 71.45) if side > 0 else (80.92, 96.73)
    cx = (x0 + x1) / 2
    a = bite(x0, x1, 18.72, 38.88, (BX, BY + 0.1), 7.85, 2.0, 1.4, side)
    wx = (57.6, 68.45) if side > 0 else (83.92, 94.75)
    b = bite(*wx, 20.75, 36.75, (BX, BY + 0.1), 10.0, 0.8, 0.8, side)
    return rel(a, cx, 28.8), rel(b, cx, 28.8), cx


for side, id, nm in ((1, "key_left", "LEFT"), (-1, "key_right", "RIGHT")):
    a, b, cx = side_key(side)
    key(
        id,
        f"{nm} key, hollowed round the browse knob",
        a,
        b,
        dict(w=top(15.82), d=top(20.17), corner_r=top(2.0, "outer corners", 0.3)),
        dict(
            hollow_r=top(7.85, "round hollow, centred on the browse knob", 0.2),
            horn_r=top(1.4, "round tips of the hollow", 0.3),
            window_w=top(10.85, "widest place", 0.2),
            window_d=top(16.0, "window", 0.2),
            window_hollow_r=top(10.0, "window side of the frame", 0.3),
        ),
        [
            ("TOP", "from above"),
            ("REAR", "height and width from behind"),
            ("REALKNOB", "real key, lit"),
            ("REAL", "real key, unlit"),
        ],
        detail=[
            "The side next to the knob is a round hollow, concentric with the knob.",
            f'"{nm}" stands in the lower part of the window.',
            "The opening in the lid follows the outline of the key.",
        ],
    )

CW = [
    [9.38, 0.5],
    [9.35, 3.3],
    [9.25, 5.2],
    [9.15, 7.7],
    [9.0, 10.0],
    [8.9, 12.5],
    [8.75, 15.0],
    [8.66, 15.8],
    [8.5, 16.0],
    [8.2, 16.05],
]
CN = [
    [4.5, 0.5],
    [4.6, 1.4],
    [3.0, 12.2],
    [2.96, 12.5],
    [2.86, 13.5],
    [2.81, 14.1],
    [2.76, 14.73],
    [2.68, 15.04],
    [2.6, 15.2],
    [2.4, 15.51],
    [2.25, 15.67],
    [2.03, 15.82],
    [1.65, 15.98],
    [1.3, 16.05],
]
both_ = lambda L, e=0: [[-a - e, b + (e if b > 15.9 else 0)] for a, b in L] + [
    [a + e, b + (e if b > 15.9 else 0)] for a, b in reversed(L)
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=rear(18.76, "widest place, just above the lid"),
            d=photo(9.36, "TOP+REAR", "widest place", 0.2),
            h=rear(16.05, "cap top at 58.05"),
            color="#2d2e2f",
            finish="satin",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        top_w=rear(17.05, "flat top seen from the front"),
        top_d=rear(3.3, "flat top seen from the end"),
        shoulder_d=rear(6.01, "below the round shoulder, 12.2 above the lid"),
        shoulder_r=rear(1.2, "round edge of the top", 0.3),
        line_w=rear(1.2, "white line, 1.1 to 1.33", 0.15),
        line_d=top(17.2, "white line along the top"),
        base_above_panel=photo(0.5, "LEFT", "lower edge against the lid through the solved camera", 0.2),
        line_ends_above_base=photo(1.2, "LEFT", "white line on the end faces", 0.3),
        base_step_h=photo(0.9, "LEFT", "fine step just above the lower edge of the broad faces", 0.3),
    ),
    profile=dict(
        what="body shared by the front outline and the end outline, heights from the lid; the white line is an inlay along the middle",
        c="photo",
        src="REAR",
        tol=0.15,
        solids=[
            dict(pts=both_(CW), d=9.4, within=dict(pts=both_(CN), d=19, turn=90)),
            dict(pts=both_([[9.37, 1.7]] + CW[1:], 0.05), d=1.2, colour="#f4f4f4"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#2d2e2f",
    finish="satin, white inlay",
    detail=[
        "Wedge: both broad faces lean in, the ends hardly.",
        "A white line 1.2 mm wide runs along the middle of the top and down both ends; it stops 1.2 mm above the lower edge.",
        "The crossfader has the same cap, turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=pub(60, "BROCH", "channel faders; the crossfader travels 45 mm")),
    refs=[
        ("REAR", "front outline and end outline"),
        ("LEFT", "at an angle, close up"),
        ("REAL", "five real caps"),
        ("REAL48", "real caps close up"),
    ],
    build=["Intersect the two outlines.", "Inlay the white line."],
    unknown=["size of the lever slot below"],
)
P.part(
    "meter_window",
    "Level meter window",
    "lens",
    dict(w=top(11.72), d=top(59.93), h=est(0.05, "the window lies level with the lid in the real photos", 0.3)),
    dims=dict(
        corner_r=top(0.8, "corner", 0.3),
        opening_w=top(11.72),
        opening_d=top(59.93),
        leds_below_window_top=photo(
            0.45, "LEFT+RIGHT", "the lit bars lie 0.35 and 0.45 mm below the lid through the two solved cameras", 0.15
        ),
        led_w=top(2.7, "lit bar without its glow", 0.3),
        led_d=top(1.0, "lit bar without its glow", 0.2),
        led_pitch=top(3.185),
        column_gap=top(5.1),
    ),
    look=dict(type="led_meter", style="smoked window"),
    light=dict(colour="3 red at the rear end, 12 amber", count=30),
    material="smoked plastic",
    colour="#0b0b0c",
    finish="gloss",
    refs=[
        ("TOP", "window and 30 bars"),
        ("LEFT", "window at an angle"),
        ("REAL", "real window, unlit: two rows of small bars show through"),
        ("REALKNOB", "real window close up"),
    ],
    detail=["Two columns of 15 bars: left and right.", "Unlit it looks almost black and the bars show as dark dashes."],
    build=["Thin window in its opening.", "30 bars behind it."],
    unknown=["depth of the bars"],
)
# ---- rear pieces ---------------------------------------------------------------------------------------------------------
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(
        w=rear(13.5, "opening in the panel"),
        hgt=rear(5.95, "opening in the panel"),
        recess=est(0.2, "shell level with the panel", 0.4),
    ),
    dims=dict(
        shell_w=rear(13.1, "metal shell"),
        shell_h=rear(5.6, "metal shell"),
        tongue_w=rear(10.6, "black tongue", 0.2),
        tongue_h=rear(1.7, "black tongue", 0.2),
        tongue_z_above_middle=rear(1.0, "middle of the tongue", 0.2),
    ),
    profile=dict(
        what="open shell with the tongue in its upper half",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(box=[13.5, 5.95, 0.1], r=0.3, colour="#0a0a0b"),
            dict(box=[13.1, 5.6, 0.3], r=0.3, colour="#9a9a9a", metal=True),
            dict(box=[12.3, 4.8, 1], at=[0, 0, -0.2], colour="#1a1a1b", cut=True),
            dict(box=[10.6, 1.7, 0.25], at=[0, -1.0, 0], colour="#19191a"),
        ],
    ),
    look=dict(type="socket", style="usb_a"),
    material="steel shell, black tongue",
    colour="#8f8f8f",
    finish="plated",
    standard="usb-a-receptacle",
    refs=[("REAR", "four sockets straight on"), ("REALREAR", "real sockets"), ("GUIDE8", "rear drawing")],
    build=["Use the shared USB-A socket; tongue in the upper half."],
    unknown=["depth"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=rear(12.4, "opening"), hgt=rear(11.1, "opening"), recess=est(0.2, "shell level with the panel", 0.4)),
    dims=dict(
        shell_w=rear(11.4),
        shell_h=rear(10.4),
        tongue_w=est(5.6, "usual size of this socket", 0.4),
        tongue_h=est(3.2, "usual size of this socket", 0.4),
    ),
    profile=dict(
        what="shell with two sloped upper corners and a square tongue",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(box=[12.4, 11.1, 0.1], r=0.3, colour="#0a0a0b"),
            dict(box=[11.4, 10.4, 0.3], r=0.4, colour="#9a9a9a", metal=True),
            dict(
                xy=[[-4.3, 4.0], [4.3, 4.0], [4.3, -2.0], [2.6, -3.9], [-2.6, -3.9], [-4.3, -2.0]],
                h=1,
                at=[0, 0, -0.2],
                cut=True,
                colour="#111112",
            ),
            dict(box=[5.6, 3.2, 0.25], colour="#19191a"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, black tongue",
    colour="#8f8f8f",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("REAR", "straight on"), ("REALREAR", "real unit, with a cable in it"), ("GUIDE8", "rear drawing")],
    build=["Use the shared USB-B socket."],
    unknown=["depth"],
)
P.part(
    "dc_jack",
    "DC power socket",
    "socket",
    dict(w=rear(9.5, "opening"), hgt=rear(11.5, "opening"), recess=est(0.2, "face level with the panel", 0.4)),
    dims=dict(
        face_w=rear(9.0),
        face_h=rear(10.9),
        hole_dia=rear(6.3),
        pin_dia=rear(1.2, "centre pin", 0.2),
        hole_above_middle=rear(0.95),
    ),
    profile=dict(
        what="black block with a round hole and a pin",
        c="photo",
        src="REAR",
        tol=0.2,
        solids=[
            dict(box=[9.5, 11.5, 0.1], r=0.2, colour="#070708"),
            dict(box=[9.0, 10.9, 0.3], r=0.2, colour="#2b2b2c"),
            dict(cyl=[6.3, 1], at=[0, -0.95, -0.05], cut=True),
            dict(cyl=[6.3, 0.03], at=[0, -0.95, 0], colour="#050505"),
            dict(cyl=[1.2, 0.25], at=[0, -0.95, 0], colour="#b0b0b0", metal=True),
        ],
    ),
    look=dict(type="socket", style="dc_jack"),
    material="black plastic, metal pin",
    colour="#2b2b2c",
    finish="satin",
    standard="dc-barrel-jack",
    refs=[("REAR", "straight on"), ("REALREAR", "real unit, with the plug in it"), ("GUIDE8", "rear drawing")],
    build=["Block in its opening, round hole above the middle, pin."],
    unknown=["bore of the plug"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=rear(7.1), hgt=rear(3.1), recess=est(3, "usual depth of the standard slot", 1.5)),
    dims=dict(corner_r=rear(1.1, "corners", 0.2)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        what="rounded slot", c="photo", src="REAR", tol=0.15, solids=[dict(box=[7.1, 3.1, 0.08], r=1.1, colour="#040404")]
    ),
    material="opening in the case",
    colour="#050505",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR", "slot under the lock sign"), ("REALREAR", "real slot")],
    build=["Rounded slot cut through the rear wall."],
)
CL = photo(4.1, "TOP+UNDER", "plate front beyond the lid edge: 4.05 from above, 4.1 from below", 0.3)
base = 2.35  # the clamp stands on the sunk panel, 2.35 mm in at its height
ST = CLAMP + base  # from the panel to the outer face
P.part(
    "cable_clamp",
    "Cable clamp",
    "lever",
    dict(w=rear(15.1), hgt=rear(6.9, "plate"), protrude=photo(ST, "TOP+UNDER", "from the sunk panel to the outer face", 0.5)),
    dims=dict(
        beyond_lid_edge=CL,
        plate_t=top(1.2, "plate thickness from above", 0.15),
        hook_w=top(0.95, "hook at each end", 0.15),
        hook_reach=top(3.1, "from the outer face back to the end of the hook", 0.2),
        block_w=top(6.9, "block in the middle"),
        stem_w=rear(2.4),
        stem_z0=rear(21.6),
        stem_z1=rear(27.1),
        screw_recess_dia=rear(6.0),
    ),
    profile=dict(
        what="plate with two hooks on a block, a narrow stem hangs down; outward is up here",
        c="photo",
        src="REAR+TOP+UNDER",
        tol=0.3,
        solids=[
            dict(box=[6.9, 6.9, ST - 0.6]),
            dict(box=[2.4, 9.0, ST - 0.5], r=0.3, at=[-0.05, 4.45, 0]),
            dict(box=[15.1, 6.9, 1.2], r=0.2, at=[0, 0, ST - 1.2]),
            dict(box=[0.95, 6.9, 3.1], at=[-7.07, 0, ST - 3.1]),
            dict(box=[0.95, 6.9, 3.1], at=[7.07, 0, ST - 3.1]),
            dict(cyl=[6.0, 3], at=[-0.15, 0.15, ST - 1.4], cut=True),
        ],
    ),
    look=dict(type="lever", style="cable clamp"),
    material="black plastic",
    colour="#2b2c2d",
    finish="matt",
    refs=[
        ("REAR", "from behind"),
        ("TOP", "from above, with both hooks"),
        ("UNDER", "from below"),
        ("REALREAR", "on a real unit"),
        ("GUIDE8", "top and rear drawing"),
    ],
    build=["Block, plate, two hooks and the stem.", "Sink the screw."],
    detail=["It holds the power cable: the cable runs behind the hooks."],
    unknown=["whether it turns"],
)
P.part(
    "clamp_screw",
    "Screw of the cable clamp",
    "screw",
    dict(dia=rear(5.7), h=est(1.6, "round head sunk in the clamp", 0.5)),
    dims=dict(cross_w=rear(3.1, "cross recess", 0.2)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1c",
    finish="black, glossy",
    refs=[("REAR", "round head with a cross recess"), ("REALREAR", "on a real unit")],
    build=["Round head with a cross recess."],
    unknown=["thread and length"],
)

# ---- places --------------------------------------------------------------------------------------------------------------
P.place("case_base", "body", W / 2, D / 2, FOOT)
P.place("top_cover", "cover", W / 2, D / 2, H - LID, parent="body")
for i, x in enumerate(FX):
    for j, y in enumerate(FY):
        n = ("rear", "front")[j] + ("_left", "_right")[i]
        P.place(
            "foot",
            "foot_" + n,
            rear(x, "middle of the foot"),
            under(y, "middle of the foot"),
            0,
            parent="body",
            rot={(0, 0): 0, (1, 0): 90, (1, 1): 180, (0, 1): 270}[i, j],
        )
        P.place(
            "case_screw",
            "case_screw_" + n,
            under((12.45, 140.05)[i]),
            under((16.1, 292.0)[j]),
            est(4.6, "deep in the well", 2),
            parent="body",
            face="bottom",
        )
PLZ = F0 + float(BAYH)
P.place(
    "mounting_plate",
    "mounting_plate",
    drw(76.1, "GUIDE10", "F46", 0.5),
    photo(152.35, "UNDER+GUIDE10", "mean of the picture and the drawing", 0.4),
    est(PLZ, "on the floor of the bay", 1),
    parent="body",
    face="bottom",
)
for i, x in enumerate((38.0, 114.2)):
    P.place(
        "plate_screw",
        f"plate_screw_{i + 1}",
        drw(x, "GUIDE10", "F48, F51", 0.4),
        photo(152.5, "UNDER+GUIDE10", "mean of the picture and the drawing", 0.4),
        est(PLZ - PT, "on the plate", 1),
        parent="mounting_plate",
        face="bottom",
    )
P.place(
    "rating_label",
    "rating_label",
    drw(76.0, "GUIDE10", "F1", 0.5),
    photo(228.6, "UNDER+GUIDE10", "mean of the picture and the drawing", 0.5),
    FOOT,
    parent="body",
    face="bottom",
)
COL = (30.48, 60.96, 91.44, 121.92)
PIT = "on the 25.4 mm grid of the maker, checked in the top and the rear picture"
KN = 28.6
for id, x, nm, lb in (
    ("out_1", 15.24, "Output level 1", "OUT 1"),
    ("out_2", 40.64, "Output level 2", "OUT 2"),
    ("cue_vol", 111.76, "Cue volume", "CUE VOL"),
    ("cue_mix", 137.16, "Cue mix", "CUE MIX"),
):
    P.put("knob_small", f"master.{id}", (rear(x, PIT), top(KN, "mean of five knobs", 0.2)), "master", nm, label=lb)
P.put("knob_browse", "browse.knob", (rear(76.2, PIT), top(KN, "mean of five knobs", 0.2)), "browse", "Browse", label="BROWSE")
P.put("key_left", "browse.left", (top(side_key(1)[2]), top(28.8)), "browse", "Left", cap_text="LEFT")
P.put("key_right", "browse.right", (top(side_key(-1)[2]), top(28.8)), "browse", "Right", cap_text="RIGHT")
EQY = (56.6, 82.0, 107.4, 132.8)
for c, x in enumerate(COL, 1):
    for r, y in enumerate(EQY, 1):
        P.put(
            "knob_eq",
            f"ch{c}.eq_{r}",
            (rear(x, PIT), top(y, "pitch 25.4 mm", 0.2)),
            f"channel_{c}",
            f"EQ / FX knob {r}, channel {c}",
        )
    P.put("key_small", f"ch{c}.key_1", (top(x - 6.69), top(163.43)), f"channel_{c}", f"Key 1, channel {c}", cap_text="1")
    P.put("key_small", f"ch{c}.key_2", (top(x + 6.68), top(163.43)), f"channel_{c}", f"Key 2, channel {c}", cap_text="2")
    P.put("key_cue", f"ch{c}.cue", (top(x), top(183.77)), f"channel_{c}", f"Cue, channel {c}", cap_text="CUE")
    P.put(
        "fader_cap",
        f"ch{c}.fader",
        (rear(x, PIT), top((211.3, 237.2, 237.1, 211.0)[c - 1], "where it stands in the maker picture", 0.3)),
        f"channel_{c}",
        f"Volume fader, channel {c}",
        slot=dict(x=x, y0=197.5, y1=265.36, w=2.32),
        motion_mm=60,
    )
P.put("key_small", "center.key", (top(76.16), top(141.8)), "center", "Key without lettering, between the lowest EQ knobs")
P.put(
    "meter_window",
    "center.meter",
    (top(76.18), top(92.3)),
    "center",
    "Level meter",
    leds=dict(
        count=15,
        pitch=3.185,
        y0=70.0,
        columns=[73.65, 78.75],
        w=2.7,
        d=1.0,
        colors=["#fb2a20"] * 3 + ["#f7c62c"] * 12,
        shape="rect",
    ),
)
P.put(
    "fader_cap",
    "crossfader",
    (rear(76.22, "middle of the cap"), top(291.16, "middle of the slot", 0.2)),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=291.16, x0=49.73, x1=102.61, w=2.31),
    motion_mm=45,
)
wall = lambda z: round(DR * (38.45 - z) / CH, 2)
pan = lambda z: round(wall(z) + float(RD), 2)
for i, x in ((1, 109.35), (2, 92.85), (3, 59.65), (4, 43.1)):
    P.put(
        "usb_a",
        f"rear.usb_{i}",
        (rear(x), rear(17.05)),
        "rear",
        f"USB hub socket {i}",
        face="rear",
        label=f"USB {i}",
        face_y=pan(17.05),
    )
P.put("usb_b", "rear.comp", (rear(76.2), rear(18.6)), "rear", "USB to the computer", face="rear", label="COMP", face_y=pan(18.6))
P.put("dc_jack", "rear.dc_in", (rear(123.25), rear(18.75)), "rear", "Power", face="rear", label="DC IN", face_y=pan(18.75))
P.put("kensington", "rear.lock", (rear(13.85), rear(19.15)), "rear", "Security slot", face="rear", face_y=wall(19.15))
P.place("cable_clamp", "rear.clamp", rear(109.35), round(pan(30.55), 2), rear(30.55), face="rear", parent="body")
P.place("clamp_screw", "rear.clamp_screw", rear(109.2), round(-float(CL) + 1.4, 2), rear(30.7), face="rear", parent="rear.clamp")

# ---- printing ------------------------------------------------------------------------------------------------------------
WH = "#e6e6e6"


def say(t, x0, y0, x1, y1, src="TOP", **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(y1 - y0, 2), color=k.pop("color", WH), **k)


P.brand([8.5, 5.5, 44.3, 12.85], "TOP", "maker name in front of OUT 1 and OUT 2")
say("CMD", 76.45, 7.17, 92.7, 11.0, note="wide heavy letters")
say("MM-1", 95.6, 7.08, 114.8, 11.0, note="outline letters: only the contour is white, about 0.35 mm wide")
say("MIDI CONTROLLER", 118.8, 8.42, 143.8, 11.0)
for t, a, b in (
    ("OUT 1", 10.7, 19.7),
    ("OUT 2", 35.8, 45.5),
    ("BROWSE", 69.4, 83.05),
    ("CUE VOL", 104.95, 118.6),
    ("CUE MIX", 130.3, 144.05),
):
    say(t, a, 40.42, b, 43.42)
LET = "#a8a8a8"
say("LEFT", 59.3, 33.3, 65.9, 35.7, on="browse.left", color=LET)
say("RIGHT", 85.6, 33.1, 93.9, 35.5, on="browse.right", color=LET)
for c, x in enumerate(COL, 1):
    say("1", x - 7.6, 161.9, x - 5.7, 165.05, on=f"ch{c}.key_1", color=LET)
    say("2", x + 5.35, 161.9, x + 7.95, 165.05, on=f"ch{c}.key_2", color=LET)
    say("CUE", x - 3.2, 182.3, x + 3.1, 185.3, on=f"ch{c}.cue", color=LET)
    ys = [201.46 + 4.292 * i for i in range(15)]
    for major in (1, 0):
        L = [(y, 10.55 if major else 8.65) for i, y in enumerate(ys) if (i % 7 == 0) == bool(major)]
        P.print(
            "printed_lines",
            [round(x - L[0][1], 2), round(L[0][0], 2), round(x + L[0][1], 2), round(L[-1][0], 2)],
            "TOP",
            points=[[round(x + s * 2.85, 2), round(y, 2), round(x + s * e, 2), round(y, 2)] for y, e in L for s in (-1, 1)],
            line_mm=0.75 if major else 0.34,
            color=WH,
            note="long marks, round ends" if major else "short marks",
        )
xs = [53.68 + 4.504 * i for i in range(11)]
for major in (1, 0):
    L = [x for i, x in enumerate(xs) if (i % 5 == 0) == bool(major)]
    a, b = (280.75, 301.83) if major else (282.67, 299.92)
    P.print(
        "printed_lines",
        [round(L[0], 2), a, round(L[-1], 2), b],
        "TOP",
        points=[q for x in L for q in ([round(x, 2), a, round(x, 2), 288.42], [round(x, 2), 294.17, round(x, 2), b])],
        line_mm=0.75 if major else 0.33,
        color=WH,
        note="crossfader marks",
    )
for t, a, b, c, d in (
    ("DC IN", 118.4, 26.6, 127.0, 29.5),
    ("USB 1", 104.4, 8.4, 113.4, 11.4),
    ("USB 2", 87.5, 8.4, 97.0, 11.4),
    ("COMP", 70.8, 8.4, 80.5, 11.4),
    ("USB 3", 54.3, 8.4, 63.7, 11.4),
    ("USB 4", 37.6, 8.4, 47.0, 11.4),
):
    say(t, a, b, c, d, "REAR", face="rear")
say(
    "12V⎓1000mA",
    117.5,
    6.1,
    127.9,
    7.4,
    "GUIDE8",
    face="rear",
    note="wording and place from the guide drawing and the DJWORX photo; the maker picture has a placeholder here",
)
P.print(
    "printed_icon",
    [119.0, 8.6, 127.2, 11.1],
    "GUIDE8",
    face="rear",
    icon="polarity sign: minus, ring with a dot, plus in the middle",
    color=WH,
)
P.print(
    "printed_icon",
    [70.6, 26.2, 80.7, 30.7],
    "REAR",
    face="rear",
    icon="USB trident lying on its side, the arrow points to the left as seen from above (to the right as seen from behind)",
    color=WH,
)
P.print("printed_icon", [12.3, 22.9, 15.9, 27.9], "REAR", face="rear", icon="padlock (draw a plain one)", color=WH)

# ---- proof and words -----------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat-top.json"):
    P.flat_file(
        "TOP",
        "work/flat-top.json",
        note="The other 17 are knobs and fader caps, where the search catches the shadow at the foot; seen by eye on the overlay their outlines sit on the edges.",
    )
for k in ("left", "right", "rear", "under", "real"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(
            {"left": "LEFT", "right": "RIGHT", "rear": "REAR", "under": "UNDER", "real": "REAL"}[k], f"work/cam-{k}.json"
        )
P.gaps = [
    "LEFT, RIGHT and the browse knob overlap only as square boxes: the keys are hollowed round the knob and leave about 2 mm free.",
    "Front: no straight front picture was found; the front wall is seen in the LEFT, RIGHT and bonedo pictures and carries no print.",
    "Inside: no picture, no exploded view, no service manual found (looked for pictures on behringer.com, Thomann, bonedo, DJWORX, Digital DJ Tips, audiofanzine, Long & McQuade, gear4music, Marktplaats, Yahoo Auctions). Wall thickness, circuit boards and mounts are unknown.",
    "Thomann, Equipboard, zZounds, B&H, Music Store, Adorama, Sweetwater, Musician's Friend and eBay turn the tool away: their pictures were not opened.",
    "No used MM-1 listing with its own photos was found.",
    "The listed size 157 x 305 x 60 mm has no source; the maker's guide says 308 x 152 x 57 mm.",
    "The unit is 1.05 mm higher here (58.05 mm to the top of the fader caps) than the published 57 mm (2.2 in, rounded); the height is measured on the maker's straight rear picture.",
    "Estimates: thickness of the mounting plate and height of its ribs, depth of the case screws and sockets, level of the meter window, key travel, knob range, gap round the keys.",
    "The maker's rear picture has a placeholder power print (5V / xxx mA); the guide drawing and the photo of a real unit show 12V 1000mA, used here.",
    "No source says whether the browse knob can be pushed.",
    "Year of release: not found on the maker's pages; DJWORX showed the series at NAMM 2012.",
]
P.brief = dict(
    summary="Slim black four-channel mixer module, one hand wide and two hands deep: brushed dark lid, 16 rubber-like EQ knobs with white dots, milky lit keys, four 60 mm faders, a 45 mm crossfader and a powered USB hub at the rear.",
    start_from="The sister modules behringer-cmd-pl-1 and behringer-cmd-dc-1 share the lower case, lid outline, feet, mounting plate and small knobs.",
    new_shapes=[
        "LEFT and RIGHT keys, hollowed round the browse knob",
        "fader cap: wedge with a white line over the top and down both ends",
        "mounting plate with a long slot and two pressed ribs",
        "cable clamp with two hooks",
    ],
)
P.play = [
    "EQ / FX knobs: four for each channel.",
    "Keys 1, 2 and CUE: one set for each channel, lit orange-red or blue.",
    "LEFT, RIGHT and BROWSE: move through the track library.",
    "Channel faders: 60 mm; crossfader: 45 mm.",
    "Level meter: two columns of 15.",
    "It feeds up to four other modules through its USB hub.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
