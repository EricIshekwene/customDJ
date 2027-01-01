"""Numark Mixtrack Platinum packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)
The same case is used for the Mixtrack Pro 3 and the Mixtrack 3; their packets are made by sister scripts."""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "numark-mixtrack-platinum"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/MixtrackPlatinum-UserGuide-v1.1.pdf"
P.source("TOP", MAN, page=7, title="User guide p.7: top view drawing with the cables", tag="drw", tol=0.3)
P.source("GTOP", MAN, page=4, title="User guide p.4: top view with the numbered controls")
P.source("PLFRONT", MAN, page=5, title="User guide p.5: front and rear elevation, display drawing")
P.source("PLSPEC", MAN, page=27, title="User guide p.27: specifications")
for k, f, t in (
    (
        "ANGLE",
        "numark_MixtrackPlatinum_angle_3000x1875_web.jpg",
        "Maker picture, three-quarter view from the front left, 3000 px",
    ),
    ("ORTHO", "numark_MixtrackPlatinum_ortho_3000x1875_web.jpg", "Maker picture, straight from above, 3000 px"),
    ("PLREAR", "numark_MixtrackPlatinum_rear_3000x1875_web.jpg", "Maker picture, rear at desk level, 3000 px"),
    (
        "DET1",
        "numark_MixtrackPlatinum_detail1_3000x1875_web.jpg",
        "Maker photo: right jog wheel and its display close up, 3000 px",
    ),
    ("DET2", "numark_MixtrackPlatinum_detail2_3000x1875_web.jpg", "Maker photo: right deck from the side, 3000 px"),
    ("PLATTER", "djworx_Numark-MixTrack-Platinum-Platter-Detail.png", "Review page: jog wheel with the display lit, 2048 px"),
    ("HERO", "djworx_Mixtrack-Platinum-hero.jpg", "Review page, three-quarter view, 2048 px"),
    ("FLAT", "sera_numark-mixtrack-platinum-top-down-flat-xl.jpg", "Serato hardware page, straight from above, 1800 px"),
    ("TOPANGLE", "sera_numark-mixtrack-platinum-top-angle-down-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("REAR", "sera_numark-mixtrack-platinum-reverse-xl.jpg", "Serato hardware page, rear, 1800 px"),
    ("UTOP", "imageflux_IMG_20240817_103007.jpg", "Used unit from above"),
    ("UDECK", "imageflux_IMG_20240817_103015.jpg", "Used unit: left deck from above, lamps off"),
    ("UMIX", "imageflux_IMG_20240817_103017.jpg", "Used unit: mixer from above"),
    ("UDECK2", "imageflux_IMG_20240817_103019.jpg", "Used unit: right deck from above"),
    ("PLUSED", "imageflux_IMG_20240817_103024.jpg", "Used unit: front at desk level"),
    ("UREAR", "imageflux_IMG_20240817_103045.jpg", "Used unit: rear sockets close up"),
    ("PLUNDER", "imageflux_IMG_20240817_103054.jpg", "Used unit: the underside straight on"),
    ("ULABEL", "imageflux_IMG_20240817_103056.jpg", "Used unit: rating label"),
):
    P.source(k, f, title=t)
# the Mixtrack Pro 3 has the same case, keys, knobs, caps and wheel body: its finer drawing and its close-ups are used for shapes
P.source(
    "P3TOP",
    url="https://www.numark.com/images/product_downloads/MixtrackPro3-UserGuide-v1.1.pdf",
    page=4,
    title="Sister unit in the same case (Mixtrack Pro 3): user guide p.4, finer top view drawing of the same parts",
    kind="manual",
    tag="drw",
    tol=0.3,
)
for k, u, t in (
    (
        "R1",
        "https://djworx.com/wp-content/uploads/2015/07/mixtrack-pro-3-review-1.jpg",
        "Review photo: PAD MODE key close up, 2048 px",
    ),
    (
        "R2",
        "https://djworx.com/wp-content/uploads/2015/07/mixtrack-pro-3-review-2.jpg",
        "Review photo: headphone jacks at the front left corner, 2048 px",
    ),
    (
        "R3",
        "https://djworx.com/wp-content/uploads/2015/07/mixtrack-pro-3-review-3.jpg",
        "Review photo: gloss strip and level lamps close up, 2048 px",
    ),
    (
        "N2",
        "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-2.jpg",
        "Review photo: pitch slider and its scale, 2048 px",
    ),
    (
        "N3",
        "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-3.jpg",
        "Review photo: jog wheel at an angle, 2048 px",
    ),
    (
        "N4",
        "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-4.jpg",
        "Review photo: MIC GAIN knob and MIC jack, 2048 px",
    ),
    ("N5", "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-5.jpg", "Review photo: right deck, 2048 px"),
    (
        "N6",
        "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-6.jpg",
        "Review photo: mixer from the front, 2048 px",
    ),
    ("N7", "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-7.jpg", "Review photo: rear panel, 2048 px"),
    (
        "N8",
        "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-8.jpg",
        "Review photo: touch strip and FX keys, 2048 px",
    ),
    (
        "N9",
        "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-9.jpg",
        "Review photo: pads and PLAY key, 2048 px",
    ),
    ("N11", "https://djworx.com/wp-content/uploads/2015/07/numark-mixtrack-pro-3-11.jpg", "Review photo: left end, 2048 px"),
    (
        "UNDER3",
        "https://images.marktplaats.com/api/v1/hz-mp-pro-listing/images/65409a23-a102-4ac5-8fc7-d0670042cdb5?rule=ecg_mp_eps$_87.jpg",
        "Used unit: the whole underside",
    ),
    (
        "CAPSHOP",
        "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/358962/116295/PT11106163__28116.1651762357.jpg",
        "Spare part PT11106163, fader cap",
    ),
    (
        "KNOBSHOP",
        "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/364270/109298/knob-eq-flter-master-gain-cue-mix-gain-numark-1__08781.1544684611.jpg",
        "Spare part PT11106603, knob",
    ),
    (
        "JOGSHOP",
        "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/379867/113639/PT111079001__76480.1550652727.jpg",
        "Spare part PT111079001, jog wheel",
    ),
    (
        "POTSHOP",
        "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/379791/111960/channel-pitch-slide-pot-2__64566.1544686568.jpg",
        "Spare part VRS10304525, slide potentiometer",
    ),
):
    P.source(k, url=u, title="Sister unit in the same case (Mixtrack Pro 3): " + t, kind="photo")
T = P.drawing("work/top.json", "TOP")
T3 = P.drawing("work/pro3-top.json", "P3TOP")


def S(x, y, w, tol=0.7):
    """the drawn shape centred at x, y that is w wide: on this unit's own drawing, else on the finer one of the Mixtrack Pro 3"""
    for D_, lim in ((T, 0.12), (T3, 0.4)):
        L = [
            f
            for f in D_.F.values()
            if abs(f["x"] - x) < tol and abs(f["y"] - y) < tol and abs(f["w"] - w) < lim and f["kind"] not in ("line", "open")
        ]
        if L:
            return D_[min(L, key=lambda f: abs(f["w"] - w) + 0.3 * math.hypot(f["x"] - x, f["y"] - y))["id"]]
    raise SystemExit(f"no shape {w} wide at {x},{y}")


ren = lambda v, how, tol=0.3: photo(v, "PLREAR", how + " (4.95 px a mm, corrected for the depth)", tol)
und = lambda v, how, tol=0.8: photo(v, "PLUNDER", how, tol)
ZB = 1.4  # lowest level of the case above the desk; the feet reach 1.5 mm further down than the end blocks
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(549.0, "PLSPEC", "549 mm", 0.5), drw(231.1, "TOP", "case outline without sockets and MIC GAIN knob", 0.5)
H, FOOT = ren(31.15, "top face above the desk; the front and rear elevations give 31.1", 0.4), ren(
    1.5, "rubber below the end blocks"
)
P.identity = dict(
    brand="Numark",
    model="Mixtrack Platinum",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2016, "PLSPEC", "guide of 2016"),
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
        width_mm=pub(549, "PLSPEC"),
        depth_mm=pub(241, "PLSPEC", "with sockets and MIC GAIN knob"),
        height_mm=pub(51, "PLSPEC", "with knobs"),
        weight_kg=pub(2.2, "PLSPEC"),
    ),
    measured=dict(
        overall_depth_mm=drw(243.4, "P3TOP", "RCA sockets to the MIC GAIN knob, y -5.6 to 237.8"),
        overall_height_mm=ren(50.0, "desk to the top of the browse knob", 0.6),
        seam_z_mm=ren(10.3, "joint between the upper shell and the bottom", 0.5),
    ),
    feet=dict(
        count=6,
        size_mm=[27.0, 26.6],
        centres_mm=[list(q) for q in FEET],
        note="six flat square rubber pads, read off a straight photo of the underside of a used unit",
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
        dict(id="deck_left", x=[2.7, 200.6], finish="satin black, fine leather-like texture"),
        dict(id="mixer", x=[201.05, 347.95], finish="the same, with a gloss black strip in the middle"),
        dict(id="deck_right", x=[348.4, 546.3], finish="satin black, fine texture"),
    ],
    seams=[dict(x=200.83, y0=2.7, y1=227.8), dict(x=348.17, y0=2.7, y1=227.8)],
)
P.materials = [
    dict(
        part="case",
        material="ABS (est)",
        finish="satin black, fine leather-like texture on top and walls",
        color="#17181a",
        src="UDECK+ANGLE",
    ),
    dict(
        part="centre strip", material="gloss film or acrylic (est)", finish="mirror gloss black", color="#060607", src="UMIX+R3"
    ),
    dict(
        part="jog wheel",
        material="plastic, metallic silver paint; black plate with fine grooves like a record; clear window over the display",
        finish="satin silver, black plate satin",
        color="#b4b6bb",
        src="DET1",
    ),
]
P.specs = dict(
    power="USB bus",
    audio_out="RCA pair, 6.35 mm and 3.5 mm headphones",
    jog="touch sensitive, not motorised, with a round display in the middle",
    pads="8 a deck",
    weight_kg=2.2,
)
P.io = [
    dict(panel="rear", what="OUTPUT, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
    dict(panel="front", what="MIC, 6.35 mm", count=1),
    dict(panel="front", what="MIC GAIN knob", count=1),
]
P.check("width on the straight-on picture of the maker at 4.954 px a mm (2720 px)", 2720 / 4.954, 549, "ORTHO", 1.0)
P.check("overall depth on the drawing against the guide", 243.4, 241, "PLSPEC", 3)
P.check("RCA pitch on the drawing against the usual 14 mm", 302.35 - 288.45, 14.0, "P3TOP", 1.5)
P.check("overall height, desk to knob top", 50.0, 51, "PLSPEC", 2.5)
P.check("jog display ring on the drawing against the maker picture", S(111.24, 109.32, 59.84).w, 59.1, "ORTHO", 1.5)
P.check("filter knob centre, drawing against picture", S(200.82, 19.9, 17.8).x, 200.6, "ORTHO", 0.7)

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
        rim_w=drw(2.75, "TOP", "edge to the groove", 0.2),
        pocket_w=drw(543.5, "TOP", "groove round the top, x 2.73 to 546.23"),
        pocket_d=drw(227.1, "TOP", "groove round the top"),
        pocket_depth=est(2.0, "as deep as the top plates are drawn thick", 0.7),
        apron_x0=ren(208, "flat lower edge at the rear", 1.5),
        apron_x1=ren(341, "flat lower edge at the rear", 1.5),
        apron_z=ren(1.4, "lower edge at the rear"),
        jack_plate_x0=photo(10.7, "R2", "fine joint line left of the big jack, same case", 0.8),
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
        ("PLREAR", "rear wall, apron and joint line"),
        ("R2", "front left corner"),
        ("N4", "front right corner"),
        ("N11", "left end"),
        ("PLUSED", "front wall"),
        ("REAR", "rear wall"),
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
        dict(w=w, d=drw(225.1, "TOP", "plate outline, y 2.74 to 227.82"), h=est(2.0, "usual wall of a moulded top", 0.7)),
        dims=dict(
            corner_r=drw(2.4, "TOP", "plate corners"), gap_w=drw(0.5, "TOP", "groove between two plates", 0.15), x0=x0, x1=x1
        ),
        look=dict(type="plate"),
        material="ABS (est)",
        colour=colour,
        finish="satin black, fine leather-like texture, white, red and grey print",
        detail=["The top looks like one moulding; fine grooves split it into deck, mixer, deck."],
        refs=refs,
        build=["Flat plate, groove 0.5 mm all round.", "One opening for every control, see assembly.json."],
        unknown=["true thickness"],
    )


