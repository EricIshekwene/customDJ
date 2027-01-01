"""HeadacheSound OMNI packet (2021 production unit). Run: python tools/packet.py  (needs the private raw folder; see sources.json)

Numbers: pub = stated by the maker. photo = measured on the maker's own studio pictures: eight of them were solved together as one bundle
(43 common marks, vertical walls, square body), scale from the published 300 mm. drw = read off the maker's manual drawings."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "headache-sound-omni"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
P.source(
    "SPEC",
    url="http://www.headachesound.com/omnifeatures",
    title='Maker page "OMNI features": size with lid 30x30x9 cm, 2.5 kg, functions, colours',
    kind="page",
)
P.source(
    "MAN1",
    "manual/OMNI_Basis_Set_Up_1_2.png",
    title="Manual sheet 1: rear panel drawing, box contents, closed unit (first production run)",
    tag="drw",
    tol=1.0,
)
P.source(
    "MAN2",
    "manual/OMNI_Basis_Set_Up_2_2.webp",
    title="Manual sheet 2: named top and rear views, underside drawing",
    tag="drw",
    tol=2.0,
)
for k, f, t in (
    ("TOP", "OMNI_Lid_Body.webp", "Maker picture, navy blue straight from above, 2500 px"),
    ("WHITE", "WhiteBody.webp", "Maker picture, white, front, high, 2500 px"),
    ("WCLOSE", "WhiteCloseUp.jpg", "Maker close-up, white: controls, printing, platter"),
    ("WLID", "WhtieLid.webp", "Maker picture, white standing on its own lid"),
    ("WCOVER", "WhiteCover.webp", "Maker picture, white with the lid closed"),
    ("FADERS", "OMNIFaders.webp", "Maker picture, navy blue from the front right corner"),
    ("REARG", "BackPanelOMNI_CloseUp.webp", "Maker close-up, Goldsmith version from the rear left, high"),
    ("REARA", "OMNI_BackPanel_A.jpg", "Maker picture, navy blue, rear straight on, open, 2480 px"),
    ("REARB", "OMNI_BackPanelB.webp", "Maker picture, navy blue, rear straight on, closed, 2480 px"),
    ("LIDSQ", "Lid_Square.jpg", "Maker picture, lid from above at an angle"),
    ("GOLD", "GoldSmithOMNI.webp", "Maker picture, Goldsmith version with slip mat"),
    ("GCAP", "GoldSmithCap.jpg", "Maker close-up, gold fader cap"),
    ("NAVY", "NavyCloseUp.webp", "Maker close-up, navy blue: controls and front recess"),
    ("DARK", "DarkCloseUp.webp", "Maker close-up, matte black"),
    (
        "OLD7",
        "thegadgetflow_Headache-Sound-OMNI-Portable-Record-Player-07.jpg",
        "Early 2019 unit straight from above (other logo and words)",
    ),
):
    P.source(k, "photo/squarespace-cdn_" + f if k != "OLD7" else "photo/" + f, title=t, tag="photo", tol=0.4)

ph = lambda v, src="WHITE+TOP+WCLOSE", how=None, tol=0.3: photo(v, src, how or "eight maker pictures solved together", tol)
rA = lambda v, how="rear straight on", tol=0.3: photo(v, "REARA+REARB", how, tol)
ds = lambda v, how="underside drawing, camera solved on the measured body", tol=2.5: drw(v, "MAN2", how, tol)

# ---- shapes ------------------------------------------------------------------------------------------------------------------
r2 = lambda v: round(float(v), 3)
R3 = lambda L: [[r2(a) for a in q] for q in L]


def arc(cx, cy, r, a0, a1, n=8):
    return [
        [cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))]
        for k in range(n + 1)
    ]


def rr(w, d, r, cx=0.0, cy=0.0, n=6):
    a, b = w / 2 - r, d / 2 - r
    return R3(
        arc(cx + a, cy + b, r, 0, 90, n)
        + arc(cx - a, cy + b, r, 90, 180, n)
        + arc(cx - a, cy - b, r, 180, 270, n)
        + arc(cx + a, cy - b, r, 270, 360, n)
    )


disc = lambda dia, cx=0.0, cy=0.0, n=40: R3(arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1))
sol = lambda L, src, tol=0.4, c="photo", **k: dict(kind="solids", solids=L, c=c, src=src, tol=tol, **k)
cut = lambda **k: dict(cut=True, **k)
hexa = lambda af: R3(
    [[af / math.sqrt(3) * math.cos(math.radians(60 * k)), af / math.sqrt(3) * math.sin(math.radians(60 * k))] for k in range(6)]
)
L_ = lambda x, y, z=0.0: [r2(x - 150), r2(y - 150), r2(z)]
cross = lambda w, t, z, h=2: [cut(box=[w, t, h], at=[0, 0, z]), cut(box=[t, w, h], at=[0, 0, z])]

# ---- main levels (z above the desk) ----------------------------------------------------------------------------------------------
Z0, ZT, ZD = 1.0, 50.6, 41.8
W, D = pub(300, "SPEC", "30x30x9 cm; the pictures give 300.1"), pub(300, "SPEC", "30x30x9 cm; the pictures give 299.9")
FOOT = est(
    1.0, "dark strip under the case is about 1 mm: bottom plate and foot together; no picture shows a foot from the side", 0.8
)
H = ph(ZT, "REARA+REARB+WLID", "body 49.6 high plus the estimated foot of 1.0", 0.6)
P.identity = dict(
    brand="HeadacheSound Electronics",
    model="OMNI",
    maker="HeadacheSound Electronics",
    category="turntable",
    decks=1,
    mixer_channels=0,
    year_released=2019,
    status="sold in small runs",
    revision="The packet describes the later production unit in the maker's present studio pictures (rear words DVS and POWER, keys E.Q. and REV.), most likely Rev 2 of 2021.",
    revisions=[
        "2018: white prototypes; other start button, side wall and headshell.",
        "2019 launch units: other logo place, keys MODE and DIRECTION instead of E.Q. and REV., start button in a wide dished ring, 6.35 mm sockets at the rear, no lowered fader decks on the first ones.",
        'First production run, as the manual draws it: one rear word "DVS + POWER", maker words on the top.',
        "2021 unit (this packet): letters O M disc N I on the top, two separate words DVS and POWER, 3.5 mm sockets.",
        "Goldsmith: the same unit in black with gold tonearm and gold metal fader caps.",
    ],
    colours=["navy blue", "matte black", "white", "Goldsmith: matte black with gold arm and caps", "wine red (early)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(50.0, "TOP+WHITE", "all four corners, top and bottom", 0.3),
    published=dict(width_mm=W, depth_mm=D, height_mm=pub(90, "SPEC", "with lid"), weight_kg=pub(2.5, "SPEC", "with lid")),
    measured=dict(
        body_without_feet_mm=rA(49.6),
        height_with_lid_without_feet_mm=rA(89.9, "two pictures; a third one, solved by itself, gives 90.2", 0.5),
        fader_deck_z_mm=ph(ZD, "FADERS+WLID"),
        highest_point_open_mm=rA(87.0, "top of the tonearm weight", 0.5),
    ),
    feet=dict(
        count=4, dia_mm=20.8, centres_mm=[dict(x=a, y=b) for a, b in ((38.4, 38.4), (261.6, 38.4), (38.4, 262), (261.6, 262))]
    ),
    engine=dict(
        body_color="#2f6596",
        face_color="#2f6596",
        top_color="#33699a",
        legend_color="#f2f4f5",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
BLUE, BLK, WHITE = "#33699a", "#1d1d1f", "#f2f4f5"
P.materials = [
    dict(
        part="case", material="plastic (est), painted or dyed", finish="satin matt, very fine grain", color=BLUE, src="TOP+FADERS"
    ),
    dict(
        part="platter, tonearm",
        material="CNC machined aluminium, anodised (stated)",
        finish="satin black",
        color="#3a3a3b",
        src="SPEC+WCLOSE",
    ),
    dict(
        part="fader caps",
        material="light plastic (stated); Goldsmith: solid aluminium",
        finish="satin black with white line",
        color="#1f1f21",
        src="SPEC",
    ),
    dict(part="lid", material="tinted translucent plastic", finish="smoked black, matt", color="#2a2a2b", src="REARB+WCOVER"),
]
P.specs = dict(
    drive="belt drive",
    speeds="33, 45 and Ultra",
    pitch_range_pct="+-15 at 33 and 45, +-50 in Ultra",
    eq="Scratch, Flat, Hi-Fi",
    faders="two contactless faders, 45 degrees; one is the cut, the other the volume",
    cartridge="Audio-Technica AT3600L",
    tracking_force_g=4,
    speaker_w=5,
    battery="two 18650 cells, up to 8 h",
    charge="USB-C 5 V, 1 to 2 A",
    bluetooth="audio receiver",
    weight_kg=2.5,
)
P.io = [
    dict(panel="rear", what="RCA pair PHONO", count=2),
    dict(panel="rear", what="RCA pair LINE", count=2),
    dict(panel="rear", what="headphones 3.5 mm", count=1),
    dict(panel="rear", what="AUX 3.5 mm", count=1),
    dict(panel="rear", what="USB-C (DVS and POWER)", count=2),
]
P.check("height with lid, without feet, two rear pictures", 89.9, 90, "SPEC", 0.6)
P.check("height with lid, third picture solved by itself (without feet)", 90.16, 90, "SPEC", 0.6)
P.check("depth of the body when the width is set to 300", 299.9, 300, "SPEC", 0.3)
P.check("distance of the two cartridge screws, standard half inch", 12.59, 12.7, "TOP", 1.2)
P.check("USB-C cut-out against the standard 8.94 shell", 9.0, 8.94, "REARA", 1.5)

# ---- case ----------------------------------------------------------------------------------------------------------------------------
z = lambda v: r2(v - Z0)
RAMP = R3(
    [[-8.13 - 0.9, z(ZT) + 0.98], [-8.13, z(ZT)], [0, z(ZD)], [160, z(ZD)], [160, z(ZT) + 0.98]]
)  # cross-section of a lowered deck, seen along its ramp
PX, PY = ph(150.3, how="rim and spindle, seven pictures", tol=0.2), ph(190.25, how="rim and spindle, seven pictures", tol=0.2)
SCR = [
    ("left_rear", 12.95, 240.70),
    ("left_front", 59.40, 286.85),
    ("right_rear", 287.00, 240.70),
    ("right_front", 240.80, 286.75),
]
LEDS = [("left_rear", 7.9, 235.0), ("left_front", 64.9, 291.8), ("right_rear", 292.3, 235.3), ("right_front", 235.2, 291.8)]
HX = ((78.0, 95.0), (205.0, 222.0))
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=rA(49.6)),
    dims=dict(
        corner_r=ph(50.0),
        deck_below_top=ph(8.8, "FADERS+WLID", "the two front corners are lowered for the faders", 0.3),
        ramp_deg=ph(47, "FADERS", "slope between top and deck", 3),
        ramp_top_break_y=ph(179.0, "FADERS+WLID", "on both side walls", 0.5),
        ramp_low_break_y=ph(190.4, "FADERS+WLID", "on both side walls", 0.5),
        front_top_x0=ph(119.0, "FADERS+WLID", "top level reaches the front wall between these two", 0.7),
        front_top_x1=ph(178.6, "FADERS+WLID", tol=0.7),
        front_deck_x0=ph(108.5, "WLID+WCOVER", tol=0.7),
        front_deck_x1=ph(191.4, "WLID+WCOVER", tol=0.7),
        well_dia=ph(181.0, "WHITE+TOP", "opening round the platter", 0.7),
        well_floor_z=est(46.6, "dark in every picture", 2),
        rear_bay_x0=rA(71.5),
        rear_bay_x1=rA(229.0),
        rear_bay_top_z=rA(40.5),
        rear_bay_corner_r=rA(7.0, tol=0.6),
        rear_bay_depth=photo(8.7, "REARG+REARA", "printed face behind the rear wall; the sockets agree from two directions", 0.4),
        hinge_notch_w=rA(17.0),
        hinge_notch_h=rA(3.1),
        hinge_notch_depth=photo(4.0, "TOP+REARG", "seen from above", 1),
        latch_recess_x0=photo(127.0, "FADERS+WLID+WCOVER", None, 0.5),
        latch_recess_x1=photo(172.7, "FADERS+WLID+WCOVER", None, 0.5),
        latch_recess_depth_left=photo(1.2, "FADERS", None, 0.5),
        latch_recess_depth_right=photo(3.2, "FADERS", None, 0.6),
        latch_recess_low_z=photo(42.9, "WCOVER", None, 0.5),
        handle_slot_w=ds(122),
        handle_slot_d=ds(28),
        handle_slot_cy=ds(274.5),
        handle_slot_depth=est(20, "dark in the drawing; fingers must fit", 6),
        wall=est(3.0, "usual wall", 1),
    ),
    profile=sol(
        [
            dict(xy=rr(300, 300, 50, n=30), h=49.6),
            cut(pts=RAMP, d=420, turn=45, at=[95.2, 95.2, 0]),
            cut(pts=RAMP, d=420, turn=135, at=[-95.2, 95.2, 0]),
            cut(cyl=[181.0, 12], at=L_(150.3, 190.25, z(46.6))),
            cut(cyl=[16, 20], at=L_(150.3, 190.25, z(38))),
            cut(
                pts=R3(
                    [[-78.75, -2], [78.75, -2], [78.75, z(33.5)]]
                    + arc(71.75, z(33.5), 7, 0, 90, 6)[1:]
                    + arc(-71.75, z(33.5), 7, 90, 180, 6)
                ),
                d=26,
                at=L_(150.25, 0),
            ),
            cut(xy=rr(297, 297, 48.5, n=24), h=3.0, at=[0, 0, -1]),
            cut(xy=rr(122, 28, 13.9), h=22, at=L_(150, 274.5, -1)),
            cut(box=[22.5, 2.4, 9], at=L_(138.25, 300, z(45))),
            cut(box=[23.2, 6.4, 11], at=L_(161.1, 300, z(42.9))),
            cut(cyl=[37.5, 14], axis=[1, 0, 0], at=L_(289, 149, z(24.5))),
        ]
        + [cut(box=[17, 8, 4], at=L_((a + b) / 2, 0, z(47.5))) for a, b in HX]
        + [cut(box=[14, 14, 2], at=L_((a + b) / 2, 0, z(47.5))) for a, b in HX]
        + [cut(cyl=[7.4, 3], at=L_(x, y, z(40.3))) for _, x, y in SCR]
        + [cut(cyl=[1.7, 3], at=L_(x, y, z(40.3))) for _, x, y in LEDS]
        + [
            cut(box=[52.5, 3.2, 14], turn=45, at=L_(36.3, 263.6, z(30))),
            cut(box=[52.5, 3.2, 14], turn=-45, at=L_(263.9, 263.75, z(30))),
        ]
        + [
            cut(cyl=[d, 9], at=L_(x, y, z(43)))
            for x, y, d in (
                (275.2, 47.2, 27.3),
                (275.1, 84.7, 18.4),
                (275.1, 114.8, 6.8),
                (275.1, 145.05, 6.8),
                (130.1, 290.8, 6.8),
                (170.4, 290.8, 6.8),
            )
        ]
        + [cut(cyl=[1.5, 3], at=L_(x, y, z(49))) for y in (125.8, 156.0) for x in (272.1, 275.4, 278.6)]
        + [cut(cyl=[6, 6], at=L_(x, y, z(46))) for x, y in ((63.4, 30.8), (174.7, 29.6))],
        "FADERS+WLID+WCOVER+REARA",
        0.5,
        base="1.0 above the desk; the point is the middle of the case",
    ),
    look=dict(type="chassis"),
    material="plastic (est)",
    colour=BLUE,
    finish="satin matt, very fine grain; edges almost sharp",
    detail=[
        "A plain square block with 50 mm corners and upright walls.",
        "Both front corners are lowered by 8.8 mm: from there a flat ramp of about 45 degrees rises to the top level; its line runs at 45 degrees across the corner.",
        "A thin groove follows the end of each ramp at the front wall.",
        "Front middle: a shallow recess on the left and a deeper one on the right for the latch of the lid.",
        "Rear: a bay open at the bottom with the black socket panel 8.7 mm behind the wall, and two notches for the tongues of the lid.",
        "Right wall: a round field of upright slots for the speaker.",
        "Underside: a long slot to hold the unit with the fingers.",
    ],
    refs=[
        ("TOP", "outline and every opening from above"),
        ("FADERS", "front right corner: deck, ramp, right wall"),
        ("WLID", "front with both ramps and the latch recess"),
        ("REARA", "rear bay and notches"),
        ("REARG", "rear left corner from above"),
        ("MAN2", "underside"),
    ],
    build=[
        "Rounded square block, 300 x 300 x 49.6, corner radius 50.",
        "Cut the two lowered decks with the profile given (45 degrees to the walls).",
        "Cut the platter well, the rear bay, the two notches, the front recess, the handle slot and the holes of the controls.",
        "Bevel all edges by 0.3 mm.",
    ],
    unknown=["wall thickness and everything inside", "depth of the platter well", "exact material"],
)
P.part(
    "bottom_plate",
    "Bottom plate",
    "plate",
    dict(
        w=est(296.4, "let in from below; the drawing shows a narrow double line", 1.5),
        d=est(296.4, "as its width", 1.5),
        h=est(1.8, "0.7 of it shows as a dark strip under the case all round", 0.6),
    ),
    dims=dict(
        corner_r=est(48.2, "follows the case", 1.5),
        hole_ring_r=ds(20.4, "three holes round the platter axis"),
        hole_dia=ds(8.3, tol=1.5),
        slot_w=ds(122),
        slot_d=ds(28),
    ),
    profile=sol(
        [
            dict(
                xy=rr(w, w, c, n=24),
                holes=[rr(122, 28, 13.9, 0, 124.5)] + [disc(8.3, a, b, 20) for a, b in ((0, 19.6), (17.4, 50), (-17.6, 49.8))],
                h=h,
                at=[0, 0, q],
            )
            for w, c, h, q in ((298.0, 49.0, 0.7, 0), (296.4, 48.2, 1.1, 0.7))
        ],
        "MAN2+REARB",
        2.5,
        "drw",
        base="0.3 above the desk",
    ),
    look=dict(type="plate"),
    material="plastic or metal sheet (est)",
    colour="#161617",
    finish="matt black",
    refs=[("MAN2", "underside drawing with feet, screws, three holes and handle slot"), ("REARA", "dark edge below the bay")],
    build=["Flat plate with the handle slot and three holes in a triangle right under the platter axis."],
    unknown=["true thickness", "labels: no photo of the underside exists"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=ds(20.8, tol=1.5), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#0d0d0d",
    finish="matt",
    refs=[("MAN2", "four large rings on the underside"), ("REARB", "shadow gap")],
    build=["Flat round pad; its upper 0.7 mm sits in the bottom plate, 0.3 mm stands out."],
    unknown=["true height"],
)
P.part(
    "case_screw",
    "Screw of the bottom plate",
    "screw",
    dict(dia=est(6.0, "the hole is about 8.5 in the drawing", 1.5), h=est(2.0, "usual pan head", 0.7)),
    dims=dict(hole_dia=ds(8.5, tol=1.5)),
    profile=sol([dict(rz=[[0, 0], [3.0, 0], [3.0, 1.5], [2.4, 2.0], [0, 2.0]])] + cross(3.2, 0.7, 1.2), "MAN2", 1.5, "est"),
    look=dict(type="screw"),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("MAN2", "four small holes near the corners"), ("REARB", "not visible from the rear")],
    build=["Pan head with a cross recess, pointing down."],
    unknown=["head shape"],
)
P.part(
    "speaker_grille",
    "Speaker slots in the right wall",
    "grille",
    dict(w=ph(37.4, "FADERS", "field of slots", 0.5), hgt=ph(37.4, "FADERS", tol=0.5), protrude=est(3.0, "wall thickness", 1)),
    dims=dict(
        columns=ph(8, "FADERS", "counted", 0),
        rows=ph(2, "FADERS", "counted", 0),
        slot_w=ph(2.3, "FADERS", tol=0.2),
        slot_pitch=ph(4.85, "FADERS", tol=0.1),
        bar_h=ph(3.0, "FADERS", "bar between the rows", 0.4),
    ),
    profile=None,
    look=dict(type="grille"),
    material="part of the case",
    colour=BLUE,
    finish="as the case",
    detail=[
        "Upright slots with small round ends, cut off by a circle.",
        "In reality it is one piece with the wall; here it is a disc that closes the round hole.",
    ],
    refs=[("FADERS", "right wall, laid flat"), ("MAN2", "named: 5 W speaker")],
    build=["Disc with sixteen slots, level with the wall."],
    unknown=["the speaker behind it"],
)


def grille():
    out = []
    for k in range(8):
        c = -16.975 + 4.85 * k
        for s in (1, -1):
            a, b = c - 1.15, c + 1.15
            f = lambda u: math.sqrt(max(18.7**2 - u * u, 0))
            ta, tb = f(a), f(b)
            if min(ta, tb) < 2.2:
                ta, tb = max(ta, 1.9), max(tb, 1.9)
            q = [[a, 1.9], [a + 0.4, 1.5], [b - 0.4, 1.5], [b, 1.9], [b, tb], [(a + b) / 2, f((a + b) / 2)], [a, ta]]
            out.append(R3([[u, s * v] for u, v in (q if s == 1 else q[::-1])]))
    return out


P.parts["speaker_grille"]["profile"] = sol(
    [dict(xy=disc(37.5, n=64), holes=grille(), h=3.0), dict(cyl=[37.4, 0.4], at=[0, 0, -5], colour="#050505")],
    "FADERS",
    0.5,
    base="3.0 behind the wall face",
)
P.part(
    "fader_screw",
    "Screw beside a fader",
    "screw",
    dict(dia=ph(6.0, "FADERS+WLID", tol=0.3), h=est(3.0, "head only", 0.6)),
    dims=dict(
        opening_dia=ph(7.4, "FADERS+WLID", "seat in the deck", 0.4), hex_af=ph(2.4, "FADERS+GCAP", "six-sided socket", 0.3)
    ),
    profile=sol(
        [dict(rz=[[0, 0], [3.0, 0], [3.0, 2.7], [2.7, 3.0], [0, 3.0]]), cut(xy=hexa(2.4), h=3, at=[0, 0, 1.5])],
        "FADERS+GCAP",
        0.3,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#3b3a3b",
    finish="black, socket head",
    refs=[("FADERS", "both screws of the right fader"), ("GCAP", "close-up")],
    build=["Socket head level with the deck in a slightly wider seat."],
    unknown=["thread"],
)
P.part(
    "fader_led",
    "Lamp at the end of a fader",
    "led",
    dict(dia=ph(1.7, "FADERS+WCLOSE", tol=0.3), h=est(0.8, "sunk", 0.4)),
    dims=dict(opening_dia=ph(1.7, "FADERS+WCLOSE", tol=0.3)),
    profile=sol([dict(cyl=[1.7, 0.8])], "FADERS", 0.3),
    look=dict(type="led"),
    light=dict(colour="#ffffff", where="small dot; its colour when lit is not shown"),
    material="clear plastic",
    colour="#c9c2c0",
    finish="pale, switched off",
    refs=[("FADERS", "pale dots outside the screws"), ("GCAP", "dot beside the screw"), ("WCLOSE", "white unit")],
    build=["Small round light guide just under the deck."],
    unknown=["colour when lit"],
)
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(9.2, "FADERS+WLID+WCLOSE", "foot, along the slot", 0.5),
            d=ph(21.2, "FADERS+WLID+WCLOSE", "foot, across the slot", 0.5),
            h=ph(13.8, "FADERS+WLID", "top at z 55.6", 0.4),
            color="#1f1f21",
            line=True,
            line_color="#f4f4f4",
        )
    ),
    dims=dict(
        top_len=ph(18.0, "FADERS+WLID", tol=0.4),
        top_w_mid=ph(8.6, "FADERS+WLID", "the top is wide in the middle", 0.5),
        top_w_end=ph(4.0, "FADERS+WLID", "and narrow at both ends", 0.5),
        line_w=ph(1.1, "FADERS+WLID", tol=0.15),
    ),
    look=dict(type="crossfader"),
    profile=sol(
        [
            dict(
                pts=R3([[-4.6, 0], [4.6, 0], [4.55, 6], [4.3, 13.3], [3.9, 13.8], [-3.9, 13.8], [-4.3, 13.3], [-4.55, 6]]),
                d=21.2,
                within=dict(side=R3([[-10.6, 0], [10.6, 0], [9.2, 13.0], [8.7, 13.8], [-8.7, 13.8], [-9.2, 13.0]]), w=12),
            ),
            cut(
                xy=R3([[2.0, -12], [2.0, -9.2], [3.6, -5.5], [4.3, 0], [3.6, 5.5], [2.0, 9.2], [2.0, 12], [9, 12], [9, -12]]),
                h=5,
                at=[0, 0, 11.6],
            ),
            cut(
                xy=R3(
                    [
                        [-2.0, -12],
                        [-2.0, -9.2],
                        [-3.6, -5.5],
                        [-4.3, 0],
                        [-3.6, 5.5],
                        [-2.0, 9.2],
                        [-2.0, 12],
                        [-9, 12],
                        [-9, -12],
                    ]
                ),
                h=5,
                at=[0, 0, 11.6],
            ),
            dict(box=[1.1, 17.6, 0.12], at=[0, 0, 13.75], colour="#f4f4f4"),
            dict(
                pts=[[-0.55, 0], [0.55, 0], [0.55, 13.4], [-0.55, 13.4]],
                d=0.12,
                axis=[0, -0.105, 0.9945],
                at=[0, 10.6, 0],
                colour="#f4f4f4",
            ),
            dict(
                pts=[[-0.55, 0], [0.55, 0], [0.55, 13.4], [-0.55, 13.4]],
                d=0.12,
                axis=[0, 0.105, 0.9945],
                at=[0, -10.6, 0],
                colour="#f4f4f4",
            ),
        ],
        "FADERS+WLID+WCLOSE",
        0.5,
    ),
    material="light plastic (stated); Goldsmith version: solid gold anodised aluminium, 3 g heavier",
    colour="#1f1f21",
    finish="satin black, white line over the top and down both ends",
    detail=[
        "Lens-shaped top: 8.6 wide in the middle, 4 at the ends; the foot is a plain rectangle.",
        "The Goldsmith cap has a black line instead of the white one.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=est(43, "slot 52.5 less the stem", 3)),
    mount="push fit (est)",
    refs=[("FADERS", "right cap"), ("WLID", "both caps"), ("WCLOSE", "both caps, front"), ("GCAP", "gold version, large")],
    build=[
        "Block that leans in at both ends from 21.2 to 18.",
        "Round the two long sides of the top to the lens shape and blend them into the straight foot.",
        "Inlay the white line.",
    ],
    unknown=["stem"],
)

# ---- platter --------------------------------------------------------------------------------------------------------------------------
Zp = 48.0
P.part(
    "platter",
    "Platter",
    "platter",
    dict(
        dia=ph(178.0, tol=0.4),
        h=ph(9.3, "WHITE+WCLOSE+REARA", "top of the rim at z 57.3; the lower edge is hidden in the well", 1.5),
    ),
    dims=dict(
        rim_top_dia=ph(175.0),
        edge_z=ph(55.0, tol=0.5),
        rim_top_z=ph(57.3, "WHITE+WCLOSE+REARA", tol=0.4),
        recess_outer_dia=ph(167.4),
        recess_floor_dia=ph(165.2),
        recess_depth=ph(0.5, tol=0.2),
        hole_dia=ph(12.0),
        hole_r=ph(73.5),
        hub_recess_dia=ph(25.8),
        hub_floor_dia=ph(23.8),
        hub_floor_z=ph(53.2, tol=0.8),
        thickness=pub(2.5, "SPEC", "metal platter with 2.5 mm thickness"),
    ),
    profile=sol(
        [
            dict(
                rz=R3(
                    [
                        [3.5, 3],
                        [11.5, 3],
                        [14, 6.3],
                        [84.5, 6.3],
                        [86.5, 5.5],
                        [86.5, 0],
                        [89.0, 0],
                        [89.0, 7.0],
                        [87.5, 9.3],
                        [83.7, 9.3],
                        [82.6, 8.8],
                        [12.9, 8.8],
                        [11.9, 5.2],
                        [3.5, 5.2],
                        [3.5, 3],
                    ]
                )
            )
        ]
        + [cut(cyl=[12, 14], at=[s * 73.35, s * -5.15, -2]) for s in (1, -1)],
        "WHITE+WCLOSE+TOP",
        0.4,
        base="48.0 above the desk",
    ),
    look=dict(type="platter"),
    material="aluminium, CNC machined (stated)",
    colour="#3a3a3b",
    finish="black anodised, satin, very fine turned lines",
    detail=[
        "Flat rim with a bevelled outer edge; inside it a floor 0.5 mm deeper for the slip mat.",
        "Two round holes opposite each other let the fingers lift the platter off and reach the belt.",
        "Dished middle with the bare spindle and its clip.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg="endless, clockwise"),
    refs=[
        ("WCLOSE", "close-up"),
        ("TOP", "straight from above"),
        ("FADERS", "edge from the side"),
        ("REARA", "height of the rim"),
    ],
    build=["Revolve the profile.", "Cut the two 12 mm holes."],
    unknown=["underside and belt path"],
)
P.part(
    "platter_clip",
    "Spring clip on the spindle",
    "ring",
    dict(dia=ph(11.0, "WCLOSE+WHITE", tol=1), h=est(0.7, "usual spring clip", 0.3)),
    dims=dict(inner_dia=ph(6.0, "WCLOSE", tol=0.8)),
    profile=sol(
        [dict(rz=[[3.0, 0], [5.5, 0], [5.5, 0.7], [3.0, 0.7], [3.0, 0]]), cut(box=[4.6, 5, 3], at=[0, 4.5, -1])], "WCLOSE", 1
    ),
    look=dict(type="ring"),
    material="spring steel",
    colour="#b9b9bb",
    finish="bright",
    refs=[("WCLOSE", "bright clip round the spindle"), ("NAVY", "the same")],
    build=["Ring open on one side."],
    unknown=["exact outline"],
)
P.part(
    "spindle",
    "Centre spindle",
    "other",
    dict(dia=ph(6.85, tol=0.2), h=ph(11.5, "WHITE+REARA+WCLOSE", "from the hub floor to its tip at z 64.6", 0.5)),
    profile=dict(
        kind="revolve",
        base="53.1 above the desk",
        rz=R3(
            [
                [0, 0],
                [3.425, 0],
                [3.425, 1.9],
                [3.0, 2.0],
                [3.0, 2.9],
                [3.425, 3.0],
                [3.425, 9.6],
                [3.1, 10.5],
                [2.3, 11.2],
                [1.0, 11.5],
                [0, 11.5],
            ]
        ),
        c="photo",
        src="WHITE+WCLOSE",
        tol=0.4,
    ),
    look=dict(type="spindle"),
    material="steel",
    colour="#d5d5d7",
    finish="polished",
    refs=[("WCLOSE", "bright pin"), ("REARA", "its tip over the platter")],
    build=["Revolve the profile."],
)
P.part(
    "slip_mat",
    "Slip mat, 7 inch",
    "other",
    dict(dia=est(164.0, "must lie inside the 165.2 floor", 1.5), h=est(1.0, "usual felt", 0.5)),
    dims=dict(hole_dia=est(7.2, "close round the spindle", 0.5)),
    profile=sol([dict(xy=disc(164, n=90), holes=[disc(7.2, n=24)], h=1.0)], "GOLD", 1.5, "est"),
    look=dict(type="platter"),
    material="felt",
    colour="#1a1a1b",
    finish="black felt with a white maker print (leave blank)",
    refs=[("GOLD", "mat on the platter"), ("MAN1", "listed in the box"), ("OLD7", "mat of an early unit")],
    build=["Flat disc; the print is a maker logo and stays off."],
    unknown=["thickness"],
)

# ---- tonearm --------------------------------------------------------------------------------------------------------------------------
GREY = "#464647"
AX, AY, AZ = ph(63.4, "WHITE+TOP+REARA", tol=0.3), ph(30.8, "WHITE+TOP+REARG", tol=0.4), 74.2
arm = lambda v, how=None, tol=0.3: photo(v, "REARA+TOP+WHITE", how, tol)
aref = [("REARA", "straight on from the rear"), ("WHITE", "front, high"), ("TOP", "from above")]
P.part(
    "arm_washer",
    "Washer under the tonearm",
    "ring",
    dict(dia=arm(13.6), h=arm(0.5, tol=0.15)),
    dims=dict(hole_dia=est(8, "hidden", 2)),
    profile=sol([dict(rz=[[4, 0], [6.8, 0], [6.8, 0.5], [4, 0.5], [4, 0]])], "REARA", 0.3),
    look=dict(type="ring"),
    material="metal",
    colour="#202021",
    finish="black",
    refs=aref,
    build=["Flat ring on the case."],
)
P.part(
    "arm_foot",
    "Turning post under the housing",
    "other",
    dict(dia=arm(10.0), h=arm(1.6, "visible gap between washer and housing")),
    profile=dict(kind="revolve", rz=[[0, 0], [5, 0], [5, 1.6], [0, 1.6]], c="photo", src="REARA", tol=0.3),
    look=dict(type="other"),
    material="metal",
    colour="#1b1b1c",
    finish="black",
    refs=aref,
    build=["Short round post; the housing turns on it on ball bearings (stated)."],
    unknown=["bearing"],
)
P.part(
    "arm_housing",
    "Tonearm housing",
    "tonearm",
    dict(dia=arm(26.0), h=arm(28.6, "z 52.7 to 81.3")),
    dims=dict(
        flat_from_z=arm(67.1),
        flat_w=arm(22.4, "two flats left and right on the upper half"),
        tunnel_h=est(13.5, "arm passes through; dark", 1.5),
    ),
    profile=sol(
        [
            dict(inset=[[0.25, 0], [0, 0.25], [0, 28.6]], w=26, d=26, r=12.99),
            cut(box=[10, 40, 20], at=[16.2, 0, 14.4]),
            cut(box=[10, 40, 20], at=[-16.2, 0, 14.4]),
            cut(cyl=[12.6, 30], axis=[1, 0, 0], at=[-15, 0, 21.5]),
        ],
        "REARA+WHITE",
        0.3,
        base="52.7 above the desk",
    ),
    look=dict(type="tonearm"),
    material="aluminium, CNC machined, anodised (stated)",
    colour=GREY,
    finish="satin black; gold on the Goldsmith",
    detail=[
        "Lower half a full cylinder; the upper half has a flat left and right where the arm goes through.",
        "One bearing screw at the front and one at the rear, level with the arm.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(75, "from the rest to the inner groove", 15)),
    refs=aref + [("REARG", "gold version close up")],
    build=["Cylinder, two flats, tunnel for the arm along the width."],
    unknown=["inside"],
)
P.part(
    "arm_cap",
    "Cover of the tonearm housing",
    "tonearm",
    dict(dia=arm(26.0), h=arm(1.5)),
    dims=dict(flat_x=arm(11.5, "flat on the right side only, from the middle")),
    profile=sol(
        [
            dict(inset=[[0, 0], [0, 1.25], [0.25, 1.5]], w=26, d=26, r=12.99),
            cut(box=[10, 40, 5], at=[16.5, 0, -1]),
            cut(cyl=[5.6, 2], at=[0, -9.6, 0.9]),
            cut(cyl=[5.6, 2], at=[0, 9.5, 0.9]),
        ],
        "WHITE+TOP+REARA",
        0.3,
        base="81.3 above the desk",
    ),
    look=dict(type="tonearm"),
    material="aluminium",
    colour="#4a4a4b",
    finish="satin black",
    refs=aref,
    build=["Disc with one flat and two screw seats."],
)
P.part(
    "arm_screw",
    "Screw of the housing cover",
    "screw",
    dict(dia=ph(5.0, "WHITE+TOP", tol=0.4), h=est(1.6, "round head", 0.4)),
    dims=dict(cross_w=ph(2.8, "WHITE+TOP", tol=0.4)),
    profile=sol([dict(rz=[[0, 0], [2.5, 0], [2.5, 0.7], [1.7, 1.5], [0, 1.6]])] + cross(2.8, 0.7, 0.8), "WHITE+TOP", 0.4),
    look=dict(type="screw"),
    material="steel",
    colour="#c9c9c9",
    finish="bright, cross recess",
    refs=[("WHITE", "both, laid flat"), ("TOP", "both")],
    build=["Round head with a cross recess."],
)
P.part(
    "bearing_screw",
    "Bearing screw of the arm",
    "screw",
    dict(dia=arm(3.4, tol=0.5), h=est(0.8, "nearly level with the housing", 0.4)),
    dims=dict(hex_af=arm(1.5, tol=0.4)),
    profile=sol([dict(cyl=[3.4, 0.8]), cut(xy=hexa(1.5), h=1, at=[0, 0, 0.3])], "REARA", 0.4),
    look=dict(type="screw"),
    material="steel",
    colour="#101011",
    finish="black",
    refs=[("REARA", "rear one at z 74.2"), ("WHITE", "front one"), ("MAN2", "drawn as a hole")],
    build=["Grub screw across the arm axis."],
)
P.part(
    "arm_axle",
    "Weight shaft",
    "tonearm",
    dict(dia=arm(5.1, tol=0.2), h=arm(39.0, "from x 52.7 to its end at 13.7", 0.6)),
    profile=dict(kind="revolve", rz=[[0, 0], [2.55, 0], [2.55, 38.5], [2.1, 39.0], [0, 39.0]], c="photo", src="REARA", tol=0.3),
    look=dict(type="tonearm"),
    material="metal",
    colour="#3a3a3b",
    finish="satin black",
    refs=aref,
    build=["Round rod with a small bevel at its end."],
)
P.part(
    "counterweight",
    "Counterweight",
    "tonearm",
    dict(dia=arm(24.9), h=arm(18.7, "x 24.7 to 43.4; three front pictures", 0.5)),
    dims=dict(bore=est(5.3, "slides on the shaft", 0.2), screw_at=arm(9.0, "from its right face", 0.8)),
    profile=sol(
        [dict(rz=[[2.65, 0], [12.1, 0], [12.45, 0.35], [12.45, 18.25], [12.1, 18.6], [2.65, 18.6], [2.65, 0]])], "REARA+TOP", 0.3
    ),
    look=dict(type="counterweight"),
    material="metal, turned",
    colour="#4e4e4f",
    finish="satin black; bright gold on the Goldsmith",
    motion=dict(kind="slide", axis="along the shaft", travel_mm=est(16, "free length of the shaft", 4)),
    refs=aref + [("REARG", "gold")],
    build=["Turned cylinder with fine bevels, a grub screw on top."],
    unknown=["weight"],
)
P.part(
    "weight_screw",
    "Grub screw of the weight",
    "screw",
    dict(dia=ph(3.8, "TOP+WHITE", tol=0.4), h=est(0.5, "level with the surface", 0.3)),
    dims=dict(hex_af=ph(1.8, "TOP", tol=0.4)),
    profile=sol([dict(cyl=[3.8, 0.5]), cut(xy=hexa(1.8), h=1, at=[0, 0, 0.15])], "TOP", 0.4),
    look=dict(type="screw"),
    material="steel",
    colour="#8d8d8d",
    finish="bright",
    refs=[("TOP", "on top of the weight"), ("WHITE", "the same")],
    build=["Socket grub screw."],
)
P.part(
    "arm_collar",
    "Collar of the arm tube",
    "tonearm",
    dict(dia=arm(11.8), h=arm(14.8, "x 74.6 to 89.4")),
    dims=dict(groove_x=arm(77.5, "middle of the two rubber rings")),
    profile=dict(
        kind="revolve", rz=[[0, 0], [5.9, 0], [5.9, 14.4], [5.5, 14.8], [0, 14.8]], c="photo", src="REARA+WHITE", tol=0.3
    ),
    look=dict(type="tonearm"),
    material="aluminium",
    colour=GREY,
    finish="satin black",
    refs=aref,
    build=["Turned sleeve; grub screw at x 81.9 on its rear side."],
)
P.part(
    "rubber_ring",
    "Rubber ring of the tracking force",
    "ring",
    dict(w=arm(1.2, "thickness", 0.2), d=arm(13.6, tol=0.6), h=arm(24.0, "loop from the collar down to the peg", 1)),
    profile=sol(
        [
            dict(
                path=R3(
                    [[0, 6.5 * math.sin(math.radians(a)), 17.6 + 6.5 * math.cos(math.radians(a))] for a in range(-90, 91, 15)]
                    + [[0, 3.55 * math.cos(math.radians(a)), 6.4 - 3.55 * math.sin(math.radians(a))] for a in range(0, 181, 20)]
                    + [[0, -6.5, 17.6]]
                ),
                dia=1.2,
            )
        ],
        "REARA+WHITE",
        0.5,
        base="56.6 above the desk",
    ),
    look=dict(type="ring"),
    material="rubber",
    colour="#19191a",
    finish="matt black",
    detail=["Two of them side by side; they pull the arm down."],
    refs=[("REARA", "two rings between collar and peg"), ("WHITE", "two rings on the collar")],
    build=["Endless loop over collar and peg."],
)
P.part(
    "ring_peg",
    "Peg of the rubber rings",
    "other",
    dict(dia=arm(5.9), h=arm(5.4, "x 74.6 to 80.0", 0.5)),
    dims=dict(end_flange=est(0.6, "keeps the rings on", 0.4)),
    profile=dict(
        kind="revolve", rz=[[0, 0], [2.75, 0], [2.75, 4.6], [2.95, 4.7], [2.95, 5.4], [0, 5.4]], c="photo", src="REARA", tol=0.4
    ),
    look=dict(type="other"),
    material="metal",
    colour="#262627",
    finish="black",
    refs=[("REARA", "below the collar, z 63"), ("WHITE", "its end")],
    build=["Short pin that points right out of the housing."],
)
P.part(
    "arm_tube",
    "Arm tube",
    "tonearm",
    dict(dia=arm(6.75, tol=0.2), h=arm(129.8, "x 89.4 to 219.2", 0.5)),
    look=dict(type="tonearm"),
    material="aluminium tube",
    colour="#3c3c3d",
    finish="satin black",
    refs=aref,
    build=["Straight round tube; it rises by 0.4 degrees toward the head in its rest."],
)


def head(x, y):
    return [r2(x - 244), r2(y - 30.8)]


PLATE = R3(
    [
        head(*q)
        for q in [
            (219.0, 36.8),
            (219.0, 23.2),
            (219.6, 21.9),
            (221.2, 21.4),
            (244.5, 21.0),
            (247.5, 20.6),
            (250.0, 19.4),
            (252.0, 19.1),
            (254.3, 19.4),
            (265.5, 24.9),
            (267.6, 25.6),
            (268.5, 26.8),
            (268.3, 28.6),
            (262.2, 41.9),
            (261.4, 43.2),
            (260.2, 43.5),
            (258.8, 43.1),
            (250.0, 38.9),
            (246.5, 37.2),
            (243.0, 36.4),
            (227.2, 36.4),
            (226.0, 37.4),
            (225.0, 39.6),
            (223.2, 40.3),
            (221.6, 39.8),
        ]
    ]
)


def slot(x0, y0, x1, y1, w=3.1):
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return R3([head(*q) for q in arc(x1, y1, w / 2, a - 90, a + 90, 6) + arc(x0, y0, w / 2, a + 90, a + 270, 6)])


hd = lambda v, how=None, tol=0.3: photo(v, "TOP+WHITE+REARA", how, tol)
P.part(
    "head_block",
    "Block of the headshell",
    "tonearm",
    dict(w=hd(8.5, "x 219.1 to 227.6"), d=hd(18.6, "y 21.6 to 40.2", 0.8), h=hd(9.2, "z 69.2 to 78.4")),
    profile=sol(
        [dict(box=[8.5, 18.6, 9.2], r=2.0, bevel=0), cut(cyl=[4, 12], axis=[1, 0, 0], at=[-1, 0, 4.8])], "REARA+WHITE", 0.6
    ),
    look=dict(type="tonearm"),
    material="aluminium",
    colour="#2b2b2c",
    finish="satin black",
    refs=aref,
    build=["Block that grips the tube; four leads come out of its front face."],
    unknown=["depth under the plate"],
)
P.part(
    "head_plate",
    "Headshell plate with finger lift",
    "tonearm",
    dict(
        w=hd(57.0, "x 219.0 to 276 with the lift", 0.8),
        d=hd(29.9, "y 13.6 to 43.5", 0.8),
        h=hd(7.6, "plate 1.7, tip of the lift at z 86", 0.4),
    ),
    dims=dict(
        plate_t=hd(1.7, tol=0.2),
        slot_w=hd(3.1, tol=0.3),
        slot_deg=hd(25, "direction of both slots", 2),
        lift_w=hd(2.4, tol=0.4),
        lift_t=hd(1.5, tol=0.2),
    ),
    profile=sol(
        [
            dict(xy=PLATE, holes=[slot(251.8, 23.2, 262.6, 27.6), slot(251.6, 36.0, 257.2, 38.6)], h=1.7),
            dict(
                path=R3(
                    [
                        head(266.0, 26.4) + [0.85],
                        head(267.3, 23.6) + [1.0],
                        head(268.6, 20.9) + [3.2],
                        head(269.6, 18.8) + [5.6],
                        head(270.7, 16.9) + [6.7],
                        head(273.4, 13.0) + [6.8],
                    ]
                ),
                dia=1.9,
            ),
        ],
        "TOP+WHITE+REARA",
        0.4,
        base="78.4 above the desk; the point is (244, 30.8)",
    ),
    look=dict(type="headshell"),
    material="aluminium sheet",
    colour="#4b4b4c",
    finish="satin black; gold on the Goldsmith",
    detail=[
        "Flat plate with a waist; its front part is turned by 25 degrees, both slots follow that angle, so the cartridge can be set straight or turned.",
        "The finger lift is a narrow strip bent up and out.",
        "In every maker picture the cartridge stands straight.",
    ],
    refs=aref + [("WCLOSE", "close-up")],
    build=["Outline 1.7 mm thick with two slots.", "Bend the strip of the lift: up by 6 mm, then level."],
)
P.part(
    "plate_screw",
    "Screw of the headshell plate",
    "screw",
    dict(dia=hd(4.2, tol=0.4), h=est(1.4, "round head", 0.4)),
    dims=dict(cross_w=hd(2.2, tol=0.4)),
    profile=sol([dict(rz=[[0, 0], [2.1, 0], [2.1, 0.5], [1.4, 1.3], [0, 1.4]])] + cross(2.2, 0.6, 0.7), "TOP+WHITE", 0.4),
    look=dict(type="screw"),
    material="steel",
    colour="#2c2c2d",
    finish="black, cross recess",
    refs=[("TOP", "both"), ("WHITE", "both")],
    build=["Small round head, half sunk in the plate."],
)
P.part(
    "cart_screw",
    "Screw of the cartridge",
    "screw",
    dict(dia=hd(6.2, "washer", 0.3), h=hd(11.0, "from the nut to its head at z 82.6", 0.6)),
    dims=dict(head_dia=hd(4.4, tol=0.4), nut_w=hd(5.4, tol=0.5), nut_h=hd(2.1, tol=0.3)),
    profile=sol(
        [
            dict(cyl=[2.4, 10]),
            dict(rz=[[0, 8.5], [3.1, 8.5], [3.1, 8.9], [2.2, 9.0], [2.2, 9.9], [1.5, 10.9], [0, 11.0]]),
            dict(cyl=[5.4, 2.1], at=[0, 0, 1.5]),
        ]
        + cross(2.4, 0.6, 10.2),
        "REARA+TOP",
        0.4,
        base="71.6 above the desk",
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfcfcf",
    finish="bright",
    refs=[("REARA", "head, washer and nut"), ("TOP", "both heads")],
    build=["Screw with washer above the plate and a nut under the ear of the cartridge."],
)
P.part(
    "cartridge",
    "Cartridge AT3600L",
    "tonearm",
    dict(
        w=arm(15.9, "x 239.4 to 255.3"), d=est(17.0, "ears must hold two screws 12.6 apart", 1.5), h=arm(13.9, "z 64.4 to 78.3")
    ),
    dims=dict(
        body_d=photo(11.0, "WHITE", "front side face seen from above", 2),
        metal_top_z=arm(71.7),
        rear_low_z=arm(65.5),
        front_low_z=arm(64.3),
        screw_pitch=pub(12.7, "SPEC", "half inch, standard"),
    ),
    profile=sol(
        [
            dict(side=[[-5.5, 7.4], [5.5, 7.4], [5.5, 13.9], [-5.5, 13.9]], w=15.0, at=[-0.2, 0, 0], colour="#1c1c1e"),
            dict(box=[5.6, 17.0, 4.6], r=1.0, at=[5.1, 0, 9.3], colour="#1c1c1e"),
            dict(
                pts=[[-6.7, 1.1], [7.8, 0], [7.8, 8.7], [2.9, 8.7], [2.9, 7.4], [-6.7, 7.4]], d=11.2, colour="#c6c5c2", metal=True
            ),
            dict(box=[1.4, 11, 12.6], at=[-7.2, 0, 1.2], colour="#1c1c1e"),
        ]
        + [
            dict(cyl=[1.0, 4.6], axis=[-1, 0, 0], at=[-7.9, y, h], colour="#d2b56a", metal=True)
            for y in (-2.5, 2.5)
            for h in (3.4, 7.6)
        ],
        "REARA+WHITE",
        0.8,
        base="64.4 above the desk",
    ),
    look=dict(type="cartridge"),
    material="black plastic body, metal shell",
    colour="#1c1c1e",
    finish="black, brushed grey metal shell",
    refs=[("REARA", "side view, very clear"), ("WHITE", "from above"), ("SPEC", "named")],
    build=["Black upper body with two ears, grey metal shell below, four pins at the rear."],
    unknown=["exact width"],
)
P.part(
    "stylus",
    "Stylus with its white guard",
    "tonearm",
    dict(w=arm(15.2, "x 250.6 to 265.8"), d=photo(8.5, "WHITE+WCLOSE", "front", 1.5), h=arm(14.4, "z 59.0 to 73.4")),
    profile=sol(
        [
            dict(
                pts=[
                    [-3.0, 5.2],
                    [-3.0, 14.0],
                    [7.3, 14.4],
                    [7.3, 10.0],
                    [7.6, 10.0],
                    [7.6, 2.9],
                    [6.8, 2.7],
                    [6.8, 0],
                    [0.6, 0],
                    [-2.6, 3.6],
                    [-7.6, 4.3],
                    [-7.6, 5.2],
                ],
                d=8.5,
            )
        ],
        "REARA",
        0.5,
        base="59.0 above the desk",
    ),
    look=dict(type="stylus"),
    material="white plastic",
    colour="#ecebe8",
    finish="milky white",
    detail=["The guard is on in all pictures; it folds up or comes off for playing."],
    refs=[("REARA", "side view"), ("WHITE", "front"), ("WLID", "front")],
    build=["White block in front of the cartridge with a slanted lower edge."],
    unknown=["needle and cantilever: hidden by the guard"],
)
P.part(
    "head_leads",
    "Leads of the cartridge",
    "cable",
    dict(dia=arm(1.0, tol=0.2), length=arm(11.5, "from the pins to the block", 1)),
    dims=dict(clip_dia=arm(1.6, tol=0.3), clip_l=arm(6.5, tol=0.8)),
    profile=sol(
        [
            q
            for y, h, c in ((-2.5, 9.0, "#c5312e"), (2.5, 9.0, "#e9e9e6"), (-2.5, 4.8, "#2a3fae"), (2.5, 4.8, "#2f8a4c"))
            for q in (
                dict(cyl=[1.6, 6.5], axis=[-1, 0, 0], at=[5.6, y, h], colour="#cfcfcf", metal=True),
                dict(
                    path=R3([[-0.9, y, h], [-3.0, y, h + 0.4], [-5.0, y * 0.8, h + 1.4], [-6.0, y * 0.6, h + 2.0]]),
                    dia=1.0,
                    colour=c,
                ),
            )
        ],
        "REARA",
        0.8,
        base="63.2 above the desk",
    ),
    look=dict(type="cable"),
    material="thin wires with metal clips",
    colour="#cfcfcf",
    finish="red and blue seen; white and green by the usual colour code",
    refs=[("REARA", "red and blue lead"), ("WHITE", "four clips")],
    build=["Four clips on the pins, four thin wires into the block."],
)
P.part(
    "rest_post",
    "Arm rest post",
    "tonearm",
    dict(dia=arm(12.1), h=arm(23.2, "half toward the head, up to z 73.8", 0.4)),
    dims=dict(
        slot_x0=arm(173.9),
        slot_x1=arm(176.9),
        slot_floor_z=arm(63.6, tol=0.5),
        low_half_top_z=arm(68.8, "half toward the housing", 0.4),
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [6.05, 0], [6.05, 22.9], [5.75, 23.2], [0, 23.2]]),
            cut(box=[3.0, 20, 14], at=[0.7, 0, 13.0]),
            cut(box=[8, 20, 10], at=[-4.8, 0, 18.2]),
        ],
        "REARA+WHITE",
        0.4,
    ),
    look=dict(type="arm_rest"),
    material="metal or plastic",
    colour="#262627",
    finish="satin black",
    refs=aref + [("REARG", "from the rear")],
    build=["Round post, a slot across it, the half toward the housing cut lower."],
)
P.part(
    "rest_hook",
    "Arm rest hook",
    "tonearm",
    dict(w=arm(2.5), d=est(12.0, "seen only at a slant", 2.5), h=arm(16.4, "z 63.6 to 80.0")),
    profile=sol(
        [
            dict(
                side=[
                    [-5.0, 0],
                    [-1.6, 0],
                    [-1.6, 6.2],
                    [-1.0, 7.0],
                    [4.3, 7.0],
                    [4.3, 8.0],
                    [-1.9, 8.0],
                    [-3.2, 9.0],
                    [-3.4, 12.0],
                    [-1.8, 14.2],
                    [0.8, 15.0],
                    [4.5, 14.6],
                    [5.2, 14.0],
                    [6.0, 15.2],
                    [4.9, 16.2],
                    [1.0, 16.4],
                    [-3.0, 15.4],
                    [-5.0, 12.6],
                ],
                w=2.5,
            )
        ],
        "REARA+WHITE+MAN2",
        1.5,
        base="63.6 above the desk",
    ),
    look=dict(type="arm_clamp"),
    material="metal or plastic",
    colour="#2c2c2d",
    finish="satin black",
    motion=dict(kind="rotate", axis="x", range_deg=est(90, "folds to free the arm", 30)),
    refs=[("REARA", "its edge, z 80"), ("WHITE", "hook over the tube"), ("MAN2", "drawn large")],
    build=["Narrow hook in the slot of the post that reaches over the tube from the rear."],
    unknown=["exact curve"],
)

# ---- top controls -----------------------------------------------------------------------------------------------------------------------
tc = lambda v, how=None, tol=0.3: photo(v, "WCLOSE+TOP+WHITE", how, tol)
P.part(
    "start_button",
    "Start/stop button",
    "button",
    dict(dia=tc(26.9), h=tc(2.6, "top at z 53.2")),
    dims=dict(opening_dia=tc(27.3), cap_dia=tc(25.0), top_dia=tc(23.3)),
    profile=dict(
        kind="revolve",
        base="top face; it goes 3 below it",
        rz=[[0, -3], [13.45, -3], [13.45, 0.3], [13.0, 0.7], [12.5, 0.8], [12.3, 1.6], [11.65, 2.3], [11.0, 2.6], [0, 2.6]],
        c="photo",
        src="WCLOSE+TOP",
        tol=0.4,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#2b2b2c",
    finish="satin black, no print",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "usual push button", 0.6)),
    refs=[("WCLOSE", "close-up"), ("TOP", "from above"), ("NAVY", "edge")],
    build=["Revolve the profile."],
    unknown=["whether it lights up"],
)
P.part(
    "pitch_knob",
    "Pitch knob",
    "knob",
    dict(dia=tc(14.8), h=tc(7.3, "top at z 57.9", 0.5)),
    dims=dict(
        opening_dia=tc(18.4),
        top_dia=tc(13.6, tol=0.4),
        pointer_w=tc(1.0, tol=0.2),
        pointer_len=tc(2.6, tol=0.4),
        foot_dia=tc(17.0, "wider dark foot in the hole", 0.8),
    ),
    profile=sol(
        [
            dict(rz=[[0, -3], [8.5, -3], [8.5, -0.4], [7.5, 0], [7.4, 0.3], [7.2, 6.4], [6.8, 7.3], [0, 7.3]]),
            dict(box=[1.0, 2.6, 0.1], at=[0, -5.4, 7.25], colour="#f4f4f4"),
        ],
        "WCLOSE+TOP+REARA",
        0.4,
        base="top face; the foot goes 3 below it",
    ),
    look=dict(type="knob", style="pointer", cap_color="#2a2a2b", body_color="#1c1c1d"),
    material="plastic",
    colour="#262627",
    finish="satin black, short white pointer at the edge",
    motion=dict(kind="rotate", axis="z", range_deg=tc(315, "first to last dot of the scale", 10)),
    refs=[("WCLOSE", "close-up"), ("TOP", "from above"), ("REARA", "height over the case")],
    build=["Revolve the profile, add the pointer."],
    unknown=["centre click"],
)
P.part(
    "key",
    "Small round key",
    "button",
    dict(dia=tc(6.5), h=tc(2.0, "top at z 52.6", 0.4)),
    dims=dict(opening_dia=tc(6.8), top_dia=tc(5.4, tol=0.3)),
    profile=dict(
        kind="revolve",
        base="top face; it goes 2 below it",
        rz=[[0, -2], [3.25, -2], [3.25, 0.6], [2.7, 1.9], [2.5, 2.0], [0, 2.0]],
        c="photo",
        src="WCLOSE+FADERS",
        tol=0.4,
    ),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#262627",
    finish="satin black, no print",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=[("WCLOSE", "four keys"), ("FADERS", "side of two keys"), ("NAVY", "close-up")],
    build=["Short cone with a flat top."],
)
P.part(
    "mode_led",
    "Lamp of a function",
    "led",
    dict(dia=tc(1.5, tol=0.3), h=est(0.8, "sunk", 0.4)),
    dims=dict(opening_dia=tc(1.5, tol=0.3)),
    profile=sol([dict(cyl=[1.5, 0.8])], "WCLOSE", 0.3),
    look=dict(type="led"),
    light=dict(colour="#ffffff", where="dot under the key; colour when lit is not shown"),
    material="clear plastic",
    colour="#d5d5d2",
    finish="pale, switched off",
    refs=[("WCLOSE", "two rows of three"), ("TOP", "the same")],
    build=["Small light guide just under the face."],
    unknown=["colour when lit"],
)

# ---- rear panel --------------------------------------------------------------------------------------------------------------------------
pr = lambda v, how="shift between the panel face and its front, seen from two directions", tol=0.5: photo(
    v, "REARG+REARA", how, tol
)
rref = [("REARA", "straight on"), ("REARG", "from above at an angle"), ("MAN1", "drawn and named")]
P.part(
    "rear_panel",
    "Socket panel",
    "panel",
    dict(w=rA(157.2), hgt=rA(38.0, "z 2.5 to 40.5", 0.6), protrude=est(2.0, "usual plate", 0.8)),
    dims=dict(corner_r=rA(7.0, tol=0.6)),
    profile=sol(
        [
            dict(
                xy=R3(
                    [[-78.6, 19.0], [-78.6, -12]]
                    + arc(-71.6, -12, 7, 180, 270, 6)[1:]
                    + arc(71.6, -12, 7, 270, 360, 6)
                    + [[78.6, 19.0]]
                ),
                h=2.0,
            )
        ],
        "REARA",
        0.4,
        base="2.0 behind the printed face",
    ),
    look=dict(type="panel"),
    material="plate, black (est: circuit board or plastic)",
    colour="#121213",
    finish="satin black, white print",
    refs=rref,
    build=["Flat plate at the back of the bay; round its two upper corners."],
    unknown=["thickness"],
)
P.part(
    "vol_knob",
    "Volume knob",
    "knob",
    dict(dia=rA(7.0), protrude=pr(7.2)),
    dims=dict(groove_w=rA(1.1, "pointer slit across the end", 0.2)),
    profile=sol(
        [dict(rz=[[0, 0], [3.5, 0], [3.5, 6.9], [3.2, 7.2], [0, 7.2]]), cut(box=[1.1, 5.4, 2], at=[0, -0.8, 6.4])]
        + [
            cut(box=[0.35, 0.5, 9], at=[r2(3.5 * math.cos(math.radians(a))), r2(3.5 * math.sin(math.radians(a))), 1.0])
            for a in range(0, 360, 20)
        ],
        "REARG+REARA",
        0.5,
    ),
    look=dict(type="knob", style="slotted"),
    material="plastic",
    colour="#2a2a2b",
    finish="black, finely ribbed, with a slit as pointer",
    motion=dict(kind="rotate", axis="y", range_deg=rA(220, "first to last dot", 10)),
    refs=rref,
    build=["Ribbed round shaft with a slit across its end."],
)
for c, h, n in (("white", "#f2f2ef", "white"), ("red", "#e02a22", "red")):
    P.part(
        f"rca_{c}",
        f"RCA socket, {n}",
        "socket",
        dict(dia=rA(10.4, "black ring at the panel", 0.4), protrude=pr(5.9)),
        dims=dict(shell_dia=rA(8.5), insert_dia=rA(6.8), hole_dia=rA(3.3)),
        profile=sol(
            [
                dict(rz=[[0, 0], [5.2, 0], [5.2, 0.7], [4.8, 0.9], [0, 0.9]], colour="#101011"),
                dict(rz=[[3.4, 0.9], [4.25, 0.9], [4.25, 5.5], [3.9, 5.9], [3.4, 5.9], [3.4, 0.9]], colour="#cfcfcb", metal=True),
                dict(rz=[[1.65, 0.9], [3.4, 0.9], [3.4, 5.4], [1.65, 5.4], [1.65, 0.9]], colour=h),
                dict(cyl=[3.3, 0.1], at=[0, 0, 0.9], colour="#050505"),
            ],
            "REARA+REARG",
            0.4,
        ),
        look=dict(type="socket", style=f"rca_{c}"),
        material="metal shell, plastic insert",
        colour=h,
        finish="bright nickel, coloured insert",
        standard="rca-panel",
        refs=rref,
        build=["Shared RCA socket with these sizes."],
    )
P.part(
    "panel_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=rA(4.7), protrude=est(1.6, "round head", 0.5)),
    dims=dict(cross_w=rA(2.6, tol=0.4)),
    profile=sol([dict(rz=[[0, 0], [2.35, 0], [2.35, 0.7], [1.6, 1.5], [0, 1.6]])] + cross(2.6, 0.7, 0.8), "REARA", 0.4),
    look=dict(type="screw"),
    material="steel",
    colour="#c9c6bd",
    finish="bright, cross recess",
    refs=rref[:2],
    build=["Round head with a cross recess."],
)
P.part(
    "dvs_button",
    "VINYL/DVS button",
    "button",
    dict(dia=rA(8.4), protrude=pr(5.8, "released (VINYL)")),
    dims=dict(opening_dia=rA(8.8, tol=0.4), pushed_protrude=est(3.0, "latching switch", 1)),
    profile=dict(kind="revolve", rz=[[0, 0], [4.2, 0], [4.2, 5.5], [3.9, 5.8], [0, 5.8]], c="photo", src="REARG+REARA", tol=0.5),
    look=dict(type="button", style="round"),
    material="plastic",
    colour="#1e1e1f",
    finish="black",
    motion=dict(kind="press", axis="y", travel_mm=est(2.8, "latching switch: out = VINYL, in = DVS", 1)),
    refs=rref,
    build=["Plain round button."],
)
P.part(
    "jack_35",
    "Socket 3.5 mm",
    "socket",
    dict(dia=rA(6.1), protrude=pr(2.25)),
    dims=dict(hole_dia=rA(3.6)),
    profile=sol(
        [dict(rz=[[1.8, 0], [3.05, 0], [3.05, 1.9], [2.7, 2.25], [1.8, 2.25], [1.8, 0]]), dict(cyl=[3.7, 0.1], colour="#060606")],
        "REARA+REARG",
        0.3,
    ),
    look=dict(type="socket", style="jack_3_5 metal"),
    material="metal",
    colour="#b9b9b7",
    finish="bright nickel ring",
    standard="jack-3.5-panel",
    refs=rref,
    build=["Shared 3.5 mm socket with this plain ring."],
)
P.part(
    "power_switch",
    "ON/OFF toggle switch",
    "switch",
    dict(dia=rA(6.0, "threaded collar", 0.4), protrude=pr(7.6, "tip of the lever", 0.7)),
    dims=dict(
        collar_h=pr(1.1), lever_dia=rA(1.9, tol=0.3), tip_dia=rA(2.4, tol=0.3), lean_deg=est(20, "shown at OFF, lever down", 6)
    ),
    profile=sol(
        [
            dict(rz=[[0, 0], [3.0, 0], [3.0, 0.9], [2.7, 1.1], [0, 1.1]]),
            dict(rz=[[0, 0], [0.95, 0], [1.2, 5.8], [1.0, 6.6], [0, 6.9]], axis=[0, 0.342, 0.94], at=[0, 0, 0.9]),
        ],
        "REARA+REARG",
        0.5,
    ),
    look=dict(type="switch", style="toggle"),
    material="metal",
    colour="#c2c2c0",
    finish="bright nickel",
    motion=dict(kind="tilt", axis="x", positions=["ON (up)", "OFF (down)"]),
    refs=rref,
    build=["Threaded collar with a short bat lever, leaning down for OFF."],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(w=rA(9.0), hgt=rA(3.3), recess=est(0.5, "shell a little behind the panel", 0.4)),
    dims=dict(corner_r=rA(1.6), tongue_w=est(6.7, "standard", 0.2), tongue_h=est(0.7, "standard", 0.1)),
    profile=sol(
        [
            dict(xy=rr(9.0, 3.3, 1.64), holes=[rr(8.4, 2.7, 1.34)], h=0.6, at=[0, 0, -0.55], colour="#8f8f90"),
            dict(xy=rr(9.0, 3.3, 1.64), h=0.1, at=[0, 0, -0.6], colour="#050505"),
            dict(box=[6.7, 0.7, 0.5], at=[0, 0, -0.55], colour="#2a2a2b"),
        ],
        "REARA",
        0.3,
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell",
    colour="#8f8f90",
    finish="dark, plated",
    standard="usb-c-receptacle",
    refs=rref,
    build=["Shared USB-C socket behind a slot in the panel."],
)
P.part(
    "charge_led",
    "Charge lamp ring",
    "led",
    dict(dia=rA(4.4), protrude=est(0.1, "light through the panel", 0.1)),
    dims=dict(ring_w=rA(0.9, tol=0.2), gap_deg=rA(100, "open at the lower left as seen", 15)),
    profile=sol(
        [dict(rz=[[1.3, 0], [2.2, 0], [2.2, 0.1], [1.3, 0.1], [1.3, 0]]), cut(box=[2.6, 2.6, 1], at=[-1.3, 1.3, -0.4])],
        "REARA",
        0.3,
    ),
    look=dict(type="led"),
    light=dict(colour="#ffffff", where="ring under the battery sign; colours when charging are not shown"),
    material="print or light guide",
    colour="#ececec",
    finish="white",
    refs=rref,
    build=["Open ring, level with the panel."],
    unknown=["whether the ring is print round a lamp or the lamp itself"],
)

# ---- lid --------------------------------------------------------------------------------------------------------------------------------
cl = lambda v, how="closed unit, camera solved on case and lid", tol=0.8: photo(v, "WCOVER+REARB", how, tol)
P.part(
    "lid",
    "Lid",
    "other",
    dict(w=cl(300.0, tol=0.6), d=cl(300.0, tol=0.6), h=cl(49.1, "from the fader decks (z 41.8) to its top at 90.9", 0.6)),
    dims=dict(
        corner_r=cl(50.0, tol=0.6),
        height_over_top_face=rA(40.3, "rear picture", 0.4),
        rim_w=cl(6.0, "flat rim round the top", 0.8),
        dish_floor_inset=cl(11.0, "where the flat floor begins", 2),
        dish_depth=est(1.2, "only a soft shade is visible", 0.7),
        wall=est(2.5, "usual wall", 0.8),
        tongue_w=rA(14.5, "two tongues at the rear", 0.5),
        tongue_low_z=rA(47.8),
        front_gap_top_z=cl(50.5),
        latch_slot_top_z=cl(60.0),
    ),
    profile=sol(
        [
            dict(xy=rr(300, 300, 50, n=30), h=40.3, at=[0, 0, 8.8]),
            cut(xy=rr(295, 295, 47.5, n=24), h=39.4, at=[0, 0, 7.0]),
            cut(inset=[[11.0, 47.9], [8.0, 48.2], [6.0, 49.1], [6.0, 52]], w=300, d=300, r=50),
            cut(box=[45.6, 6, 9.7], at=[-0.2, 150, 8.5]),
            dict(box=[14.3, 2.5, 7], at=[-63.5, -148.7, 6.0]),
            dict(box=[14.3, 2.5, 7], at=[63.5, -148.7, 6.0]),
        ]
        + [
            dict(
                xy=rr(300, 300, 50, n=30),
                holes=[rr(295, 295, 47.5, n=24)],
                h=8.9,
                within=dict(
                    pts=R3([[0, -1], [0, 0], [-8.22, 8.9], [-8.22, 10], [200, 10], [200, -1]]), d=460, turn=t, at=[a, 95.2, 0]
                ),
            )
            for t, a in ((45, 95.2), (135, -95.2))
        ],
        "WCOVER+REARB+LIDSQ",
        0.8,
        base="41.8 above the desk when closed",
    ),
    look=dict(type="lid"),
    material="tinted translucent plastic",
    colour="#2a2a2b",
    finish="smoked black, matt; the arm and the light shine through from the rear",
    detail=[
        "Same outline as the case.",
        "Its lower edge follows the case: level on the three upper sides, 8.8 mm deeper over the two fader decks with the same slanted ends.",
        "Raised rim round the top, then a soft slope to a flat floor.",
        "Two tongues at the rear go into the notches of the case; upright ribs stand beside them inside.",
        "The unit may stand on its own lid.",
    ],
    printed=["model letters and maker words on the top (leave blank)"],
    refs=[
        ("REARB", "closed, straight from the rear"),
        ("WCOVER", "closed, front"),
        ("LIDSQ", "top close up"),
        ("WLID", "unit on the lid"),
    ],
    build=[
        "Open box 300 x 300 with 50 mm corners, 2.5 mm wall.",
        "Shape the lower edge like the top of the case.",
        "Dish the top inside a 6 mm rim.",
        "Add the two tongues and the latch slot.",
    ],
    unknown=["depth of the dish", "inner ribs", "wall thickness"],
)
P.part(
    "lid_latch",
    "Sliding latch of the lid",
    "other",
    dict(w=cl(25.0, tol=0.5), d=est(4.0, "stands out by about 2 mm", 1), h=cl(16.0, "z 42.7 to 58.7", 0.5)),
    dims=dict(travel=cl(21.0, "from x 126.8 closed to 147.5 open", 0.8), corner_r=cl(1.4, tol=0.4)),
    profile=sol([dict(pts=rr(25.0, 16.0, 1.4, 0, 8.0), d=4.0, round=0.4)], "WCOVER+WLID", 0.6),
    look=dict(type="other"),
    material="rubber-like plastic",
    colour="#23252c",
    finish="matt black with a raised maker relief (leave plain)",
    motion=dict(kind="slide", axis="x", travel_mm=cl(21.0)),
    refs=[("WCOVER", "closed, close up"), ("WLID", "open"), ("LIDSQ", "at an angle")],
    build=["Flat block with rounded edges in the slot of the lid; it slides right to open."],
    unknown=["hook behind it"],
)

# ---- placement: case -----------------------------------------------------------------------------------------------------------------------
P.place("case", "case", 150.0, 150.0, est(Z0, "height of the feet", 0.8))
P.place(
    "bottom_plate", "case.bottom", 150.0, 150.0, est(0.3, "dark strip under the case in both rear pictures", 0.3), parent="case"
)
for n, x, y in (
    ("rear_left", 38.4, 38.4),
    ("rear_right", 261.6, 38.4),
    ("front_left", 38.4, 262.0),
    ("front_right", 261.6, 262.0),
):
    P.place("foot", f"case.foot_{n}", ds(x), ds(y), 0, parent="case.bottom")
for n, x, y in (
    ("rear_left", 21.5, 21.5),
    ("rear_right", 278.5, 21.5),
    ("front_left", 21.5, 279.5),
    ("front_right", 278.5, 279.5),
):
    P.place(
        "case_screw",
        f"case.screw_{n}",
        ds(x, tol=4),
        ds(y, tol=4),
        est(2.4, "head level with the plate", 0.7),
        axis=(0, 0, -1),
        parent="case.bottom",
    )
P.place(
    "speaker_grille",
    "case.speaker",
    est(297.0, "level with the wall", 0.5),
    ph(149.0, "FADERS", tol=0.4),
    ph(24.5, "FADERS", tol=0.4),
    face="right",
    parent="case",
)

# ---- placement: faders ---------------------------------------------------------------------------------------------------------------------
SL = {"left": dict(p0=[17.7, 245.1], p1=[54.9, 282.1]), "right": dict(p0=[282.5, 245.3], p1=[245.3, 282.2])}
for n, x, y, r, t in (("left", 36.3, 263.6, 45, "Left fader"), ("right", 263.9, 263.75, -45, "Right fader")):
    P.put(
        "fader_cap",
        f"fader.{n}",
        (ph(x, "WLID+FADERS+WCLOSE", "middle of the slot", 0.3), ph(y, "WLID+FADERS+WCLOSE", "middle of the slot", 0.3)),
        "faders",
        t,
        z_base=ZD,
        rot_deg=r,
        slot=dict(
            x0=min(SL[n]["p0"][0], SL[n]["p1"][0]),
            x1=max(SL[n]["p0"][0], SL[n]["p1"][0]),
            y=y,
            w=3.2,
            length_mm=52.5,
            angle_deg=r,
            line=[SL[n]["p0"], SL[n]["p1"]],
            note="runs at 45 degrees between the two points of line",
        ),
        manual_ref="left or right fader",
    )
for n, x, y in SCR:
    P.place(
        "fader_screw",
        f"fader.screw_{n}",
        ph(x, "FADERS+WLID", tol=0.2),
        ph(y, "FADERS+WLID", tol=0.2),
        ph(38.6, "FADERS", "head just under the deck", 0.5),
        face="top",
        parent="case",
    )
for n, x, y in LEDS:
    P.place(
        "fader_led",
        f"fader.led_{n}",
        ph(x, "FADERS+WLID", tol=0.4),
        ph(y, "FADERS+WLID", tol=0.4),
        est(40.9, "just under the deck", 0.4),
        parent="case",
    )

# ---- placement: platter ----------------------------------------------------------------------------------------------------------------------
P.put("platter", "deck.platter", (PX, PY), "deck", "Platter", z_base=Zp, h=9.3)
P.place(
    "platter_clip", "deck.platter_clip", PX, PY, ph(55.2, "WCLOSE", "bright clip over the hub floor", 0.6), parent="deck.platter"
)
P.put("spindle", "deck.spindle", (PX, PY), "deck", "Centre spindle", z_base=53.1)
P.place(
    "slip_mat",
    "deck.slip_mat",
    PX,
    PY,
    ph(56.8, tol=0.4),
    parent="deck.platter",
    shown=False,
    note="supplied; off in most maker pictures",
)

# ---- placement: tonearm in its rest ------------------------------------------------------------------------------------------------------------
P.place("arm_washer", "tonearm.washer", AX, AY, H, parent="case")
P.place("arm_foot", "tonearm.foot", AX, AY, arm(51.1), parent="tonearm.washer")
P.place("arm_housing", "tonearm.housing", AX, AY, arm(52.7), parent="tonearm.foot")
P.place("arm_cap", "tonearm.cap", AX, AY, arm(81.3), parent="tonearm.housing")
for n, y, r in (("rear", 21.2, 20), ("front", 40.3, 20)):
    P.place(
        "arm_screw",
        f"tonearm.cap_screw_{n}",
        ph(63.45, "WHITE+TOP"),
        ph(y, "WHITE+TOP"),
        arm(82.0, tol=0.4),
        rot=r,
        face="top",
        parent="tonearm.cap",
    )
P.place(
    "bearing_screw",
    "tonearm.bearing_rear",
    arm(63.8),
    arm(18.3, "level with the housing", 0.5),
    arm(AZ),
    axis=(0, -1, 0),
    parent="tonearm.housing",
)
P.place(
    "bearing_screw",
    "tonearm.bearing_front",
    arm(63.6, tol=0.6),
    arm(43.3, "level with the housing", 0.6),
    arm(AZ, tol=0.6),
    axis=(0, 1, 0),
    parent="tonearm.housing",
)
P.place("arm_axle", "tonearm.axle", arm(52.7), AY, arm(74.1), axis=(-1, 0, 0), parent="tonearm.housing")
P.place("counterweight", "tonearm.weight", arm(43.2), AY, arm(74.1), axis=(-1, 0, 0), parent="tonearm.axle")
P.place(
    "weight_screw", "tonearm.weight_screw", ph(34.0, "TOP+WHITE", tol=0.6), AY, arm(86.2), face="top", parent="tonearm.weight"
)
P.place("arm_collar", "tonearm.collar", arm(74.6), AY, arm(AZ), axis=(1, 0, 0), parent="tonearm.housing")
P.place("ring_peg", "tonearm.ring_peg", arm(74.6), AY, arm(63.0), axis=(1, 0, 0), parent="tonearm.housing")
for n, x in (("inner", 76.8), ("outer", 78.3)):
    P.place("rubber_ring", f"tonearm.ring_{n}", arm(x), AY, arm(56.6, tol=0.6), parent="tonearm.collar")
P.place("arm_tube", "tonearm.tube", arm(89.4), AY, arm(74.25), axis=(1, 0, 0.006), parent="tonearm.collar")
P.place("head_block", "tonearm.head.block", hd(223.35), hd(30.9, tol=0.5), hd(69.2), parent="tonearm.tube")
P.place("head_plate", "tonearm.head.shell", hd(244.0), AY, hd(78.4), parent="tonearm.head.block")
for n, x, y in (("rear", 223.05, 24.1), ("front", 223.3, 37.4)):
    P.place("plate_screw", f"tonearm.head.screw_{n}", hd(x), hd(y), hd(79.5), rot=10, face="top", parent="tonearm.head.shell")
P.place(
    "cartridge",
    "tonearm.cartridge",
    arm(247.5),
    hd(29.9, "middle between its two screws"),
    arm(64.4),
    parent="tonearm.head.shell",
)
P.place("stylus", "tonearm.stylus", arm(258.2), hd(29.9), arm(59.0), parent="tonearm.cartridge")
P.place("head_leads", "tonearm.leads", arm(233.5), hd(29.9), arm(63.2), parent="tonearm.cartridge")
for n, x, y in (("rear", 252.1, 23.6), ("front", 251.6, 36.2)):
    P.place(
        "cart_screw",
        f"tonearm.cartridge_screw_{n}",
        hd(x),
        hd(y),
        arm(71.6, tol=0.5),
        rot=15,
        face="top",
        parent="tonearm.cartridge",
    )
P.place("rest_post", "tonearm.rest.post", arm(174.7), photo(29.6, "TOP+WHITE", None, 0.6), H, parent="case")
P.place(
    "rest_hook",
    "tonearm.rest.hook",
    arm(175.4),
    photo(30.2, "TOP+WHITE", None, 1),
    arm(63.6, tol=0.5),
    parent="tonearm.rest.post",
)
G = lambda i, name, type, at, pieces, **k: P.control_of(pieces, i, at, "tonearm", name, type, src="REARA", c="photo", **k)
tip = (262.0, 29.9)
G(
    "tonearm.arm",
    "Tone arm (straight, rubber-ring tracking force)",
    "tonearm",
    (AX, AY),
    [
        "tonearm.washer",
        "tonearm.foot",
        "tonearm.housing",
        "tonearm.cap",
        "tonearm.axle",
        "tonearm.collar",
        "tonearm.tube",
        "tonearm.ring_peg",
        "tonearm.ring_inner",
        "tonearm.ring_outer",
    ],
    dia=26.0,
    h=32.2,
    tonearm=dict(
        kind="straight tube, fixed headshell plate with slots at 25 degrees; cartridge mounted straight",
        pivot=dict(x=63.4, y=30.8),
        effective_length_mm=est(198.6, "the needle is hidden by the guard; taken 6.7 mm in front of the metal shell", 4),
        offset_angle_deg=0.0,
        pivot_to_spindle_mm=dict(measured=round(math.hypot(150.3 - 63.4, 190.25 - 30.8), 2)),
        rest_stylus=dict(x=tip[0], y=tip[1]),
        arm_axis_h_mm=23.6,
        top_h_mm=32.2,
        tube_dia_mm=6.75,
        counterweight={"centre_behind_pivot_mm": 29.5, "dia_mm": 24.9, "length_mm": 18.7},
        tube_path_rest_xy=dict(points=[[89.4, 30.8], [219.2, 30.8]]),
        headshell=dict(
            root_xy=[219.0, 30.8], plate_len_mm=49.5, plate_w_mm=15.4, plate_t_mm=1.7, finger_lift_len_mm=14.0, color="#4b4b4c"
        ),
        arm_rest=dict(x=174.7, y=29.6, h_mm=29.4),
        arm_lift=None,
    ),
)
G(
    "tonearm.counterweight",
    "Counterweight",
    "counterweight",
    (arm(33.9), AY),
    ["tonearm.weight", "tonearm.weight_screw"],
    w=18.6,
    d=24.9,
    h=36.0,
    part_of="tonearm.arm",
)
G(
    "tonearm.head",
    "Headshell with cartridge",
    "headshell",
    (hd(244.0), AY),
    ["tonearm.head.block", "tonearm.head.shell", "tonearm.cartridge", "tonearm.stylus", "tonearm.leads"],
    w=57.0,
    d=29.9,
    h=35.4,
    part_of="tonearm.arm",
)
G(
    "tonearm.arm_rest",
    "Arm rest with hook",
    "arm_rest",
    (arm(174.7), photo(29.6, "TOP+WHITE", None, 0.6)),
    ["tonearm.rest.post", "tonearm.rest.hook"],
    w=12.1,
    d=12.1,
    h=29.4,
    manual_ref="28",
)

# ---- placement: top controls -------------------------------------------------------------------------------------------------------------------
P.put("start_button", "control.start", (tc(275.2, tol=0.2), tc(47.2, tol=0.2)), "control", "Start / stop")
P.put("pitch_knob", "control.pitch", (tc(275.1, tol=0.2), tc(84.7, tol=0.2)), "control", "Pitch", label="PITCH")
for i, n, x, y, l in (
    ("speed", "Speed: 33, 45, Ultra", 275.1, 114.8, "SPEED"),
    ("eq", "E.Q.: Scratch, Flat, Hi-Fi", 275.1, 145.05, "E.Q."),
    ("fader", "Fader: choose the cutting fader", 130.1, 290.8, "FADER"),
    ("reverse", "Reverse the cutting fader", 170.4, 290.8, "REV."),
):
    P.put("key", f"control.{i}", (tc(x, tol=0.2), tc(y, tol=0.2)), "control", n, label=l)
for g, y, W3 in (("speed", 125.8, ("33", "45", "ultra")), ("eq", 156.0, ("scratch", "flat", "hifi"))):
    for x, n in zip((272.1, 275.4, 278.6), W3):
        P.place("mode_led", f"control.{g}.led_{n}", tc(x), tc(y), est(49.7, "just under the face", 0.4), parent="case")

# ---- placement: rear -----------------------------------------------------------------------------------------------------------------------------
YP = 8.7
P.place("rear_panel", "rear.panel", rA(150.25), pr(YP + 2.0), rA(21.5), face="rear", parent="case")
P.place("panel_screw", "rear.screw", rA(199.0), pr(YP), rA(23.0), face="rear", rot=20, parent="rear.panel")
R_ = lambda part, i, x, h, n, **k: P.put(part, f"rear.{i}", (rA(x), rA(h)), "rear", n, face="rear", face_y=YP, **k)
for i, x, h, n, l in (
    ("speaker_volume", 219.6, 15.5, "Speaker volume", "SPK.VOL"),
    ("line_volume", 175.8, 15.7, "Line volume", "LINE.VOL"),
    ("headphone_volume", 149.0, 15.7, "Headphone volume", "VOL"),
):
    R_("vol_knob", i, x, h, n, label=l, scale=dict(dots=11, r_mm=5.5))
R_("rca_white", "phono_l", 206.4, 30.0, "PHONO out, left", label="PHONO")
R_("rca_red", "phono_r", 206.4, 15.5, "PHONO out, right", label="PHONO")
R_("rca_white", "line_l", 192.1, 30.0, "LINE out, left", label="LINE")
R_("rca_red", "line_r", 192.1, 15.5, "LINE out, right", label="LINE")
R_("dvs_button", "dvs", 163.0, 14.7, "VINYL / DVS", label="VINYL")
R_("jack_35", "headphones", 134.3, 12.0, "Headphones 3.5 mm")
R_("jack_35", "aux", 121.3, 12.0, "AUX in 3.5 mm", label="AUX")
R_("power_switch", "power", 108.3, 15.5, "Power ON / OFF", label="ON")
R_("usb_c", "usb_dvs", 97.0, 10.7, "USB-C, DVS", label="DVS")
R_("charge_led", "charge_led", 89.2, 10.0, "Charge lamp")
R_("usb_c", "usb_power", 81.5, 10.7, "USB-C, power", label="POWER")

# ---- placement: lid ------------------------------------------------------------------------------------------------------------------------------
P.place(
    "lid", "lid", cl(150.0), cl(150.0), cl(41.8, tol=0.6), shown=False, note="closed for transport; left off in the normal view"
)
P.place(
    "lid_latch",
    "lid.latch",
    cl(139.3, "closed; 160 when open", 0.6),
    cl(300.0, tol=1),
    cl(42.7, tol=0.5),
    parent="lid",
    shown=False,
)

# ---- printing ----------------------------------------------------------------------------------------------------------------------------------------
LV = 0.02
say = lambda t, x0, y0, x1, y1, src="WCLOSE", **k: P.text(t, [x0, y0, x1, y1], src, color=WHITE, level=LV, **k)
say("PITCH", 269.2, 100.6, 280.9, 104.1)
say("SPEED", 269.6, 119.6, 280.4, 122.6)
say("E.Q.", 271.5, 150.3, 279.0, 153.1)
say("FADER", 135.1, 288.9, 147.7, 292.2, "FADERS+WCLOSE")
say("REV.", 155.6, 288.9, 164.0, 292.2, "FADERS+WCLOSE")
for t, x, y0, y1 in (
    ("33", 272.2, 129.2, 133.4),
    ("45", 275.4, 129.2, 133.4),
    ("ULT", 278.5, 129.0, 135.4),
    ("SCRATCH", 272.2, 159.4, 176.7),
    ("FLAT", 275.4, 159.4, 168.4),
    ("HI-FI", 278.5, 159.4, 168.5),
):
    P.print(
        "printed_text",
        [r2(x - 1.15), y0, r2(x + 1.15), y1],
        "WCLOSE",
        text=t,
        size_mm=2.3,
        text_size=3.2,
        rot_deg=-90,
        italic=True,
        color=WHITE,
        level=LV,
        note="slanted letters, turned by 90 degrees to the left: they read from the player's side upward",
    )
dots = lambda c, r, A, dz=1: [
    [r2(c[0] + r * math.sin(math.radians(a))), r2(c[1] - dz * r * math.cos(math.radians(a)))] for a in A
]
P.print(
    "printed_dots",
    [264.2, 72.7, 288.0, 96.7],
    "WCLOSE+TOP",
    points=dots((275.1, 84.7), 11.9, [22.5 * k for k in range(0, 8)]),
    dot_mm=1.2,
    level=LV,
    color=WHITE,
    note="right half of the pitch scale: solid dots",
)
P.print(
    "printed_dots",
    [263.2, 72.7, 275.1, 96.7],
    "WCLOSE+TOP",
    points=dots((275.1, 84.7), 11.9, [-22.5 * k for k in range(1, 8)]),
    dot_mm=1.2,
    ring=True,
    line_mm=0.3,
    level=LV,
    color=WHITE,
    note="left half of the pitch scale: small open rings instead of dots",
)
P.brand(
    [103.0, 58.5, 200.0, 81.0],
    "TOP+WCLOSE",
    "model letters with the maker's disc sign: O (107.4, 71.5), M (126.1, 71.8), disc 22 mm (151.7, 69.8), N (177.3, 71.3), I (197.2, 71.5); letters 9 mm high",
)
rt = lambda t, x, h, w, s=1.9, **k: P.text(
    t, [r2(x - w / 2), r2(h - s / 2), r2(x + w / 2), r2(h + s / 2)], "REARA", face="rear", color=WHITE, behind_wall_mm=8.7, **k
)
rt("SPK.VOL", 220.0, 23.4, 9.8)
rt("LINE.VOL", 175.8, 23.5, 10.7)
rt("PHONO", 206.3, 7.0, 8.5)
rt("LINE", 192.1, 7.0, 4.9)
rt("VINYL", 160.4, 25.2, 6.7)
rt("DVS", 161.8, 22.0, 4.4)
rt("VOL", 146.4, 23.7, 4.8)
rt("AUX", 121.3, 17.9, 4.7)
rt("ON", 108.4, 21.8, 3.6)
rt("OFF", 108.4, 9.7, 4.5)
rt("DVS", 97.0, 15.8, 4.4)
rt("POWER", 81.7, 15.8, 8.4)
for i, x, h in (("SPK.VOL", 219.7, 15.5), ("LINE.VOL", 175.8, 15.7), ("headphone", 149.0, 15.7)):
    P.print(
        "printed_dots",
        [r2(x - 5.9), r2(h - 2.3), r2(x + 5.9), r2(h + 5.9)],
        "REARA",
        face="rear",
        points=dots((x, h), 5.5, [22 * k - 110 for k in range(11)], -1),
        dot_mm=0.7,
        color=WHITE,
        note=f"eleven dots round the {i} knob",
    )


def phones(x, h):
    o = [[x + 1.75 * math.cos(math.radians(a)), h + 0.2 + 1.75 * math.sin(math.radians(a))] for a in range(0, 181, 15)]
    q = [[x + 1.3 * math.cos(math.radians(a)), h + 0.2 + 1.3 * math.sin(math.radians(a))] for a in range(180, -1, -15)]
    return [
        R3(
            [[x + 1.75, h - 1.5]]
            + o
            + [[x - 1.75, h - 1.5], [x - 0.95, h - 1.5], [x - 0.95, h - 0.1], [x - 1.3, h - 0.1]]
            + q
            + [[x + 1.3, h - 0.1], [x + 0.95, h - 0.1], [x + 0.95, h - 1.5]]
        )
    ]


for x, h in ((151.0, 24.2), (134.4, 18.4)):
    P.print(
        "printed_icon",
        [x - 1.8, h - 1.5, x + 1.8, h + 2.0],
        "REARA",
        face="rear",
        icon="headphones",
        outlines=phones(x, h),
        color=WHITE,
    )
P.print(
    "printed_icon",
    [87.8, 13.3, 90.8, 18.8],
    "REARA",
    face="rear",
    icon="battery with a lightning bolt",
    outlines=[
        R3([[87.9, 13.4], [90.7, 13.4], [90.7, 18.0], [87.9, 18.0], [87.9, 13.4]]),
        R3([[88.7, 18.4], [89.9, 18.4]]),
        R3([[89.8, 17.2], [88.8, 15.7], [89.8, 15.7], [88.8, 14.2]]),
    ],
    line_mm=0.35,
    color=WHITE,
)
P.print(
    "printed_icon",
    [164.6, 24.4, 166.6, 26.4],
    "REARA",
    face="rear",
    icon="button out",
    outlines=[R3([[164.6, 24.4], [166.6, 24.4]]), R3([[165.0, 24.5], [165.0, 26.3], [166.2, 26.3], [166.2, 24.5]])],
    line_mm=0.3,
    color=WHITE,
)
P.print(
    "printed_icon",
    [164.6, 21.3, 166.6, 22.3],
    "REARA",
    face="rear",
    icon="button in",
    outlines=[R3([[164.6, 21.3], [166.6, 21.3]]), R3([[165.0, 21.4], [165.0, 22.2], [166.2, 22.2], [166.2, 21.4]])],
    line_mm=0.3,
    color=WHITE,
)
P.brand([76.5, 25.5, 122.0, 35.5], "REARA", "maker disc sign, model letters and maker words on the socket panel", face="rear")

for f in P.prints["rear"]:
    f["behind_wall_mm"] = 8.7  # the print lies on the sunk panel, not on the rear wall

# ---- pictures, cameras, words --------------------------------------------------------------------------------------------------------------------------
for k, f, n in (
    ("TOP", "T", "straight from above"),
    ("WHITE", "W", None),
    ("WCLOSE", "C", None),
    ("WLID", "L", "the unit stands on its lid here"),
    ("FADERS", "F", None),
    ("REARG", "G", "gold arm"),
    ("REARA", "A", "straight from the rear"),
    ("REARB", "B", "straight from the rear, closed"),
):
    P.camera_file(k, f"work/cam-{f}.json", None, n)
P.gaps = [
    "The print of the rear lies on the sunk socket panel, 8.7 mm behind the rear wall (behind_wall_mm in every rear print); the test build of the kit draws it on the wall itself, and it draws the turned words 33, 45, ULT, SCRATCH, FLAT, HI-FI unturned.",
    "Needs a real unit or better pictures for: underside, left side, inside, foot height and wall thickness.",
    "Bottom: no photo of the underside was found. Feet, screws, three holes and handle slot come from one small manual drawing whose camera was solved on the measured body (+-2.5 mm). Labels and the way to the batteries are unknown.",
    "Left side: no straight picture of the left wall was found; both rear pictures and the front pictures show it only at a slant. It looks plain, as the drawing shows it.",
    "Foot height (1 mm) is an estimate, so every z value may shift together by up to 0.8 mm. Sizes between two z values are not touched.",
    "The scale rests on the published 300 mm (rounded to a centimetre by the maker). Checks: height with lid 89.9 to 90.2 against 90; cartridge screws 12.59 against 12.7. The whole scale can be off by about 1 percent.",
    "Five Reverb listings (one names a black Rev 2 of 2021) could not be opened here; their links are kept in images.json. That the maker pictures show exactly Rev 2 is a conclusion from the changed rear words and the date of that listing, not a statement of the maker.",
    "Not measured, only estimated: depth of the platter well, underside of the platter, belt, dish of the lid, inside of the lid, width of the cartridge, needle, bearings, threads and shafts.",
    "Width of the bottom plate, size of its screws and of the slip mat are estimates: no picture shows them on their own or close enough to measure.",
    "In the straight rear pictures the outer edges of case and lid stand up to 1 to 2 mm (weight of the arm 0.8 mm) beside the measured build; the front and top pictures agree better and were followed.",
    "Camera errors: the marks used in the solve fit to 0.09 to 0.21 mm. In an honest test, with a fifth of the 139 usable marks left out of the whole solve at a time, the left-out marks are predicted to 0.26 mm (middle value) and 0.56 mm (mean); a few on the far tonearm end and the spindle miss by 4 to 11 mm when too few pictures hold them. So trust single places to about 0.3 to 0.6 mm. The closed rear picture uses the camera of the open one, shifted.",
    "Colours of the lamps when lit are not shown in any picture.",
    "Front, top, right and rear are covered by solved maker studio pictures (retouched). Real photos of other owners were found only of early 2019 units, which look different.",
]
P.brief = dict(
    summary="Portable turntable for scratching: a plain 300 mm square with big round corners, both front corners lowered for a fader at 45 degrees, a bare black 178 mm platter, a slim machined tonearm across the rear and a black socket panel sunk into the rear wall. A smoked lid with the same outline closes it to 90 mm.",
    start_from="Numark PT01 Scratch is the nearest measured unit (7-inch belt drive, straight arm, lid); only the idea is shared, every shape here follows its own profile.",
    new_shapes=[
        "Square case with two lowered corner decks and flat 45 degree ramps.",
        "Fader cap with a lens-shaped top and a rectangular foot.",
        "Tonearm housing: cylinder with two flats, a cap with one flat, two rubber rings that give the tracking force.",
        "Headshell plate with a waist, two slots at 25 degrees and a bent finger strip.",
        "Post with a folding hook as arm rest.",
        "Lid whose lower edge follows the stepped case.",
    ],
)
P.play = [
    "Start/stop: the large button at the rear right.",
    "SPEED steps through 33, 45 and Ultra; PITCH changes the speed by 15 percent, in Ultra by 50 percent.",
    "E.Q. steps through Scratch, Flat and Hi-Fi.",
    "FADER chooses which of the two faders cuts, the other one is the volume. REV. turns the direction of the cutting fader round.",
    "Fold the hook of the arm rest back to free the arm. Two rubber rings press the needle down.",
    "The latch at the front of the lid slides to the right to open.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
