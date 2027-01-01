"""Numark Mixtrack Pro II packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "numark-mixtrack-pro-ii"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/Mixtrack_Pro_II_-_User_Guide_-_v1.0.pdf"
P.source("TOP", MAN, page=4, title="User guide p.4: top view drawing", tag="drw", tol=0.3)
P.source("SIDEP", MAN, page=6, title="User guide p.6: side panel and rear panel drawings", tag="drw", tol=0.8)
P.source("SPEC", url="https://www.numark.com/product/mixtrack-pro-ii", title="Maker product page: size and weight", kind="page")
for k, f, t in (
    ("ORTHO", "numark_Mixtrack_Pro_II_Ortho.jpg", "Maker picture, straight from above, 1200 px"),
    ("HERO", "numark_Mixtrack_Pro_II_Hero.jpg", "Maker picture, three-quarter view from the left, 1200 px"),
    ("HERO2", "numark_Mixtrack_Pro_II_Hero2.jpg", "Maker picture, three-quarter view from the right, 1200 px"),
    ("D1", "numark_Mixtrack_Pro_II_DetailShot_1.png", "Maker close-up: left end wall"),
    ("D2", "numark_Mixtrack_Pro_II_DetailShot_2.png", "Maker close-up: knobs, pads and wheel from behind"),
    ("D3", "numark_Mixtrack_Pro_II_DetailShot_3.png", "Maker close-up: mixer knobs"),
    ("D4", "numark_Mixtrack_Pro_II_DetailShot_4.png", "Maker close-up: BROWSE knob, keys, wheel edge"),
    ("FLAT", "sera_numark-mixtrack-proII-top-down-flat-xl.jpg", "Serato hardware page, straight from above, 1800 px"),
    ("SHERO", "sera_numark-mixtrack-proII-hero-shot-xl.jpg", "Serato hardware page, view from the front, 1800 px"),
    ("ANGLE", "sera_numark-mixtrack-proII-top-down-angle-xl.jpg", "Serato hardware page, three-quarter view, 1800 px"),
    ("REAR", "sera_numark-mixtrack-proII-reverse-xl.jpg", "Serato hardware page, rear view, 1800 px"),
    ("UTOP", "imageflux_2026_12_24_18_36_34.jpg", "Used unit from above"),
    ("UMIX", "imageflux_2026_12_24_18_36_47.jpg", "Used unit: mixer from above"),
    ("UDECK", "imageflux_2026_12_24_18_36_54.jpg", "Used unit: left deck from above"),
    ("UFRONT", "imageflux_2026_12_24_18_37_20.jpg", "Used unit from the front"),
    ("UREAR", "imageflux_2026_12_24_18_37_39.jpg", "Used unit from the rear"),
    ("URIGHT", "imageflux_2026_12_24_18_37_54.jpg", "Used unit: right end with the jacks"),
    ("ULEFT", "imageflux_2026_12_24_18_38_08.jpg", "Used unit: left end"),
    ("UNDER", "marktplaats_35ee59c7-87e9-4dad-9164-2621a53a25cb.jpg", "Used unit: the whole underside"),
    ("SIDE", "pcdn_numark-mixtrack-pro-ii-side.jpg", "Review photo: right end straight on"),
    ("RSOCK", "pcdn_mixtrack-pro-2-audio-output-usb.jpg", "Review photo: rear sockets"),
    ("RMIX", "pcdn_mixtrack-pro-2-mixing-section.jpg", "Review photo: mixer close up, 2000 px"),
    ("RJOG", "pcdn_mixtrack-pro-ii-jog-and-pads.jpg", "Review photo: wheel and pads"),
    ("RBROWSE", "pcdn_browse-section-mixtrack-pro-ii.jpg", "Review photo: browse section"),
):
    P.source(k, f, title=t)
for k, m, t in (
    ("CAPSHOP", "vr-knob-chxf-painting-2__87017.1544686549.jpg", "Spare part PT1110646201, channel fader cap"),
    ("CAPSHOP2", "vr-crossfader-knob-3__94708.1544686549.jpg", "Spare part PT1110646301, crossfader cap"),
    ("KNOBSHOP", "knob-medv-painting-2__65302.1544686550.jpg", "Spare part PT1110646401, mixer knob"),
    ("KEYSHOP", "yhst-15436568105612_2268_7664421__81345.1544686135.jpg", "Spare part PT1110622701, transport keys"),
    ("ROUNDSHOP", "yhst-15436568105612_2272_9823006__40827.1544686140.jpg", "Spare part PT1110631601, round key"),
    ("POTSHOP", "channel-pitch-slide-pot-2__64566.1544686568.jpg", "Spare part VRS10304525, slide potentiometer"),
    ("JACKBOARD", "sb-pcb-assembly-headphone-board-numark-3__52121.1544686179.jpg", "Spare part TWPC12C014B11, headphone board"),
    ("IOBOARD", "i-o-sb-pcb-assembly-2__66933.1544686563.jpg", "Spare part TWPC12C01411, input and output board"),
):
    P.source(k, "bigcommerce_" + m, title=t)
T = P.drawing("work/top.json", "TOP")


def S(x, y, w, tol=0.7):
    """the drawn shape centred at x, y that is w wide"""
    L = [f for f in T.F.values() if abs(f["x"] - x) < tol and abs(f["y"] - y) < tol and abs(f["w"] - w) < 0.4]
    if not L:
        raise SystemExit(f"no shape {w} wide at {x},{y}")
    return T[min(L, key=lambda f: abs(f["w"] - w) + 0.3 * math.hypot(f["x"] - x, f["y"] - y))["id"]]


box_ = lambda w, h, tol=0.3: Shape(dict(w=w, h=h), "TOP", "drw", tol, "drawn outline")
ren = lambda v, how, tol=0.3: photo(v, "REAR", how + " (3.56 px a mm at the rear wall, corrected for the depth)", tol)
und = lambda v, how, tol=2.0: photo(v, "UNDER", how + "; camera solved from the case outline and nine mirrored pairs, 1 px", tol)
hgt = lambda v, how, tol=0.4: photo(v, "HERO2+SHERO", how, tol)
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D = pub(464.8, "SPEC", "18.3 inches", 1.3), drw(
    263.3, "TOP", "case outline without sockets, scaled to the width; published 10.4 inches", 0.6
)
ZB = 1.5  # case above the desk
CH = 34.0  # case height, lowest level to the top face
H, FOOT = ren(35.5, "top face above the desk: case 34.0 plus the feet", 1.0), est(
    3.0, "pad in its sunk ring; it stands about 1.5 mm out", 1.0
)
P.identity = dict(
    brand="Numark",
    model="Mixtrack Pro II",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2013, "SPEC", "review of March 2013"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black top, silver case"],
)
XC, YC = float(W) / 2, float(D) / 2
FEET = [(55.1, 44.2), (409.7, 44.2), (55.1, 219.4), (409.7, 219.4)]
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(22.1, "TOP", "case outline", 0.3),
    published=dict(
        width_mm=pub(464.8, "SPEC", "18.3 inches"),
        depth_mm=pub(264.2, "SPEC", "10.4 inches"),
        height_mm=pub(50.8, "SPEC", "2.0 inches, with the knobs"),
        weight_kg=pub(2.13, "SPEC", "4.7 lb"),
    ),
    measured=dict(
        overall_width_mm=drw(471.8, "TOP", "with the MIC GAIN knob"),
        overall_depth_mm=drw(269.0, "TOP", "with the RCA sockets"),
        wall_lower_edge_z_mm=ren(12.3, "where the wall turns into the curved underside", 0.6),
        black_top_h_mm=ren(2.7, "black edge under the top face", 0.3),
    ),
    feet=dict(
        count=4,
        dia_mm=21.9,
        centres_mm=[list(q) for q in FEET],
        note="four round rubber pads in silver rings, read off a photo of the underside",
    ),
    engine=dict(
        body_color="#b4b6b9",
        face_color="#b4b6b9",
        top_color="#1b1b1d",
        legend_color="#e4e6e8",
        legend_dim_color="#c9c9cb",
        top_roughness=0.42,
        top_metalness=0.3,
    ),
    modules=[
        dict(id="deck_left", x=[5.0, 181.4], finish="black, fine brushed lines from left to right"),
        dict(id="mixer", x=[181.4, 283.6], finish="the same"),
        dict(id="deck_right", x=[283.6, 459.8], finish="the same"),
    ],
)
P.materials = [
    dict(
        part="top",
        material="black film or thin sheet with a brushed grain (est)",
        finish="satin, fine brushed lines from left to right",
        color="#1b1b1d",
        src="D3+D4+UDECK",
    ),
    dict(
        part="case", material="ABS with silver paint (est)", finish="satin silver, fine sparkle", color="#b4b6b9", src="D1+REAR"
    ),
    dict(
        part="knobs and caps",
        material="plastic, metallic silver paint",
        finish="satin silver, bright top edge",
        color="#b9bbbd",
        src="D2+D3",
    ),
]
P.specs = dict(
    power="USB bus",
    audio_out="RCA pair, 6.35 mm and 3.5 mm headphones",
    jog="touch sensitive, not motorised",
    pads="8 a deck",
    weight_kg=2.13,
)
P.io = [
    dict(panel="rear", what="OUTPUT, RCA pair", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="right", what="headphones 3.5 mm", count=1),
    dict(panel="right", what="headphones 6.35 mm", count=1),
    dict(panel="right", what="MIC, 6.35 mm", count=1),
    dict(panel="right", what="MIC GAIN knob", count=1),
]
P.check("depth on the drawing against the published 10.4 inches", D, 264.2, "SPEC", 0.6)
P.check("RCA pitch on the drawing against the usual 14 mm", 259.61 - 245.52, 14.0, "TOP", 1.5)
P.check("overall height, desk to knob top", 35.5 + float(15.7), 50.8, "SPEC", 3.0)
P.check("centre screw of the underside against the middle of the case", 232.7, 232.4, "UNDER", 0.5)

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
UNDERC = [
    [24, 0.7],
    [15.2, 2.5],
    [9.9, 4.2],
    [4.4, 6.8],
    [1.3, 9.2],
    [0, 10.8],
]  # inset from the outline, height above the lowest level
TOPZ = CH - 2.7
apron = [
    [-58, 11.2],
    [-52, 10.4],
    [-46.5, 8.0],
    [-41.5, 4.6],
    [-37, 2.6],
    [-34.5, 2.2],
    [34.5, 2.2],
    [37, 2.6],
    [41.5, 4.6],
    [46.5, 8.0],
    [52, 10.4],
    [58, 11.2],
]
SCREWS = [
    (42.5, 8.7, 6.8),
    (178.4, 8.7, 6.8),
    (286.4, 8.7, 6.8),
    (422.3, 8.7, 6.8),
    (110.1, 62.9, 0),
    (354.7, 62.9, 0),
    (20.4, 133.5, 2.0),
    (232.4, 134.7, 0),
    (444.4, 133.5, 2.0),
    (91.5, 188.1, 0),
    (373.3, 188.1, 0),
    (20.1, 250.8, 5.4),
    (166.9, 250.1, 4.4),
    (297.9, 250.1, 4.4),
    (444.7, 250.8, 5.4),
]
P.part(
    "case",
    "Silver case: walls, shoulder and curved underside in one",
    "chassis",
    dict(w=W, d=D, h=est(31.3, "lowest level to the black top", 1.0)),
    dims=dict(
        corner_r=drw(22.1, "TOP", "case outline", 0.3),
        wall_h=ren(18.0, "shoulder edge to the lower edge of the wall", 0.6),
        shoulder_run=drw(1.85, "TOP", "outer line to the inner line of the bevel", 0.2),
        shoulder_h=ren(2.5, "bright bevel over the wall", 0.4),
        underside_curve_run=ren(24, "the ends curve in below the wall", 2),
        underside_curve_h=ren(10.8, "lower edge of the wall above the lowest level", 0.8),
        apron_w=ren(69, "flat lower edge behind the sockets", 1.5),
        apron_total_w=ren(114, "with both S-curves", 3),
        jack_plate_y0=photo(149, "SIDE", "fine joint line behind the MIC GAIN knob", 2),
        jack_plate_y1=photo(238, "SIDE", "fine joint line before the small jack", 2),
        socket_plate_x0=ren(192, "fine joint line", 1.5),
        socket_plate_x1=ren(266, "fine joint line", 1.5),
        screw_hole_dia=und(8.0, "mean of 15", 0.7),
        pocket_depth=est(2.0, "the black top sits in it", 1),
    ),
    profile=dict(
        kind="solids",
        what="heights from the lowest level of the case",
        c="photo",
        src="REAR+TOP",
        tol=0.8,
        solids=[
            dict(inset=[[30, 0]] + UNDERC + [[0, 28.8], [0.3, 29.3], [1.6, 31.0], [1.95, 31.3]], w=464.8, d=263.3, r=22.1),
            dict(
                pts=apron,
                d=19,
                at=[0, -YC + 9.5, 0],
                within=dict(side=[[-131.65, 2.2], [-131.65, 12], [-112.6, 12], [-112.6, 0.4], [-122, 2.2]], w=140),
            ),
            dict(box=[452, 250.5, 40], r=16, at=[0, 0, 13.5], cut=True),
        ]
        + [dict(cyl=[8.0, 6], at=[x - XC, y - YC, z - 3.2], cut=True) for x, y, z in SCREWS],
    ),
    look=dict(type="chassis"),
    material="ABS, silver paint (est)",
    colour="#b4b6b9",
    finish="satin silver, fine sparkle",
    detail=[
        "Upright wall 18 mm high; over it a bright bevel, below it the underside curves in to the flat bottom.",
        "At the rear the wall runs down behind the sockets between x 198 and 267 and rises on both sides in an S-shaped curve.",
        "The jacks on the right end and the sockets at the rear sit in flush plates with a hair-fine joint line.",
        "White rating label on the underside at x 191 to 273, y 57 to 128; barcode at x 203 to 273, y 143 to 159; date at x 243 to 273, y 163 to 172.",
        "Black maker lettering on the front, the rear and both ends: leave blank.",
    ],
    refs=[
        ("REAR", "rear wall, apron and underside curve"),
        ("TOP", "outline"),
        ("URIGHT", "right end with the jacks"),
        ("ULEFT", "left end"),
        ("UNDER", "underside"),
        ("SIDE", "right end straight on"),
        ("D1", "left end wall"),
    ],
    build=[
        "Rounded box from the inset profile.",
        "Add the rear apron with its S-curves.",
        "Hollow it for the black top.",
        "Fifteen round screw holes in the underside.",
    ],
    unknown=["wall thickness and ribs inside", "whether wall and bottom are one moulding"],
)
P.part(
    "top_frame",
    "Black edge of the top",
    "panel",
    dict(
        w=drw(460.5, "TOP", "line 2.15 mm inside the case"),
        d=drw(259.0, "TOP", "line 2.15 mm inside the case"),
        h=ren(2.7, "black band under the top face", 0.3),
    ),
    dims=dict(corner_r=drw(19.95, "TOP", "corner"), bevel_run=drw(2.87, "TOP", "line 2.15 to line 5.02", 0.2)),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+TOP",
        tol=0.4,
        solids=[
            dict(inset=[[0, -0.2], [0, 1.2], [2.4, 2.6], [2.86, 2.7]], w=460.5, d=259.0, r=19.95),
            dict(box=[454.8, 253.3, 10], r=17.1, at=[0, 0, 1.7], cut=True),
            dict(box=[446, 245, 10], r=12, at=[0, 0, -4], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#111113",
    finish="satin black, smooth",
    refs=[
        ("URIGHT", "step and bevel at the edge"),
        ("D2", "black edge from behind"),
        ("TOP", "two lines round the top"),
        ("ULEFT", "corner"),
    ],
    build=["Ring with an upright foot and a bevel up to the top face."],
    unknown=["how it is fixed"],
)
P.part(
    "top_plate",
    "Top plate, brushed black",
    "plate",
    dict(
        w=drw(454.8, "TOP", "line 5.02 mm inside the case"),
        d=drw(253.2, "TOP", "line 5.02 mm inside the case"),
        h=est(1.0, "thin sheet or film on a plate", 0.5),
    ),
    dims=dict(corner_r=drw(17.1, "TOP", "plate corners")),
    look=dict(type="plate"),
    material="brushed film or thin sheet (est)",
    colour="#1b1b1d",
    finish="satin black with fine brushed lines from left to right; white, silver-white and red print",
    refs=[
        ("D3", "brushed grain close up"),
        ("D4", "brushed grain and print"),
        ("TOP", "outline and openings"),
        ("FLAT", "whole top"),
        ("UDECK", "left deck of a used unit"),
    ],
    build=["Flat plate, corner radius 17.1.", "One opening for every control, see assembly.json.", "Anisotropic grain along x."],
    unknown=["true thickness"],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=und(21.9, "black pad", 0.8), h=FOOT),
    dims=dict(ring_dia=und(24.0, "silver ring round the pad", 0.8), stand_out=est(1.5, "pad below the ring", 0.7)),
    profile=dict(
        what="heights from the desk",
        kind="solids",
        c="photo",
        src="UNDER",
        tol=0.8,
        solids=[
            dict(rz=[[0, 0], [10.6, 0], [10.95, 0.4], [10.95, 3.0], [0, 3.0]]),
            dict(
                rz=[[10.95, 1.2], [11.7, 1.2], [12.0, 1.6], [12.0, 3.0], [10.95, 3.0], [10.95, 1.2]], colour="#c3c5c8", metal=True
            ),
        ],
    ),
    look=dict(type="foot"),
    material="rubber",
    colour="#101011",
    finish="matt",
    refs=[("UNDER", "four pads"), ("SIDE", "case close to the desk")],
    build=["Flat round pad in a fine silver ring."],
    unknown=["how far it stands out"],
)
P.part(
    "case_screw",
    "Case screw in its hole",
    "screw",
    dict(dia=est(5.5, "a pan head that fits the 8 mm hole", 1), h=est(2.0, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(hole_dia=und(8.0, "mean of 15", 0.7)),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("UNDER", "15 holes; a dark cross head shows in the front ones")],
    build=["Pan head with a cross recess, deep in its hole."],
    unknown=["head size"],
)
P.place("case", "case", XC, YC, ZB)
P.place("top_frame", "top_frame", XC, YC, float(H) - 2.7, parent="case")
P.place("top_plate", "top_plate", XC, drw(131.64, "TOP", "plate outline"), float(H) - 1.0, parent="case")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"foot_{i + 1}",
        und(x, "centre of the pad, mean of the mirrored pads"),
        und(y, "centre of the pad"),
        0,
        parent="case",
    )
for i, (x, y, z) in enumerate(SCREWS):
    P.place(
        "case_screw",
        f"case_screw_{i + 1}",
        und(x, "centre of the hole"),
        und(y, "centre of the hole"),
        est(ZB + z + 3, "near the floor of the hole", 3),
        parent="case",
        face="bottom",
    )

# ---- control pieces ------------------------------------------------------------------------------------------------------
RED, WHITE, GREEN, AMBER, SILVER = "#d8362f", "#dfe3e6", "#22d650", "#ffb020", "#b9bbbd"
flutes = lambda n, r, z0, z1, w, a0=0.5: [
    dict(cyl=[w, z1 - z0], at=[r * math.sin(2 * math.pi * (i + a0) / n), r * math.cos(2 * math.pi * (i + a0) / n), z0], cut=True)
    for i in range(n)
]
KH = 15.7
KZ = [[6.05, -1], [6.05, 1.5], [5.75, 2.3], [5.15, 3.6], [5.05, KH - 0.5], [4.75, KH], [4.0, KH], [3.8, KH - 0.3], [0, KH - 0.3]]


def knob(id, name, pointer, **k):
    line = (
        [
            dict(box=[0.5, 4.2, 0.5], at=[0, -2.4, KH - 0.35], cut=True),
            dict(box=[0.7, 1.2, KH - 1], at=[0, -5.5, 0.8], colour="#8f9193"),
        ]
        if pointer
        else []
    )
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=S(57.09, 18.29, 10.1).w,
            skirt_dia=S(57.09, 18.29, 12.1).w,
            h=hgt(KH, "top of the knobs on the solved pictures", 0.5),
        ),
        look=dict(
            type="knob",
            style="fluted metal" + ("" if pointer else " no_pointer"),
            cap_color="#c6c8ca",
            body_color=SILVER,
            ribs=11,
        ),
        dims=dict(
            opening_dia=S(57.09, 18.29, 13.1).w,
            top_rim_dia=S(57.09, 18.29, 7.9).w,
            top_dish_dia=S(57.09, 18.29, 7.0).w,
            foot_h=ren(1.8, "straight foot", 0.4),
            flare_h=ren(3.6, "top of the cone", 0.4),
            flute_count=drw(11, "TOP", "flutes counted: one every 32.7 degrees", 0),
            flute_w=photo(1.3, "D3", "against the top width", 0.4),
            **(
                dict(
                    pointer_w=photo(0.5, "D3", "cut line on the top", 0.2),
                    pointer_len=photo(4.2, "D3", "from the edge toward the middle", 0.5),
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
            src="REAR+D3",
            tol=0.4,
            solids=[dict(rz=KZ)] + flutes(11, 5.6, 3.9, KH + 1, 1.7) + line,
        ),
        material="plastic, metallic paint",
        colour=SILVER,
        finish="satin silver body, bright turned edge round a flat, finely blasted top",
        detail=[
            "Wide foot 12.1 mm, a short cone, then a straight body with 11 shallow flutes.",
            "It stands in a 13.1 mm round opening, black inside.",
        ]
        + (["The pointer is a fine rib down the side and a cut line on the top."] if pointer else []),
        motion=dict(
            kind="rotate", axis="z", range_deg=photo(290, "TOP", "end marks at about 215 and 145 degrees", 8) if pointer else None
        ),
        build=["Revolve the outline.", "Cut 11 flutes."] + (["Rib and cut line as pointer."] if pointer else []),
        **k,
    )


knob(
    "knob",
    "Mixer knob with a pointer line",
    True,
    refs=[
        ("D3", "knobs close up from behind"),
        ("D4", "tops and pointer lines"),
        ("TOP", "plan"),
        ("REAR", "side outline"),
        ("RMIX", "mixer knobs in a review photo"),
        ("KNOBSHOP", "the spare knob on its own"),
    ],
)
knob(
    "fx_knob",
    "Effect knob, endless, no pointer",
    False,
    refs=[
        ("D2", "four knobs from behind"),
        ("TOP", "plan with 11 flutes"),
        ("REAR", "side outline"),
        ("UDECK", "knobs of a used unit"),
    ],
)
BH = 17.4
P.part(
    "browse_knob",
    "BROWSE knob, endless, press",
    "encoder",
    dict(
        dia=S(232.4, 120.59, 16.7).w, skirt_dia=S(232.4, 120.59, 19.6).w, h=hgt(BH, "top of the knob on the solved pictures", 0.5)
    ),
    look=dict(type="encoder", style="large metal", cap_color="#c6c8ca", ribs=18),
    dims=dict(
        opening_dia=S(232.4, 120.59, 20.7).w,
        top_rim_dia=S(232.4, 120.59, 13.3).w,
        top_dish_dia=S(232.4, 120.59, 11.9).w,
        foot_h=ren(2.6, "straight foot", 0.5),
        flute_count=drw(18, "TOP", "flutes counted: one every 20 degrees", 0),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+D4",
        tol=0.5,
        solids=[
            dict(
                rz=[
                    [9.8, -1],
                    [9.8, 2.6],
                    [9.2, 3.5],
                    [8.5, 5.0],
                    [7.9, BH - 0.6],
                    [7.3, BH],
                    [6.6, BH],
                    [6.3, BH - 0.4],
                    [0, BH - 0.4],
                ]
            )
        ]
        + flutes(18, 8.75, 5.4, BH + 1, 1.6),
    ),
    material="plastic, metallic paint",
    colour=SILVER,
    finish="satin silver, flat blasted top inside a bright rim",
    detail=["Built like the small knobs, 1.65 times as wide."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[
        ("D4", "knob close up"),
        ("D3", "from behind"),
        ("TOP", "plan with 18 flutes"),
        ("RBROWSE", "browse section"),
        ("REAR", "side outline"),
    ],
    build=["Revolve the outline.", "Cut 18 flutes."],
    unknown=["detents per turn"],
)
PAD_H, KEY_H, BLK_H, RND_H = 4.1, 1.8, 0.7, 1.8
P.part(
    "pad",
    "Square pad with a lit body",
    "pad",
    dict(
        w=drw(28.0, "TOP", "middle outline of the pad"),
        d=drw(28.0, "TOP", "middle outline of the pad"),
        h=hgt(PAD_H, "top edge of the pads on the solved pictures", 0.4),
        corner_r=drw(1.6, "TOP", "corner"),
    ),
    dims=dict(
        opening_w=S(57.09, 47.93, 29.2).w,
        opening_d=S(57.09, 47.93, 29.2).h,
        opening_corner_r=drw(2.0, "TOP", "corner of the opening"),
        top_w=S(91.8, 47.93, 26.9).w,
        top_d=S(91.8, 47.93, 26.9).h,
        travel=est(0.6, "rubber dome or tact switch", 0.4),
    ),
    look=dict(type="performance_pad", style="framed pad_rgb", hole=dict(w=29.2, d=29.1)),
    colour="#8fa3b3",
    profile=dict(
        kind="solids",
        c="photo",
        src="D2+D3",
        tol=0.4,
        solids=[
            dict(
                inset=[[0, -1.5], [0, PAD_H - 0.5], [0.35, PAD_H - 0.1], [0.56, PAD_H - 0.05]],
                w=28.0,
                d=28.0,
                r=1.6,
                colour="#8fa3b3",
                glow=0.2,
            ),
            dict(box=[26.85, 26.8, 0.06], r=1.0, at=[0, 0, PAD_H - 0.06], colour="#2b2c2e"),
        ],
    ),
    material="translucent grey-blue plastic with a matt black top layer",
    finish="matt dark grey top, milky grey-blue sides",
    motion=dict(kind="press", axis="z", travel_mm=est(0.6, "rubber dome or tact switch", 0.4)),
    light=dict(colour="amber-yellow", where="the sides and a fine line round the top"),
    detail=["Off, the sides are milky grey-blue; lit, they glow amber-yellow and light the plate round them."],
    refs=[
        ("D2", "pads close up, off"),
        ("D3", "pads lit and off"),
        ("TOP", "plan"),
        ("UDECK", "pads of a used unit"),
        ("RJOG", "pads beside the wheel"),
    ],
    build=["Rounded block of milky plastic.", "Matt black layer on top, 0.6 mm in from the edge."],
)
P.part(
    "key_transport",
    "Transport key (SYNC, CUE, PLAY, STUTTER)",
    "button",
    dict(
        w=drw(21.9, "TOP", "middle outline", 0.4),
        d=drw(12.1, "TOP", "middle outline", 0.4),
        h=hgt(KEY_H, "top of the keys on the solved pictures", 0.4),
        corner_r=drw(1.2, "TOP", "corner"),
    ),
    dims=dict(
        opening_w=S(43.37, 245.41, 23.3).w,
        opening_d=S(43.37, 245.41, 23.3).h,
        opening_corner_r=drw(1.5, "TOP", "corner of the opening"),
        label_w=S(43.37, 245.41, 20.8).w,
        label_d=S(43.37, 245.41, 20.8).h,
        travel=est(0.4, "tact switch", 0.3),
    ),
    look=dict(type="button", style="framed lit_text", hole=dict(w=23.3, d=13.5), light=GREEN),
    colour="#77838e",
    profile=dict(
        kind="solids",
        c="photo",
        src="HERO2+SHERO",
        tol=0.4,
        solids=[
            dict(
                inset=[[0, -1.5], [0, KEY_H - 0.5], [0.4, KEY_H - 0.1], [0.55, KEY_H - 0.05]],
                w=21.9,
                d=12.1,
                r=1.2,
                colour="#77838e",
                glow=0.2,
            ),
            dict(box=[20.8, 10.76, 0.06], r=0.5, at=[0, 0, KEY_H - 0.06], colour="#161718"),
        ],
    ),
    material="translucent grey plastic with a black printed top",
    finish="satin; the frame and the lettering are clear and light up",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    light=dict(colour="SYNC amber, CUE red, PLAY green, STUTTER yellow-green", where="edge frame and lettering"),
    detail=["Off, frame and lettering are smoky grey-blue."],
    refs=[
        ("HERO", "keys off and PLAY lit"),
        ("ANGLE", "all lit"),
        ("FLAT", "colours of the four keys"),
        ("TOP", "plan"),
        ("UFRONT", "keys of a used unit"),
    ],
    build=["Rounded block of smoky plastic.", "Black field on top, lettering cut out."],
)
P.part(
    "key_black",
    "Black oblong key (LOAD A, BACK, LOAD B, SHIFT)",
    "button",
    dict(
        w=drw(15.4, "TOP", "middle outline", 0.4),
        d=drw(7.5, "TOP", "middle outline", 0.4),
        h=hgt(BLK_H, "top of the keys on the solved pictures", 0.4),
        corner_r=drw(0.7, "TOP", "corner"),
    ),
    dims=dict(
        opening_w=S(199.2, 152.63, 16.4).w,
        opening_d=S(199.2, 152.63, 16.4).h,
        opening_corner_r=drw(1.0, "TOP", "corner of the opening"),
        top_w=drw(14.1, "TOP", "inner outline", 0.3),
        travel=est(0.4, "tact switch", 0.3),
    ),
    look=dict(type="button", style="plain", hole=dict(w=16.4, d=8.3), cap_color="#1c1c1e"),
    colour="#1c1c1e",
    profile=dict(
        kind="solids",
        c="photo",
        src="D4",
        tol=0.4,
        solids=[dict(inset=[[0, -1.5], [0, BLK_H - 0.5], [0.3, BLK_H - 0.12], [0.65, BLK_H]], w=15.4, d=7.5, r=0.7)],
    ),
    material="black plastic",
    finish="satin black, no print, no light",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=[
        ("D4", "LOAD, BACK and SHIFT keys close up"),
        ("D3", "from behind"),
        ("TOP", "plan"),
        ("RMIX", "keys in a review photo"),
    ],
    build=["Low rounded block with a soft edge."],
)


def round_key(id, name, a, b, c, h, colour, lit, refs, z, **k):
    P.part(
        id,
        name,
        "button",
        dict(dia=b, h=h),
        dims=dict(opening_dia=a, top_dia=c),
        look=dict(
            dict(type="button", style="round_icon", hole_dia=plain(a), cap_color=colour), **({"light": lit} if lit else {})
        ),
        colour=colour,
        light=dict(colour=lit, where="the outer ring") if lit else None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
        refs=refs,
        profile=dict(kind="solids", c="photo", src="D4+D2", tol=0.4, solids=z),
        build=["Low cylinder with a soft edge in a round opening."],
        **k,
    )


round_key(
    "key_round",
    "Round key with a lit ring (headphone CUE, SCRATCH)",
    S(199.2, 130.22, 9.3).w,
    S(199.2, 130.22, 8.0).w,
    S(199.2, 130.22, 7.0).w,
    hgt(RND_H, "top of the keys on the solved pictures", 0.5),
    "#77838e",
    "#ff3b30",
    [
        ("D4", "CUE keys close up"),
        ("D3", "CUE key from behind"),
        ("TOP", "plan"),
        ("HERO", "SCRATCH lit red"),
        ("UDECK", "SCRATCH key off"),
    ],
    [
        dict(
            rz=[[4.0, -1.5], [4.0, RND_H - 0.9], [3.7, RND_H - 0.4], [3.1, RND_H - 0.1], [2.9, RND_H - 0.1]],
            colour="#77838e",
            glow=0.2,
        ),
        dict(cyl=[5.8, 0.08], at=[0, 0, RND_H - 0.1], colour="#141415"),
    ],
    material="smoky translucent plastic with a black dot printed on top",
    finish="satin",
)
round_key(
    "key_bend",
    "Black round key (PITCH BEND)",
    S(16.85, 18.29, 9.1).w,
    S(16.85, 18.29, 8.0).w,
    S(16.85, 18.29, 7.0).w,
    hgt(RND_H, "the same height as the round keys; black in the rear view", 0.5),
    "#161617",
    None,
    [("D2", "two keys from behind"), ("ULEFT", "two keys close up"), ("TOP", "plan"), ("URIGHT", "right deck")],
    [dict(rz=[[4.0, -1.5], [4.0, RND_H - 0.6], [3.8, RND_H - 0.15], [3.4, RND_H], [0, RND_H]], colour="#161617")],
    material="black plastic",
    finish="satin black",
)
P.part(
    "led",
    "Round lamp window",
    "led",
    dict(dia=S(69.16, 100.69, 3.0).w, h=est(0.3, "level with the plate or a hair above", 0.2)),
    dims=dict(hole_dia=S(69.16, 100.69, 3.1).w),
    look=dict(type="led"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        solids=[dict(rz=[[1.5, -1], [1.5, 0.15], [1.2, 0.28], [0, 0.3]], colour="#74818d", glow=0.2)],
    ),
    light=dict(colour=AMBER, where="whole window"),
    material="smoky lens",
    colour="#74818d",
    finish="satin",
    refs=[("D4", "FILE lamp close up"), ("UDECK", "lamps of a used unit"), ("TOP", "places"), ("HERO", "lamps lit amber")],
    build=["Small round window."],
)
# jog wheel
JH, RH, PH = 7.4, 6.85, 7.4  # top of the wheel edge, lit ring, plate, above the panel
RIM = [
    [64.85, 0.6],
    [64.85, 1.6],
    [64.3, 2.4],
    [57.6, JH - 0.5],
    [56.6, JH - 0.1],
    [55.2, JH],
    [54.5, JH - 0.1],
    [54.33, RH],
    [0, RH],
]
g = 24


def groove(i):
    """one hollow: a round bar laid along the slope, 8.5 wide and 1.0 deep where it cuts, leaning over by the drawn 16 degrees"""
    a = math.radians(1.4 + 4 + 15 * i)
    s = math.atan2(JH - 0.5 - 2.4, 6.7)
    k = -math.radians(16)
    R_, off = 9.5, 8.5
    n = (math.sin(s), math.cos(s))
    r, z = 60.95 + off * n[0], (JH - 0.5 + 2.4) / 2 + off * n[1]
    ax = [
        math.cos(s) * (-math.cos(a) * math.cos(k) - math.sin(a) * math.sin(k)),
        math.cos(s) * (math.sin(a) * math.cos(k) - math.cos(a) * math.sin(k)),
        math.sin(s),
    ]
    return dict(
        cyl=[2 * R_, 14], at=[r * math.cos(a) - 7 * ax[0], -r * math.sin(a) - 7 * ax[1], z - 7 * ax[2]], axis=ax, cut=True
    )


P.part(
    "jog_rim",
    "Jog wheel body with 24 scallops",
    "jog",
    dict(
        dia=S(91.8, 169.53, 129.7).w,
        h=hgt(JH, "upper edge of the wheel; the front view gives 7.4, the view from the right 6.6", 0.7),
        hub_dia=drw(36.6, "TOP", "middle field"),
        recess_dia=est(131.0, "dark gap round the wheel", 0.6),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped metal",
        top_finish="vinyl",
        top_color="#17171a",
        rim_color="#c0c2c5",
        hub_color="#17171a",
        scallops=24,
        scallop_len_mm=8.5,
    ),
    dims=dict(
        opening_dia=est(131.0, "dark gap round the wheel", 0.6),
        ring_line_dia=S(91.8, 169.53, 108.66).w,
        scallop_count=drw(24, "TOP", "hollows counted: one every 15 degrees", 0),
        hollow_w=drw(8.5, "TOP", "hollow at the outer edge, half of the period", 0.5),
        first_mark_deg=drw(1.4, "TOP", "from +x toward the player", 0.5),
        skew_deg=drw(16, "TOP", "each hollow leans over toward the inside", 3),
        slope_run=drw(7.2, "TOP", "outer edge to the upper edge", 0.6),
        hollow_depth=photo(1.0, "D2", "against the hollow width", 0.5),
    ),
    profile=dict(
        kind="solids", base="top face", c="photo", src="D2+TOP", tol=0.6, solids=[dict(rz=RIM)] + [groove(i) for i in range(24)]
    ),
    material="plastic, metallic silver paint",
    colour="#c0c2c5",
    finish="satin silver",
    detail=[
        "The sloping side carries 24 soft hollows that lean over like blades; between them flat ridges of the same width. The upper edge of the slope is wavy for that reason.",
        "Inside the upper edge a red ring lights up, then comes the black plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the plate senses the hand"),
    refs=[
        ("D2", "wheel side close up"),
        ("D4", "hollows and lit ring"),
        ("TOP", "plan with 24 hollows"),
        ("UDECK", "wheel from above"),
        ("RJOG", "wheel edge"),
        ("HERO", "wheel at an angle"),
    ],
    build=[
        "Revolve the outline.",
        "Model 24 leaning hollows on the slope, 1 mm deep, soft edges.",
        "Lay the lit ring and the black plate into the top.",
    ],
    unknown=["how deep it goes below the panel"],
)
P.part(
    "jog_light_ring",
    "Lit ring in the wheel",
    "ring",
    dict(dia=S(91.8, 169.53, 108.66).w, h=est(0.6, "level with the plate", 0.3)),
    dims=dict(inner_dia=drw(104.6, "TOP", "edge of the grooved plate")),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[dict(rz=[[52.3, 0], [54.25, 0], [54.25, 0.4], [53.9, 0.6], [52.3, 0.6], [52.3, 0]], colour="#a9b7c4", glow=0.5)],
    ),
    look=dict(type="ring"),
    light=dict(colour="#ff2a24", where="the whole ring"),
    material="translucent plastic",
    colour="#a9b7c4",
    finish="satin; pale grey-blue when off",
    refs=[("D4", "ring lit red"), ("UDECK", "ring off"), ("HERO", "ring lit"), ("TOP", "circles 108.7 and 104.6")],
    build=["Flat ring, emissive red."],
)


def ridges():
    out = []
    for r in (43.2, 34.6, 27.5, 22.6):
        out.append(dict(rz=[[r - 0.5, 0.95], [r + 0.5, 0.95], [r + 0.5, 2], [r - 0.5, 2], [r - 0.5, 0.95]], cut=True))
    return out


P.part(
    "jog_plate",
    "Touch plate, grooved like a record",
    "jog",
    dict(dia=drw(104.6, "TOP", "edge of the grooves"), h=est(1.2, "thin plate", 0.5)),
    dims=dict(
        hub_dia=drw(36.6, "TOP", "middle field"),
        groove_ring_r=[43.2, 34.6, 27.5, 22.6],
        blade_count=drw(180, "TOP", "curved fine ridges round the plate, one every 2 degrees", 6),
        blade_depth=est(0.2, "fine relief", 0.1),
        sign_hole_dia=S(91.8, 169.53, 6.6).w,
    ),
    look=dict(type="jog_plate", style="vinyl"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[dict(rz=[[0, 0], [52.2, 0], [52.2, 1.0], [52.0, 1.2], [18.5, 1.2], [18.3, 0.9], [0, 0.9]], colour="#17171a")]
        + ridges(),
    ),
    material="hard black plastic",
    colour="#17171a",
    finish="satin black; fine curved ridges catch the light in fans",
    detail=[
        "About 180 fine ridges bow from the middle field to the edge; four smooth rings at radius 43.2, 34.6, 27.5 and 22.6 break them like the bands of a record.",
        "In the middle a field 36.6 mm wide with the round maker sign in polished metal look: leave the sign blank.",
    ],
    refs=[("UDECK", "plate from above"), ("RJOG", "ridges close up"), ("D2", "plate at an angle"), ("TOP", "every ridge drawn")],
    build=["Flat disc.", "Bump map: curved ridges, 2 degrees apart, broken by four rings.", "Leave the middle sign blank."],
    unknown=["thickness", "depth of the ridges"],
)
P.part(
    "jog_well",
    "Dark floor under the jog",
    "panel",
    dict(dia=est(131.5, "closes the opening of the jog", 1), h=est(1, "not visible", 0.5)),
    look=dict(type="plate"),
    material="not seen",
    colour="#050505",
    finish="dark",
    refs=[("UDECK", "dark gap round the wheel"), ("TOP", "place")],
    build=["Only a dark disc below the wheel."],
)
# faders
FH = 15.3
CAPS = [
    [-4.5, 0.6],
    [-4.5, 1.5],
    [-3.9, 6],
    [-3.35, FH - 1.2],
    [-2.9, FH - 0.1],
    [-2.6, FH],
    [-1.15, FH],
    [-0.95, FH - 0.8],
    [0.95, FH - 0.8],
    [1.15, FH],
    [2.6, FH],
    [2.9, FH - 0.1],
    [3.35, FH - 1.2],
    [3.9, 6],
    [4.5, 1.5],
    [4.5, 0.6],
]
cap = lambda: dict(
    w=drw(20.2, "TOP", "cap outline, x 13.45 to 33.6"),
    d=drw(9.05, "TOP", "cap outline, y 65.85 to 74.9"),
    h=hgt(FH, "top of the caps on the solved pictures", 0.5),
    color=SILVER,
    finish="metallic",
    shape="fin",
    line=True,
    line_color="#8f9193",
)
P.part(
    "fader_cap",
    "Fader cap, silver (pitch, channel, master, crossfader)",
    "fader_cap",
    dict(cap=cap()),
    look=dict(type="channel_fader", style="metal"),
    dims=dict(
        top_d=drw(6.4, "TOP", "top edges, y 67.18 to 73.57", 0.4),
        groove_w=drw(2.0, "TOP", "hollow between the two edges, y 69.4 to 71.4", 0.4),
        notch_len=drw(4.5, "TOP", "round-ended notch that runs in from each end", 0.4),
        notch_w=drw(1.0, "TOP", "notch", 0.2),
        clearance=est(0.6, "gap to the panel", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="end outline pulled along the width",
        c="photo",
        src="REAR+TOP",
        tol=0.5,
        solids=[dict(side=CAPS, w=20.0, round=0.25)]
        + [dict(box=[4.5, 1.0, FH + 2], at=[q * 8.3, 0, -0.5], cut=True) for q in (1, -1)],
    ),
    material="plastic, metallic silver paint",
    colour=SILVER,
    finish="satin silver",
    detail=[
        "Block that narrows upward; a hollow runs along the top between two rounded edges.",
        "At each end a round-ended notch 4.5 mm long marks the middle line and runs down the end face.",
    ],
    motion=dict(kind="slide", travel_mm=est(45, "usual 45 mm slider; the scale is 45 mm long", 1)),
    refs=[
        ("ULEFT", "pitch cap from its end"),
        ("UFRONT", "crossfader cap from its end"),
        ("UDECK", "pitch cap from above"),
        ("D3", "caps from behind"),
        ("TOP", "plan"),
        ("REAR", "height"),
        ("CAPSHOP", "the spare cap on its own"),
        ("POTSHOP", "the slider under it"),
    ],
    build=["Pull the end outline along 20 mm.", "Cut the notches at both ends.", "Round all edges 0.25 mm."],
    unknown=["stem under the cap"],
)
# sockets
P.part(
    "rca",
    "RCA socket",
    "socket",
    dict(dia=drw(8.35, "TOP", "barrel, seen from above"), protrude=drw(5.73, "TOP", "out of the rear wall")),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        pitch=drw(14.09, "TOP", "245.52 to 259.61", 0.1),
        bush_dia=ren(9.8, "black ring round the barrel", 0.4),
        pin_hole_dia=ren(3.0, "dark hole", 0.4),
    ),
    material="nickel barrel, plastic insert",
    colour="red R, white L",
    finish="nickel",
    standard="rca-panel-jack",
    refs=[
        ("REAR", "both sockets"),
        ("RSOCK", "sockets in a review photo"),
        ("UREAR", "they stand out of the wall"),
        ("TOP", "barrels from above"),
    ],
    build=["Black bush, nickel barrel, coloured ring, dark hole."],
)
P.part(
    "rca_screw",
    "Screw of the RCA block",
    "screw",
    dict(dia=ren(5.6, "head", 0.4), h=est(1.6, "round head", 0.5)),
    look=dict(type="screw"),
    material="steel",
    colour="#b5b7b9",
    finish="nickel",
    refs=[("REAR", "cross-head screw between the sockets"), ("UREAR", "the same screw")],
    build=["Round head with a cross recess, on the wall."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=ren(12.6, "black frame", 0.4), hgt=ren(11.2, "black frame", 0.4), recess=est(0.5, "nearly level with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, black plastic tongue",
    colour="#b9bbbd",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[
        ("REAR", "socket straight on"),
        ("UREAR", "plated shell"),
        ("RSOCK", "review photo"),
        ("SIDEP", "drawing of the rear panel"),
    ],
    build=["Shared USB-B socket with a black tongue."],
)
P.part(
    "jack_635",
    "6.35 mm jack",
    "socket",
    dict(dia=drw(10.8, "SIDEP", "outer ring", 0.6), protrude=est(0.6, "ring in front of the wall", 0.4)),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(bush_dia=photo(9.0, "URIGHT", "metal cone against the ring", 0.5), hole_dia=pub(6.35, "SPEC", "1/4 inch")),
    material="nickel bush, black ring",
    colour="#cfc7ae",
    finish="bright metal cone",
    standard="jack-6.35-panel",
    refs=[
        ("URIGHT", "both jacks close up"),
        ("SIDE", "right end straight on"),
        ("SIDEP", "drawing of the side panel"),
        ("HERO2", "right end"),
        ("JACKBOARD", "the jacks on their board"),
    ],
    build=["Black ring, metal cone, dark hole."],
)
P.part(
    "jack_35",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=drw(10.3, "SIDEP", "silver dish round the jack", 0.8), protrude=est(0.2, "level with the wall", 0.2)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(bush_dia=photo(6.8, "URIGHT", "black ring against the dish", 0.5), hole_dia=pub(3.5, "SPEC", "1/8 inch")),
    material="black plastic in a silver dish",
    colour="#0f0f10",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("URIGHT", "small jack close up"), ("SIDE", "right end straight on"), ("SIDEP", "drawing of the side panel")],
    build=["Silver dish, black ring, dark hole."],
)
P.part(
    "mic_knob",
    "MIC GAIN knob",
    "knob",
    dict(dia=drw(10.55, "TOP", "y 161.54 to 172.09"), protrude=drw(7.0, "TOP", "out of the right end")),
    look=dict(type="knob", style="smooth", body_color="#a4a7ab"),
    dims=dict(
        chamfer=drw(1.0, "TOP", "front edge", 0.3),
        clearance_hole_dia=photo(11.8, "URIGHT", "dark gap round the knob", 0.6),
        notch_w=drw(1.0, "TOP", "pointer notch in the face", 0.2),
        notch_depth=drw(0.75, "TOP", "pointer notch", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[
            dict(rz=[[5.27, -1], [5.27, 5.85], [4.3, 6.95], [0, 6.95]]),
            dict(box=[1.0, 3.2, 1.5], at=[0, -2.9, 6.2], cut=True),
        ],
    ),
    material="plastic",
    colour="#a4a7ab",
    finish="satin light grey, finely ribbed side, smooth chamfer",
    motion=dict(kind="rotate", axis="x", range_deg=est(300, "usual potentiometer", 15)),
    refs=[("URIGHT", "knob close up"), ("TOP", "outline from above"), ("SIDE", "face straight on"), ("HERO2", "right end")],
    build=["Ribbed cylinder with a chamfer, pointer notch in the face."],
)

# ---- placement: decks ----------------------------------------------------------------------------------------------------
zf = float(H)
DK = dict(
    deck_left=dict(dx=0.0, j=91.8, tr=(43.37, 75.58, 107.78, 139.98), pb=(16.85, 30.93), slot=23.9, led=37.37, cap=70.4),
    deck_right=dict(
        dx=246.49, j=373.0, tr=(324.57, 356.78, 388.97, 421.18), pb=(433.87, 447.95), slot=440.9, led=427.44, cap=70.4
    ),
)
PX = (57.09, 91.8, 126.51, 161.22)
for s, q in DK.items():
    dx = q["dx"]
    L = s == "deck_left"
    for i, x in enumerate(q["pb"]):
        P.put(
            "key_bend",
            f'{s}.pitch_bend_{("minus", "plus")[i]}',
            S(x, 18.29, 9.1),
            s,
            f'Pitch bend {("down", "up")[i]}',
            group_label="PITCH BEND",
            sublabel=("KEYLOCK", "RANGE")[i],
            manual_ref=str(11 + i),
        )
    for i, x in enumerate(PX):
        x = x + dx
        t = ("FX1", "FX2", "FX3", "TAP")[i]
        P.put(
            "fx_knob",
            f'{s}.{("fx1_knob", "fx2_knob", "fx3_knob", "beats")[i]}',
            S(x, 18.29, 13.1),
            s,
            ("Effect 1 amount", "Effect 2 amount", "Effect 3 amount", "Beats multiplier")[i],
            label="BEATS" if i == 3 else "SELECT",
            manual_ref="15" if i == 3 else "14",
        )
        P.put(
            "pad",
            f"{s}.pad{i + 1}",
            S(x, 47.93, 29.2),
            s,
            ("FX 1 on / off", "FX 2 on / off", "FX 3 on / off", "Tap tempo")[i],
            label=t,
            photo_color=AMBER,
            manual_ref=str(20 + i),
        )
        P.put(
            "pad",
            f"{s}.pad{i + 5}",
            S(x, 82.6, 29.2),
            s,
            ("Loop in", "Loop out", "Reloop", "Loop half")[i],
            sublabel=("LOOP IN", "OUT", "RELOOP", "1/2X")[i],
            photo_color=AMBER,
            manual_ref=str(16 + i),
        )
        if i < 3:
            P.put(
                "led",
                f'{s}.lamp_{("loop", "sample", "cue")[i]}',
                S(x + 12.07, 100.69, 3.0),
                s,
                ("Looping mode lamp", "Sample mode lamp", "Hot cue mode lamp")[i],
                side_label=("LOOP", "SAMPLE (S)", "CUE (C)")[i],
            )
    P.put("led", f"{s}.lamp_pitch", S(q["led"], 65.27, 3.0), s, "Pitch centre lamp")
    jc = S(q["j"], 169.53, 129.7)
    P.put("jog_rim", f"{s}.jog", jc, s, "Jog wheel", manual_ref="8")
    P.place("jog_light_ring", f"{s}.jog_light", jc.x, jc.y, zf + RH - 0.05, parent=f"{s}.jog")
    P.place("jog_plate", f"{s}.jog_plate", jc.x, jc.y, zf + PH - 1.2, parent=f"{s}.jog")
    P.place("jog_well", f"{s}.jog_well", jc.x, jc.y, zf - 3.0)
    P.put("key_black", f"{s}.shift", S(161.22 if L else 303.58, 118.97, 16.4), s, "Shift", label="SHIFT", manual_ref="4")
    P.put(
        "key_round", f"{s}.scratch", S(161.22 if L else 303.58, 215.33, 9.3), s, "Scratch mode", label="SCRATCH", manual_ref="9"
    )
    for x, n, t, r, c in zip(
        q["tr"],
        ("sync", "cue", "play", "stutter"),
        ("SYNC", "CUE", None, "STUTTER"),
        (13, 7, 5, 32),
        (AMBER, "#ff3b30", GREEN, "#b8e62a"),
    ):
        a = (
            S(x, 245.45, 23.3)
            if x not in (139.98,)
            else (drw(139.98, "TOP", "middle of the key"), drw(245.5, "TOP", "middle of the key"))
        )
        P.put(
            "key_transport",
            f"{s}.{n}",
            a,
            s,
            dict(sync="Sync", cue="Cue", play="Play / pause", stutter="Stutter")[n],
            light=c,
            manual_ref=str(r),
            **(dict(cap_text=t) if t else dict(cap_icon="play triangle and two pause bars")),
        )
    P.put(
        "fader_cap",
        f"{s}.pitch",
        (drw(q["slot"] - 0.4 if L else 441.3, "TOP", "middle of the cap"), drw(q["cap"], "TOP", "cap as drawn")),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=q["slot"], y0=38.9, y1=91.7, w=2.75),
        scale=dict(
            x0=round(q["slot"] - 12.1 if L else 428.75, 1),
            x1=round(q["slot"] + 11.55 if L else 452.5, 1),
            y0=42.5,
            y1=88.0,
            ticks=11,
            major_every=5,
        ),
        manual_ref="10",
    )
# ---- placement: mixer ----------------------------------------------------------------------------------------------------
for c, x in ((1, 199.2), (2, 265.6)):
    for y, t, r in ((47.82, "TREBLE", 27), (73.95, "MID", 28), (100.08, "BASS", 29)):
        P.put(
            "knob",
            f"mixer.{t.lower()}_{c}",
            S(x, y, 13.1),
            "mixer",
            f'{t.title()}, channel {"AB"[c - 1]}',
            sublabel=t,
            manual_ref=str(r),
        )
    P.put(
        "key_round",
        f"mixer.cue_{c}",
        S(x, 130.22, 9.3),
        "mixer",
        f'Headphone cue, channel {"AB"[c - 1]}',
        label="CUE",
        manual_ref="6",
    )
    P.put(
        "key_black",
        f"mixer.load_{c}",
        S(x, 152.63, 16.4),
        "mixer",
        f'Load to deck {"AB"[c - 1]}',
        label=f'LOAD {"AB"[c - 1]}',
        manual_ref="2",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (drw(x, "TOP", "middle of the slot"), drw(200.6 if c == 1 else 190.7, "TOP", "cap as drawn")),
        "mixer",
        f'Channel fader {"AB"[c - 1]}',
        type="channel_fader",
        label=f'{"AB"[c - 1]} GAIN',
        slot=dict(x=x, y0=169.8, y1=222.7, w=2.72),
        scale=dict(x0=round(x - 12.8, 1), x1=round(x + 12.7, 1), y0=173.9, y1=218.9, ticks=10, major_every=9),
        manual_ref="24",
    )
for y, i, t, r in ((60.88, "cue_gain", "CUE GAIN", 30), (87.01, "cue_mix", "CUE MIX", 31)):
    P.put("knob", f"mixer.{i}", S(232.4, y, 13.1), "mixer", t.capitalize(), sublabel=t, manual_ref=str(r))
P.put("browse_knob", "mixer.browse", S(232.4, 120.59, 20.7), "mixer", "Browse, press to open", label="BROWSE", manual_ref="1")
P.put("key_black", "mixer.back", S(232.4, 152.63, 16.4), "mixer", "Back", label="BACK", manual_ref="3")
for x, t in ((217.81, "FOLDER"), (246.99, "FILE")):
    P.put("led", f"mixer.lamp_{t.lower()}", S(x, 131.94, 3.0), "mixer", f"{t.title()} lamp", label=t)
P.put(
    "fader_cap",
    "mixer.master",
    (drw(232.4, "TOP", "middle of the slot"), drw(204.8, "TOP", "cap as drawn")),
    "mixer",
    "Master gain",
    type="channel_fader",
    label="MASTER GAIN",
    slot=dict(x=232.4, y0=169.8, y1=222.7, w=2.72),
    scale=dict(x0=219.6, x1=244.7, y0=173.6, y1=218.9, ticks=10, major_every=9),
    manual_ref="25",
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(235.4, "TOP", "cap as drawn"), drw(245.6, "TOP", "middle of the slot")),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=245.55, x0=206.0, x1=258.8, w=2.72),
    scale=dict(x0=209.8, x1=255.1, y0=233.8, y1=256.8, ticks=11, major_every=5),
    manual_ref="26",
)
# ---- placement: rear and right end ----------------------------------------------------------------------------------------
ZR = 21.7
zr = ren(ZR, "centre of the sockets above the desk", 0.8)
P.put(
    "rca",
    "rear.out_r",
    (drw(259.61, "TOP", "barrel seen from above"), zr),
    "rear",
    "Output, right",
    face="rear",
    label="OUTPUT",
    style="rca_red",
    manual_ref="rear 1",
)
P.put(
    "rca",
    "rear.out_l",
    (drw(245.52, "TOP", "barrel seen from above"), zr),
    "rear",
    "Output, left",
    face="rear",
    label="OUTPUT",
    style="rca_white",
    manual_ref="rear 1",
)
P.put(
    "usb_b",
    "rear.usb",
    (ren(214.0, "centre, against the RCA pair; the drawing of the rear panel gives 213.6", 0.5), ren(ZR - 0.3, "centre", 0.8)),
    "rear",
    "USB",
    face="rear",
    label="USB",
    manual_ref="rear 2",
)
P.place("rca_screw", "rear.rca_screw", ren(252.6, "between the two sockets", 0.4), 0, ren(ZR + 3.2, "centre", 0.8), face="rear")
zj = photo(22.3, "SIDE", "middle of the wall, right end straight on", 0.8)
P.put(
    "jack_35",
    "right.phones_35",
    (photo(230.2, "SIDE+TOP", "jack in the straight photo; end of the printed bracket 230.7", 0.8), zj),
    "right",
    "Headphones 3.5 mm",
    face="right",
    manual_ref="side 1",
)
P.put(
    "jack_635",
    "right.phones_635",
    (photo(212.7, "SIDE+TOP", "jack in the straight photo; end of the printed bracket 213.2", 0.8), zj),
    "right",
    "Headphones 6.35 mm",
    face="right",
    manual_ref="side 1",
)
P.put(
    "jack_635",
    "right.mic",
    (drw(186.6, "TOP+SIDEP", "word MIC on the top; the side drawing gives 186.4", 0.5), zj),
    "right",
    "Microphone in",
    face="right",
    manual_ref="side 2",
)
P.put(
    "mic_knob",
    "right.mic_gain",
    (drw(166.8, "TOP", "knob from above", 0.3), zj),
    "right",
    "Microphone gain",
    face="right",
    manual_ref="side 3",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
INK = "#1a1213"
r2 = lambda v: round(v, 2)


def say(t, x0, y0, x1, y1, c=WHITE, **k):
    P.text(t, [r2(x0), y0, r2(x1), y1], "TOP", color=c, **k)


def lines(pts, w, c=WHITE, **k):
    P.print(
        "printed_lines",
        [
            r2(min(min(p[0], p[2]) for p in pts) - w / 2),
            r2(min(min(p[1], p[3]) for p in pts) - w / 2),
            r2(max(max(p[0], p[2]) for p in pts) + w / 2),
            r2(max(max(p[1], p[3]) for p in pts) + w / 2),
        ],
        "TOP",
        points=[[r2(v) for v in p] for p in pts],
        line_mm=w,
        color=c,
        **k,
    )


def path(pts, w=0.4, c=WHITE, **k):
    P.print(
        "printed_path",
        [
            r2(min(p[0] for p in pts) - w / 2),
            r2(min(p[1] for p in pts) - w / 2),
            r2(max(p[0] for p in pts) + w / 2),
            r2(max(p[1] for p in pts) + w / 2),
        ],
        "TOP",
        points=[[r2(a), r2(b)] for a, b in pts],
        line_mm=w,
        color=c,
        **k,
    )


def tag(t, x, y, w, tx0, tx1, ty0, h=2.1):  # red field with dark letters
    P.print(
        "printed_fill",
        [r2(x - w / 2), r2(y - 1.5), r2(x + w / 2), r2(y + 1.5)],
        "TOP",
        color=RED,
        corner_r=0.5,
        note="red field, dark letters on it",
    )
    say(t, tx0, ty0, tx1, r2(ty0 + h), INK, on_fill=True)


def frame(t, x, y, w, tx0, tx1):  # white frame with white letters
    P.print(
        "printed_frame",
        [r2(x - w / 2), r2(y - 1.65), r2(x + w / 2), r2(y + 1.65)],
        "TOP",
        corner_r=0.6,
        line_mm=0.25,
        color=WHITE,
    )
    say(t, tx0, 99.7, tx1, 101.8)


for s, q in DK.items():
    dx = q["dx"]
    L = s == "deck_left"
    pb = q["pb"][0] - 16.85
    say("PITCH", 16.2 + pb, 8.0, 23.7 + pb, 10.3)
    say("BEND", 25.0 + pb, 8.0, 31.8 + pb, 10.3)
    tag("KEYLOCK", 16.85 + pb, 25.38, 11.7, 11.6 + pb, 22.0 + pb, 24.3)
    tag("RANGE", 30.93 + pb, 25.38, 9.1, 27.1 + pb, 34.7 + pb, 24.3)
    say("−", 12.6 + pb, 9.6, 14.4 + pb, 10.2, icon_like=True)
    say("+", 33.5 + pb, 8.7, 35.5 + pb, 10.7)
    for i, (x, a, b, t, u, v, w, lo, hi) in enumerate(
        (
            (57.09, 54.5, 59.2, "FX1", "AUTO 1", 67.09, 9.2, 63.4, 70.8),
            (91.8, 89.3, 94.4, "FX2", "AUTO 2", 101.5, 9.8, 97.4, 105.6),
            (126.51, 124.0, 129.1, "FX3", "AUTO 4", 136.21, 9.8, 132.1, 140.3),
            (161.22, 158.5, 163.9, "TAP", "AUTO 16", 170.46, 10.7, 165.9, 175.0),
        )
    ):
        if i < 3:
            tag("SELECT", x + dx, 8.78, 9.9, x - 4.3 + dx, x + 4.3 + dx, 7.7)
        else:
            say("BEATS", 157.3 + dx, 8.0, 165.3 + dx, 10.3)
        say(t, a + dx, 27.9, b + dx, 30.5)
        tag(u, v + dx, 30.79, w, lo + dx, hi + dx, 29.7)
        lines([[x + dx, 24.0, x + dx, 26.8], [x + dx, 31.4, x + dx, 33.2]], 0.35)
    lines([[42.5 + dx, 65.28, 175.8 + dx, 65.28]], 0.5)
    for x, a, b, t, u in (
        (74.04, 72.5, 75.3, "S1", "C1"),
        (108.86, 107.2, 110.5, "S2", "C2"),
        (143.62, 141.9, 145.2, "S3", "C3"),
        (178.32, 176.6, 180.0, "S4", "C"),
    ):
        say(t, a + dx, 88.4, b + dx, 90.8)
        lines([[x - 1.55 + dx, 91.7, x + 1.55 + dx, 91.7]], 0.27)
        say(u, a + dx, 92.7, (b if u != "C" else 178.1) + dx, 95.1)
    frame("LOOP IN", 47.95 + dx, 100.73, 10.9, 43.5 + dx, 52.4 + dx)
    lines([[53.3 + dx, 100.73, 58.5 + dx, 100.73]], 0.27)
    tag("LOOP", 62.99 + dx, 100.73, 7.2, 60.1 + dx, 65.9 + dx, 99.7)
    frame("OUT", 80.46 + dx, 100.73, 6.4, 78.2 + dx, 82.7 + dx)
    tag("SAMPLE (S)", 93.74 + dx, 100.73, 15.1, 86.9 + dx, 100.6 + dx, 99.7)
    frame("RELOOP", 117.28 + dx, 100.73, 10.8, 112.9 + dx, 121.6 + dx)
    tag("CUE (C)", 130.78 + dx, 100.73, 10.4, 126.5 + dx, 135.2 + dx, 99.7)
    frame("1/2X", 150.3 + dx, 100.73, 7.4, 147.7 + dx, 152.9 + dx)
    lines([[154.0 + dx, 100.73, 155.6 + dx, 100.73]], 0.27)
    tag("2X", 158.97 + dx, 100.73, 4.7, 157.5 + dx, 160.5 + dx, 99.7)
    say("DELETE", 167.3 + dx, 99.7, 175.5 + dx, 101.8)
    path([[177.4 + dx, 95.7], [177.4 + dx, 100.2], [176.9 + dx, 100.7], [176.0 + dx, 100.7]], 0.3)
    sx = 161.22 if L else 303.58
    tag("SHIFT", sx, 112.17, 16.4, sx - 3.3, sx + 3.3, 111.1)
    say("SCRATCH", sx - 5.85, 207.1, sx + 5.85, 209.5)
    if L:
        lines([[a, y, b, y] for y in (42.45, 65.24, 88.0) for a, b in ((11.76, 22.4), (25.37, 35.48))], 0.7)
        lines([[11.9, y, 22.4, y] for y in (47.16, 51.68, 56.2, 60.72, 69.76, 74.28, 78.8, 83.33)], 0.27)
        say("−", 34.47, 44.6, 35.85, 45.1, icon_like=True)
        say("+", 34.34, 84.85, 35.85, 86.4)
    else:
        lines([[a, y, b, y] for y in (42.38, 65.06, 87.9) for a, b in ((428.8, 439.4), (442.3, 452.5))], 0.7)
        lines([[428.95, y, 439.4, y] for y in (46.98, 51.5, 56.02, 60.54, 69.58, 74.1, 78.63, 83.15)], 0.27)
        say("−", 428.9, 44.4, 430.3, 44.9, icon_like=True)
        say("+", 428.9, 84.85, 430.4, 86.4)
    for x, n, t, a, b in zip(
        q["tr"], ("sync", "cue", "stutter", "play"), ("SYNC", "CUE", None, None), (5.9, 4.5, 0, 0), (5.9, 4.5, 0, 0)
    ):
        if t:
            say(t, x - a, 243.4, x + b, 247.4, "#8b98a4", on=f"{s}.{n}")
    x = q["tr"][3]
    say("STUTTER", x - 7.5, 243.9, x + 7.5, 247.1, "#8b98a4", on=f"{s}.stutter")
    x = q["tr"][2]
    P.print(
        "printed_icon",
        [r2(x - 4.9), 243.3, r2(x + 4.9), 247.9],
        "TOP",
        icon="play and pause",
        on=f"{s}.play",
        color="#8b98a4",
        outlines=[
            [[r2(x - 4.85), 243.4], [r2(x - 0.35), 245.6], [r2(x - 4.85), 247.85]],
            [[r2(x + 1.05), 243.35], [r2(x + 2.3), 243.35], [r2(x + 2.3), 247.85], [r2(x + 1.05), 247.85]],
            [[r2(x + 3.65), 243.35], [r2(x + 4.85), 243.35], [r2(x + 4.85), 247.85], [r2(x + 3.65), 247.85]],
        ],
    )
    P.brand([r2(q["j"] - 18.3), 151.2, r2(q["j"] + 18.3), 187.8], "TOP", "round maker sign in the middle of the wheel", level=PH)
# mixer print
for x in (181.0, 181.8, 283.3, 284.05):
    lines(
        [[x, 30.14 + 1.42 * i, x, 30.85 + 1.42 * i] for i in range(160)],
        0.27,
        "#c9ced2",
        note="two fine dashed lines side by side",
    )
P.brand([198.5, 11.0, 267.2, 22.7], "TOP", "maker logo, silver-white")
P.brand([203.3, 24.6, 264.0, 30.7], "TOP", "model name, silver-white")


def knobmarks(x, y, a="MIN", b="MAX"):
    say(a, x - 8.8, r2(y + 6.93), x - 5.5, r2(y + 8.45))
    say(b, x + 5.9, r2(y + 6.93), x + 9.7, r2(y + 8.45))
    lines([[x - 3.0, y + 6.1, x - 4.6, y + 8.0], [x + 2.9, y + 6.1, x + 4.35, y + 8.0]], 0.75)
    lines([[x, y - 8.7, x, y - 7.2]], 0.5)


for x in (199.2, 265.6):
    for y, t, w, yt in ((47.82, "TREBLE", 4.7, 57.5), (73.95, "MID", 2.35, 83.4), (100.08, "BASS", 3.35, 110.0)):
        knobmarks(x, y)
        say(t, x - w, yt, x + w, r2(yt + 2.35))
    say("CUE", x - 2.5, 122.1, x + 2.5, 124.4)
    t = "A" if x < 220 else "B"
    say("LOAD " + t, x - 4.5, 144.7, x + 4.5, 147.1)
    say(t, x - 0.9, 161.5, x + 0.9, 163.7)
    say("GAIN", x - 2.65, 164.5, x + 2.65, 166.6)
for y, a, b, u in ((60.88, "MIN", "MAX", "GAIN"), (87.01, "CUE", "PGM", "MIX")):
    knobmarks(232.4, y, a, b)
    say("CUE", 229.95, r2(y + 8.95), 234.95, r2(y + 11.3))
    say(u, 232.4 - (2.95 if u == "GAIN" else 2.5), r2(y + 12.1), 232.4 + (2.95 if u == "GAIN" else 2.5), r2(y + 14.5))
say("BROWSE", 226.9, 106.5, 238.1, 108.9)
say("FOLDER", 214.7, 127.8, 220.9, 129.3)
say("FILE", 245.3, 127.8, 248.7, 129.3)
say("BACK", 229.0, 144.7, 235.8, 147.1)
lines([[232.45, 131.1, 232.45, 143.0]], 0.5)
say("MASTER", 227.8, 161.6, 237.1, 163.8)
say("GAIN", 229.7, 164.5, 235.0, 166.6)
for x, y0 in ((199.2, 174.05), (232.4, 173.56), (265.6, 173.65)):
    a, b = (x - 12.8, x + 12.65) if x != 232.4 else (219.6, 244.65)
    if x == 265.6:
        a, b = 252.7, 278.4
    lines([[u, y0 + d, v, y0 + d] for d in (0, 10.04) for u, v in ((a, x - 1.4), (x + 1.4, b))], 0.7)
    lines([[u, y0 + 5.02 * i, v, y0 + 5.02 * i] for i in (1, 3, 4, 5, 6, 7, 8) for u, v in ((a, x - 1.4), (x + 1.4, b))], 0.35)
    lines([[a + 0.3, 218.9, a + 2.9, 218.9], [b - 3.3, 218.9, b - 0.75, 218.9]], 0.7)
XT = [(209.8, 5.2, 0.7), (232.4, 5.0, 0.7), (255.15, 5.0, 0.7)] + [
    (214.33, 4.7, 0.3),
    (218.85, 4.3, 0.3),
    (223.38, 3.9, 0.3),
    (227.9, 3.5, 0.3),
    (236.9, 3.5, 0.3),
    (241.48, 3.9, 0.3),
    (246.0, 4.3, 0.3),
    (250.18, 4.7, 0.3),
]
for w in (0.7, 0.3):
    lines([l for x, h, w_ in XT if w_ == w for l in ([x, 243.95 - 2 * h, x, 243.95], [x, 247.1, x, 247.1 + 2 * h])], w)
# right edge print
say("MIC", 453.0, 163.5, 457.8, 165.9)
say("GAIN", 452.4, 167.4, 458.4, 169.7)
say("MIC", 452.7, 185.5, 457.4, 187.9)
path([[457.5, 213.4], [454.6, 213.4], [454.13, 213.9], [454.13, 217.9]], 0.35)
path([[454.13, 226.0], [454.13, 230.1], [454.6, 230.55], [457.5, 230.55]], 0.35)
hp = min(
    (f for f in T.F.values() if abs(f["x"] - 454.13) < 0.3 and abs(f["y"] - 222.08) < 0.3 and f["w"] < 5 and f.get("pts")),
    key=lambda f: abs(f["w"] - 4.41),
)
P.print(
    "printed_icon",
    [451.9, 220.0, 456.4, 224.2],
    "TOP",
    icon="headphones",
    color=WHITE,
    outlines=[[[r2(u), r2(v)] for u, v in hp["pts"]]],
)
P.print("printed_text", [246.5, ZR - 9.6, 258.0, ZR - 7.0], "REAR", face="rear", text="OUTPUT", size_mm=2.4, color="#1a1b1d")
P.print("printed_text", [211.0, ZR - 9.6, 216.9, ZR - 7.0], "REAR", face="rear", text="USB", size_mm=2.4, color="#1a1b1d")
P.brand([318, 17.5, 385, 29], "REAR", "maker logo in black", face="rear")
P.brand([84, 19, 145, 25], "REAR", "model name in black", face="rear")
P.brand([200, 15, 266, 27], "UFRONT", "maker logo in black", face="front")
P.brand([38, 14, 100, 26], "SIDE", "maker logo in black", face="right")
P.brand([98, 14, 166, 26], "ULEFT", "maker logo in black", face="left")

# ---- spares ---------------------------------------------------------------------------------------------------------------
IP = "https://instrumentalparts.com/numark-spare-parts/all-numark-units-spare-parts/numark-mixtrack-pro-ii-v2-spare-parts/"
for part, no, key_, shows in (
    ("fader_cap", "PT1110646301", "CAPSHOP2", "crossfader cap: notches at both ends"),
    ("fader_cap", "PT1110646201", "CAPSHOP", "channel fader cap: slanting sides, hollow top, notch down the end"),
    ("knob", "PT1110646401", "KNOBSHOP", "mixer knob: foot, flutes, cut pointer line"),
    ("key_transport", "PT1110622701", "KEYSHOP", "the four transport keys on one milky strip"),
    ("key_round", "PT1110631601", "ROUNDSHOP", "round key: milky body with a black dot"),
    ("fader_cap", "VRS10304525", "POTSHOP", "the slider under the channel and pitch caps"),
    ("jack_635", "TWPC12C014B11", "JACKBOARD", "board with the headphone and microphone jacks and the MIC GAIN control"),
):
    P.spare(part, no, P.src[key_]["url"], IP, shows)
P.gaps = [
    "No service manual or inside picture of this unit was found; a shop shows its headphone and I/O boards on their own.",
    "left: the end wall is plain but for the maker logo; it is seen at an angle only.",
    "How far the feet stand out, the wall thickness and the depth of the screw holes are not visible.",
    "The caps of the used units are the same as on the maker pictures.",
]
P.brief = dict(
    summary="Two-deck, two-channel controller: brushed black top with a rounded silver case, silver knobs and fader caps, large scalloped silver wheels with a red lit ring and a record-like black plate, 16 big square pads.",
    start_from="A rounded box 464.8 x 263.3 mm with corner radius 22.",
    new_shapes=[
        "Silver wheel with 24 leaning hollows on its slope.",
        "Black plate with 180 fine curved ridges and four smooth bands.",
        "Milky square pads with a matt black top layer.",
        "Silver fader caps with a hollow top and a notch at each end.",
        "Silver case with an upright wall, a bright bevel and a curved underside.",
    ],
)
P.play = [
    "FX 1-3 pads switch effects, the knob above sets the amount; with SHIFT it selects the effect. BEATS sets the time division, TAP the tempo.",
    "Lower pads: loop in, loop out, reloop, half loop; with SHIFT they change to sample and hot cue mode, shown by the three lamps.",
    "Jog: plate scratches when SCRATCH is lit, rim nudges.",
    "SYNC, CUE, PLAY, STUTTER: transport.",
    "Pitch slider with PITCH BEND keys: tempo.",
    "TREBLE, MID, BASS and a fader for each channel, MASTER GAIN in the middle, crossfader below.",
    "BROWSE turns through the library; BACK goes up; LOAD A and B put a track on a deck.",
]
R = P.raw
for k, f in (("HERO", "hero"), ("HERO2", "hero2"), ("ANGLE", "angle"), ("SHERO", "shero")):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