deck_plate(
    "top_left",
    "Top, left deck",
    drw(197.1, "TOP", "x 3.5 to 200.6"),
    drw(3.5, "TOP"),
    drw(200.6, "TOP"),
    "#1a1b1d",
    [
        ("TOP", "outline and openings"),
        ("ORTHO", "left deck"),
        ("UDECK", "left deck of a used unit"),
        ("ANGLE", "texture of the top"),
    ],
)
deck_plate(
    "top_mixer",
    "Top, mixer",
    drw(146.9, "TOP", "x 201.05 to 347.95"),
    drw(201.05, "TOP"),
    drw(347.95, "TOP"),
    "#1a1b1d",
    [
        ("TOP", "outline and openings"),
        ("ORTHO", "mixer; the joint runs through the middle of both FILTER knobs"),
        ("UMIX", "mixer of a used unit"),
    ],
)
deck_plate(
    "top_right",
    "Top, right deck",
    drw(197.1, "TOP", "x 348.4 to 545.5"),
    drw(348.4, "TOP"),
    drw(545.5, "TOP"),
    "#1a1b1d",
    [("TOP", "outline and openings"), ("ORTHO", "right deck"), ("UDECK2", "right deck of a used unit")],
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
        ("PLUNDER", "underside straight on"),
        ("ULABEL", "label and raised lettering"),
        ("UNDER3", "the same underside at an angle"),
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
    refs=[("PLUNDER", "six pads"), ("UNDER3", "the same six pads")],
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
    refs=[("PLUNDER", "22 wells"), ("UNDER3", "the same wells")],
    build=["Pan head with a cross recess, deep in its well."],
    unknown=["head size: it stays in the dark on every photo"],
)
P.place("upper_shell", "case", XC, YC, ZB)
P.place("bottom", "bottom", XC, YC, ZB, parent="case")
for i, x in (("top_left", 102.05), ("top_mixer", 274.5), ("top_right", 446.95)):
    P.place(i, i, drw(x, "TOP", "plate outline"), drw(115.28, "TOP", "plate outline"), float(H) - 2.0, parent="case")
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
            {("gap_dia" if k_ == "opening_dia" and id == "filter_knob" else k_): v_ for k_, v_ in kd().items()},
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
        ("PLREAR", "side outline"),
        ("TOP", "plan"),
        ("UREAR", "knobs from behind"),
        ("N6", "the same knobs from the front"),
        ("KNOBSHOP", "the spare knob on its own"),
    ],
)
knob(
    "filter_knob",
    "FILTER knob: the same knob, standing in its own dish",
    True,
    refs=[("ORTHO", "knob in its dish"), ("PLREAR", "side outline"), ("KNOBSHOP", "the spare knob on its own")],
)
knob(
    "beats_knob",
    "BEATS knob, endless, no line",
    False,
    refs=[
        ("PLREAR", "side outline"),
        ("TOP", "plan"),
        ("ORTHO", "BEATS knob beside the strip"),
        ("N8", "the same knob close up"),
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
    refs=[
        ("PLREAR", "side outline"),
        ("TOP", "plan with 18 flutes"),
        ("UREAR", "from behind"),
        ("N6", "the same knob from the front"),
    ],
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
    body_c="#aab2ba",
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
OFF = "Off, the rim is milky grey-white with a blue tone, the letters dark grey."
low = lambda h, how="seen from behind", tol=0.4: ren(h, how, tol)
key(
    "key_fx",
    "Framed key (FX 1-3, TAP, WHEEL, PAD MODE)",
    S(57.12, 38.11, 13.2),
    S(57.12, 38.11, 12.2),
    S(57.12, 38.11, 10.3),
    low(1.5),
    RED,
    RED,
    [
        ("TOP", "plan"),
        ("DET1", "WHEEL, PAD MODE and FX keys close up"),
        ("UDECK", "keys when off"),
        ("R1", "PAD MODE key straight on, off and lit"),
        ("PLREAR", "height"),
    ],
    detail=[OFF, "PAD MODE carries a sign of two rows of four small boxes in place of letters."],
)
key(
    "pad",
    "Performance pad",
    S(71.05, 190.15, 23.7),
    Shape(dict(w=22.4, h=14.9), "TOP", "drw", 0.3, "pad edge"),
    S(71.05, 190.15, 20.6),
    photo(2.1, "N9", "the same pads on the Mixtrack Pro 3, there 1.9 and 2.4 on its solved three-quarter picture", 0.4),
    "#1fa8ee",
    "#1fa8ee",
    [
        ("TOP", "plan"),
        ("DET1", "pads close up, off and lit"),
        ("UDECK", "pads when off"),
        ("ANGLE", "side of the pads"),
        ("TOPANGLE", "height"),
    ],
    body_c="#b9c1c9",
    kind="pad",
    look=dict(type="performance_pad", style="framed pad_rgb"),
    r=1.6,
    detail=[
        "Rear row lights light blue (manual loop, auto loop, sampler); front row CUE 1 to 4 lights red.",
        "Off, the rim is milky white.",
    ],
)
key(
    "key_sync",
    "SYNC key, silver",
    S(184.96, 171.49, 21.1),
    S(184.96, 171.49, 20.2),
    S(184.96, 171.49, 18.4),
    photo(2.0, "N5", "the same keys on the Mixtrack Pro 3, there 1.7, 2.1 and 2.5 on its solved three-quarter picture", 0.5),
    RED,
    RED,
    [("TOP", "plan"), ("DET1", "SYNC key close up"), ("UDECK", "keys when off"), ("N5", "three silver keys")],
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
    photo(2.0, "N5", "the same keys on the Mixtrack Pro 3, there 1.7, 2.1 and 2.5 on its solved three-quarter picture", 0.5),
    RED,
    RED,
    [("TOP", "plan"), ("ORTHO", "keys lit"), ("UDECK", "CUE key when off"), ("N9", "PLAY key close up")],
    body_c="#c3c5c7",
    style="lit_text grey",
    look=dict(cap_color="#c3c5c7"),
    metal=True,
    finish="satin silver; CUE in red, play and pause in green",
    detail=["A clear edge band 1 mm wide runs round the silver top."],
)


def round_key(id, name, hole, dia, top, h, colour, lit, refs, z=None, hole_name="opening_dia", **k):
    g = dict(colour=lit, where=k.pop("where", "rim and lettering")) if lit else None
    P.part(
        id,
        name,
        "button",
        dict(dia=dia, h=h),
        dims=dict({hole_name: hole}, top_dia=top, **k.pop("dims", {})),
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


DKH = photo(1.6, "DET1", "side of the key seen at 25 degrees: 4 mm down to the near edge of the dish", 0.8)
round_key(
    "key_deck",
    "DECK 3 / DECK 4 key in a deep dish",
    drw(15.4, "TOP", "key and a gap of 0.25 mm all round", 0.4),
    S(184.92, 70.07, 14.89).w,
    S(184.87, 70.0, 12.47).w,
    DKH,
    "#aab2ba",
    RED,
    [
        ("TOP", "plan with the dish"),
        ("DET1", "key in its dish at an angle, lamp off"),
        ("ORTHO", "key lit"),
        ("UDECK", "key from above, lamp off"),
    ],
    dims=dict(
        dish_dia=S(184.9, 70.07, 23.91).w,
        dish_floor_dia=S(184.89, 70.1, 22.86).w,
        dish_depth=est(2.0, "the near edge of the dish just hides the foot of the key at 25 degrees", 0.8),
    ),
    hole_name="gap_dia",
    finish="black print, letters light up orange-red",
    unknown=["exact depth of the dish"],
    z=[
        dict(
            rz=[[7.45, -3.5], [7.45, float(DKH) - 0.9], [7.1, float(DKH) - 0.3], [6.25, float(DKH) - 0.07]],
            colour="#aab2ba",
            glow=0.25,
        ),
        dict(cyl=[12.35, 0.06], at=[0, 0, float(DKH) - 0.08], colour="#101012"),
    ],
)
P.part(
    "key_dish",
    "Dish round the DECK key",
    "bezel",
    dict(dia=S(184.9, 70.07, 23.91).w, h=est(2.0, "the near edge of the dish just hides the foot of the key at 25 degrees", 0.8)),
    dims=dict(opening_dia=S(184.9, 70.07, 23.91).w, floor_dia=S(184.89, 70.1, 22.86).w, line_dia=S(184.89, 70.08, 18.86).w),
    profile=dict(
        kind="solids",
        c="photo",
        src="DET1",
        tol=0.8,
        what="h counts from the floor of the dish",
        solids=[dict(rz=[[7.7, -0.8], [7.7, 0], [9.43, 0.05], [11.3, 1.5], [11.95, 2.0], [11.95, -0.8], [7.7, -0.8]])],
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#17181a",
    finish="satin black",
    refs=[("DET1", "dish at an angle"), ("ORTHO", "dish from above"), ("TOP", "circles 23.9, 22.9 and 18.9")],
    build=["Round dish 2 mm deep with a sloping wall, a fine line 18.9 mm wide on the floor."],
    unknown=["depth"],
)
round_key(
    "key_cue_pfl",
    "Headphone cue key",
    S(230.64, 115.27, 9.1).w,
    S(230.64, 115.27, 7.7).w + 0.4,
    S(230.64, 115.27, 7.2).w,
    low(1.6),
    "#aab2ba",
    RED,
    [("TOP", "plan"), ("ORTHO", "both keys lit"), ("UMIX", "keys when off")],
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
    [("TOP", "plan"), ("ORTHO", "PITCH BEND and LOAD keys"), ("UDECK", "PITCH BEND keys"), ("N7", "LOAD keys from behind")],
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
    [
        ("TOP", "plan with the dish"),
        ("DET1", "SHIFT key in its dish"),
        ("ORTHO", "from above"),
        ("UDECK", "used unit"),
        ("PLREAR", "height"),
    ],
    z=black(14.2, 12.2, 1.6)[:0] + [dict(rz=[[7.1, -1.5], [7.1, 1.0], [6.7, 1.45], [6.1, 1.6]], colour="#c9cbcc", metal=True)],
    dims=dict(dish_dia=S(184.9, 144.59, 25.59).w, dish_inner_dia=S(184.92, 144.62, 22.51).w),
    look=dict(cap_color="#c9cbcc"),
    where="white, the whole key; letters red",
    material="plastic with a metal-look coat",
    finish="satin silver, red letters",
    unknown=["depth of the dish: it looks shallower than 1 mm"],
)

# jog wheel
JR = lambda r, z: [r, z]
RIM = [[58.2, 0.5], [58.2, 1.3], [52.6, 10.6], [51.6, 11.3], [49.0, 11.4], [48.8, 11.0], [48.8, 9.0], [0, 9.0]]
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
        recess_dia=S(111.25, 109.34, 118.12).w,
        hub_dia=S(111.24, 109.32, 59.84).w,
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        top_finish="metal",
        top_color="#141415",
        rim_color="#aeb0b8",
        hub_color="#060607",
        scallops=22,
        scallop_len_mm=12.4,
    ),
    dims=dict(
        gap_dia=S(111.25, 109.34, 118.12).w,
        facet_count=drw(22, "TOP", "facets counted: one every 16.36 degrees", 0),
        facet_w=drw(12.4, "TOP", "wide facet seen from above", 0.4),
        notch_w=drw(4.9, "TOP", "notch between two facets, seen from above", 0.4),
        first_notch_deg=drw(8.1, "TOP", "from +x toward the player", 0.5),
        notch_depth=photo(1.0, "N3", "against the facet width", 0.4),
        plate_dia=S(111.26, 109.32, 97.58).w,
        rim_line_dia=S(111.24, 109.32, 103.73).w,
        gap_under_rim=photo(0.5, "N3", "dark line under the rim", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="PLREAR+TOP",
        tol=0.5,
        solids=[dict(rz=RIM)] + notch + [dict(cyl=[59.9, 8], at=[0, 0, 7.3], cut=True)],
    ),
    material="plastic, metallic silver paint",
    colour="#aeb0b8",
    finish="satin silver, fine sparkle; bright bevels beside each notch",
    detail=[
        "The side leans in by 31 degrees. 22 flat facets stand about 1 mm proud; the notches between them run from the top edge to the bottom and make the top edge look toothed from above.",
        "It turns inside a black ring that does not light.",
        "A flat silver band 2.5 to 5 mm wide runs round the black plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="metal plate senses the hand"),
    refs=[
        ("DET1", "whole wheel close up"),
        ("TOP", "plan with 22 facets"),
        ("PLREAR", "side outline"),
        ("UDECK", "wheel from above"),
        ("N2", "the same facets and notches"),
        ("JOGSHOP", "the spare wheel on its own"),
    ],
    build=[
        "Revolve the outline.",
        "Cut 22 leaning notches 4.9 mm wide, 1 mm deep, small bevel.",
        "Lay the black plate, the window and the display into the top.",
    ],
    unknown=["how deep it goes below the panel"],
)
LCD = lambda v, how, tol=0.4: photo(v, "ORTHO", how + ", 4.954 px a mm", tol)
P.part(
    "jog_plate",
    "Jog plate, black with fine grooves",
    "jog",
    dict(dia=S(111.26, 109.32, 97.58).w, h=est(2.0, "plate and its carrier; only the top is seen", 0.8)),
    dims=dict(hole_dia=S(111.24, 109.32, 59.84).w),
    look=dict(type="jog_plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[dict(rz=[[29.95, 0], [48.75, 0], [48.75, 1.95], [48.65, 2.05], [29.95, 2.05], [29.95, 0]])],
    ),
    material="metal or plastic, black (est)",
    colour="#131314",
    finish="satin black, spun grooves in circles like a record, soft fan-shaped highlights",
    refs=[
        ("DET1", "plate at an angle"),
        ("UDECK", "plate from above"),
        ("ORTHO", "plate from above"),
        ("TOP", "circles 97.6 and 59.8"),
    ],
    build=["Flat ring, radial anisotropic finish.", "The window sits in its middle, level, with a hair-fine joint."],
    unknown=["thickness", "whether it is metal"],
)
P.part(
    "jog_window",
    "Window over the display: gloss sheet with a black printed border",
    "lens",
    dict(dia=S(111.24, 109.32, 59.84).w, h=est(1.2, "thickness of the sheet; the display lies 2.5 mm under its face", 0.5)),
    dims=dict(
        clear_dia=photo(47.2, "UDECK", "clear middle against the 97.6 mm plate, 472 of 977 px", 0.6),
        border_w=photo(6.3, "UDECK", "black border", 0.5),
    ),
    look=dict(type="lens"),
    profile=dict(
        kind="solids",
        c="photo",
        src="UDECK",
        tol=0.5,
        solids=[dict(rz=[[23.6, 0], [29.8, 0], [29.8, 1.2], [23.6, 1.2], [23.6, 0]])],
    ),
    material="clear acrylic, border printed black from behind (est)",
    colour="#060607",
    finish="mirror gloss",
    detail=["One clear sheet closes the whole 59.8 mm circle: over the middle draw it as glass 1.3 mm above the display."],
    refs=[
        ("UDECK", "reflection runs over border and window"),
        ("PLATTER", "window at an angle, display below it"),
        ("TOP", "circle 59.8"),
    ],
    build=["Clear disc; black border 6.3 mm wide seen through it.", "Display 2.5 mm below its face."],
    unknown=["thickness"],
)
P.part(
    "jog_display",
    "Round display in the jog wheel",
    "display",
    dict(dia=photo(47.2, "UDECK", "visible through the window", 0.6), h=est(0.8, "thin glass", 0.4)),
    dims=dict(
        ring_outer_dia=LCD(45.2, "red ring outside"),
        ring_inner_dia=LCD(36.3, "red ring inside"),
        time_ring_outer_dia=LCD(35.1, "white ring outside"),
        segments=drw(52, "TOP", "segments counted in each ring", 0),
        below_window_top=photo(
            2.5, "ANGLE", "signs of the display solved 2.8 mm below the upper edge of the wheel, window 0.3 mm below it", 0.6
        ),
    ),
    look=dict(type="display", style="round lcd", off_color="#3b3f3c"),
    light=dict(colour="red ring, white figures", where="segments only"),
    material="negative LCD with coloured film (est)",
    colour="#0a0a0b",
    finish="black when on; grey-green when off",
    refs=[
        ("PLATTER", "display lit, close up"),
        ("DET1", "display lit with the red ring"),
        ("UDECK", "display off"),
        ("ORTHO", "size of the rings"),
        ("PLFRONT", "what each sign means"),
    ],
    build=[
        "Dark disc under the window.",
        "Rings of 52 segments, figures and signs as emissive prints, see the prints on the jog.",
    ],
    unknown=["make of the panel"],
)
P.part(
    "jog_surround",
    "Black ring round the jog",
    "ring",
    dict(dia=S(111.25, 109.35, 128.87).w, h=est(2.0, "the band slopes down to the wheel", 0.8)),
    dims=dict(
        inner_dia=S(111.25, 109.34, 118.12).w,
        flat_inner_dia=S(111.24, 109.3, 122.83).w,
        line_dia=S(111.27, 109.34, 127.89).w,
        opening_dia=S(111.25, 109.35, 128.87).w,
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.5,
        what="h counts from the lower edge",
        solids=[
            dict(
                rz=[
                    [59.1, 0],
                    [59.1, 0.5],
                    [61.4, 1.9],
                    [61.95, 2.0],
                    [63.95, 2.0],
                    [64.1, 1.75],
                    [64.4, 1.75],
                    [64.4, 0],
                    [59.1, 0],
                ]
            )
        ],
    ),
    look=dict(type="ring"),
    material="ABS (est)",
    colour="#121213",
    finish="gloss to satin black; the wheel mirrors in the sloping inner band",
    refs=[
        ("DET1", "ring at an angle: line, flat band, sloping band"),
        ("UDECK", "ring from above"),
        ("ORTHO", "mirror image of the facets in the band"),
        ("TOP", "circles 128.9, 127.9, 123.9, 122.8 and 118.1"),
    ],
    build=["Flat ring with a fine groove outside and a sloping, glossy inner band."],
    unknown=["depth of the inner edge"],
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
    refs=[("UDECK", "dark gap between wheel and ring"), ("TOP", "place")],
    build=["Only a dark disc below the wheel."],
)

P.part(
    "filter_dish",
    "Stepped dish round the FILTER knob",
    "bezel",
    dict(dia=S(200.82, 19.9, 17.8).w, h=est(1.5, "looks one to two millimetres deep from above", 0.8)),
    dims=dict(opening_dia=S(200.82, 19.9, 17.8).w, step_dia=S(200.82, 19.9, 16.15).w, inner_dia=S(200.82, 19.9, 13.31).w),
    profile=dict(
        kind="solids",
        c="photo",
        src="ORTHO",
        tol=0.8,
        what="h counts from the floor",
        solids=[dict(rz=[[6.65, -0.6], [6.65, 0.1], [8.05, 0.2], [8.1, 0.9], [8.9, 1.5], [8.9, -0.6], [6.65, -0.6]])],
    ),
    look=dict(type="bezel"),
    material="ABS (est)",
    colour="#0d0d0e",
    finish="satin black",
    detail=["The joint between deck and mixer plate runs through its middle."],
    refs=[("ORTHO", "dish from above, two steps"), ("UDECK", "dish of a used unit"), ("TOP", "circles 17.8, 16.2 and 13.3")],
    build=["Round dish with one step; the knob stands in its middle."],
    unknown=["depth"],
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
        ("DET1", "pitch cap close up"),
        ("ANGLE", "caps at an angle"),
        ("N2", "the same cap close up"),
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
    refs=[("ORTHO", "frame from above"), ("UDECK", "frame of a used unit"), ("N8", "the same frame close up"), ("TOP", "plan")],
    build=["Rounded frame with a fine raised lip and sloping inner sides."],
    unknown=["depth"],
)
P.part(
    "touch_strip",
    "Touch strip",
    "strip",
    dict(w=S(95.91, 19.73, 88.8).w, d=S(95.91, 19.73, 88.8).h, h=est(0.4, "flat strip on the floor of the frame", 0.3)),
    look=dict(type="touch_strip"),
    material="black film with a grey scale (est)",
    colour="#0e0e0f",
    finish="satin black, grey scale and MIN, MAX",
    refs=[("ORTHO", "strip from above"), ("UDECK", "strip of a used unit"), ("DET1", "strip at an angle"), ("TOP", "plan")],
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
        led_w=S(270.19, 147.26, 1.9).w,
        led_d=S(270.19, 147.26, 1.9).h,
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
    refs=[("ORTHO", "both rows lit"), ("R3", "the same windows close up"), ("TOP", "five windows a row")],
    build=["Ten emissive windows level with the gloss strip."],
)
# sockets
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=drw(8.0, "P3TOP", "barrel, seen from above"), protrude=drw(5.6, "P3TOP", "out of the rear wall")),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        pitch=drw(13.96, "P3TOP", "288.45 to 302.4", 0.1),
        barrel_dia=ren(8.6, "nickel ring", 0.3),
        bush_dia=photo(9.6, "N7", "black plastic round the barrel", 0.5),
        pin_hole_dia=photo(3.2, "N7", "dark hole", 0.4),
    ),
    material="nickel barrel, plastic insert",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[
        ("UREAR", "both sockets on a used unit"),
        ("N7", "the same sockets close up"),
        ("TOP", "they stand out of the rear"),
        ("REAR", "place on the rear"),
    ],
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
    refs=[
        ("UREAR", "socket on a used unit"),
        ("N7", "the same socket close up: plated shell, white tongue"),
        ("PLREAR", "size and place"),
    ],
    build=["Shared USB-B socket with a white tongue."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(
        dia=photo(11.4, "PLUSED", "black ring round the metal bush; the drawing from above shows the same width", 0.4),
        protrude=drw(0.2, "P3TOP", "ring in front of the wall", 0.15),
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=photo(9.3, "PLUSED", "metal ring", 0.3), hole_dia=pub(6.35, "PLSPEC", "jack size")),
    material="nickel or pale gold bush, black ring",
    colour="#cfc7ae",
    finish="bright metal cone",
    standard="jack-6.35-panel",
    refs=[("ANGLE", "headphone jack at an angle"), ("PLUSED", "front straight on"), ("R2", "the same jack close up")],
    build=["Black ring 11.4 mm, metal cone 9.3 mm, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=drw(8.2, "P3TOP", "ring seen from above", 0.3), protrude=drw(0.2, "P3TOP", "ring in front of the wall", 0.15)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(bush_dia=photo(6.8, "R2", "against the outer ring", 0.4), hole_dia=pub(3.5, "PLSPEC", "jack size")),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("ANGLE", "small jack at an angle"), ("R2", "the same jack close up"), ("PLFRONT", "place on the front")],
    build=["Black ring, black bush, dark hole."],
)
P.part(
    "mic_knob",
    "MIC GAIN knob",
    "knob",
    dict(dia=drw(9.9, "P3TOP", "x 502.0 to 511.9"), protrude=drw(6.5, "P3TOP", "out of the front wall")),
    look=dict(type="knob", style="smooth", body_color="#0f0f10"),
    dims=dict(
        chamfer=drw(1.3, "P3TOP", "front edge", 0.3),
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
    refs=[
        ("ORTHO", "it stands 6.3 mm out"),
        ("UDECK2", "knob on a used unit"),
        ("N4", "the same knob close up"),
        ("TOP", "outline from above"),
    ],
    build=["Ribbed cylinder with a chamfer, pointer notch in the face."],
)

# ---- placement: decks ----------------------------------------------------------------------------------------------------
zf = float(H)
DK = dict(
    deck_left=dict(
        j=(111.24, 109.32),
        sx=95.91,
        beats=167.48,
        fx=(57.12, 95.92, 134.72, 167.56),
        deck=(184.9, 70.07),
        wheel=(160.22, 166.44),
        shift=184.9,
        tr=184.96,
        mode=65.97,
        my=166.44,
        pads=(71.05, 97.9, 124.75, 151.63),
        pb=(20.58, 34.59),
        pitch=27.6,
        py=109.7,
    ),
    deck_right=dict(
        j=(437.72, 109.32),
        sx=422.25,
        beats=493.89,
        fx=(383.51, 422.31, 461.11, 493.95),
        deck=(364.1, 70.07),
        wheel=(388.9, 166.4),
        shift=364.04,
        tr=364.04,
        mode=483.22,
        my=166.23,
        pads=(397.37, 424.24, 451.11, 477.96),
        pb=(514.44, 528.22),
        pitch=521.3,
        py=109.7,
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
    P.put(
        "key_deck", f"{s}.deck", S(*q["deck"], 14.89), s, f"Virtual deck {n} / {n + 2}", cap_text=f"DECK {n + 2}", manual_ref="27"
    )
    P.place("key_dish", f"{s}.deck_dish", S(*q["deck"], 23.91).x, S(*q["deck"], 23.91).y, zf - 2.0)
    P.put(
        "key_fx",
        f"{s}.wheel",
        (drw(q["wheel"][0], "TOP", "printed field of the key"), drw(q["wheel"][1], "TOP", "printed field of the key")),
        s,
        "Wheel (vinyl) mode",
        cap_text="WHEEL",
        manual_ref="24",
    )
    jc = S(*q["j"], 118.12)
    P.put("jog_rim", f"{s}.jog", jc, s, "Jog wheel", manual_ref="23")
    P.place("jog_plate", f"{s}.jog_plate", jc.x, jc.y, zf + 9.0, parent=f"{s}.jog")
    P.place("jog_window", f"{s}.jog_window", jc.x, jc.y, zf + 9.85, parent=f"{s}.jog")
    P.place("jog_display", f"{s}.jog_display", jc.x, jc.y, zf + 7.8, parent=f"{s}.jog")
    P.place("jog_surround", f"{s}.jog_surround", jc.x, jc.y, zf - 1.95)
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
    rear = "#1fa8ee"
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
        (drw(q["pitch"], "TOP", "slot as drawn"), photo(q["py"], "ORTHO", "cap as on the maker picture", 1)),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=q["pitch"], y0=54.9, y1=163.6, w=3.0),
        scale=dict(x0=round(q["pitch"] - 8.65, 1), x1=round(q["pitch"] + 9.55, 1), y0=59.6, y1=158.97, ticks=19, major_every=9),
        manual_ref="15",
    )
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for c, x, lx in ((1, 230.73, 248.63), (2, 318.27, 300.37)):
    for i, (y, t) in enumerate(((19.91, "GAIN"), (44.76, "TREBLE"), (69.6, "MID"), (94.44, "BASS"))):
        P.put(
            "knob",
            f"mixer.{t.lower()}_{c}",
            S(x, y, 13.6),
            "mixer",
            f"{t.title()}, channel {c}",
            label=None,
            sublabel=t,
            manual_ref=str(7 + i),
        )
    P.put(
        "filter_knob",
        f"mixer.filter_{c}",
        S(200.82 if c == 1 else 348.15, 19.9, 17.8),
        "mixer",
        f"Filter, channel {c}",
        label=None,
        sublabel="FILTER",
        manual_ref="11",
    )
    P.place(
        "filter_dish",
        f"mixer.filter_dish_{c}",
        S(200.82 if c == 1 else 348.15, 19.9, 17.8).x,
        S(200.82 if c == 1 else 348.15, 19.9, 17.8).y,
        zf - 1.5,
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
        (drw(x, "TOP", "middle of the slot"), photo(y, "ORTHO", "cap as on the maker picture", 1)),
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
    (drw(274.65, "TOP", "middle of both rows"), drw(161.29, "TOP", "middle lamp")),
    "mixer",
    "Master level",
    sublabel="MASTER",
    leds=dict(
        count=5,
        pitch=6.97,
        y0=147.26,
        columns=[270.24, 279.2],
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
    (photo(285.7, "ORTHO", "cap as on the maker picture", 1), drw(207.3, "TOP", "middle of the slot")),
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
    (drw(302.4, "P3TOP", "barrel seen from above"), zr),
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
    (drw(288.45, "P3TOP", "barrel seen from above"), zr),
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
    (drw(254.6, "P3TOP", "socket seen from above"), ren(14.0, "centre", 0.3)),
    "rear",
    "USB",
    face="rear",
    label="USB",
    manual_ref="rear 1",
)
P.place(
    "rca_screw", "rear.rca_screw", drw(295.4, "P3TOP", "shape between the two sockets"), 0, ren(18.4, "centre", 0.3), face="rear"
)
zj = photo(
    22.6, "PLUSED", "centre above the desk; wall height 31.1 to 11 as the scale; the elevation of the guide gives 22.9", 0.5
)
P.put(
    "jack_635",
    "front.phones_635",
    (drw(20.0, "P3TOP", "ring from above and end of the printed bracket; solved picture 19.7", 0.4), zj),
    "front",
    "Headphones 6.35 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "jack_35",
    "front.phones_35",
    (drw(37.2, "P3TOP", "ring from above and end of the printed bracket; solved picture 36.9", 0.4), zj),
    "front",
    "Headphones 3.5 mm",
    face="front",
    manual_ref="front 1",
)
P.put(
    "mic_knob",
    "front.mic_gain",
    (drw(506.95, "P3TOP", "knob from above", 0.4), zj),
    "front",
    "Microphone gain",
    face="front",
    manual_ref="front 3",
)
P.put(
    "jack_635",
    "front.mic",
    (drw(529.0, "P3TOP", "ring from above and the word MIC; solved picture 528.9", 0.4), zj),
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


def inside(pts, x0, y0, x1, y1):
    """cut a polygon to a rectangle"""
    for ax, lim, keep in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            ia, ib = (a[ax] - lim) * keep >= 0, (b[ax] - lim) * keep >= 0
            if ia != ib:
                k = (lim - a[ax]) / (b[ax] - a[ax])
                m = [a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1])]
            if ia:
                out.append(a)
            if ia != ib:
                out.append(m)
        pts = out
        if not pts:
            return []
    return [[round(u, 2), round(v, 2)] for u, v in pts]


def hatch(x0, y0, x1, y1, c, pitch=1.0, part=0.5, **k):
    """slanting stripes, low left to high right, 45 degrees"""
    q = pitch * math.sqrt(2)
    O = []
    s = math.floor((x0 + y0) / q) * q
    while s < x1 + y1:
        o = inside([[s - y0, y0], [s + part * q - y0, y0], [s + part * q - y1, y1], [s - y1, y1]], x0, y0, x1, y1)
        if len(o) > 2:
            O.append(o)
        s += q
    P.print(
        "printed_icon",
        [x0, y0, x1, y1],
        "ORTHO",
        icon="slanting stripes at 45 degrees, 1.0 mm from stripe to stripe, half stripe and half gap",
        outlines=O,
        color=c,
        **k,
    )


GREY, DIM = "#6f7a78", "#a7abad"
near = lambda f, c, a, b: a < math.hypot(f["x"] - c[0], f["y"] - c[1]) < b
rnd = lambda pts: [[round(p[0], 2), round(p[1], 2)] for p in pts]


def shapes(sel, icon, c, **k):
    O = [rnd(f["pts"]) for f in T.F.values() if f.get("pts") and len(f["pts"]) > 2 and sel(f)]
    if not O:
        raise SystemExit("no shapes for " + icon)
    P.print(
        "printed_icon",
        [
            min(p[0] for q in O for p in q),
            min(p[1] for q in O for p in q),
            max(p[0] for q in O for p in q),
            max(p[1] for q in O for p in q),
        ],
        k.pop("src", "TOP"),
        icon=icon,
        outlines=O,
        color=c,
        **k,
    )


for s, q in DK.items():
    L = s == "deck_left"
    dx = 0.0 if L else 326.49
    jx, jy = q["j"]
    n = 1 if L else 2
    # touch strip: the scale lies on the strip, in the frame
    lv = dict(level=-1.75, note="printed on the touch strip")
    P.print(
        "printed_lines",
        [round(53.4 + dx, 2), 17.2, round(138.6 + dx, 2), 22.4],
        "TOP",
        points=[
            [round(x + dx, 2), 19.82 - h / 2, round(x + dx, 2), 19.82 + h / 2]
            for x, h in ((53.92, 5.2), (74.95, 3.8), (95.98, 5.2), (117.03, 3.8), (138.05, 5.2))
        ],
        line_mm=0.9,
        color=DIM,
        **lv,
    )
    P.print(
        "printed_lines",
        [round(62 + dx, 2), 18.8, round(130 + dx, 2), 20.8],
        "TOP",
        points=[
            [round(x + dx, 2), 18.87, round(x + dx, 2), 20.77]
            for x in (62.34, 66.41, 70.47, 79.31, 83.37, 87.44, 91.5, 100.36, 104.43, 108.49, 112.56, 121.39, 125.45, 129.52)
        ],
        line_mm=0.64,
        color=DIM,
        **lv,
    )
    say("MIN", round(56.1 + dx, 2), 19.0, round(60.2 + dx, 2), 20.9, DIM, **lv)
    say("MAX", round(131.4 + dx, 2), 19.0, round(136.3 + dx, 2), 20.9, DIM, **lv)
    fx = 107.76 if L else 443.49
    P.print(
        "printed_frame",
        [round(fx - 73.47, 2), 35.1, round(fx + 73.47, 2), 41.42],
        "TOP",
        corner_r=2.1,
        line_mm=0.35,
        color=WHITE,
        note="line runs behind the four keys",
    )
    a = 36.0 if L else 499.9
    say("FX SELECT", a, 37.1, round(a + 13.4, 2), 39.4, RED)
    say("BEATS", round(q["beats"] - 4.45, 2), 28.7, round(q["beats"] + 4.3, 2), 31.3)
    for x, t in zip(q["fx"], ("FX 1", "FX 2", "FX 3", "TAP")):
        say(t, round(x - 3.1, 2), 36.8, round(x + 3.1, 2), 39.7, RED, on=f'{s}.{t.lower().replace(" ", "")}')
    wx, wy = q["wheel"]
    say("WHEEL", round(wx - 4.4, 2), round(wy - 0.95, 2), round(wx + 4.4, 2), round(wy + 1.25, 2), RED, on=f"{s}.wheel")
    kx, ky = q["deck"]
    say("DECK", round(kx - 5.0, 2), round(ky - 1.2, 2), round(kx + 0.5, 2), round(ky + 1.5, 2), "#ff7d55", on=f"{s}.deck")
    say(str(n + 2), round(kx + 1.0, 2), round(ky - 3.0, 2), round(kx + 4.3, 2), round(ky + 3.2, 2), "#ff7d55", on=f"{s}.deck")
    say("SHIFT", round(q["shift"] - 4.4, 2), 143.3, round(q["shift"] + 4.5, 2), 146.1, RED, on=f"{s}.shift")
    P.print(
        "recess_ring",
        S(q["shift"], 144.6, 25.59).rect,
        "TOP",
        dia=25.6,
        inner_dia=15.1,
        finish="very shallow round dish, same texture, fine dark line at its edge",
    )
    x0 = q["pb"][0]
    say("PITCH", round(x0 - 0.2, 2), 11.5, round(x0 + 7.3, 2), 13.8)
    say("BEND", round(x0 + 8.6, 2), 11.5, round(x0 + 15.3, 2), 13.8)
    say("−", round(q["pb"][0] - 1.5, 2), 19.6, round(q["pb"][0] + 1.5, 2), 20.2, on=f"{s}.pitch_bend_minus", icon_like=True)
    say("+", round(q["pb"][1] - 1.5, 2), 18.3, round(q["pb"][1] + 1.5, 2), 21.3, on=f"{s}.pitch_bend_plus")
    px = q["pitch"]
    X0, X1 = (15.94, 39.33) if L else (509.66, 533.04)
    P.print(
        "printed_frame",
        [X0, 44.0, X1, 174.7],
        "TOP",
        corner_r=2.4,
        line_mm=0.5,
        color="#0b0b0c",
        note="edge of the sunk field round the pitch slider",
    )
    hatch(X0 + 0.75, 44.75, X1 - 0.75, 173.95, GREY)
    ps = 27.99 if L else 521.27
    P.print(
        "printed_lines",
        [round(ps - 9.5, 2), 59.3, round(ps + 9.2, 2), 159.4],
        "TOP",
        points=[
            [round(ps + u, 2), y, round(ps + v, 2), y] for y in (59.74, 109.34, 158.95) for u, v in ((-9.1, -1.8), (1.3, 9.1))
        ],
        line_mm=0.7,
        color=WHITE,
    )
    P.print(
        "printed_lines",
        [round(ps - 8.1, 2), 65, round(ps + 8.1, 2), 153.7],
        "TOP",
        points=[
            [round(ps + u, 2), round(59.74 + 5.512 * i, 2), round(ps + v, 2), round(59.74 + 5.512 * i, 2)]
            for i in range(1, 18)
            if i != 9
            for u, v in ((-8.07, -1.8), (1.3, 8.07))
        ],
        line_mm=0.3,
        color=WHITE,
    )
    a = 41.0 if L else 503.6
    say("−%", a, 58.8, round(a + 4.1, 2), 60.6)
    say("+%", a, 158.0, round(a + 4.1, 2), 159.9)
    bars = (
        lambda f, side: f.get("fill")
        and 1 < f["w"] < 40
        and f["h"] < 60
        and (f["x"] > jx) == side
        and all(64.3 < math.hypot(p[0] - jx, p[1] - jy) < 70 for p in f["pts"])
        and f["y"] < 160
        and not (84 < f["y"] < 105 and (172 < f["x"] < 181 or 367 < f["x"] < 377))
    )
    shapes(
        lambda f: bars(f, not L), "crescent beside the jog, thick end cut into three slanting bars", "#87918f", note="grey-green"
    )
    shapes(lambda f: bars(f, L), "crescent beside the jog, thick end cut into three slanting bars", RED)
    X = (172, 181) if L else (367, 377)
    shapes(
        lambda f: f.get("fill") and X[0] < f["x"] < X[1] and 84 < f["y"] < 105 and f["w"] < 4,
        "the word SEARCH in thin letters, set along the circle round the jog",
        RED,
        text_shown="SEARCH",
    )
    # display
    c = (jx, jy)
    k_ = 45.2 / 59.84
    shrink = lambda pts: [[round(jx + (p[0] - jx) * k_, 2), round(jy + (p[1] - jy) * k_, 2)] for p in pts]

    def edge_(f):  # letters that the drawing keeps as rounded boxes (D and B) get their outline here
        if len(f.get("pts") or []) > 2 and f["w"] < 90 and not (f["kind"] == "rrect" and f["w"] > 1.2 and f["w"] < 1.4):
            return [list(p) for p in f["pts"]]
        a, b, c_, d_ = f["x0"], f["y0"], f["x1"], f["y1"]
        q_ = min(0.45 * f["w"], 0.7)
        return [[a, b], [c_ - q_, b], [c_, b + q_], [c_, d_ - q_], [c_ - q_, d_], [a, d_]]

    HOLES = [
        f
        for f in T.F.values()
        if near(f, c, -1, 21)
        and 0.3 < f["w"] < 1.0
        and 0.3 < f["h"] < 1.3
        and f["kind"] == "rrect"
        and any(
            g is not f
            and near(g, c, -1, 21)
            and g["w"] < 3
            and g["x0"] < f["x0"]
            and g["x1"] > f["x1"]
            and g["y0"] < f["y0"]
            and g["y1"] > f["y1"]
            for g in T.F.values()
        )
    ]

    def whole(f):  # a letter with its holes, joined by a hairline so that one outline holds both
        o = edge_(f)
        for h_ in HOLES:
            if h_ is not f and f["x0"] < h_["x0"] and f["x1"] > h_["x1"] and f["y0"] < h_["y0"] and f["y1"] > h_["y1"]:
                i_ = edge_(h_)
                a_, b_ = min(
                    ((a_, b_) for a_ in range(len(o)) for b_ in range(len(i_))), key=lambda t_: math.dist(o[t_[0]], i_[t_[1]])
                )
                area = lambda P_: sum(p_[0] * q_[1] - q_[0] * p_[1] for p_, q_ in zip(P_, P_[1:] + P_[:1]))
                if area(o) * area(i_) > 0:
                    i_ = i_[::-1]
                    b_ = len(i_) - 1 - b_
                o = o[: a_ + 1] + i_[b_:] + i_[: b_ + 1] + o[a_:]
        return shrink(o)

    G = [
        f
        for f in T.F.values()
        if f["w"] > 0.3
        and f not in HOLES
        and (len(f.get("pts") or []) > 2 or f["kind"] == "rrect" and near(f, c, -1, 21))
        and near(f, c, -1, 29.9)
        and f["w"] < 12
        and f["h"] < 12
    ]
    red = (
        lambda f: near(f, c, 26, 29.9)
        or (f["y"] < jy - 11 and abs(f["x"] - jx) < 11 and not near(f, c, 20.5, 26))
        or (f["x"] > jx + 13 and jy - 8 < f["y"] < jy + 3 and near(f, c, 13, 21))
    )
    for name, colour, O in (
        (
            "display: red ring of 52 segments, DECK and its number, two arrows, KEY with a lock, SLIP",
            "#ff2a24",
            [whole(f) for f in G if red(f)],
        ),
        ("display: white ring of 52 segments, tempo with BPM, time", "#f4f8ff", [whole(f) for f in G if not red(f)]),
    ):
        P.print(
            "printed_icon",
            [round(jx - 22.7, 2), round(jy - 22.7, 2), round(jx + 22.7, 2), round(jy + 22.7, 2)],
            "TOP",
            icon=name,
            outlines=O,
            color=colour,
            level=8.65,
            note="lit signs of the display, all segments on; the drawing is drawn 1.32 times too wide, here set to the size on the maker picture",
        )
    mx, my = q["mode"], q["my"]
    b = 50.9 if L else 491.9
    say("PAD", round(b + 1.2, 2), round(my - 2.9, 2), round(b + 6.0, 2), round(my - 0.6, 2))
    say("MODE", b, round(my + 0.4, 2), round(b + 7.2, 2), round(my + 2.7, 2))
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
        say(t, round(a + pd, 2), 175.1, round(b + pd, 2), 177.4)
        for t, a, b in (("MANUAL LOOP", 61.7, 80.1), ("AUTO LOOP", 90.5, 104.9), ("SAMPLER", 118.4, 130.7))
    ]
    hatch(round(55.97 + 1.2 + (dx if not L else 0), 2), 179.8, round(166.65 - 1.2 + (dx if not L else 0), 2), 221.9, GREY)
    P.print(
        "printed_frame",
        [round(jx - 55.35, 2), 178.77, round(jx + 55.35, 2), 222.98],
        "TOP",
        corner_r=2.4,
        line_mm=0.5,
        color="#0b0b0c",
        note="edge of the sunk field round the pads",
    )
    [
        say(t, round(a + pd, 2), 199.1, round(b + pd, 2), 201.4)
        for t, a, b in (("IN", 61.9, 64.3), ("OUT", 89.0, 94.1), ("ON/OFF", 115.8, 124.7), ("1/2", 142.6, 147.0))
    ]
    bx = 158.72 if L else 485.1
    P.print(
        "printed_fill", [round(bx - 3.35, 2), 198.7, round(bx + 3.35, 2), 202.1], "TOP", color="#c2252c", note="red box behind 2x"
    )
    say("2x", round(bx - 1.5, 2), 199.2, round(bx + 1.6, 2), 201.5)
    for i, x in enumerate(q["pads"]):
        say(f"CUE {i + 1}", round(x - 9.1, 2), 214.3, round(x - 0.6, 2), 216.9, RED, on=f"{s}.pad{i + 5}")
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
    say("SYNC OFF", round(t - 6.2, 2), 177.3, round(t + 6.3, 2), 179.6, RED)
    say("STUTTER", round(t - 5.8, 2), 220.5, round(t + 5.8, 2), 222.9, RED)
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
    # filter knob on the joint between deck and mixer
    f0 = (200.82, 19.91) if L else (348.15, 19.91)
    ang = lambda f: abs(math.degrees(math.atan2(f["x"] - f0[0], f0[1] - f["y"])))
    tick = (
        lambda f, a, b: f.get("fill")
        and near(f, f0, 10.3, 12.2)
        and f["w"] < 2.6
        and f["h"] < 2.6
        and len(f["pts"]) == 17
        and a <= ang(f) < b
    )
    shapes(lambda f: tick(f, 0, 112.5), "ring of ticks round the FILTER knob, short at the top and longer to the sides", WHITE)
    shapes(lambda f: tick(f, 112.5, 150), "last seven ticks at each end of the FILTER ring", RED)
    say("LO", round(f0[0] - 5.0, 2), 29.3, round(f0[0] - 2.6, 2), 31.4, rot=20)
    say("HI", round(f0[0] + 4.3, 2), 29.3, round(f0[0] + 6.6, 2), 31.4, rot=-20)
    g = 1 if L else -1
    u0, u1 = sorted((f0[0] + g * 0.5, f0[0] + g * 12.0))
    P.print("printed_fill", [round(u0, 2), 34.1, round(u1, 2), 38.2], "TOP", color="#3b3c3e", corner_r=0.8, note="dark grey box")
    say("FILTER", round((u0 + u1) / 2 - 4.0, 2), 35.0, round((u0 + u1) / 2 + 4.0, 2), 37.3)
    u0, u1 = sorted((f0[0] - g * 0.4, f0[0] - g * 11.1))
    hatch(round(u0, 2), 34.1, round(u1, 2), 38.2, "#3b3c3e")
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
        (19.91, "MIN", "MAX", "GAIN"),
        (44.76, "MIN", "MAX", "TREBLE"),
        (69.6, "MIN", "MAX", "MID"),
        (94.44, "MIN", "MAX", "BASS"),
    ):
        u = {"TREBLE": 4.6, "MID": 2.4, "BASS": 3.3, "GAIN": 3.3}[t]
        v = round(y + 8.6, 2)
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
            [round(x + a, 2), y, round(x + b, 2), y] for y in (136.65, 146.56, 181.27) for a, b in ((-11.85, -1.5), (1.5, 12.0))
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
            for y in (141.6, 151.5, 156.5, 161.4, 166.4, 171.35, 176.3)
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


def arc(cx, cy, r0, r1, a0, a1, n=24):
    return [
        [
            round(cx + r0 * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 2),
            round(cy - r0 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 2),
        ]
        for i in range(n + 1)
    ] + [
        [
            round(cx + r1 * math.sin(math.radians(a1 + (a0 - a1) * i / n)), 2),
            round(cy - r1 * math.cos(math.radians(a1 + (a0 - a1) * i / n)), 2),
        ]
        for i in range(n + 1)
    ]


P.print(
    "printed_icon",
    [265.0, 51.1, 283.7, 69.0],
    "ORTHO",
    icon="arc round the MASTER GAIN knob, thick at MIN and thinning out",
    color="#dcdcdd",
    outlines=[arc(274.3, 60.0, 7.7, 9.0, 215, 270), arc(274.3, 60.0, 8.3, 9.0, 270, 400)],
)
P.print(
    "printed_icon",
    [280.0, 51.1, 283.7, 69.0],
    "ORTHO",
    icon="red end of the arc",
    color=RED,
    outlines=[arc(274.3, 60.0, 8.0, 9.0, 40, 145)],
)
P.brand([243.9, 4.2, 307.9, 15.6], "ORTHO", "maker logo")
P.brand([262.7, 127.3, 286.7, 142.6], "ORTHO", "model name in two lines of narrow letters, the first red, the second white")
P.print(
    "printed_lines",
    [251.8, 197.8, 297.3, 216.5],
    "TOP",
    points=[[x, a, x, b] for x in (252.04, 296.9) for a, b in ((197.85, 205.7), (208.7, 216.45))],
    line_mm=0.5,
    color=WHITE,
)
P.print(
    "printed_lines",
    [273.8, 197.8, 275.1, 216.5],
    "TOP",
    points=[[274.44, a, 274.44, b] for a, b in ((197.85, 205.7), (208.7, 216.45))],
    line_mm=1.2,
    color=WHITE,
)
line([[20.2, 228.0], [20.2, 225.3], [20.9, 224.6], [25.0, 224.6]], w=0.5)
line([[32.9, 224.6], [37.0, 224.6], [37.7, 225.3], [37.7, 228.0]], w=0.5)
P.print("printed_icon", [27.6, 222.7, 31.9, 226.7], "TOP", icon="headphones", color=WHITE)
say("MIC", 500.4, 222.9, 505.6, 225.5)
say("GAIN", 506.9, 222.9, 513.5, 225.5)
say("MIC", 526.5, 222.9, 531.7, 225.5)
P.brand([499.5, 209.0, 534.6, 217.0], "ORTHO", "software partner logo, right deck")
P.print("printed_text", [291.0, 22.0, 299.7, 24.0], "PLREAR", face="rear", text="OUTPUT", size_mm=2.0, color=WHITE)
P.print("printed_text", [252.4, 21.9, 256.8, 24.0], "UREAR", face="rear", text="USB", size_mm=2.1, color=WHITE)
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
P.brand(
    [65.6, 7.0, 164.5, 24.8],
    "N11",
    "large maker logo on the left end, read off the end wall of the Mixtrack Pro 3 laid flat",
    face="left",
)

# ---- spares ---------------------------------------------------------------------------------------------------------------
IP = "https://instrumentalparts.com/numark-spare-parts/all-numark-units-spare-parts/numark-mixtrack-platinum-spare-parts/"
IP3 = "https://instrumentalparts.com/shop-by-brand/numark-spare-parts/all-numark-units-spare-parts/numark-mixtrack-pro-3-spare-parts/"
for part, no, key_, shows in (
    ("knob", "PT11106603", "KNOBSHOP", "listed for the Mixtrack Pro 3: the same knob"),
    ("filter_knob", "PT11106603", "KNOBSHOP", "listed for the Mixtrack Pro 3: the same knob"),
    ("fader_cap", "PT11106163", "CAPSHOP", "listed for the Mixtrack Pro 3: the same cap, white line on both short ends"),
    (
        "jog_rim",
        "PT111079001",
        "JOGSHOP",
        "listed for the Mixtrack Pro 3: the same wheel body from below, its plate has no window",
    ),
):
    P.spare(part, no, P.src[key_]["url"], IP3, shows)
P.gaps = [
    "No service manual or inside picture of this unit was found.",
    "No straight picture of the left or right end was found: both end walls are plain with the maker logo; the three-quarter pictures show the left end.",
    "front: only the photo of a used unit at desk level and the drawing show the front straight on.",
    "Depth of the DECK dish, of the FILTER dish, of the ring round the jog, of the strip frame and of the 22 screw wells is not visible; the numbers are estimates from views at an angle.",
    "The display is drawn 1.32 times too wide in the guide; its size was read on the maker picture and on a used unit.",
    "Keys, pads and knobs are drawn with thick lines in this guide; their outlines were read on the finer drawing of the Mixtrack Pro 3, which has the same parts in the same places (0.2 mm).",
    "One used unit has other caps and knobs (green, white); they are not original.",
]
P.brief = dict(
    summary="Two-deck, four-virtual-deck controller in satin black with silver jog wheels that carry a round lit display behind a gloss window, silver CUE and PLAY keys and grey striped fields.",
    start_from="The Mixtrack Pro 3 build: same case, knobs, caps, keys and pads. Change: seams at x 200.8 and 348.2, FILTER knobs moved onto the seams, GAIN knobs added, display in the jog, black ring instead of the lit one, DECK key instead of the round WHEEL key, WHEEL as a framed key beside the pads, scale printed on the black touch strip, striped fields.",
    new_shapes=[
        "Silver jog wheel with 22 flat facets, black grooved plate, gloss window 59.8 mm wide and a round display 1 mm below it.",
        "Round DECK key that stands in a dish 23.9 mm wide.",
        "FILTER knob in a stepped dish right on the joint of two plates, with a ring of 52 ticks.",
        "Translucent keys and pads: milky rim, black printed top.",
        "Tall fin-shaped fader caps with a white line on both short ends.",
        "Case that rests on two end blocks and a middle block; rear apron with S-curves.",
    ],
)
P.play = [
    "FX 1-3: effects on or off; the touch strip bends the effect; BEATS and TAP set its timing.",
    "DECK 3 / DECK 4: switches this side to its second virtual deck; the display shows which one is on.",
    "WHEEL: switches the jog between scratching and nudging.",
    "Jog: plate scratches, rim nudges; the red ring in the display turns with the record, the white ring shows the time left.",
    "SYNC, CUE, PLAY: transport. SHIFT: second function in red print.",
    "PAD MODE changes what the four rear pads do: manual loop, auto loop, sampler; CUE 1-4 are the hot cues.",
    "PITCH slider with PITCH BEND keys: tempo; arrows in the display show which way to move it.",
    "GAIN, TREBLE, MID, BASS, FILTER, channel fader for each channel; crossfader between them.",
    "BROWSE turns through the library; LOAD 1 and 2 put a track on a deck.",
]
R = P.raw
for k, f in (("ANGLE", "angle"), ("HERO", "hero"), ("TOPANGLE", "topangle"), ("PLREAR", "rear")):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("ORTHO", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
