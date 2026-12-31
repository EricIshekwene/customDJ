"""Varia Instruments RDM20, Revision B. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/varia-instruments-rdm20/ (or RAW=...). MEASURE_KIT names the kit folder.

Frame: x from the left end as the player sees it, y from the rear edge of the end plates toward the player, z above the desk.
Places on the two printed faces are written as (x, s): s = way along the face from the line where both faces meet (up the upper
face, down the lower face). They come from nine maker photos of Revision B solved together."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "varia-instruments-rdm20"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
r2 = lambda v: round(float(v), 2)

# ================================================================================================================ 1. SOURCES
S = P.source
HR = "varia-instruments_RDM20_B_HiRes_"
S("FRONT", HR + "Front.jpg", title="Maker photo of Revision B, front from slightly above, 5000 px", tag="photo", tol=0.2)
S("REAR", HR + "Rear.jpg", title="Maker photo of Revision B, rear, straight on, 5000 px", tag="photo", tol=0.2)
S("SIDE", HR + "Side.jpg", title="Maker photo of Revision B, left end, 2500 px", tag="photo", tol=0.3)
S("ISOF", HR + "IsometricFront.jpg", title="Maker photo of Revision B, front left corner, 5000 px", tag="photo", tol=0.2)
S("ISOR", HR + "IsometricRear.jpg", title="Maker photo of Revision B, rear corner, 5000 px", tag="photo", tol=0.2)
S(
    "S1",
    "45rpm_RDM20_Rev.B_Web_2.jpg",
    title="Maker scene photo 1 of Revision B, front left, lights on, 2500 px",
    tag="photo",
    tol=0.4,
)
S(
    "S2",
    "varia-instruments_RDM20_B_scene_2_full.jpg",
    title="Maker scene photo 2 of Revision B, close view from the front right",
    tag="photo",
    tol=0.4,
)
S("S3", "varia-instruments_RDM20_B_scene_3_full.jpg", title="Maker scene photo 3 of Revision B, rear", tag="photo", tol=0.4)
S(
    "S4",
    "varia-instruments_RDM20_B_scene_4_full.jpg",
    title="Maker scene photo 4 of Revision B, rear corner from close",
    tag="photo",
    tol=0.4,
)
S(
    "BON1",
    "bonedo_01_Varia_Instruments_RDM20_Revision_B-55691.jpg",
    title="Bonedo test of Revision B, whole unit from the front left, 2560 px",
)
S("BON3", "bonedo_03_Varia_Instruments_RDM20_Revision_B-55673-1024x602.jpg", title="Bonedo test of Revision B, rear")
S(
    "BON4",
    "bonedo_04_Varia_Instruments_RDM20_Revision_B-55694-1024x602.jpg",
    title="Bonedo test of Revision B, rear sockets from close",
)
S(
    "IN5",
    "bonedo_05_Varia_Instruments_RDM20_Revision_B-55682-1024x602.jpg",
    title="Bonedo test of Revision B, circuit board from close (inside)",
)
S(
    "IN8",
    "bonedo_08_Varia_Instruments_RDM20_Revision_B-55679-1024x602.jpg",
    title="Bonedo test of Revision B, open unit with its end plate (inside)",
)
S("IN9", "bonedo_09_Varia_Instruments_RDM20_Revision_B-55670-1024x602.jpg", title="Bonedo test of Revision B, units being built")
S("KN30", "bonedo_30_Varia-Instruments_RDM40-1024x614.jpg", title="Bonedo test of the sister RDM40, knobs in profile")
S("KN33", "bonedo_33_Varia-Instruments_RDM40-1024x614.jpg", title="Bonedo test of the sister RDM40, knobs in profile from close")
S("V1F", "45rpm_RDM20_HiRes_Front-2.jpg", title="First version (2016 to 2022), maker photo of the front, 5342 px")
S("V1R", "45rpm_RDM20_HiRes_Rear-2.jpg", title="First version (2016 to 2022), maker photo of the rear, 2000 px")
S("V1VU", "amazona_varia-instruments-rdm20_2-1200x701.jpg", title="First version, VU meter from close")
S("V1T", "amazona_varia-instruments-rdm20_8-580x386.jpg", title="First version, PFL switch from close")
S(
    "V1K",
    "amazona_varia-instruments-rdm20_6-1200x801.jpg",
    title="First version, BOOTH and HOUSE knobs and the input switch from close",
)
S("SHEET", "manual/RDM20_ProductSheet_Rev_B.pdf", page=1, title="Maker's product sheet, Revision B (27 March 2023)")
S("SPEC", "manual/RDM20_Specification_Rev_B.pdf", page=1, title="Maker's specification, Revision B (27 March 2023)")
S(
    "NEUT",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    page=20,
    title="Neutrik guide p.20: XLR male chassis socket, B series: collar 21.7, screws 19.8 x 19.8",
    kind="part sheet",
)

# ========================================================================================== 2. THE CASE AND ITS TWO PRINTED FACES
W = pub(
    300,
    "SPEC",
    how="scale of all pictures: the raster of the knobs (30, 60, 150, 240, 270) and the 19.8 mm of the XLR screws both prove it within 0.3 percent",
    tol=0.7,
)
FOOT = photo(3.3, "SIDE", "gap between the underside of the case and the table, 28 to 33 px", 0.6)
F0 = float(FOOT)
D = photo(237.9, "SIDE+ISOF+ISOR+REAR+FRONT", "end plates, rear edge to front edge, nine photos solved together", 0.8)
AU, AL, YK, ZK = (
    20.53,
    10.33,
    99.63,
    75.67 + F0,
)  # lean of the upper face from upright, slope of the lower face, line where both meet
su, cu, sl, cl = math.sin(math.radians(AU)), math.cos(math.radians(AU)), math.sin(math.radians(AL)), math.cos(math.radians(AL))
END = [
    (0, 0),
    (-0.09, 141.72),
    (70.57, 157.04),
    (100.59, 78.34),
    (237.89, 51.74),
    (237.98, 0),
]  # outline of an end plate: y, z above its own lower edge
LU, LL = 86.0, 139.0  # length of the upper face up to its upper end, of the lower face down to the front corner
up = lambda s, h=0.0: (YK - s * su + h * cu, ZK + s * cu + h * su)  # a point of the upper face in the end view: y, z
lo = lambda s, h=0.0: (YK + s * cl + h * sl, ZK - s * sl + h * cl)
yl = lambda s: r2(lo(s)[0])
ROOF0 = (1.2, 140.4 + F0)
P.slope(
    [(0, r2(ROOF0[1] - 0.25)), tuple(map(r2, up(LU))), (YK, r2(ZK)), (237.9, r2(lo((237.9 - YK) / cl)[1]))],
    "SIDE",
    note="end view of the faces, [y, z]: roof, upper printed face, lower printed face; y from the rear edge of the end plates, z above the desk; lean = degrees down toward the player",
    tol=0.6,
)
HREAR = photo(r2(ROOF0[1] - 0.25), "SIDE+REAR", "rear upper edge of the textured shell above the desk", 0.8)
HTOP = photo(
    r2(157.04 + F0), "SIDE+ISOF+ISOR+REAR", "highest point: upper corner of the end plates above the desk, feet included", 1.0
)
P.identity = dict(
    brand="Varia Instruments",
    model="RDM20 (Revision B)",
    maker="Varia Instruments, Switzerland",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=2016,
    revision="B, sheets dated 27 March 2023; the unit in the maker's photos is number 0300",
    status="current",
    price="CHF 2190 (news of March 2023)",
    colours=["black case, light grey face"],
)
P.body(
    W,
    D,
    HREAR,
    FOOT,
    corner_r=photo(2.0, "SIDE", "rounded corners of the end plates", 0.5),
    published=dict(width_mm=W, depth_mm=pub(235, "SPEC"), height_mm=pub(152, "SPEC"), weight_kg=pub(3.5, "SPEC")),
    measured=dict(
        highest_point_above_desk_mm=HTOP,
        end_plate_height_mm=photo(157.04, "SIDE+ISOF+ISOR+REAR", "lower edge to upper corner", 0.8),
        front_corner_above_desk_mm=photo(r2(51.74 + F0), "SIDE+ISOF", "upper front corner of the end plates", 0.6),
        upper_face_lean_from_upright_deg=photo(AU, "FRONT+ISOF+S1+S2", "printed scale marks of five knobs", 0.3),
        lower_face_slope_deg=photo(AL, "FRONT+ISOF+S2", "printed scale marks of ten knobs", 0.3),
    ),
    feet=dict(
        count=4,
        dia_mm=est(8, "only dark gaps are seen: 8 mm wide in the side picture", 2),
        centres_mm=[[38, 37], [262, 37], [38, 214], [262, 214]],
    ),
    engine=dict(
        body_color="#141415",
        face_color="#d6d6d4",
        top_color="#d6d6d4",
        legend_color="#2a2a2c",
        top_roughness=0.45,
        top_metalness=0.0,
    ),
)
P.plane(
    "upper",
    (0, r2(up(LU)[0]), r2(up(LU)[1])),
    90 - AU,
    (300, LU),
    "FRONT",
    "the steep upper printed face with the two meters",
    tol=0.3,
)
P.materials = [
    dict(
        part="end plates and bottom",
        material="sheet steel, 1.5 mm (est)",
        finish="powder coat, smooth, satin",
        color="#161618",
        src="SIDE",
    ),
    dict(
        part="rear and roof, front wall",
        material="sheet steel (est)",
        finish="powder coat with a coarse leather-like grain, half gloss",
        color="#121213",
        src="ISOR",
    ),
    dict(
        part="printed faces",
        material="aluminium",
        finish="light grey paint, satin, black screen print",
        color="#d6d6d4",
        src="FRONT",
    ),
    dict(
        part="bright strips",
        material="aluminium",
        finish="bare metal with fine lines along the width",
        color="#c9cacc",
        src="FRONT",
    ),
    dict(
        part="socket plate",
        material="aluminium or stainless steel (est)",
        finish="brushed along the width",
        color="#b9b3a9",
        src="REAR",
    ),
]
P.specs = dict(
    power="mains inlet with switch and fuse, 115/230 V to choose with a switch inside the fuse drawer, 100 V on demand; 30 W at most; fuse T315 mA L for 100/115 V, T160 mA L for 230 V",
    weight_kg=3.5,
    isolators="channel: 3 bands, 125 Hz and 4 kHz, 12 dB per octave; master: 3 bands, 280 Hz and 4.2 kHz, 24 dB per octave; minus infinity to +9 dB",
    controls="15 rotary knobs, 3 toggle switches, 2 VU meters",
)
P.io = [
    dict(panel="rear", what="mains inlet C14 with switch and fuse drawer", count=1),
    dict(panel="rear", what="RCA, gold: REC OUT, LN 4, LN 3, PH 2, LN 2, LN 1, PH 1", count=14),
    dict(panel="rear", what="XLR male: HOUSE left and right", count=2),
    dict(panel="rear", what="6.35 mm jack: BOOTH left and right", count=2),
    dict(panel="rear", what="ground socket", count=2),
    dict(panel="front", what="6.35 mm stereo jack: headphones", count=1),
]
P.check("width between the outer faces, scaled on the 19.8 mm of the XLR screws", 299.9, 300, "SPEC", 0.7)
P.check("XLR screws in height, 19.8 on the maker's sheet", 19.9, 19.8, "NEUT", 1.0)
P.check("depth over the end plates", D, 235, "SPEC", 1.5)


# ================================================================================================================ 3. PIECES
def arcs(pts, radii, n=5):
    """outline with rounded corners"""
    out, k = [], len(pts)
    for i, (p, r) in enumerate(zip(pts, radii)):
        a, b = pts[i - 1], pts[(i + 1) % k]
        if not r:
            out.append([r2(p[0]), r2(p[1])])
            continue
        ua, ub = [(q[0] - p[0], q[1] - p[1]) for q in (a, b)]
        la, lb = math.hypot(*ua), math.hypot(*ub)
        ua, ub = (ua[0] / la, ua[1] / la), (ub[0] / lb, ub[1] / lb)
        half = math.acos(max(-1, min(1, ua[0] * ub[0] + ua[1] * ub[1]))) / 2
        t = r / math.tan(half)
        p0, p1 = (p[0] + ua[0] * t, p[1] + ua[1] * t), (p[0] + ub[0] * t, p[1] + ub[1] * t)
        m = (ua[0] + ub[0], ua[1] + ub[1])
        ml = math.hypot(*m)
        c = (p[0] + m[0] / ml * r / math.sin(half), p[1] + m[1] / ml * r / math.sin(half))
        a0, a1 = math.atan2(p0[1] - c[1], p0[0] - c[0]), math.atan2(p1[1] - c[1], p1[0] - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [[r2(c[0] + r * math.cos(a0 + d * j / n)), r2(c[1] + r * math.sin(a0 + d * j / n))] for j in range(n + 1)]
    return out


T_ = 1.5
MID = 119.0  # middle of the depth: solids count y from here
end_pts = arcs([(y - MID, z) for y, z in END], [2.5, 2.0, 2.0, 1.5, 2.0, 2.5])
P.part(
    "tray",
    "End plates and bottom, one bent sheet",
    "chassis",
    dict(w=W, d=D, h=photo(157.04, "SIDE+ISOF+ISOR", "end plates, without the feet", 0.8)),
    dims=dict(
        sheet=photo(T_, "ISOF+ISOR", "thickness of the end plates at their upper edges", 0.2),
        corner_r=photo(2.0, "SIDE", "upper corners of the end plates", 0.5),
        bend_r=photo(2.8, "FRONT+REAR", "outer radius of the bend between the ends and the bottom", 0.5),
        outline_yz=[[r2(y), r2(z)] for y, z in END],
        above_faces=photo(2.0, "SIDE+ISOF", "the edges of the end plates stand 1.3 to 2.8 mm above the printed faces", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=end_pts, d=T_, turn=90, at=[-150 + T_ / 2, 0, 0]),
            dict(pts=end_pts, d=T_, turn=90, at=[150 - T_ / 2, 0, 0]),
            dict(box=[300 - 2 * T_, 236.4, T_], at=[0, 0, 0]),
        ],
        base="lower face of the bottom; y counted from 119.0 behind the player's edge",
        c="photo",
        src="SIDE+ISOF+ISOR",
        tol=0.6,
    ),
    look=dict(type="chassis"),
    material="sheet steel (est), bent to a U",
    colour="#161618",
    finish="smooth satin black powder coat",
    detail=[
        "Six-cornered end plates: straight rear edge, roof edge rising 12 degrees toward the player, steep edge down along the upper face, long edge down along the lower face, straight front edge.",
        "The end plates stand out a little beyond the printed faces, the roof and the rear wall on all sides, like a frame.",
        "Three sunk Torx screws hold each end.",
    ],
    refs=[
        ("SIDE", "outline of the left end"),
        ("ISOF", "left end from the front corner"),
        ("ISOR", "right end from the rear corner"),
        ("IN9", "bare end plates in the workshop"),
    ],
    build=["Cut the outline, round the corners, bend it to the bottom with an outer radius of 2.8 mm."],
    unknown=[
        "underside: no picture shows it",
        "whether bottom and ends are really one sheet (their outer lower corners are rounded and run through)",
    ],
)
RW = 2.0  # rear face of the textured shell, y
rear_wall = [(RW, 52.5), (RW, 140.4), (up(LU + 0.4)[0] + 0.3, up(LU + 0.4)[1] - F0), (up(82.6)[0] + 0.4, up(82.6)[1] - F0)]
shell = lambda t: [[r2(y - MID), r2(z)] for y, z in t]
in_wall = [
    (up(82.6)[0] - 1.1, up(82.6)[1] - F0 - 0.4),
    (up(84.6)[0] - 1.1, up(84.6)[1] - F0 - 0.3),
    (RW + 1.5, 139.2),
    (RW + 1.5, 52.5),
]
P.part(
    "shell",
    "Rear wall and roof, one bent sheet with a coarse grain",
    "chassis",
    dict(
        w=photo(296.6, "REAR+ISOR", "between the end plates", 0.4),
        d=photo(68.4, "SIDE+ISOR", "rear wall to the lip above the upper face", 0.8),
        h=photo(104.0, "REAR+ISOR", "lower edge of the rear wall to the lip", 1.0),
    ),
    dims=dict(
        sheet=est(1.5, "same as the end plates", 0.5),
        lower_edge_z=photo(
            52.5, "REAR", "lower edge of the rear wall above the underside of the case; the wall folds inward there", 1.0
        ),
        lip_mm=photo(3.4, "FRONT", "black grained lip above the bright strip", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=shell(rear_wall + in_wall), d=296.6, turn=90),
            dict(box=[296.6, 14.5, 1.5], at=[0, r2(RW + 7.25 - MID), 51.0]),
        ],
        base="underside of the case",
        c="photo",
        src="REAR+ISOR+SIDE",
        tol=0.8,
    ),
    look=dict(type="chassis"),
    material="sheet steel (est)",
    colour="#121213",
    finish="powder coat with a coarse leather-like grain, half gloss: grains about 0.6 to 1.2 mm wide",
    detail=[
        "The roof slopes up 12.6 degrees toward the player and ends in a grained lip that folds over the upper edge of the printed face.",
        "At its lower end the rear wall folds inward over the recess with the sockets.",
    ],
    refs=[
        ("REAR", "rear wall"),
        ("ISOR", "roof and rear wall with the grain"),
        ("FRONT", "lip above the bright strip"),
        ("S4", "rear corner from close"),
    ],
    build=["Bend the outline, give it a leather-like bump of about 0.15 mm depth, no colour change."],
    unknown=["how the sheet ends inside"],
)
FW = 237.0  # outer face of the front wall
P.part(
    "front_wall",
    "Front wall with a coarse grain",
    "panel",
    dict(
        w=photo(296.6, "FRONT+ISOF", "between the end plates", 0.4),
        d=est(1.5, "same sheet as the rest", 0.5),
        h=photo(48.3, "FRONT+ISOF", "from the lower ledge to the folded upper edge", 0.8),
    ),
    dims=dict(opening_dia=photo(9.5, "FRONT", "hole for the headphone jack, hidden by its washer", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[296.6, 1.5, 48.3], at=[0, 0, 0]), dict(box=[296.6, 4.5, 1.5], at=[0, -2.2, 47.4])],
        base="lower edge of the wall",
        c="photo",
        src="FRONT+ISOF",
        tol=0.8,
    ),
    look=dict(type="plate"),
    material="sheet steel (est)",
    colour="#121213",
    finish="same coarse grain as the rear shell, half gloss",
    detail=[
        "Folds back over the front edge of the lower face as a grained lip, about 4 mm deep.",
        "Holds only the headphone jack.",
    ],
    refs=[("FRONT", "whole wall"), ("ISOF", "wall and its lip from the corner"), ("S1", "in warm light")],
    build=["Plate between the end plates, set back 0.9 mm behind their front edges."],
    unknown=["how it is fixed"],
)
P.part(
    "upper_face",
    "Upper printed face",
    "plate",
    dict(
        w=photo(296.4, "FRONT", "between the end plates", 0.4),
        d=photo(74.5, "FRONT+ISOF", "painted field with the lower bright strip, along the face", 0.4),
        h=est(2.0, "usual sheet", 0.7),
    ),
    dims=dict(
        painted_from_s=photo(5.0, "FRONT", "lower edge of the paint above the line where the faces meet", 0.3),
        painted_to_s=photo(74.4, "FRONT", "upper edge of the paint", 0.3),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#d6d6d4",
    finish="light grey satin paint with black print",
    refs=[("FRONT", "straight on"), ("ISOF", "from the left"), ("BON1", "other unit")],
    build=["Flat plate leaning back 20.5 degrees from upright; the paint ends at the bright strips."],
    unknown=["whether both faces are one bent sheet"],
)
P.part(
    "lower_face",
    "Lower printed face (cover plate of the sloping part)",
    "plate",
    dict(
        w=photo(296.4, "FRONT", "between the end plates", 0.4),
        d=photo(
            r2(133.6 * cl),
            "FRONT+ISOF",
            "in plan, from the line where the faces meet to the front lip; 133.6 along the face",
            0.5,
        ),
        h=est(2.0, "usual sheet", 0.7),
    ),
    dims=dict(
        length_along_face=photo(133.6, "FRONT+ISOF", "measured down the slope", 0.5),
        painted_from_s=photo(3.6, "FRONT", "upper edge of the paint", 0.3),
        painted_to_s=photo(125.2, "FRONT", "lower edge of the paint", 0.4),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#d6d6d4",
    finish="light grey satin paint with black print",
    refs=[("FRONT", "from the front"), ("ISOF", "from the left"), ("S2", "from above")],
    build=["Flat plate, slope 10.3 degrees; the paint ends at the bright strips."],
)
STRIP = dict(
    material="aluminium",
    colour="#c9cacc",
    finish="bare metal with fine lines along the width, like a brushed or finely turned profile; white where it mirrors the light, darker toward the right in the front photo",
)
for sid, name, wide, s0, s1, why in (
    ("strip_top", "Bright strip at the upper end of the upper face", 7.9, 74.5, 82.4, "s 74.5 to 82.4"),
    ("strip_mid", "Bright strip where both faces meet", 8.6, -3.6, 5.0, "5.0 up the upper face and 3.6 down the lower face"),
    ("strip_front", "Bright strip at the front end of the lower face", 8.4, 125.2, 133.6, "s 125.2 to 133.6"),
):
    sol = [dict(box=[296.4, wide, 0.3], at=[0, 0, 0])] if sid != "strip_mid" else [dict(box=[296.4, 5.0, 0.3], at=[0, -2.5, 0])]
    P.part(
        sid,
        name,
        "strip",
        dict(
            w=photo(296.4, "FRONT", "between the end plates", 0.4),
            d=photo(wide, "FRONT+ISOF", why, 0.4),
            h=est(0.3, "level with the paint or a hair above", 0.3),
        ),
        dims=dict(line_pitch=photo(0.35, "FRONT", "fine lines along the strip", 0.15)),
        look=dict(type="plate"),
        profile=(
            dict(
                kind="solids",
                solids=[dict(box=[296.4, wide, 0.3])],
                base="face of the printed plate",
                c="photo",
                src="FRONT",
                tol=0.4,
            )
            if sid != "strip_mid"
            else dict(
                kind="solids",
                solids=[
                    dict(
                        pts=[
                            [r2(-5 * su), r2(5 * cu)],
                            [r2(-5 * su + 0.3 * cu), r2(5 * cu + 0.3 * su)],
                            [0.35, 0.35],
                            [r2(3.6 * cl + 0.3 * sl), r2(-3.6 * sl + 0.3 * cl)],
                            [r2(3.6 * cl), r2(-3.6 * sl)],
                            [0, 0],
                        ],
                        d=296.4,
                        turn=90,
                    )
                ],
                base="line where both faces meet",
                c="photo",
                src="FRONT",
                tol=0.4,
            )
        ),
        refs=[("FRONT", "straight on"), ("ISOF", "from the left"), ("S1", "in warm light")],
        build=["Bare band beside the paint; a dark hairline separates both."],
        unknown=["whether it is the bare plate itself or a separate profile"],
        **STRIP,
    )
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=est(8, "dark width under the case in the side picture", 2), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0e",
    finish="matt",
    refs=[("SIDE", "dark gaps under the case"), ("FRONT", "gap under the case")],
    build=["Low round foot."],
    unknown=["shape and exact place: no picture shows the underside"],
)


# ---- knobs ------------------------------------------------------------------------------------------------------------------------
def flutes(r, n, deep, per=6):
    """outline of the fluted body: n shallow round grooves"""
    out = []
    for i in range(n * per):
        a = 2 * math.pi * i / (n * per)
        q = r - deep * (0.5 - 0.5 * math.cos(n * a)) ** 0.6
        out.append([round(q * math.sin(a), 3), round(-q * math.cos(a), 3)])
    return out


KNOB = dict(
    big=dict(
        word="Large knob",
        dia=36.7,
        h=16.6,
        gap=1.3,
        skirt=[[0, 1.3], [18.0, 1.3], [18.35, 1.6], [18.35, 3.15], [11.97, 5.0]],
        body=11.95,
        z0=5.0,
        z1=16.3,
        inlay=9.7,
        inz=15.9,
        n=48,
        deep=0.35,
        tri=[13.0, 17.2, 2.0],
        collar=None,
    ),
    small=dict(
        word="Small knob",
        dia=23.7,
        h=16.0,
        gap=1.7,
        skirt=[[0, 1.7], [11.5, 1.7], [11.85, 2.0], [11.85, 3.05], [7.8, 5.5]],
        body=7.7,
        z0=5.5,
        z1=16.0,
        inlay=5.8,
        inz=15.6,
        n=36,
        deep=0.3,
        tri=[8.4, 11.4, 1.5],
        collar=[6.95, 14.6],
    ),
)
for key, k in KNOB.items():
    rz = (
        k["skirt"]
        + [[k["body"], k["z0"]]]
        + (
            [
                [k["body"] - 0.25, k["collar"][1]],
                [k["collar"][0], k["collar"][1] + 0.15],
                [k["collar"][0], k["z1"] - 0.2],
                [k["collar"][0] - 0.2, k["z1"]],
            ]
            if k["collar"]
            else [[k["body"] - 0.1, k["z1"] - 0.3], [k["body"] - 0.4, k["z1"]]]
        )
        + [[k["inlay"], k["z1"]], [k["inlay"], k["inz"]], [0, k["inz"]]]
    )
    top = k["collar"][1] if k["collar"] else k["z1"]
    sol = [
        dict(rz=k["skirt"] + [[0, k["z0"]]], colour="#d2d3d5", metal=True),
        dict(xy=flutes(k["body"], k["n"], k["deep"]), h=r2(top - k["z0"]), at=[0, 0, k["z0"]]),
        *(
            [
                dict(
                    rz=[
                        [0, top],
                        [k["collar"][0], top],
                        [k["collar"][0], k["z1"] - 0.2],
                        [k["collar"][0] - 0.2, k["z1"]],
                        [0, k["z1"]],
                    ]
                )
            ]
            if k["collar"]
            else []
        ),
        dict(cyl=[2 * k["inlay"], 2.0], at=[0, 0, k["inz"]], cut=True),
        dict(cyl=[2 * k["inlay"] - 0.1, 0.4], at=[0, 0, r2(k["inz"] - 0.35)], colour="#d8d9db", metal=True),
    ]
    P.part(
        f"knob_{key}",
        f"{k['word']}: fluted black body on a bright aluminium skirt",
        "knob",
        dict(
            dia=photo(k["dia"], "FRONT+ISOF+KN33", "rim of the skirt", 0.3),
            h=photo(k["h"], "KN30+KN33+SIDE", "upper rim above the face", 0.6),
            top_dia=photo(2 * k["inlay"], "FRONT+KN33", "bright disc in the top", 0.3),
        ),
        dims=dict(
            body_dia=photo(2 * k["body"], "FRONT+KN33", "fluted body", 0.3),
            skirt_rim_h=photo(1.85 if key == "big" else 1.35, "KN33", "upright rim of the skirt", 0.3),
            skirt_top_z=photo(k["z0"], "KN33", "upper end of the cone above the face", 0.5),
            gap_under_skirt=photo(k["gap"], "KN30+KN33+SIDE", "dark gap between skirt and face", 0.5),
            flutes=est(k["n"], "counted on the part seen in the front photo", 6),
            inlay_dia=photo(2 * k["inlay"], "FRONT+KN33", "bright spun disc", 0.3),
            pointer=photo(k["tri"][1] - k["tri"][0], "FRONT", "black triangle on the skirt, point outward", 0.5),
            set_screw_dia=photo(
                3.0 if key == "big" else 2.4, "FRONT", "hole for the set screw in the body, opposite the pointer", 0.5
            ),
            opening_dia=est(7.5, "hole for the shaft bush, hidden under the skirt", 1.5),
        ),
        profile=dict(
            kind="revolve",
            rz=[[r2(a), r2(b)] for a, b in rz],
            solids=sol,
            base="printed face under the knob; rz is the outline, solids the shape with flutes",
            c="photo",
            src="KN30+KN33",
            tol=0.4,
        ),
        look=dict(type="knob", style="fluted on aluminium skirt", cap_color="#17171a", body_color="#17171a"),
        material="black plastic body on an aluminium skirt",
        colour="#17171a",
        finish="body satin black with upright flutes; skirt polished aluminium with a turned shine; disc in the top spun aluminium with a sunburst",
        detail=[
            "The skirt has an upright rim and a cone up to the body.",
            "A black triangle on the skirt points to the printed marks; the hole of the set screw sits in the body on the other side."
            + (" The small knob ends in a smooth collar above the flutes." if key == "small" else ""),
        ],
        printed="black triangle on the skirt, point outward",
        motion=dict(kind="rotate", axis="z", range_deg=photo(300, "FRONT", "first to last printed mark", 2)),
        mount="set screw on the potentiometer shaft",
        refs=[
            ("FRONT", "large and small knobs on both faces"),
            ("KN33", "the same knob in profile on the RDM40"),
            ("KN30", "profile on the RDM40"),
            ("SIDE", "all knobs in profile"),
            ("V1K", "from close, first version"),
        ],
        build=[
            "Turn the skirt, set the fluted body on it, sink the bright disc.",
            "Print the triangle on the cone of the skirt.",
            "Everything turns together.",
        ],
        unknown=[
            "maker of the knob: the three TE Alcoswitch sheets KS500B, PK90B and PKES150B found by search do not match (other sizes and pointers)"
        ],
    )

# ---- meters -----------------------------------------------------------------------------------------------------------------------
VB = 35.2
P.part(
    "vu_meter",
    "VU meter with a square black frame",
    "display",
    dict(
        w=photo(VB, "FRONT+ISOF", "square frame", 0.3),
        d=photo(VB, "FRONT+ISOF", "square frame", 0.3),
        h=photo(7.0, "ISOF+S1+SIDE", "front ring above the face", 1.2),
    ),
    dims=dict(
        corner_r=photo(1.6, "FRONT", "corners of the frame", 0.4),
        frame_h=photo(4.5, "ISOF+S1", "square frame above the face", 1.0),
        ring_dia=photo(33.4, "FRONT", "raised round ring", 0.4),
        window_dia=photo(30.6, "FRONT", "opening of the ring", 0.4),
        cover_chord_v=photo(8.6, "FRONT", "upper edge of the black lower cover below the middle of the meter", 0.4),
        screw_pitch=photo(28.6, "FRONT", "socket cap screws in the four corners", 0.4),
        opening_dia=est(31, "hole in the face for the body of the meter, hidden", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[VB, VB, 4.5], r=1.6, bevel=0.4),
            dict(cyl=[33.4, 2.5], at=[0, 0, 4.5]),
            dict(cyl=[30.6, 5.0], at=[0, 0, 2.6], cut=True),
            *[dict(cyl=[5.6, 3.0], at=[14.3 * a, 14.3 * b, 2.2], cut=True) for a in (-1, 1) for b in (-1, 1)],
            dict(cyl=[30.4, 0.3], at=[0, 0, 2.55], colour="#e9e7e2"),
            dict(cyl=[14.6, 0.35], at=[0, 6.6, 2.75], colour="#171210"),
            dict(box=[23.5, 3.4, 0.9], r=0.8, at=[0, 7.0, 2.9], colour="#b9bbbe", metal=True),
            dict(cyl=[5.6, 1.6], at=[0, 7.0, 2.9], colour="#b8862c", metal=True),
            dict(cyl=[3.6, 2.2], at=[0, 7.0, 2.9], colour="#e01818"),
            dict(box=[13.5, 0.35, 0.2], at=[-4.6, 2.2, 3.9], turn=45, colour="#2a1512"),
            dict(
                xy=[[-12.6, 8.6]]
                + [[r2(15.2 * math.sin(math.radians(a))), r2(-15.2 * math.cos(math.radians(a)))] for a in range(235, 125, -10)][
                    ::1
                ]
                + [[12.6, 8.6]],
                h=2.6,
                at=[0, 0, 3.0],
                colour="#131315",
            ),
            dict(cyl=[4.2, 0.6], at=[0, 12.4, 5.4], colour="#1c1c1f"),
        ],
        base="printed face of the mixer",
        c="photo",
        src="FRONT+ISOF+S1",
        tol=0.8,
    ),
    light=dict(
        colour="#ff9a5a",
        where="the whole white dial glows warm pink-orange from behind when the mixer is on",
        off="white dial #e9e7e2",
    ),
    printed="dial: minus infinity, 20 10 7 5 3 1 0 1 3 5 + round the middle, black up to 0, red from 0 on; VU below; the maker's name above the scale (blank zone)",
    look=dict(type="vu_meter", style="needle"),
    material="black plastic frame, clear window",
    colour="#141416",
    finish="satin black frame; clear flat window",
    detail=[
        "Needle rests at the left end, dark brown-red, thin.",
        "Below the middle the bridge of the moving coil can be seen: nickel bar with two screws on each side, brass ring, red jewel, copper coil behind.",
        "A black cover closes the lowest part of the window; a slotted screw in it sets zero.",
    ],
    refs=[
        ("FRONT", "both meters straight on, unlit"),
        ("ISOF", "from the left"),
        ("S1", "lit"),
        ("S2", "lit, from the right"),
        ("V1VU", "other meter of the first version, for comparison"),
    ],
    build=["Square frame, raised ring, sunk white dial, needle, bridge and lower cover, clear disc on top."],
    unknown=["maker of the meter"],
)
P.part(
    "screw_vu",
    "Socket cap screw in the corner of a meter",
    "screw",
    dict(dia=photo(4.6, "FRONT", "head", 0.4), h=est(2.0, "sunk in the corner of the frame, about level with it", 1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[4.6, 2.0], bevel=0.2), dict(cyl=[2.3, 1.6], at=[0, 0, 1.0], cut=True)],
        base="floor of its hole in the frame",
        c="photo",
        src="FRONT",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel, black oxide",
    colour="#1b1b1e",
    finish="satin black, hexagon socket",
    standard="screw_socket_cap_iso4762",
    refs=[("FRONT", "eight of them in the corners of the meters"), ("ISOF", "from the left")],
    build=["Cylinder with a hexagon socket."],
)
P.part(
    "toggle",
    "Toggle switch with its nut",
    "switch",
    dict(
        dia=photo(11.7, "FRONT", "washer under the nut", 0.4), h=photo(14.5, "SIDE+ISOF", "end of the lever above the face", 1.5)
    ),
    dims=dict(
        nut_af=photo(9.6, "FRONT", "six-sided nut across flats", 0.5),
        nut_h=photo(2.0, "ISOF", "nut above the washer", 0.5),
        bush_dia=photo(6.0, "FRONT", "threaded bush", 0.3),
        lever_dia=photo(2.8, "FRONT+SIDE", "round end of the lever", 0.4),
        opening_dia=est(6.4, "hole for a 6 mm bush", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[11.7, 0.6]),
            dict(
                xy=[
                    [r2(5.55 * math.cos(math.radians(60 * i + 12))), r2(5.55 * math.sin(math.radians(60 * i + 12)))]
                    for i in range(6)
                ],
                h=2.0,
                at=[0, 0, 0.6],
            ),
            dict(cyl=[6.0, 4.6], at=[0, 0, 0]),
            dict(cyl=[4.2, 1.0], at=[0, 0, 4.2], cut=True),
            dict(rz=[[1.1, 0], [1.4, 9.0], [1.4, 10.2], [1.0, 10.9], [0, 11.1]], at=[0, 0, 3.4], axis=[0, -0.2, 0.98]),
        ],
        base="printed face; drawn with the lever tilted toward the upper edge",
        c="photo",
        src="FRONT+ISOF+SIDE",
        tol=0.8,
    ),
    look=dict(type="switch", style="toggle", cap_color="#cfd1d4"),
    material="steel and brass, chrome or nickel plated",
    colour="#cfd1d4",
    finish="polished",
    motion=dict(
        kind="toggle",
        axis="x",
        positions=3,
        note="CH A and CH B choose between three inputs: the lever moves left to right (axis across); PFL moves up and down between channel A and B",
    ),
    standard="toggle_mini_6mm",
    refs=[("FRONT", "all three"), ("SIDE", "lever in profile"), ("ISOF", "from the left"), ("V1T", "from close, first version")],
    build=["Washer, six-sided nut, threaded bush, tilted lever with a round end."],
    unknown=["maker of the switch"],
)

# ---- front jack -------------------------------------------------------------------------------------------------------------------
hexa = lambda af, first=0: [
    [
        r2(af / math.sqrt(3) * math.cos(math.radians(60 * i + first))),
        r2(af / math.sqrt(3) * math.sin(math.radians(60 * i + first))),
    ]
    for i in range(6)
]
P.part(
    "jack_front",
    "Headphone jack 6.35 mm with nut and washer",
    "socket",
    dict(
        dia=photo(16.0, "FRONT", "nut across corners", 0.4),
        protrude=photo(6.0, "ISOF+FRONT", "end of the bush in front of the wall", 1.5),
    ),
    dims=dict(
        nut_af=photo(13.8, "FRONT", "across flats", 0.4),
        nut_h=photo(3.0, "ISOF", "nut", 0.7),
        washer_dia=photo(15.6, "FRONT", "black washer", 0.5),
        bush_dia=photo(9.0, "FRONT", "threaded bush", 0.4),
        bore=est(6.5, "opening for the 6.35 mm plug", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[15.6, 1.0], colour="#1a1a1c"),
            dict(xy=hexa(13.8, 5), h=3.0, at=[0, 0, 1.0]),
            dict(cyl=[9.0, 6.0], at=[0, 0, 0]),
            dict(cyl=[6.5, 8.0], at=[0, 0, 1.0], cut=True),
        ],
        base="outer face of the front wall",
        c="photo",
        src="FRONT+ISOF",
        tol=0.6,
    ),
    look=dict(type="socket", style="jack_635"),
    material="brass, nickel plated; black plastic washer",
    colour="#d6d2ca",
    finish="bright nickel",
    refs=[("FRONT", "straight on"), ("ISOF", "from the left"), ("S1", "from the front left")],
    build=["Washer, six-sided nut, threaded bush, dark bore."],
)

# ---- rear -------------------------------------------------------------------------------------------------------------------------
YP = 14.7  # face of the socket plate, y
P.part(
    "socket_plate",
    "Plate with the sockets, set back in a recess",
    "panel",
    dict(
        w=photo(296.4, "REAR", "between the end plates", 0.5),
        d=est(2.0, "usual sheet", 0.7),
        h=photo(48.5, "REAR", "from the printed strip to the fold of the rear wall", 1.0),
    ),
    dims=dict(
        recess=photo(
            YP,
            "REAR+ISOR+S4",
            "face of the plate behind the rear edge of the end plates; collar of the XLR sockets 12.0 behind the edge plus their 2.7",
            1.0,
        )
    ),
    look=dict(type="plate"),
    material="aluminium or stainless steel (est)",
    colour="#b9b3a9",
    finish="brushed along the width",
    refs=[("REAR", "whole plate"), ("ISOR", "from the corner"), ("BON4", "other unit from close")],
    build=["Flat plate at the bottom of the recess."],
    unknown=["how it is fixed"],
)
P.part(
    "rear_ledge",
    "Printed ledge below the sockets",
    "strip",
    dict(
        w=photo(296.0, "REAR", "between the end plates", 0.5),
        d=photo(12.5, "ISOR+REAR", "from the rear edge to the socket plate", 1.5),
        h=est(1.5, "sheet", 0.5),
    ),
    look=dict(type="plate"),
    material="aluminium",
    colour="#c2beb6",
    finish="brushed, words printed in black; nearly level, so it can be read from above",
    refs=[("REAR", "seen edge-on"), ("ISOR", "its words from above"), ("BON4", "words from close"), ("S4", "from above")],
    build=["Bright strip on the bottom of the recess with the names of the sockets."],
)
P.part(
    "name_plate",
    "Name plate",
    "label",
    dict(
        w=photo(100.0, "REAR", "outer edges", 0.4),
        hgt=photo(80.8, "REAR", "outer edges", 0.5),
        protrude=est(1.5, "edge seen from the corner", 0.5),
    ),
    dims=dict(
        corner_r=photo(5.0, "REAR", "rounded corners", 0.5),
        notch=photo([5.7, 1.5], "REAR", "small black notch in the lower edge, width and height", 0.3) if False else [5.7, 1.5],
        screw_pitch=[photo(90.3, "REAR", "across", 0.3), photo(70.8, "REAR", "up", 0.4)],
    ),
    profile=dict(
        kind="solids", solids=[dict(box=[100.0, 80.8, 1.5], r=5.0)], base="rear wall of the shell", c="photo", src="REAR", tol=0.4
    ),
    look=dict(type="label"),
    material="aluminium",
    colour="#b6b6b6",
    finish="matt silver-white, black print; model, revision, serial number, power and voltage mark are stamped by hand and stay colourless",
    refs=[("REAR", "straight on"), ("ISOR", "from the corner"), ("BON3", "other unit"), ("S4", "from close")],
    build=["Rounded plate held by four socket cap screws."],
)
P.part(
    "screw_m3",
    "Black socket cap screw",
    "screw",
    dict(dia=photo(5.5, "REAR", "head", 0.2), h=est(3.0, "std:screw_socket_cap_iso4762, M3", 0.2)),
    dims=dict(hexagon=est(2.5, "std:screw_socket_cap_iso4762, M3", 0.1)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.5, 3.0], bevel=0.25), dict(xy=hexa(2.5), h=2.0, at=[0, 0, 1.6], cut=True)],
        base="face it is screwed on",
        c="photo",
        src="REAR",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel, black oxide",
    colour="#1a1a1c",
    finish="satin black, hexagon socket",
    standard="screw_socket_cap_iso4762",
    refs=[
        ("REAR", "name plate, mains inlet, XLR sockets, fold of the rear wall"),
        ("BON4", "from close"),
        ("ISOR", "from the corner"),
    ],
    build=["Cylinder head with a hexagon socket."],
)
P.part(
    "screw_torx",
    "Sunk Torx screw in the end plates",
    "screw",
    dict(dia=photo(5.6, "SIDE+ISOF+ISOR", "head", 0.2), h=est(1.8, "std:screw_countersunk_torx_iso14581, M3", 0.3)),
    dims=dict(
        torx=est(2.8, "std:screw_countersunk_torx_iso14581, M3: T10", 0.1),
        below_surface=photo(0.3, "ISOF", "shadow at the rim", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.8], [1.5, -1.8], [2.75, -0.3], [2.75, 0], [0, 0]]),
            dict(cyl=[2.5, 1.5], at=[0, 0, -1.2], cut=True),
        ],
        base="outer face of the end plate",
        c="photo",
        src="SIDE",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#26241f",
    finish="satin black with a brown tone, six-lobe socket",
    standard="screw_countersunk_torx_iso14581",
    refs=[("SIDE", "three on the left end"), ("ISOF", "from the front corner"), ("ISOR", "right end")],
    build=["Sunk head, almost level with the plate."],
)
P.part(
    "mains_module",
    "Mains inlet with switch and fuse drawer",
    "socket",
    dict(
        w=photo(47.4, "REAR", "frame", 0.3),
        hgt=photo(28.4, "REAR", "frame", 0.3),
        protrude=photo(3.0, "ISOR+S4", "frame in front of the plate", 1.0),
    ),
    dims=dict(
        screw_pitch=photo(56.6, "REAR", "between its two screws", 0.4),
        rocker=photo(23.0, "REAR", "rocker height; 10.6 wide", 0.5),
        drawer_w=photo(10.8, "REAR", "fuse drawer", 0.5),
        inlet_w=photo(18.0, "REAR", "field of the C14 inlet, turned a quarter", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[47.4, 28.4, 3.0], r=1.6, bevel=0.6),
            dict(box=[10.6, 23.0, 6.0], r=0.6, at=[-14.6, 0.4, 0.2], cut=True),
            dict(box=[10.2, 22.6, 2.2], r=0.5, at=[-14.6, 0.4, 0.3]),
            dict(box=[7.4, 4.6, 0.5], r=0.4, at=[-14.7, 4.0, 2.3], colour="#1f7a3a", glow=1.2),
            dict(box=[10.8, 24.0, 0.8], r=0.4, at=[-2.0, 0, 3.0]),
            dict(box=[18.0, 24.6, 14.0], r=1.2, at=[13.8, 0, -13.0], cut=True),
            dict(box=[14.0, 20.0, 12.0], r=1.0, at=[13.4, 0, -13.0]),
            *[
                dict(box=[4.0, 2.0, 9.0], at=[a, b, -8.0], colour="#cfd1d4", metal=True)
                for a, b in ((11.6, -6.9), (15.4, 0), (11.6, 7.0))
            ],
        ],
        base="face of the socket plate; x to the right as you look at the rear",
        c="photo",
        src="REAR",
        tol=0.8,
    ),
    light=dict(colour="#36d46a", where="window in the lower half of the rocker, lit while the mixer is on", off="dark green"),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic",
    colour="#141416",
    finish="satin",
    detail=[
        "From the left as you look at the rear: rocker switch with a white ring (O) above and a green lens below, fuse drawer with raised words upside down, C14 inlet turned by a quarter."
    ],
    standard="iec_c14_switch_fuse_module",
    refs=[("REAR", "straight on"), ("ISOR", "from the corner"), ("BON3", "other unit"), ("S4", "from above")],
    build=["Frame, rocker, drawer, inlet with three flat pins."],
    unknown=["maker and type"],
)
P.part(
    "xlr_male",
    "XLR socket, male, HOUSE output",
    "socket",
    dict(
        dia=est(21.7, "std:xlr_male_pcb_neutrik_b; 22.1 measured with the shadow at its edge", 0.4),
        protrude=est(2.7, "std:xlr_male_pcb_neutrik_b", 0.3),
    ),
    dims=dict(
        insert_dia=photo(16.6, "REAR", "black opening", 0.3),
        pin_dia=est(2.38, "std:xlr_male_pcb_neutrik_b", 0.05),
        screw_pitch=photo(19.8, "REAR", "two screws, upper left and lower right as you look at it", 0.1),
        opening_dia=est(20, "hole in the plate, hidden by the collar", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[21.7, 2.7], bevel=0.7),
            dict(cyl=[16.6, 20.0], at=[0, 0, -12.0], cut=True),
            dict(rz=[[8.3, -12.0], [8.6, -12.0], [8.6, 0], [8.3, 0], [8.3, -12.0]], colour="#141416"),
            dict(cyl=[16.6, 0.5], at=[0, 0, -12.0], colour="#0f0f10"),
            *[
                dict(cyl=[2.38, 10.5], at=[a, b, -11.8], colour="#d3a24c", metal=True, bevel=0.6)
                for a, b in ((-3.9, -0.4), (4.1, -0.4), (0.1, 3.6))
            ],
        ],
        base="face of the socket plate",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    look=dict(type="socket", style="xlr_male"),
    material="zinc, nickel plated; black insert, gold pins",
    colour="#b7b2a8",
    finish="satin nickel, sandy face, bright rim",
    standard="xlr_male_pcb_neutrik_b",
    refs=[("REAR", "both, straight on"), ("BON4", "from close"), ("ISOR", "from the corner"), ("NEUT", "maker's drawing")],
    build=["Ring with a rounded outer edge, black insert, three gold pins; a small notch at the upper right of the opening."],
)
for col, wcol, word in (("black", "#1a1a1c", "upper row"), ("red", "#8f1218", "lower row")):
    P.part(
        f"rca_{col}",
        f"RCA socket, gold, {col} washer ({word})",
        "socket",
        dict(
            dia=photo(14.9, "REAR", "nut across corners", 0.4),
            protrude=photo(
                13.8, "SIDE+ISOR", "end of the sleeve in front of the plate: it reaches about 1 mm beyond the end plates", 1.5
            ),
        ),
        dims=dict(
            nut_af=photo(13.0, "REAR", "across flats", 0.4),
            sleeve_dia=est(8.3, "std:rca_jack_panel_rean_nys367", 0.2),
            insert_dia=photo(6.4, "REAR", "white insulator", 0.3),
            hole_dia=photo(3.2, "REAR", "hole for the pin", 0.3),
            washer_dia=photo(15.0, "REAR", "coloured washer behind the nut", 0.6),
            opening_dia=est(10, "hole with the washer's collar, hidden", 1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[15.0, 1.2], colour=wcol),
                dict(xy=hexa(13.0, 20), h=2.8, at=[0, 0, 1.2]),
                dict(cyl=[11.4, 1.6], at=[0, 0, 4.0], bevel=0.4),
                dict(cyl=[9.4, 1.2], at=[0, 0, 5.6]),
                dict(cyl=[8.3, 7.0], at=[0, 0, 6.8], bevel=0.3),
                dict(cyl=[6.6, 7.0], at=[0, 0, 6.9], cut=True),
                dict(cyl=[6.5, 6.4], at=[0, 0, 7.2], colour="#efece6"),
                dict(cyl=[3.2, 6.0], at=[0, 0, 8.4], cut=True),
            ],
            base="face of the socket plate",
            c="photo",
            src="REAR+ISOR",
            tol=0.8,
        ),
        look=dict(type="socket", style="rca_white"),
        material="brass, gold plated; white plastic insulator",
        colour="#d9a63c",
        finish="polished gold",
        detail=["Six-sided nut, stepped flange, round sleeve, white insulator with a dark hole."],
        standard="rca_jack_panel_rean_nys367",
        refs=[("REAR", "straight on"), ("BON4", "from close"), ("ISOR", "from the corner"), ("S4", "from above")],
        build=["Washer, nut, stepped sleeve, white insulator."],
        unknown=["maker of the socket"],
    )
P.part(
    "jack_booth",
    "BOOTH output jack 6.35 mm with nut",
    "socket",
    dict(
        dia=photo(13.6, "REAR", "nut across corners", 0.6),
        protrude=photo(6.0, "ISOR", "end of the bush in front of the plate", 2.0),
    ),
    dims=dict(
        nut_af=photo(12.0, "REAR", "across flats", 0.5),
        bush_dia=photo(9.0, "REAR", "round front end", 0.4),
        bore=est(6.5, "opening for the 6.35 mm plug", 0.2),
        opening_dia=est(9.5, "hole for the bush", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[13.6, 0.8]),
            dict(xy=hexa(12.0, 10), h=2.6, at=[0, 0, 0.8]),
            dict(cyl=[9.0, 6.0]),
            dict(cyl=[6.5, 8.0], at=[0, 0, 0.6], cut=True),
        ],
        base="face of the socket plate",
        c="photo",
        src="REAR+ISOR",
        tol=0.8,
    ),
    look=dict(type="socket", style="jack_635"),
    material="brass, nickel plated",
    colour="#cfcdc8",
    finish="bright nickel",
    refs=[("REAR", "both, straight on"), ("BON4", "from close"), ("ISOR", "from the corner")],
    build=["Washer, six-sided nut, bush with a dark bore."],
)
P.part(
    "ground_socket",
    "Ground socket",
    "terminal",
    dict(dia=photo(9.4, "REAR", "knurled ring", 0.5), protrude=photo(13.0, "ISOR+S4", "end in front of the plate", 1.5)),
    dims=dict(bore=photo(4.4, "REAR", "opening with springs", 0.4), opening_dia=est(6, "hole for its thread, hidden", 1)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[9.4, 7.0]),
            dict(cyl=[8.8, 6.0], at=[0, 0, 7.0], bevel=0.8),
            dict(cyl=[4.4, 12.0], at=[0, 0, 2.0], cut=True),
        ],
        base="face of the socket plate",
        c="photo",
        src="REAR+ISOR",
        tol=0.8,
    ),
    look=dict(type="terminal"),
    material="brass, nickel plated",
    colour="#c6c3bc",
    finish="bright nickel, fine cross knurl on the rear half",
    refs=[("REAR", "both, straight on"), ("BON4", "from close"), ("ISOR", "from the corner")],
    build=["Knurled ring, smooth front ring, dark bore with a slotted spring inside."],
    unknown=["maker of the socket"],
)

# ================================================================================================================ 4. PLACES
P.place("tray", "tray", 150, MID, FOOT)
P.place("shell", "shell", 150, MID, FOOT, parent="tray")
P.place("front_wall", "front_wall", 150, FW - 0.75, r2(2.0 + F0), parent="tray")
P.place("upper_face", "upper_face", None, None, -2.0, on="upper", uv=(150, LU - 37.25), parent="tray")
P.place(
    "lower_face",
    "lower_face",
    150,
    yl(66.8),
    r2(float(HREAR) - 2.0),
    parent="tray",
    note="z is that of the first point of the slope less the sheet, as the kit wants it; the plate follows body.top_profile, 10.33 degrees",
)
P.place("strip_top", "strip_top", None, None, 0, on="upper", uv=(150, LU - 78.45), parent="upper_face")
P.place("strip_mid", "strip_mid", 150, YK, r2(ZK), parent="lower_face")
P.place("strip_front", "strip_front", 150, yl(129.4), 0, on_top=True, parent="lower_face")
for i, (x, y) in enumerate(((38, 37), (262, 37), (38, 214), (262, 214))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        est(x, "dark gap in the front photo", 6),
        est(y, "dark gap in the side photo", 6),
        0,
        parent="tray",
    )


def on_up(part, id, x, s, section, name, **kw):
    return P.put(part, id, None, section, name, on="upper", uv=(x, r2(LU - s)), **kw)


def on_lo(part, id, x, s, section, name, **kw):
    return P.put(part, id, (x, photo(yl(s), "FRONT+ISOF+S2", "middle of the printed scale", 0.3)), section, name, **kw)


SW = [
    -0.17,
    0.73,
    -0.19,
    0.47,
    -0.07,
    -0.19,
    0.08,
    -0.55,
    0.12,
    -0.23,
    0.0,
    0.33,
    -0.15,
    0.56,
    -0.14,
    0.23,
    0.04,
    -0.42,
    0.15,
    -0.73,
    0.11,
]
RING = dict(small=(16.54, 14.80, 11.9), big=(24.46, 21.92, 18.4))
KN = [
    ("house", "small", "upper", 29.9, 55.5, "Outputs", "HOUSE level", "HOUSE"),
    ("booth", "small", "upper", 29.9, 22.15, "Outputs", "BOOTH level", "BOOTH"),
    ("pfl_mix", "small", "upper", 270.25, 55.5, "Headphones", "PFL MIX: cue to master", "PFL MIX"),
    ("phones", "small", "upper", 270.25, 22.2, "Headphones", "PHONES level", "PHONES"),
    ("master_bass", "big", "lower", 60.05, 35.5, "Master isolator", "Master isolator BASS", "BASS"),
    ("master_mid", "big", "lower", 150.2, 35.6, "Master isolator", "Master isolator MID", "MID"),
    ("master_treble", "big", "lower", 240.35, 35.4, "Master isolator", "Master isolator TREBLE", "TREBLE"),
    ("ch_a", "big", "lower", 30.0, 99.8, "Channel A", "CH A level", "CH A"),
    ("ch_b", "big", "lower", 270.35, 100.1, "Channel B", "CH B level", "CH B"),
    ("a_bass", "small", "lower", 82.1, 106.0, "Channel A", "Channel A isolator BASS", "BASS"),
    ("a_mid", "small", "lower", 105.2, 67.9, "Channel A", "Channel A isolator MID", "MID"),
    ("a_treble", "small", "lower", 128.7, 106.0, "Channel A", "Channel A isolator TREBLE", "TREBLE"),
    ("b_bass", "small", "lower", 171.8, 106.05, "Channel B", "Channel B isolator BASS", "BASS"),
    ("b_mid", "small", "lower", 195.3, 67.7, "Channel B", "Channel B isolator MID", "MID"),
    ("b_treble", "small", "lower", 218.3, 106.1, "Channel B", "Channel B isolator TREBLE", "TREBLE"),
]
SHOWN = dict(house=-150, booth=-150, pfl_mix=-150, phones=-150, ch_a=-150, ch_b=-150)
INK = "#3a3a3d"
for id, size, face, x, s, section, name, label in KN:
    r1, r2_, r0 = RING[size]
    kw = dict(
        label=label,
        rot_deg=SHOWN.get(id, 0),
        scale=dict(ticks=21, from_deg=-150, to_deg=150, step_deg=15, r_mm=r1, r_short_mm=r2_, major_every=2, line_mm=0.25),
        ring_dia=r2(2 * r1),
        color="black",
        shown_deg=SHOWN.get(id, 0),
    )
    X = photo(x, "FRONT+ISOF+S1+S2", "middle of the printed scale, nine photos solved together", 0.2)
    (on_up if face == "upper" else on_lo)(f"knob_{size}", id, X, s, section, name, **kw)
    marks = [[r2(-150 + 15 * i + a), 0.25] for i, a in enumerate(SW)]
    for long, r in ((True, r1), (False, r2_)):
        m = [q for i, q in enumerate(marks) if (i % 2 == 0) == long]
        box = dict(uv=[r2(x - r), r2(LU - s - r), r2(x + r), r2(LU - s + r)]) if face == "upper" else {}
        rect = None if face == "upper" else [r2(x - r), yl(s - r), r2(x + r), yl(s + r)]
        cen = dict(centre_uv=[x, r2(LU - s)]) if face == "upper" else dict(centre=[x, yl(s)])
        P.print(
            "printed_ticks",
            rect,
            "FRONT",
            r0=r0,
            r1=r,
            marks=m,
            color=INK,
            note=f"scale of {label} ({id}), {'long' if long else 'short'} marks",
            **cen,
            **box,
            **(dict(on="upper") if face == "upper" else {}),
        )
for id, x, name, sec in (
    ("vu_l", 117.15, "VU meter left (PGM L)", "Meters"),
    ("vu_r", 183.0, "VU meter right (PGM R)", "Meters"),
):
    on_up(
        "vu_meter",
        id,
        photo(x, "FRONT+ISOF", "middle of the frame", 0.4),
        40.9,
        sec,
        name,
        label=("PGM L" if id == "vu_l" else "PGM R"),
    )
    for i, (a, b) in enumerate(((-14.3, 14.3), (14.3, 14.3), (-14.3, -14.3), (14.3, -14.3))):
        P.place(
            "screw_vu",
            f"{id}.screw_{i + 1}",
            None,
            None,
            2.4,
            on="upper",
            uv=(r2(x + a), r2(LU - 40.9 - b)),
            parent=id,
            face="top",
        )
for id, x, name, label, sec in (
    ("input_a", 71.7, "Input switch of channel A: PH 1, LN 1, LN 2", "CH A", "Channel A"),
    ("pfl", 149.4, "PFL switch: channel A or B in the headphones", "PFL A", "Headphones"),
    ("input_b", 228.3, "Input switch of channel B: PH 2, LN 3, LN 4", "CH B", "Channel B"),
):
    on_up("toggle", id, photo(x, "FRONT+ISOF", "middle of the nut", 0.4), 40.6, sec, name, label=label)

RX = lambda u: r2(300 - u)  # u = from the left as you look at the rear
P.put(
    "jack_front",
    "headphones",
    (photo(245.0, "FRONT+ISOF", "middle of the nut", 0.5), photo(r2(29.2 + F0), "FRONT+ISOF", "middle of the washer", 0.8)),
    "Headphones",
    "Headphone jack 6.35 mm",
    face="front",
    at_y=FW,
)
P.place("socket_plate", "socket_plate", 150, r2(YP + 1.0), r2(2.5 + F0), parent="tray")
P.place("rear_ledge", "rear_ledge", 150, r2(1.2 + 6.25), r2(1.5 + F0), parent="tray")
P.place("name_plate", "name_plate", RX(60.2), RW, r2(96.4 + F0), face="rear", parent="shell")
for i, (u, z) in enumerate(((15.1, 131.6), (105.4, 131.6), (15.1, 60.8), (105.4, 60.8))):
    P.place("screw_m3", f"name_plate.screw_{i + 1}", RX(u), r2(RW - 1.5), r2(z + F0), face="rear", parent="name_plate")
for i, (u, z, n) in enumerate(
    (
        (8.3, 30.0, "mains.screw_1"),
        (64.8, 30.0, "mains.screw_2"),
        (90.3, 34.9, "house_l.screw_1"),
        (110.1, 15.1, "house_l.screw_2"),
        (115.2, 34.9, "house_r.screw_1"),
        (135.0, 15.1, "house_r.screw_2"),
    )
):
    P.place(
        "screw_m3",
        n,
        photo(RX(u), "REAR", "head", 0.3),
        YP,
        photo(r2(z + F0), "REAR", "head", 0.4),
        face="rear",
        parent="socket_plate",
    )
for i, u in enumerate((14.6, 154.3, 280.7)):
    P.place(
        "screw_m3",
        f"shell.screw_{i + 1}",
        photo(RX(u), "REAR", "head under the fold of the rear wall", 0.4),
        est(7.0, "in the recess, between wall and plate", 3),
        r2(51.0 + F0),
        face="bottom",
        parent="shell",
    )
for side, x, f in (("left", 0, "left"), ("right", 300, "right")):
    for i, (y, z) in enumerate(((67.98, 146.34), (97.23, 74.31), (227.6, 47.78))):
        P.place(
            "screw_torx",
            f"screw_{side}_{i + 1}",
            x,
            photo(y, "SIDE+ISOF+ISOR", "middle of the head", 0.4),
            photo(r2(z + F0), "SIDE+ISOF+ISOR", "middle of the head", 0.4),
            face=f,
            parent="tray",
        )


def rear(part, id, u, z, section, name, **kw):
    P.put(
        part,
        id,
        (photo(RX(u), "REAR+ISOR", "middle, seen from the rear", 0.4), photo(r2(z + F0), "REAR+ISOR", "middle", 0.5)),
        section,
        name,
        face="rear",
        at_y=YP,
        **kw,
    )


rear("mains_module", "mains", 37.0, 30.0, "Mains", "Mains inlet, switch and fuse", label="MAINS AC")
rear("xlr_male", "house_l", 100.2, 25.0, "Outputs", "HOUSE left, XLR", label="L HOUSE R")
rear("xlr_male", "house_r", 125.1, 25.0, "Outputs", "HOUSE right, XLR", label="L HOUSE R")
rear("jack_booth", "booth_l", 147.2, 35.2, "Outputs", "BOOTH, upper jack", label="BOOTH")
rear("jack_booth", "booth_r", 147.4, 18.9, "Outputs", "BOOTH, lower jack", label="BOOTH")
for u, key, label, sec in (
    (78.6, "rec", "REC OUT", "Outputs"),
    (165.0, "ln4", "LN 4", "Channel B"),
    (183.1, "ln3", "LN 3", "Channel B"),
    (201.2, "ph2", "PH 2", "Channel B"),
    (235.6, "ln2", "LN 2", "Channel A"),
    (253.6, "ln1", "LN 1", "Channel A"),
    (271.6, "ph1", "PH 1", "Channel A"),
):
    rear("rca_black", f"{key}_l", u, 35.9, sec, f"{label}, upper socket", label=label)
    rear("rca_red", f"{key}_r", u, 18.9, sec, f"{label}, lower socket", label=label)
rear("ground_socket", "ground_2", 217.8, 28.6, "Channel B", "Ground of turntable 2", label="GND")
rear("ground_socket", "ground_1", 287.9, 28.6, "Channel A", "Ground of turntable 1", label="GND")


# ================================================================================================================ 5. PRINTING
def tu(text, x0, s0, x1, s1, **kw):
    P.text(text, None, "FRONT", on="upper", uv=[x0, r2(LU - s1), x1, r2(LU - s0)], color=INK, **kw)


def tl(text, x0, s0, x1, s1, src="FRONT", **kw):
    P.text(text, [x0, yl(s0), x1, yl(s1)], src, color=INK, **kw)


UPR = dict(rot=-90, note="reads upward")
tu("HOUSE", 7.9, 50.7, 10.1, 59.8, **UPR)
tu("BOOTH", 7.9, 17.3, 10.1, 26.8, **UPR)
tu("PFL MIX", 290.1, 49.8, 292.35, 60.9, **UPR)
tu("PHONES", 290.1, 16.4, 292.35, 27.4, **UPR)
tu("CH A", 68.75, 49.9, 75.25, 52.05)
tu("CH B", 224.85, 49.9, 231.4, 52.1)
tu("PH 1", 66.05, 25.0, 68.15, 31.0, **UPR)
tu("LN 1", 70.95, 25.0, 73.0, 31.0, **UPR)
tu("LN 2", 75.95, 25.0, 78.15, 31.2, **UPR)
tu("PH 2", 222.1, 25.1, 224.4, 31.5, **UPR)
tu("LN 3", 226.9, 25.1, 229.15, 31.5, **UPR)
tu("LN 4", 231.95, 25.1, 234.1, 31.5, **UPR)
tu("PFL A", 146.1, 49.95, 153.95, 52.1)
tu("PFL B", 146.1, 29.0, 153.95, 31.3)
tu("PGM L", 112.6, 14.2, 121.3, 16.4)
tu("PGM R", 178.45, 14.25, 187.5, 16.4)
tl("BASS", 56.7, 57.3, 64.2, 59.6)
tl("MID", 147.7, 57.3, 153.0, 59.6)
tl("TREBLE", 235.3, 57.3, 245.9, 59.6)
tl("MID", 102.4, 83.4, 107.8, 85.7)
tl("MID", 192.6, 83.4, 197.9, 85.7)
tl("CH A", 26.7, 121.7, 33.3, 124.0)
tl("BASS", 78.4, 121.7, 85.8, 124.0)
tl("TREBLE", 123.3, 121.7, 134.0, 124.0)
tl("BASS", 168.1, 121.7, 175.3, 124.0)
tl("TREBLE", 212.9, 121.8, 223.5, 124.1)
tl("CH B", 267.1, 121.9, 273.3, 124.1)
tl("RDM20", 280.6, 9.6, 292.0, 12.1, note="model name in the maker's lettering, set as plain text")
P.brand([8.1, yl(9.9), 23.0, yl(24.2)], "FRONT", "logo of the maker: dark grey square block with its name in three lines")
P.print(
    "printed_path",
    [14.2, yl(35.4), 27.4, yl(38.3)],
    "FRONT",
    points=[[14.2, yl(38.3)], [16.5, yl(35.4)], [27.4, yl(35.4)]],
    line_mm=0.25,
    color="#6a6a6c",
    title="low shelf sign beside the master BASS",
)
P.print(
    "printed_path",
    [272.9, yl(35.3), 286.2, yl(38.3)],
    "FRONT",
    points=[[272.9, yl(35.3)], [283.4, yl(35.3)], [286.2, yl(38.3)]],
    line_mm=0.25,
    color="#6a6a6c",
    title="high shelf sign beside the master TREBLE",
)
for x0, x1 in ((92.9, 117.3), (182.8, 207.4)):
    P.print(
        "printed_line",
        [x0, yl(35.5), x1, yl(35.75)],
        "FRONT",
        points=[[x0, yl(35.6)], [x1, yl(35.6)]],
        line_mm=0.25,
        color="#6a6a6c",
        title="line between two master knobs (its middle is hidden by a knob in the front photo)",
    )

NP = lambda u0, z0, u1, z1: [RX(u1), r2(z0 + F0), RX(u0), r2(z1 + F0)]
nt = lambda text, u0, z0, u1, z1, **kw: P.text(
    text, NP(u0, z0, u1, z1), "REAR", face="rear", color="#161618", level_y=r2(RW - 1.5), **kw
)
P.print(
    "printed_fill",
    NP(20.8, 95.2, 99.8, 126.2),
    "REAR",
    face="rear",
    color="#0d0f13",
    title="black field of the name plate; the maker's name in it stays blank",
)
P.brand(NP(24.0, 98.6, 50.0, 121.8), "REAR", "name of the maker in three lines, white on the black field", face="rear")
for text, box in (
    ("MODEL", (20.9, 86.8, 30.5, 89.0)),
    ("REVISION", (21.0, 79.3, 33.9, 81.5)),
    ("SERIAL Nº", (21.0, 72.1, 34.7, 74.3)),
    ("POWER", (62.6, 87.1, 72.7, 89.2)),
    ("VOLTAGE", (62.6, 79.6, 74.7, 81.8)),
    ("VA max", (89.0, 87.2, 98.6, 89.3)),
    ("115 / 230V", (83.2, 79.7, 97.6, 81.8)),
    ("100V", (83.5, 72.4, 90.6, 74.5)),
    ("HANDCRAFTED IN SWITZERLAND", (62.4, 59.5, 99.9, 61.3)),
):
    nt(text, *box)
for a in (
    (36.4, 85.7, 59.5, 90.6),
    (36.4, 78.2, 59.5, 83.1),
    (36.5, 70.8, 59.5, 75.8),
    (76.8, 85.9, 99.8, 90.8),
    (76.8, 78.4, 81.9, 83.3),
    (76.8, 71.0, 81.9, 75.9),
):
    P.print("printed_frame", NP(*a), "REAR", face="rear", line_mm=0.2, corner_r=0, color="#161618")
for text, box in (
    ("RDM20", (39.2, 86.2, 54.9, 89.7)),
    ("B", (44.2, 79.0, 45.7, 82.3)),
    ("0300", (41.0, 71.5, 53.0, 75.0)),
    ("30", (82.0, 86.6, 87.3, 89.8)),
    ("X", (79.2, 79.0, 80.8, 82.4)),
):
    nt(text, *box, note="stamped by hand, not printed: colourless dents", stamped=True)
P.print("printed_icon", NP(23.5, 58.0, 31.8, 63.9), "REAR", face="rear", icon="CE mark", color="#161618")
P.print("printed_icon", NP(35.4, 58.0, 42.2, 64.8), "REAR", face="rear", icon="crossed-out wheeled bin", color="#161618")
for text, u0, u1 in (
    ("MAINS AC", 28.6, 44.2),
    ("REC OUT", 71.3, 85.0),
    ("L HOUSE R", 103.1, 122.2),
    ("BOOTH", 141.9, 152.4),
    ("LN 4", 161.4, 168.8),
    ("LN 3", 179.6, 186.8),
    ("PH 2", 197.8, 205.0),
    ("LN 2", 232.0, 239.3),
    ("LN 1", 250.3, 257.4),
    ("PH 1", 268.2, 275.0),
):
    P.text(
        text,
        NP(u0, 1.6, u1, 3.0),
        "REAR",
        face="rear",
        color="#161618",
        surface="rear_ledge",
        note="lies on the ledge below the sockets, read from above and behind",
    )

# ================================================================================================================ 6. PROOF AND WORDS
for key, f in (
    ("SIDE", "side"),
    ("ISOF", "isof"),
    ("FRONT", "front"),
    ("REAR", "rear"),
    ("ISOR", "isor"),
    ("S1", "s1"),
    ("S2", "s2"),
    ("S3", "s3"),
    ("S4", "s4"),
):
    P.camera_file(key, f"work/cam-{f}.json")
P.gaps = [
    "Bottom: no picture of the underside was found (maker, Bonedo, 45rpm, Resistormag, Amazona, Synthtopia, Audiofanzine, used listings); feet are estimates.",
    "Right side: only at an angle (ISOR); the right end plate is the mirror image of the left one.",
    "Published 300 x 235 x 152 mm: width fits; the end plates measure 237.9 mm in depth and 157.0 mm in height on nine photos solved together, plus about 3.3 mm of feet. The published height is 5 mm less than the end plates alone; no reading of it fits (without feet, without end plates, rear edge or front edge), so the measured numbers are used.",
    "RS data sheets KS500B, PK90B and PKES150B (TE Alcoswitch) in drawing/ were found by search; none of them matches the knobs in size or pointer.",
    "Not found: used unit listings with own photos, a YouTube still of the underside, a dimension drawing.",
]
P.brief = dict(
    summary="Small rotary DJ mixer: satin black end plates like a frame, a steep light grey face with four knobs, three toggles and two VU meters, a gently sloping light grey face with eleven knobs, bright bare strips between them, black grained shell behind and in front, sockets in a recess at the rear.",
    start_from="ecler-warm2 for knobs with skirts, rodec-mx-modular for the two leaning faces.",
    new_shapes=[
        "Fluted black knob on a polished skirt with an upright rim and a cone",
        "VU meter with a visible moving coil and a red jewel",
        "grained shell with a fold over the printed face",
    ],
)
P.play = [
    "CH A and CH B: level of each channel.",
    "Channel isolators BASS, MID, TREBLE: from silence to +9 dB; straight up is neutral.",
    "Master isolator: the same for the sum, steeper.",
    "Input switches: phono or one of two line inputs.",
    "PFL: channel A or B to the headphones; PFL MIX fades between cue and master.",
]
P.variants = [
    dict(
        name="First version (2016 to 2022)",
        differences="other VU meters, 240 V inlet without a voltage choice, other rear sockets and order; measured here: Revision B only",
        refs=["V1F", "V1R", "V1VU"],
    ),
    dict(name="Revision B (since March 2023)", differences="the version measured here"),
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
