"""TORAIZ AS-1 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Every place was read square onto the 4 degree panel (y_d, 0 = rear edge of that picture) and is turned into plan by Y()."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "pioneer-dj-toraiz-as-1"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------- 1. SOURCES
MAN, SVC = "manual/TORAIZ-AS-1_DRI1434A_manual.pdf", "service/TORAIZAS1.pdf"
P.source("SPEC", MAN, page=38, title="Manual p.38: specifications (sizes, weight, sockets)")
P.source("TOPD", MAN, page=5, title="Manual p.5: line drawing of the whole top, square onto the panel", tag="drw", tol=0.15)
P.source("REARD", MAN, page=7, title="Manual p.7: line drawing of the rear", tag="drw", tol=0.15)
P.source("HOOKD", MAN, page=8, title="Manual p.8: the cable hook from above, from the rear and at an angle", tag="drw", tol=0.3)
P.source("CASE", SVC, page=3, title="Service manual p.93: exploded view of the case", tag="drw", tol=2.0)
P.source("CASEL", SVC, page=4, title="Service manual p.94: parts list of the case")
P.source("PANEL", SVC, page=5, title="Service manual p.95: exploded view of the panel, from below", tag="drw", tol=2.0)
P.source("PANELL", SVC, page=6, title="Service manual p.96: parts list of the panel")
P.source("PACK", SVC, page=1, title="Service manual p.91: packing, unit and mains adaptor as line drawings", tag="drw", tol=5.0)
P.source("TOP", "photo/pioneerdj_toraiz-as-1_1.png", title="Maker render, straight onto the top, 3584 px", tag="photo", tol=0.1)
P.source("ANGLE", "photo/pioneerdj_toraiz-as-1_2.png", title="Maker render, from the front right and above", tag="photo", tol=0.2)
P.source("FRONTUP", "photo/pioneerdj_toraiz-as-1_3.png", title="Maker render, front from high up", tag="photo", tol=0.2)
P.source("REAR", "photo/pioneerdj_toraiz-as-1_4.png", title="Maker render, straight onto the rear", tag="photo", tol=0.1)
P.source("END", "photo/pioneerdj_toraiz-as-1_5.png", title="Maker render, straight onto the left end", tag="photo", tol=0.1)
P.source(
    "RTOP", "photo/googleusercontent_1.jpg", title="Photo of a real unit, straight from above, 2200 px", tag="photo", tol=0.3
)
P.source("RLEFT", "photo/googleusercontent_2.jpg", title="Photo of a real unit, from the front left", tag="photo", tol=0.3)
P.source("RRIGHT", "photo/googleusercontent_3.jpg", title="Photo of a real unit, from the front right", tag="photo", tol=0.3)
P.source("RREAR", "photo/googleusercontent_4.jpg", title="Photo of a real unit, straight onto the rear", tag="photo", tol=0.3)
P.source(
    "REND",
    "photo/mercatinomusicale_5031993_41790326851.jpg",
    title="Photo of a real unit, straight onto the right end",
    tag="photo",
    tol=0.4,
)
P.source("BELOW", "photo/googleusercontent_s-l1600.jpg", title="Photo of a real unit from below", tag="photo", tol=0.8)
P.source(
    "LOWLEFT",
    "photo/googleusercontent_s-l1600-4.jpg",
    title="Photo of a real unit, low from the front left",
    tag="photo",
    tol=0.5,
)
P.source(
    "BEHIND",
    "photo/googleusercontent_s-l1600-5.jpg",
    title="Photo of a real unit from behind and above, plugs in",
    tag="photo",
    tol=0.5,
)
P.source(
    "BEHIND2",
    "photo/googleusercontent_2_b4d6e8.jpg",
    title="Photo of a second real unit from behind and above",
    tag="photo",
    tol=0.5,
)
P.source(
    "CKEYS",
    "photo/microcms-assets_C8A08730-6E8D-49ED-8882-2B8CEA6C97C5.jpg",
    title="Maker close-up: FX ON and TAP keys at an angle",
)
P.source(
    "CREC",
    "photo/microcms-assets_8D699242-01C5-49FF-9A82-23C7E13C8E8A.jpg",
    title="Maker close-up: record and play keys in their raised frames",
)
P.source("CHOLD", "photo/microcms-assets_12A591AA-7A0B-4716-87D4-0566F4E5CE8A.jpg", title="Maker close-up: HOLD and ARP keys")
P.source(
    "CKEYB",
    "photo/microcms-assets_EFE9722F-1CF9-4D7A-B5DA-987BF500953B.jpg",
    title="Maker close-up: the sunk keyboard from the front left",
)
P.source(
    "CMIDI",
    "photo/microcms-assets_A62101AE-CA8B-4D9A-923B-76D6EEB01CEB.jpg",
    title="Maker close-up of the rear: both MIDI sockets",
)
P.source("CPAD", "photo/digitaldjtips_Keyboard-Crop.jpg", title="Maker close-up of the 13 touch pads")
P.source("BAG", "photo/pioneerdj_djc-tas1-bag_1.png", title="Photo of a real unit, unlit, in its bag")
P.source("SCREEN", "photo/co_20170203-AS1Scalehawai.jpg", title="Photo of the lit display of a real unit")
P.source(
    "LIT",
    "photo/mercatinomusicale_8502188_1790099087.jpg",
    title="Photo of a used unit from close above, display lit, 4000 px",
    tag="photo",
    tol=0.3,
)
P.source("KNOBS", "photo/co_20170203-AS1davesmith.jpg", title="Photo of the knobs of a real unit from close up")
P.source(
    "BOARD",
    "photo/bigcommerce_DWX3950__58162.1578595379.jpg",
    title="Spare part: panel board with the bare shafts",
    tag="photo",
    tol=0.8,
)
P.source(
    "SP_KNOB",
    "photo/bigcommerce_DAA1377__20105.1598996460.jpg",
    title="Spare part: knob DAA1377 on its own",
    tag="photo",
    tol=0.2,
)
P.source(
    "SP_FOOT",
    "photo/bigcommerce_foot-rubber-11__68547.1556868808.jpg",
    title="Spare part: rubber foot VEB1349",
    tag="photo",
    tol=0.3,
)
P.source(
    "SP_SCREW",
    "photo/bigcommerce_yhst-15436568105612_2272_2632316__06967.1556868545.jpg",
    title="Spare part: flat screw DBA1290",
    tag="photo",
    tol=0.4,
)
P.source(
    "SP_CAP", "photo/bigcommerce_DAC2306__20750.1573069556.jpg", title="Spare part: power knob DAC2306", tag="photo", tol=0.3
)
P.source(
    "ADAPT",
    "photo/googleusercontent_1_fff54a.jpg",
    title="Photo of a used unit from above with its mains adaptor and cord",
    tag="photo",
    tol=3.0,
)

# ---------------------------------------------------------------- 2. HELPERS
Y = lambda yd: round(0.395 + 0.99756 * yd, 2)  # picture square onto the panel -> plan
t_ = lambda v, how, tol=0.1: photo(v, "TOP", how, tol)
e_ = lambda v, how, tol=0.1: photo(v, "END", how, tol)
r_ = lambda v, how, tol=0.1: photo(v, "REAR", how, tol)
b_ = lambda v, how, tol=0.8: photo(v, "BELOW", how, tol)


def fillet(Q, rad, n=4):
    """round the corners of a closed outline: rad = one radius for all, or a list"""
    out = []
    for i, p in enumerate(Q):
        r = rad[i] if isinstance(rad, (list, tuple)) else rad
        a, b = Q[i - 1], Q[(i + 1) % len(Q)]
        u, v = [(a[k] - p[k]) for k in (0, 1)], [(b[k] - p[k]) for k in (0, 1)]
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = [k / lu for k in u], [k / lv for k in v]
        half = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1]))) / 2
        if r <= 0 or half > math.pi / 2 - 0.01:
            out.append([round(p[0], 3), round(p[1], 3)])
            continue
        t = min(r / math.tan(half), 0.49 * lu, 0.49 * lv)
        r2 = t * math.tan(half)
        m = [u[k] + v[k] for k in (0, 1)]
        lm = math.hypot(*m)
        c = [p[k] + m[k] / lm * r2 / math.sin(half) for k in (0, 1)]
        a0 = math.atan2(p[1] + u[1] * t - c[1], p[0] + u[0] * t - c[0])
        a1 = math.atan2(p[1] + v[1] * t - c[1], p[0] + v[0] * t - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [
            [round(c[0] + r2 * math.cos(a0 + d * k / n), 3), round(c[1] + r2 * math.sin(a0 + d * k / n), 3)] for k in range(n + 1)
        ]
    return out


def ring_pts(cx, cy, r, n=24):
    return [
        [round(cx + r * math.cos(2 * math.pi * k / n), 3), round(cy + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
    ]


def rrect(cx, cy, w, h, r, n=4):
    return fillet([[cx - w / 2, cy - h / 2], [cx + w / 2, cy - h / 2], [cx + w / 2, cy + h / 2], [cx - w / 2, cy + h / 2]], r, n)


def T_(x, yd, h):
    """a place of the maker's straight render (x, y_d as read) at h mm above the panel (minus: below): takes out the perspective of
    its camera (3780 mm above 133.7, 84.0) -> x, y_d on the panel, square under the point"""
    return 133.7 + (x - 133.7) * (1 - h / 3780), 84.0 + (yd - 84.0) * (1 - h / 3780)


def W_(x, yd, h):
    """the same place in the axes of the packet: x, y in plan and z above the desk"""
    a, b = T_(x, yd, h)
    return round(a, 3), round(0.395 + 0.997564 * b + 0.069756 * h, 3), round(52.3624 - 0.069756 * b + 0.997564 * h, 3)


def level_h(yd, z):
    """how far below the panel (minus) a level face at z above the desk lies at y_d"""
    return (z - 52.3624 + 0.069756 * yd) / 0.997564


def Box(x0, x1, y0, y1, src="TOP", plan=True):
    """the box round a printed word, for P.text: y read square onto the panel (turned into plan), or z on a wall (plan=False)"""
    a, b = (Y(y0), Y(y1)) if plan else (y0, y1)
    d = dict(x0=x0, y0=a, x1=x1, y1=b, x=(x0 + x1) / 2, y=(a + b) / 2, w=x1 - x0, h=round(y1 - y0, 2))
    return Shape(d, src, "photo", 0.1, "letters")


# ---------------------------------------------------------------- 3. BODY
W, D = pub(267.4, "SPEC"), e_(169.37, "rear edge of the end cheeks to the front, without the cable hook")
H = e_(48.29, "top edge of the rear flap of the sheet cover, where the slope begins (the ridge 5 mm further in is 52.04)")
FOOT = e_(2.48, "underside of the chassis above the desk")
SLOPE = [(0, 48.29), (4.97, 52.04), (152.23, 41.75), (169.37, 36.51)]
P.slope(
    SLOPE,
    "END",
    tol=0.1,
    note="side view of the sheet cover the controls stand on: [y, z], y in plan from the rear edge, z above the desk. "
    "A short rise at the rear edge (the fold), then 4.0 degrees down toward the player over 147 mm, then 17 degrees over the front bevel",
)
Zt = lambda y: 52.39 - 0.0699 * y  # the 4 degree run
P.identity = dict(
    brand="Pioneer DJ",
    model="TORAIZ AS-1",
    type_no="TAS-1",
    maker="Pioneer DJ Corporation with Dave Smith Instruments",
    category="synthesizer (controller)",
    kind="monophonic analog synthesizer",
    decks=0,
    mixer_channels=0,
    year_released=pub(2017, "SPEC"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=t_(0.6, "corner of the end cheeks seen from above, nearly sharp", 0.3),
    published=dict(width_mm=W, depth_mm=pub(177.7, "SPEC"), height_mm=pub(68.6, "SPEC"), weight_kg=pub(1.4, "SPEC")),
    measured=dict(
        height_over_knobs_mm=e_(68.65, "desk to the top of the rear knobs"),
        depth_with_hook_mm=e_(177.6, "front to the rear face of the cable hook"),
        cover_ridge_above_desk_mm=e_(52.04, "highest line of the cover, 5 mm from the rear edge"),
        cheek_ridge_above_desk_mm=e_(52.79, "highest line of the end cheeks"),
        front_edge_above_desk_mm=e_(36.51, "front edge of the top"),
        front_face_foot_mm=e_(19.95, "lower edge of the front face above the desk"),
    ),
    feet=dict(
        count=5, size_mm=[10.6, 10.6], centres_mm=[[43.1, 12.9], [172.1, 12.9], [250.7, 11.9], [18.8, 126.0], [248.6, 126.1]]
    ),
    engine=dict(
        body_color="#19191a",
        face_color="#1a1a1b",
        top_color="#19191a",
        legend_color="#dadada",
        top_roughness=0.5,
        top_metalness=0.0,
        profile_yz=[
            [0, 48.29],
            [4.97, 52.04],
            [152.23, 41.75],
            [169.37, 36.51],
            [169.37, 19.48],
            [132.4, 1.43],
            [2.67, 1.43],
            [0, 4.0],
        ],
        cheeks=dict(w=6.0, color="#2a2a2b"),
    ),
)

# ---------------------------------------------------------------- 4. PIECES OF THE CASE
BLACK, SHEET, PLASTIC = (
    "#19191a",
    "speckled matt black paint, fine silver-grey grain (#717171 in the glare, #141414 in the shade)",
    "#2a2a2b",
)
T_SHEET = est(1.0, "usual sheet of such a cover; its cut edge is about 1 mm wide at the display and at the front lip", 0.3)
CW = t_(255.3, "between the end cheeks, x 6.05 to 261.35")
# chassis: bent sheet, here as a closed block with a pocket; outline [y, z] from the desk
CH = [
    [1.95, 2.48],
    [1.95, 47.4],
    [5.3, 50.0],
    [152.1, 39.7],
    [167.5, 35.0],
    [167.5, 20.8],
    [157.4, 15.9],
    [157.6, 14.53],
    [132.9, 2.48],
]
P.part(
    "chassis",
    "Chassis (bottom, rear wall and lower front slope in one bent sheet)",
    "chassis",
    dict(
        w=t_(255.2, "between the end cheeks", 0.2),
        d=e_(165.55, "rear wall to the inside of the front face", 0.5),
        h=e_(47.52, "underside to the fold behind the rear flap", 0.5),
    ),
    look=dict(type="chassis"),
    dims=dict(
        wall=T_SHEET,
        rear_wall_y=e_(1.95, "outer face of the rear wall in plan", 0.3),
        slope_begins_y=b_(132.9, "bend between the flat bottom and the front slope"),
        slope_ends_y=b_(157.6, "front edge of the chassis, 1 mm before the lip of the cover"),
        slope_deg=e_(26.0, "same angle as the end cheek", 0.5),
        pocket_w=est(253, "inside between the side walls", 1.0),
        pocket_d=est(163, "inside, rear wall to front", 2.0),
        pocket_depth=est(30, "only to make the block hollow under the panel", 10.0),
        pocket_y0=est(3.0, "behind the rear wall", 1.0),
    ),
    profile=dict(
        side=CH,
        c="photo",
        src="END+BELOW",
        tol=0.6,
        base="the desk",
        note="closed outline for the block; the real piece is a 1 mm sheet that follows this line on three sides",
    ),
    material="painted steel sheet (est, part number DNA = metal)",
    colour="#1b1c1e",
    finish="smooth matt black paint, finer than the cover",
    detail=[
        "Six silver press-in studs (standoffs of the main board) show from below as flush discs, dia 7.0, with a threaded hole.",
        "Bottom print in grey: maker logo zone x 192 to 245, y 25 to 39 (leave blank); type words x 208 to 245, y 38 to 67; approval marks x 185 to 205, y 49 to 77; address block x 122 to 181, y 27 to 89 with four thin lines; white label (serial number) x 194 to 245, y 68 to 89.",
        "The rear wall carries all sockets; its upper part lies behind the rear flap of the cover.",
    ],
    printed=dict(
        where="underside",
        colour="#b9bcbf",
        zones=[
            dict(what="maker logo, leave blank", x=[191.7, 245.3], y=[24.7, 38.9]),
            dict(what="ANALOG SYNTHESIZER / SYNTHETISEUR ANALOGIQUE", x=[210.8, 245.1], y=[38.1, 46.6], letters_mm=2.4),
            dict(what="MODEL TAS-1 / MODELE TAS-1", x=[188.2, 206.1], y=[38.3, 46.0], letters_mm=2.4),
            dict(what="5 V DC sign 1500 mA", x=[227.3, 244.8], y=[47.2, 51.0]),
            dict(what="MADE IN MALAYSIA / FABRIQUE EN MALAISIE", x=[218.5, 244.8], y=[51.7, 58.9]),
            dict(what="DESIGNED BY PIONEER DJ IN JAPAN / CONCU PAR PIONEER DJ AU JAPON", x=[207.9, 244.8], y=[59.4, 67.0]),
            dict(what="approval marks (bin, CE, RCM, FCC, EAC)", x=[185.0, 204.8], y=[49.4, 77.4]),
            dict(what="white label with bar code and serial number", x=[194.4, 244.8], y=[67.6, 89.3]),
            dict(
                what="maker's addresses and radio notes, four thin lines at y 46.5, 65.5, 70.2 and 88",
                x=[122.4, 180.7],
                y=[26.6, 89.2],
            ),
        ],
    ),
    maker_part="DNA1470",
    refs=[
        ("BELOW", "bottom, front slope, studs, screws, print"),
        ("CASE", "the bent sheet on its own, No. 2"),
        ("RREAR", "rear wall"),
        ("END", "heights"),
    ],
    build=[
        "Bend one 1 mm sheet: rear wall, flat bottom 131 mm deep, front slope 26 degrees up over 25 mm.",
        "Or use the closed outline and cut a pocket from above.",
        "Cut the rear openings for sockets, guard and lock slot.",
        "Put the six flush discs and the bottom print on the underside.",
    ],
    unknown=["sheet thickness", "inside ribs and side walls (only drawn in the exploded view)"],
)
P.part(
    "stud",
    "Press-in stud of the main board, flush in the bottom",
    "other",
    dict(dia=b_(7.0, "silver disc seen from below", 0.4), h=est(0.2, "flush; drawn 0.2 mm proud so that it shows", 0.2)),
    look=dict(type="other"),
    dims=dict(
        hole_dia=b_(2.6, "threaded hole in the middle", 0.6), length_inside=drw(9, "CASE", "height of the standoffs inside", 3)
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[7.0, 0.2]), dict(cyl=[2.6, 0.02], at=[0, 0, 0.2], colour="#3a3a3a")],
        c="photo",
        src="BELOW",
        tol=0.4,
    ),
    material="zinc plated steel (est)",
    colour="#b9b4b2",
    finish="bare metal",
    refs=[("BELOW", "six discs in the flat bottom"), ("CASE", "the standoffs inside the chassis")],
    build=["Disc dia 7, flush with the underside, a dark hole in the middle."],
    unknown=["thread"],
)

# end cheeks: outline [y, z] from the desk
CK = [[0, 49.21], [4.747, 52.793], [152.369, 42.474], [169.37, 37.27], [169.37, 19.475], [132.4, 1.43], [0, 1.43]]
CKF = fillet(CK, [0.8, 1.2, 3.0, 1.2, 2.4, 14.0, 3.8], 5)
ym, z0 = 169.37 / 2, 1.3
own = [[round(y - ym, 3), round(z - z0, 3)] for y, z in CKF]
low = [[round(y - ym, 3), round(z - z0 - (0.38 if z > 30 else 0), 3)] for y, z in CKF]
CUTS = [
    dict(cyl=[7.1, 3.4], at=[-3.0, round(y - ym, 2), round(z - z0, 2)], axis=[1, 0, 0], cut=True)
    for y, z in ((26.86, 26.52), (129.78, 26.49))
]
RIMS = [
    dict(rz=[[0, 0], [4.1, 0], [3.55, 0.55], [0, 0.55]], at=[-3.02, round(y - ym, 2), round(z - z0, 2)], axis=[1, 0, 0], cut=True)
    for y, z in ((26.86, 26.52), (129.78, 26.49))
]
EDGE = dict(pts=[[-3.0, 9.69 - z0], [-0.17, 1.43 - z0], [3.1, 1.43 - z0], [3.1, 60], [-3.0, 60]], d=400)
P.part(
    "cheek",
    "End cheek",
    "panel",
    dict(w=r_(6.0, "thickness at the rear"), d=D, h=e_(51.49, "z 1.3 to 52.79")),
    look=dict(type="panel"),
    dims=dict(
        top_above_cover=e_(0.73, "the cheek stands this much higher than the cover"),
        chamfer=dict(from_z=e_(9.69, "chamfer line on the outer face"), inward=r_(2.83, "chamfer, at the bottom")),
        screw_hole_dia=e_(7.1, "sunk hole"),
        screw_hole_rim_dia=e_(8.2, "chamfer round the hole"),
        screw_hole_depth=photo(
            3.4,
            "RLEFT+RRIGHT+REND",
            "seat of the screw: glints of its cross slot lie 1.3 to 1.6 mm below the cheek face in three real photos, plus the head of 1.97 mm",
            0.5,
        ),
        lettering_zone=dict(
            y0=e_(47.2, "sunk maker lettering"),
            y1=e_(106.9, "sunk maker lettering"),
            z0=e_(22.1, "sunk maker lettering"),
            z1=e_(30.7, "sunk maker lettering"),
        ),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=own, d=5.6, turn=90, at=[0.2, 0, 0], within=EDGE),
            dict(pts=low, d=0.45, turn=90, at=[-2.775, 0, 0], within=EDGE),
        ]
        + RIMS
        + CUTS
        + [dict(box=[1.85, 129.0, 1.17], at=[3.9, 65.5 - ym, 0.0])],
        c="photo",
        src="END+REAR",
        tol=0.15,
        base="lowest edge of the cheek, 1.3 mm above the desk",
        outline_yz=[[round(y, 2), round(z, 2)] for y, z in CKF],
        note="left cheek; the right one is its mirror image. y toward the player, from the middle of the 169.37 mm",
    ),
    material="moulded plastic, ribbed inside (exploded view)",
    colour=PLASTIC,
    finish="fine matt grain, a shade lighter and greyer than the cover",
    detail=[
        "Outer lower edge chamfered from z 9.7 to the bottom, 2.8 mm inward, all along; at the front the chamfer runs out into the 26 degree slope.",
        "A ledge 1.7 mm wide and 1.2 mm thick reaches under the chassis along the flat bottom.",
        "Maker lettering sunk about 0.3 mm (est) into the outer face of both cheeks: leave the zone blank.",
        "Two sunk screw holes, one screw in each.",
    ],
    maker_part="DNK6675 (left), DNK6676 (right)",
    refs=[
        ("END", "outline, holes, chamfer line"),
        ("CASE", "both cheeks on their own, No. 14 and 15, ribs inside"),
        ("RRIGHT", "right cheek of a real unit"),
        ("RLEFT", "left cheek of a real unit"),
        ("RREAR", "thickness and chamfer from behind"),
    ],
    build=[
        "Pull the outline 6 mm thick, corners rounded as given.",
        "Cut the lower outer chamfer.",
        "Bore the two sunk holes with their rims.",
        "Add the ledge under the chassis.",
        "Mirror it for the right side.",
    ],
    unknown=["depth of the sunk lettering", "wall thickness and ribs inside"],
)
P.part(
    "top_cover",
    "Top cover, sheet of the panel assembly",
    "plate",
    dict(w=CW, d=e_(167.72, "y 0.95 to 168.67", 0.2), h=T_SHEET),
    look=dict(type="plate"),
    dims=dict(
        lean_deg=e_(4.0, "fit through the whole edge, rms 0.002 mm", 0.03),
        front_bevel_deg=e_(17.0, "last 17 mm", 0.3),
        ridge_z=e_(52.04, "highest line, y 4.97"),
        fold_radius=e_(1.8, "rounding at the rear ridge", 0.5),
    ),
    material="painted steel or aluminium sheet (est; it is bent in one piece with the rear flap, the front face and the lip below)",
    colour=BLACK,
    finish=SHEET,
    detail=[
        "One bent sheet in reality: rear flap, short rise, 4 degree panel, 17 degree front bevel, front face, lip on the lower slope. Here it is three pieces (top cover, rear flap, front face with lip) that touch without a gap.",
        "White print directly on the paint.",
    ],
    maker_part="DEA1070 (panel assembly, sheet with the moulded inner frame)",
    refs=[
        ("TOP", "outline, openings, print"),
        ("END", "bend line"),
        ("PANEL", "the panel from below, No. 20"),
        ("RTOP", "finish on a real unit"),
    ],
    build=[
        "Sheet 255.3 x 167.7 mm, bent along the side line of the top.",
        "Cut the openings: 9 keys and frames, slider frame, keyboard frame, display, 11 shafts.",
        "Speckled fine grain in the paint.",
    ],
    unknown=["sheet thickness and metal"],
)
fx, fz = 133.75, 42.0
FL = [
    [6.1, 48.1],
    [261.4, 48.1],
    [261.4, 36.9],
    [75.2, 36.9],
    [75.2, 34.93],
    [68.0, 34.93],
    [68.0, 40.88],
    [62.4, 40.88],
    [62.4, 34.93],
    [55.2, 34.93],
    [55.2, 36.9],
    [6.1, 36.9],
]
P.part(
    "rear_flap",
    "Rear flap of the cover sheet",
    "panel",
    dict(w=r_(255.3, "x 6.1 to 261.4"), hgt=r_(13.2, "z 34.9 (tongue) to the fold", 0.2), h=T_SHEET),
    look=dict(type="panel"),
    dims=dict(
        lower_edge_z=r_(36.9, "straight lower edge"),
        tongue_x0=r_(55.2, "tongue under the hook"),
        tongue_x1=r_(75.2, "tongue under the hook"),
        tongue_z=r_(34.93, "lower end of the tongue"),
        notch_x0=r_(62.4, "notch for the hook"),
        notch_x1=r_(68.0, "notch for the hook"),
        notch_z=r_(40.88, "upper end of the notch"),
        corner_r=r_(0.9, "lower outer corners", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=fillet(
                    [[round(-(x - fx), 2), round(-(z - fz), 2)] for x, z in FL],
                    [0, 0, 0.9, 0.4, 0.4, 0.3, 0.3, 0.3, 0.3, 0.4, 0.4, 0.9],
                ),
                h=1.0,
            )
        ],
        c="photo",
        src="REAR",
        tol=0.12,
        base="inner face of the flap, on the rear wall",
    ),
    material="same sheet as the top cover",
    colour=BLACK,
    finish=SHEET + "; on the rear it looks browner and rougher than the smooth chassis below it",
    maker_part="DEA1070",
    refs=[
        ("REAR", "outline and three screws"),
        ("RREAR", "real unit: different grain of flap and chassis"),
        ("CASE", "flap in the exploded view"),
    ],
    build=["Sheet 1 mm, outer face 1 mm behind the chassis wall.", "Tongue and notch under the cable hook."],
    unknown=[],
)
LIP = [[168.67, 35.8], [168.67, 19.93], [158.7, 15.07], [158.26, 15.97], [167.67, 20.56], [167.67, 35.8]]
ly, lz = 163.5, 15.07
slope_n = [0, 0.4384, -0.8988]
holes = [
    dict(cyl=[1.5, 4.0], at=[round(x - 133.7, 2), round(159.9 - ly, 2), round(15.65 + 1.8 - lz, 2)], axis=slope_n, cut=True)
    for x in (59.7, 72.4, 122.4, 135.6, 169.1, 181.9, 209.9, 222.9)
]
P.part(
    "front_face",
    "Front face and lower lip of the cover sheet",
    "panel",
    dict(w=CW, d=e_(10.4, "lip and face from above"), h=e_(20.73, "z 15.07 to 35.8", 0.3)),
    look=dict(type="panel"),
    dims=dict(
        face_y=e_(168.67, "front face in plan, 0.7 behind the front of the cheeks", 0.2),
        face_z0=e_(19.95, "lower edge", 0.2),
        face_z1=e_(36.7, "upper edge under the bevel", 0.2),
        lip_len=b_(11.1, "along the slope"),
        relief_hole_dia=b_(1.5, "eight small round notches at the rear edge of the lip", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=fillet([[round(y - ly, 2), round(z - lz, 2)] for y, z in LIP], [0, 1.4, 0, 0, 0.5, 0]), d=255.3, turn=90)
        ]
        + holes,
        c="photo",
        src="END+BELOW",
        tol=0.4,
        base="rear edge of the lip, 15.07 mm above the desk",
    ),
    material="same sheet as the top cover",
    colour=BLACK,
    finish=SHEET,
    maker_part="DEA1070",
    detail=[
        "The lip lies on the same 26 degree line as the front slope of the chassis, about 1 mm of dark gap between them.",
        "Beside each of its four screws the lip has two small round relief notches, 13 mm apart, where a tab runs under the chassis.",
    ],
    refs=[
        ("BELOW", "lip, four screws, relief notches"),
        ("CASE", "front lip with its screws, No. 18"),
        ("FRONTUP", "front face"),
        ("LOWLEFT", "front face of a real unit"),
    ],
    build=["Bend the sheet down at the front bevel, then back under at 26 degrees.", "Notch the rear edge of the lip."],
    unknown=["tabs that run under the chassis"],
)
# feet
P.part(
    "foot",
    "Rubber foot, square with a round bump",
    "foot",
    dict(w=r_(10.6, "flange", 0.2), d=e_(10.6, "flange", 0.2), h=FOOT),
    look=dict(type="foot"),
    dims=dict(
        body_top=r_(9.85, "body under the flange"),
        body_foot=r_(9.1, "body at its lower edge"),
        dome_dia=r_(5.3, "round bump", 0.2),
        dome_h=e_(0.49, "round bump"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [1.5, 0.06], [2.2, 0.25], [2.65, 0.49], [0, 0.49]]),
            dict(inset=[[0.75, 0.49], [0.38, 1.47], [0, 1.47], [0, 2.48]], w=10.6, d=10.6, r=0.3),
        ],
        c="photo",
        src="END+REAR",
        tol=0.1,
        base="the desk",
    ),
    material="black rubber, self-adhesive",
    colour="#101011",
    finish="matt",
    maker_part="VEB1349",
    refs=[("END", "side view"), ("BELOW", "four of the five feet"), ("SP_FOOT", "the foot on its own")],
    build=["Square plate, sides leaning in, a shallow round bump in the middle of the underside."],
    unknown=[
        "whether the middle is a bump or a dimple on older stock: the maker's render shows a bump, the spare part picture is not clear"
    ],
)
P.part(
    "foot_flat",
    "Flat square foot (rear right)",
    "foot",
    dict(
        w=b_(10.6, "read 10.3 to 11.0", 0.5),
        d=b_(10.9, "read 11.0", 0.5),
        h=est(2.0, "a little lower than the others: no round bump on it", 0.5),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[0.15, 0], [0, 0.3], [0, 2.0]], w=10.6, d=10.9, r=0.3)],
        c="photo",
        src="BELOW",
        tol=0.6,
        base="its underside",
    ),
    material="black rubber or felt sheet, self-adhesive (est)",
    colour="#141415",
    finish="matt, plain",
    maker_part="DEB2056",
    refs=[("BELOW", "the fifth foot, plain and flat"), ("CASE", "No. 4, rear right")],
    build=["Plain square pad."],
    unknown=["thickness"],
)
P.part(
    "screw_flat",
    "Flat black screw of the front slope and lip",
    "screw",
    dict(dia=b_(5.7, "read 5.3 to 6.2 on three screws", 0.5), h=photo(0.9, "SP_SCREW", "head height against its diameter", 0.3)),
    look=dict(type="other"),
    dims=dict(
        cross_w=photo(0.9, "SP_SCREW", "cross slot", 0.3),
        cross_len=photo(3.0, "SP_SCREW", "cross slot", 0.4),
        length=photo(8.0, "SP_SCREW", "below the head", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.85, 0], [2.85, 0.3], [2.3, 0.75], [0, 0.9]]),
            dict(box=[3.0, 0.8, 1.2], at=[0, 0, 0.35], cut=True),
            dict(box=[0.8, 3.0, 1.2], at=[0, 0, 0.35], cut=True),
        ],
        c="photo",
        src="SP_SCREW",
        tol=0.4,
        base="underside of the head",
    ),
    material="blackened steel",
    colour="#1c1c1e",
    finish="matt black",
    maker_part="DBA1290",
    refs=[("SP_SCREW", "the screw on its own"), ("BELOW", "all eight in place"), ("CASE", "No. 18")],
    build=["Very flat domed head with a cross slot."],
)
P.part(
    "screw_bbt",
    "Black pan head screw",
    "screw",
    dict(dia=r_(6.19, "head"), h=e_(1.97, "crown above the sheet")),
    look=dict(type="other"),
    dims=dict(rim_h=e_(1.40, "straight part of the head"), cross_w=r_(0.7, "cross slot"), cross_len=r_(3.6, "cross slot")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.95, 0], [3.095, 0.2], [3.095, 1.0], [2.8, 1.45], [2.0, 1.8], [0, 1.97]]),
            dict(box=[3.6, 0.7, 2.0], at=[0, 0, 0.7], cut=True),
            dict(box=[0.7, 3.6, 2.0], at=[0, 0, 0.7], cut=True),
        ],
        c="photo",
        src="REAR+END",
        tol=0.1,
        base="underside of the head",
    ),
    material="blackened steel",
    colour="#2b2b2d",
    finish="satin black, a silver glint on the edge",
    maker_part="BBT30P060FTB",
    refs=[("RREAR", "six of them on the rear"), ("END", "side view and in the end cheek"), ("CASE", "No. 17")],
    build=["Turned head, cross recess."],
)

# ---------------------------------------------------------------- 5. KNOBS
FLUTE = lambda a: dict(
    cyl=[2.57, 18.5],
    at=[round(8.26 * math.sin(math.radians(a)), 3), round(-8.26 * math.cos(math.radians(a)), 3), 1.0],
    axis=[
        round(-math.sin(math.radians(3.03)) * math.sin(math.radians(a)), 5),
        round(math.sin(math.radians(3.03)) * math.cos(math.radians(a)), 5),
        round(math.cos(math.radians(3.03)), 5),
    ],
    cut=True,
)
KRZ = [[0, 1.45], [7.18, 1.45], [6.365, 16.85], [6.1, 17.35], [5.53, 17.85], [4.98, 17.85], [4.98, 17.4], [0, 17.4]]
NOSE = [[0, 1.45], [7.73, 1.45], [6.93, 16.85], [6.65, 17.4], [6.1, 17.85], [0, 17.85]]
KDIMS = dict(
    foot_dia=t_(14.36, "at the foot, without the pointer", 0.12),
    top_dia=t_(12.73, "at the start of the rounded rim", 0.12),
    rim_dia=t_(11.06, "flat rim", 0.2),
    underside_above_panel=r_(1.45, "gap under the knob", 0.2),
    recess_dia=t_(9.96, "round recess for the disc"),
    flute_dia=t_(2.57, "round flute", 0.2),
    flute_depth=t_(0.48, "deepest place of a flute at the foot", 0.12),
    draft_deg=r_(3.03, "each side leans in", 0.2),
)
KW = dict(
    material="moulded plastic (est ABS) with a soft satin skin",
    colour="#1b1b1c",
    finish="satin black",
    mount="push fit on a 6 mm shaft with a flat (exploded view and panel board)",
)
P.part(
    "knob_plain",
    "Knob without pointer",
    "knob",
    dict(
        dia=t_(14.36, "at the foot", 0.12),
        h=r_(17.85, "rim above the panel", 0.15),
        top_dia=t_(12.73, "at the start of the rounded rim", 0.12),
    ),
    look=dict(type="encoder", cap_color="#0d0d0d", body_color="#1b1b1c"),
    dims=KDIMS,
    profile=dict(
        kind="solids",
        solids=[dict(rz=KRZ)] + [FLUTE(a) for a in range(0, 360, 18)],
        rz=KRZ,
        c="photo",
        src="REAR+TOP",
        tol=0.15,
        base="the panel under the knob",
    ),
    detail=[
        "20 round flutes, one every 18 degrees, over the full height, running out in the rounded rim.",
        "Round recess in the top that holds a glued disc.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        endless=True,
        note="PROGRAM, PARAM, VALUE, LFO FREQ and CLOCK are encoders with a push switch below (service parts list, DSX1131)",
    ),
    maker_part="DAA1376",
    refs=[
        ("REAR", "side view"),
        ("TOP", "flutes and top"),
        ("KNOBS", "real unit from close up"),
        ("CASE", "No. 5, five of them"),
        ("RRIGHT", "real unit"),
    ],
    build=[
        "Turn the outline.",
        "Cut 20 flutes, dia 2.57, leaning 3 degrees with the side.",
        "Recess dia 9.96 in the top for the disc.",
    ],
    unknown=["inside: sleeve and spring"],
    **KW,
)
P.part(
    "knob_pointer",
    "Knob with nose and white line",
    "knob",
    dict(
        dia=t_(14.36, "at the foot, 14.91 over the nose", 0.12),
        h=r_(17.85, "rim above the panel", 0.15),
        top_dia=t_(12.73, "at the start of the rounded rim", 0.12),
    ),
    look=dict(type="knob", style="pointer", cap_color="#e2e2e2", body_color="#1b1b1c"),
    dims=dict(
        KDIMS,
        nose_r=t_(7.73, "nose from the middle, at the foot", 0.12),
        nose_w=t_(3.5, "nose where it leaves the round side", 0.3),
        pointer_w=t_(1.35, "white line", 0.08),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=KRZ)]
        + [FLUTE(a) for a in range(36, 325, 18)]
        + [
            dict(
                xy=[[-2.2, -5.3], [-1.75, -6.95], [-0.85, -7.73], [0.85, -7.73], [1.75, -6.95], [2.2, -5.3]],
                h=16.4,
                at=[0, 0, 1.45],
                within=dict(rz=NOSE),
            ),
            dict(
                box=[1.35, 2.85, 16.43],
                at=[0, -6.4, 1.45],
                colour="#ececea",
                within=dict(rz=[[q[0] + 0.03 if q[0] else 0, q[1] + (0.03 if q[1] > 17 else 0)] for q in NOSE]),
            ),
        ],
        rz=KRZ,
        c="photo",
        src="REAR+TOP",
        tol=0.15,
        base="the panel under the knob",
    ),
    detail=[
        "17 round flutes, one every 18 degrees, none within 36 degrees of the pointer.",
        "A low nose runs down the side; a white line 1.35 mm wide starts at the disc, crosses the rim and runs down the nose to the foot.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=t_(300, "end dashes of the scales at 210 and 150 degrees", 4)),
    maker_part="DAA1377",
    refs=[
        ("REAR", "side view with the white line"),
        ("TOP", "flutes, nose and top"),
        ("SP_KNOB", "the knob on its own"),
        ("CASE", "No. 6, six of them"),
        ("RLEFT", "real unit"),
    ],
    build=["As the plain knob, 17 flutes.", "Add the nose, then the white line on it."],
    unknown=["inside: sleeve and spring"],
    **KW,
)
DISC = dict(
    kind="revolve",
    rz=[[0, 0], [4.9, 0], [4.9, 0.3], [4.8, 0.4], [0, 0.4]],
    c="photo",
    src="TOP",
    tol=0.15,
    base="floor of the recess in the knob",
)
P.part(
    "disc_silver",
    "Silver disc in the knob top",
    "label",
    dict(dia=t_(9.8, "disc in the 9.96 recess"), h=est(0.4, "thin sheet, its face lies just below the rim", 0.2)),
    look=dict(type="label"),
    profile=DISC,
    material="aluminium sheet, turned",
    colour="#e2e2e2",
    finish="spun metal: fine circles that show two bright fans",
    maker_part="DAH3136",
    refs=[("TOP", "seen from above"), ("KNOBS", "real unit"), ("CASE", "No. 8")],
    build=["Thin disc, circular brushing (anisotropic)."],
)
P.part(
    "disc_dark",
    "Dark disc in the knob top",
    "label",
    dict(dia=t_(9.8, "disc in the 9.96 recess"), h=est(0.4, "thin sheet, its face lies just below the rim", 0.2)),
    look=dict(type="label"),
    profile=DISC,
    material="aluminium sheet, turned, black anodised (est)",
    colour="#141414",
    finish="spun metal, dark, fine circles",
    maker_part="DAH3137",
    refs=[("TOP", "seen from above"), ("RTOP", "real unit"), ("CASE", "No. 9")],
    build=["Thin disc, circular brushing (anisotropic), black."],
)
P.part(
    "shaft",
    "Shaft of the pot or encoder in its panel hole",
    "other",
    dict(
        dia=r_(5.8, "seen in the gap under the knobs", 0.3),
        h=r_(1.5, "gap between panel and knob; the shaft goes on up into the knob", 0.2),
    ),
    look=dict(type="other"),
    dims=dict(opening_dia=drw(9.4, "CASE", "hole in the panel round the shaft, against the 6 mm shaft", 1.2)),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[5.8, 14.0], at=[0, 0, -3.0]), dict(cyl=[9.2, 0.5], at=[0, 0, -3.0], colour="#101011")],
        c="photo",
        src="REAR",
        tol=0.3,
        base="the panel",
    ),
    material="metal shaft with a flat (exploded view)",
    colour="#3a3a3c",
    finish="dark, in the shadow of the knob",
    refs=[("CASE", "bare shafts and their holes"), ("BOARD", "all eleven shafts on the panel board")],
    build=["Post dia 6 in a hole dia 9.4, hidden by the knob but for a 1.5 mm gap."],
    unknown=["exact length above the panel"],
)

# ---------------------------------------------------------------- 6. KEYS
RED, REDL, GREEN, GREENL, FROST = "#ff5252", "#ff7575", "#12e35c", "#17ff6f", "#b9beb8"
KEYH, KWIN = 1.50, 0.03  # top of the frosted cap, thickness of the black window on it: together 1.53


def key(side, sign=None, glow=0.55):
    s = [
        dict(inset=[[0, -2.4], [0, 0], [0.1, 1.08], [0.6, KEYH]], w=13.1, d=6.45, r=0.8, colour=side, glow=glow),
        dict(inset=[[0, 0], [0, KWIN]], w=11.13, d=4.43, r=0.35, at=[0, 0, KEYH], colour="#050506"),
    ]
    return dict(kind="solids", solids=s + (sign or []), c="photo", src="ANGLE+FRONTUP+END+TOP", tol=0.08, base="the panel")


KD = dict(
    window_w=t_(11.13, "black window"),
    window_d=t_(4.43, "black window"),
    side_h=e_(1.08, "to the bevel"),
    bevel=e_(0.5, "bevel round the top"),
)
OPEN = dict(
    opening_w=t_(14.25, "opening in the sheet"),
    opening_d=t_(7.55, "opening in the sheet"),
    opening_corner_r=t_(1.0, "opening", 0.3),
)
SZ = dict(
    w=t_(13.1, "cap"),
    d=t_(6.45, "cap"),
    h=photo(
        1.53,
        "ANGLE+FRONTUP",
        "window above the panel: worked out from two solved pictures, 1.34 to 1.70 on eleven keys, mean 1.52; the side view reads 1.58",
        0.08,
    ),
)
KEYW = dict(
    material="frosted translucent plastic cap, black film window on top",
    motion=dict(kind="press", axis="z", travel_mm=est(0.3, "a tact switch (DSG1079) under the cap", 0.2)),
    finish="unlit: frosted light grey sides, dark grey signs on black; lit: sides and sign glow",
    mount="cap clipped into the moulded inner frame, tact switch DSG1079 and LEDs on the panel board below",
)
K_ = lambda color: dict(type="button", style="framed", light=color, cap_color="#050506")
P.part(
    "key_red",
    "Lit key, black window with light letters",
    "button",
    SZ,
    dims=dict(KD, **OPEN),
    look=K_(RED),
    profile=key(RED),
    colour=FROST,
    light=dict(colour=RED, where="sides and letters, red when on"),
    detail=["GLOBAL, FX ON, DOWN, UP, HOLD, ARP and TAP: the same cap with another sign."],
    maker_part="DAC3264 (DOWN, UP), DAC3266 (HOLD, ARP), DAC3267 (FX, TAP), DAC3268 (GLOBAL), read from their places in the exploded view",
    refs=[
        ("TOP", "plan, signs"),
        ("END", "height and bevel"),
        ("CKEYS", "cap at an angle, lit"),
        ("RLEFT", "real unit, unlit"),
        ("PANEL", "caps with their guides, No. 15 to 19"),
    ],
    build=["Cap 13.1 x 6.45 with a bevelled top.", "Black window with a clear sign.", "Glow from inside."],
    unknown=["guides below the panel"],
    **KEYW,
)
P.part(
    "key_shift",
    "SHIFT key, light field with dark letters",
    "button",
    SZ,
    dims=dict(KD, field_w=t_(9.43, "light field"), field_d=t_(3.31, "light field"), **OPEN),
    look=K_(RED),
    profile=key(
        RED, [dict(box=[9.43, 3.31, 0.02], at=[0, round((19.55 + 22.86) / 2 - 21.18, 2), KEYH + KWIN], colour=REDL, glow=0.9)]
    ),
    colour=FROST,
    light=dict(colour=RED, where="sides and field, red while SHIFT is held"),
    maker_part="DAC3268",
    refs=[("TOP", "plan, sign"), ("END", "height and bevel"), ("RTOP", "real unit, unlit"), ("PANEL", "No. 19")],
    build=["As the other keys, with a light field and dark letters in the window."],
    unknown=["guides below the panel"],
    **KEYW,
)
P.part(
    "key_latch",
    "LATCH key in the slider frame",
    "button",
    SZ,
    dims=dict(KD, hole_w=t_(14.0, "opening in the slider frame"), hole_d=t_(7.35, "opening in the slider frame")),
    look=K_(RED),
    profile=key(RED),
    colour=FROST,
    light=dict(colour=RED, where="sides and letters, red when on"),
    maker_part="DAC3268",
    refs=[("TOP", "plan, sign"), ("END", "height"), ("RLEFT", "real unit, unlit"), ("PANEL", "No. 19")],
    build=["As the other keys; it stands in the flat field of the slider frame."],
    unknown=["guides below the panel"],
    **KEYW,
)
P.part(
    "key_rec",
    "Sequencer record key",
    "button",
    SZ,
    dims=dict(KD, sign_dia=t_(2.37, "round dot")),
    look=K_(RED),
    profile=key(
        RED,
        [dict(cyl=[2.37, 0.02], at=[round(114.845 - 114.76, 2), round(85.875 - 85.80, 2), KEYH + KWIN], colour=REDL, glow=0.9)],
    ),
    colour=FROST,
    light=dict(colour=RED, where="sides and dot, red while recording"),
    maker_part="DAC3265",
    refs=[("TOP", "plan, sign"), ("CREC", "in its frame, lit"), ("RLEFT", "real unit, unlit"), ("PANEL", "No. 16")],
    build=["As the other keys, with a dot as the sign; it stands in a raised dark frame."],
    unknown=["guides below the panel"],
    **KEYW,
)
P.part(
    "key_play",
    "Sequencer play key",
    "button",
    SZ,
    dims=dict(KD, sign_w=t_(2.53, "triangle"), sign_h=t_(2.07, "triangle")),
    look=K_(GREEN),
    profile=key(
        GREEN,
        [
            dict(
                xy=[[137.79 - 138.74, 84.84 - 85.80], [140.32 - 138.74, 85.875 - 85.80], [137.79 - 138.74, 86.91 - 85.80]],
                h=0.02,
                at=[0, 0, KEYH + KWIN],
                colour=GREENL,
                glow=0.9,
            )
        ],
    ),
    colour=FROST,
    light=dict(colour=GREEN, where="sides and triangle, green while playing"),
    maker_part="DAC3265",
    refs=[("TOP", "plan, sign"), ("CREC", "in its frame, lit"), ("LOWLEFT", "real unit, lit green"), ("PANEL", "No. 16")],
    build=["As the other keys, with a triangle as the sign; it stands in a raised dark frame."],
    unknown=["guides below the panel"],
    **KEYW,
)
FRH = photo(0.15, "ANGLE+FRONTUP", "its flat top above the panel, worked out from two solved pictures", 0.1)
P.part(
    "key_frame",
    "Raised frame round the record and play keys",
    "bezel",
    dict(
        w=photo(16.0, "TOP+RTOP", "outer; render 15.90, real unit 16.13", 0.12),
        d=photo(9.25, "TOP+RTOP", "outer; render 9.26, real unit 9.24", 0.1),
        h=FRH,
    ),
    look=dict(type="label"),
    dims=dict(
        opening_w=photo(16.6, "RTOP", "opening in the sheet of the real unit; the maker's render has a narrower gap, 16.1", 0.2),
        opening_d=photo(9.98, "RTOP", "opening in the sheet of the real unit; the maker's render 9.45", 0.2),
        opening_corner_r=t_(1.6, "outer corners", 0.3),
        hole_w=t_(14.07, "opening for the key"),
        hole_d=t_(7.31, "opening for the key"),
        rim_w=t_(0.95, "left and right"),
        rim_d=t_(0.98, "rear and front"),
        bevel=est(0.25, "bright line round the outer edge in the maker's close-up", 0.15),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1.5], [0, -0.10], [0.25, 0.15]], w=16.0, d=9.25, r=1.6),
            dict(box=[14.07, 7.31, 5.0], r=1.0, at=[0, 0, -2.5], cut=True),
        ],
        c="photo",
        src="TOP+RTOP+ANGLE",
        tol=0.15,
        base="the panel",
    ),
    material="moulded plastic (part of the inner frame of the panel assembly)",
    colour="#1d1d1f",
    finish="glossy black on the real unit (it mirrors the lit key), bright line on the bevelled outer edge",
    maker_part="DEA1070",
    refs=[
        ("TOP", "plan"),
        ("CREC", "bevels at an angle"),
        ("RTOP", "real unit: glossy, a dark gap of 0.3 mm round it"),
        ("PANEL", "the inner frame it belongs to"),
    ],
    build=[
        "Ring 16.0 x 9.25 with a bevelled outer edge, let into the sheet, its top 0.15 mm above the paint.",
        "A dark gap of about 0.3 mm all round.",
    ],
    unknown=[],
)


# ---------------------------------------------------------------- 7. SLIDER, KEYBOARD, DISPLAY
def wall_frame(w, d, r, op, fl, dr, df, film=0.3, th=1.2, slices=24):
    """a frame with a sunk floor whose four sides lean: op, fl = [x0, y0, x1, y1] of the upper edge and of the floor, from the middle of the
    piece; dr, df = depth of the floor (top of the film) at its rear and front edge, square to the panel. Wall prisms give exact mitres.
    Where the depth changes from rear to front the two side walls are twisted faces: narrow slices of even depth stand for them.
    """
    lo = -max(dr, df) - film - th
    keep = dict(box=[w, d, 30], r=r, at=[0, 0, lo])
    dep = lambda y: dr + (df - dr) * (min(max(y, fl[1]), fl[3]) - fl[1]) / (fl[3] - fl[1])
    fore = lambda y_o, y_f, y_e, q: dict(
        pts=[[y_f, -q], [y_o, 0], [y_e, 0], [y_e, lo], [y_f + (y_f - y_o), lo]], d=w, turn=90, within=keep
    )
    out = [fore(op[1], fl[1], -d / 2, dr), fore(op[3], fl[3], d / 2, df)]
    cuts = (
        [-d / 2, d / 2]
        if abs(dr - df) < 0.01
        else [-d / 2] + [fl[1] + (fl[3] - fl[1]) * k / slices for k in range(slices + 1)] + [d / 2]
    )
    for i, (p, q) in enumerate(zip(cuts, cuts[1:])):
        m = dep((p + q) / 2)
        for x_o, x_f, x_e in ((op[0], fl[0], -w / 2), (op[2], fl[2], w / 2)):
            one = dict(
                pts=[[round(x_f, 3), round(-m, 3)], [round(x_o, 3), 0], [x_e, 0], [x_e, lo], [round(x_f + (x_f - x_o), 3), lo]],
                d=round(q - p, 4),
                at=[0, round((p + q) / 2, 4), 0],
            )
            if i in (0, len(cuts) - 2):
                one["within"] = keep
            out.append(one)
    under = lambda y: -(dr + (df - dr) * (y - fl[1]) / (fl[3] - fl[1])) - film
    return out + [
        dict(
            pts=[[fl[1] - 0.3, under(fl[1] - 0.3)], [fl[3] + 0.3, under(fl[3] + 0.3)], [fl[3] + 0.3, lo], [fl[1] - 0.3, lo]],
            d=w - 0.4,
            turn=90,
            within=keep,
        )
    ]


FILM = est(0.3, "printed sheet on the floor", 0.15)
SDEP = photo(
    1.36,
    "ANGLE+FRONTUP",
    "worked out from two solved pictures: the eight windows 1.34, the lower edges of the four sides 1.42",
    0.1,
)
KZ, KEMB = (
    42.19,
    0.15,
)  # printed faces of the pads above the desk (the floor is level); they stand so far above the film between them
FZ = KZ - KEMB
sx, sy = 26.48, 96.225
S_OP = [14.77 - sx, 65.17 - sy, 38.22 - sx, 146.50 - sy]
(ax, ay), (bx_, by_) = T_(16.98, 66.92, -1.36), T_(36.13, 144.79, -1.36)
S_FL = [round(ax - sx, 3), round(ay - sy, 3), round(bx_ - sx, 3), round(by_ - sy, 3)]
SW, SD = round(bx_ - ax, 2), round(by_ - ay, 2)  # 19.16 x 77.9
P.part(
    "slider_frame",
    "Slider frame with sunk floor",
    "bezel",
    dict(
        w=t_(24.51, "x 14.19 to 38.70", 0.08),
        d=t_(101.43, "45.49 to 146.92", 0.08),
        h=photo(0.05, "ANGLE+FRONTUP", "rim flush with the panel, read +0.0 to +0.1", 0.1),
    ),
    look=dict(type="label"),
    dims=dict(
        opening_w=t_(25.22, "opening in the sheet, x 13.90 to 39.12", 0.08),
        opening_d=t_(102.07, "opening in the sheet, 45.21 to 147.28", 0.08),
        opening_corner_r=t_(1.5, "opening", 0.2),
        recess=dict(
            top_w=t_(23.45, "x 14.77 to 38.22"),
            top_d=t_(81.33, "65.17 to 146.50"),
            floor_w=t_(SW, "x 16.94 to 36.10"),
            floor_d=t_(SD, "66.91 to 144.81"),
        ),
        depth=SDEP,
        floor_lean_deg=photo(4.0, "ANGLE+FRONTUP", "parallel to the panel", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=wall_frame(24.51, 101.43, 1.5, S_OP, S_FL, 1.36, 1.36)
        + [dict(box=[14.0, 7.35, 6.0], r=1.0, at=[round(26.48 - sx, 3), round(55.16 - sy, 3), -5.0], cut=True)],
        c="photo",
        src="TOP+ANGLE+FRONTUP",
        tol=0.1,
        base="the panel",
    ),
    material="moulded plastic (part of the inner frame of the panel assembly)",
    colour="#29292a",
    finish="fine leather-like grain on the flat field, coarser on the sloped sides",
    maker_part="DEA1070",
    refs=[
        ("TOP", "plan"),
        ("RLEFT", "real unit: four sloped sides"),
        ("PANEL", "the inner frame it belongs to"),
        ("CASE", "the opening with the film No. 10 above it"),
    ],
    build=[
        "Frame flush with the sheet, a dark gap of 0.25 to 0.4 mm all round.",
        "Sunk field 1.36 mm deep, parallel to the panel, with four sloped sides that meet in mitres: 2.2 mm wide left and right, 1.75 mm at the rear and front.",
        "Opening for the LATCH key in the flat part.",
    ],
    unknown=["thickness of the moulding"],
)
WIN = [
    round(T_(0, 70.7 + 8.99 * i, -1.36)[1] - (ay + by_) / 2, 3) for i in range(8)
]  # rear edge of each window from the middle of the film
WXM = round(T_(32.675, 0, -1.36)[0] - (ax + bx_) / 2, 3)
P.part(
    "slider_film",
    "Touch slider film with eight lit windows",
    "strip",
    dict(w=t_(SW, "x 16.94 to 36.10"), d=t_(SD, "66.91 to 144.81"), h=FILM),
    look=dict(type="touch_strip", light=RED, photo_color="#2f2e2e"),
    dims=dict(
        window_w=t_(1.25, "x 32.05 to 33.3"),
        window_len=t_(7.25, "each window"),
        window_pitch=t_(8.99, "windows"),
        windows=t_(8, "count", 0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[SW, SD, 0.3], r=0.2)]
        + [dict(box=[1.25, 7.25, 0.02], at=[WXM, round(y + 3.625, 3), 0.3], colour="#ff4431", glow=0.8) for y in WIN],
        c="photo",
        src="TOP",
        tol=0.1,
        base="floor of the slider frame",
    ),
    material="printed plastic film",
    colour="#1b1b1c",
    finish="fine matt grain; the windows are light grey when unlit",
    light=dict(colour="#ff4431", where="eight windows, red: they show the slider value"),
    maker_part="DEC3662",
    refs=[("TOP", "plan, lit windows"), ("CASE", "the film on its own, No. 10"), ("RLEFT", "real unit, unlit")],
    build=["Flat film, eight clear windows near its right edge."],
    unknown=["film thickness"],
)
kx, ky = 140.29, 121.39
HR, HF = level_h(99.69, FZ), level_h(146.03, FZ)  # the film below the panel at its rear and front edge: -3.38 and -0.14
(kx0, ky0), (kx1, ky1) = T_(53.26, 99.68, HR), T_(227.32, 146.03, HF)
kx1 = (kx1 + T_(227.32, 99.68, HR)[0]) / 2
kx0 = (kx0 + T_(53.26, 146.03, HF)[0]) / 2
K_OP, K_FL = [47.98 - kx, 96.35 - ky, 232.54 - kx, 146.47 - ky], [
    round(kx0 - kx, 3),
    round(ky0 - ky, 3),
    round(kx1 - kx, 3),
    round(ky1 - ky, 3),
]
KW_, KD_ = round(kx1 - kx0, 2), round((ky1 - ky0) / 0.997564, 2)  # the film: 174.15 x 46.45 (its level length)
P.part(
    "kb_frame",
    "Keyboard frame with sunk level floor",
    "bezel",
    dict(
        w=t_(185.53, "x 47.52 to 233.05", 0.08),
        d=t_(51.02, "95.91 to 146.93", 0.08),
        h=photo(0.05, "ANGLE+FRONTUP", "rim flush with the panel, read +0.06 to +0.12", 0.1),
    ),
    look=dict(type="label"),
    dims=dict(
        opening_w=t_(186.38, "opening in the sheet, x 47.11 to 233.49", 0.08),
        opening_d=t_(51.89, "opening in the sheet, 95.41 to 147.30", 0.08),
        opening_corner_r=t_(1.5, "opening", 0.2),
        recess=dict(
            top_w=t_(184.56, "x 47.98 to 232.54"),
            top_d=t_(50.12, "96.35 to 146.47"),
            floor_w=t_(KW_, "x 53.22 to 227.37"),
            floor_d=t_(round(ky1 - ky0, 2), "99.69 to 146.03"),
        ),
        depth_rear=photo(
            round(-HR, 2),
            "ANGLE+FRONTUP",
            "film below the panel at the rear edge of the floor, worked out from two solved pictures",
            0.1,
        ),
        depth_front=photo(round(-HF, 2), "ANGLE+FRONTUP", "film below the panel at the front edge of the floor", 0.08),
        floor_lean_deg=photo(
            0.0,
            "ANGLE+FRONTUP",
            "the floor is level with the desk while the panel leans 4 degrees: the pads keep the same height above the desk from rear to front",
            0.2,
        ),
        floor_above_desk=photo(FZ, "ANGLE+FRONTUP", "surface of the film between the pads", 0.08),
        side_wall_corners_xyh=dict(
            rim_rear=[round(K_OP[0], 2), round(K_OP[1], 2), 0.0],
            rim_front=[round(K_OP[0], 2), round(K_OP[3], 2), 0.0],
            floor_front=[round(K_FL[0], 2), round(K_FL[3], 2), round(HF, 2)],
            floor_rear=[round(K_FL[0], 2), round(K_FL[1], 2), round(HR, 2)],
        ),
    ),
    profile=dict(
        kind="solids",
        solids=wall_frame(185.53, 51.02, 1.5, K_OP, K_FL, -HR, -HF),
        c="photo",
        src="TOP+ANGLE+FRONTUP",
        tol=0.1,
        base="the panel",
        note="the 24 narrow slices of the two side walls stand for one smooth twisted face each: straight lines from the rim (height 0) down to the floor edge, whose depth falls evenly from rear to front; dims.side_wall_corners_xyh gives its four corners (left wall, from the middle of the piece, height square to the panel)",
    ),
    material="moulded plastic (part of the inner frame of the panel assembly)",
    colour="#29292a",
    finish="leather-like grain on the sloped sides",
    maker_part="DEA1070",
    refs=[
        ("TOP", "plan"),
        ("RRIGHT", "real unit: sloped sides"),
        ("CKEYB", "recess at an angle"),
        ("PANEL", "the inner frame it belongs to"),
    ],
    build=[
        "Frame flush with the sheet, rim 0.45 mm, a dark gap of 0.4 to 0.5 mm all round.",
        "The floor is LEVEL, not parallel to the panel: 3.4 mm deep at the rear, 0.14 mm at the front.",
        "Rear side: a plane 3.3 mm wide going 3.4 mm down. Front side: only a low bevel, 0.44 mm wide.",
        "Left and right sides: 5.24 mm wide twisted faces; make each one as a smooth ruled face between its four corners, not as steps.",
    ],
    unknown=["thickness of the moulding"],
)
WX, BX = {1: 61.81, 3: 81.82, 5: 101.76, 6: 121.78, 8: 141.80, 10: 161.81, 12: 181.75, 13: 201.77}, {
    2: 71.82,
    4: 91.83,
    7: 131.79,
    9: 151.73,
    11: 171.75,
}
PAD = {}  # number: x, y in plan of the middle of each pad on its level face
for n in range(1, 14):
    yd = 133.735 if n in WX else 112.04
    PAD[n] = W_((WX[n] + 7.01) if n in WX else BX[n] + 7.03, yd, level_h(yd, KZ))
KO = (round(kx0, 2), round(0.395 + 0.997564 * ky0 + 0.069756 * HR, 2))  # rear left corner of the film in plan
kmx, kmy = round(KO[0] + KW_ / 2, 3), round(KO[1] + KD_ / 2, 3)
P.part(
    "kb_film",
    "Touch keyboard film",
    "strip",
    dict(
        w=t_(KW_, "x 53.22 to 227.37"),
        d=t_(KD_, "99.61 to 146.06 in plan"),
        h=est(0.45, "sheet 0.3 and the raised pad fields on it", 0.15),
    ),
    look=dict(type="label"),
    dims=dict(
        sheet_t=FILM,
        pad_field_w=t_(15.02, "raised field, 0.5 mm wider than the white print on each side"),
        pad_field_d=t_(20.01, "raised field"),
        pad_field_r=t_(1.25, "its corners", 0.2),
        pad_field_h=photo(KEMB, "ANGLE+FRONTUP", "the printed pad faces lie at z 42.19, the film between them at 42.04", 0.07),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[KW_, KD_, 0.3], r=0.2)]
        + [
            dict(
                inset=[[0, 0], [0, 0.25], [0.12, 0.45]],
                w=15.02,
                d=20.01,
                r=1.25,
                at=[round(PAD[n][0] - kmx, 3), round(PAD[n][1] - kmy, 3), 0],
                colour="#1d1d1e",
            )
            for n in PAD
        ],
        c="photo",
        src="TOP+ANGLE+FRONTUP",
        tol=0.1,
        base="floor of the keyboard frame, under the film",
    ),
    material="printed and embossed plastic film over the touch board KEYB",
    colour="#1d1d1e",
    finish="fine matt grain",
    maker_part="DEC3730",
    refs=[
        ("TOP", "plan, the fine line round every pad"),
        ("CASE", "the film on its own, No. 11"),
        ("CPAD", "all pads from close up"),
        ("RTOP", "real unit"),
    ],
    detail=[
        "Every pad is a flat field raised by about 0.15 mm (embossed, soft edge); the white print stands 0.5 mm inside its edge."
    ],
    build=[
        "One level film for all 13 pads.",
        "Raise a field of 15.02 x 20.01 mm, corners 1.25, by 0.15 mm under each pad, edge softly rounded.",
        "Print the white fields and outlines on top of them.",
    ],
    unknown=["film thickness"],
)
PADM = dict(
    motion=dict(kind="touch", travel_mm=0, note="touch field, senses position and pressure of a finger, does not move"),
    mount="print on the film DEC3730",
)
P.part(
    "pad_white",
    "White touch pad",
    "pad",
    dict(
        w=t_(14.02, "field"),
        d=t_(19.07, "field; 19.02 in the picture, which looks 4 degrees off square"),
        h=est(0.03, "print on the film", 0.03),
    ),
    look=dict(type="performance_pad", unlit="#d2d2d2", cap_color="#d2d2d2", photo_color="#d2d2d2"),
    dims=dict(corner_r=t_(0.75, "corners", 0.15)),
    material="white print on film",
    colour="#d2d2d2",
    finish="satin white, faint grain",
    refs=[("TOP", "plan"), ("CPAD", "close up"), ("RTOP", "real unit")],
    build=["White field with rounded corners, a small dark number in its upper left corner."],
    **PADM,
)
P.part(
    "pad_black",
    "Outlined touch pad",
    "pad",
    dict(
        w=t_(14.06, "outside of the line"),
        d=t_(19.07, "outside of the line; 19.02 in the picture"),
        h=est(0.03, "print on the film", 0.03),
    ),
    look=dict(type="performance_pad", unlit="#1d1d1e", cap_color="#1d1d1e"),
    dims=dict(line_w=t_(0.6, "white line"), corner_r=t_(0.75, "corners", 0.15)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=rrect(0, 0, 14.06, 19.07, 0.75), holes=[rrect(0, 0, 12.86, 17.87, 0.3)], h=0.03, colour="#d2d2d2")],
        c="photo",
        src="TOP",
        tol=0.1,
        base="the film",
    ),
    material="white line on film",
    colour="#1d1d1e",
    finish="film shows through, white outline",
    refs=[("TOP", "plan"), ("CPAD", "close up"), ("RTOP", "real unit")],
    build=["White outline with rounded corners, a small white number in its upper left corner."],
    **PADM,
)
LCD = "#dfe6ff"
OLH, BOH = -2.30, -0.95  # as seen from outside: the picture of the OLED and the black border print below the panel
(ox0, oy0), (ox1, oy1) = T_(120.9, 19.3, OLH), T_(156.65, 37.2, OLH)
OW, OD = round(ox1 - ox0, 2), round(oy1 - oy0, 2)
own = lambda x, yd: [round(x - 138.825, 3), round(yd - 28.25, 3)]
CLX, CLY = 37.0, 18.35  # clear field inside the border print
cwx, cwy = own((120.24 + 157.22) / 2, (19.12 + 37.47) / 2)
P.part(
    "display",
    "OLED display window",
    "display",
    dict(
        w=t_(41.45, "x 118.1 to 159.55"),
        d=t_(24.4, "16.05 to 40.45"),
        h=photo(0.1, "ANGLE+FRONTUP", "window above the panel, read +0.06 to +0.19", 0.08),
    ),
    look=dict(type="display", style="oled", screen_color="#05060a", text_color="#e8ecff"),
    dims=dict(
        active_w=t_(OW, "lit field, 128 pixels"),
        active_d=t_(OD, "lit field, 64 pixels"),
        pixel_pitch=photo(
            0.28,
            "TOP+LIT",
            "35.77 : 128 = 17.91 : 64 = 0.28; the raster in the light bar of a real unit repeats every 0.27 to 0.28 mm",
            0.01,
        ),
        active_below_panel=photo(
            -OLH,
            "ANGLE+FRONTUP+RLEFT+RRIGHT+RTOP",
            "the lit picture as seen through the window: 2.35 and 2.25 in two maker renders, 2.0 to 2.9 for the OLED glass of a real unit",
            0.3,
        ),
        border_below_panel=photo(
            -BOH,
            "RLEFT+RRIGHT+RTOP",
            "the black border print as seen through the window of a real unit: 0.97 at its left and right edge, 0.5 to 1.0 at the rear and front",
            0.2,
        ),
        clear_w=photo(CLX, "RLEFT+RRIGHT+RTOP", "clear field inside the border print, x 120.2 to 157.2", 0.2),
        clear_d=photo(CLY, "RLEFT+RRIGHT+RTOP", "clear field, 19.1 to 37.5", 0.25),
        window_t=est(1.5, "border print on its underside: seen 1.05 mm under the face, times 1.49 for clear plastic", 0.4),
        oled_glass_inside=dict(
            left=photo(1.0, "RTOP", "grey rim between the border print and the bluish OLED glass, seen from above", 0.3),
            rear=photo(0.35, "RTOP", "same rim at the rear", 0.2),
            right=photo(0, "RTOP", "glass runs under the border", 0.2),
            front=photo(0, "RTOP", "glass runs under the border", 0.2),
        ),
        corner_r=t_(1.5, "window", 0.2),
        opening_w=photo(41.8, "TOP+RTOP", "opening in the sheet, 41.66 to 41.96", 0.15),
        opening_d=photo(24.6, "TOP+RTOP", "opening in the sheet, 24.55 to 24.65", 0.1),
        opening_corner_r=t_(1.6, "opening", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0, 41.45, 24.4, 1.5),
                holes=[rrect(0, 0, 40.95, 23.9, 1.25)],
                h=1.05,
                at=[0, 0, -1.0],
                colour="#0a0a0b",
            ),
            dict(
                xy=rrect(0, 0, 41.2, 24.15, 1.4),
                holes=[rrect(cwx, cwy, CLX, CLY, 0.15)],
                h=0.05,
                at=[0, 0, -1.0],
                colour="#0a0a0b",
            ),
            dict(box=[41.2, 24.15, 0.3], at=[0, 0, -2.75], colour="#0d0d10"),
            dict(
                xy=rrect(0, 0, 41.2, 24.15, 1.4), holes=[rrect(0, 0, 40.6, 23.6, 1.1)], h=1.5, at=[0, 0, -2.45], colour="#0a0a0b"
            ),
            dict(
                box=[39.0, 21.0, 0.1],
                at=[round(cwx - CLX / 2 + 1.0 + 19.5, 3), round(cwy - CLY / 2 + 0.35 + 10.5, 3), -2.45],
                colour="#0c0b12",
            ),
            dict(box=[OW, OD, 0.01], at=own((ox0 + ox1) / 2, (oy0 + oy1) / 2) + [-2.35], colour="#07080d"),
            dict(inset=[[0, 0], [0, 0.03], [0.05, 0.05]], w=41.45, d=24.4, r=1.5, at=[0, 0, 0.05], colour="#101218", alpha=0.1),
        ],
        c="photo",
        src="TOP+RTOP+RLEFT+RRIGHT",
        tol=0.2,
        base="the panel",
    ),
    material="clear glossy window, black border print on its underside, white OLED behind it",
    colour="#060607",
    finish="glossy; it mirrors the knobs beside it",
    light=dict(colour="#e8ecff", where="white pixels, cool white; unlit pixels stay dark blue-grey"),
    maker_part="DEA1071 (OLED assembly)",
    detail=[
        "Four rows in the 35.8 x 17.9 mm field, coarse pixel letters: 1. bank and program number left, BPM right; 2. program name in letters of the same height; 3. name of the parameter group, small capitals; 4. a light bar 5.75 mm high over the full width with the parameter left and its value right in dark letters.",
        "All depths are as seen from outside. If the window is built as a clear body that bends light (index 1.49, 1.5 mm thick), print the border on its underside and put the OLED about 0.5 mm deeper than given here.",
        "Seen at an angle the picture moves against the border print: on real units its front rim then hides up to 1 mm of the light bar. The maker's renders do not show that.",
        "Unlit, a real unit shows a bluish grey field (#4f4c61 beside a panel of #29292a) with a neutral grey rim left and rear.",
    ],
    refs=[
        ("LIT", "real unit from close above, lit: pixels, rows, light bar"),
        ("TOP", "plan, lit"),
        ("SCREEN", "real unit, lit, at an angle"),
        ("RTOP", "real unit, unlit: bluish grey field in the black border"),
        ("RLEFT", "real unit at an angle: border print and OLED at different depths"),
        ("RRIGHT", "the same from the right"),
        ("PANEL", "OLED holder, No. 4"),
    ],
    build=[
        "Glossy window flush in the sheet, 1.5 mm thick.",
        "Black border print on its underside with a clear field of 37.0 x 18.35 mm.",
        "The OLED behind it, 128 x 64 pixels of 0.28 mm; write own neutral text into it.",
        "Close the space between window and OLED with black walls.",
    ],
    unknown=["true thickness of the window", "size of the OLED glass under the border"],
)

# ---------------------------------------------------------------- 8. REAR. Own axes of a piece on the rear: x to the right as seen from behind, y down, height out of the wall
WALL, FLAP = 1.95, 0.95  # outer faces in plan
rx = lambda x, x0: round(-(x - x0), 3)
rz_ = lambda z, zc: round(-(z - zc), 3)
JX = dict(phones=233.74, out_r=212.74, out_l=193.74, trigger=172.74)
P.part(
    "jack",
    "6.3 mm jack socket",
    "socket",
    dict(
        dia=r_(10.4, "black nose", 0.15),
        protrude=e_(
            8.42, "wall to the end of the nose; the maker's drawing p.5 agrees, a photo from below reads 9.7 +- 0.6", 0.6
        ),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(
        collar_dia=r_(11.94, "threaded part at the nut (M12)"),
        ring_dia=r_(8.95, "gold ring"),
        bore=r_(6.40, "bore"),
        collar_end=e_(3.92, "conical shoulder ends here", 0.2),
    ),
    standard="jack-6.35-panel",
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.4, 0], [5.97, 0], [5.97, 3.0], [5.2, 3.92], [5.2, 8.1], [4.95, 8.42], [4.4, 8.42], [4.4, 0]]),
            dict(
                rz=[[3.2, 0.1], [4.42, 0.1], [4.42, 8.3], [4.2, 8.42], [3.5, 8.42], [3.2, 8.1], [3.2, 0.1]],
                colour="#d9a642",
                metal=True,
            ),
            dict(cyl=[6.6, 0.15], colour="#050505"),
        ],
        c="photo",
        src="END+REAR",
        tol=0.15,
        base="the rear wall",
    ),
    material="black moulded body, gold plated ring",
    colour="#151516",
    finish="satin black, polished gold ring",
    maker_part="DKN1653",
    refs=[
        ("REAR", "four sockets"),
        ("RREAR", "real unit"),
        ("BELOW", "how far the noses stick out"),
        ("CASE", "on the main board"),
    ],
    build=[
        "Hollow black sleeve with a shoulder at the nut.",
        "Gold ring at the mouth, bore 6.4.",
        "Dark inside, two contact springs may show.",
    ],
    unknown=["contacts inside"],
)
hexa = [
    [
        round(14.05 / 2 / math.cos(math.pi / 6) * math.cos(math.radians(60 * k)), 3),
        round(14.05 / 2 / math.cos(math.pi / 6) * math.sin(math.radians(60 * k)), 3),
    ]
    for k in range(6)
]
P.part(
    "jack_nut",
    "Hexagon nut M12 of the jack sockets",
    "screw",
    dict(dia=r_(16.2, "across the corners"), h=e_(2.5, "between washer and outer face", 0.3)),
    look=dict(type="other"),
    dims=dict(across_flats=r_(14.05, "flat to flat"), hole=pub(12, "CASEL", "Nut (M12)")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=hexa,
                holes=[ring_pts(0, 0, 5.99, 40)],
                h=2.5,
                within=dict(rz=[[0, 0], [8.2, 0], [8.2, 2.1], [7.1, 2.5], [0, 2.5]]),
            )
        ],
        c="photo",
        src="REAR+END",
        tol=0.12,
        base="the washer",
    ),
    material="nickel plated steel or brass",
    colour="#cfc6b8",
    finish="bright metal, turned bevel on the corners",
    maker_part="NKX2FNI",
    refs=[("REAR", "flats up and down in the render"), ("RREAR", "real unit: turned anyhow"), ("CASE", "No. 21")],
    build=["Hexagon with a bevelled outer face; turn each one a little differently."],
)
P.part(
    "jack_washer",
    "Black washer under the nut",
    "ring",
    dict(dia=r_(17.06, "outside"), h=est(0.5, "thin flat washer", 0.2)),
    look=dict(type="other"),
    dims=dict(hole=est(12.3, "fits the M12 thread", 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=ring_pts(0, 0, 8.53, 48), holes=[ring_pts(0, 0, 6.1, 40)], h=0.5)],
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear wall",
    ),
    material="blackened steel or fibre (est)",
    colour="#232326",
    finish="matt black",
    maker_part="DEC2920",
    refs=[("REAR", "ring round each nut"), ("RREAR", "real unit"), ("CASE", "No. 20")],
    build=["Flat ring."],
)
pins = [(-3.49, 0.0, 28), (-2.45, 2.39, 60), (0.0, 3.46, 90), (2.45, 2.39, 120), (3.49, 0.0, 152)]
din = [ring_pts(x, y, 0.86, 16) for x, y, a in pins]
slots = []
for x, y, a in pins:
    c, s = math.cos(math.radians(180 - a)), math.sin(math.radians(180 - a))
    slots.append(dict(box=[3.75, 0.72, 1.6], at=[x, y, 0.2], turn=round(-a if a != 90 else 90, 1), cut=True))
P.part(
    "din",
    "MIDI socket, 5 pin DIN",
    "socket",
    dict(dia=r_(15.34, "black ring"), protrude=est(0.6, "nothing on the side view sticks out beyond the screws", 0.6)),
    look=dict(type="socket", style="din"),
    dims=dict(
        body_dia=r_(11.67, "grey-black insert"),
        key_w=r_(2.6, "key notch at the top"),
        pin_circle=r_(6.95, "circle through the five holes"),
        pin_hole=r_(1.73, "round hole"),
        slot_w=r_(0.72, "slot through each hole"),
        slot_len=r_(3.75, "slot"),
    ),
    standard="din-5-180",
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[11.67, 0.8], at=[0, 0, -0.2], colour="#39393b")]
        + [dict(cyl=[1.73, 2], at=[x, y, 0], cut=True) for x, y, a in pins]
        + slots
        + [
            dict(box=[2.6, 3.0, 2], at=[0, -5.68, 0], cut=True),
            dict(rz=[[5.95, 0], [7.67, 0], [7.67, 0.45], [7.5, 0.6], [5.95, 0.6], [5.95, 0]], colour="#0b0b0c"),
            dict(cyl=[12.2, 0.02], colour="#030303"),
        ],
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#1a1a1b",
    finish="satin black, insert a shade greyer",
    maker_part="DKN1188",
    refs=[("REAR", "both sockets"), ("CMIDI", "close up at an angle"), ("RREAR", "real unit"), ("CASE", "on the main board")],
    build=[
        "Black ring, insert with five holes on a half circle, each with a slot that points to a place 1.9 mm above the middle.",
        "Key notch at the top.",
    ],
    unknown=["depth of ring and insert"],
)
P.part(
    "screw_din",
    "Screw beside the MIDI sockets",
    "screw",
    dict(dia=r_(5.05, "head"), h=e_(2.2, "does not reach beyond y -1.1", 0.7)),
    look=dict(type="other"),
    dims=dict(cross_w=est(0.7, "as the larger screws", 0.2), cross_len=est(2.9, "as the larger screws, smaller head", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.45, 0], [2.525, 0.2], [2.525, 1.2], [2.2, 1.7], [1.3, 2.1], [0, 2.2]]),
            dict(box=[2.9, 0.65, 2], at=[0, 0, 0.9], cut=True),
            dict(box=[0.65, 2.9, 2], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="the rear wall",
    ),
    material="blackened steel, with a fixed washer",
    colour="#2b2b2d",
    finish="satin black",
    maker_part="PMH30P100FTB",
    refs=[("REAR", "four of them"), ("CMIDI", "close up"), ("RREAR", "real unit"), ("CASE", "No. 22")],
    build=["Turned head, cross recess."],
)
P.part(
    "screw_usb",
    "Screw over the USB socket",
    "screw",
    dict(dia=r_(4.96, "head"), h=est(1.8, "M3 x 5 pan head", 0.5)),
    look=dict(type="other"),
    dims=dict(cross_w=est(0.6, "as the larger screws", 0.2), cross_len=r_(2.7, "cross slot", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [2.4, 0], [2.48, 0.2], [2.48, 0.9], [2.1, 1.4], [1.2, 1.7], [0, 1.8]]),
            dict(box=[2.7, 0.55, 2], at=[0, 0, 0.6], cut=True),
            dict(box=[0.55, 2.7, 2], at=[0, 0, 0.6], cut=True),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="the rear wall",
    ),
    material="blackened steel",
    colour="#2b2b2d",
    finish="satin black",
    maker_part="DBA1340",
    refs=[("REAR", "over the USB socket"), ("RREAR", "real unit"), ("CASE", "No. 19")],
    build=["Turned head, cross recess."],
)
UO = [[-4.67, 4.33], [-4.67, -2.38], [-2.75, -4.33], [2.75, -4.33], [4.67, -2.38], [4.67, 4.33]]
UI = [[-4.06, 3.93], [-4.06, -2.15], [-2.45, -3.93], [2.45, -3.93], [4.06, -2.15], [4.06, 3.93]]
P.part(
    "usb_b",
    "USB socket type B",
    "socket",
    dict(w=r_(9.34, "metal shell"), hgt=r_(8.67, "metal shell"), protrude=est(0.3, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        inner_w=r_(8.12, "opening of the shell"),
        inner_h=r_(7.86, "opening of the shell"),
        tongue_w=r_(5.55, "contact block"),
        tongue_h=r_(3.2, "contact block"),
    ),
    standard="usb-b-receptacle",
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=UO, holes=[UI], h=0.3, colour="#c9c9c6", metal=True),
            dict(xy=UI, h=0.02, colour="#050505"),
            dict(box=[5.55, 3.2, 0.1], r=0.2, at=[0.15, -0.1, 0.02], colour="#3a3a3c"),
        ]
        + [
            dict(box=[1.15, 0.45, 0.02], at=[x + 0.15, y - 0.1, 0.12], colour="#060606")
            for x in (-1.4, 1.4)
            for y in (-0.55, 0.55)
        ],
        c="photo",
        src="REAR",
        tol=0.12,
        base="the rear wall",
    ),
    material="tinned steel shell, black insert",
    colour="#c9c9c6",
    finish="bright metal edge round a black opening",
    maker_part="DKN1237",
    refs=[("REAR", "plan"), ("RREAR", "real unit"), ("CASE", "on the main board")],
    build=["Shell with cut upper corners, black inside, contact block set back 1 to 2 mm in reality."],
    unknown=["depth of the contact block"],
)
P.part(
    "dc_in",
    "DC input socket",
    "socket",
    dict(w=r_(8.0, "block"), hgt=r_(8.21, "block"), protrude=est(0.2, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=r_(4.32, "hole"),
        pin_dia=r_(1.4, "pin", 0.2),
        hole_above_middle=r_(1.13, "hole against the middle of the block"),
        opening_w=r_(9.0, "notched opening in the wall"),
        opening_h=r_(9.2, "notched opening in the wall"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[8.0, 8.21, 0.2], r=0.3, colour="#2a2a2b"),
            dict(cyl=[4.32, 0.02], at=[0, -1.13, 0.2], colour="#050505"),
            dict(cyl=[1.4, 0.04], at=[0, -1.13, 0.2], colour="#d8d2c4", metal=True),
        ]
        + [dict(box=[1.6, 1.6, 0.03], at=[sx_ * 3.75, sy_ * 3.85, 0], colour="#060606") for sx_ in (-1, 1) for sy_ in (-1, 1)],
        c="photo",
        src="REAR",
        tol=0.15,
        base="the rear wall",
    ),
    material="moulded plastic block with a metal pin",
    colour="#2a2a2b",
    finish="matt black",
    maker_part="DKN1523",
    refs=[("REAR", "plan"), ("RREAR", "real unit"), ("CASE", "on the main board")],
    build=["Block in a square opening with four notched corners, round hole with a pin."],
    unknown=["barrel size of the plug (not stated in the manual)"],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=r_(7.2, "x 248.1 to 255.3"), hgt=r_(3.17, "z 10.95 to 14.12"), protrude=est(0.02, "an opening in the wall", 0.02)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r_(0.5, "corners", 0.15)),
    standard="kensington-slot",
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.2, 3.17, 0.02], r=0.5, colour="#020202")],
        c="photo",
        src="REAR",
        tol=0.1,
        base="the rear wall",
    ),
    material="opening in the chassis sheet",
    colour="#020202",
    finish="black hole, thin bright cut edge",
    refs=[("REAR", "plan"), ("RREAR", "real unit"), ("CASE", "slot in the chassis")],
    build=["Cut through the 1 mm wall."],
)
gx, gz = 43.235, 22.66
rib = [
    [rz_(33.5, gz), 1.2],
    [rz_(33.5, gz), 3.6],
    [rz_(29.5, gz), 5.4],
    [rz_(26.0, gz), 6.55],
    [rz_(22.6, gz), 6.88],
    [rz_(19.2, gz), 6.55],
    [rz_(15.7, gz), 5.4],
    [rz_(11.82, gz), 3.6],
    [rz_(11.82, gz), 1.2],
]
P.part(
    "guard",
    "Guard round the power button",
    "bezel",
    dict(w=r_(23.93, "x 31.27 to 55.20"), hgt=r_(21.68, "z 11.82 to 33.50"), h=e_(6.88, "crown of the two ribs above the wall")),
    look=dict(type="other"),
    dims=dict(
        opening_w=r_(17.28, "x 34.61 to 51.89"),
        opening_hgt=r_(13.24, "z 15.96 to 29.2"),
        rib_w=r_(1.6, "x 32.97 to 34.60 and 51.95 to 53.50"),
        rib_foot_h=e_(3.6, "height of the ribs at their two ends", 0.3),
        rib_arc_r=e_(20, "round back of the ribs", 3),
        flange_h=est(1.2, "thin flange on the wall", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0, 23.93, 21.68, 0.8),
                holes=[
                    [
                        [rx(51.89, gx), rz_(29.2, gz)],
                        [rx(34.61, gx), rz_(29.2, gz)],
                        [rx(34.61, gx), rz_(15.96, gz)],
                        [rx(51.89, gx), rz_(15.96, gz)],
                    ]
                ],
                h=1.2,
            ),
            dict(pts=rib, d=1.63, turn=90, at=[rx(33.785, gx), 0, 0]),
            dict(pts=rib, d=1.55, turn=90, at=[rx(52.725, gx), 0, 0]),
            dict(box=[17.3, 13.3, 0.02], at=[0, rz_(22.58, gz), 0], colour="#050505"),
        ],
        c="photo",
        src="REAR+END",
        tol=0.2,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#29292a",
    finish="fine matt grain",
    maker_part="DNK4534",
    refs=[("REAR", "plan"), ("END", "round back of the rib"), ("RREAR", "real unit"), ("CASE", "the guard on its own, No. 12")],
    build=["Thin flange with the opening.", "Two curved ribs left and right of the button that stand higher than it."],
    unknown=["height of the flange", "slope of the fields above and below the button"],
)
P.part(
    "power",
    "Power button",
    "switch",
    dict(
        w=r_(15.32, "x 35.51 to 50.83"),
        hgt=r_(11.4, "z 16.9 to 28.3"),
        protrude=e_(7.13, "front face above the wall, in the out position"),
        h=e_(7.13, "front face above the wall"),
    ),
    look=dict(type="switch", style="push", cap_color="#2a2a2b"),
    dims=dict(corner_r=r_(0.9, "corners", 0.2), edge_r=r_(0.8, "rounded front edges", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(inset=[[-0.05, 0], [0, 6.3], [0.25, 6.85], [0.8, 7.13]], w=15.32, d=11.4, r=1.1)],
        c="photo",
        src="REAR+END",
        tol=0.15,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#2a2a2b",
    finish="fine matt grain",
    motion=dict(kind="press", axis="out of the wall", travel_mm=est(3.0, "push switch that latches (DSA1037)", 1.5)),
    maker_part="DAC2306",
    refs=[
        ("REAR", "plan"),
        ("END", "how far it sticks out"),
        ("SP_CAP", "the cap on its own"),
        ("RREAR", "real unit"),
        ("CASE", "No. 7"),
    ],
    build=["Box with rounded front edges, standing in the opening of the guard."],
    unknown=["travel"],
)
hx, hz = 65.185, 33.0
Hz = lambda z: rz_(z, hz)
fr = [[rx(x, hx), Hz(z)] for x, z in ((55.94, 32.85), (55.94, 39.3), (60.1, 44.28), (70.2, 44.28), (74.43, 39.3), (74.43, 32.85))]
wi = [
    [rx(x, hx), Hz(z)] for x, z in ((60.22, 34.28), (60.22, 38.75), (62.2, 41.22), (68.2, 41.22), (70.17, 38.75), (70.17, 34.28))
]
arm = [[Hz(34.3), 0], [Hz(34.3), 10.18], [Hz(27.75), 10.18], [Hz(23.47), 7.28], [Hz(21.74), 5.9], [Hz(21.74), 0]]
barb = [[Hz(41.28), 7.2], [Hz(39.45), 4.33], [Hz(39.09), 4.10], [Hz(38.58), 4.10], [Hz(38.36), 4.48], [Hz(38.36), 7.2]]
P.part(
    "hook",
    "Cable hook",
    "other",
    dict(
        w=r_(18.49, "x 55.94 to 74.43"),
        hgt=r_(22.54, "z 21.74 to 44.28"),
        h=e_(10.18, "wall to the rear face, y -8.23; the 177.7 mm depth of the manual counts it"),
    ),
    look=dict(type="other"),
    dims=dict(
        frame_t=e_(3.05, "front frame, y -5.18 to -8.23"),
        window=dict(x0=r_(60.22, "window"), x1=r_(70.17, "window"), z0=r_(34.28, "window"), z1=r_(41.22, "window")),
        shelf_t=e_(1.46, "shelf z 32.85 to 34.31"),
        arm_t=r_(1.4, "both side arms"),
        plate_t=est(1.8, "screw plate on the wall", 0.6),
        nose=dict(
            w=r_(3.8, "x 63.3 to 67.1"),
            z0=r_(34.3, "on the shelf"),
            z1=r_(40.4, "rounded top"),
            h=e_(3.04, "from the wall, tip y -1.09"),
        ),
        barb_tip=e_(4.10, "two barbs behind the frame end 4.1 mm from the wall"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=fr, holes=[wi], h=3.05, at=[0, 0, 7.13]),
            dict(box=[18.49, 1.46, 7.2], at=[0, Hz(33.58), 0]),
            dict(pts=arm, d=1.35, turn=90, at=[rx(56.6, hx), 0, 0]),
            dict(pts=arm, d=1.45, turn=90, at=[rx(73.7, hx), 0, 0]),
            dict(box=[15.8, 12.6, 1.8], at=[0, Hz(28.02), 0]),
            dict(box=[5.6, 6.6, 1.0], at=[rx(65.2, hx), Hz(37.6), 0]),
            dict(box=[3.8, 6.1, 3.04], r=0.8, bevel=1.0, at=[rx(65.2, hx), Hz(37.35), 0]),
            dict(pts=barb, d=3.5, turn=90, at=[rx(58.05, hx), 0, 0]),
            dict(pts=barb, d=4.1, turn=90, at=[rx(72.25, hx), 0, 0]),
        ],
        c="photo",
        src="REAR+END",
        tol=0.2,
        base="the rear wall",
    ),
    material="moulded plastic",
    colour="#262627",
    finish="fine matt grain",
    maker_part="DNK6679",
    detail=[
        "The adaptor cord is pushed down between the frame and the wall, behind the two barbs, and round the nose in the middle."
    ],
    refs=[
        ("REAR", "plan"),
        ("END", "side view"),
        ("HOOKD", "drawing from above, behind and at an angle"),
        ("RREAR", "real unit"),
        ("CASE", "the hook on its own, No. 13"),
    ],
    build=[
        "Frame with cut upper corners and a window, 7 mm off the wall.",
        "Shelf and two arms that carry it, screw plate between the arms.",
        "Two barbs on the back of the frame, a round nose on the wall plate in the middle.",
    ],
    unknown=["thickness of the screw plate"],
)
P.source(
    "UNBOX",
    "photo/synthanatomy_Unboxing-.jpg",
    title="Photo of the box, the unit, the mains adaptor with its cord and the papers",
    tag="photo",
    tol=5,
)
P.part(
    "adaptor",
    "Mains adaptor (supplied, loose)",
    "other",
    dict(
        w=photo(67, "UNBOX", "against the width of the unit beside it", 5),
        d=photo(45, "UNBOX", "against the width of the unit beside it", 5),
        h=photo(27, "ADAPT", "narrow side, against the width of the unit", 5),
    ),
    look=dict(type="other"),
    dims=dict(output=pub(5, "SPEC", "volts, 2 A"), input=pub(240, "SPEC", "100 to 240 V, 0.4 A")),
    profile=dict(
        kind="solids", solids=[dict(box=[67, 45, 27], r=4, bevel=1.5)], c="photo", src="UNBOX+ADAPT", tol=5, base="its underside"
    ),
    material="moulded plastic",
    colour="#1c1c1d",
    finish="satin black, a seam round the middle of the narrow side",
    maker_part="DWR1558 or DWR1550",
    refs=[("UNBOX", "adaptor, cord and plug beside the unit"), ("ADAPT", "narrow side, cord, plug"), ("PACK", "in the box")],
    build=[
        "Rounded box with a seam; thin cord to a straight barrel plug on one end, mains socket on the other.",
        "Left off in the normal view.",
    ],
    unknown=["length of the cord", "barrel size of the plug"],
)

# ---------------------------------------------------------------- 9. PLACES, case
P.place("chassis", "chassis", float(W) / 2, (1.95 + 167.5) / 2, 0)
for i, (x, y) in enumerate(((94.2, 32.8), (32.0, 55.8), (33.7, 110.8), (233.9, 111.1), (175.4, 119.8), (128.7, 127.9))):
    P.place("stud", f"stud_{i + 1}", b_(x, "seen from below"), b_(y, "seen from below"), FOOT, face="bottom", parent="chassis")
P.place("cheek", "cheek_left", 3.0, ym, z0, parent="chassis")
P.place("cheek", "cheek_right", 264.4, ym, z0, parent="chassis", mirror=True)
P.place("top_cover", "top_cover", 133.7, 84.81, H - 1.0, parent="chassis")
P.place("rear_flap", "rear_flap", fx, WALL, fz, face="rear", parent="top_cover")
P.place("front_face", "front_face", 133.7, ly, lz, parent="top_cover")
for n, x, y in (
    ("rear_left", 43.1, 12.9),
    ("rear_middle", 172.1, 12.9),
    ("front_left", 18.8, 126.0),
    ("front_right", 248.6, 126.1),
):
    P.place(
        "foot",
        f"foot_{n}",
        b_(x, "seen from below; the front pair agrees with the maker's rear drawing"),
        b_(y, "seen from below"),
        0,
        parent="chassis",
    )
P.place("foot_flat", "foot_rear_right", b_(250.7, "seen from below"), b_(11.9, "seen from below"), 0.48, parent="chassis")
Zc = lambda y: 19.95 + 0.4877 * (y - 168.7)  # the 26 degree line below the front
for i, x in enumerate((65.5, 127.6, 174.4, 215.5)):
    P.place(
        "screw_flat",
        f"screw_chassis_{i + 1}",
        b_(x, "seen from below"),
        b_(143.7, "seen from below"),
        round(Zc(143.7), 2),
        axis=slope_n,
        parent="chassis",
    )
for i, x in enumerate((65.9, 128.7, 175.4, 216.5)):
    P.place(
        "screw_flat",
        f"screw_lip_{i + 1}",
        b_(x, "seen from below"),
        b_(164.7, "seen from below"),
        round(Zc(164.7), 2),
        axis=slope_n,
        parent="front_face",
    )
CHD = 3.4  # depth of the cheek holes
for s_, x, f in (("left", CHD, "left"), ("right", 267.4 - CHD, "right")):
    for n, y, z in (("rear", 26.86, 26.52), ("front", 129.78, 26.49)):
        P.place(
            "screw_bbt",
            f"screw_cheek_{s_}_{n}",
            x,
            e_(y, "in the sunk hole"),
            e_(z, "in the sunk hole"),
            face=f,
            parent=f"cheek_{s_}",
        )
for n, x, z in (("right", 253.72, 40.74), ("middle", 133.73, 40.74), ("left", 13.73, 40.74)):
    P.place(
        "screw_bbt",
        f"screw_flap_{n}",
        r_(x, "middle of the head"),
        FLAP,
        r_(z, "middle of the head"),
        face="rear",
        parent="rear_flap",
    )
for n, x, z in (("right", 251.72, 25.47), ("left", 15.74, 25.48)):
    P.place(
        "screw_bbt",
        f"screw_wall_{n}",
        r_(x, "middle of the head"),
        WALL,
        r_(z, "middle of the head"),
        face="rear",
        parent="chassis",
    )

# ---------------------------------------------------------------- 10. PLACES, controls on the top
KN = [
    ("program", "knob_plain", 58.77, 26.86, "disc_dark", "Program / bank", "PROGRAM/", "BANK", None, "top 3"),
    ("param", "knob_plain", 102.3, 26.86, "disc_dark", "Parameter / category", "PARAM/", "CATEGORY", None, "top 4"),
    ("value", "knob_plain", 175.27, 26.86, "disc_dark", "Value", "VALUE", None, None, "top 6"),
    ("volume", "knob_pointer", 218.75, 26.86, "disc_dark", "Volume of AUDIO OUT and PHONES", "VOLUME", None, None, "top 7"),
    ("lpf_cutoff", "knob_pointer", 58.77, 56.82, "disc_silver", "Low pass filter cutoff", "CUTOFF", None, "LPF", "top 8"),
    ("lpf_res", "knob_pointer", 87.77, 56.82, "disc_silver", "Low pass filter resonance", "RES", None, "LPF", "top 9"),
    ("hpf_cutoff", "knob_pointer", 116.76, 56.82, "disc_silver", "High pass filter cutoff", "CUTOFF", None, "HPF", "top 10"),
    ("env_attack", "knob_pointer", 160.76, 56.82, "disc_silver", "Envelope attack", "ATTACK", None, "ENVELOPES", "top 11"),
    (
        "env_decay",
        "knob_pointer",
        189.74,
        56.82,
        "disc_silver",
        "Envelope decay and release",
        "DECAY/REL",
        None,
        "ENVELOPES",
        "top 12",
    ),
    ("lfo_freq", "knob_plain", 218.75, 56.82, "disc_silver", "LFO frequency / amount", "FREQ/", "AMT", "LFO", "top 13"),
    ("clock_bpm", "knob_plain", 218.75, 85.85, "disc_dark", "Clock BPM / divide", "BPM", "DIVIDE", "CLOCK", "top 24"),
]
SEC = lambda n: {"program": "program", "param": "program", "value": "program", "volume": "master", "clock_bpm": "clock"}.get(
    n, "filter" if "pf_" in n else "envelopes" if n.startswith("env") else "lfo"
)
for n, part, x, yd, disc, name, lab, sub, grp, ref in KN:
    kw = dict(label=lab, manual_ref=ref, cap_color="#e2e2e2" if disc == "disc_silver" else "#0d0d0d")
    kw.update({k: v for k, v in (("sublabel", sub), ("group_label", grp)) if v})
    if part == "knob_pointer" and "cutoff" not in n:
        kw["scale"] = dict(dots=9, r_mm=8.84, dot_mm=1.0, from_deg=240, to_deg=120, end_dashes=[210, 150])
    if "cutoff" in n:
        kw["scale"] = dict(arc="20 segments", r_mm=8.83, widest_at="210 degrees" if n == "lpf_cutoff" else "150 degrees")
    P.put(part, f"{SEC(n)}.{n}", (t_(x, "middle of the knob"), t_(Y(yd), "middle of the knob")), SEC(n), name, **kw)
    P.place(disc, f"{SEC(n)}.{n}.disc", x, Y(yd), 17.4, on_top=True, parent=f"{SEC(n)}.{n}")
    P.place("shaft", f"{SEC(n)}.{n}.shaft", x, Y(yd), 0.0, on_top=True, parent="top_cover")
KY = [
    ("shift", "key_shift", 26.48, 21.18, "system", "Shift: second functions while held", "SHIFT", None, None, "top 1"),
    ("global", "key_red", 26.48, 34.68, "system", "Global settings / write program", "GLOBAL", "WRITE", None, "top 2"),
    ("latch", "key_latch", 26.48, 55.16, "slider", "Latch: holds the slider value", "LATCH", None, None, "top 15"),
    ("fx_on", "key_red", 245.74, 56.82, "fx", "Effects on / off", "ON", None, "FX", "top 14"),
    ("octave_down", "key_red", 58.77, 85.80, "octave", "Octave down / semitone down", "DOWN", "SEMITONE-", "OCTAVE", "top 18"),
    ("octave_up", "key_red", 82.76, 85.80, "octave", "Octave up / semitone up", "UP", "SEMITONE+", "OCTAVE", "top 19"),
    ("record", "key_rec", 114.76, 85.80, "sequencer", "Sequencer record", None, None, "SEQUENCER", "top 20"),
    ("play", "key_play", 138.74, 85.80, "sequencer", "Sequencer play / lock sequence", None, "LOCK SEQ", "SEQUENCER", "top 21"),
    ("hold", "key_red", 165.76, 85.80, "keyboard", "Hold notes", "HOLD", None, "KEYBOARD", "top 22"),
    ("arp", "key_red", 189.74, 85.80, "keyboard", "Arpeggiator", "ARP", None, "KEYBOARD", "top 23"),
    ("tap", "key_red", 245.74, 85.80, "clock", "Tap tempo / restart sequence", "TAP", "RESTART SEQ", "CLOCK", "top 25"),
]
for n, part, x, yd, sec, name, lab, sub, grp, ref in KY:
    kw = {
        k: v
        for k, v in (
            ("label", lab),
            ("sublabel", sub),
            ("group_label", grp),
            ("cap_text", lab if lab not in (None, "ON") else None),
        )
        if v
    }
    kw["cap_icon"] = {"record": "record", "play": "play", "fx_on": "dash"}.get(n)
    P.put(
        part,
        f"{sec}.{n}",
        (t_(x, "middle of the window"), t_(Y(yd), "middle of the window")),
        sec,
        name,
        manual_ref=ref,
        **{k: v for k, v in kw.items() if v},
    )
for n, x in (("record", 114.76), ("play", 138.74)):
    P.place("key_frame", f"sequencer.{n}.frame", x, Y(85.80), 0.0, on_top=True, parent="top_cover")
P.plane(
    "slider_floor",
    W_(16.98, 66.92, -1.36),
    4.0,
    (SW, SD),
    "ANGLE+FRONTUP",
    "surface of the touch slider film: parallel to the panel, 1.36 mm below it",
    tol=0.1,
)
P.plane(
    "keybed",
    (KO[0], KO[1], KZ),
    0.0,
    (KW_, KD_),
    "ANGLE+FRONTUP",
    "printed faces of the touch keyboard: LEVEL with the desk, 42.19 mm above it, while the panel round it leans 4 degrees",
    tol=0.1,
)
P.plane(
    "oled",
    W_(120.9, 19.3, OLH),
    4.0,
    (OW, OD),
    "ANGLE+FRONTUP",
    "lit picture of the OLED: parallel to the panel, 2.3 mm below it",
    tol=0.15,
)
P.place(
    "slider_frame",
    "slider.frame",
    t_(sx, "middle of the opening and of the frame"),
    t_(Y(sy), "middle"),
    0.0,
    on_top=True,
    parent="top_cover",
)
P.put(
    "slider_film",
    "slider.touch",
    (
        t_(round((ax + bx_) / 2, 2), "middle of the film"),
        t_(round(0.395 + 0.997564 * (ay + by_) / 2 - 0.069756 * 1.66, 2), "middle of the film"),
    ),
    "slider",
    "Touch slider",
    on="slider_floor",
    h_seat=-0.3,
    manual_ref="top 16",
    leds=dict(count=8, w=1.25, len=7.25, pitch=8.99, x=32.64, color="#ff4431"),
)
P.place(
    "kb_frame",
    "keyboard.frame",
    t_(kx, "middle of the opening and of the frame"),
    t_(Y(ky), "middle"),
    0.0,
    on_top=True,
    parent="top_cover",
)
P.place(
    "kb_film",
    "keyboard.film",
    t_(kmx, "middle of the film"),
    t_(kmy, "middle of the film"),
    -0.45,
    on="keybed",
    parent="keyboard.frame",
)
for n in range(1, 14):
    P.put(
        "pad_white" if n in WX else "pad_black",
        f"keyboard.pad_{n}",
        (t_(round(PAD[n][0], 2), "middle of the field"), t_(round(PAD[n][1], 2), "middle of the field")),
        "keyboard",
        f"Touch key {n}",
        on="keybed",
        label=str(n),
        manual_ref="top 17",
    )
P.put(
    "display",
    "program.display",
    (t_(138.825, "middle of the window"), t_(Y(28.25), "middle of the window")),
    "program",
    "OLED display",
    manual_ref="top 5",
)

# ---------------------------------------------------------------- 11. PLACES, rear
for n, x, lab, grp, ref in (
    ("phones", 233.74, "PHONES", None, "rear 2"),
    ("out_r", 212.74, "R", "AUDIO OUT", "rear 3"),
    ("out_l", 193.74, "L", "AUDIO OUT", "rear 4"),
    ("trigger", 172.74, "TRIGGER IN", None, "rear 5"),
):
    P.put(
        "jack",
        f"rear.{n}",
        (r_(x, "middle of the bore"), r_(15.56, "middle of the bore")),
        "rear",
        {
            "phones": "Headphones, 6.3 mm stereo",
            "out_r": "Audio out right, 6.3 mm TS",
            "out_l": "Audio out left, 6.3 mm TS",
            "trigger": "Trigger in, 6.3 mm TS",
        }[n],
        face="rear",
        face_y=WALL,
        label=lab,
        manual_ref=ref,
        **(dict(group_label=grp) if grp else {}),
    )
    P.place("jack_washer", f"rear.{n}.washer", x, WALL, 15.56, face="rear", parent="chassis")
    P.place(
        "jack_nut",
        f"rear.{n}.nut",
        x,
        round(WALL - 0.5, 2),
        15.56,
        face="rear",
        parent="chassis",
        rot={"phones": 30, "out_r": 12, "out_l": 8, "trigger": 0}[n],
        note="turned as on the photographed unit; the maker's render shows all flats up",
    )
P.put(
    "din",
    "rear.midi_out",
    (r_(144.63, "middle"), r_(20.06, "middle")),
    "rear",
    "MIDI out / thru",
    face="rear",
    face_y=WALL,
    label="OUT / THRU",
    group_label="MIDI",
    manual_ref="rear 6",
)
P.put(
    "din",
    "rear.midi_in",
    (r_(113.03, "middle"), r_(20.07, "middle")),
    "rear",
    "MIDI in",
    face="rear",
    face_y=WALL,
    label="IN",
    group_label="MIDI",
    manual_ref="rear 7",
)
for i, x in enumerate((155.75, 133.51, 124.12, 101.91)):
    P.place(
        "screw_din",
        f"screw_midi_{i + 1}",
        r_(x, "middle of the head"),
        WALL,
        r_(19.91, "middle of the head"),
        face="rear",
        parent="chassis",
    )
P.put(
    "usb_b",
    "rear.usb",
    (r_(85.90, "middle"), r_(15.615, "middle")),
    "rear",
    "USB to a computer",
    face="rear",
    face_y=WALL,
    label="USB",
    manual_ref="rear 8",
)
P.place(
    "screw_usb",
    "screw_usb",
    r_(86.04, "middle of the head"),
    WALL,
    r_(23.78, "middle of the head"),
    face="rear",
    parent="chassis",
)
P.put(
    "dc_in",
    "rear.dc_in",
    (r_(65.305, "middle of the block"), r_(15.445, "middle of the block")),
    "rear",
    "DC in, 5 V",
    face="rear",
    face_y=WALL,
    label="DC IN",
    manual_ref="rear 10",
)
P.put(
    "lock_slot",
    "rear.lock",
    (r_(251.7, "middle"), r_(12.535, "middle")),
    "rear",
    "Security lock slot",
    face="rear",
    face_y=WALL,
    manual_ref="rear 1",
)
P.place("guard", "rear.guard", gx, WALL, gz, face="rear", parent="chassis")
P.put(
    "power",
    "rear.power",
    (r_(43.17, "middle"), r_(22.6, "middle")),
    "rear",
    "Power on / standby",
    face="rear",
    face_y=WALL,
    manual_ref="rear 11",
)
P.place("hook", "rear.hook", hx, WALL, hz, face="rear", parent="chassis")
P.place(
    "screw_bbt",
    "screw_hook",
    r_(65.24, "middle of the head"),
    round(WALL - 1.8, 2),
    r_(25.63, "middle of the head"),
    face="rear",
    parent="rear.hook",
)
P.place("adaptor", "adaptor", -60, 60, 0, shown=False, note="supplied loose; stands beside the unit")

# ---------------------------------------------------------------- 12. PRINT on the top
WHITE, DARK = "#dadada", "#1b1b1c"
for w, x0, x1, y0, y1 in (
    ("PROGRAM/", 47.06, 66.24, 37.05, 39.73),
    ("PARAM/", 86.56, 100.31, 37.05, 39.73),
    ("VALUE", 169.53, 180.53, 37.13, 39.73),
    ("VOLUME", 211.63, 226.07, 37.05, 39.65),
    ("LPF", 70.32, 76.56, 43.93, 46.5),
    ("HPF", 113.68, 120.25, 43.93, 46.5),
    ("ENVELOPES", 165.25, 185.27, 43.93, 46.5),
    ("LFO", 215.60, 222.02, 43.93, 46.5),
    ("FX", 243.64, 247.76, 43.93, 46.5),
    ("CUTOFF", 52.03, 65.70, 67.08, 69.67),
    ("CUTOFF", 110.02, 123.61, 67.08, 69.67),
    ("RES", 84.65, 91.14, 67.08, 69.67),
    ("ATTACK", 153.94, 167.70, 67.08, 69.67),
    ("DECAY/REL", 180.23, 198.79, 67.08, 69.67),
    ("FREQ/", 210.33, 219.27, 67.08, 69.67),
    ("ON", 243.26, 247.99, 62.57, 65.17),
    ("OCTAVE", 63.79, 77.39, 76.70, 79.30),
    ("SEQUENCER", 115.97, 137.14, 76.70, 79.30),
    ("KEYBOARD", 168.31, 187.10, 76.70, 79.30),
    ("CLOCK", 226.52, 238.44, 76.70, 79.30),
    ("BPM", 227.44, 233.48, 87.93, 90.15),
    ("AS-1", 240.51, 251.35, 23.07, 26.97),
    ("ANALOG", 239.97, 251.35, 29.79, 31.86),
    ("SYNTHESIZER", 236.23, 255.02, 32.77, 34.84),
):
    P.text(w, Box(x0, x1, y0, y1), color=WHITE)
for w, bx, by, tx, ty in (
    ("WRITE", (19.63, 33.16), (39.55, 42.53), (22.08, 30.73), (40.02, 42.03)),
    ("BANK", (66.70, 73.80), (36.82, 39.95), (67.46, 73.26), (37.38, 39.36)),
    ("CATEGORY", (101.00, 113.61), (36.82, 39.95), (101.83, 112.99), (37.38, 39.44)),
    ("AMT", (221.56, 227.21), (66.85, 69.90), (222.09, 226.90), (67.41, 69.39)),
    ("SEMITONE-", (51.65, 66.09), (90.95, 94.05), (52.48, 65.47), (91.51, 93.57)),
    ("SEMITONE+", (75.64, 90.07), (90.95, 94.05), (76.47, 89.54), (91.51, 93.57)),
    ("LOCK SEQ", (131.56, 145.92), (91.52, 94.58), (133.62, 144.01), (92.0, 94.1)),
    ("DIVIDE", (225.68, 233.48), (90.99, 94.05), (226.51, 232.70), (91.55, 93.5)),
    ("RESTART SEQ", (238.60, 252.88), (90.99, 94.05), (239.36, 252.35), (91.55, 93.55)),
):
    P.print("printed_fill", [bx[0], Y(by[0]), bx[1], Y(by[1])], "TOP", color=WHITE, corner_r=0.25)
    P.text(w, Box(*tx, *ty), color=DARK, note="dark letters left open in a white box")
for w, x0, x1, g0, g1 in (
    ("LPF", 47.07, 99.53, 68.28, 78.38),
    ("HPF", 105.06, 128.50, 111.61, 121.96),
    ("ENVELOPES", 149.06, 201.46, 163.45, 186.75),
    ("LFO", 207.04, 230.44, 213.63, 223.83),
    ("FX", 236.02, 255.35, 241.65, 249.61),
):
    P.print(
        "printed_frame", [x0, Y(44.9), x1, Y(71.82)], "TOP", title=w, color=WHITE, line_mm=0.55, corner_r=0.6, gaps_top=[[g0, g1]]
    )
for x, yd in ((218.75, 26.86), (87.77, 56.82), (160.76, 56.82), (189.74, 56.82)):
    P.print(
        "printed_dots",
        [x - 9.4, round(Y(yd) - 9.4, 2), x + 9.4, round(Y(yd) + 9.4, 2)],
        "TOP",
        color=WHITE,
        centre=[x, Y(yd)],
        r_mm=8.84,
        dot_mm=1.0,
        angles_deg=list(range(240, 481, 30)),
        end_dashes=dict(angles_deg=[210, 150], r0=6.8, r1=9.9, w=0.49),
    )
WID = [1.51, 1.47, 1.41, 1.33, 1.22, 1.11, 1.0, 0.89, 0.80, 0.71, 0.66, 0.60, 0.54, 0.47, 0.42, 0.37, 0.33, 0.30, 0.30, 0.30]
for x, way in ((58.77, 1), (116.76, -1)):
    yc, pts = Y(56.82), []
    for i, w in enumerate(WID):
        a = math.radians(way * (217.5 + 15 * i))
        pts.append(
            [
                round(x + (8.83 - w / 2) * math.sin(a), 3),
                round(yc - (8.83 - w / 2) * math.cos(a), 3),
                round(x + (8.83 + w / 2) * math.sin(a), 3),
                round(yc - (8.83 + w / 2) * math.cos(a), 3),
            ]
        )
    P.print(
        "printed_lines",
        [x - 9.6, round(yc - 9.6, 2), x + 9.6, round(yc + 9.6, 2)],
        "TOP",
        color=WHITE,
        points=pts,
        line_mm=1.94,
        shows="scale of 20 short arcs, 15 degrees apart, that grow from 0.30 to 1.51 mm",
        centre=[x, yc],
        r_mm=8.83,
    )
    a = math.radians(way * 150)
    P.print(
        "printed_line",
        (
            [
                round(x + 6.8 * math.sin(a), 2),
                round(yc - 9.95 * math.cos(a), 2),
                round(x + 9.95 * math.sin(a), 2),
                round(yc - 6.8 * math.cos(a), 2),
            ]
            if way > 0
            else [
                round(x + 9.95 * math.sin(a), 2),
                round(yc - 6.8 * math.cos(a), 2),
                round(x + 6.8 * math.sin(a), 2),
                round(yc - 9.95 * math.cos(a), 2),
            ]
        ),
        "TOP",
        color=WHITE,
        points=[[round(x + r * math.sin(a), 3), round(yc - r * math.cos(a), 3)] for r in (6.8, 9.95)],
        line_mm=0.49,
        shows="end dash of the scale",
    )
# signs in the keys, on top of the caps
for w, idk, x0, x1, y0, y1, col in (
    ("SHIFT", "system.shift", 22.08, 30.98, 20.06, 22.43, "#240606"),
    ("GLOBAL", "system.global", 21.75, 31.27, 33.61, 35.93, REDL),
    ("LATCH", "slider.latch", 21.64, 31.26, 54.05, 56.34, REDL),
    ("DOWN", "octave.octave_down", 53.93, 63.78, 84.61, 87.14, REDL),
    ("UP", "octave.octave_up", 80.75, 85.18, 84.61, 87.14, REDL),
    ("HOLD", "keyboard.hold", 161.30, 170.54, 84.61, 87.14, REDL),
    ("ARP", "keyboard.arp", 186.35, 193.30, 84.61, 87.14, REDL),
    ("TAP", "clock.tap", 242.66, 249.00, 84.69, 87.14, REDL),
):
    P.text(w, Box(x0, x1, y0, y1), color=col, on=idk, level=1.54)
P.print(
    "printed_fill",
    [243.34, Y(56.32), 248.31, Y(57.31)],
    "TOP",
    color=REDL,
    corner_r=0.49,
    on="fx.fx_on",
    level=1.54,
    shows="dash with round ends in the FX key",
)
# numbers of the pads, on the sunk film
NUM = {
    1: (63.37, 64.21),
    3: (83.38, 84.76),
    5: (103.48, 104.78),
    6: (123.34, 124.72),
    8: (143.36, 144.66),
    10: (163.30, 165.90),
    12: (183.31, 185.99),
    13: (203.26, 205.93),
    2: (73.92, 75.22),
    4: (93.85, 95.30),
    7: (133.81, 135.19),
    9: (153.83, 155.20),
    11: (173.77, 175.91),
}


def FBox(x0, x1, y0, y1, z=None, h=None):
    """the box round a word that is printed on a sunk face (level at z, or h below the panel)"""
    q = lambda x, yd: W_(x, yd, h if h is not None else level_h(yd, z))
    a, b = q(x0, y0), q(x1, y1)
    d = dict(x0=round(a[0], 2), y0=round(a[1], 2), x1=round(b[0], 2), y1=round(b[1], 2))
    return Shape(
        dict(d, x=(d["x0"] + d["x1"]) / 2, y=(d["y0"] + d["y1"]) / 2, w=d["x1"] - d["x0"], h=round(y1 - y0, 2)),
        "TOP",
        "photo",
        0.1,
        "letters",
    )


for n, (x0, x1) in NUM.items():
    y0, y1 = (125.78, 127.8) if n in WX else (104.63, 106.62)
    P.text(str(n), FBox(x0, x1, y0, y1, z=KZ), color="#3a3a3c" if n in WX else WHITE, on="keybed")
# own neutral text in the display, laid out as on the photographed unit (LIT): x and y_d as in the straight render
P.print(
    "printed_fill",
    list(FBox(120.9, 156.65, 31.42, 37.2, h=OLH).rect),
    "LIT",
    color="#e8ecff",
    corner_r=0.05,
    on="oled",
    shows="light bar of the bottom row, full width",
)
for w, x0, x1, y0, y1, col in (
    ("U1", 121.0, 124.9, 19.4, 22.6, "#e8ecff"),
    ("P01", 129.7, 136.1, 19.4, 22.6, "#e8ecff"),
    ("BPM:", 143.3, 148.8, 20.6, 22.6, "#e8ecff"),
    ("120", 149.1, 154.7, 19.4, 22.6, "#e8ecff"),
    ("Init Sound", 121.0, 141.5, 23.3, 26.6, "#e8ecff"),
    ("LOW PASS", 121.1, 133.2, 28.7, 30.8, "#e8ecff"),
    ("Cutoff", 121.4, 133.4, 32.5, 35.7, "#07080d"),
    ("64", 148.0, 152.2, 32.5, 35.7, "#07080d"),
):
    P.text(
        w,
        FBox(x0, x1, y0, y1, h=OLH),
        src="LIT",
        color=col,
        on="oled",
        note="own example text in the places of a real unit, not printed on it",
    )
P.brand([13.8, Y(7.6), 51.9, Y(14.7)], "TOP", "maker logo")
P.brand([67.3, Y(7.0), 93.9, Y(16.5)], "TOP", "partner logo")
P.brand([234.8, Y(10.4), 255.3, Y(15.0)], "TOP", "series logo")

# ---------------------------------------------------------------- 13. PRINT on the rear and the ends (x as on the top, z above the desk)
BAND = "#cfd2d4"
for w, x0, x1, tx in (
    ("PHONES", 223.94, 243.44, (226.6, 240.6)),
    ("AUDIO OUT", 183.97, 222.47, (193.65, 212.7)),
    ("TRIGGER IN", 162.97, 182.47, (165.4, 180.3)),
    ("MIDI", 97.59, 160.08, (125.25, 132.35)),
    ("USB", 77.05, 95.07, (82.55, 89.45)),
):
    P.print(
        "printed_frame", [x0 + 0.25, 5.855, x1 - 0.25, 35.17], "REAR", face="rear", color=BAND, line_mm=0.5, corner_r=2.2, title=w
    )
    P.print(
        "printed_fill",
        [x0, 31.465, x1, 35.42],
        "REAR",
        face="rear",
        color=BAND,
        corner_r=2.2,
        shows="light title band, its lower corners are square",
    )
    P.print(
        "printed_fill",
        [x0, 31.465, x1, 33.2],
        "REAR",
        face="rear",
        color=BAND,
        corner_r=0.05,
        shows="lower half of the title band",
    )
    P.text(w, Box(tx[0], tx[1], 32.15, 34.65, "REAR", plan=False), face="rear", color="#1b1c1e")
for w, x0, x1, a, b in (
    ("OUT / THRU", 137.1, 152.35, 28.55, 30.6),
    ("IN", 111.8, 114.3, 28.55, 30.6),
    ("R", 211.85, 213.55, 25.8, 27.85),
    ("L", 192.85, 194.3, 25.8, 27.85),
    ("DC IN", 65.65, 73.75, 6.25, 8.55),
    ("5V", 50.25, 53.45, 6.45, 8.3),
):
    P.text(w, Box(x0, x1, a, b, "REAR", plan=False), face="rear", color=BAND)
P.text(
    "\u25b6",
    Box(255.7, 258.5, 24.45, 26.55, "REAR", plan=False),
    face="rear",
    color=BAND,
    note="solid triangle, tip toward the screw beside it; its meaning is not stated in the manual",
)
P.text(
    "\u25c0",
    Box(8.85, 11.7, 24.45, 26.55, "REAR", plan=False),
    face="rear",
    color=BAND,
    note="solid triangle, tip toward the screw beside it",
)
P.print(
    "printed_arc",
    [25.4, 20.7, 28.9, 24.4],
    "REAR",
    face="rear",
    color=BAND,
    centre=[27.15, 22.45],
    r_outer=1.725,
    arcs=[dict(a0=35, a1=325, w0=0.3, w1=0.3)],
    shows="power sign: open ring dia 3.15 (middle of the line)",
)
P.print(
    "printed_line",
    [27.0, 22.7, 27.3, 24.4],
    "REAR",
    face="rear",
    color=BAND,
    points=[[27.15, 22.75], [27.15, 24.4]],
    line_mm=0.3,
    shows="power sign: bar",
)
dia = lambda x: [[x - 1.33, 7.375], [x, 8.70], [x + 1.33, 7.375], [x, 6.05], [x - 1.33, 7.375]]
for x in (62.62, 56.03):
    P.print(
        "printed_line",
        [x - 1.33, 6.05, x + 1.33, 8.7],
        "REAR",
        face="rear",
        color=BAND,
        points=dia(x),
        line_mm=0.2,
        shows="diamond of the polarity sign",
    )
    P.print(
        "printed_line",
        [x - 0.6, 7.27, x + 0.6, 7.48],
        "REAR",
        face="rear",
        color=BAND,
        points=[[x - 0.6, 7.375], [x + 0.6, 7.375]],
        line_mm=0.2,
        shows="minus (right as seen from the front) or plus bar",
    )
P.print(
    "printed_line",
    [55.93, 6.8, 56.13, 7.95],
    "REAR",
    face="rear",
    color=BAND,
    points=[[56.03, 6.8], [56.03, 7.95]],
    line_mm=0.2,
    shows="upright bar of the plus",
)
P.print(
    "printed_line",
    [57.36, 7.27, 61.29, 7.48],
    "REAR",
    face="rear",
    color=BAND,
    points=[[59.3, 7.375], [57.36, 7.375]],
    line_mm=0.2,
    shows="line from the middle dot to the plus: centre is positive",
)
P.print(
    "printed_line",
    [60.4, 7.27, 61.29, 7.48],
    "REAR",
    face="rear",
    color=BAND,
    points=[[61.29, 7.375], [60.4, 7.375]],
    line_mm=0.2,
    shows="line from the minus to the open ring",
)
P.print(
    "printed_dots",
    [58.8, 6.9, 59.8, 7.85],
    "REAR",
    face="rear",
    color=BAND,
    points=[[59.3, 7.375]],
    dot_mm=0.85,
    shows="middle dot",
)
P.print(
    "printed_arc",
    [58.1, 6.2, 60.5, 8.6],
    "REAR",
    face="rear",
    color=BAND,
    centre=[59.3, 7.375],
    r_outer=1.2,
    arcs=[dict(a0=-50, a1=230, w0=0.2, w1=0.2)],
    shows="open ring round the dot",
)
P.print(
    "printed_icon",
    [250.29, 15.71, 253.11, 19.65],
    "REAR",
    face="rear",
    color=BAND,
    icon="padlock with a K",
    shows="padlock sign over the lock slot",
)
for f in ("left", "right"):
    P.brand([47.2, 22.1, 106.9, 30.7], "END", "maker lettering sunk into the end cheek", face=f)

# ---------------------------------------------------------------- 14. SPARE PARTS SHOP
SHOP = "https://instrumentalparts.com/pioneer-dj-spare-parts-cdj-djm-ddj/pioneer-dj-toraiz-synth/djs-sampler-spare-parts/pioneer-toraiz-as-1-analog-synth-spare-parts/"
pic = lambda end: next(r["url"] for r in P.saved if end in r["file"])
P.spare(
    ["knob_pointer", "disc_silver"],
    "DAA1377",
    pic("DAA1377"),
    SHOP,
    "knob with the white line, silver disc fitted, from above and in front",
)
P.spare("disc_silver", "DAH3136", pic("DAH3136"), SHOP, "silver disc on its own")
P.spare("power", "DAC2306", pic("DAC2306"), SHOP, "cap of the power switch with its foot")
P.spare("foot", "VEB1349", pic("foot-rubber-11"), SHOP, "square rubber foot")
P.spare("jack_washer", "DEC2920", pic("DEC2920"), SHOP, "black washer")
P.spare("jack_nut", "NKX2FNI", pic("nut-steel-9"), SHOP, "hexagon nut M12")
P.spare("screw_flat", "DBA1290", pic("2272_2632316"), SHOP, "flat black screw")
P.spare("usb_b", "DKN1237", pic("usb-b-port-jack"), SHOP, "USB B socket")
P.spare("dc_in", "DKN1523", pic("dc-input-connector"), SHOP, "DC socket")

# ---------------------------------------------------------------- 15. PROOF AND WORDS
P.check("height, desk to the top of the knobs", 68.65, 68.6, "SPEC", 0.3)
P.check("depth, front to the rear face of the hook", 177.60, 177.7, "SPEC", 0.3)
P.check(
    "body depth square onto the panel: top render against the value worked out from the side render",
    170.374,
    170.38,
    "TOP+END",
    0.2,
)
P.check("body depth square onto the panel: maker's line drawing p.5 against the side render", 170.85, 170.38, "TOPD+END", 0.4)
P.check("middle of the four 6.3 mm sockets above the desk: side render against rear render", 15.57, 15.56, "END+REAR", 0.5)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="maker's straight render, square onto the 4 degree panel")
CAMN = dict(
    rtop="this photo is squeezed: make it 2200 x 1659 px (height x 1.0146) before anything is laid over it; its distance is fixed by the discs of six knobs, because all other marks lie on one flat face",
    lit="taken from only 0.14 m above the panel; its distance is fixed by the discs of four knobs, because all other marks lie on one flat face",
)
for k in ("angle", "frontup", "rleft", "rright", "rtop", "lit", "rear", "rrear", "behind", "rend", "below"):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(k.upper(), f"work/cam-{k}.json", note=CAMN.get(k))
P.materials = [
    dict(part="top cover, rear flap, front face", material="painted sheet metal (est)", finish=SHEET, color=BLACK, src="RTOP"),
    dict(
        part="chassis, rear wall and bottom",
        material="painted steel sheet (est)",
        finish="smooth matt black",
        color="#1b1c1e",
        src="RREAR",
    ),
    dict(part="end cheeks", material="moulded plastic", finish="fine matt grain, a shade greyer", color="#2a2a2b", src="RRIGHT"),
    dict(part="knobs", material="moulded plastic", finish="satin black", color="#1b1b1c", src="KNOBS"),
    dict(part="silver discs", material="turned aluminium", finish="spun, two bright fans", color="#e2e2e2", src="KNOBS"),
    dict(part="keys", material="frosted plastic", finish="light grey unlit, red or green lit", color=FROST, src="RLEFT"),
    dict(
        part="recess frames", material="moulded plastic", finish="leather-like grain on the slopes", color="#29292a", src="RLEFT"
    ),
    dict(part="touch films", material="printed film", finish="fine matt grain, white pads #d2d2d2", color="#1d1d1e", src="RTOP"),
    dict(part="print on top and rear", material="screen print", finish="matt white, slightly grey", color="#dadada", src="TOP"),
    dict(part="hexagon nuts", material="nickel plated", finish="bright", color="#cfc6b8", src="RREAR"),
    dict(part="jack rings", material="gold plated", finish="polished", color="#d9a642", src="RREAR"),
]
P.specs = dict(
    power="DC 5 V, 1500 mA, from the supplied adaptor (100 to 240 V, 0.4 A in, 5 V 2 A out)",
    weight_kg=pub(1.4, "SPEC"),
    voice="one voice, analog, from the Prophet-6 design",
    programs="F1 to F5 fixed and U1 to U5 for the user, 99 each",
    sequencer="64 steps",
    keys_and_encoders=dict(tact_switch="DSG1079", encoder="DSX1131", power_switch="DSA1037"),
)
P.extra["inside"] = [
    dict(name=n, part_no=k, where=w)
    for n, k, w in (
        ("Main board assembly", "DWX3946", "flat on the six studs of the chassis, carries all rear sockets"),
        ("Panel board PNLB", "DWX3950", "under the knobs and keys"),
        ("Slider board FADB", "DWX3951", "under the slider film"),
        ("Keyboard board KEYB", "DWX3952", "under the keyboard film"),
        ("OLED assembly", "DEA1071", "in the holder under the window"),
        ("Stay (sheet bracket for the shafts)", "DNF2015", "under the panel board"),
        ("Four small plates", "DNF2016", "between inner frame and front lip"),
        ("Holder (ribbed frame under the touch boards)", "DNK6680", "under slider and keyboard"),
        ("Flat cables", "DDD1593, DDD1800, DDD1801", "between the boards"),
        ("Gaskets", "DEC3562, DEC3738", "against the case"),
        ("Sheet", "DEC3734", "on the panel board"),
        ("Board screws", "AMZ30P060FTC, BPZ30P080FNI", "main board, panel board"),
    )
]
P.io = [
    dict(panel="rear", what="Kensington lock slot", count=1),
    dict(panel="rear", what="PHONES 6.3 mm stereo jack", count=1),
    dict(panel="rear", what="AUDIO OUT R and L, 6.3 mm TS", count=2),
    dict(panel="rear", what="TRIGGER IN 6.3 mm TS", count=1),
    dict(panel="rear", what="MIDI OUT/THRU and MIDI IN, 5 pin DIN", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="DC IN 5 V, centre positive", count=1),
    dict(panel="rear", what="cable hook", count=1),
    dict(panel="rear", what="power button", count=1),
]
P.gaps = [
    "Sheet thickness of cover and chassis: not stated anywhere, 1.0 mm estimated from visible edges.",
    "The right end is taken as the mirror image of the left end, which has a straight maker render; a straight photo of a used unit (REND) shows the same outline and screw holes.",
    "Underside: one real photo, solved to about 0.8 mm; feet, studs and screws have that tolerance.",
    "Hidden pieces inside (boards, ribbed frame, brackets) are known from the exploded view with part numbers only, without sizes; see 'inside'.",
    "Jack noses: side render and manual drawing give 8.4 mm out of the wall, the straight top render 10.3, the photo from below 9.7; the first is kept.",
    "Front feet: the maker's rear render shows them 3 mm further out than its line drawing and the real unit; the real unit is kept.",
    "Barrel size of the DC plug: not stated in the manual.",
    "Pixel count of the OLED: not stated by the maker; 128 x 64 follows from the field size and the raster on a photo.",
    "bonedo.de has five more photos of a real unit; its picture host refused our tool, only the links are kept.",
]
P.brief = dict(
    summary="A small desk synthesizer in black sheet metal between two plastic end cheeks: a 4 degree panel with 11 knobs, 11 lit keys, an OLED, a sunk touch slider and a sunk 13 pad touch keyboard, and a steeper front bevel.",
    start_from="TORAIZ SQUID shares the two fluted knobs (DAA1376, DAA1377); TORAIZ SP-16 shares the cheek style.",
    new_shapes=[
        "Sheet cover bent over the front with a lip below",
        "Two sunk frames with mitred sloped sides",
        "Fluted knob with nose and white line, spun disc in the top",
        "Cable hook with a window",
        "Power button between two curved ribs",
    ],
    build_order=[
        "Chassis with studs, feet and rear wall pieces",
        "Cover sheet with openings, rear flap and front face",
        "Inner frames (slider, keyboard, record and play) let into the sheet",
        "Films, pads, display",
        "Keys, shafts, knobs, discs",
        "End cheeks",
        "Screws, hook, guard, print",
    ],
)
P.play = [
    "SHIFT: held for the second functions (white boxes), lit while held.",
    "GLOBAL: opens the settings; with SHIFT it writes the program (flashes).",
    "PROGRAM/BANK, PARAM/CATEGORY, VALUE: endless encoders for the display.",
    "VOLUME: level of AUDIO OUT and PHONES.",
    "LPF CUTOFF and RES, HPF CUTOFF, ATTACK, DECAY/REL: 300 degree pots with a white line.",
    "LFO FREQ/AMT: endless encoder; with SHIFT the amount.",
    "FX ON: both effects on or off, red when on.",
    "LATCH: holds the slider value after the finger leaves.",
    "Touch slider: eight windows show the value from the front (low) to the rear (high).",
    "Touch keyboard: 13 pads play one octave from the lowest key (1) to the octave above (13); white pads are the white keys, outlined pads the black keys.",
    "DOWN, UP: octave; with SHIFT semitone.",
    "Record (red) and play (green): 64 step sequencer; SHIFT with play locks the sequence.",
    "HOLD: holds notes. ARP: arpeggiator.",
    "CLOCK BPM/DIVIDE encoder and TAP; SHIFT with TAP restarts the sequence.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
