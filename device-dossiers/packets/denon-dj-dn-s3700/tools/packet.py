"""DN-S3700 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder; see sources.json)
Places and heights were read from 25 pictures whose cameras were solved together on 1184 printed marks; the scale is the maker's published width.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-dn-s3700"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1 sources -----------------------------------------------------------------------------------------------------------
S = P.source
S(
    "MANUAL",
    url="https://btest.ru/images/Instruk/Denon/CD_player/dn-s3700_manual_en.pdf",
    title="Maker owner's manual: specifications",
    kind="page",
)
S("LEAF", "manual/55590.pdf", page=2, title="Maker leaflet: features and dimensions in inches")
S("EXPL", "service/DNS3700.pdf", page=14, title="Maker service parts list: exploded view of the cabinet and chassis")
S("LIST", "service/DNS3700.pdf", page=15, title="Maker service parts list: names and numbers of the pieces")
S("REVIEW", url="https://www.bonedo.de/artikel/denon-dn-s3700", title="Review with 25 real photos", kind="page")
S(
    "TOP",
    "audiofanzine_denon-dj-dn-s3700-50945.jpg",
    title="Maker picture, straight-on top view, 2.63 px per mm",
    tag="photo",
    tol=0.4,
)
S("PHONE", "6602047.jpg", title="Real photo from almost straight above, 4032 px", tag="photo", tol=0.4)
S("HARD", "imageflux_20261028_173958.jpg", title="Used unit from above", tag="photo", tol=0.5)
S("UNDER", "imageflux_20261028_174012.jpg", title="Used unit, whole underside", tag="photo", tol=1.0)
S("HREAR", "imageflux_20261028_174019.jpg", title="Used unit, rear and underside", tag="photo", tol=0.6)
S("HFRONT", "imageflux_20261028_174039.jpg", title="Used unit, front", tag="photo", tol=0.6)
S("LAST", "googleapis_Last_Denon_DN_S3700.jpg", title="Whole unit from the front right, keys lit", tag="photo", tol=0.3)
S("MON1", "bonedo_Montage1_Denon_DN_S3700.jpg", title="Well without the platter", tag="photo", tol=0.5)
S("MON2", "bonedo_Montage2_Denon_DN_S3700.jpg", title="Platter with the slip sheet", tag="photo", tol=0.4)
S("MON3", "bonedo_Montage3_Denon_DN_S3700.jpg", title="Platter with the slip mat", tag="photo", tol=0.4)
S("MON4", "bonedo_Montage4_Denon_DN_S3700.jpg", title="Record on the platter, clamper being screwed down", tag="photo", tol=0.4)
S("SLOT", "bonedo_Slot-in_Denon_DN_S3700.jpg", title="Front with the CD slot and the platter", tag="photo", tol=0.4)
S("BACK", "bonedo_Backpanel_Denon_DN_S3700.jpg", title="Rear panel and the open well", tag="photo", tol=0.5)
S("HOT", "bonedo_Hotcues_Denon_DN_S3700.jpg", title="Hot start pads and EFFECTS knob close up", tag="photo", tol=0.3)
S("LOOPC", "bonedo_Loop_Denon_DN_S3700.jpg", title="Loop keys close up", tag="photo", tol=0.3)
S(
    "MODUS",
    "bonedo_Modus_Denon_DN_S3700.jpg",
    title="CD, USB and MIDI keys, side light and PARAMETERS knob close up",
    tag="photo",
    tol=0.3,
)
S("EFF", "googleapis_Effects_Denon_DN_S3700.jpg", title="Effect keys and TAP close up", tag="photo", tol=0.3)
S("PARC", "googleapis_Parameters_Denon_DN_S3700.jpg", title="PARAMETERS knob, BACK and PLAYLIST close up", tag="photo", tol=0.3)
S("PFX", "googleapis_PFX_Denon_DN_S3700.jpg", title="Platter edge with BRAKE, DUMP and REVERSE close up", tag="photo", tol=0.3)
S("PMODE", "googleapis_Plattermode_DN_S3700.jpg", title="PLATTER MODE and pitch keys close up", tag="photo", tol=0.3)
S(
    "RANGE",
    "googleapis_Pitchrange_Denon_DN_S3700.jpg",
    title="Pitch fader, KEY ADJUST and PITCH RANGE close up",
    tag="photo",
    tol=0.4,
)
S("DISP", "bonedo_Display_Denon_DN_S3700.jpg", title="Display lit, side lights blue", tag="photo", tol=0.5)
S("TLED", "bonedo_TellerLED_Denon_DN_S3700.jpg", title="Strobe light and dots close up", tag="photo", tol=0.5)
S("BELOW", "bonedo_Teller_unten_Denon_DN_S3700.jpg", title="Platter from below", tag="photo", tol=1.0)
S("FOOTC", "bonedo_unten_Denon_DN_S3700.jpg", title="Foot, side cover and vent holes close up", tag="photo", tol=0.6)
S("DISC", "bonedo_Vinyl_Denon_DN_S3700.jpg", title="Record with its clamper, taken off", tag="photo", tol=0.5)
S("BOX", "bonedo_lieferumfang_Denon_DN_S3700.jpg", title="What is in the box", tag="photo", tol=2)
S("ROUND", "bonedo_abgerundet_Denon_DN_S3700.jpg", title="Front and right side from low down", tag="photo", tol=0.6)
S("REARCU", "marktplaats_eeb1db37-014d-44f0-a8c3-ad2040f58b12.jpg", title="Used unit, sockets close up", tag="photo", tol=0.6)
S(
    "SIDEB",
    "marktplaats_eff565f8-be85-4442-bbec-10be9494c65c.jpg",
    title="Used unit, side wall and underside",
    tag="photo",
    tol=1.0,
)

ph = photo
WALL = "TOP+LAST+SLOT+MON2"
KEYS = "PHONE+LAST+MON2+MON3"
top_ = lambda v, how="printed and moulded edges, cameras solved together", tol=0.3, src="TOP+PHONE": photo(v, src, how, tol)
hgt = lambda v, how="edge read in several solved pictures", tol=0.3, src=KEYS: photo(v, src, how, tol)

# ---- 2 body --------------------------------------------------------------------------------------------------------------
W = pub(320, "MANUAL", "320 (W) x 122 (H) x 357 (D) mm")
D = ph(
    363.4,
    "SLOT+MON2+HFRONT",
    "deepest point, middle of the curved front below the fascia; the straight part of the case is 356.4",
    0.6,
)
H = ph(88.6, "LAST+MON2+SLOT+HFRONT", "desk to the printed top face, from the lower rims of the feet", 0.5)
FOOT = ph(15.6, "HFRONT+SLOT+BACK", "lower edge of the case at the sides", 0.5)
h_ = float(H)
Z = lambda z: h_ + z  # work level (0 = top face) to height above the desk
CX, CY, DF = 160.0, 191.3, 356.4
P.identity = dict(
    brand="Denon DJ",
    model="DN-S3700",
    maker="D&M Holdings Inc.",
    category="media-player",
    decks=1,
    mixer_channels=0,
    year_released=tp(2008, "REVIEW", "announced 2008, in shops 2009; the used unit of UNDER is marked 2009", 1),
    status="discontinued",
    naming='Show as "in the style of a CD and USB player with a turning record platter"; never as the maker\'s product.',
    colours=["black with champagne side covers"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=top_(22, "front corners; the rear corners are 10.5", 1.0),
    published=dict(
        width_mm=W,
        depth_mm=pub(357, "MANUAL", "without the curved middle of the front"),
        height_mm=pub(122, "MANUAL", "to the top of the display housing"),
        weight_kg=pub(5.7, "MANUAL"),
    ),
    measured=dict(
        straight_case_depth_mm=top_(356.4, "rear edge to the straight part of the front", 0.5),
        rear_corner_r_mm=top_(10.5, tol=0.6),
        overall_height_mm=ph(122.0, "LAST+BACK+SLOT", "highest edge of the display housing", 0.6),
        centre_pan_above_desk_mm=ph(7.6, "BACK+HFRONT", "lower edge of the rear plate and of the front lip", 0.8),
    ),
    feet=dict(
        count=4,
        dia_mm=64.3,
        centres_mm=[dict(x=x, y=y) for y in (34.0, 321.9) for x in (38.95, 281.05)],
        shape="two turned metal rings with a dark groove between them, black sole",
    ),
    engine=dict(
        body_color="#101012",
        face_color="#101012",
        top_color="#1a1a1c",
        legend_color="#dcdcdc",
        top_roughness=0.45,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(part="top case", material="ABS (est)", finish="satin black, very fine speckle", color="#1a1a1c", src="PHONE"),
    dict(
        part="front and rear side covers",
        material="aluminium or painted metal (est)",
        finish="fine satin, champagne",
        color="#b9a68e",
        src="SLOT",
    ),
    dict(part="lower chassis", material="sheet steel", finish="light grey, smooth", color="#b9bdc0", src="UNDER"),
    dict(
        part="platter",
        material="die-cast aluminium",
        finish="bright turned rings, black cone with bright dots",
        color="#c4c4c6",
        src="MON2",
    ),
]
P.specs = dict(
    power="AC 120 V 60 Hz or 230 V 50 Hz, 30 W (Japan: 100 V, 18 W on the label)",
    weight_kg=5.7,
    platter="9 inch direct drive platter with a real record, 33 1/3 and 45 rpm, torque 2.5 kg/cm",
    pitch_fader="100 mm travel",
    display="fluorescent tube with two text lines and a wave form",
    media="CD, CD-R/RW, MP3, USB mass storage; USB B for PC and MIDI",
)
P.io = [
    dict(panel="rear", what=w, count=n)
    for w, n in (
        ("RCA LINE OUT, L and R", 2),
        ("RCA DIGITAL OUT", 1),
        ("FADER start, 3.5 mm jack", 1),
        ("RJ45 D-LINK, for a second DN-S3700", 1),
        ("USB type B (PC/MIDI)", 1),
        ("USB type A", 1),
        ("6 pin mini DIN KEYBOARD", 1),
        ("power switch", 1),
        ("fixed mains cord", 1),
    )
] + [dict(panel="front", what="CD slot", count=1)]
P.check("case depth beside the curved front", 356.4, 357, "MANUAL", 0.5)
P.check("overall height, desk to the display housing", 122.0, 122, "MANUAL", 1.0)
P.check("pitch fader scale against the published 100 mm travel", 100.3, 100, "LEAF", 1.0)
P.check("overall width in inches of the leaflet (12.6 in)", 320.0, 320.04, "LEAF", 0.5)


# ---- shapes shared by the case pieces ------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=10):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 3),
        ]
        for k in range(n + 1)
    ]


rel = lambda pts, x, y: [[round(a - float(x), 3), round(b - float(y), 3)] for a, b in pts]
yarc = lambda x: 349.7 + (x - 160) ** 2 / 1366  # front edge of the printed top face: bends back in the middle
BULGE = [
    (62.3, 356.3),
    (77, 357.9),
    (92.6, 359.2),
    (107.7, 360.4),
    (123, 361.1),
    (138, 361.7),
    (153, 362.0),
    (168, 361.8),
    (183, 361.6),
    (198.5, 361.0),
    (213.6, 360.2),
    (228.7, 359.0),
    (243.8, 357.5),
    (259, 356.3),
]


def bulge(x, more=0.0):
    for (a, p), (b, q) in zip(BULGE, BULGE[1:]):
        if a <= x <= b:
            return p + (q - p) * (x - a) / (b - a) + more * (1 - ((x - 160) / 100) ** 2)
    return 356.4


def case(i, rear=0.0, front=0.0, x0=64.6, x1=255.2, notch=True):
    """outline of the case from above, i = how far inside the widest outline"""
    a, b, y0, y1 = i, 320 - i, rear, DF - front
    rr, rf = 10.5 - min(i, 5), 22 - min(i, 5)
    p = arc(a + rr, y0 + rr, rr, 180, 270) + arc(b - rr, y0 + rr, rr, 270, 360) + arc(b - rf, y1 - rf, rf, 0, 90)
    if notch:
        p += (
            [[x1, y1]]
            + [[round(x1 - (x1 - x0) * k / 16, 2), round(yarc(x1 - (x1 - x0) * k / 16), 2)] for k in range(17)]
            + [[x0, y1]]
        )
    return p + arc(a + rf, y1 - rf, rf, 90, 180)


def obround(w, h, n=8):
    r = h / 2
    return [[round(x, 3), round(y, 3)] for x, y in arc(w / 2 - r, 0, r, -90, 90, n) + arc(-w / 2 + r, 0, r, 90, 270, n)]


def dkey(w, d, side, r=0.8):
    """key with one half-round end; side -1: the round end is on the left"""
    R = d / 2 - 0.01
    p = (
        arc(w / 2 - R, 0, R, -90, 90, 12)
        + arc(-w / 2 + r, d / 2 - r, r, 90, 180, 4)
        + arc(-w / 2 + r, -d / 2 + r, r, 180, 270, 4)
    )
    return p if side > 0 else [[-x, y] for x, y in reversed(p)]


def ring(cx, cy, r, n=32):
    return [
        [round(cx + r * math.cos(2 * math.pi * k / n), 3), round(cy + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)
    ]


MX, MY = 160.0, 178.2

# ---- 3 case pieces -------------------------------------------------------------------------------------------------------
P.part(
    "chassis",
    "Main chassis box",
    "chassis",
    dict(
        w=W,
        d=ph(356.4, "TOP+PHONE", "straight part of the case", 0.5),
        h=ph(55.4, "HFRONT+BACK", "from the lower lip to the top case", 0.6),
    ),
    dims=dict(
        lip_h=ph(5.1, "HFRONT+SLOT", "black edge under the side covers", 0.4),
        side_inset=est(1.6, "the covers stand on it, sheet thickness not visible", 0.7),
    ),
    profile=dict(
        kind="solids",
        base="lower edge of the case, 15.6 above the desk",
        solids=[
            dict(xy=rel(case(0.3, 1.7, 0.3), MX, MY), h=5.1),
            dict(xy=rel(case(2.0, 1.7, 2.0), MX, MY), h=50.4, at=[0, 0, 5.0]),
        ],
        c="photo",
        src=WALL,
        tol=0.7,
    ),
    look=dict(type="chassis"),
    material="sheet steel box in a moulded frame (est)",
    colour="#101012",
    finish="satin black where it can be seen",
    detail=["A black lip runs round the lower edge of the case under the champagne covers."],
    maker_part=None,
    refs=[("EXPL", "piece 3, main chassis"), ("HFRONT", "lower lip"), ("ROUND", "lower lip at the corner")],
    build=["Extrude the outline.", "Everything else is fixed to it."],
    unknown=["sheet thickness", "inner frame"],
)
P.part(
    "top_case",
    "Top case, side band",
    "chassis",
    dict(
        w=W,
        d=ph(356.4, "TOP+PHONE", "straight part of the case", 0.5),
        h=ph(15.6, "HFRONT+SLOT+BACK", "black band above the covers, 17.6 with the top face", 0.5),
    ),
    dims=dict(
        well_dia=ph(248.0, "MON1+BACK", "round opening for the platter", 0.6),
        rear_wall_h=ph(
            29.0,
            "BACK+HREAR",
            "rear wall hangs down from the top face, x 30 to 150 and 255 to 290; mean of a view from above and one from below",
            1.5,
        ),
        rear_wall_h_over_sockets=ph(21.5, "BACK+HREAR", "higher edge over the sockets, x 150 to 255", 1.5),
        edge_r=est(1.0, "light line along the edge of the top face", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="17.6 below the top face",
        solids=[
            dict(xy=rel(case(0.0), MX, MY), holes=[rel(ring(CX, CY, 124.0, 72), MX, MY)], h=15.6),
            dict(box=[120, 1.8, 11.4], at=[90 - 160, 0.9 - MY, -11.4], r=0.2),
            dict(box=[105.2, 1.8, 3.9], at=[202.5 - 160, 0.9 - MY, -3.9], r=0.2),
            dict(box=[35, 1.8, 11.4], at=[272.5 - 160, 0.9 - MY, -11.4], r=0.2),
        ],
        c="photo",
        src=WALL,
        tol=0.5,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#141416",
    finish="satin black",
    detail=["One moulding with the top face; kept apart here so that the keys can be let into the 2 mm face."],
    maker_part="403510023000P",
    refs=[
        ("EXPL", "piece 22, top case assembly"),
        ("SLOT", "band over the front cover"),
        ("BACK", "rear edge and the round well"),
    ],
    build=["Extrude the outline, cut the round well.", "Round the upper edge 1 mm."],
    unknown=["wall thickness", "ribs inside"],
)
P.part(
    "top_face",
    "Top case, printed face",
    "plate",
    dict(w=W, d=ph(356.4, "TOP+PHONE", "straight part of the case", 0.5), h=est(2.0, "usual wall of a moulded cover", 0.7)),
    dims=dict(
        front_edge_middle_y=ph(349.7, "TOP+LAST+PFX", "the front edge bends back in the middle", 0.4),
        front_edge_x0=ph(64.6, "HFRONT+SLOT", "corner of the fascia", 0.5),
        front_edge_x1=ph(255.2, "HFRONT+SLOT", "corner of the fascia", 0.5),
        rear_corner_r=top_(10.5, tol=0.6),
        front_corner_r=top_(22, tol=1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rel(case(0.0), MX, MY), holes=[rel(ring(CX, CY, 124.0, 72), MX, MY)], h=1.2),
            dict(xy=rel(case(0.9, 0.9, 0.9), MX, MY), holes=[rel(ring(CX, CY, 124.0, 72), MX, MY)], h=0.8, at=[0, 0, 1.2]),
        ],
        c="photo",
        src="TOP+PHONE",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="satin black with a very fine light speckle, white printing",
    maker_part="403510023000P",
    refs=[("PHONE", "face, printing and openings"), ("TOP", "outline"), ("EXPL", "piece 22-1")],
    build=["Cut one opening for every key.", "Print the legends."],
)
FCY = 352.0


def layer(over, z0, h):
    """plan of the front block where the fascia has come forward by over: the bent edge moved forward, but never past the bowed wall"""
    xs = [64.7 + 190.6 * k / 48 for k in range(49)]
    return dict(
        xy=rel(
            ([[x, 341.0] for x in (xs[0], xs[-1])] if over > 50 else [[x, yarc(x) - 0.02] for x in xs])
            + [[x, bulge(x, 1.2) if over > 50 else min(bulge(x, 1.2), yarc(x) + over)] for x in reversed(xs)],
            160,
            FCY,
        ),
        h=round(h, 3),
        at=[0, 0, round(z0, 3)],
    )


STEP = 1.0  # height of one layer; the fascia comes 1 mm forward for every 1.75 down
SEGS = [layer(99, 8.0, 81.0 - 24 * STEP - 8.0)] + [layer((k + 0.5) * STEP / 1.75, 81.0 - (k + 1) * STEP, STEP) for k in range(24)]
LIPX = [(73, 356.0), (100, 358.3), (130, 360.0), (160, 360.6), (190, 360.0), (220, 358.3), (249, 356.0)]
P.part(
    "front_panel",
    "Front sub panel with the sloping fascia",
    "chassis",
    dict(
        w=ph(190.6, "HFRONT+SLOT", "between the two front covers", 0.6),
        d=ph(14.0, "SLOT+MON2", "from the bent edge of the top face to the front", 1.0),
        h=ph(81.0, "HFRONT+SLOT", "from the lower lip to the top face", 0.8),
    ),
    dims=dict(
        fascia_drop_middle=ph(21.5, "SLOT+MON2+HFRONT", "lower arc of the fascia below the top face", 0.8),
        fascia_slope_deg=ph(60, "SLOT+MON2+HFRONT", "steep, 12 mm forward over 21.5 mm down", 3),
        slot_w=ph(128.4, "SLOT+HFRONT", "from round end to round end", 0.8),
        slot_h=ph(5.3, "SLOT+HFRONT", tol=0.4),
        slot_z=ph(Z(-56.2), "SLOT+HFRONT", "middle of the slot above the desk", 0.6),
        dip_w=ph(57.5, "SLOT+HFRONT", "finger dip under the slot", 1.0),
        dip_bottom_z=ph(Z(-70.3), "SLOT+HFRONT", tol=0.8),
        front_bow=ph(5.7, "TOP+PHONE", "middle of the front stands this far before the corners", 0.4),
        lower_lip_w=ph(176, "HFRONT+SLOT", "black lip under the case", 1.5),
    ),
    profile=dict(
        kind="solids",
        base="lower edge of the lip, 7.6 above the desk",
        solids=SEGS
        + [
            dict(pts=[[round(a + 0.5, 2), round(b + 24.8, 2)] for a, b in obround(128.4, 5.3)], d=16, at=[0, 7.0, 0], cut=True),
            dict(
                pts=[
                    [round(28.75 * math.cos(math.radians(t)) + 0.3, 2), round(20.6 + 9.6 * math.sin(math.radians(t)), 2)]
                    for t in range(180, 361, 12)
                ]
                + [[29.05, 22.6], [-28.45, 22.6]],
                d=3.2,
                at=[0, 10.8, 0],
                cut=True,
            ),
            dict(xy=rel([[a, b] for a, b in LIPX] + [[249, 343.0], [73, 343.0]], 160, FCY), h=8.2),
        ],
        c="photo",
        src="SLOT+MON2+HFRONT",
        tol=0.8,
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#161618",
    finish="fascia satin black, front wall fine matt black",
    detail=[
        "The lens-shaped fascia starts at the bent edge of the top face and meets the bowed front wall in a second arc.",
        "Under the CD slot sits a lens-shaped finger dip with a smooth raised lip.",
        "The maker's name is printed large on the fascia: blank zone.",
    ],
    maker_part="402510059006P",
    refs=[
        ("SLOT", "slot, dip and fascia"),
        ("HFRONT", "whole front"),
        ("EXPL", "piece 19, front sub panel; piece 20, CD mask"),
        ("ROUND", "lip and front from low down"),
    ],
    build=[
        "Extrude the bowed front.",
        "Slope the fascia from the bent edge of the top face down to the bowed wall (1 mm layers here, one smooth face in the model).",
        "Cut the CD slot and the finger dip.",
        "Add the lower lip.",
    ],
    unknown=["felt strip inside the slot"],
)
L1 = (
    [[64.6, 357.1], [22.6, 357.1]]
    + arc(22.6, 335.1, 22, 90, 180, 12)
    + [[0.6, 293.8], [2.1, 293.8]]
    + list(reversed(arc(22.6, 335.1, 20.5, 90, 180, 12)))
    + [[64.6, 355.6]]
)
L2 = (
    [[29.5, -0.9], [11.1, -0.9]]
    + [[a, b] for a, b in reversed(arc(11.1, 9.6, 10.5, 180, 270, 10))]
    + [[0.6, 66.4], [2.1, 66.4]]
    + arc(11.1, 9.6, 9.0, 180, 270, 10)
    + [[29.5, 0.6]]
)
for id_, nm, pts, cxy, wd, no in (
    ("front_cover", "Front side cover", L1, (32.6, 325.0), (64.0, 63.3), "409410003005P"),
    ("rear_cover", "Rear side cover", L2, (15.05, 32.75), (28.9, 67.3), "409410004008P"),
):
    P.part(
        id_,
        nm,
        "panel",
        dict(
            w=ph(wd[0], "HFRONT+SLOT+BACK", "along the front or rear", 0.6),
            d=ph(wd[1], "LAST+SLOT+BACK", "along the side", 0.7),
            h=ph(50.3, "HFRONT+SLOT+BACK", "from 20.7 to 71.0 above the desk", 0.5),
        ),
        dims=dict(
            thickness=est(1.5, "bent sheet, edge not visible", 0.7), corner_r=top_(22 if id_ == "front_cover" else 10.5, tol=1.2)
        ),
        profile=dict(kind="solids", solids=[dict(xy=rel(pts, *cxy), h=50.3)], c="photo", src=WALL, tol=0.7),
        look=dict(type="panel"),
        material="aluminium (est)",
        colour="#b9a68e",
        finish="fine satin, champagne",
        mount="two countersunk screws on the side wall, near its inner end",
        maker_part=no,
        refs=[
            ("EXPL", "pieces 23 and 25"),
            ("FOOTC", "front cover with its two screws"),
            ("SLOT", "colour and edges"),
            ("BACK", "rear cover"),
        ],
        build=["Bend a flat strip round the corner; the right one is the mirror image."],
    )
P.part(
    "side_panel",
    "Side wall between the covers",
    "panel",
    dict(
        w=ph(227.4, "LAST+BACK", "between the covers, y 66.4 to 293.8", 0.8),
        hgt=ph(50.3, "LAST+BACK+ROUND", tol=0.6),
        protrude=est(1.0, "a hair behind the covers", 0.6),
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#131315",
    finish="satin black",
    detail=["The maker's name stands large in the middle: blank zone.", "Two black screws near each end."],
    refs=[("SIDEB", "side wall seen flat"), ("ROUND", "right side wall"), ("FOOTC", "front end of the wall with its screws")],
    build=["Flat plate."],
    unknown=["depth of the step to the covers"],
)
P.part(
    "side_screw",
    "Side wall screw, black",
    "screw",
    dict(dia=ph(7.0, "LAST+BACK", "head", 0.5), h=est(1.0, "flat head, almost flush", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black",
    refs=[("FOOTC", "two black screws beside the cover"), ("SIDEB", "the same"), ("EXPL", "screws of the side wall")],
    build=["Countersunk head with a cross recess."],
)
P.part(
    "cover_screw",
    "Side cover screw, nickel, 3 x 10",
    "screw",
    dict(dia=ph(5.0, "LAST+BACK", "head", 0.5), h=est(0.8, "countersunk, flush", 0.4)),
    look=dict(type="screw"),
    material="steel, nickel plated",
    colour="#c9c3b6",
    finish="bright",
    refs=[("FOOTC", "two screws in the champagne cover"), ("LIST", "screw 3 x 10 CFTS Ni, 8 pieces"), ("SIDEB", "the same")],
    build=["Countersunk head with a cross recess."],
)

VENT = [[94.7 + 14.67 * i, 218.0 + 15.13 * k] for k in range(8) for i in range(10)] + [
    [87.3 + 14.67 * i, 225.6 + 15.13 * k] for k in range(8) for i in range(11)
]
SIDEV = [[257.5 + 14.8 * i, 195.0 + 15.0 * k] for k in range(6) for i in range(4)] + [
    [265.0 + 14.8 * i, 202.5 + 15.0 * k] for k in range(5) for i in range(3)
]
hole = lambda x, y, r, n=12: rel(ring(x, y, r, n), MX, MY)
P.part(
    "bottom_pan",
    "Bottom of the chassis: deep middle pan and two side pans",
    "panel",
    dict(
        w=ph(304, "UNDER", "light grey sheet between the black edges", 2),
        d=ph(352, "UNDER", "rear edge to the front lip", 2),
        h=ph(8.0, "BACK+HFRONT", "the middle pan hangs this far below the side pans", 0.8),
    ),
    dims=dict(
        middle_w=ph(169, "UNDER+BACK", "x 76 to 245", 1.5),
        middle_d=ph(340.5, "UNDER", "y 2.5 to 343", 1.5),
        vent_hole_dia=ph(4.7, "UNDER", tol=0.4),
        vent_pitch_x=ph(14.67, "UNDER", "10 pitches", 0.15),
        vent_pitch_y=ph(7.56, "UNDER", "row to row", 0.1),
        vent_rows=ph(16, "UNDER", "rows of 10 and 11 holes in turn, 168 holes", 0),
        side_vent_holes=ph(39, "UNDER", "11 rows of 4 and 3 on the right hand side", 0),
        hatch_w=ph(9.5, "UNDER", "small bent-in opening at x 292", 1),
        hatch_d=ph(19, "UNDER", "y 104 to 123", 1),
    ),
    profile=dict(
        kind="solids",
        base="7.6 above the desk",
        solids=[
            dict(xy=rel([[8, 3], [75.5, 3], [75.5, 350], [8, 350]], MX, MY), h=1.0, at=[0, 0, 7.0]),
            dict(
                xy=rel([[245.5, 3], [312, 3], [312, 350], [245.5, 350]], MX, MY),
                holes=[hole(x, y, 2.35) for x, y in SIDEV] + [rel([[287.5, 104], [297, 104], [297, 123], [287.5, 123]], MX, MY)],
                h=1.0,
                at=[0, 0, 7.0],
            ),
            dict(
                xy=rel([[76, 2.5], [245, 2.5], [245, 343], [76, 343]], MX, MY), holes=[hole(x, y, 2.35) for x, y in VENT], h=1.0
            ),
            dict(
                xy=rel([[76, 2.5], [245, 2.5], [245, 343], [76, 343]], MX, MY),
                holes=[rel([[77, 3.5], [244, 3.5], [244, 342], [77, 342]], MX, MY)],
                h=7.0,
                at=[0, 0, 1.0],
            ),
        ],
        c="photo",
        src="UNDER",
        tol=1.0,
    ),
    look=dict(type="panel"),
    material="sheet steel",
    colour="#b9bdc0",
    finish="light grey, smooth",
    detail=["Vent field of 168 round holes in staggered rows under the front half, 39 more on the right hand side pan."],
    refs=[("UNDER", "whole underside"), ("SIDEB", "pans and holes"), ("FOOTC", "step beside the foot")],
    build=["Two flat side pans, one deeper middle pan with folded walls.", "Cut the staggered holes."],
    unknown=["how the pans are joined inside"],
)
P.part(
    "bottom_screw",
    "Bottom screw, brass coloured",
    "screw",
    dict(dia=ph(4.6, "UNDER", "head", 0.5), h=est(1.0, "low round head", 0.4)),
    look=dict(type="screw"),
    material="steel, yellow plated",
    colour="#a9823f",
    finish="yellow passivated",
    refs=[("UNDER", "15 screws"), ("SIDEB", "the same"), ("FOOTC", "close up")],
    build=["Low head with a cross recess."],
)
P.part(
    "warning_label",
    "Warning label under the unit",
    "label",
    dict(w=ph(76, "UNDER", tol=1.0), hgt=ph(37, "UNDER", tol=1.0), protrude=est(0.1, "foil", 0.05)),
    look=dict(type="label"),
    material="printed foil",
    colour="#101012",
    finish="black, white printing in two frames",
    printed=["WARNING : SHOCK HAZARD - DO NOT OPEN.", "AVIS : RISQUE DE CHOC ELECTRIQUE - NE PAS OUVRIR."],
    detail=[
        "The lower frame is in Japanese on the unit for Japan; European units carry other text and a yellow laser label beside it."
    ],
    refs=[("UNDER", "label of the unit for Japan"), ("HREAR", "the same"), ("SIDEB", "labels of a European unit")],
    build=["Flat foil."],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(
        dia=ph(64.3, "LAST+MON2+SLOT+BACK", "outer rim, four feet fitted together", 1.2),
        h=ph(15.6, "HFRONT+BACK", "desk to the case", 0.6),
    ),
    dims=dict(
        ring_h=ph(7.0, "HREAR+BACK", "each metal ring", 0.5),
        groove_h=ph(1.5, "HREAR+BACK", "dark gap", 0.4),
        sole_dia=ph(39, "UNDER", "thin round sheet stuck on the black underside", 1.5),
        screw_well_dia=ph(10, "UNDER+HREAR", "round well in the middle", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[5, 0.5], [19.5, 0.5], [19.5, 0], [19.8, 0.5], [31.2, 0.5], [31.2, 1.5], [5, 1.5], [5, 0.5]], colour="#17171a"
            ),
            dict(
                rz=[[4, 1.5], [31.2, 0.4], [31.8, 0.4], [32.15, 0.9], [32.15, 6.7], [31.8, 7.1], [4, 7.1], [4, 1.5]], metal=True
            ),
            dict(cyl=[60.4, 1.6], at=[0, 0, 7.0], colour="#0c0c0d"),
            dict(rz=[[0, 8.6], [31.8, 8.6], [32.15, 9.0], [32.15, 15.2], [31.8, 15.6], [0, 15.6]], metal=True),
        ],
        c="photo",
        src="HREAR+BACK+LAST",
        tol=0.6,
    ),
    look=dict(type="foot"),
    material="two plastic discs with metal rings (est), rubber sole",
    colour="#b7ab98",
    finish="turned metal, warm silver",
    mount="one long screw 4 x 14 through the middle",
    maker_part="407510003008P, 436010023005P",
    refs=[
        ("LIST", "piece 2, FOOT, 8 pieces: two for each foot; piece 1, FOOT SHEET, 4 pieces"),
        ("HREAR", "rings, groove and sole"),
        ("UNDER", "all four from below"),
        ("FOOTC", "close up"),
    ],
    build=["Stack two equal ringed discs with a dark gap.", "Black underside, thin round sheet, screw well in the middle."],
)

# ---- 4 display housing ---------------------------------------------------------------------------------------------------
LEAN = 15.55
P.plane("screen", (103.3, 13.1, Z(31.0)), LEAN, (113.7, 64.9), "LAST+BACK+PHONE+HARD", "glass of the display housing", 0.4)
sy = lambda y: round(y - 41.0, 2)
fz = lambda y: round(31.0 - 0.2783 * (y - 13.1), 2)  # core of the housing, level with the glass; the rim stands 0.5 higher
HOUS = [
    [sy(0.3), 0],
    [sy(2.0), 14],
    [sy(3.6), 27],
    [sy(5.0), 31.2],
    [sy(6.6), 33.0],
    [sy(8.4), 33.3],
    [sy(10.5), fz(10.5)],
    [sy(83), fz(83)],
    [sy(83), 0],
]


def glass(i=0.0):
    pts = [[-56.85 + i, -32.45 + i], [56.85 - i, -32.45 + i]]
    t = []
    for k in range(17):
        x = 56.6 - i - (113.2 - 2 * i) * k / 16
        t.append(
            [
                round(x, 2),
                round((191.3 - math.sqrt(max(0, (130.2 + i) ** 2 - x**2)) - 13.1) / math.cos(math.radians(LEAN)) - 32.45, 2),
            ]
        )
    return pts + t


nx = [0, math.sin(math.radians(LEAN)), math.cos(math.radians(LEAN))]
P.part(
    "display_housing",
    "Display housing",
    "chassis",
    dict(
        w=ph(120.0, "LAST+BACK+TOP", "x 100 to 220", 0.4),
        d=ph(81.1, "LAST+PHONE", "rear foot to the two front corners", 0.6),
        h=ph(33.4, "LAST+BACK+SLOT", "highest edge above the top face", 0.5),
    ),
    dims=dict(
        face_lean_deg=ph(LEAN, "LAST+BACK+PHONE+HARD", "four corners of the glass", 0.4),
        front_arc_r=ph(125.2, "PHONE+LAST+TOP", "front wall follows the platter, centre on the spindle", 0.6),
        front_corner_h=ph(11.6, "LAST+MON2", "height of the front corners", 0.6),
        rear_lean_deg=ph(7, "BACK", "rear wall leans forward", 2),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(side=HOUS, w=119.99), dict(cyl=[250.4, 60], at=[0, round(CY - 41.0, 2), -5], cut=True)],
        c="photo",
        src="LAST+BACK+PHONE",
        tol=0.6,
    ),
    look=dict(type="display_housing"),
    material="ABS (est)",
    colour="#141416",
    finish="gloss black rim, satin sides",
    detail=[
        "Rises out of the top case; the front wall stands upright and follows the platter in an arc.",
        "The maker's name is printed large on the rear wall: blank zone.",
    ],
    refs=[
        ("LAST", "face, rim and right side"),
        ("BACK", "rear wall"),
        ("DISP", "front with the lit glass"),
        ("EXPL", "part of the top case, piece 22; window, piece 56"),
    ],
    build=[
        "Pull the end outline over the width.",
        "Cut the front with a cylinder round the spindle.",
        "Round the rear top edge.",
    ],
)


def rim_out():
    """outer edge of the rim on the face, middle = middle of the glass: rear edge, sides, front edge along the platter"""
    pts = [[-59.9, -35.0], [59.9, -35.0]]
    for k in range(25):
        x = 59.9 - 119.8 * k / 24
        pts.append([round(x, 2), round((191.3 - math.sqrt(125.3**2 - x**2) - 13.1) / math.cos(math.radians(LEAN)) - 32.45, 2)])
    return pts


P.part(
    "display_rim",
    "Rim round the display window",
    "panel",
    dict(
        w=ph(119.8, "LAST+BACK+TOP", "width of the housing", 0.4),
        d=ph(73.4, "LAST+PHONE", "along the face, rear edge to the front corners", 0.8),
        h=ph(0.5, "LAST+BACK+PHONE", "stands above the glass", 0.4),
    ),
    dims=dict(front_arc_r=ph(125.3, "PHONE+LAST+TOP", "round the spindle", 0.6)),
    profile=dict(
        kind="solids", solids=[dict(xy=rim_out(), holes=[glass(-0.1)], h=0.53)], c="photo", src="LAST+BACK+PHONE", tol=0.5
    ),
    look=dict(type="panel"),
    material="ABS (est)",
    colour="#141416",
    finish="gloss black",
    refs=[("LAST", "rim round the glass"), ("DISP", "front with the lit glass"), ("PHONE", "from above")],
    build=["One piece with the housing; kept apart here so that the glass can lie in it."],
)
P.part(
    "window",
    "Display window",
    "lens",
    dict(
        w=ph(113.5, "LAST+PHONE+HARD", "corners of the glass", 0.5),
        d=ph(64.9, "LAST+PHONE+HARD", "upper edge to the lower corners, along the face", 0.6),
        h=est(1.0, "thin clear sheet", 0.4),
    ),
    dims=dict(
        lower_arc_r=ph(130.2, "PHONE+HARD", "lower edge bends round the platter", 1.0),
        depth_middle=ph(50.5, "PHONE+HARD+LAST", "upper edge to the middle of the lower arc, along the face", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=glass(), h=0.9), dict(xy=glass(0.5), h=0.1, at=[0, 0, 0.9])],
        c="photo",
        src="LAST+PHONE+HARD",
        tol=0.6,
    ),
    look=dict(type="lens", style="gloss window"),
    material="dark clear acrylic",
    colour="#0b0708",
    finish="gloss, almost black, dark red where the tube lies behind it",
    maker_part="416510012006P",
    refs=[("DISP", "lit"), ("HARD", "unlit, dark red"), ("LIST", "piece 56, WINDOW"), ("PHONE", "outline")],
    build=["Flat sheet with an arc as lower edge, flush in the rim."],
)
P.part(
    "vfd",
    "Fluorescent display",
    "display",
    dict(
        w=ph(87, "TOP+LAST+HARD", "lit signs run from x 119 to 203", 1.5),
        d=ph(38, "TOP+LAST", "lit signs, along the face", 2),
        h=est(0.1, "drawn on the glass; the tube itself lies behind it", 0.1),
    ),
    look=dict(type="display", style="vfd", color="#dfe9e2", accent="#ff8a1c"),
    material="vacuum fluorescent tube",
    colour="#0d0506",
    finish="dark, white, orange and red signs",
    detail=[
        "From the top: track and time digits with small words over them, a row of mode signs, a position bar, a wave form, two lines of dot matrix text; at the right the A/B loop sign and a turning ring."
    ],
    refs=[("DISP", "lit"), ("TOP", "all signs lit"), ("LAST", "another content"), ("REVIEW", "wave form close up")],
    build=["Image on a plane just over the glass."],
    unknown=["depth behind the glass"],
)
P.part(
    "side_light",
    "Side light bar",
    "lens",
    dict(
        w=ph(4.2, "TOP+PHONE+LAST", "x 94 to 98.2", 0.3),
        d=ph(75.5, "TOP+PHONE+LAST", "y 4 to 79.5", 0.6),
        h=est(0.3, "flush with the top face", 0.3),
    ),
    dims=dict(
        opening_w=est(4.3, "fits closely", 0.3),
        opening_d=est(75.6, "fits closely", 0.3),
        opening_corner_r=est(1.5, "round ends", 0.8),
    ),
    profile=dict(kind="inset", inset=[[0, -1.5], [0, 0.3]], r=1.5, c="photo", src="TOP+LAST", tol=0.3),
    look=dict(type="lens", light="#1f5cff"),
    light=dict(colour="#1f5cff", where="whole bar"),
    material="translucent plastic",
    colour="#8f959b",
    finish="frosted, grey when off",
    maker_part="403510023000P",
    refs=[("DISP", "both bars lit blue"), ("MODUS", "right bar"), ("EXPL", "piece 22-2, guide lens"), ("PHONE", "off")],
    build=["Flat strip let into the face beside the housing."],
)

# ---- 5 platter -----------------------------------------------------------------------------------------------------------
PB = 0.4  # lower edge of the platter over the top face
ROWS = [(114.65, 175, 1.9, 1.5), (116.95, 180, 2.7, 2.2), (119.0, 186, 1.9, 1.5)]
CONE = lambda r: 3.1 + (120.2 - r) * 8.8 / 6.8
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=ph(245.5, "SLOT+LAST+MON2+PMODE+TOP", "outer lip, circles fitted in seven pictures", 0.5),
        h=ph(12.55, "SLOT+LAST+MON2", "lower edge of the lip to the flat top", 0.4),
    ),
    dims=dict(
        cone_bottom_dia=ph(240.4, "SLOT+LAST+MON2+TOP", tol=0.6),
        cone_top_dia=ph(226.8, "SLOT+LAST+MON2+TOP", tol=0.6),
        facet_top_dia=ph(223.2, "MON2", tol=0.8),
        cone_angle_deg=ph(52, "SLOT+LAST+MON2", "against the level", 3),
        dot_rows=3,
        dot_small_dia=ph(1.9, "TOP+PFX", "bright stud", 0.3),
        dot_big_dia=ph(2.7, "TOP+PFX", "bright stud", 0.3),
        dot_rise=est(0.4, "raised studs, seen in the close-up", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="0.4 above the top face",
        solids=[
            dict(
                rz=[
                    [9.0, 9.0],
                    [105.0, 9.0],
                    [110.0, 7.0],
                    [118.0, 0.0],
                    [122.3, 0],
                    [122.75, 0.35],
                    [122.75, 0.8],
                    [120.2, 3.1],
                    [113.4, 11.9],
                    [111.6, 12.55],
                    [9.0, 12.55],
                    [9.0, 9.0],
                ]
            ),
            dict(rz=[[113.55, 11.65], [120.15, 3.12], [120.3, 3.3], [113.6, 11.85], [113.55, 11.65]], colour="#0d0d0e"),
        ],
        dots=[
            dict(r=r, z=round(CONE(r), 3), count=n, first_deg=0.0, dia=a, top_dia=b, rise=0.4, lean_deg=52) for r, n, a, b in ROWS
        ],
        c="photo",
        src="SLOT+LAST+MON2+TOP",
        tol=0.5,
    ),
    look=dict(type="turntable_platter", dot_color="#dcdcde"),
    material="die-cast aluminium",
    colour="#c4c4c6",
    finish="bright turned lip, facet and flat edge; the cone between is satin black with raised bright dots",
    detail=[
        "Three rows of dots, counted by their beat round the edge in two straight-on pictures: 175 small, 180 big, 186 small from the top down. 180 is the figure for 33 1/3 rpm at 50 Hz.",
        "The bright flat edge is only seen without the record.",
        "Underside: open casting with two rings, four posts and a ring magnet of about 77 mm round the hub.",
    ],
    maker_part="469410001001P",
    motion=dict(kind="rotate", axis="z", rpm=[33.333, 45]),
    refs=[
        ("MON2", "platter without the record"),
        ("TLED", "dots close up"),
        ("BELOW", "underside"),
        ("LIST", "piece 57-1, TURN TABLE"),
        ("LEAF", "three rows of strobe dots, 33 and 45 rpm"),
    ],
    build=["Revolve the profile.", "Paint the cone black.", "Add the 541 studs from dots."],
    unknown=["phase between the rows", "sizes of the underside"],
)
HOLES = [(132.5, 129.5), (187.0, 252.5)]
P.part(
    "slip_sheet",
    "Slip sheet",
    "other",
    dict(dia=ph(199.0, "MON2", "edge of the grey sheet", 1.0), h=est(0.5, "thin plastic sheet, edge hardly visible", 0.3)),
    dims=dict(
        hole_dia=ph(29.5, "MON2", "two round holes", 0.8),
        hole_circle_r=ph(67.3, "MON2", "opposite each other", 0.8),
        middle_hole_dia=ph(17, "MON2", "brass ring visible round the spindle", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=ring(0, 0, 99.5, 96),
                holes=[ring(0, 0, 8.6, 24)] + [rel(ring(x, y, 14.75, 28), 159.75, 191.0) for x, y in HOLES],
                h=0.5,
            )
        ],
        c="photo",
        src="MON2",
        tol=0.8,
    ),
    look=dict(type="platter"),
    material="smooth plastic",
    colour="#3a3a3c",
    finish="satin dark grey",
    maker_part="445010078009P",
    refs=[("MON2", "sheet with two holes"), ("LIST", "piece 57-2, SLIP SHEET"), ("BOX", "sheet on the platter")],
    build=["Thin disc with two holes; the platter is open under them."],
)
P.part(
    "slip_mat",
    "Slip mat",
    "other",
    dict(
        dia=ph(199.5, "MON3", "edge of the mat", 1.0), h=est(1.6, "usual felt mat; sheet, mat and record together are 4.2", 0.6)
    ),
    profile=dict(
        kind="solids", solids=[dict(xy=ring(0, 0, 99.75, 96), holes=[ring(0, 0, 8.0, 24)], h=1.6)], c="photo", src="MON3", tol=1.0
    ),
    look=dict(type="platter"),
    material="felt",
    colour="#141416",
    finish="black felt, no print",
    refs=[("MON3", "mat on the platter"), ("BOX", "mat on the floor"), ("LIST", "part of piece 58, analog disc assembly")],
    build=["Flat disc."],
)
P.part(
    "record",
    "Record",
    "other",
    dict(dia=ph(221.0, "SLOT+LAST+TOP", "upper edge", 0.8), h=est(2.1, "sheet, mat and record together are 4.2 thick", 0.6)),
    dims=dict(
        top_above_face=ph(17.2, "LAST+SLOT+HFRONT", "from the clamper and its mirror image in the record", 0.5),
        inner_field_dia=ph(104, "MON4", "smooth middle with a raised ring at its edge", 2),
        lead_in_w=ph(5, "SLOT+TOP", "plain bright rim band", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [7.2, 0],
                    [109.0, 0],
                    [110.5, 0.6],
                    [110.5, 1.0],
                    [109.0, 2.0],
                    [105.4, 2.0],
                    [105.2, 2.1],
                    [52.4, 2.1],
                    [52.1, 2.25],
                    [51.6, 2.25],
                    [51.4, 2.1],
                    [7.2, 2.1],
                    [7.2, 0],
                ]
            )
        ],
        c="photo",
        src="SLOT+LAST+MON4",
        tol=0.5,
    ),
    look=dict(type="platter", style="vinyl"),
    material="vinyl",
    colour="#0e0e10",
    finish="gloss black with fine grooves",
    detail=["A real pressed record without a paper label."],
    maker_part="8P3561000300P",
    refs=[
        ("DISC", "record on its own"),
        ("MON4", "record on the platter"),
        ("LIST", "piece 58, ANALOG DISC SUB ASSY"),
        ("LEAF", "platter with a real record"),
    ],
    build=["Revolve the profile; fine grooves in the normal map."],
    unknown=["size of the middle hole"],
)


def leaf(r0, r1, a0, a1, n=8):
    o = []
    i = []
    for k in range(n + 1):
        t = k / n
        a = math.radians(a0 + (a1 - a0) * t)
        r = r0 + (r1 - r0) * t
        w = 0.3 * math.sin(math.pi * (0.12 + 0.88 * t) if t < 1 else 0) + 0.05
        o.append([round((r + w) * math.sin(a), 3), round(-(r + w) * math.cos(a), 3)])
        i.append([round((r - w) * math.sin(a), 3), round(-(r - w) * math.cos(a), 3)])
    return o + i[::-1]


P.part(
    "clamper",
    "Clamper",
    "other",
    dict(
        dia=ph(44.3, "LAST+SLOT+HARD+PHONE+TOP", "upper rim, fitted in five pictures", 0.5),
        h=ph(5.3, "LAST+SLOT+HFRONT", "rim to its mirror image in the record, halved", 0.4),
    ),
    dims=dict(
        dish_dia=ph(17.8, "HARD+LAST", "smooth round field in the middle", 0.6),
        slot_hole_dia=est(7.4, "the spindle fits closely", 0.4),
        grooves=est(24, "two rings of about twelve comma-shaped grooves", 4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [6.95, 0],
                    [22.15, 0],
                    [22.15, 4.95],
                    [21.8, 5.3],
                    [9.0, 5.3],
                    [8.8, 5.12],
                    [3.7, 5.12],
                    [3.7, 4.75],
                    [6.95, 4.75],
                    [6.95, 0],
                ]
            )
        ]
        + [dict(xy=leaf(11.0, 14.6, a, a + 40), h=0.04, at=[0, 0, 5.29], colour="#7d7f84") for a in range(0, 360, 30)]
        + [dict(xy=leaf(16.2, 20.4, a, a + 32), h=0.04, at=[0, 0, 5.29], colour="#7d7f84") for a in range(12, 372, 30)],
        c="photo",
        src="LAST+SLOT+HARD",
        tol=0.4,
    ),
    look=dict(type="clamper"),
    material="metal, chrome plated",
    colour="#c9cacd",
    finish="mirror chrome",
    detail=["Comma-shaped grooves in two rings swirl round the middle."],
    maker_part=None,
    refs=[
        ("LAST", "top and edge"),
        ("HARD", "from above with the two screws"),
        ("DISC", "on the record"),
        ("EXPL", "piece 58-3, clamper; 58-4, plate under the record"),
    ],
    build=["Revolve the profile.", "Press the comma-shaped grooves."],
    unknown=["exact shape of the grooves"],
)
P.part(
    "clamper_screw",
    "Clamper screw, 2 x 10",
    "screw",
    dict(dia=ph(3.4, "HARD+LAST", "head", 0.4), h=est(0.9, "low head", 0.3)),
    look=dict(type="screw"),
    material="steel, nickel plated",
    colour="#d6d3cb",
    finish="bright",
    refs=[("HARD", "two screws beside the spindle"), ("LIST", "screw 2 x 10 CPS Ni"), ("MON4", "being turned in")],
    build=["Low head with a cross recess."],
)
P.part(
    "spindle",
    "Spindle with its collar",
    "other",
    dict(dia=ph(13.4, "MON2+MON1", "collar", 0.4), h=ph(22.55, "LAST+SLOT+MON2+HARD", "flat top of the platter to the tip", 0.5)),
    dims=dict(
        pin_dia=ph(7.0, "LAST+MON2", "seen against fitted circles", 0.3),
        collar_top_h=ph(8.95, "MON2", "above the flat top of the platter", 0.5),
        grub_hole_dia=ph(2.0, "MON2", "small hole in the side of the collar", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [0, 0],
            [6.7, 0],
            [6.7, 8.6],
            [6.4, 8.95],
            [3.5, 8.95],
            [3.5, 19.05],
            [3.35, 20.1],
            [2.85, 21.2],
            [2.0, 22.0],
            [1.0, 22.45],
            [0, 22.55],
        ],
        c="photo",
        src="LAST+MON2+SLOT",
        tol=0.4,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#b9babd",
    finish="polished pin, turned collar",
    detail=["Two small threaded holes in the top of the collar take the clamper screws, 5.5 mm left and right of the middle."],
    refs=[("MON2", "collar and pin"), ("MON1", "on the bare motor"), ("LAST", "tip")],
    build=["Revolve the profile, drill the two holes."],
)
GRID5 = [(120, 272), (160, 277), (200, 272), (255, 216.5)]
DIAG = [(231.5, 248.5), (87, 225), (87, 158.5)]
MH = (
    [(gx + 6 * i, gy + 6 * j) for gx, gy in GRID5 for i in range(-2, 3) for j in range(-2, 3)]
    + [(gx + 8.2 * i, gy + 8.2 * j) for gx, gy in DIAG for i in (-1, 0, 1) for j in (-1, 0, 1)]
    + [(gx + 4.1 * i, gy + 4.1 * j) for gx, gy in DIAG for i in (-1, 1) for j in (-1, 1)]
)
P.part(
    "well_plate",
    "Motor base plate, floor of the well",
    "panel",
    dict(dia=ph(248.0, "MON1+BACK", "fills the round well", 0.8), h=est(1.5, "sheet metal", 0.6)),
    dims=dict(
        depth_below_face=ph(6.9, "MON1+BACK", "floor read from two opposite sides", 0.4),
        hole_dia=ph(3.4, "MON1", tol=0.4),
        group_pitch=ph(6.0, "MON1", "four groups of 5 x 5 holes", 0.1),
        motor_opening_dia=ph(80, "MON1", "round opening for the motor", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ring(0, 0, 123.9, 72), holes=[ring(0, 0, 40, 36)] + [rel(ring(x, y, 1.7, 10), CX, CY) for x, y in MH], h=1.5),
            dict(cyl=[84, 0.6], at=[0, 0, -2.0], colour="#1d5a3a"),
        ],
        c="photo",
        src="MON1+BACK",
        tol=0.6,
    ),
    look=dict(type="panel"),
    material="sheet steel",
    colour="#19191b",
    finish="satin black",
    detail=["Seven groups of round holes let the sound and air through; three low round caps of about 14 mm behind the motor."],
    refs=[("MON1", "whole floor"), ("BACK", "from the rear"), ("EXPL", "piece 51, motor base")],
    build=["Disc with a round opening, four groups of 25 and three of 13 holes."],
)
P.part(
    "well_cap",
    "Round cap in the well",
    "other",
    dict(dia=ph(14, "MON1+BACK", "three of them", 1.0), h=ph(1.0, "MON1+BACK", "shift between two views", 0.6)),
    look=dict(type="cap"),
    material="rubber or plastic (est)",
    colour="#0f0f10",
    finish="matt black",
    refs=[("MON1", "behind the motor"), ("BACK", "the same from the rear")],
    build=["Low disc."],
)
P.part(
    "well_screw",
    "Screw in the well",
    "screw",
    dict(dia=ph(5.2, "MON1+BACK", "head", 0.6), h=est(1.6, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#1b1b1d",
    finish="black",
    refs=[("MON1", "eleven screws"), ("BACK", "the same from the rear")],
    build=["Pan head with a cross recess."],
)
P.part(
    "motor",
    "Direct drive motor",
    "other",
    dict(
        dia=ph(58.8, "MON1", "black ring on top of the coils", 1.5),
        h=ph(12.7, "MON1", "floor of the well to the top of the ring", 1.0),
    ),
    dims=dict(
        ring_inner_dia=ph(38.8, "MON1", tol=1.5),
        sleeve_dia=ph(17, "MON1+MON2", "brass coloured bearing sleeve", 1.0),
        sleeve_top_h=ph(18.6, "MON1", "above the floor of the well", 1.2),
        poles=est(18, "about eight coil faces on the visible half", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[17, 18.6], colour="#a87535", metal=True),
            dict(rz=[[19.4, 9.7], [29.4, 9.7], [29.4, 12.7], [19.4, 12.7], [19.4, 9.7]]),
            dict(rz=[[21, 0], [27.6, 0], [27.6, 9.8], [21, 9.8], [21, 0]], colour="#3a2a1c"),
        ],
        c="photo",
        src="MON1",
        tol=1.2,
    ),
    look=dict(type="motor"),
    material="steel, copper and plastic",
    colour="#151516",
    finish="black ring, brown coils",
    maker_part=None,
    refs=[("MON1", "without the platter"), ("BACK", "from the rear"), ("LIST", "piece 52, DD MOTOR UNIT")],
    build=["Sleeve, coils and black ring; hidden under the platter in normal use."],
    unknown=["turns and wiring"],
)

# ---- 6 raised plateau with the strobe light ------------------------------------------------------------------------------
PLX, PLY = 160.4, 326.4
PKEYS = [
    ("brake", 127.8, 333.4, 12, 130.0, 326.2),
    ("dump", 160.0, 337.2, 0, 160.5, 329.9),
    ("reverse", 192.7, 333.5, -12, 191.2, 326.6),
]
P.part(
    "plateau",
    "Raised plateau in front of the platter",
    "panel",
    dict(
        w=ph(123.4, "PFX+LAST+PHONE", "outer foot line", 0.5),
        d=ph(46.4, "PFX+LAST+PHONE", "outer foot line", 0.5),
        h=ph(3.1, "PFX+LAST+SLOT", "above the top face", 0.3),
    ),
    dims=dict(
        top_w=ph(110.3, "PFX+LAST+PHONE", tol=0.6),
        slope_w=ph(6.4, "PFX+LAST+PHONE", "side slopes; the front slope is 3.5", 0.6),
        key_opening_w=ph(26, "PFX+LAST", tol=0.5),
        key_opening_d=ph(8, "PFX+LAST", tol=0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [5.8, 3.1]], w=123.4, d=52.0, r=0.4, at=[0, -2.8, 0]),
            dict(cyl=[248.4, 20], at=[round(CX - PLX, 2), round(CY - PLY, 2), -5], cut=True),
        ]
        + [
            dict(xy=obround(26, 8), h=3, at=[round(x - PLX, 2), round(y - PLY, 2), 0.6], turn=r, cut=True)
            for _, x, y, r, _, _ in PKEYS
        ],
        c="photo",
        src="PFX+LAST+PHONE",
        tol=0.5,
    ),
    look=dict(type="panel"),
    material="ABS (est), one piece with the top case",
    colour="#1a1a1c",
    finish="satin black",
    refs=[("PFX", "plateau close up"), ("LAST", "slopes"), ("PHONE", "from above")],
    build=["Low block with sloping sides, cut round for the platter.", "Cut three key openings."],
)
SEC = lambda r0, r1, a: [
    [round(r * math.sin(math.radians(t)), 3), round(r * math.cos(math.radians(t)) - 126.0, 3)]
    for r, L in ((r1, [-a + 2 * a * k / 14 for k in range(15)]), (r0, [a - 2 * a * k / 14 for k in range(15)]))
    for t in L
]
P.part(
    "strobe_lens",
    "Strobe light window",
    "lamp",
    dict(
        w=ph(56, "PFX+TLED+TOP", "x 132 to 188", 1.5),
        d=ph(3.2, "PFX+TLED", "narrow arc along the platter", 0.8),
        h=est(3.0, "level with the plateau", 0.5),
    ),
    dims=dict(arc_r=ph(126, "PFX+TLED+TOP", "round the spindle", 1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=SEC(124.4, 127.6, 12.9), h=3.15, colour="#ff3a2a", glow=0.6)],
        c="photo",
        src="PFX+TLED",
        tol=0.8,
    ),
    look=dict(type="strobe_light", light="#ff3a2a"),
    light=dict(colour="#ff3a2a", where="shines on the dots of the platter"),
    material="clear plastic",
    colour="#c9b7b4",
    finish="frosted, red when lit",
    maker_part="403510023000P",
    refs=[("TLED", "lit red"), ("PFX", "along the platter"), ("EXPL", "piece 22-3, strobe lens")],
    build=["Curved strip at the rear edge of the plateau."],
)
P.part(
    "plateau_key",
    "BRAKE, DUMP and REVERSE key",
    "button",
    dict(
        w=ph(25.0, "PFX+LAST+PHONE", tol=0.4),
        d=ph(7.0, "PFX+LAST+PHONE", tol=0.3),
        h=ph(1.5, "PFX+LAST", "above the plateau", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=obround(25, 7), h=3.3, at=[0, 0, -2.2]), dict(xy=obround(24.2, 6.2), h=0.4, at=[0, 0, 1.1])],
        c="photo",
        src="PFX+LAST",
        tol=0.4,
    ),
    look=dict(type="button", style="flat obround"),
    material="plastic with a printed top",
    colour="#17171a",
    finish="satin black, white word",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
    maker_part="481510010004P",
    refs=[("PFX", "three keys close up"), ("LAST", "heights"), ("LIST", "piece 44, M-BUTTON (3PR)")],
    build=["Obround prism with a small bevel."],
)
P.part(
    "plateau_led",
    "Small light bar",
    "led",
    dict(w=ph(5.5, "PFX+PHONE", tol=0.3), d=ph(2.0, "PFX+PHONE", tol=0.3), h=est(0.2, "almost flush", 0.2)),
    look=dict(type="led", shape="rect", light="#ffb21c"),
    light=dict(colour="#ffb21c", where="whole bar"),
    material="clear plastic",
    colour="#4a4a4c",
    finish="smoked",
    maker_part="481510016002P",
    refs=[("PFX", "bars behind the keys"), ("TOP", "two of them lit"), ("LIST", "piece 35, BUTTON LENS (RECTANGLE), 3 pieces")],
    build=["Small flush bar."],
)

# ---- 7 keys --------------------------------------------------------------------------------------------------------------
press = lambda t=0.4: dict(kind="press", axis="z", travel_mm=est(t, "tact or rubber switch under the key", 0.3))
CREAM = "#e9e6dc"
P.part(
    "bar_pocket",
    "Pocket of a label bar",
    "other",
    dict(
        w=ph(73.6, "TOP+PHONE+HOT", "opening for three keys", 0.4),
        d=ph(9.3, "TOP+PHONE+HOT", tol=0.3),
        h=est(0.2, "dark floor of the pocket", 0.2),
    ),
    dims=dict(
        opening_w=ph(73.6, "TOP+PHONE+HOT", tol=0.4),
        opening_d=ph(9.3, "TOP+PHONE+HOT", tol=0.3),
        opening_corner_r=ph(4.6, "TOP+PHONE+HOT", "round ends", 0.3),
    ),
    profile=dict(kind="solids", solids=[dict(xy=obround(73.4, 9.1), h=0.2)], c="photo", src="TOP+PHONE", tol=0.4),
    look=dict(type="pocket"),
    material="ABS (est)",
    colour="#060607",
    finish="dark",
    refs=[("HOT", "gap round the bar"), ("PHONE", "from above")],
    build=["Dark floor under the keys."],
)


def bar(wd, end):
    if end == 0:
        return [[-wd / 2, -4.3], [wd / 2, -4.3], [wd / 2, 4.3], [-wd / 2, 4.3]]
    p = arc(wd / 2 - 4.3, 0, 4.3, -90, 90, 10) + [[-wd / 2, 4.3], [-wd / 2, -4.3]]
    return p if end > 0 else [[-x, y] for x, y in reversed(p)]


for id_, wd, end, nm in (("bar_key_l", 23.6, -1, "left"), ("bar_key_m", 23.9, 0, "middle"), ("bar_key_r", 24.1, 1, "right")):
    P.part(
        id_,
        f"Label bar key, {nm}",
        "button",
        dict(
            w=ph(wd, "PHONE+TOP+HOT", tol=0.4),
            d=ph(8.6, "PHONE+TOP+HOT", tol=0.3),
            h=ph(1.0, "HOT+LAST+MON3", "above the face", 0.3),
        ),
        profile=dict(kind="solids", solids=[dict(xy=bar(wd, end), h=2.8, at=[0, 0, -1.8])], c="photo", src="PHONE+HOT", tol=0.4),
        look=dict(type="button", style="flat bar"),
        material="plastic with a printed top",
        colour="#1b1b1e",
        finish="satin black, white words",
        motion=press(),
        maker_part={"l": "411510066008P", "m": "411510066008P", "r": "411510066008P"}[id_[-1]],
        detail=[
            "Three keys hang on one strip; the four strips of the unit differ only in their printing (411510066008P, 015P, 022P, 039P)."
        ],
        refs=[("HOT", "bar close up"), ("PHONE", "from above"), ("LIST", "pieces 31 to 34, M-BUTTON (3PS)")],
        build=["Flat key; the outer end is half round."],
    )


def pad(id_, nm, col, light, src):
    P.part(
        id_,
        nm,
        "pad",
        dict(
            w=ph(18.3, "PHONE+HOT+MON3", tol=0.3),
            d=ph(15.2, "PHONE+HOT+MON3", tol=0.3),
            h=ph(2.5, "HOT+MON3+LAST", tol=0.3),
            corner_r=ph(2.2, "PHONE+HOT", tol=0.5),
        ),
        dims=dict(
            opening_w=ph(20.4, "PHONE+HOT", tol=0.3),
            opening_d=ph(17.4, "PHONE+HOT", tol=0.3),
            opening_corner_r=ph(3.0, "PHONE+HOT", tol=0.6),
        ),
        profile=dict(
            kind="solids",
            solids=[dict(inset=[[-0.3, -1.9], [0, 0.2], [0.2, 1.9], [0.8, 2.5]], w=18.3, d=15.2, r=2.2)],
            c="photo",
            src="HOT+MON3",
            tol=0.4,
        ),
        look=dict(type="performance_pad", light=light) if light else dict(type="performance_pad"),
        light=dict(colour=light, where="whole key") if light else None,
        material="silicone rubber",
        colour=col,
        finish="matt",
        motion=press(1.0),
        maker_part="411010083008P",
        refs=[(src, "close up"), ("PHONE", "from above"), ("LIST", "piece 36, RUBBER-BUTTON 123, one rubber sheet")],
        build=["Soft block with rounded top edge."],
    )


pad("pad", "Rubber pad, white", CREAM, "#7be31a", "HOT")
pad("pad_black", "EXIT/RELOOP pad, black", "#1d1d20", None, "LOOPC")
P.part(
    "face_led",
    "Round light",
    "led",
    dict(dia=ph(2.4, "PHONE+HOT", tol=0.3), h=est(0.2, "almost flush", 0.2)),
    look=dict(type="led", light="#ff9a1c"),
    light=dict(colour="#ff9a1c", where="lens"),
    material="clear plastic",
    colour="#2b2b2d",
    finish="smoked",
    refs=[("HOT", "between pads and bar"), ("PHONE", "from above")],
    build=["Small flush lens."],
)
KN = [[0, -1.6], [8.0, -1.6], [7.9, -1.2], [7.35, 9.1], [7.05, 9.7], [0, 9.7]]
P.part(
    "effects_knob",
    "EFFECTS knob",
    "encoder",
    dict(
        dia=ph(15.9, "HOT+LAST+MON3+BACK+HARD", "foot of the flutes", 0.3),
        h=ph(9.7, "HOT+LAST+MON2+MON3+MON4+BACK+HARD", "seven pictures fitted together", 0.3),
        top_dia=ph(14.4, "HOT+LAST+MON2+MON3+MON4+BACK+HARD", tol=0.3),
    ),
    dims=dict(
        foot_below_face=ph(1.4, "HOT+LAST+BACK", "it starts in the hollow of the light ring", 0.5),
        flutes=est(20, "seven points counted on the front third", 3),
        flute_depth=est(0.5, "seen at the lower edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=KN)]
        + [
            dict(
                cyl=[1.3, 14],
                at=[round(8.15 * math.sin(2 * math.pi * k / 20), 3), round(8.15 * math.cos(2 * math.pi * k / 20), 3), -2.5],
                axis=[round(-0.055 * math.sin(2 * math.pi * k / 20), 4), round(-0.055 * math.cos(2 * math.pi * k / 20), 4), 1],
                cut=True,
            )
            for k in range(20)
        ],
        c="photo",
        src="HOT+LAST+BACK",
        tol=0.3,
    ),
    look=dict(type="encoder", style="fluted metal", cap_color="#a5a6a9", ribs=20),
    material="plastic, metal coloured",
    colour="#97989b",
    finish="silver grey, flat matt top, fluted side",
    motion=dict(kind="rotate", axis="z", endless=True),
    maker_part="412510042005P",
    refs=[("HOT", "knob close up"), ("MON3", "side"), ("LIST", "piece 54, KNOB")],
    build=["Revolve, cut the flutes."],
)
P.part(
    "parameters_knob",
    "PARAMETERS knob, press for ENTER",
    "encoder",
    dict(
        dia=ph(19.0, "PARC+LAST+BACK", "foot", 0.6),
        h=ph(11.4, "PARC+LAST+MON2+BACK", tol=0.4),
        top_dia=ph(15.6, "PARC+LAST+MON2+BACK+HARD", tol=0.4),
    ),
    dims=dict(
        ledge_dia=ph(18.4, "PARC+LAST+MON2+BACK", "step half way up", 0.5),
        ledge_h=ph(5.5, "PARC+LAST+MON2+BACK", tol=0.4),
        foot_below_face=ph(1.5, "PARC+BACK", tol=0.6),
    ),
    profile=dict(
        kind="revolve",
        rz=[[0, -1.5], [9.5, -1.5], [9.2, 5.3], [9.0, 5.6], [8.55, 5.75], [8.55, 6.2], [8.15, 10.6], [7.75, 11.4], [0, 11.4]],
        c="photo",
        src="PARC+LAST+BACK",
        tol=0.4,
    ),
    look=dict(type="encoder", style="turned metal", cap_color="#cfd0d2"),
    material="aluminium",
    colour="#c6c7c9",
    finish="turned, bright fan highlights on the flat top",
    motion=dict(kind="rotate and press", axis="z", endless=True, press_mm=est(0.5, "encoder with a switch", 0.3)),
    maker_part="412510044001P",
    refs=[("MODUS", "knob close up"), ("PARC", "lit ring"), ("LIST", "piece 53, SELECT KNOB ASSY")],
    build=["Revolve the profile with its step."],
)
P.part(
    "knob_ring",
    "Light ring under a knob",
    "lens",
    dict(dia=ph(27.0, "HOT+PARC+TOP", "outer edge", 0.4), h=est(0.2, "outer edge 0.5 below the face", 0.2)),
    dims=dict(
        hollow_depth=ph(1.5, "HOT+BACK", "falls inward like a dish", 0.6),
        inner_dia=est(19.6, "just wider than the larger knob", 0.8),
        opening_dia=ph(27.4, "HOT+PARC", tol=0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [8.2, -1.7],
                    [10.0, -1.7],
                    [13.0, -0.4],
                    [13.5, -1.0],
                    [13.5, 0.15],
                    [12.9, 0.15],
                    [9.9, -1.4],
                    [8.2, -1.4],
                    [8.2, -1.7],
                ]
            )
        ],
        c="photo",
        src="HOT+BACK+PARC",
        tol=0.4,
    ),
    look=dict(type="lens", light="#2f6bff"),
    light=dict(colour="#2f6bff", where="whole ring"),
    material="translucent plastic",
    colour="#9da1a4",
    finish="frosted grey, blue when lit",
    maker_part="481510008001P, 481510015009P",
    refs=[("HOT", "left ring lit"), ("PARC", "right ring lit"), ("LIST", "pieces 39 and 40, CIRCLE LENS L and R")],
    build=["Shallow dish ring."],
)
P.part(
    "lever",
    "FWD / BOTH lever",
    "lever",
    dict(
        w=ph(9.0, "LAST+MON4+BACK+PHONE", "x 55.7 to 64.7", 0.3),
        d=ph(14.0, "TOP+PHONE", "drum in the opening", 0.8),
        h=ph(9.9, "LAST+MON4+BACK+HARD+TOP", "tip of the blade", 0.5),
    ),
    dims=dict(
        opening_w=ph(12.8, "TOP+PHONE+LAST", tol=0.4),
        opening_d=ph(18.0, "TOP+PHONE+LAST", tol=0.4),
        opening_corner_r=ph(2.0, "TOP+PHONE", tol=0.5),
        blade_thickness=est(1.8, "light line on the tip", 0.5),
        swing=ph(7.5, "TOP+BACK+HARD", "tip moves from y 84 to 92", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [round(7.0 * math.cos(math.radians(t)), 2), round(-3.4 + 4.0 * math.sin(math.radians(t)), 2)]
                    for t in range(0, 181, 12)
                ],
                w=9.0,
            ),
            dict(side=[[-1.5, 0], [1.5, 0], [0.9, 9.5], [0.5, 9.9], [-0.5, 9.9], [-0.9, 9.5]], w=9.0),
        ],
        c="photo",
        src="LAST+MON4+HARD",
        tol=0.6,
    ),
    look=dict(type="paddle_lever"),
    material="plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(
        kind="tilt",
        axis="x",
        range_deg=est(40, "tip moves about 7.5 at 10 above its drum", 10),
        positions=["FWD", "middle", "BOTH"],
    ),
    maker_part="00D1131950002",
    refs=[
        ("HOT", "lever beside the knob"),
        ("MON4", "blade from the front"),
        ("LIST", "piece 45, TOGGLE SW KNOB"),
        ("PHONE", "from above"),
    ],
    build=["Drum with a thin upright blade."],
)


def soft(id_, nm, w, d, h, r, shape, opening, no, listed, refs, col="#1a1a1c", light=None, tol=0.4, src=KEYS, **kw):
    ow, od, orr = opening if opening else (None,) * 3
    P.part(
        id_,
        nm,
        "button",
        dict(w=ph(w, src, tol=tol), d=ph(d, src, tol=tol), h=ph(h, src, tol=0.3), corner_r=ph(r, src, tol=0.6)),
        dims=(
            dict(opening_w=ph(ow, src, tol=tol), opening_d=ph(od, src, tol=tol), opening_corner_r=ph(orr, src, tol=0.6))
            if ow
            else {}
        ),
        profile=shape,
        look=dict(type="button", style=kw.pop("style", "soft"), **({"light": light} if light else {})),
        light=dict(colour=light, where=kw.pop("where", "whole key")) if light else None,
        colour=col,
        material=kw.pop("material", "silicone rubber"),
        finish=kw.pop("finish", "matt"),
        motion=press(kw.pop("travel", 0.8)),
        maker_part=no,
        refs=refs + ([("LIST", listed)] if listed else []),
        build=kw.pop("build", ["Rounded block."]),
        **kw,
    )


ins = lambda w, d, r, h, src=KEYS: dict(
    kind="solids",
    solids=[dict(inset=[[-0.2, -1.9], [0, 0], [0.15, h - 0.6], [0.7, h]], w=w, d=d, r=r)],
    c="photo",
    src=src,
    tol=0.4,
)


def corners(w, d, rs, n=6):
    """rounded box with its own radius at each corner: rs = rear left, rear right, front right, front left (piece not yet turned)"""
    out = []
    for sx, sy, a0, r in ((-1, -1, 180, rs[0]), (1, -1, 270, rs[1]), (1, 1, 0, rs[2]), (-1, 1, 90, rs[3])):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            out.append([round(sx * (w / 2 - r) + r * math.cos(a), 3), round(sy * (d / 2 - r) + r * math.sin(a), 3)])
    return out


for id_, nm, w_, rs, words in (
    ("mode_key_cd", "CD key", 14.7, (1.2, 1.2, 1.6, 3.6), "rounded most at the end away from USB, on the platter side"),
    ("mode_key_usb", "USB key", 14.7, (1.2, 1.2, 1.6, 1.6), "four small corners"),
    ("mode_key_midi", "MIDI key", 14.6, (1.2, 1.2, 4.0, 1.6), "rounded most at the end away from USB, on the platter side"),
):
    soft(
        id_,
        nm,
        w_,
        12.0,
        2.0,
        1.6,
        dict(
            kind="solids",
            solids=[
                dict(xy=corners(w_, 12.0, rs), h=3.3, at=[0, 0, -1.9]),
                dict(xy=corners(w_ - 0.5, 11.5, [r - 0.2 for r in rs]), h=0.35, at=[0, 0, 1.4]),
                dict(xy=corners(w_ - 1.2, 10.8, [r - 0.4 for r in rs]), h=0.25, at=[0, 0, 1.75]),
            ],
            c="photo",
            src="MON2+LAST",
            tol=0.4,
        ),
        (w_ + 0.2, 12.4, 1.8),
        "411010047002P",
        "piece 38, RUBBER BUTTON (SELECT)",
        [("MODUS", "three keys close up"), ("MON2", "outline and height"), ("PHONE", "from above")],
        CREAM,
        "#ff3b30",
        src="MON2+LAST+MODUS",
        build=[f"Block with its own radius at each corner: {words}."],
    )
soft(
    "transport_key",
    "CUE and PLAY/PAUSE key",
    30.4,
    22.6,
    3.1,
    1.5,
    ins(30.4, 22.6, 1.5, 3.1),
    (32.4, 24.6, 2.2),
    "411010043000P",
    "piece 37, RUBBER BUTTON (PP&T)",
    [("LAST", "both keys"), ("MON3", "CUE key"), ("SLOT", "PLAY key from the front")],
    CREAM,
    "#2fe07a",
    travel=1.0,
    where="whole key; CUE orange, PLAY green",
)
OBR = lambda w, d, h, i=0.4: dict(
    kind="solids",
    solids=[
        dict(xy=obround(w + 0.6, d + 0.6), h=1.9, at=[0, 0, -1.9]),
        dict(xy=obround(w, d), h=h - i),
        dict(xy=obround(w - 2 * i, d - 2 * i), h=i, at=[0, 0, h - i]),
    ],
    c="photo",
    src="PARC+MODUS+PHONE",
    tol=0.4,
)
soft(
    "list_key",
    "BACK and PLAYLIST key",
    20.6,
    10.9,
    2.45,
    5.4,
    OBR(20.6, 10.9, 2.45),
    (22.4, 12.6, 6.3),
    "411010047002P",
    "piece 38, RUBBER BUTTON (SELECT)",
    [("MODUS", "BACK key"), ("PARC", "both keys")],
    CREAM,
    "#55b7ff",
    src="PARC+MODUS+PHONE+LAST",
)


def dshape(w, d, side, h):
    return dict(
        kind="solids",
        solids=[
            dict(xy=dkey(w, d, side), h=h + 1.9 - 0.4, at=[0, 0, -1.9]),
            dict(xy=dkey(w - 0.8, d - 0.8, side), h=0.4, at=[0, 0, h - 0.4]),
        ],
        c="photo",
        src=KEYS,
        tol=0.4,
    )


for id_, nm, w, d, h, side, no, listed, r1, r2 in (
    ("loop_minus", "Loop cut minus key", 12.4, 11.0, 1.4, -1, "411510050003P", "pieces 42 and 43, M-BUTTON (2P)", "EFF", "HOT"),
    ("loop_plus", "Loop cut plus key", 12.2, 11.0, 1.4, 1, "411510050003P", "pieces 42 and 43, M-BUTTON (2P)", "EFF", "HOT"),
    (
        "search_back",
        "Fast search back key",
        12.3,
        10.7,
        1.5,
        -1,
        "411510050010P",
        "pieces 42 and 43, M-BUTTON (2P)",
        "MON3",
        "MON4",
    ),
    (
        "search_fwd",
        "Fast search forward key",
        12.2,
        10.7,
        1.5,
        1,
        "411510050010P",
        "pieces 42 and 43, M-BUTTON (2P)",
        "MON3",
        "MON4",
    ),
    ("bend_minus", "Pitch bend minus key", 13.3, 12.8, 2.5, -1, None, None, "PMODE", "SLOT"),
    ("bend_plus", "Pitch bend plus key", 13.3, 12.8, 2.5, 1, None, None, "PMODE", "SLOT"),
):
    own = id_.startswith("loop")
    soft(
        id_,
        nm,
        w,
        d,
        h,
        round(d / 2 - 0.05, 2),
        dshape(w, d, side, h),
        (14.5, 13.0, 3.0) if own else None,
        no,
        listed,
        [(r1, "key close up"), (r2, "height"), ("PHONE", "from above")],
        material="plastic",
        finish="satin black, white sign",
        travel=0.4,
        build=["Block with one half-round end."],
    )
P.part(
    "search_pocket",
    "Pocket of the fast search keys",
    "other",
    dict(
        w=ph(36.5, "PHONE+MON3+MON4", "x 6 to 42.5", 0.6),
        d=ph(15.5, "PHONE+MON3+MON4", "y 246.5 to 262", 0.6),
        h=est(0.3, "dark floor", 0.2),
    ),
    dims=dict(
        opening_w=ph(36.5, "PHONE+MON3", tol=0.6),
        opening_d=ph(15.5, "PHONE+MON3", tol=0.6),
        opening_corner_r=ph(7.7, "PHONE+MON3", tol=0.8),
        depth=est(1.5, "shadow round the keys", 0.7),
    ),
    profile=dict(kind="solids", solids=[dict(xy=obround(36.3, 15.3), h=0.3)], c="photo", src="PHONE+MON3", tol=0.6),
    look=dict(type="pocket"),
    material="ABS (est)",
    colour="#0a0a0b",
    finish="satin black",
    refs=[("MON3", "pocket round both keys"), ("PHONE", "from above")],
    build=["Obround sunk field."],
)
P.part(
    "bend_pocket",
    "Pocket of the pitch bend keys",
    "other",
    dict(
        w=ph(37.0, "PHONE+PMODE+SLOT", "x 277.5 to 314.5", 0.6),
        d=ph(18.5, "PHONE+PMODE+SLOT", "y 319.5 to 338", 0.6),
        h=est(0.3, "dark floor", 0.2),
    ),
    dims=dict(
        opening_w=ph(37.0, "PHONE+PMODE", tol=0.6),
        opening_d=ph(18.5, "PHONE+PMODE", tol=0.6),
        opening_corner_r=ph(9.2, "PHONE+PMODE", tol=0.8),
        depth=est(1.5, "shadow round the keys", 0.7),
    ),
    profile=dict(kind="solids", solids=[dict(xy=obround(36.8, 18.3), h=0.3)], c="photo", src="PHONE+PMODE", tol=0.6),
    look=dict(type="pocket"),
    material="ABS (est)",
    colour="#0a0a0b",
    finish="satin black",
    refs=[("PMODE", "pocket round both keys"), ("SLOT", "from the front"), ("PHONE", "from above")],
    build=["Obround sunk field."],
)


def roundkey(id_, nm, dia, h, hole_, col, no, refs, light=None, **kw):
    top = float(h)
    below = min(-2.0, top - 1.2)
    P.part(
        id_,
        nm,
        "button",
        dict(dia=ph(dia, KEYS, tol=0.4), h=ph(h, KEYS, tol=0.3)),
        dims=dict(opening_dia=ph(hole_, KEYS, tol=0.4), **kw.pop("dims", {})),
        profile=dict(
            kind="solids",
            solids=[dict(rz=[[0, below], [dia / 2 + 0.1, below], [dia / 2, top - 0.5], [dia / 2 - 0.5, top], [0, top]])]
            + kw.pop("lens", []),
            c="photo",
            src=KEYS,
            tol=0.4,
        ),
        look=dict(type="button", style=kw.pop("style", "round"), **({"light": light} if light else {})),
        light=dict(colour=light, where=kw.pop("where", "whole key")) if light else None,
        colour=col,
        material=kw.pop("material", "plastic"),
        finish=kw.pop("finish", "satin"),
        motion=press(),
        maker_part=no,
        refs=refs,
        build=["Turned key with a small bevel."],
        **kw,
    )


roundkey(
    "tap_key",
    "TAP key",
    17.3,
    2.45,
    18.6,
    CREAM,
    "411010043000P",
    [("EFF", "key close up"), ("LIST", "piece 37, RUBBER BUTTON (PP&T)"), ("PHONE", "from above")],
    "#ffb030",
    material="silicone rubber",
    finish="matt",
)
roundkey(
    "small_key",
    "Small round key with a light",
    8.9,
    1.5,
    11.0,
    "#1a1a1c",
    "411010067006P",
    [
        ("EFF", "ECHO, FLANGER and FILTER"),
        ("RANGE", "KEY ADJUST and PITCH RANGE"),
        ("LIST", "piece 41, M-BUTTON CIRCLE ASSY, 5 pieces; piece 22-4, button lens, 5 pieces"),
    ],
    "#ff9a1c",
    where="small round lens in the middle",
    lens=[dict(cyl=[2.2, 0.1], at=[0, 0, 1.45], colour="#6b5a48")],
    dims=dict(light_dia=ph(2.2, "EFF+PHONE", tol=0.4)),
    finish="satin black",
)
roundkey(
    "eject_key",
    "DISC EJECT key",
    11.2,
    0.4 - 1.45,
    15.0,
    CREAM,
    None,
    [("SLOT", "key from the front"), ("PHONE", "from above"), ("TOP", "from straight above")],
    dims=dict(top_below_face=ph(1.05, "SLOT+LAST+MON2", "the key lies lower than the face", 0.3)),
)
roundkey(
    "platter_mode_key",
    "PLATTER MODE key",
    12.0,
    2.7,
    15.9,
    CREAM,
    None,
    [("PMODE", "key close up"), ("SLOT", "from the front"), ("PHONE", "from above")],
    "#ff8a1c",
)

# ---- 8 pitch fader -------------------------------------------------------------------------------------------------------
P.part(
    "fader_plate",
    "Fader plate",
    "panel",
    dict(
        w=ph(20.7, "PHONE+LAST+TOP", "x 285.8 to 306.5", 0.4),
        d=ph(122.8, "PHONE+LAST+TOP", "y 189 to 311.8", 0.5),
        h=est(0.3, "thin plate let into the face", 0.3),
    ),
    dims=dict(
        slot_w=ph(2.7, "PHONE+LAST", tol=0.3), slot_len=ph(108.8, "PHONE+LAST", tol=0.6), corner_r=ph(2.0, "PHONE+LAST", tol=0.6)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [round(x * 1.0, 3), round(y, 3)]
                    for x, y in arc(8.35, 59.4, 2, 0, 90, 5)
                    + arc(-8.35, 59.4, 2, 90, 180, 5)
                    + arc(-8.35, -59.4, 2, 180, 270, 5)
                    + arc(8.35, -59.4, 2, 270, 360, 5)
                ],
                holes=[[[-1.15, -53.9], [1.55, -53.9], [1.55, 54.9], [-1.15, 54.9]]],
                h=0.25,
            ),
            dict(box=[2.7, 108.8, 0.05], at=[0.2, 0.5, -1.6], colour="#020202"),
        ],
        c="photo",
        src="PHONE+LAST",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="plastic sheet (est)",
    colour="#222225",
    finish="fine grain, white scale",
    maker_part="422510027003P",
    refs=[("RANGE", "plate and scale close up"), ("LAST", "slot"), ("LIST", "piece 26, FADER PLATE"), ("PHONE", "from above")],
    build=["Thin plate with the slot."],
)
CAP = [
    [-10.2, 1.5],
    [10.2, 1.5],
    [10.2, 3.9],
    [9.2, 4.6],
    [7.0, 5.3],
    [5.0, 6.8],
    [3.4, 8.8],
    [2.5, 10.9],
    [2.2, 11.3],
    [-2.2, 11.3],
    [-2.5, 10.9],
    [-3.4, 8.8],
    [-5.0, 6.8],
    [-7.0, 5.3],
    [-9.2, 4.6],
    [-10.2, 3.9],
]
P.part(
    "fader_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(15.9, "LAST+SLOT+MON2+TOP", "x 288.4 to 304.3", 0.4),
            d=ph(20.4, "TOP+HARD+MON2", "front to rear edge of the feet", 0.9),
            h=ph(11.5, "LAST+SLOT+MON2+MON3+MON4+BACK", "top of the white line, ten pictures fitted together", 0.4),
            color="#1b1b1d",
            finish="satin",
            line=True,
            line_color="#f0f0f0",
        )
    ),
    dims=dict(
        base_above_face=ph(1.6, "SLOT+MON2", tol=0.6),
        ridge_d=ph(4.5, "MON2+HARD", "flat ridge across the middle", 0.6),
        line_len=ph(13.4, "LAST+SLOT+MON2+TOP", tol=0.3),
        line_w=ph(1.0, "TOP+HARD", tol=0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(side=CAP, w=15.9), dict(box=[13.4, 1.0, 0.25], at=[0, 0, 11.25], colour="#f4f4f4")],
        c="photo",
        src="LAST+MON2+HARD",
        tol=0.6,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1b1b1d",
    finish="satin black, white line",
    motion=dict(kind="slide", axis="y", travel_mm=pub(100, "LEAF", "100 mm pitch slider")),
    maker_part="00D1131951014",
    refs=[("MON2", "cap from the front"), ("RANGE", "cap close up"), ("LIST", "piece 55, FADER KNOB"), ("HARD", "hollow flanks")],
    build=["Pull the end outline over the width: two feet, hollow flanks, flat ridge with the line."],
)

# ---- 9 front and rear ----------------------------------------------------------------------------------------------------
LENS = [[round(x - 160.4, 2), round(bulge(x, 1.0) - 363.4 + 0.25, 2)] for x in [100.5 + 119.8 * k / 20 for k in range(21)]]
P.part(
    "front_light",
    "Front light bar",
    "lamp",
    dict(
        w=ph(119.8, "SLOT+HFRONT+MON2", "x 100.5 to 220.3", 0.6),
        hgt=ph(3.1, "SLOT+HFRONT+MON2", tol=0.3),
        protrude=est(0.3, "almost flush with the bowed wall", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="deepest point of the front",
        solids=[dict(pts=LENS + [[LENS[-1][0], LENS[-1][1] - 1.2]] + [[a, round(b - 1.2, 2)] for a, b in LENS[::-1]], d=3.1)],
        c="photo",
        src="SLOT+HFRONT",
        tol=0.4,
    ),
    look=dict(type="lamp", light="#2a55ff"),
    light=dict(colour="#2a55ff", where="glows from the middle outward"),
    material="translucent plastic",
    colour="#4a4d58",
    finish="frosted grey blue",
    maker_part="481510013003P",
    refs=[("SLOT", "lit in the middle"), ("HFRONT", "off"), ("LIST", "piece 28, FRONT LENS")],
    build=["Narrow strip bent with the front wall, round ends."],
)
P.part(
    "rear_panel",
    "Rear plate",
    "panel",
    dict(
        w=ph(241, "BACK+HREAR", "x 40 to 281", 1.0),
        hgt=ph(63, "BACK+HREAR", "from 7.6 to 70.6 above the desk", 1.0),
        protrude=est(0.4, "sheet metal; its face lies 1.7 inside the rear edge", 0.4),
    ),
    dims=dict(
        below_part_x0=ph(74.5, "BACK+HREAR", tol=0.8),
        below_part_x1=ph(245.5, "BACK+HREAR", tol=0.8),
        face_y=ph(1.7, "BACK+HREAR", "two opposite views agree at this depth", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-120.5, -31.5],
                    [120.5, -31.5],
                    [120.5, 23.5],
                    [86, 23.5],
                    [86, 31.5],
                    [-85, 31.5],
                    [-85, 23.5],
                    [-120.5, 23.5],
                ],
                h=0.4,
            )
        ],
        c="photo",
        src="BACK+HREAR",
        tol=0.8,
    ),
    look=dict(type="panel"),
    material="sheet steel",
    colour="#17171a",
    finish="satin black, white printing",
    refs=[
        ("BACK", "whole plate"),
        ("HREAR", "from below"),
        ("REARCU", "sockets close up"),
        ("EXPL", "rear wall of the main chassis"),
    ],
    build=["Flat plate, deeper between the feet."],
)
SK = lambda **k: dict(
    look=dict(type="socket", style=k["style"]),
    standard=k.get("std"),
    material=k["mat"],
    colour=k["col"],
    finish=k.get("fin", "plated"),
    refs=k["refs"],
    build=k["build"],
)
rr2 = [("BACK", "from above"), ("HREAR", "from below"), ("REARCU", "close up")]
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(
        dia=ph(8.4, "BACK+HREAR", "metal barrel", 0.4),
        protrude=ph(7.0, "BACK+HREAR", "shift of the tip between the two views", 1.0),
    ),
    dims=dict(insert_dia=ph(6.4, "BACK+HREAR", tol=0.4)),
    **SK(
        style="rca_red",
        std="rca-panel-jack",
        mat="nickel barrel, coloured plastic insert",
        col="white L, red R, orange digital",
        refs=rr2,
        build=["Barrel with a coloured insert and a dark hole."],
    ),
)
P.part(
    "fader_jack",
    "FADER start jack, 3.5 mm",
    "socket",
    dict(dia=ph(6.6, "BACK+HREAR", "plastic ring", 0.5), protrude=est(0.4, "almost flush", 0.4)),
    dims=dict(hole_dia=ph(3.6, "BACK+HREAR", tol=0.4)),
    **SK(style="jack_3_5", std="jack-3.5-panel", mat="black plastic", col="#101012", refs=rr2, build=["Ring with a dark hole."]),
)
P.part(
    "rj45",
    "D-LINK socket, RJ45",
    "socket",
    dict(
        w=ph(14.4, "BACK+HREAR", "metal shield", 0.4),
        hgt=ph(12.0, "BACK+HREAR", tol=0.4),
        recess=est(1.7, "lies in the rear plate", 0.6),
    ),
    **SK(
        style="rj45", mat="metal shield, black inside", col="#b8b8ba", refs=rr2, build=["Shielded socket, latch at the bottom."]
    ),
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(11.0, "BACK+HREAR", "outer shell", 0.4),
        hgt=ph(9.7, "BACK+HREAR", tol=0.4),
        recess=est(1.7, "lies in the rear plate", 0.6),
    ),
    **SK(
        style="usb_b",
        std="usb-b-receptacle",
        mat="steel shell, black tongue",
        col="#b8b8ba",
        refs=rr2,
        build=["Shell with bevelled upper corners."],
    ),
)
P.part(
    "usb_a",
    "USB type A socket",
    "socket",
    dict(w=ph(13.0, "BACK+HREAR", tol=0.4), hgt=ph(5.9, "BACK+HREAR", tol=0.4), recess=est(1.7, "lies in the rear plate", 0.6)),
    **SK(
        style="usb_a",
        std="usb-a-receptacle",
        mat="steel shell, black tongue",
        col="#b8b8ba",
        refs=rr2,
        build=["Flat shell with a tongue."],
    ),
)
P.part(
    "minidin",
    "KEYBOARD socket, 6 pin mini DIN",
    "socket",
    dict(dia=ph(10.3, "BACK+HREAR", "outer ring", 0.5), protrude=est(0.4, "almost flush", 0.4)),
    **SK(
        style="mini_din",
        mat="metal ring, black plastic",
        col="#2a2a2c",
        refs=rr2,
        build=["Metal ring with six holes and a key slot."],
    ),
)
P.part(
    "power_switch",
    "Power switch",
    "switch",
    dict(
        w=ph(27.0, "BACK+HREAR", "outer frame", 1.0),
        hgt=ph(24.0, "BACK+HREAR", "outer frame", 1.2),
        protrude=ph(5.0, "BACK+HREAR", "shift between the two views", 2.0),
    ),
    dims=dict(rocker_w=ph(23.5, "BACK+HREAR", tol=1.0), rocker_h=ph(12.0, "HREAR", tol=1.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[27, 24, 2.5], r=1.0),
            dict(box=[24, 21, 1.5], at=[0, 0, 2.4], r=0.6),
            dict(box=[23, 11, 5], at=[0, -4, 0], r=0.6),
        ],
        c="photo",
        src="BACK+HREAR",
        tol=1.2,
    ),
    look=dict(type="switch", style="rocker"),
    material="plastic",
    colour="#121214",
    finish="satin black",
    maker_part="00D1131689001",
    motion=dict(kind="press", axis="y"),
    refs=[("HREAR", "switch from below"), ("BACK", "from above"), ("LIST", "pieces 7 and 8, P.SW KNOB GUIDE and P.SW KNOB")],
    build=["Frame with a push plate in it."],
    unknown=["how far the key stands out in either state"],
)
P.part(
    "cord_bush",
    "Cord bush",
    "other",
    dict(w=ph(14.5, "BACK+HREAR", tol=1.0), hgt=ph(17.0, "BACK+HREAR", tol=1.5), protrude=ph(6.0, "BACK+HREAR", tol=2.0)),
    look=dict(type="cord_bush"),
    material="rubber or plastic",
    colour="#0e0e10",
    finish="matt black",
    maker_part="00D4450056008, 00D4450084009",
    refs=[("HREAR", "bush and cord"), ("BACK", "from above"), ("LIST", "piece 18, CORD BUSH")],
    build=["Block with a round nose."],
)
P.part(
    "mains_cord",
    "Fixed mains cord",
    "cable",
    dict(dia=ph(6.0, "BACK+HREAR", tol=0.8), h=est(60, "only the first piece is shown; the cord is longer", 20)),
    profile=dict(
        kind="solids",
        solids=[dict(path=[[0, 0, 0], [0, 0, 14], [0, 6, 26], [0, 18, 34], [2, 34, 38]], dia=6.0)],
        c="photo",
        src="HREAR",
        tol=2,
    ),
    look=dict(type="cable"),
    material="rubber sheath",
    colour="#0f0f11",
    finish="matt black",
    refs=[("BACK", "whole cord with its plug"), ("HREAR", "cord at the bush"), ("LIST", "piece 61, AC cord")],
    build=["Tube bent down from the bush."],
    unknown=["length"],
)
P.part(
    "rear_screw",
    "Rear plate screw",
    "screw",
    dict(dia=ph(6.8, "HREAR+BACK", "head", 0.5), h=est(1.8, "usual pan head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#5c5d60",
    finish="dark plated",
    refs=[("HREAR", "eight screws"), ("REARCU", "close up")],
    build=["Pan head with a cross recess."],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(
        w=ph(63.8, "BACK+HREAR", tol=0.6),
        hgt=ph(34.5, "BACK+HREAR", "35.4 on the European unit, 33.2 on the one for Japan", 1.5),
        protrude=est(0.1, "foil", 0.05),
    ),
    look=dict(type="label"),
    material="printed foil",
    colour="#c9cacc",
    finish="silver grey, black printing",
    printed=["MODEL NO. DN-S3700", "230V 30W 50Hz", "serial number", "row of letters A to Z"],
    maker_part=None,
    refs=[("BACK", "label of the European unit"), ("HREAR", "label of the unit for Japan"), ("LIST", "piece 66, rating sheet")],
    build=["Flat foil; maker name, serial number and approval marks stay blank."],
)

# ---- 10 places: case -----------------------------------------------------------------------------------------------------
P.place("chassis", "body", MX, MY, FOOT)
P.place("top_case", "top_case", MX, MY, Z(-17.6), parent="body")
P.place("top_face", "cover", MX, MY, Z(-2.0), parent="top_case")
P.place("front_panel", "front_panel", 160.0, FCY, 7.6, parent="body")
P.place("front_cover", "front_cover_l", 32.6, 325.0, 20.7, parent="body")
P.place("front_cover", "front_cover_r", 320 - 32.6, 325.0, 20.7, parent="body", mirror=True)
P.place("rear_cover", "rear_cover_l", 15.05, 32.75, 20.7, parent="body")
P.place("rear_cover", "rear_cover_r", 320 - 15.05, 32.75, 20.7, parent="body", mirror=True)
for side, x in (("left", 2.0), ("right", 318.0)):
    P.place("side_panel", f"side_panel_{side}", x, 180.1, 45.85, parent="body", face=side)
    for i, (y, z) in enumerate(((283.9, -28.6), (283.9, -54.6), (75.1, -28.7), (75.1, -54.7))):
        P.place(
            "side_screw",
            f"side_screw_{side}_{i + 1}",
            0.9 if side == "left" else 319.1,
            ph(y, "LAST+BACK", "centre of the head", 0.5),
            ph(Z(z), "LAST+BACK", "centre of the head", 0.5),
            parent=f"side_panel_{side}",
            face=side,
        )
    for i, (y, z) in enumerate(((297.5, -28.4), (297.5, -55.3), (60.9, -28.4), (60.9, -55.3))):
        P.place(
            "cover_screw",
            f"cover_screw_{side}_{i + 1}",
            0.7 if side == "left" else 319.3,
            ph(y, "LAST+BACK", "centre of the head", 0.6),
            ph(Z(z), "LAST+BACK", "centre of the head", 0.6),
            parent=("front_cover_" if y > 100 else "rear_cover_") + side[0],
            face=side,
        )
P.place("bottom_pan", "bottom_pan", MX, MY, 7.6, parent="body")
U = "UNDER"
for i, (x, y, z) in enumerate(
    (
        (239, 67, 7.6),
        (82, 120, 7.6),
        (238, 190.5, 7.6),
        (160.8, 190.5, 7.6),
        (83, 190.5, 7.6),
        (273.5, 173.5, 14.6),
        (249.5, 173.5, 14.6),
        (305, 184.5, 14.6),
        (263.5, 184.5, 14.6),
        (249.5, 232, 14.6),
        (304.5, 278.5, 14.6),
        (263.5, 278.5, 14.6),
        (70.3, 21, 14.6),
        (72, 135, 14.6),
        (29, 135, 14.6),
        (71.5, 219, 14.6),
    )
):
    P.place(
        "bottom_screw",
        f"bottom_screw_{i + 1}",
        ph(x, U, "centre of the head", 1.0),
        ph(y, U, "centre of the head", 1.2),
        z,
        parent="bottom_pan",
        face="bottom",
    )
P.place("warning_label", "warning_label", ph(193, U, tol=1.0), ph(28.5, U, tol=1.2), 7.6, parent="bottom_pan", face="bottom")
for n, x, y in (("rear_l", 38.95, 34.0), ("rear_r", 281.05, 34.0), ("front_l", 38.95, 321.9), ("front_r", 281.05, 321.9)):
    P.place(
        "foot",
        f"foot_{n}",
        ph(x, "LAST+MON2+SLOT+BACK", "four feet fitted together", 0.5),
        ph(y, "LAST+MON2+SLOT+BACK", "four feet fitted together", 0.6),
        0,
        parent="bottom_pan",
    )
P.place("display_housing", "display_housing", 160.0, 41.0, H, parent="cover")
P.place("display_rim", "display_rim", None, None, 0.0, on="screen", uv=(56.7, 32.45), parent="display_housing")
P.place("window", "display_window", None, None, -0.96, on="screen", uv=(56.85, 32.45), parent="display_housing")
P.put("vfd", "display.screen", None, "display", "Display", on="screen", uv=(57.6, 30.2), h_seat=0.045)
for s_, x in (("left", 96.1), ("right", 224.15)):
    P.place(
        "side_light",
        f"side_light_{s_}",
        ph(x, "TOP+PHONE+LAST", tol=0.3),
        ph(41.75, "TOP+PHONE+LAST", tol=0.4),
        H,
        parent="cover",
    )
for i, (x, y) in enumerate(((49.5, 16.65), (49.5, 61.25), (270.6, 16.6), (270.6, 61.15))):
    P.place("bar_pocket", f"bar_pocket_{i + 1}", top_(x), top_(y), Z(-1.95), parent="cover")
P.place("search_pocket", "search_pocket", top_(24.25), top_(254.3), Z(-1.9), parent="cover")
P.place("bend_pocket", "bend_pocket", top_(296.0), top_(328.75), Z(-1.9), parent="cover")

# ---- places: platter -----------------------------------------------------------------------------------------------------
C = (ph(CX, "SLOT+LAST+MON2+TOP", "circles of the platter", 0.3), ph(CY, "SLOT+LAST+MON2+TOP", "circles of the platter", 0.4))
P.place("well_plate", "deck.well", *C, Z(-8.4), parent="top_case")
P.place("motor", "deck.motor", *C, Z(-6.9), parent="deck.well")
for i, (x, y) in enumerate(((154.5, 110), (201, 109.5), (191, 127))):
    P.place(
        "well_cap", f"well_cap_{i + 1}", ph(x, "MON1+BACK", tol=0.8), ph(y, "MON1+BACK", tol=1.0), Z(-6.9), parent="deck.well"
    )
for i, (x, y) in enumerate(
    (
        (75.5, 141),
        (112.5, 144),
        (206.5, 144),
        (243.5, 141),
        (112.5, 238),
        (206.5, 238.5),
        (191.5, 158),
        (125, 223.5),
        (191.5, 224.5),
        (159.7, 303.8),
    )
):
    P.place(
        "well_screw",
        f"well_screw_{i + 1}",
        ph(x, "MON1+BACK", tol=0.8),
        ph(y, "MON1+BACK", tol=1.0),
        Z(-6.9),
        parent="deck.well",
        axis=(0, 0, 1),
    )
P.put(
    "platter",
    "deck.platter",
    C,
    "deck",
    "Platter with the record",
    z_base=Z(PB),
    rim=dict(
        bottom_r=122.75,
        bottom_h=0.75,
        lip_r=122.75,
        cone_bottom_h=3.5,
        cone_top_r=113.4,
        cone_top_h=12.3,
        chamfer_top_r=111.6,
        top_h=12.95,
    ),
    strobe=dict(
        rows=[
            dict(r_top_view=r, count=n, dot_mm=a, first_deg=0.0, reads=t)
            for (r, n, a, _), t in zip(ROWS, ("slower", "33 1/3 at 50 Hz", "faster"))
        ],
        rise_mm=0.4,
        lit="red from the plateau",
    ),
    slipmat=dict(dia=221.0, top_h=17.15, thickness=2.1, color="#0e0e10"),
    manual_ref="platter",
)
P.place("slip_sheet", "deck.slip_sheet", 159.75, 191.0, Z(12.95), parent="deck.platter")
P.place("slip_mat", "deck.slip_mat", *C, Z(13.45), parent="deck.platter")
P.place("record", "deck.record", *C, Z(15.05), parent="deck.platter")
P.place("clamper", "deck.clamper", 160.2, 191.6, Z(17.15), parent="deck.record")
for i, dx in enumerate((-5.5, 5.5)):
    P.place(
        "clamper_screw",
        f"clamper_screw_{i + 1}",
        ph(160.2 + dx, "HARD+LAST", tol=0.4),
        ph(191.7, "HARD+LAST", tol=0.4),
        Z(22.27),
        parent="deck.clamper",
        axis=(0, 0, 1),
    )
P.put("spindle", "deck.spindle", C, "deck", "Spindle", z_base=Z(12.95))
P.place("plateau", "plateau", PLX, PLY, H, parent="cover")
P.put(
    "strobe_lens", "deck.strobe_light", (ph(160.0, "PFX+TLED", tol=0.8), ph(317.3, "PFX+TLED", tol=0.8)), "deck", "Strobe light"
)
for n, x, y, r, lx, ly in PKEYS:
    P.put(
        "plateau_key",
        f"deck.{n}",
        (ph(x, "PFX+LAST+PHONE", tol=0.4), ph(y, "PFX+LAST+PHONE", tol=0.4)),
        "deck",
        n.capitalize(),
        z_base=Z(3.1),
        rot_deg=r,
        cap_text=n.upper(),
    )
    P.put(
        "plateau_led",
        f"deck.{n}_light",
        (ph(lx, "PFX+PHONE", tol=0.5), ph(ly, "PFX+PHONE", tol=0.5)),
        "deck",
        f"{n.capitalize()} light",
        z_base=Z(3.05),
        rot_deg=r,
    )

# ---- places: keys --------------------------------------------------------------------------------------------------------
BARS = [
    ("hot", 16.65, (24.9, 49.2, 73.85), ("CLR1", "CLR2", "CLR3"), ("clear_1", "clear_2", "clear_3")),
    ("auto", 61.25, (24.9, 49.2, 73.85), ("AUTO LOOP SET", "MEMO", "EXIT"), ("auto_loop_set", "memo", "exit")),
    ("info", 16.6, (246.05, 270.25, 294.8), ("TIME", "TITLE/ID3", "DISPLAY"), ("time", "title", "display")),
    ("trim", 61.15, (246.05, 270.25, 294.8), ("FLIP", "A/B TRIM", "NEXT TRACK"), ("flip", "ab_trim", "next_track")),
]
for g, y, xs, words, ids in BARS:
    for p_, x, w_, i in zip("lmr", xs, words, ids):
        P.put(
            f"bar_key_{p_}",
            f"keys.{i}",
            (top_(x), top_(y)),
            "loop" if g in ("auto", "trim") else "hot start" if g == "hot" else "display",
            w_.capitalize(),
            cap_text=w_,
        )
for i, x in ((1, 24.9), (2, 50.0), (3, 75.0)):
    P.put("pad", f"hot.start_{i}", (top_(x), top_(37.9)), "hot start", f"Hot start / auto loop {i}", cap_text=str(i))
P.put("pad", "loop.a", (top_(245.4), top_(37.9)), "loop", "Loop in A", cap_text="A")
P.put("pad", "loop.b", (top_(270.4), top_(37.9)), "loop", "Loop out B", cap_text="B")
P.put("pad_black", "loop.exit_reloop", (top_(295.6), top_(37.9)), "loop", "Exit / reloop", cap_text="EXIT/ RELOOP")
for i, (x, y) in enumerate(((24.2, 52.3), (74.3, 52.3), (245.2, 52.4), (295.4, 52.4), (295.4, 26.0))):
    P.put(
        "face_led",
        f"light.{('auto_loop', 'exit', 'flip', 'next_track', 'relay')[i]}",
        (top_(x), top_(y)),
        "lights",
        ("Auto loop light", "Exit light", "Flip light", "Next track light", "Relay light")[i],
    )
RING_Z = ph(
    Z(-0.65),
    "MON3+LAST+MON2+PARC",
    "outer edge of the ring lies 0.5 below the face: circles drawn at 0, 0.5 and 1.0 below it in four solved views",
    0.3,
)
P.place("knob_ring", "effects_ring", top_(24.25), top_(87.55), RING_Z, parent="cover")
P.place("knob_ring", "parameters_ring", top_(295.9), top_(87.6), RING_Z, parent="cover")
P.put(
    "effects_knob",
    "fx.effects",
    (top_(24.25), top_(87.55)),
    "effects",
    "Effects, dry to wet",
    label="EFFECTS",
    scale=dict(arc=True, arc_r_mm=14.9),
)
P.put(
    "parameters_knob",
    "browse.parameters",
    (top_(295.9), top_(87.6)),
    "browse",
    "Parameters, press for enter",
    label="PARAMETERS",
    scale=dict(arc=True, arc_r_mm=14.9),
)
P.put("lever", "deck.direction", (top_(59.9), top_(87.5)), "deck", "Direction lever, FWD or BOTH")
for i, x, y, r in (("cd", 243.05, 86.45, 39), ("usb", 254.9, 97.1, 46), ("midi", 265.7, 109.0, 53)):
    P.put(
        f"mode_key_{i}",
        f"source.{i}",
        (ph(x, "MON2+LAST+PHONE", tol=0.4), ph(y, "MON2+LAST+PHONE", tol=0.4)),
        "source",
        i.upper(),
        rot_deg=r,
        cap_text=i.upper(),
    )
P.put("loop_minus", "loop.cut_minus", (top_(14.7), top_(118.5)), "loop", "Loop cut half", cap_icon="minus sign")
P.put("loop_plus", "loop.cut_plus", (top_(33.4), top_(118.5)), "loop", "Loop cut double", cap_icon="plus sign")
P.put("tap_key", "fx.tap", (top_(23.9), top_(144.2)), "effects", "Tap", cap_text="TAP")
for i, x, y, n in (("echo", 23.8, 169.4, "Echo / loop"), ("flanger", 23.8, 195.7, "Flanger"), ("filter", 23.9, 221.7, "Filter")):
    P.put("small_key", f"fx.{i}", (top_(x), top_(y)), "effects", n, label=n.upper().replace(" / ", "/"))
P.put("small_key", "pitch.key_adjust", (top_(266.1), top_(282.2)), "pitch", "Key adjust", label="KEY ADJUST")
P.put("small_key", "pitch.range", (top_(266.1), top_(305.3)), "pitch", "Pitch range", label="PITCH RANGE")
P.put("search_back", "transport.search_back", (top_(14.75), top_(254.6)), "transport", "Fast search back", cap_icon="rewind")
P.put(
    "search_fwd",
    "transport.search_forward",
    (top_(33.5), top_(254.6)),
    "transport",
    "Fast search forward",
    cap_icon="fast_forward",
)
P.put(
    "transport_key",
    "transport.cue",
    (
        ph(32.9, "LAST+MON2+MON3+SLOT", tol=0.5),
        ph(289.2, "LAST+MON2+MON3+SLOT", "the maker picture has it 1.3 mm further forward", 0.6),
    ),
    "transport",
    "Cue",
    cap_text="CUE",
    lit="#ff8a1c",
)
P.put(
    "transport_key",
    "transport.play",
    (
        ph(32.9, "LAST+MON2+MON3+SLOT", tol=0.5),
        ph(324.2, "LAST+MON2+MON3+SLOT", "the maker picture has it 1.3 mm further forward", 0.6),
    ),
    "transport",
    "Play / pause",
    cap_icon="play and pause",
    lit="#2fe07a",
)
P.put("eject_key", "transport.eject", (top_(76.3), top_(329.4)), "transport", "Disc eject", label="DISC EJECT", cap_icon="eject")
P.put("platter_mode_key", "deck.platter_mode", (top_(244.0), top_(329.0)), "deck", "Platter mode", label="PLATTER MODE")
P.put("bend_minus", "pitch.bend_minus", (top_(287.4), top_(329.0)), "pitch", "Pitch bend down", cap_icon="minus sign")
P.put("bend_plus", "pitch.bend_plus", (top_(305.2), top_(329.0)), "pitch", "Pitch bend up", cap_icon="plus sign")
P.put("list_key", "browse.back", (top_(296.3), top_(117.7)), "browse", "Back", label="BACK", cap_icon="back arrow")
P.put("list_key", "browse.playlist", (top_(296.3), top_(140.8)), "browse", "Playlist", cap_text="PLAYLIST")
P.place("fader_plate", "fader_plate", top_(296.15), top_(250.4), H, parent="cover")
P.put(
    "fader_cap",
    "pitch.fader",
    (top_(296.35), top_(250.8)),
    "pitch",
    "Pitch",
    slot=dict(x=296.35, y0=196.5, y1=305.3, w=2.7),
    scale=dict(x0=288.7, x1=303.5, y0=200.7, y1=301.0, ticks=41, major_every=5),
)

# ---- places: front and rear ----------------------------------------------------------------------------------------------
P.put(
    "front_light",
    "front.light",
    (ph(160.4, "SLOT+HFRONT", tol=0.5), ph(Z(-33.9), "SLOT+HFRONT", "mean of two views", 0.5)),
    "front",
    "Front light bar",
    face="front",
)
P.place("rear_panel", "rear_panel", 160.5, 1.75, 39.1, parent="body", face="rear")
R2 = "BACK+HREAR"
rz_ = lambda x, z, t=0.6: (
    ph(x, R2, "mean of a view from above and one from below", t),
    ph(Z(z), R2, "mean of a view from above and one from below", t),
)
P.put("fader_jack", "rear.fader_start", rz_(239.8, -30.2), "rear", "Fader start", face="rear", label="FADER")
P.put("rj45", "rear.d_link", rz_(222.6, -30.3), "rear", "D-Link to a second player", face="rear", label="D-LINK")
P.put("usb_b", "rear.usb_b", rz_(185.4, -31.0), "rear", "USB B to a computer", face="rear", label="USB B")
P.put("usb_a", "rear.usb_a", rz_(168.0, -32.7), "rear", "USB A for a stick or disk", face="rear", label="USB A")
P.put("minidin", "rear.keyboard", rz_(218.5, -68.0, 0.8), "rear", "Keyboard", face="rear", label="KEYBOARD")
P.put("rca", "rear.line_out_l", rz_(270.0, -40.0, 1.0), "rear", "Line out, left", face="rear", label="L", style="rca_white")
P.put("rca", "rear.line_out_r", rz_(270.0, -53.7, 1.0), "rear", "Line out, right", face="rear", label="R", style="rca_red")
P.put(
    "rca", "rear.digital_out", rz_(250.2, -53.7, 1.0), "rear", "Digital out", face="rear", label="DIGITAL OUT", style="rca_orange"
)
P.put("power_switch", "rear.power", rz_(55.3, -48.0, 1.2), "rear", "Power switch", face="rear", label="ON/OFF")
P.place("cord_bush", "cord_bush", ph(91.0, R2, tol=1.0), 1.3, ph(Z(-34.0), R2, tol=1.5), parent="rear_panel", face="rear")
P.place("mains_cord", "mains_cord", ph(91.0, R2, tol=1.0), -4.0, ph(Z(-36.0), R2, tol=1.5), parent="rear_panel", face="rear")
P.place("rating_label", "rating_label", ph(178.6, R2, tol=0.6), 1.35, ph(Z(-61.5), R2, tol=1.0), parent="rear_panel", face="rear")
for i, (x, z) in enumerate(
    (
        (254.7, -32.0),
        (263.9, -48.0),
        (243.9, -47.5),
        (260.0, -66.5),
        (219.0, -59.5),
        (153.2, -32.0),
        (142.2, -70.0),
        (59.9, -66.5),
    )
):
    P.place(
        "rear_screw", f"rear_screw_{i + 1}", ph(x, R2, tol=0.6), 1.35, ph(Z(z), R2, tol=0.8), parent="rear_panel", face="rear"
    )
for i, (x, z) in enumerate(((280.5, -29.0), (40.0, -28.0))):
    P.place(
        "side_screw",
        f"rear_black_screw_{i + 1}",
        ph(x, R2, tol=0.8),
        1.2,
        ph(Z(z), R2, tol=1.0),
        parent="rear_panel",
        face="rear",
    )

# ---- 11 printing ---------------------------------------------------------------------------------------------------------
WHITE = "#dcdcdc"


def word(t, x0, y0, x1, y1, src="PHONE", **k):
    P.text(t, [x0, y0, x1, y1], src, color=k.pop("color", WHITE), **k)


for t, *b in (
    ("HOT START/AUTO LOOP", 26.3, 8.2, 72.9, 10.8),
    ("- PRESET", 40.3, 67.9, 59.0, 70.3),
    ("EFFECTS", 16.0, 69.0, 32.0, 71.4),
    ("FWD", 44.7, 80.2, 50.6, 82.3),
    ("BOTH", 44.4, 89.2, 51.0, 91.6),
    ("DRY", 4.5, 86.4, 9.5, 88.5),
    ("WET", 38.5, 86.4, 43.8, 88.8),
    ("x1/2", 7.8, 103.4, 13.6, 106.0),
    ("x2", 34.2, 103.7, 38.4, 106.2),
    ("• LOCK", 31.7, 134.2, 42.6, 136.6),
    ("- AUTO/", 18.0, 155.5, 30.3, 157.8),
    ("INPUT BPM", 15.3, 158.7, 33.1, 161.1),
    ("ECHO/LOOP", 14.0, 177.3, 34.4, 179.7),
    ("FLANGER", 16.0, 203.3, 32.4, 205.7),
    ("FILTER", 18.1, 229.2, 30.3, 231.6),
    ("• QUICK JUMP", 12.7, 241.4, 34.4, 243.9),
    ("- FAST SEARCH", 11.7, 266.4, 37.0, 268.9),
    ("DISC EJECT", 66.8, 338.8, 86.6, 341.3),
    ("- CONT.", 264.8, 5.6, 275.9, 8.0),
    ("- UTIL", 241.3, 8.5, 250.5, 10.9),
    ("/SINGLE", 263.3, 8.5, 277.4, 10.9),
    ("- RELAY", 287.6, 8.6, 300.9, 11.0),
    ("PARAMETERS", 284.3, 102.8, 308.2, 105.2),
    ("ENT.", 290.9, 105.7, 298.0, 108.3),
    ("BACK", 291.5, 125.8, 300.8, 128.1),
    ("KEY", 263.0, 290.1, 269.7, 292.4),
    ("ADJUST", 259.6, 293.2, 273.0, 295.7),
    ("PITCH", 261.3, 312.8, 271.4, 315.2),
    ("RANGE", 260.3, 316.0, 272.2, 318.4),
    ("PLATTER", 236.5, 338.5, 252.5, 340.9),
    ("MODE", 239.8, 341.7, 249.2, 344.1),
    ("CLASSIC VINYL:", 256.2, 323.4, 278.0, 325.8),
    ("ORANGE", 256.2, 326.8, 264.5, 328.7),
    ("BEND/SEARCH:", 256.2, 331.4, 276.0, 333.8),
    ("GREEN", 256.2, 334.7, 263.3, 336.6),
    ("PITCH BEND", 284.1, 339.8, 308.3, 342.5),
    ("0", 281.1, 249.6, 283.4, 252.0),
):
    word(t, *b)
for t, *b in (("−", 288.8, 196.8, 291.8, 197.7), ("+", 289.0, 302.5, 292.0, 305.6)):
    word(t, *b, level=0.25)  # on the fader plate
for t, x0, y0, x1, y1 in (
    ("LOOP CUT", 14.5, 102.7, 33.4, 106.8),
    ("LOOP TRIM", 14.6, 126.8, 33.6, 130.8),
    ("CLR", 241.2, 67.8, 250.1, 71.6),
):
    P.print(
        "printed_box",
        [x0, y0, x1, y1],
        "PHONE",
        text=t,
        text_color="#141416",
        color=WHITE,
        corner_r=0.6,
        note="white field with dark letters",
    )
word("-", 239.4, 69.4, 240.8, 69.9)
line = lambda pts, w=0.45, src="PHONE", **k: P.print(
    "printed_path" if len(pts) > 2 else "printed_line",
    [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts) + 0.1, max(p[1] for p in pts) + 0.1],
    src,
    points=[list(p) for p in pts],
    line_mm=w,
    color=WHITE,
    **k,
)
line([(11.4, 16.5), (9.6, 17.0), (8.4, 18.4), (8.0, 20.0), (8.0, 58.2), (8.4, 59.8), (9.6, 61.2), (11.4, 61.7)], 0.5)
line([(87.9, 16.5), (89.7, 17.0), (90.9, 18.4), (91.3, 20.0), (91.3, 58.2), (90.9, 59.8), (89.7, 61.2), (87.9, 61.7)], 0.5)
line([(24.0, 106.8), (24.0, 126.8)], 0.55)
line([(24.0, 130.8), (24.0, 132.9)], 0.55)
line([(22.1, 118.6), (25.9, 118.6)], 0.55)
line([(68.3, 87.4), (71.25, 87.4), (78.7, 94.7)], 0.7, note="line from the lever to the double arrow beside the platter")
line([(86.6, 88.9), (82.7, 91.85), (78.7, 94.7), (74.8, 97.8), (71.6, 101.2)], 0.7, note="double arrow along the platter")
P.print(
    "printed_icon",
    [83.8, 88.0, 88.0, 90.0],
    "PHONE",
    icon="arrow head",
    outline=[[87.95, 88.0], [83.85, 88.9], [85.0, 90.0]],
    color=WHITE,
)
P.print(
    "printed_icon",
    [70.6, 98.8, 73.3, 102.6],
    "PHONE",
    icon="arrow head",
    outline=[[70.6, 102.6], [72.1, 98.8], [73.3, 99.9]],
    color=WHITE,
)
for x, y in ((51.0, 83.5), (51.0, 92.3)):
    P.print("printed_dots", [x - 0.65, y - 0.65, x + 0.65, y + 0.65], "PHONE", points=[[x, y]], dot_mm=1.3, color=WHITE)
line([(46.7, 86.8), (49.4, 83.2)], 0.7)
line([(45.0, 96.6), (47.6, 92.8)], 0.7)
line([(47.6, 96.6), (50.2, 92.8)], 0.7)
P.print(
    "printed_icon",
    [10.8, 127.7, 13.3, 130.1],
    "PHONE",
    icon="triangle left",
    outline=[[10.8, 128.9], [13.3, 127.7], [13.3, 130.1]],
    color=WHITE,
)
P.print(
    "printed_icon",
    [34.8, 127.8, 37.3, 130.1],
    "PHONE",
    icon="triangle right",
    outline=[[34.8, 127.8], [37.3, 128.9], [34.8, 130.1]],
    color=WHITE,
)
for x in (24.25, 295.9):
    P.print(
        "printed_arc",
        [x - 15.1, 72.4, x + 15.1, 102.7],
        "PHONE",
        centre=[x, 87.55],
        r_outer=15.1,
        w_centre=0.45,
        w_ends=0.45,
        color=WHITE,
        arcs=[dict(a0=-132, a1=-97), dict(a0=-84, a1=84), dict(a0=97, a1=132)] if x < 100 else [dict(a0=-138, a1=138)],
        note="with arrow heads at both lower ends on the left knob",
    )
for x0, a in ((280.2, -1), (306.6, 1)):
    tri = lambda x: [[x, 99.4], [x + 2.4, 100.55], [x, 101.7]] if a > 0 else [[x + 2.4, 99.4], [x, 100.55], [x + 2.4, 101.7]]
    b = x0 if a < 0 else x0 + 5.2
    P.print(
        "printed_icon",
        [x0, 99.4, x0 + 5.7, 101.7],
        "PHONE",
        icon="previous track" if a < 0 else "next track",
        outlines=[
            tri(x0 + (0.6 if a < 0 else 0)),
            tri(x0 + (3.0 if a < 0 else 2.5)),
            [[b, 99.4], [b + 0.45, 99.4], [b + 0.45, 101.7], [b, 101.7]],
        ],
        color=WHITE,
    )
line([(298.9, 106.0), (301.2, 106.0), (299.9, 108.2)], 0.45, note="small enter sign after ENT.")
line([(256.0, 324.5), (254.3, 324.5), (254.3, 332.7), (256.0, 332.7)], 0.4)
line([(252.8, 328.6), (254.3, 328.6)], 0.4)
P.print(
    "printed_lines",
    [287.2, 200.45, 305.3, 301.25],
    "PHONE",
    points=[
        q
        for k in range(41)
        for y in [round(200.7 + 2.5075 * k, 2)]
        for q in (
            ([287.2, y, 294.9, y], [297.7, y, 305.3, y])
            if k == 20
            else ([288.0, y, 294.9, y], [297.7, y, 304.2, y]) if k % 5 == 0 else ([289.0, y, 294.9, y], [297.7, y, 303.3, y])
        )
    ],
    line_mm=0.5,
    level=0.25,
    color="#c9c9c9",
)
for t, k, *b in (
    ("CLR1", "clear_1", 19.8, 15.2, 29.9, 17.8),
    ("CLR2", "clear_2", 42.9, 15.2, 54.9, 17.8),
    ("CLR3", "clear_3", 66.9, 15.1, 79.0, 17.8),
    ("MEMO", "memo", 43.1, 60.4, 56.1, 62.8),
    ("EXIT", "exit", 68.6, 60.1, 78.5, 62.5),
    ("TIME", "time", 241.2, 15.5, 251.7, 17.9),
    ("TITLE/ID3", "title", 260.5, 15.7, 280.4, 18.2),
    ("DISPLAY", "display", 284.9, 15.8, 303.7, 18.3),
    ("FLIP", "flip", 241.7, 60.4, 251.5, 62.8),
    ("A/B TRIM", "ab_trim", 260.3, 60.4, 280.8, 62.9),
):
    word(t, *b, "HOT" if b[0] < 100 else "LOOPC", on=f"keys.{k}")
for t, k, *b in (
    ("AUTO LOOP", "auto_loop_set", 16.5, 59.1, 34.8, 61.5),
    ("SET", "auto_loop_set", 22.5, 61.9, 29.0, 64.3),
    ("NEXT", "next_track", 288.5, 59.1, 300.5, 61.5),
    ("TRACK", "next_track", 287.2, 61.8, 302.0, 64.2),
):
    word(t, *b, "HOT" if b[0] < 100 else "LOOPC", on=f"keys.{k}")
for t, k, *b in (
    ("EXIT/", "loop.exit_reloop", 291.1, 34.6, 300.4, 36.8),
    ("RELOOP", "loop.exit_reloop", 289.1, 37.7, 302.5, 40.0),
):
    word(t, *b, "LOOPC", on=k)
for t, k, x, y, w_, h1 in (
    ("1", "hot.start_1", 24.35, 37.75, 1.3, 3.9),
    ("2", "hot.start_2", 49.55, 37.5, 4.9, 4.0),
    ("3", "hot.start_3", 74.75, 37.55, 4.9, 4.1),
    ("A", "loop.a", 245.75, 37.35, 3.5, 2.3),
    ("B", "loop.b", 270.65, 37.4, 3.1, 2.2),
):
    word(t, x - w_ / 2, y - h1 / 2, x + w_ / 2, y + h1 / 2, "HOT" if k.startswith("hot") else "LOOPC", on=k, color="#1a1a1c")
INK = "#1a1a1c"
P.print(
    "printed_path",
    [240.4, 34.9, 249.0, 40.1],
    "LOOPC+PHONE",
    points=[list(q) for q in reversed(arc(242.95, 37.5, 2.5, 90, 270, 12))] + [[249.0, 40.0]],
    line_mm=0.25,
    on="loop.a",
    color=INK,
    note="loop sign round the A, open at the top right",
)
P.print(
    "printed_icon",
    [248.8, 39.0, 251.1, 40.15],
    "LOOPC+PHONE",
    icon="half arrow head",
    outline=[[248.85, 39.0], [251.05, 40.12], [248.85, 40.12]],
    on="loop.a",
    color=INK,
)
P.print(
    "printed_path",
    [267.5, 34.9, 276.1, 40.1],
    "LOOPC+PHONE",
    points=[[267.5, 35.05]] + [list(q) for q in arc(273.55, 37.5, 2.5, 270, 450, 12)],
    line_mm=0.25,
    on="loop.b",
    color=INK,
    note="loop sign round the B, open at the bottom left",
)
P.print(
    "printed_icon",
    [265.5, 34.93, 267.6, 36.0],
    "LOOPC+PHONE",
    icon="half arrow head",
    outline=[[265.5, 34.93], [267.55, 34.93], [267.55, 35.95]],
    on="loop.b",
    color=INK,
)
word("CUE", 23.4, 286.9, 41.3, 290.6, "MON3", on="transport.cue", color="#3a3a3c")
P.print(
    "printed_icon",
    [26.15, 320.9, 37.6, 325.4],
    "LAST+MON2",
    icon="play and pause",
    on="transport.play",
    outlines=[
        [[26.15, 321.1], [32.15, 323.15], [26.15, 325.4]],
        [[32.9, 320.9], [34.6, 320.9], [34.6, 325.4], [32.9, 325.4]],
        [[35.9, 320.9], [37.6, 320.9], [37.6, 325.4], [35.9, 325.4]],
    ],
    color="#3a3a3c",
)
P.print(
    "printed_icon",
    [75.0, 327.3, 78.2, 330.5],
    "LAST+PHONE",
    icon="eject",
    on="transport.eject",
    level=-1.05,
    outlines=[[[76.7, 327.3], [78.2, 329.2], [75.3, 329.2]], [[75.0, 329.8], [78.2, 329.8], [78.2, 330.5], [75.0, 330.5]]],
    color=INK,
)
word("TAP", 20.1, 142.4, 28.2, 144.9, "EFF", on="fx.tap", color="#1a1a1c")
word("PLAYLIST", 288.2, 139.6, 304.0, 142.0, "MODUS", on="browse.playlist", color="#4a4a4c")
P.print(
    "printed_path",
    [294.6, 116.0, 298.2, 119.5],
    "MODUS+PHONE",
    points=[[295.6, 117.2], [294.9, 116.2], [294.9, 119.3], [298.1, 119.3]],
    line_mm=0.6,
    on="browse.back",
    color="#1a1a1c",
    note="arrow that turns back, its head at the top",
)


def turned_word(t, k, x, y, r, w_, h1, src, color, **kw):
    """a straight word turned by r degrees (clockwise from above), middle at x, y; written as a piece of a circle of 1 m, so that the check build turns it too"""
    a, R1 = math.radians(r), 1000.0
    f = R1 + h1 / 2
    half = math.degrees(w_ / 2 / R1)
    g = abs(w_ / 2 * math.cos(a)) + abs(h1 / 2 * math.sin(a)), abs(w_ / 2 * math.sin(a)) + abs(h1 / 2 * math.cos(a))
    P.print(
        "printed_arc_text",
        [round(x - g[0], 2), round(y - g[1], 2), round(x + g[0], 2), round(y + g[1], 2)],
        src,
        text=t,
        centre=[round(x - f * math.sin(a), 3), round(y + f * math.cos(a), 3)],
        r_mm=R1,
        from_deg=round(r - half, 4),
        to_deg=round(r + half, 4),
        size_mm=h1,
        on=k,
        rot_deg=r,
        width_mm=w_,
        color=color,
        note="a straight word that is turned with its key; the 1 m circle only gives the direction",
        **kw,
    )


for t, k, x, y, r, w_ in (
    ("CD", "source.cd", 242.6, 85.85, 39, 7.2),
    ("USB", "source.usb", 254.75, 96.8, 46, 8.9),
    ("MIDI", "source.midi", 265.8, 109.3, 53, 8.7),
):
    turned_word(t, k, x, y, r, w_, 2.25, "MODUS+PHONE+PARC", INK)
for t, k, x, y, r, w_ in (
    ("BRAKE", "deck.brake", 127.7, 333.6, 12, 11.6),
    ("DUMP", "deck.dump", 160.35, 337.4, 0, 9.3),
    ("REVERSE", "deck.reverse", 192.9, 333.9, -12, 16.2),
):
    turned_word(t, k, x, y, r, w_, 2.0, "PFX+PHONE+LAST", WHITE, level=4.6)
for k, x, y, plus in (
    ("loop.cut_minus", 14.8, 118.7, 0),
    ("loop.cut_plus", 32.9, 118.8, 1),
    ("pitch.bend_minus", 287.1, 329.1, 0),
    ("pitch.bend_plus", 305.2, 328.85, 1),
):
    P.print(
        "printed_lines",
        [x - 2.8, y - (2.8 if plus else 0.8), x + 2.8, y + (2.8 if plus else 0.8)],
        "PHONE",
        points=[[x - 2.8, y, x + 2.8, y]] + ([[x, y - 2.8, x, y + 2.8]] if plus else []),
        line_mm=1.6,
        on=k,
        color="#ededed",
    )
for k, x, a in (("transport.search_back", 15.0, -1), ("transport.search_forward", 33.4, 1)):
    P.print(
        "printed_icon",
        [x - 3, 254.25, x + 3, 256.75],
        "PHONE+MON3",
        icon="fast search",
        on=k,
        outlines=[[[round(x + a * (q - 3), 2), 254.25], [x + a * q, 255.5], [round(x + a * (q - 3), 2), 256.75]] for q in (0, 3)],
        color="#ededed",
    )
for t, u0, u1, col in (("DN-", 14.8, 42.8, "#e6e6e6"), ("S", 44.2, 54.2, "#b5232b"), ("3700", 55.2, 98.6, "#e6e6e6")):
    P.text(
        t, None, "HARD+LAST+PHONE", on="screen", uv=[u0, 2.8, u1, 8.9], color=col, note="part of the name DN-S3700; the S is red"
    )
P.brand([133, 355.0, 190, 358.0], "TOP", "maker's name on the fascia")
P.brand([133, Z(-13), 190, Z(-2)], "HFRONT", "maker's name on the sloping fascia", face="front")
P.brand([288.6, 153.2, 303.8, 161.4], "PHONE", "MIDI logo")
P.brand([290.6, 165.2, 301.8, 174.2], "PHONE", "compact disc logo")
P.brand([290.0, 178.2, 302.6, 183.4], "PHONE", "MP3 mark")
for f in ("left", "right"):
    P.brand([125, Z(-55), 230, Z(-33)], "LAST", "maker's name on the side wall", face=f)
P.brand([122, Z(5.5), 201.5, Z(24.5)], "BACK", "maker's name on the rear of the display housing", face="rear")
P.brand(
    [146.8, Z(-78.7), 210.4, Z(-44.3)],
    "BACK",
    "rating label with the maker's name, serial number and approval marks",
    face="rear",
)


def rear(t, cx, z, w_, h1=2.4, **k):
    P.text(
        t,
        [round(cx - w_ / 2, 2), round(Z(z) - h1 / 2, 2), round(cx + w_ / 2, 2), round(Z(z) + h1 / 2, 2)],
        "BACK",
        face="rear",
        color=WHITE,
        **k,
    )


for t, x, z, w_, h1 in (
    ("FADER", 238.8, -40.4, 11.2, 2.4),
    ("D-LINK", 222.6, -40.6, 12.2, 2.4),
    ("(For use with", 222.8, -43.8, 11.8, 1.6),
    ("DENON DN-S3700 only)", 222.2, -46.4, 21.6, 1.6),
    ("USB B", 185.4, -38.2, 10.2, 2.4),
    ("(PC/MIDI)", 185.4, -41.2, 9.8, 1.7),
    ("USB A", 167.9, -37.7, 10.2, 2.4),
    ("L", 262.4, -40.2, 1.8, 2.4),
    ("R", 262.4, -55.0, 2.0, 2.4),
    ("LINE OUT", 271.2, -65.0, 12.6, 2.4),
    ("DIGITAL OUT", 246.2, -65.4, 17.0, 2.4),
    ("KEYBOARD", 222.3, -77.3, 19.0, 2.4),
    ("ON/OFF", 57.4, -33.0, 12.4, 2.4),
    ("CAUTION", 107.4, -62.4, 21.0, 3.4),
    ("RISK OF ELECTRIC SHOCK", 107.4, -66.3, 21.0, 1.6),
    ("DO NOT OPEN", 107.4, -68.6, 12.4, 1.6),
    ("WARNING : SHOCK HAZARD-DO NOT OPEN.", 107.0, -71.5, 48.0, 2.0),
    ("AVIS : RISQUE DE CHOC ELECTRIQUE-NE PAS OUVRIR.", 107.0, -74.6, 48.0, 2.0),
):
    rear(t, x, z, w_, h1)
P.print(
    "printed_icon", [165.0, round(Z(-28.6), 2), 171.2, round(Z(-25.8), 2)], "BACK", face="rear", icon="USB trident", color=WHITE
)
for x, n in ((125.6, "warning triangle with a flash"), (88.9, "warning triangle with an exclamation mark")):
    P.print("printed_icon", [x - 5.3, round(Z(-69.6), 2), x + 5.3, round(Z(-60.6), 2)], "BACK", face="rear", icon=n, color=WHITE)

for f in P.prints["top"]:  # the top face has its own outline: a level just above it lets the check build show the printing
    if f.get("level") is None and not f.get("on") and f["kind"] != "brand_mark":
        f["level"] = 0.03


# ---- 11b openings of the printed face ---------------------------------------------------------------------------------------
def opening(it):
    """outline of the opening round one placed key, pocket or ring, in plan"""
    v = {
        n[8:]: float(q)
        for n, q in P.parts[it["part"]]["dims"].items()
        if n in ("opening_dia", "opening_w", "opening_d", "opening_corner_r")
    }
    if not v or it.get("part") in ("side_light",):
        return None
    x, y = float(it.get("a", it.get("x"))), float(it.get("b", it.get("y")))
    t = math.radians(it.get("kw", {}).get("rot_deg") or 0)
    pts = (
        ring(0, 0, v["dia"] / 2, 36)
        if "dia" in v
        else corners(v["w"], v["d"], [min(v["corner_r"], v["w"] / 2 - 0.05, v["d"] / 2 - 0.05)] * 4)
    )
    return rel([[x + a * math.cos(t) - b * math.sin(t), y + a * math.sin(t) + b * math.cos(t)] for a, b in pts], MX, MY)


OPEN = [o for o in (opening(i) for i in P.items if i["part"] in P.parts and (i.get("face") or "top") == "top") if o]
OPEN.append(rel([[295.0, 196.5], [297.7, 196.5], [297.7, 305.3], [295.0, 305.3]], MX, MY))  # slot of the pitch fader
for q in P.parts["top_face"]["profile"]["solids"]:
    q["holes"] = q["holes"] + OPEN
print(len(OPEN), "openings in the printed face")

# ---- 12 proof and words --------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat-PHONE.json"):
    P.flat_file(
        "PHONE",
        "work/flat-PHONE.json",
        note="the photo was first laid flat on the top face with its solved camera; most of the pieces listed as moved are black keys in a black face without a clear edge. In the overlay the outlines sit on the feet of the keys; tall pieces lean away from them because the photo is taken from close by. The maker picture puts CUE, PLAY and the front middle 1 to 1.5 mm off the real photos; the real photos were trusted there",
    )
for k, s_ in (
    ("last", "LAST"),
    ("slot", "SLOT"),
    ("mon2", "MON2"),
    ("mon3", "MON3"),
    ("mon4", "MON4"),
    ("back", "BACK"),
    ("mon1", "MON1"),
    ("hard", "HARD"),
):
    if os.path.exists(f"{P.raw}/work/cam-{k}.json"):
        P.camera_file(s_, f"work/cam-{k}.json")
P.gaps = [
    "The checker names an overlap of source.cd and source.usb: the two keys are turned by 39 and 46 degrees, so only the upright boxes round them touch; the keys themselves stand about 1.3 mm apart (centres 16 mm apart, 14.7 wide).",
    "No straight-on picture of the left or right end was found (review, two used listings, five shops and the news pages were looked through): the side walls were read from angled pictures (LAST, BACK, ROUND, SIDEB).",
    "The owner's manual could only be read as text: its pdf did not download, so its drawings were not used. No dimension drawing was found.",
    "The maker's straight-on picture is small (2.63 px per mm) and is a composite: CUE, PLAY and the front middle lie 1 to 1.5 mm off the real photos.",
    "Thickness of the slip sheet, the slip mat and the record are a split of one measured sum (4.2 mm); wall thicknesses, the depth of pockets and the inside of the case are estimates.",
    "The underside was read from one photo with a camera solved on the feet and two corners: places there are good to about 1 mm. A second photo of the underside is blurred.",
    "How far the power switch and the cord bush stand out is good to 2 mm only. The power switch differs a little between the unit for Europe and the one for Japan.",
    "The comma-shaped grooves of the clamper, the flutes of the EFFECTS knob (20) and the poles of the motor are counted only in part.",
    "Phase of the three dot rows to each other was not measured.",
    "No single spare part pictures were found; part numbers come from the maker's parts list.",
]
P.brief = dict(
    summary="Black CD and USB player with a real 9 inch record turning on a direct drive platter, a leaning display housing behind it, white rubber keys, champagne side covers and four large metal feet.",
    start_from="Platter: the PLX-500 packet (rim, cone and dot rows), much smaller and steeper. Keys and prints: the DDJ-SB3 packet.",
    new_shapes=[
        "Display housing whose front wall follows the platter in an arc, face leaning 15.6 degrees.",
        "Front with a bowed wall, a lens-shaped sloping fascia, a slim light bar and a CD slot with a finger dip.",
        "Feet made of two metal ringed discs with a dark groove.",
        "Record with a chrome clamper held by two screws over a spindle with a collar.",
        "Raised plateau with three turned obround keys and a curved red strobe window.",
        "Key strips: three flat keys in one obround pocket, four times.",
        "Pitch fader cap with two feet, hollow flanks and a flat ridge.",
    ],
)
P.play = [
    "The platter turns clockwise seen from above at 33 1/3 or 45 rpm; the record, slip mat and clamper turn with it.",
    "PLAY/PAUSE and CUE light green and orange.",
    "The knob rings, the two bars beside the display and the front bar light blue; the strobe window lights red.",
    "The small lights of the round keys are orange.",
    "The pitch fader runs 100 mm; its zero line is at y 250.8.",
    "The PARAMETERS knob turns without end and is pressed for ENTER.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
