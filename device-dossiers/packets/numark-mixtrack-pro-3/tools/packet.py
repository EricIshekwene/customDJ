"""Numark Mixtrack Pro 3 packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
The same case is used for the Mixtrack 3 and the Mixtrack Platinum; their packets are made by sister scripts."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "numark-mixtrack-pro-3"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/MixtrackPro3-UserGuide-v1.1.pdf"
P.source("TOP", MAN, page=4, title="User guide p.4: top view drawing", tag="drw", tol=0.3)
P.source("GF", MAN, page=5, title="User guide p.5: front panel drawing")
P.source("GR", MAN, page=6, title="User guide p.6: rear panel drawing")
P.source("SPEC", MAN, page=29, title="User guide p.29: specifications")
for k, f, t in (
    ("ANGLE", "numark_MixtrackProIII_angle_web_1200x750.jpg", "Maker picture, three-quarter view, 1200 px"),
    ("FRONT", "numark_MixtrackProIII_front_web_1200x750.jpg", "Maker picture, high front view, 1200 px"),
    ("ORTHO", "numark_MixtrackProIII_ortho_web_1200x750.jpg", "Maker picture, straight from above, 1200 px"),
    ("REAR", "numark_MixtrackProIII_rear_web_1200x750.jpg", "Maker picture, rear view, 1200 px"),
    ("HERO", "sera_numark-mixtrack-proIII-hero-shot-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("REVERSE", "sera_numark-mixtrack-proIII-reverse-xl.jpg", "Serato hardware page, rear view, 1800 px"),
    ("FLAT", "sera_numark-mixtrack-proIII-top-down-flat-xl.jpg", "Serato hardware page, straight-on top view, 1800 px"),
    ("TOPANGLE", "sera_numark-mixtrack-proIII-top-down-angle-xl.jpg", "Serato hardware page, steep view, 1800 px"),
    ("R1", "djworx_mixtrack-pro-3-review-1.jpg", "Review photo: PAD MODE key close up, 2048 px"),
    ("R2", "djworx_mixtrack-pro-3-review-2.jpg", "Review photo: headphone jacks at the front left corner, 2048 px"),
    ("R3", "djworx_mixtrack-pro-3-review-3.jpg", "Review photo: gloss strip and level lamps close up, 2048 px"),
    ("N2", "djworx_numark-mixtrack-pro-3-2.jpg", "Review photo: pitch slider and its scale, 2048 px"),
    ("N3", "djworx_numark-mixtrack-pro-3-3.jpg", "Review photo: jog wheel at an angle, 2048 px"),
    ("N4", "djworx_numark-mixtrack-pro-3-4.jpg", "Review photo: MIC GAIN knob and MIC jack, 2048 px"),
    ("N5", "djworx_numark-mixtrack-pro-3-5.jpg", "Review photo: right deck, 2048 px"),
    ("N6", "djworx_numark-mixtrack-pro-3-6.jpg", "Review photo: mixer from the front, 2048 px"),
    ("N7", "djworx_numark-mixtrack-pro-3-7.jpg", "Review photo: rear panel, 2048 px"),
    ("N8", "djworx_numark-mixtrack-pro-3-8.jpg", "Review photo: touch strip and FX keys, 2048 px"),
    ("N9", "djworx_numark-mixtrack-pro-3-9.jpg", "Review photo: pads and PLAY key, 2048 px"),
    ("N11", "djworx_numark-mixtrack-pro-3-11.jpg", "Review photo: left end, 2048 px"),
    ("UNDER3", "marktplaats_65409a23-a102-4ac5-8fc7-d0670042cdb5.jpg", "Used unit: the whole underside"),
    ("REARU", "marktplaats_a0952e90-c3c7-4298-8de3-a40c4a2a4f89.jpg", "Used unit: rear"),
    ("CAPSHOP", "bigcommerce_PT11106163__28116.1651762357.jpg", "Spare part PT11106163, fader cap"),
    (
        "KNOBSHOP",
        "bigcommerce_knob-eq-flter-master-gain-cue-mix-gain-numark-1__08781.1544684611.jpg",
        "Spare part PT11106603, knob",
    ),
    ("JOGSHOP", "bigcommerce_PT111079001__76480.1550652727.jpg", "Spare part PT111079001, jog wheel"),
    ("POTSHOP", "bigcommerce_channel-pitch-slide-pot-2__64566.1544686568.jpg", "Spare part VRS10304525, slide potentiometer"),
):
    P.source(k, f, title=t)
PL = "https://www.numark.com/images/"
P.source(
    "PLREAR",
    url=PL + "product_large/MixtrackPlatinum_rear_3000x1875_web.jpg",
    title="Sister unit in the same case (Mixtrack Platinum): maker picture, rear view, 3000 px",
    kind="photo",
)
P.source(
    "PLSPEC",
    url=PL + "product_downloads/MixtrackPlatinum-UserGuide-v1.1.pdf",
    page=27,
    title="Sister unit in the same case (Mixtrack Platinum): user guide p.27, size to the millimetre",
    kind="manual",
)
P.source(
    "PLFRONT",
    url=PL + "product_downloads/MixtrackPlatinum-UserGuide-v1.1.pdf",
    page=5,
    title="Sister unit in the same case (Mixtrack Platinum): user guide p.5, front and rear elevation",
    kind="manual",
)
HO = "https://p1-d9ebd2ee.imageflux.jp/c!/w=1280,h=1280,a=0,u=1,q=75/101127/IMG_20240817_"
P.source(
    "PLUNDER",
    url=HO + "103054.jpg",
    title="Sister unit in the same case (Mixtrack Platinum), used: the underside straight on, 1280 px",
    kind="photo",
)
P.source(
    "PLUSED",
    url=HO + "103024.jpg",
    title="Sister unit in the same case (Mixtrack Platinum), used: front at desk level, 1280 px",
    kind="photo",
)
T = P.drawing("work/top.json", "TOP")


def S(x, y, w, tol=0.7):
    """the drawn shape centred at x, y that is w wide"""
    L = [f for f in T.F.values() if abs(f["x"] - x) < tol and abs(f["y"] - y) < tol and abs(f["w"] - w) < 0.4]
    if not L:
        raise SystemExit(f"no shape {w} wide at {x},{y}")
    return T[min(L, key=lambda f: abs(f["w"] - w) + 0.3 * math.hypot(f["x"] - x, f["y"] - y))["id"]]


ren = lambda v, how, tol=0.3: photo(v, "PLREAR", how + " (4.95 px a mm, corrected for the depth)", tol)
und = lambda v, how, tol=0.8: photo(v, "PLUNDER", how, tol)
ZB = 1.4  # lowest level of the case above the desk; the feet reach 1.5 mm further down than the end blocks
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(549.0, "PLSPEC", "the sister unit is given to the millimetre; this guide rounds to 55 cm", 0.5), drw(
    231.1, "TOP", "case outline without sockets and MIC GAIN knob", 0.5
)
H, FOOT = ren(31.15, "top face above the desk; the front and rear elevations give 31.1", 0.4), ren(
    1.5, "rubber below the end blocks"
)
P.identity = dict(
    brand="Numark",
    model="Mixtrack Pro 3",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2015, "SPEC", "guide of 2015"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black"],
)
XC, YC = float(W) / 2, float(D) / 2
FEET = [(17.2, 39.2), (17.2, 192.9), (275.0, 24.5), (275.0, 192.9), (531.8, 39.2), (531.8, 192.9)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(6.6, "TOP", "case outline", 0.3),
    published=dict(
        width_mm=pub(550, "SPEC", "55 cm"),
        depth_mm=pub(232, "SPEC", "23.2 cm, without sockets"),
        height_mm=pub(30, "SPEC", "3 cm, case only"),
        weight_kg=pub(1.9, "SPEC"),
    ),
    measured=dict(
        overall_depth_mm=drw(243.4, "TOP", "RCA sockets to the MIC GAIN knob, y -5.6 to 237.8"),
        overall_height_mm=ren(50.0, "desk to the top of the browse knob", 0.6),
        seam_z_mm=ren(10.3, "joint between the upper shell and the bottom", 0.5),
    ),
    feet=dict(
        count=6,
        size_mm=[27.0, 26.6],
        centres_mm=[list(q) for q in FEET],
        note="six flat square rubber pads, read off a straight photo of the underside of the sister unit; the used Mixtrack Pro 3 shows the same six",
    ),
    engine=dict(
        body_color="#17181a",
        face_color="#17181a",
        top_color="#1a1b1d",
        legend_color="#e9e9ea",
        legend_dim_color="#c9c9cb",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
    modules=[
        dict(id="deck_left", x=[3.5, 208.2], finish="satin black, fine leather-like texture"),
        dict(id="mixer", x=[208.7, 340.3], finish="the same, with a gloss black strip in the middle"),
        dict(id="deck_right", x=[340.8, 545.5], finish="satin black, fine texture"),
    ],
    seams=[dict(x=208.45, y0=2.4, y1=228.1), dict(x=340.55, y0=2.4, y1=228.1)],
)
P.materials = [
    dict(
        part="case",
        material="ABS (est)",
        finish="satin black, fine leather-like texture on top and walls",
        color="#17181a",
        src="N9+R2",
    ),
    dict(part="centre strip", material="gloss film or acrylic (est)", finish="mirror gloss black", color="#060607", src="R3+N6"),
    dict(
        part="jog wheel",
        material="plastic, metallic silver paint; brushed aluminium plate on top",
        finish="satin silver, plate with spun hairlines",
        color="#b4b6bb",
        src="N3",
    ),
]
P.specs = dict(
    power="USB bus",
    audio_out="RCA pair, 6.35 mm and 3.5 mm headphones",
    jog="touch sensitive, not motorised",
    pads="8 a deck",
    weight_kg=1.9,
)
P.io = [
    dict(panel="rear", what="OUTPUT, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
    dict(panel="front", what="MIC, 6.35 mm", count=1),
    dict(panel="front", what="MIC GAIN knob", count=1),
]
P.check("width against this guide (55 cm)", W, 550, "SPEC", 0.5)
P.check("case depth on the drawing", D, 232, "SPEC", 0.6)
P.check("RCA pitch on the drawing against the usual 14 mm", 302.35 - 288.45, 14.0, "TOP", 1.5)
P.check("overall height, desk to knob top, sister unit", 50.0, 51, "PLSPEC", 2.5)
P.check("case depth on the straight-on picture (1597 px = 549 mm)", 675 / 1597 * 549, 231.1, "FLAT", 1.0)

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
sh = float(H) - ZB
J = 8.9  # joint line above the lowest level
apron = [
    [-86, J + 0.2],
    [-84.5, 6.0],
    [-80, 4.4],
    [-72, 1.3],
    [-66.5, 0],
    [66.5, 0],
    [72, 1.3],
    [80, 4.4],
    [84.5, 6.0],
    [86, J + 0.2],
]
P.part(
    "upper_shell",
    "Upper shell: four walls with the rim round the top",
    "chassis",
    dict(w=W, d=D, h=H - ZB),
    dims=dict(
        wall_h=H - ren(10.3, "joint line", 0.5),
        corner_r=drw(6.6, "TOP", "case outline", 0.3),
        top_edge_r=est(1.0, "soft edge on the close-ups", 0.4),
        draft_ends=drw(1.2, "TOP", "F1674: the top edge lies 1.2 mm inside the widest line"),
        rim_w=drw(2.75, "TOP", "edge to the groove, 543.5 wide", 0.2),
        pocket_w=S(274.5, 115.3, 543.5, 1.2).w,
        pocket_d=drw(227.1, "TOP", "groove round the top"),
        pocket_depth=est(2.0, "as deep as the top plates are drawn thick", 0.7),
        apron_x0=ren(208, "flat lower edge at the rear", 1.5),
        apron_x1=ren(341, "flat lower edge at the rear", 1.5),
        apron_z=ren(1.4, "lower edge at the rear"),
        jack_plate_x0=photo(10.7, "R2", "fine joint line left of the big jack", 0.8),
        jack_plate_x1=photo(47, "R2", "fine joint line right of the small jack", 1.5),
    ),
    profile=dict(
        kind="solids",
        what="heights from the lowest level, 1.4 mm above the desk; joint line at 8.9",
        c="photo",
        src="PLREAR+TOP",
        tol=0.5,
        solids=[
            dict(inset=[[0, J], [0.35, J + 7], [0.8, sh - 1.0], [1.05, sh - 0.35], [1.6, sh]], w=549, d=231.1, r=6.6),
            dict(pts=apron, d=2.6, at=[0, -YC + 1.3, 0]),
            dict(box=[543.5, 227.1, 30], r=4.3, at=[0, -0.1, sh - 2.0], cut=True),
            dict(box=[543, 225.6, sh - J - 2.4], r=4, at=[0, 0, J - 0.4], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#17181a",
    finish="satin black, fine leather-like texture",
    detail=[
        "Walls lean in by about 1 mm from the joint line to the top.",
        "At the rear the wall comes down to 1.4 mm above the desk between x 208 and 341 and rises on both sides in an S-shaped curve.",
        "A fine groove runs round the top 2.75 mm inside the edge, corner radius 4.3.",
        "The front jacks sit in flush plates with a hair-fine joint line; the right one ends at about x 538.",
        "Maker lettering in white on the front, twice on the rear and on the left end: leave blank.",
    ],
    refs=[
        ("TOP", "outline and groove"),
        ("PLREAR", "rear wall, apron and joint line, same case"),
        ("R2", "front left corner"),
        ("N4", "front right corner"),
        ("N11", "left end"),
        ("REAR", "rear wall of this unit"),
    ],
    build=[
        "Rounded box from the inset profile.",
        "Add the rear apron with its S-curves.",
        "Sink the pocket for the three top plates 2 mm.",
        "Round the top edge 1 mm.",
    ],
    unknown=["wall thickness and ribs inside"],
)


def deck_plate(id, name, w, x0, x1, colour, refs):
    P.part(
        id,
        name,
        "plate",
        dict(w=w, d=drw(225.7, "TOP", "plate outline"), h=est(2.0, "usual wall of a moulded top", 0.7)),
        dims=dict(
            corner_r=drw(2.4, "TOP", "plate corners"), gap_w=drw(0.5, "TOP", "groove between two plates", 0.15), x0=x0, x1=x1
        ),
        look=dict(type="plate"),
        material="ABS (est)",
        colour=colour,
        finish="satin black, fine leather-like texture, white and red print",
        detail=["The top looks like one moulding; fine grooves split it into deck, mixer, deck."],
        refs=refs,
        build=["Flat plate, groove 0.5 mm all round.", "One opening for every control, see assembly.json."],
        unknown=["true thickness"],
    )


deck_plate(
    "top_left",
    "Top, left deck",
    S(105.86, 115.28, 204.7).w,
    drw(3.5, "TOP"),
    drw(208.2, "TOP"),
    "#1a1b1d",
    [("TOP", "outline and openings"), ("FLAT", "left deck"), ("N9", "texture of the top close up")],
)
deck_plate(
    "top_mixer",
    "Top, mixer",
    S(274.5, 115.28, 131.6).w,
    drw(208.7, "TOP"),
    drw(340.3, "TOP"),
    "#1a1b1d",
    [("TOP", "outline and openings"), ("FLAT", "mixer"), ("N6", "mixer from the front")],
)
deck_plate(
    "top_right",
    "Top, right deck",
    S(443.14, 115.28, 204.7).w,
    drw(340.8, "TOP"),
    drw(545.5, "TOP"),
    "#1a1b1d",
    [("TOP", "outline and openings"), ("FLAT", "right deck"), ("N5", "right deck at an angle")],
)
WELLS = [
    (12.6, 101.6, 0),
    (226.5, 203.9, 0),
    (323.1, 204.1, 0),
    (218.9, 13.4, 0),
    (330.8, 13.4, 0),
    (536.4, 101.4, 0),
    (83.3, 202.5, 6),
    (136.9, 202.5, 6),
    (411.6, 202.5, 6),
    (465.2, 202.5, 6),
    (155.1, 109.8, 6),
    (393.5, 109.8, 6),
    (110.8, 32.1, 6),
    (152.1, 29.3, 6),
    (42.4, 29.8, 6),
    (438.9, 32.6, 6),
    (479.7, 28.1, 6),
    (367.9, 9.7, 6),
    (10.2, 215.9, 6),
    (515.1, 220.8, 6),
    (12.4, 11.4, 6),
    (536.9, 11.6, 6),
]
BUMP = [(111.0, 110.0), (438.0, 110.0)]
end = lambda q: dict(
    pts=[[q * -272.6, J], [q * -272.6, 0.1], [q * -242.5, 0.1], [q * -233.5, 6.5], [q * -233.5, J]],
    d=229.0,
    at=[0, 0, 0],
    within=dict(side=[[-114.6, J + 0.1], [-93.3, 0.1], [94.3, 0.1], [114.6, J + 0.1]], w=560),
)
P.part(
    "bottom",
    "Bottom with end blocks, middle block and two round bumps",
    "panel",
    dict(
        w=ren(547, "a little narrower than the shell", 1),
        d=und(229, "to the joint line"),
        h=ren(8.9, "lowest level to the joint line", 0.5),
    ),
    dims=dict(
        pan_z=ren(7.4, "flat pan between the blocks, above the desk", 0.5),
        end_block_w=und(31.1, "x 0.9 to 32"),
        end_block_y0=und(22.2, "rear edge"),
        end_block_y1=und(209.8, "front edge of the flat face"),
        end_slope_run=photo(
            21,
            "N11",
            "from the flat face to the front and rear wall the end walls are cut off by a slope, up to 10.3 mm above the desk",
            1.5,
        ),
        middle_block_x0=und(207, "left edge"),
        middle_block_x1=und(342, "right edge"),
        middle_block_y1=und(209.3, "front edge; it starts at the rear wall"),
        bump_base_dia=und(72, "round bump under each jog"),
        bump_top_dia=und(54.4, "its flat face"),
        screw_well_dia=und(8.5, "mean of 22", 0.3),
        screw_well_depth=est(9, "dark on every photo", 4),
    ),
    profile=dict(
        kind="solids",
        what="heights from the lowest level, 1.4 mm above the desk",
        c="photo",
        src="PLUNDER+PLREAR",
        tol=0.9,
        solids=[
            dict(inset=[[9, 6.0], [1.0, J], [1.0, J + 1.4]], w=549, d=231.1, r=6.6),
            dict(pts=[[-77.5, 6.5], [-67.5, 0], [67.5, 0], [77.0, 6.5], [77, J], [-77.5, J]], d=208, at=[0, 105.3 - YC, 0]),
            end(1),
            end(-1),
        ]
        + [dict(rz=[[36, 6.4], [27.2, 0], [0, 0]][::-1] + [[36, 7], [0, 7]], at=[x - XC, y - YC, 0]) for x, y in BUMP]
        + [dict(cyl=[8.5, 9], at=[x - XC, y - YC, z - 1 if z else -1], cut=True) for x, y, z in WELLS],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#141516",
    finish="matt black, fine texture",
    detail=[
        "Two end blocks and a middle block reach down to 1.4 to 1.5 mm above the desk; between them the bottom is a pan 6 mm higher, its edges slope up to the joint line.",
        "Under each jog a round bump with a sunk maker sign on its face: leave blank.",
        "22 round screw wells.",
        "White rating label at x 234 to 316, y 70 to 141; barcode at x 243 to 315, y 146 to 162; raised maker lettering at x 214 to 336, y 37 to 60 (leave blank).",
    ],
    refs=[
        ("UNDER3", "underside of this unit"),
        ("PLUNDER", "the same underside straight on"),
        ("PLREAR", "heights of the blocks from behind"),
    ],
    build=["Pan with sloping edges.", "Add the three blocks and the two bumps.", "Cut the 22 wells and close them dark."],
    unknown=["depth of the wells", "inside"],
)
P.part(
    "foot",
    "Rubber pad, square",
    "foot",
    dict(w=und(27.0, "mean of six", 0.4), d=und(26.6, "mean of six", 0.4), h=FOOT),
    dims=dict(corner_r=und(2.5, "corners", 0.6), edge_bevel=est(0.4, "soft edge", 0.3)),
    profile=dict(
        what="flat pad, heights from the desk",
        c="photo",
        src="PLUNDER",
        tol=0.4,
        w=27.0,
        d=26.6,
        r=2.5,
        solids=[dict(inset=[[0.4, 0], [0, 0.4], [0, 1.5]], w=27.0, d=26.6, r=2.5)],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#0c0c0c",
    finish="matt",
    refs=[("PLUNDER", "six pads"), ("UNDER3", "six pads on this unit")],
    build=["Flat rounded pad stuck under the blocks."],
)
P.part(
    "case_screw",
    "Case screw in its well",
    "screw",
    dict(dia=est(5.5, "a pan head that fits the 8.5 mm well", 1), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(well_dia=und(8.5, "mean of 22", 0.3)),
    material="steel",
    colour="#101011",
    finish="black",
    refs=[("PLUNDER", "22 wells"), ("UNDER3", "wells of this unit")],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["head size: it stays in the dark on every photo"],
)
P.place("upper_shell", "case", XC, YC, ZB)
P.place("bottom", "bottom", XC, YC, ZB, parent="case")
for i, x in (("top_left", 105.86), ("top_mixer", 274.5), ("top_right", 443.14)):
    P.place(i, i, drw(x, "TOP", "plate outline"), drw(115.3, "TOP", "plate outline"), float(H) - 2.0, parent="case")
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", und(x, "centre of the pad"), und(y, "centre of the pad"), 0, parent="bottom")
for i, (x, y, z) in enumerate(WELLS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        und(x, "centre of the well"),
        und(y, "centre of the well"),
        est(ZB + z + 7.5, "near the floor of the well", 4),
        parent="bottom",
        face="bottom",
    )

# ---- control pieces ------------------------------------------------------------------------------------------------------
RED, WHITE, GREEN = "#e0262b", "#ececed", "#19c25a"
KZ = [[5.8, 0], [5.8, 2.5], [4.9, 4.7], [4.65, 16.1], [4.15, 16.5]]
flutes = lambda n, r, z0, z1, w: [
    dict(
        cyl=[w, z1 - z0], at=[r * math.sin(2 * math.pi * (i + 0.5) / n), r * math.cos(2 * math.pi * (i + 0.5) / n), z0], cut=True
    )
    for i in range(n)
]
kd = lambda: dict(
    opening_dia=S(230.73, 44.59, 13.6).w,
    base_dia=ren(11.6, "straight foot, 2.5 high", 0.2),
    body_dia_bottom=ren(9.8, "at 4.7 mm", 0.2),
    body_dia_top=ren(9.3, "at 16.1 mm", 0.2),
    top_flat_dia=ren(8.3, "inside the chamfer", 0.2),
    foot_h=ren(2.5, "top of the straight foot", 0.2),
    flute_count=photo(11, "N6+N7", "flutes counted on two sides", 1),
    flute_w=photo(1.0, "N7", "against the top width", 0.3),
)


def knob(id, name, pointer, **k):
    line = (
        [
            dict(box=[1.0, 4.3, 0.22], at=[0, -2.1, 16.32], colour=WHITE),
            dict(box=[1.0, 0.22, 11.2], at=[0, -4.78, 5.0], colour=WHITE),
        ]
        if pointer
        else []
    )
    P.part(
        id,
        name,
        "knob",
        dict(dia=ren(9.8, "body above the foot", 0.2), skirt_dia=ren(11.6, "foot", 0.2), h=ren(16.5, "top above the panel", 0.3)),
        look=dict(
            type="knob", style="fluted" + ("" if pointer else " no_pointer"), cap_color="#121213", body_color="#0c0c0d", ribs=11
        ),
        dims=dict(
            kd(),
            **(
                dict(
                    pointer_w=S(230.73, 43.2, 0.2, 0.4).w * 0 + ren(1.0, "white line", 0.15),
                    pointer_len=photo(4.3, "N7", "from the edge to the middle of the top", 0.4),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(
            kind="solids",
            what="turned outline, 11 flutes cut in the side",
            base="top face",
            c="photo",
            src="PLREAR",
            tol=0.25,
            solids=[dict(rz=KZ)] + flutes(11, 5.05, 4.9, 15.9, 0.8) + line,
        ),
        material="plastic",
        colour="#0f0f10",
        finish="gloss black side, spun satin top" + (", white pointer over the top and down the side" if pointer else ""),
        detail=[
            "Straight foot 11.6 mm wide, a short cone, then a nearly straight fluted body.",
            "It stands in a 13.6 mm round opening with a fine bevel.",
        ],
        motion=dict(
            kind="rotate",
            axis="z",
            range_deg=photo(300, "FLAT", "end marks at about 210 and 150 degrees", 8) if pointer else None,
        ),
        build=["Revolve the outline.", "Cut 11 flutes."] + (["White pointer over the top and down the side."] if pointer else []),
        **k,
    )


knob(
    "knob",
    "Rotary knob with a white line",
    True,
    refs=[
        ("PLREAR", "side outline, the same knob"),
        ("TOP", "plan"),
        ("N7", "knobs from behind"),
        ("N6", "knobs from the front"),
        ("KNOBSHOP", "the spare knob on its own"),
    ],
)
knob(
    "beats_knob",
    "BEATS knob, endless, no line",
    False,
    refs=[
        ("PLREAR", "side outline, the same knob"),
        ("TOP", "plan"),
        ("N8", "BEATS knob beside the strip"),
        ("N5", "right deck"),
    ],
)
P.part(
    "browse_knob",
    "BROWSE knob, endless, press",
    "encoder",
    dict(dia=ren(16.4, "body above the foot", 0.3), skirt_dia=ren(19.1, "foot", 0.3), h=ren(18.8, "top above the panel", 0.3)),
    look=dict(type="encoder", style="large", cap_color="#121213", ribs=18),
    dims=dict(
        opening_dia=S(274.22, 35.03, 21.0).w,
        foot_h=ren(3.4, "straight foot", 0.3),
        top_dia=ren(14.5, "top", 0.3),
        flute_count=drw(18, "TOP", "flutes counted: one every 20 degrees", 1),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="PLREAR",
        tol=0.3,
        solids=[dict(rz=[[9.55, 0], [9.55, 3.4], [8.2, 5.7], [7.6, 18.2], [7.0, 18.8]])] + flutes(18, 8.35, 6.0, 17.9, 1.1),
    ),
    material="plastic",
    colour="#0f0f10",
    finish="gloss black side, spun satin top, no pointer",
    detail=["Built like the small knobs, 1.7 times as wide."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("PLREAR", "side outline"), ("TOP", "plan with 18 flutes"), ("N7", "from behind"), ("N6", "from the front")],
    build=["Revolve the outline.", "Cut 18 flutes."],
    unknown=["detents per turn"],
)


def key(
    id,
    name,
    hole,
    body,
    top,
    h,
    glow,
    lit,
    refs,
    body_c="#c9b9bb",
    kind="button",
    style="framed",
    look=None,
    metal=False,
    r=1.1,
    **k,
):
    """hole, body, top: drawn outlines from the opening to the printed or plain face"""
    ring = hexes_(body_c)
    P.part(
        id,
        name,
        kind,
        dict(w=body.w, d=body.h, h=h, corner_r=drw(r, "TOP", "corner of the key")),
        dims=dict(
            opening_w=hole.w,
            opening_d=hole.h,
            opening_corner_r=drw(1.65, "TOP", "corner of the opening"),
            top_w=top.w,
            top_d=top.h,
            edge_bevel=drw(round((float(body.w) - float(top.w)) / 2, 2), "TOP", "edge to the top field"),
            travel=est(0.4, "tact switch under the key", 0.3),
        ),
        look=dict(dict(type="button", style=style, hole=dict(w=plain(hole.w), d=plain(hole.h)), light=lit), **(look or {})),
        colour=body_c,
        material="plastic with a metal-look coat" if metal else "translucent milky plastic with a black printed top",
        profile=dict(
            kind="solids",
            c="photo",
            src="TOPANGLE",
            tol=0.4,
            solids=[
                dict(
                    inset=[[0, -1.5], [0, float(h) - 0.7], [0.35, float(h) - 0.2], [0.9, float(h) - (0 if metal else 0.07)]],
                    w=float(body.w),
                    d=float(body.h),
                    r=r,
                    colour=ring,
                    glow=0 if metal else 0.25,
                    metal=metal,
                )
            ]
            + (
                []
                if metal
                else [dict(box=[float(top.w), float(top.h), 0.06], r=0.3, at=[0, 0, float(h) - 0.08], colour="#101012")]
            ),
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        light=dict(colour=lit, where="the letters only" if metal else "edge band and lettering; the black top stays dark"),
        refs=refs,
        build=[
            "Rounded block with a bevelled edge.",
            "Letters glow." if metal else "Black printed field on top, translucent rim round it.",
        ],
        **k,
    )


hexes_ = lambda c: c
OFF = "Off, the rim is milky grey-white with a pink tone, the letters dark grey."
low = lambda h, how="seen from behind", tol=0.4: ren(h, how, tol)
key(
    "key_fx",
    "Framed key (FX 1-3, TAP, PAD MODE)",
    S(57.12, 38.11, 13.2),
    S(57.12, 38.11, 12.2),
    S(57.12, 38.11, 10.3),
    low(1.5),
    RED,
    RED,
    [("TOP", "plan"), ("N8", "FX keys close up"), ("R1", "PAD MODE key straight on, off and lit"), ("PLREAR", "height")],
    detail=[OFF, "PAD MODE carries a sign of two rows of four small boxes in place of letters."],
)
key(
    "pad",
    "Performance pad",
    S(71.05, 190.15, 23.7),
    Shape(dict(w=22.4, h=14.9), "TOP", "drw", 0.3, "pad edge"),
    S(71.05, 190.15, 20.6),
    photo(2.1, "HERO", "top edge on the solved three-quarter picture: 1.9 and 2.4", 0.4),
    "#3b62ff",
    "#3b62ff",
    [("TOP", "plan"), ("N9", "eight pads close up"), ("ANGLE", "side of the pads"), ("TOPANGLE", "height")],
    body_c="#cfcfd6",
    kind="pad",
    look=dict(type="performance_pad", style="framed pad_rgb"),
    r=1.6,
    detail=[
        "Rear row lights blue on the left deck and amber on the right (manual loop, auto loop, sampler); front row CUE 1 to 4 lights red.",
        "Off, the rim is milky white.",
    ],
)
key(
    "key_sync",
    "SYNC key, silver",
    S(184.96, 171.49, 21.1),
    S(184.96, 171.49, 20.2),
    S(184.96, 171.49, 18.4),
    photo(2.0, "HERO", "top edge of the silver keys on the solved three-quarter picture: 1.7, 2.1, 2.5", 0.5),
    RED,
    RED,
    [("TOP", "plan"), ("N5", "three silver keys"), ("N6", "silver keys from the front")],
    body_c="#c3c5c7",
    style="lit_text grey",
    look=dict(cap_color="#c3c5c7"),
    metal=True,
    finish="satin silver, clear edge",
)
key(
    "key_transport",
    "CUE and PLAY/PAUSE key, silver",
    S(184.96, 190.17, 21.1),
    S(184.96, 190.17, 20.2),
    S(184.96, 190.17, 18.4),
    photo(2.0, "HERO", "top edge of the silver keys on the solved three-quarter picture: 1.7, 2.1, 2.5", 0.5),
    RED,
    RED,
    [("TOP", "plan"), ("N9", "PLAY key close up"), ("N6", "silver keys from the front")],
    body_c="#c3c5c7",
    style="lit_text grey",
    look=dict(cap_color="#c3c5c7"),
    metal=True,
    finish="satin silver; CUE in red, play and pause in green",
    detail=["A clear edge band 1 mm wide runs round the silver top."],
)


def round_key(id, name, hole, dia, top, h, colour, lit, refs, z=None, **k):
    g = dict(colour=lit, where=k.pop("where", "rim and lettering")) if lit else None
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict(opening_dia=hole, top_dia=top, **k.pop("dims", {})),
        look=dict(
            dict(type="button", style=k.pop("style", "round_icon"), hole_dia=plain(hole)),
            **({"light": lit} if lit else {}),
            **k.pop("look", {}),
        ),
        colour=colour,
        light=g,
        material=k.pop("material", "translucent milky plastic with a black printed top"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch under the key", 0.3)),
        refs=refs,
        profile=dict(
            kind="solids",
            c="photo",
            src="PLREAR",
            tol=0.4,
            solids=z
            or [
                dict(
                    rz=[
                        [float(dia) / 2, -1.5],
                        [float(dia) / 2, float(h) - 0.6],
                        [float(dia) / 2 - 0.4, float(h) - 0.15],
                        [float(top) / 2, float(h) - 0.07],
                    ],
                    colour=colour,
                    glow=0.25 if lit else 0,
                ),
                dict(cyl=[float(top) - 0.1, 0.06], at=[0, 0, float(h) - 0.08], colour="#101012"),
            ],
        ),
        build=["Low cylinder with a soft edge in a round opening."],
        **k,
    )


round_key(
    "key_wheel",
    "WHEEL key",
    S(185.1, 70.0, 15.1).w,
    S(185.1, 70.0, 14.2).w,
    S(185.1, 70.0, 12.2).w,
    low(1.5),
    "#d9a3a6",
    RED,
    [("TOP", "plan"), ("N3", "WHEEL key beside the jog"), ("PLREAR", "height")],
    finish="black print, red letters",
)
round_key(
    "key_cue_pfl",
    "Headphone cue key",
    S(230.64, 115.27, 9.1).w,
    S(230.64, 115.27, 7.7).w + 0.4,
    S(230.64, 115.27, 7.2).w,
    low(1.6),
    "#d9a3a6",
    RED,
    [("TOP", "plan"), ("FLAT", "both keys lit"), ("N6", "keys beside the knobs")],
    finish="black print with a headphone sign",
)
black = lambda dia, top, h: [
    dict(rz=[[dia / 2, -1.5], [dia / 2, h - 0.6], [dia / 2 - 0.4, h - 0.15], [top / 2, h]], colour="#121213")
]
round_key(
    "key_small",
    "Small black key (PITCH BEND, LOAD)",
    S(20.78, 19.8, 9.3).w,
    S(20.78, 19.8, 7.7).w,
    S(20.78, 19.8, 6.7).w,
    low(1.65, "mean of pitch bend 1.6 and load 1.7"),
    "#121213",
    None,
    [("TOP", "plan"), ("N8", "PITCH BEND keys"), ("N7", "LOAD keys from behind")],
    z=black(7.7, 6.7, 1.65),
    look=dict(cap_color="#121213"),
    material="black plastic",
    finish="satin black, white sign",
)
round_key(
    "key_shift",
    "SHIFT key, silver, in a dish",
    S(184.96, 144.6, 15.1).w,
    S(184.96, 144.6, 14.2).w,
    S(184.96, 144.6, 12.2).w,
    low(1.6),
    "#c9cbcc",
    "#ffffff",
    [("TOP", "plan with the dish"), ("N5", "SHIFT key in its dish"), ("FLAT", "lit white"), ("PLREAR", "height")],
    z=black(14.2, 12.2, 1.6)[:0] + [dict(rz=[[7.1, -1.5], [7.1, 1.0], [6.7, 1.45], [6.1, 1.6]], colour="#c9cbcc", metal=True)],
    dims=dict(dish_dia=S(184.96, 144.6, 25.8).w, dish_inner_dia=S(184.96, 144.6, 23.8).w),
    look=dict(cap_color="#c9cbcc"),
    where="white, the whole key; letters red",
    material="plastic with a metal-look coat",
    finish="satin silver, red letters",
    unknown=["depth of the dish: it looks shallower than 1 mm"],
)

# jog wheel
JR = lambda r, z: [r, z]
RIM = [[58.2, 0.5], [58.2, 1.3], [52.6, 10.6], [51.6, 11.3], [49.2, 11.4], [48.9, 11.0], [0, 11.0]]
n22, lean = 22, math.atan2(5.6, 9.3)
notch = [
    dict(
        box=[4.9, 14, 3],
        at=[53.9 * math.cos(a), 53.9 * math.sin(a), 6.3],
        axis=[math.cos(lean) * math.cos(a), math.cos(lean) * math.sin(a), math.sin(lean)],
        cut=True,
    )
    for a in [math.radians(8.1 + 360 / n22 * i) for i in range(n22)]
]
P.part(
    "jog_rim",
    "Jog wheel body with 22 facets",
    "jog",
    dict(
        dia=ren(116.4, "widest, at the bottom", 0.5),
        top_dia=ren(105.2, "upper edge of the slope", 0.6),
        h=ren(11.4, "top edge above the panel", 0.4),
        recess_dia=S(111.05, 109.3, 121.6).w,
        hub_dia=S(111.98, 109.8, 38.8).w,
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        top_finish="metal",
        top_color="#a9abae",
        rim_color="#aeb0b8",
        hub_color="#1a1a1b",
        scallops=22,
        scallop_len_mm=12.4,
    ),
    dims=dict(
        gap_dia=S(111.05, 109.3, 121.6).w,
        facet_count=drw(22, "TOP", "facets counted: one every 16.36 degrees", 0),
        facet_w=drw(12.4, "TOP", "wide facet seen from above", 0.4),
        notch_w=drw(4.9, "TOP", "notch between two facets, seen from above", 0.4),
        first_notch_deg=drw(8.1, "TOP", "from +x toward the player", 0.5),
        notch_depth=photo(1.0, "N3", "against the facet width", 0.4),
        plate_dia=S(111.05, 109.3, 97.6).w,
        rim_line_dia=S(111.05, 109.3, 102.9).w,
        gap_under_rim=photo(0.5, "N3", "dark line under the rim", 0.4),
    ),
    profile=dict(kind="solids", base="top face", c="photo", src="PLREAR+TOP", tol=0.5, solids=[dict(rz=RIM)] + notch),
    material="plastic, metallic silver paint",
    colour="#aeb0b8",
    finish="satin silver, fine sparkle; bright bevels beside each notch",
    detail=[
        "The side leans in by 31 degrees. 22 flat facets stand about 1 mm proud; the notches between them run from the top edge to the bottom and make the top edge look toothed from above.",
        "It turns inside a flat translucent ring that lights red.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="metal plate senses the hand"),
    refs=[
        ("N3", "whole wheel close up"),
        ("TOP", "plan with 22 facets"),
        ("PLREAR", "side outline, same wheel body"),
        ("N2", "facets and notches"),
        ("JOGSHOP", "the spare wheel on its own"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 22 leaning notches 4.9 mm wide, 1 mm deep, small bevel.",
        "Lay the metal plate into the top.",
    ],
    unknown=["how deep it goes below the panel"],
)
P.part(
    "jog_plate",
    "Jog plate, brushed metal",
    "jog",
    dict(dia=S(111.05, 109.3, 97.6).w, h=est(0.8, "thin sheet; its edge shows as a fine step", 0.4)),
    dims=dict(sign_dia=S(111.98, 109.8, 38.8).w, sign_hole_dia=S(111.98, 109.8, 7.1).w),
    look=dict(type="jog_plate"),
    material="aluminium (looks like it)",
    colour="#b9babb",
    finish="spun hairlines in circles, bright fan-shaped highlights; dark maker sign in the middle (leave blank)",
    refs=[("N3", "plate at an angle"), ("FLAT", "plate from above"), ("TOP", "plate and sign")],
    build=["Flat disc, radial anisotropic finish.", "Leave the 38.8 mm sign blank."],
    unknown=["thickness"],
)
P.part(
    "jog_light_ring",
    "Lit ring round the jog",
    "ring",
    dict(dia=S(111.05, 109.3, 125.8).w, h=est(0.9, "stands a little above the panel", 0.4)),
    dims=dict(
        inner_dia=S(111.05, 109.3, 117.6).w, top_outer_dia=S(111.05, 109.3, 123.8).w, opening_dia=S(111.05, 109.3, 125.8).w
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[
            dict(rz=[[59.0, -1.5], [62.9, -1.5], [62.9, 0.5], [61.9, 0.9], [60.4, 0.9], [59.0, 0.3], [59.0, -1.5]], glow=0.3)
        ],
    ),
    look=dict(type="ring"),
    light=dict(colour=RED, where="the whole ring"),
    material="milky translucent plastic",
    colour="#e8a9a9",
    finish="satin; pink-white when off",
    refs=[
        ("N3", "ring beside the wheel"),
        ("N8", "ring from above, lit"),
        ("FLAT", "fully lit"),
        ("TOP", "circles 125.8, 123.8 and 117.6"),
    ],
    build=["Flat ring with a soft outer edge, emissive red."],
    unknown=["height above the panel"],
)
P.part(
    "jog_well",
    "Dark floor under the jog",
    "panel",
    dict(dia=est(125, "closes the opening of the jog", 1), h=est(1, "not visible", 0.5)),
    look=dict(type="plate"),
    material="not seen",
    colour="#050505",
    finish="dark",
    refs=[("N3", "dark gap between wheel and ring"), ("TOP", "place")],
    build=["Only a dark disc below the wheel."],
)

# faders
NAR = [[-4.35, 0.4], [-4.35, 1.2], [-2.95, 13.4], [-2.2, 14.75], [2.2, 14.75], [2.95, 13.4], [4.35, 1.2], [4.35, 0.4]]
marks = [dict(box=[3.6, 1.2, 0.16], at=[q * 7.6, 0, 14.65], colour=WHITE) for q in (1, -1)] + [
    dict(box=[0.16, 1.2, 13.6], at=[q * 9.45, 0, 0.8], colour=WHITE) for q in (1, -1)
]
cap = lambda: dict(
    w=S(27.8, 94.36, 18.9).w,
    d=drw(8.7, "TOP", "cap outline, y 93.8 to 102.5"),
    h=ren(14.75, "top above the panel", 0.3),
    color="#121213",
    finish="satin",
    shape="fin",
    line=True,
    line_color=WHITE,
)
P.part(
    "fader_cap",
    "Fader cap (pitch, channel, crossfader)",
    "fader_cap",
    dict(cap=cap()),
    look=dict(type="channel_fader"),
    dims=dict(
        top_d=ren(5.6, "thickness at the top, seen from the end", 0.4),
        top_edge_r=ren(1.5, "round top edge", 0.4),
        line_w=ren(1.2, "white line", 0.2),
        line_on_top_len=drw(3.6, "TOP", "white line runs in from both ends", 0.2),
        clearance=est(0.4, "gap to the panel", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="end outline pulled along the width",
        c="photo",
        src="PLREAR+TOP",
        tol=0.4,
        solids=[dict(pts=NAR, d=18.9, turn=90)[:0] if False else dict(side=NAR, w=18.9, round=0.3)] + marks,
    ),
    material="plastic",
    colour="#121213",
    finish="satin black",
    detail=[
        "Tall flat fin; both faces are slightly hollow.",
        "A white line starts 3.6 mm in on the top at each short end, runs over the edge and down to the panel.",
    ],
    motion=dict(kind="slide", travel_mm=est(45, "usual 45 mm slider; the scale is 45 mm long on the channel faders", 1)),
    refs=[
        ("N2", "pitch cap close up"),
        ("N6", "channel and crossfader caps"),
        ("TOP", "plan"),
        ("PLREAR", "height and end outline, same cap"),
        ("CAPSHOP", "the spare cap on its own"),
        ("POTSHOP", "the slider under it"),
    ],
    build=["Pull the end outline along 18.9 mm.", "Round all edges 0.3 mm.", "White line on both short ends."],
    unknown=["stem under the cap"],
)
# touch strip
ST = S(95.91, 19.73, 98.3)
P.part(
    "strip_frame",
    "Sunk frame of the touch strip",
    "bezel",
    dict(w=ST.w, d=ST.h, h=est(2.6, "the slope is 3.3 mm wide and looks about 40 degrees steep", 0.8)),
    dims=dict(
        opening_w=ST.w,
        opening_d=ST.h,
        opening_corner_r=drw(6.7, "TOP", "corner"),
        floor_w=S(95.91, 19.73, 88.8).w,
        floor_d=S(95.91, 19.73, 88.8).h,
        slope_top_w=S(95.91, 19.73, 95.3).w,
        corner_r=drw(6.7, "TOP", "corner"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.5,
        what="h counts from the floor; it stands 0.3 above the panel",
        solids=[
            dict(inset=[[0.3, 0], [0, 0.3], [0, 2.4], [0.5, 2.9]], w=98.3, d=21.1, r=6.7),
            dict(inset=[[3.25, 0.35], [0, 3.0]], w=95.3, d=18.2, r=5.2, cut=True),
        ],
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#141416",
    finish="satin black, sloping inner sides",
    refs=[("N8", "strip and frame close up"), ("TOP", "plan")],
    build=["Rounded frame with a fine raised lip and sloping inner sides."],
    unknown=["depth"],
)
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(w=S(95.91, 19.73, 88.8).w, d=S(95.91, 19.73, 88.8).h, h=est(0.4, "flat strip on the floor of the frame", 0.3)),
    look=dict(type="touch_strip"),
    material="film with silver print (est)",
    colour="#c9c8c6",
    finish="satin silver-grey, faint sparkle",
    refs=[("N8", "silver strip close up"), ("FLAT", "strip from above"), ("TOP", "plan")],
    build=["Flat strip in the floor of the frame."],
)
P.part(
    "meter_lamps",
    "Level lamps, two rows of five",
    "lens",
    dict(
        w=drw(10.8, "TOP", "outer edges of both rows"),
        d=drw(32.7, "TOP", "first to last lamp"),
        h=est(0.05, "printed windows, level with the strip", 0.05),
    ),
    dims=dict(
        led_w=S(270.19, 146.87, 1.9).w,
        led_d=S(270.19, 146.87, 1.9).h,
        led_pitch=drw(6.97, "TOP", "mean of eight", 0.05),
        column_gap=drw(8.92, "TOP", "270.19 to 279.11"),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[
            dict(box=[1.9, 4.8, 0.06], at=[x, -13.94 + 6.97 * i, 0], colour=c, glow=0.9)
            for x in (-4.46, 4.46)
            for i, c in enumerate(("#ff2430", "#f59a1c", "#2fe06a", "#2fe06a", "#2fe06a"))
        ],
    ),
    look=dict(type="led_meter", style="flush windows"),
    light=dict(colour="red, amber, green, green, green from the rear", count=10),
    material="windows in the gloss strip",
    colour="#2fe06a",
    finish="gloss",
    refs=[("R3", "red and amber windows close up"), ("N6", "both rows lit"), ("TOP", "five windows a row")],
    build=["Ten emissive windows level with the gloss strip."],
)
# sockets
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=drw(8.0, "TOP", "barrel, seen from above"), protrude=drw(5.6, "TOP", "out of the rear wall")),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        pitch=drw(13.96, "TOP", "288.45 to 302.4", 0.1),
        barrel_dia=ren(8.6, "nickel ring", 0.3),
        bush_dia=photo(9.6, "N7", "black plastic round the barrel", 0.5),
        pin_hole_dia=photo(3.2, "N7", "dark hole", 0.4),
    ),
    material="nickel barrel, plastic insert",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[("N7", "both sockets close up"), ("TOP", "they stand 5.6 mm out"), ("REAR", "place on the rear")],
    build=["Black bush, nickel barrel, coloured ring, dark hole."],
)
P.part(
    "rca_screw",
    "Screw of the RCA block",
    "screw",
    dict(dia=ren(5.5, "head", 0.3), h=est(1.2, "flat pan head", 0.4)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.0, "N7", "cross recess", 0.4)),
    material="steel",
    colour="#141414",
    finish="black",
    refs=[("N7", "cross-head screw between the sockets"), ("PLREAR", "place")],
    build=["Pan head with a cross recess, sunk level with the wall."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ren(12.6, "metal frame", 0.3), hgt=ren(11.5, "metal frame", 0.3), recess=est(0.5, "nearly level with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, white plastic tongue",
    colour="#b9bbbd",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("N7", "socket close up: plated shell, white tongue"), ("PLREAR", "size"), ("TOP", "x from above")],
    build=["Shared USB-B socket with a white tongue."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(
        dia=photo(11.4, "PLUSED", "black ring round the metal bush; the drawing from above shows the same width", 0.4),
        protrude=drw(0.2, "TOP", "ring in front of the wall", 0.15),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=photo(9.3, "PLUSED", "metal ring", 0.3), hole_dia=pub(6.35, "SPEC", "jack size")),
    material="nickel or pale gold bush, black ring",
    colour="#cfc7ae",
    finish="bright metal cone",
    standard="jack-6.35-panel",
    refs=[("R2", "headphone jack close up"), ("N4", "MIC jack close up"), ("PLUSED", "front straight on")],
    build=["Black ring 11.4 mm, metal cone 9.3 mm, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=drw(8.2, "TOP", "ring seen from above", 0.3), protrude=drw(0.2, "TOP", "ring in front of the wall", 0.15)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(bush_dia=photo(6.8, "R2", "against the outer ring", 0.4), hole_dia=pub(3.5, "SPEC", "jack size")),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("R2", "small jack close up"), ("GF", "place on the front")],
    build=["Black ring, black bush, dark hole."],
)
P.part(
    "mic_knob",
    "MIC GAIN knob",
    "knob",
    dict(dia=drw(9.9, "TOP", "x 502.0 to 511.9"), protrude=drw(6.5, "TOP", "out of the front wall")),
    look=dict(type="knob", style="smooth", body_color="#0f0f10"),
    dims=dict(
        chamfer=drw(1.3, "TOP", "front edge", 0.3),
        clearance_hole_dia=photo(11.5, "N4", "round opening in the wall, against the knob", 0.7),
        rib_count=photo(50, "N4", "fine ribs, about 13 seen on a quarter", 10),
        notch_w=photo(1.0, "N4+PLUSED", "pointer notch in the face", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[dict(rz=[[4.95, -1], [4.95, 5.2], [3.7, 6.5]]), dict(box=[0.9, 2.2, 0.5], at=[0, -2.8, 6.3], cut=True)],
    ),
    material="plastic",
    colour="#101011",
    finish="satin black, finely ribbed side, smooth chamfer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual potentiometer", 15)),
    refs=[("N4", "knob close up"), ("FLAT", "it stands 6.3 mm out"), ("TOP", "outline from above")],
    build=["Ribbed cylinder with a chamfer, pointer notch in the face."],
)

# ---- placement: decks ----------------------------------------------------------------------------------------------------
zf = float(H)
DK = dict(
    deck_left=dict(
        j=(111.05, 109.31),
        sx=95.91,
        beats=167.53,
        fx=(57.12, 95.92, 134.72, 167.56),
        wheel=185.11,
        shift=184.96,
        tr=184.96,
        mode=65.97,
        my=166.44,
        pads=(71.05, 97.9, 124.75, 151.63),
        pb=(20.78, 34.72),
        pitch=27.8,
        py=98.2,
    ),
    deck_right=dict(
        j=(437.66, 109.29),
        sx=422.25,
        beats=493.89,
        fx=(383.51, 422.31, 461.11, 493.95),
        wheel=364.01,
        shift=364.04,
        tr=364.04,
        mode=483.22,
        my=166.23,
        pads=(397.37, 424.24, 451.11, 477.96),
        pb=(514.44, 528.22),
        pitch=521.66,
        py=None,
    ),
)
for s, q in DK.items():
    n = 1 if s == "deck_left" else 2
    pl = S(q["pads"][0], 190.15, 23.7)
    for i, (x, t) in enumerate(zip(q["fx"], ("FX 1", "FX 2", "FX 3", "TAP"))):
        P.put(
            "key_fx",
            f'{s}.{("fx1", "fx2", "fx3", "tap")[i]}',
            S(x, 38.11, 13.2),
            s,
            t.title() if i == 3 else t,
            cap_text=t,
            sublabel="MODE" if i == 3 else "FX SELECT",
            manual_ref=str(18 + i),
        )
    P.put("beats_knob", f"{s}.beats", S(q["beats"], 19.73, 13.6), s, "Beats", label=None, sublabel="BEATS", manual_ref="17")
    P.put("touch_strip", f"{s}.touch_strip", S(q["sx"], 19.73, 88.8), s, "Touch strip", level_mm=-2.2, manual_ref="16")
    P.place("strip_frame", f"{s}.strip_frame", S(q["sx"], 19.73, 98.3).x, S(q["sx"], 19.73, 98.3).y, zf - 2.6)
    P.put("key_wheel", f"{s}.wheel", S(q["wheel"], 70.03, 15.1), s, "Wheel (vinyl) mode", cap_text="WHEEL", manual_ref="22")
    jc = S(*q["j"], 117.6)
    P.put("jog_rim", f"{s}.jog", jc, s, "Jog wheel", manual_ref="23")
    P.place("jog_plate", f"{s}.jog_plate", jc.x, jc.y, zf + 10.9, parent=f"{s}.jog")
    P.place("jog_light_ring", f"{s}.jog_light", jc.x, jc.y, zf, parent=f"{s}.jog")
    P.place("jog_well", f"{s}.jog_well", jc.x, jc.y, zf - 3.5)
    P.put("key_shift", f"{s}.shift", S(q["shift"], 144.6, 15.1), s, "Shift", cap_text="SHIFT", manual_ref="24")
    P.put(
        "key_fx",
        f"{s}.pad_mode",
        S(q["mode"], q["my"], 13.2),
        s,
        "Pad mode",
        side_label="PAD MODE",
        cap_icon="two rows of four boxes",
        manual_ref="25",
    )
    P.put("key_sync", f"{s}.sync", S(q["tr"], 171.49, 21.1), s, "Sync", cap_text="SYNC", sublabel="SYNC OFF", manual_ref="26")
    P.put("key_transport", f"{s}.cue", S(q["tr"], 190.17, 21.1), s, "Cue", cap_text="CUE", manual_ref="27")
    P.put(
        "key_transport",
        f"{s}.play",
        S(q["tr"], 211.81, 21.1),
        s,
        "Play / pause",
        cap_icon="play triangle and two pause bars",
        light=GREEN,
        sublabel="STUTTER",
        manual_ref="28",
    )
    rear = "#3b62ff" if n == 1 else "#f5a01c"
    for i, x in enumerate(q["pads"]):
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            S(x, 190.15, 23.7),
            s,
            ("Loop in", "Loop out", "Loop on / off", "Loop half / double")[i],
            photo_color=rear,
            manual_ref="29",
        )
        P.put(
            "pad",
            f"{s}.pad{i + 5}",
            S(x, 211.81, 23.7),
            s,
            f"Cue {i + 1}",
            cap_text=f"CUE {i + 1}",
            photo_color=RED,
            manual_ref="29",
        )
    for i, x in enumerate(q["pb"]):
        P.put(
            "key_small",
            f'{s}.pitch_bend_{("minus", "plus")[i]}',
            S(x, 19.7, 9.3),
            s,
            f'Pitch bend {("down", "up")[i]}',
            cap_text="−+"[i],
            group_label="PITCH BEND",
            manual_ref=str(13 + i),
        )
    P.put(
        "fader_cap",
        f"{s}.pitch",
        (
            S(q["pitch"], 109.16, 23.6).x,
            drw(
                q["py"] or 109.28, "TOP", "cap as drawn" if q["py"] else "middle of the scale; the drawing shows no cap here", 0.3
            ),
        ),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=q["pitch"], y0=54.9, y1=163.6, w=3.0),
        scale=dict(x0=round(q["pitch"] - 8.65, 1), x1=round(q["pitch"] + 9.55, 1), y0=59.6, y1=158.97, ticks=19, major_every=9),
        manual_ref="15",
    )
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for c, x, lx in ((1, 230.73, 248.63), (2, 318.27, 300.37)):
    for i, (y, t) in enumerate(((19.71, "TREBLE"), (44.59, "MID"), (69.46, "BASS"), (94.36, "FILTER"))):
        P.put(
            "knob",
            f"mixer.{t.lower()}_{c}",
            S(x, y, 13.6),
            "mixer",
            f"{t.title()}, channel {c}",
            label=None,
            sublabel=t,
            manual_ref=str(6 + i),
        )
    P.put(
        "key_cue_pfl",
        f"mixer.cue_{c}",
        S(x, 115.27, 9.1),
        "mixer",
        f"Headphone cue, channel {c}",
        cap_icon="headphones",
        manual_ref="10",
    )
    P.put(
        "key_small",
        f"mixer.load_{c}",
        S(lx, 44.62, 9.1),
        "mixer",
        f"Load to deck {c}",
        cap_text=str(c),
        sublabel="LOAD",
        manual_ref="5",
    )
    y = 167.5 if c == 1 else 146.4
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (drw(x, "TOP", "middle of the slot"), drw(y, "TOP", "cap as drawn")),
        "mixer",
        f"Channel fader {c}",
        type="channel_fader",
        slot=dict(x=x, y0=133.1, y1=185.0, w=3.0),
        scale=dict(x0=round(x - 11.9, 1), x1=round(x + 12, 1), y0=136.76, y1=181.4, ticks=10, major_every=9),
        manual_ref="11",
    )
P.put("browse_knob", "mixer.browse", S(274.22, 35.03, 21.0), "mixer", "Browse, press to open", sublabel="BROWSE", manual_ref="1")
for y, i, t, r in (
    (59.91, "master_gain", "MASTER GAIN", 2),
    (84.79, "cue_mix", "CUE MIX", 3),
    (109.57, "cue_gain", "CUE GAIN", 4),
):
    P.put("knob", f"mixer.{i}", S(274.21, y, 13.7), "mixer", t.capitalize(), sublabel=t, manual_ref=str(r))
P.put(
    "meter_lamps",
    "mixer.master_level",
    (drw(274.65, "TOP", "middle of both rows"), drw(160.8, "TOP", "middle lamp")),
    "mixer",
    "Master level",
    sublabel="MASTER",
    leds=dict(
        count=5,
        pitch=6.97,
        y0=146.87,
        columns=[270.19, 279.11],
        w=1.9,
        d=4.8,
        colors=["#ff2430", "#f59a1c", "#2fe06a", "#2fe06a", "#2fe06a"],
        shape="rect",
    ),
    manual_ref="30",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(285.9, "TOP", "cap as drawn"), drw(207.3, "TOP", "middle of the slot")),
    "mixer",
    "Crossfader",
    cap=dict(cap(), w=drw(8.7, "TOP", "cap outline"), d=drw(18.9, "TOP", "cap outline")),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=207.4, x0=248.7, x1=300.4, w=3.0),
    scale=dict(x0=252.1, x1=297.0, y0=198.2, y1=216.7, ticks=3, major_every=1),
    manual_ref="12",
)
# ---- placement: rear and front -------------------------------------------------------------------------------------------
zr = ren(15.0, "centre of the sockets", 0.3)
P.put(
    "rca",
    "rear.out_r",
    (drw(302.4, "TOP", "barrel seen from above"), zr),
    "rear",
    "Output, right",
    face="rear",
    label="OUTPUT",
    style="rca_red",
    manual_ref="rear 2",
)
P.put(
    "rca",
    "rear.out_l",
    (drw(288.45, "TOP", "barrel seen from above"), zr),
    "rear",
    "Output, left",
    face="rear",
    label="OUTPUT",
    style="rca_white",
    manual_ref="rear 2",
)
P.put(
    "usb_b",
    "rear.usb",
    (drw(254.6, "TOP", "socket seen from above"), ren(14.0, "centre", 0.3)),
    "rear",
    "USB",
    face="rear",
    label="USB",
    manual_ref="rear 1",
)
P.place(
    "rca_screw", "rear.rca_screw", drw(295.4, "TOP", "shape between the two sockets"), 0, ren(18.4, "centre", 0.3), face="rear"
)
zj = photo(
    22.6, "PLUSED", "centre above the desk; wall height 31.1 to 11 as the scale; the elevation of the guide gives 22.9", 0.5
)
P.put(
    "jack_635",
    "front.phones_635",
    (drw(20.0, "TOP+HERO", "ring from above and end of the printed bracket; solved picture 19.7", 0.4), zj),
    "front",
    "Headphones 6.35 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    (drw(37.2, "TOP+HERO", "ring from above and end of the printed bracket; solved picture 36.9", 0.4), zj),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "mic_knob",
    "front.mic_gain",
    (drw(506.95, "TOP", "knob from above", 0.4), zj),
    "front",
    "Microphone gain",
    face="front",
    manual_ref="front 3",
)
P.put(
    "jack_635",
    "front.mic",
    (drw(529.0, "TOP+HERO", "ring from above and the word MIC; solved picture 528.9", 0.4), zj),
    "front",
    "Microphone in",
    face="front",
    manual_ref="front 2",
)


# ---- printing ------------------------------------------------------------------------------------------------------------
def say(t, x0, y0, x1, y1, c=WHITE, **k):
    P.text(t, [x0, y0, x1, y1], "TOP", color=c, **k)


def line(pts, c=WHITE, w=0.5, **k):
    P.print(
        "printed_path" if len(pts) > 2 else "printed_line",
        [
            min(p[0] for p in pts) - w / 2,
            min(p[1] for p in pts) - w / 2,
            max(p[0] for p in pts) + w / 2,
            max(p[1] for p in pts) + w / 2,
        ],
        "TOP",
        points=pts,
        line_mm=w,
        color=c,
        **k,
    )


def frame(sh, r, w=0.5, c="#0b0b0c", **k):
    P.print("printed_frame", sh.rect, "TOP", corner_r=r, line_mm=w, color=c, **k)


for s, q in DK.items():
    L = s == "deck_left"
    dx = 0.0 if L else 326.33
    jx, jy = q["j"]
    say("MIN", 45.5 + dx, 5.0, 49.6 + dx, 6.9)
    say("MAX", 142.6 + dx, 5.0, 147.5 + dx, 7.0)
    P.print(
        "printed_lines",
        [round(52.0 + dx, 2), 3.3, round(141.1 + dx, 2), 8.7],
        "TOP",
        points=[
            [round(x + dx, 2), 5.97 - h / 2, round(x + dx, 2), 5.97 + h / 2]
            for x, h in ((52.46, 5.4), (74.47, 3.9), (96.5, 5.4), (118.53, 3.9), (140.54, 5.4))
        ],
        line_mm=0.95,
        color=WHITE,
        note="long ticks 1.0 wide, the two medium ones 0.7",
    )
    P.print(
        "printed_lines",
        [round(56.7 + dx, 2), 5.0, round(136.3 + dx, 2), 7.0],
        "TOP",
        points=[
            [round(x + dx, 2), 4.97, round(x + dx, 2), 6.97]
            for x in (
                57.03,
                61.28,
                65.54,
                69.79,
                79.04,
                83.3,
                87.55,
                91.8,
                101.08,
                105.33,
                109.59,
                113.84,
                123.09,
                127.35,
                131.6,
                135.86,
            )
        ],
        line_mm=0.7,
        color=WHITE,
    )
    line([[round(145.0 + dx, 2), 19.94], [round(160.8 + dx, 2), 19.94]], RED)
    line(
        [
            [round(174.3 + dx, 2), 19.94],
            [round(175.9 + dx, 2), 20.1],
            [round(177.3 + dx, 2), 21.6],
            [round(177.3 + dx, 2), 36.8],
            [round(175.9 + dx, 2), 38.3],
            [round(174.2 + dx, 2), 38.4],
        ],
        RED,
    )
    line([[round(55.47 + dx, 2), 30.2], [round(55.47 + dx, 2), 34.2]], RED)
    for a, b in ((63.8, 89.2), (102.6, 128.0), (141.4, 160.9)):
        line([[round(a + dx, 2), 38.36], [round(b + dx, 2), 38.36]], RED)
    say("BEATS", 163.1 + dx, 27.3, 171.9 + dx, 29.9)
    for x, a, b, t in (
        (q["fx"][0], 54.4, 58.8, "FX 1"),
        (q["fx"][1], 93.0, 99.2, "FX 2"),
        (q["fx"][2], 131.9, 138.0, "FX 3"),
        (q["fx"][3], 164.4, 170.8, "TAP"),
    ):
        say(
            t,
            round(x - (3.1 if t != "TAP" else 3.2), 2),
            36.8,
            round(x + (3.1 if t != "TAP" else 3.2), 2),
            39.6,
            RED,
            on=f'{s}.{t.lower().replace(" ", "")}',
        )
    for x in q["fx"][:3]:
        say("FX SELECT", round(x - 6.75, 2), 43.5, round(x + 6.75, 2), 45.8, RED)
    say("MODE", round(q["fx"][3] - 3.6, 2), 43.5, round(q["fx"][3] + 3.6, 2), 45.8, RED)
    say("WHEEL", round(q["wheel"] - 5.0, 2), 69.0, round(q["wheel"] + 5.0, 2), 71.6, RED, on=f"{s}.wheel")
    say("SHIFT", round(q["shift"] - 4.4, 2), 143.3, round(q["shift"] + 4.4, 2), 146.2, RED, on=f"{s}.shift")
    P.print(
        "recess_ring",
        S(q["shift"], 144.6, 25.8).rect,
        "TOP",
        dia=25.8,
        inner_dia=15.1,
        finish="very shallow round dish, same texture",
    )
    x0 = q["pb"][0] if L else 514.44
    say("PITCH", round(x0 - 0.2, 2), 11.4, round(x0 + 7.3, 2), 13.7)
    say("BEND", round(x0 + 8.6, 2), 11.4, round(x0 + 15.3, 2), 13.7)
    say("−", round(q["pb"][0] - 1.5, 2), 19.5, round(q["pb"][0] + 1.5, 2), 20.1, on=f"{s}.pitch_bend_minus", icon_like=True)
    say("+", round(q["pb"][1] - 1.5, 2), 18.2, round(q["pb"][1] + 1.5, 2), 21.2, on=f"{s}.pitch_bend_plus")
    px = q["pitch"]
    frame(S(px, 109.16, 23.6), 2.4, note="sunk field round the pitch slider, edge line 0.5")
    P.print(
        "printed_lines",
        [round(px - 8.7, 2), 59.2, round(px + 9.6, 2), 159.4],
        "TOP",
        points=[
            [round(px + a, 2), y, round(px + b, 2), y] for y in (59.6, 109.28, 158.97) for a, b in ((-8.65, -1.45), (1.45, 9.55))
        ],
        line_mm=0.7,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        [round(px - 7.7, 2), 64.9, round(px + 8.6, 2), 153.6],
        "TOP",
        points=[
            [round(px + a, 2), round(59.6 + 5.52 * i, 2), round(px + b, 2), round(59.6 + 5.52 * i, 2)]
            for i in range(1, 18)
            if i != 9
            for a, b in ((-7.65, -1.45), (1.45, 8.55))
        ],
        line_mm=0.3,
        color=WHITE,
    )
    a = 41.2 if L else 503.6
    say("−%", round(a + (0 if L else 0.1), 2), 58.8, round(a + 4.1, 2), 60.7)
    say("+%", a, 158.2, round(a + 4.2, 2), 160.0)
    C = [
        f["pts"]
        for f in T.F.values()
        if f.get("pts")
        and f.get("fill")
        and 1 < f["w"] < 40
        and f["h"] < 60
        and all(64.8 < math.hypot(p[0] - jx, p[1] - jy) < 68.6 for p in f["pts"])
        and any(lo < math.degrees(math.atan2(f["x"] - jx, jy - f["y"])) % 360 < hi for lo, hi in ((45, 135), (225, 315)))
    ]
    for low_ in (0, 1):
        O = [[[round(p[0], 2), round(p[1], 2)] for p in q] for q in C if (q[0][1] > jy) == bool(low_)]
        P.print(
            "printed_icon",
            [
                min(p[0] for q in O for p in q),
                min(p[1] for q in O for p in q),
                max(p[0] for q in O for p in q),
                max(p[1] for q in O for p in q),
            ],
            "TOP",
            icon="crescent that follows the jog, thick end cut into slanting bars",
            outlines=O,
            color=WHITE,
            note="radius 65.9 to 68.3; it runs over 38 degrees and thins out to a point",
        )
    P.brand(
        [round(jx + 0.9 - 19.4, 2), 90.4, round(jx + 0.9 + 19.4, 2), 129.2],
        "TOP",
        "round maker sign on the jog plate",
        level=11.4,
    )
    mx, my = q["mode"], q["my"]
    b = 51.1 if L else 491.9
    say("PAD", round(b + 1.2, 2), my - 2.7, round(b + 6.0, 2), my - 0.4)
    say("MODE", b, my + 0.45, round(b + 7.2, 2), my + 2.85)
    P.print(
        "printed_icon",
        [round(mx - 4.4, 2), my - 1.4, round(mx + 4.3, 2), my + 1.6],
        "TOP",
        icon="two rows of four boxes",
        on=f"{s}.pad_mode",
        color=RED,
        outlines=[
            [
                [round(mx + u, 2), round(my + v, 2)],
                [round(mx + u + 1.9, 2), round(my + v, 2)],
                [round(mx + u + 1.9, 2), round(my + v + 1.3, 2)],
                [round(mx + u, 2), round(my + v + 1.3, 2)],
            ]
            for u in (-4.42, -2.17, 0.06, 2.31)
            for v in (-1.38, 0.26)
        ],
    )
    pd = 0.0 if L else 326.4
    [
        say(t, round(a + pd, 2), 175.2, round(b + pd, 2), 177.6)
        for t, a, b in (
            ("MANUAL", 61.9, 72.8),
            ("LOOP", 73.9, 80.2),
            ("AUTO", 90.7, 97.5),
            ("LOOP", 98.7, 105.1),
            ("SAMPLER", 118.6, 130.9),
            ("IN", 62.1, 64.5),
            ("OUT", 89.2, 94.3),
            ("ON/OFF", 115.9, 124.8),
            ("1/2", 142.7, 147.1),
        )
        if False or t in ("MANUAL", "LOOP", "AUTO", "SAMPLER")
    ]
    [
        say(t, round(a + pd, 2), 199.3, round(b + pd, 2), 201.6, c)
        for t, a, b, c in (
            ("IN", 62.1, 64.5, WHITE),
            ("OUT", 89.2, 94.3, WHITE),
            ("ON/OFF", 115.9, 124.8, WHITE),
            ("1/2", 142.7, 147.1, WHITE),
            ("2x", 157.4, 160.5, RED),
        )
    ]
    for i, x in enumerate(q["pads"]):
        say(f"CUE {i + 1}", round(x - 8.85, 2), 214.5, round(x - 8.85 + 8.5, 2), 217.1, RED, on=f"{s}.pad{i + 5}")
    frame(
        S(jx + 0.02 if not L else 111.3, 200.98, 110.7),
        2.4,
        note="sunk field round the pads, double edge line, 1.5 mm wide together",
    )
    t = q["tr"]
    say("SYNC", round(t - 6.7, 2), 169.4, round(t + 6.8, 2), 173.7, RED, on=f"{s}.sync")
    say("CUE", round(t - 6.0, 2), 187.4, round(t + 6.1, 2), 193.0, RED, on=f"{s}.cue")
    P.print(
        "printed_icon",
        [round(t - 5.6, 2), 208.6, round(t + 5.8, 2), 215.0],
        "TOP",
        icon="play and pause",
        on=f"{s}.play",
        color=GREEN,
        outlines=[
            [[round(t - 5.55, 2), 208.6], [round(t - 1.1, 2), 211.8], [round(t - 5.55, 2), 215.0]],
            [[round(t + 1.4, 2), 208.75], [round(t + 3.1, 2), 208.75], [round(t + 3.1, 2), 214.85], [round(t + 1.4, 2), 214.85]],
            [[round(t + 4.1, 2), 208.75], [round(t + 5.8, 2), 208.75], [round(t + 5.8, 2), 214.85], [round(t + 4.1, 2), 214.85]],
        ],
    )
    say("SYNC OFF", round(t - 6.2, 2), 177.5, round(t + 6.4, 2), 179.8, RED)
    say("STUTTER", round(t - 5.8, 2), 220.8, round(t + 5.8, 2), 223.1, RED)
    P.print(
        "printed_icon",
        [round(t - 2.2, 2), 199.3, round(t + 2.3, 2), 201.5],
        "TOP",
        icon="back to start: bar and two triangles",
        color=RED,
        outlines=[
            [[round(t - 2.2, 2), 199.3], [round(t - 1.7, 2), 199.3], [round(t - 1.7, 2), 201.5], [round(t - 2.2, 2), 201.5]],
            [[round(t - 1.6, 2), 200.4], [round(t + 0.3, 2), 199.3], [round(t + 0.3, 2), 201.5]],
            [[round(t + 0.3, 2), 200.4], [round(t + 2.3, 2), 199.3], [round(t + 2.3, 2), 201.5]],
        ],
    )
# mixer print
P.print(
    "printed_fill",
    S(274.5, 102.34, 30.2).rect,
    "TOP",
    color="#060607",
    finish="mirror gloss",
    corner_r=0.2,
    note="gloss strip level with the top, a fine groove 0.25 mm wide round it",
)
frame(S(274.5, 102.34, 30.7), 0.2, 0.25)
for c, x in ((1, 230.7), (2, 318.27)):
    for y, a, b, t in (
        (19.71, "MIN", "MAX", "TREBLE"),
        (44.59, "MIN", "MAX", "MID"),
        (69.46, "MIN", "MAX", "BASS"),
        (94.36, "LOW", "HI", "FILTER"),
    ):
        u = {"TREBLE": 4.6, "MID": 2.4, "BASS": 3.3, "FILTER": 4.05}[t]
        v = round(y + 9.35 if t != "TREBLE" else 28.4, 2)
        say(t, round(x - u, 2), v, round(x + u + 0.1, 2), round(v + 2.3, 2))
        say(
            a,
            round(x - 8.45 if a == "MIN" else x - 9.4, 2),
            round(y + 6.65, 2),
            round(x - 4.8 if a == "MIN" else x - 5.7, 2),
            round(y + 8.3, 2),
        )
        say(
            b,
            round(x + 5.55 if b == "MAX" else x + 6.05, 2),
            round(y + 6.65, 2),
            round(x + 9.7 if b == "MAX" else x + 7.8, 2),
            round(y + 8.3, 2),
        )
        P.print(
            "printed_ticks",
            [round(x - 8, 2), round(y - 8, 2), round(x + 8, 2), round(y + 8, 2)],
            "TOP",
            centre=[x, y],
            r0=5.5 if False else 7.0,
            r1=8.0,
            marks=[[0, 0.7], [212, 0.5], [148, 1.0]],
            color=WHITE,
            note="marks at the end stops and in the middle",
        )
    say("1" if c == 1 else "2", round(x - 1.2, 2), 205.3, round(x + 1.2, 2), 209.5)
    P.print(
        "printed_frame", [round(x - 3.75, 2), 203.65, round(x + 3.75, 2), 211.15], "TOP", corner_r=1.0, line_mm=0.5, color=WHITE
    )
    P.print(
        "printed_lines",
        [round(x - 11.9, 2), 136.4, round(x + 12.0, 2), 181.8],
        "TOP",
        points=[
            [round(x + a, 2), y, round(x + b, 2), y] for y in (136.76, 146.69, 181.4) for a, b in ((-11.85, -1.5), (1.5, 12.0))
        ],
        line_mm=0.7,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        [round(x - 11.9, 2), 141.5, round(x + 12.0, 2), 176.7],
        "TOP",
        points=[
            [round(x + a, 2), round(y, 2), round(x + b, 2), round(y, 2)]
            for y in (141.73, 151.66, 156.62, 161.59, 166.55, 171.52, 176.48)
            for a, b in ((-11.85, -1.5), (1.5, 12.0))
        ],
        line_mm=0.4,
        color=WHITE,
    )
    lx = 248.63 if c == 1 else 300.37
    say("LOAD", round(lx - 3.45, 2), 50.5, round(lx + 3.55, 2), 53.1)
    say(str(c), round(lx - 1.0, 2), 42.6, round(lx + 1.0, 2), 46.6, on=f"mixer.load_{c}")
    line([[lx, 39.9], [lx, 36.95], [259.3 if c == 1 else 289.7, 36.95]], w=0.35)
    ph = min(
        (f for f in T.F.values() if abs(f["x"] - x) < 0.3 and abs(f["y"] - 115.23) < 0.3 and f["w"] < 5 and f.get("pts")),
        key=lambda f: abs(f["w"] - 4.79),
    )
    P.print(
        "printed_icon",
        [round(x - 2.4, 2), 113.0, round(x + 2.4, 2), 117.5],
        "TOP",
        icon="headphones",
        outlines=[[[round(u, 2), round(v, 2)] for u, v in ph["pts"]]],
        on=f"mixer.cue_{c}",
        color=RED,
    )
for t, *b in (
    ("BROWSE", 266.9, 46.7, 281.4, 49.8),
    ("MASTER", 262.6, 70.5, 274.2, 73.7),
    ("GAIN", 278.2, 70.5, 286.1, 73.6),
    ("CUE", 266.9, 94.7, 273.5, 97.8),
    ("MIX", 275.3, 94.7, 281.6, 97.7),
    ("CUE", 266.1, 119.4, 272.7, 122.5),
    ("GAIN", 274.3, 119.4, 282.2, 122.5),
    ("MASTER", 269.4, 180.3, 280.0, 182.6),
):
    say(t, *b)
for y, a, b in ((59.91, "MIN", "MAX"), (84.79, "CUE", "PGM"), (109.57, "MIN", "MAX")):
    say(a, 265.3, round(y + 7.7, 2), 268.9, round(y + 9.3, 2))
    say(b, 279.9, round(y + 7.7, 2), 284.0, round(y + 9.3, 2))
    P.print(
        "printed_ticks",
        [266, round(y - 8.4, 2), 282.4, round(y + 8.4, 2)],
        "TOP",
        centre=[274.21, y],
        r0=7.0,
        r1=8.4,
        marks=[[212, 0.6], [148, 1.0]],
        color=WHITE,
    )
P.brand([243.9, 5.4, 307.0, 16.3], "TOP", "maker logo")
P.brand([262.5, 132.1, 284.4, 139.8], "TOP", "short model name in thin letters, first two white, the rest red and white")
frame(S(274.5, 207.3, 73.4), 2.4, note="sunk field round the crossfader, edge line 0.5")
P.print(
    "printed_lines",
    [251.8, 198.1, 297.3, 216.8],
    "TOP",
    points=[[x, a, x, b] for x in (252.1, 297.0) for a, b in ((198.2, 205.8), (208.9, 216.7))],
    line_mm=0.55,
    color=WHITE,
)
P.print(
    "printed_lines",
    [273.9, 198.1, 275.1, 216.8],
    "TOP",
    points=[[274.5, a, 274.5, b] for a, b in ((198.2, 205.8), (208.9, 216.7))],
    line_mm=1.2,
    color=WHITE,
)
line([[20.2, 228.0], [20.2, 225.3], [20.9, 224.6], [25.0, 224.6]], w=0.5)
line([[32.9, 224.6], [37.0, 224.6], [37.7, 225.3], [37.7, 228.0]], w=0.5)
P.print("printed_icon", [27.6, 222.7, 31.9, 226.7], "TOP", icon="headphones", color=WHITE)
say("MIC", 500.4, 222.9, 505.6, 225.5)
say("GAIN", 506.9, 222.9, 513.5, 225.5)
say("MIC", 526.5, 222.9, 531.7, 225.5)
P.brand([499.5, 209.0, 534.6, 217.0], "FLAT", "software partner logo, right deck")
P.print("printed_text", [291.0, 22.0, 299.7, 24.0], "PLREAR", face="rear", text="OUTPUT", size_mm=2.0, color=WHITE)
P.print("printed_text", [252.4, 21.9, 256.8, 24.0], "PLREAR", face="rear", text="USB", size_mm=2.1, color=WHITE)
P.print(
    "printed_frame",
    [237, 6, 311, 25],
    "N7",
    face="rear",
    line_mm=0.15,
    corner_r=1.5,
    color="#0e0e0f",
    note="outline of a flush field round the sockets, hardly visible",
)
P.brand([70.3, 13.1, 150.4, 26.7], "REAR", "maker logo", face="rear")
P.brand([400.5, 13.1, 480.7, 26.7], "REAR", "maker logo", face="rear")
P.brand([241.4, 13.0, 311.8, 26.4], "HERO", "maker logo in the middle of the front", face="front")
P.brand([65.6, 7.0, 164.5, 24.8], "N11", "large maker logo on the left end, read off the end wall laid flat", face="left")

# ---- spares ---------------------------------------------------------------------------------------------------------------
IP = "https://instrumentalparts.com/shop-by-brand/numark-spare-parts/all-numark-units-spare-parts/numark-mixtrack-pro-3-spare-parts/"
for part, no, key_, shows in (
    ("fader_cap", "PT11106163", "CAPSHOP", "fader cap, white line on both short ends"),
    ("knob", "PT11106603", "KNOBSHOP", "knob of TREBLE, MID, BASS, FILTER, MASTER GAIN, CUE MIX and CUE GAIN"),
    ("jog_rim", "PT111079001", "JOGSHOP", "jog wheel from below: facets, white toothed ring under the rim"),
    ("fader_cap", "VRS10304525", "POTSHOP", "the slider under the channel and pitch caps: lever and slot"),
):
    P.spare(part, no, P.src[key_]["url"], IP, shows)
P.gaps = [
    "No service manual or inside picture of this unit was found; a shop shows its main board (TWPC14C03001) and sliders on their own.",
    "No straight picture of the left or right end was found: both end walls are plain; the left one carries the maker logo (N11). The right end wall is not on any picture found.",
    "Heights and the underside were read on the 3000 px rear render and the used photos of the Mixtrack Platinum, which has the same case, knobs, fader caps and wheel body; the drawings of both units match to 0.2 mm.",
    "The depth of the touch strip frame, of the SHIFT dish and of the 22 screw wells is not visible.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller in satin black with silver jog wheels in a red lit ring and silver CUE and PLAY keys.",
    start_from="The Mixtrack Platinum and Mixtrack 3 builds: same case, knobs, caps, keys and pads.",
    new_shapes=[
        "Silver jog wheel with 22 flat facets, narrow notches between them and a spun metal plate.",
        "Translucent keys and pads: milky rim, black printed top.",
        "Tall fin-shaped fader caps with a white line on both short ends.",
        "Long touch strip in a sunk frame with sloping sides.",
        "Case that rests on two end blocks and a middle block; rear apron with S-curves.",
    ],
)
P.play = [
    "FX 1-3: effects on or off; the touch strip bends the effect; BEATS and TAP set its timing.",
    "WHEEL: switches the jog between scratching and nudging.",
    "Jog: plate scratches, rim nudges.",
    "SYNC, CUE, PLAY: transport. SHIFT: second function in red print.",
    "PAD MODE changes what the four rear pads do: manual loop, auto loop, sampler; CUE 1-4 are the hot cues.",
    "PITCH slider with PITCH BEND keys: tempo.",
    "TREBLE, MID, BASS, FILTER, channel fader for each channel; crossfader between them.",
    "BROWSE turns through the library; LOAD 1 and 2 put a track on a deck.",
]
R = P.raw
for k, f in (
    ("HERO", "hero"),
    ("TOPANGLE", "topangle"),
    ("ANGLE", "angle"),
    ("FRONT", "front"),
    ("REVERSE", "reverse"),
    ("REAR", "rear"),
):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
