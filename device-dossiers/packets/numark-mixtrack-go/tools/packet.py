"""Numark Mixtrack Go packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-mixtrack-go"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
MAN = "manual/MixTrack_Go_-_User_Guide_-_v1.0.pdf"
QS = "manual/MixTrack_Go_-_Quickstart_Guide_-_v1.4.pdf"
P.source("TOP", MAN, page=6, title="User guide p.6: top view drawing", tag="drw", tol=0.3)
P.source("SPEC", MAN, page=11, title="User guide p.11: technical specifications", tag="pub", tol=0.5)
P.source("SIDEP", MAN, page=9, title="User guide p.9: left and right side panel", tag="drw", tol=0.8)
P.source("QUICK", QS, page=1, title="Quickstart guide v1.4", tag="drw", tol=1)
A = "builder_assets_47c5d023e7b3451a86ac03602c65dce8_"
for k, f, t in (
    ("FLAT", "sera_top-down-flat-xl.jpg", "Serato hardware page, straight from above, 1800 px"),
    ("HERO", "sera_hero-xl.jpg", "Serato hardware page, from above on dark ground, 1800 px"),
    ("FRONT", "sera_front-xl.jpg", "Serato hardware page, front, 1800 px"),
    ("BACK", "sera_back-xl.jpg", "Serato hardware page, rear, 1800 px"),
    ("SIDEL", "sera_side-left-xl.jpg", "Serato hardware page, left end, 1800 px"),
    ("SIDER", "sera_side-right-xl.jpg", "Serato hardware page, right end, 1800 px"),
    ("ANGL", "sera_top-left-angle-xl.jpg", "Serato hardware page, three-quarter view from the front left, 1800 px"),
    ("ANGR", "sera_top-right-angle-xl.jpg", "Serato hardware page, three-quarter view from the front right, 1800 px"),
    ("ANGF", "sera_top-down-angle-xl.jpg", "Serato hardware page, view from the front, 1800 px"),
    ("NTOP", A + "e0ecad36a2dd4a03966ef76011a22ba1.webp", "Maker page, black version straight from above, 2000 px"),
    ("WTOP", A + "6517d89a2e834216b66a91f10da16f74.webp", "Maker page, white version straight from above, 2000 px"),
    ("NBRW", A + "1c979a96e6054d7681429c55e0214446.webp", "Maker page, BROWSE knob and LOAD keys from above"),
    ("NBRW2", A + "7a9ce8e0f6fa43118d27ecff2e5b606f.webp", "Maker page, BROWSE knob at an angle"),
    ("NFILT", A + "a9131b747cb047d79af86d3af95c07d2.webp", "Maker page, FILTER knob and headphone key"),
    ("NKEYS", A + "2965f877adc1461694e2722119402409.webp", "Maker page, keys of the white version"),
    ("NPAD", A + "bafda15d482440349191831e0abb96c8.webp", "Maker page, pads and lamps close up"),
    ("NPAD2", A + "9727d86fe25747878299f4542b1cfc20.webp", "Maker page, lamps and pads close up"),
    ("NMODE", A + "7b63faae76db4cf19376f9582f9eedfe.webp", "Maker page, MODE key and wheel edge"),
    ("NDECK", A + "e456beef964c421ba090f497839b0ff5.webp", "Maker page, left deck close up"),
    ("NMIX", A + "a8094e9dff334ef1b7d040e08c1263f6.webp", "Maker page, mixer close up"),
    ("NHERO", A + "720b648cedf14bca89ad92207d7f91a0.jpg", "Maker page, whole unit from the front left, 2000 px"),
    ("NWHITE", A + "d3f09fefaae042d2b2ad2082b7da33d6.webp", "Maker page, white version: mixer and front wall"),
    ("RLAP", A + "ce890f18aa644d88ae1d814e0386f84d.webp", "Maker page, photo: in use on a lap"),
    ("RBAG", A + "87814419068c4c98b4c2f54b21d3a895.webp", "Maker page, photo: unit in a bag"),
    ("RDESK", A + "08bfacac27e04036a9e6ff66865bc02d.webp", "Maker page, photo: unit on a laptop"),
):
    P.source(k, f, title=t)
T = P.drawing("work/top.json", "TOP")
SH = "seen from the left end; picture scale 4900/(290 mm + distance from the end), checked on wheel, knobs and caps; the knob tops then come out near the published 40 mm"
hs = lambda v, how, tol=0.5: photo(v, "SIDEL+SIDER", f"{how}; {SH}", tol)
fr = lambda v, how, tol=0.6: photo(v, "FRONT+BACK", f"{how}; 4.83 px a mm on the wall", tol)
HT = "solved picture and side view"
hgt = lambda v, how, tol=0.4: photo(v, "ANGL+SIDEL", f"{how}; {HT}", tol)
# ---- body ----------------------------------------------------------------------------------------------------------------
W, D, H = (
    pub(324.0, "SPEC", "width", 0.5),
    drw(92.9, "TOP", "case outline scaled to the width; published 93 mm", 0.4),
    hs(21.7, "top face above the desk: 21.4 of case and the feet", 0.7),
)
ZB, CH, LOW, BLK = 0.3, 21.4, 16.3, 5.1  # case above the desk; case; white part; black part
XC, YC = float(W) / 2, float(D) / 2
P.identity = dict(
    brand="Numark",
    model="Mixtrack Go",
    maker="Numark (inMusic Brands)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=pub(2026, "SPEC", "guide v1.0 and reviews of July 2026"),
    status="current",
    naming='Show as "in the style of a small 2-channel DJ controller"; never as the maker\'s product.',
    colours=["black top, white case", "white top, grey case"],
)
FEET = [(18, 14), (306, 14), (18, 79), (306, 79)]
P.body(
    W,
    D,
    H,
    est(0.8, "thin pads, not on any picture", 0.5),
    corner_r=drw(6.0, "TOP", "case outline", 0.2),
    published=dict(
        width_mm=pub(324, "SPEC", "324 mm"),
        depth_mm=pub(93, "SPEC", "93 mm"),
        height_mm=pub(40, "SPEC", "40 mm with the knobs"),
        weight_kg=pub(0.6, "SPEC", "0.6 kg"),
    ),
    measured=dict(white_part_h_mm=hs(16.3, "bottom to the joint", 0.5), black_part_h_mm=hs(5.1, "joint to the top face", 0.4)),
    feet=dict(count=4, centres_mm=[list(q) for q in FEET], note="est: the underside is on no picture"),
    engine=dict(
        body_color="#e6e6e6",
        face_color="#e6e6e6",
        top_color="#232425",
        legend_color="#f2f2f2",
        legend_dim_color="#d5d5d5",
        top_roughness=0.6,
        top_metalness=0,
    ),
    modules=[
        dict(id="deck_left", x=[0, 112.4], finish="black, fine matt"),
        dict(id="mixer", x=[113.7, 210.3], finish="the same"),
        dict(id="deck_right", x=[211.6, 324], finish="the same"),
    ],
)
P.materials = [
    dict(part="top", material="ABS or PC (est)", finish="fine matt grain", color="#232425", src="NBRW+NPAD"),
    dict(part="case", material="ABS (est)", finish="satin white, fine grain", color="#e6e6e6", src="SIDEL+FRONT"),
    dict(part="knobs", material="plastic", finish="satin black", color="#141415", src="NFILT+NBRW2"),
]
P.specs = dict(
    power="USB bus, 5 V 500 mA",
    audio_out="two 3.5 mm sockets: MAIN and headphones",
    wireless="Bluetooth MIDI",
    jog="touch sensitive, not motorised",
    pads="4 a deck",
    weight_kg=0.6,
)
P.io = [
    dict(panel="left", what="MAIN, 3.5 mm", count=1),
    dict(panel="right", what="USB-C", count=1),
    dict(panel="right", what="headphones 3.5 mm", count=1),
]
KH, BH, WH, PCH, XFH, KEY, RND = 17.6, 18.0, 5.8, 13.2, 15.7, 2.6, 2.2
P.check("depth on the drawing against the published 93 mm", D, 93, "SPEC", 0.5)
P.check("overall height, desk to knob top", float(H) + KH, 40, "SPEC", 1.0)
P.check("crossfader scale against the usual 45 mm slider", 184.34 - 139.55, 45, "TOP", 1.0)

# ---- chassis pieces ------------------------------------------------------------------------------------------------------
rec = [[-93.5, -1], [-93.5, 0], [-91.5, 2.0], [-89, 4.2], [-86, 5.4], [86, 5.4], [89, 4.2], [91.5, 2.0], [93.5, 0], [93.5, -1]]
P.part(
    "case",
    "White lower case, one tub",
    "chassis",
    dict(w=W, d=D, h=hs(LOW, "bottom to the joint", 0.5)),
    dims=dict(
        corner_r=drw(6.0, "TOP", "outline", 0.2),
        bottom_edge_r=hs(1.0, "lower corners", 0.5),
        recess_x0=fr(68.5, "start of the hollow at the lower edge", 1.0),
        recess_x1=fr(255.5, "end of the hollow", 1.0),
        recess_h=fr(5.4, "hollow under the front and rear edge", 0.5),
        recess_ramp_w=fr(7.5, "curved run-up at each end", 1.0),
        recess_depth=est(14, "shaded; how far it runs under is not visible", 5),
        joint_gap=hs(0.5, "dark line between white and black", 0.2),
    ),
    profile=dict(
        kind="solids",
        what="heights from the bottom",
        c="photo",
        src="FRONT+BACK+SIDEL",
        tol=0.6,
        solids=[
            dict(inset=[[1.0, 0], [0.3, 0.3], [0, 1.0], [0, LOW]], w=324, d=92.9, r=6.0),
            dict(pts=rec, d=14, at=[0, -YC + 7, 0], cut=True),
            dict(pts=rec, d=14, at=[0, YC - 7, 0], cut=True),
            dict(box=[319, 58, 30], r=1, at=[0, 0, 2.5], cut=True),
            dict(box=[62, 88, 30], r=4, at=[-128.5, 0, 2.5], cut=True),
            dict(box=[62, 88, 30], r=4, at=[128.5, 0, 2.5], cut=True),
            dict(box=[319, 88, 30], r=4, at=[0, 0, 7.9], cut=True),
        ],
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#e6e6e6",
    finish="satin white, fine grain",
    detail=[
        "Upright walls all round, corners 6 mm.",
        "Under the front and the rear edge a long shallow hollow, 5.4 mm high and 187 mm long, with a curved run-up at each end: room for the fingers.",
        "The white version has a light grey case.",
    ],
    refs=[
        ("FRONT", "front wall and hollow"),
        ("BACK", "rear wall and hollow"),
        ("SIDEL", "left end"),
        ("SIDER", "right end"),
        ("RLAP", "in use"),
    ],
    build=["Rounded box, shelled.", "Cut the two hollows with their curved ends.", "Round holes and the USB-C slot in the ends."],
    unknown=["underside: screws, label, feet", "wall thickness"],
)
P.part(
    "top_edge",
    "Black edge of the top",
    "panel",
    dict(w=drw(324.0, "TOP", "outline"), d=drw(92.9, "TOP", "outline"), h=hs(BLK, "joint to the top face", 0.4)),
    dims=dict(
        corner_r=drw(6.0, "TOP", "corner"),
        edge_run=drw(0.7, "TOP", "outer line to the inner line", 0.2),
        foot_inset=hs(0.6, "the lowest 0.8 mm steps in", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="SIDEL+TOP",
        tol=0.4,
        solids=[
            dict(inset=[[0.6, 0], [0.5, 0.8], [0, 0.85], [0.15, 4.2], [0.45, 4.9], [0.7, 5.1]], w=324, d=92.9, r=6.0),
            dict(box=[322.6, 91.5, 8], r=5.3, at=[0, 0, 3.6], cut=True),
            dict(box=[318, 87, 10], r=4, at=[0, 0, -3], cut=True),
        ],
    ),
    look=dict(type="plate"),
    material="ABS or PC (est)",
    colour="#1a1b1c",
    finish="fine matt grain, like the top",
    refs=[
        ("SIDEL", "edge from the end"),
        ("FRONT", "edge from the front"),
        ("NKEYS", "corner of the white version"),
        ("TOP", "three lines round the top"),
    ],
    build=["One moulding with the top plate; kept apart here so that the plate can carry the openings."],
    unknown=["how it is fixed"],
)
P.part(
    "top_plate",
    "Top face",
    "plate",
    dict(w=drw(322.6, "TOP", "inner line"), d=drw(91.5, "TOP", "inner line"), h=est(1.5, "moulded top", 0.5)),
    dims=dict(corner_r=drw(5.3, "TOP", "corner")),
    look=dict(type="plate"),
    material="ABS or PC (est)",
    colour="#232425",
    finish="fine matt grain; white, grey and red print",
    refs=[
        ("NBRW", "grain and print close up"),
        ("NPAD", "grain beside the lamps"),
        ("FLAT", "whole top"),
        ("TOP", "outline and openings"),
        ("RDESK", "real unit from above"),
    ],
    build=["Flat plate, one opening for every control, see assembly.json."],
    unknown=["thickness"],
)
P.part(
    "foot",
    "Foot pad",
    "foot",
    dict(dia=est(10, "usual pad", 4), h=est(0.8, "thin pad", 0.5)),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#1a1a1a",
    finish="matt",
    refs=[("FRONT", "the case stands close to the desk: no foot shows"), ("SIDEL", "the same from the end")],
    build=["Flat pad, half sunk."],
    unknown=["size, number and place: the underside is on no picture"],
)
P.place("case", "case", XC, YC, ZB)
P.place("top_edge", "top_edge", XC, YC, float(H) - BLK, parent="case")
P.place("top_plate", "top_plate", XC, YC, float(H) - 1.5, parent="case")
for i, (x, y) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", est(x, "near the corner", 8), est(y, "near the corner", 6), 0, parent="case")

# ---- control pieces ------------------------------------------------------------------------------------------------------
WHITE, RED, MILK, INK, GREY = "#f2f2f2", "#ff3a2c", "#e9e9ea", "#1c1d1e", "#c4c6c8"
flutes = lambda n, r, z0, z1, w: [
    dict(
        cyl=[w, z1 - z0], at=[r * math.sin(2 * math.pi * (i + 0.5) / n), r * math.cos(2 * math.pi * (i + 0.5) / n), z0], cut=True
    )
    for i in range(n)
]


def facets(n, r0, r1, z0, z1, a0=0):  # n-sided cone: straight facets as drawn
    q = lambda r: [
        [round(r * math.sin(2 * math.pi * (i + a0) / n), 3), round(r * math.cos(2 * math.pi * (i + a0) / n), 3)] for i in range(n)
    ]
    return q(r0), q(r1)


KZ = [[5.8, 1.0], [5.75, 2.0], [5.35, 6.0], [5.0, 10.0], [4.75, 14.0], [4.6, KH - 0.5], [4.35, KH - 0.05], [4.2, KH], [0, KH]]
P.part(
    "knob",
    "Small knob with a white pointer",
    "knob",
    dict(
        dia=drw(9.2, "TOP", "dark top, circle inside the facets", 0.5),
        skirt_dia=drw(11.6, "TOP", "outer edge of the facets", 0.3),
        h=hgt(KH, "top of the knobs", 0.5),
    ),
    look=dict(type="knob", style="fluted pointer_white", cap_color="#1b1c1d", body_color="#141415", ribs=19),
    dims=dict(
        opening_dia=est(7.5, "the knob stands over the plate; a dark gap shows under it", 1.0),
        facet_count=drw(19, "TOP", "joints counted: one every 18.95 degrees", 0),
        pointer_w=photo(0.8, "NFILT", "against the top width", 0.2),
        pointer_len=photo(4.4, "NFILT", "from the edge to the middle", 0.5),
        gap_h=hs(1.0, "dark gap between plate and knob", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="turned outline with 19 shallow hollows",
        c="photo",
        src="SIDEL+BACK+NFILT",
        tol=0.4,
        solids=[dict(rz=[[0, 1.0]] + KZ)]
        + flutes(19, 6.9, 0.5, KH - 1.0, 2.9)
        + [
            dict(cyl=[6.0, 2.0], at=[0, 0, -1]),
            dict(box=[0.8, 4.5, 0.12], at=[0, 2.25, KH - 0.02], colour=WHITE),
            dict(box=[0.8, 0.35, KH - 2.5], at=[0, 5.0, 1.8], colour=WHITE),
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, top finely turned",
    detail=[
        "19 flat facets that lean in toward the top.",
        "White line down the side and over the edge to the middle of the top.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "TOP", "end marks MIN and MAX", 10)),
    refs=[
        ("NFILT", "knob close up"),
        ("BACK", "side outline and white line"),
        ("SIDEL", "side outline"),
        ("TOP", "plan"),
        ("NMIX", "five knobs"),
    ],
    build=["19-sided cone, edges softened 0.2.", "White inlay on side and top."],
    unknown=["shaft"],
)
BZ = [[8.2, 1.0], [8.1, 2.5], [7.55, 7.0], [7.1, 12.0], [6.7, BH - 0.6], [6.45, BH - 0.05], [6.3, BH], [0, BH]]
P.part(
    "browse_knob",
    "BROWSE knob, endless, press",
    "encoder",
    dict(
        dia=drw(14.0, "TOP", "circle inside the facets", 0.6),
        skirt_dia=drw(16.4, "TOP", "outer edge of the facets", 0.3),
        h=hgt(BH, "top of the knob", 0.5),
    ),
    look=dict(type="encoder", style="large", cap_color="#1b1c1d", body_color="#141415", ribs=18),
    dims=dict(
        facet_count=drw(18, "TOP", "joints counted: one every 20 degrees", 0),
        top_dia=photo(13.0, "NBRW", "top against the red ring of 20.9 mm", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="NBRW2+SIDEL+BACK",
        tol=0.5,
        solids=[dict(rz=[[0, 1.0]] + BZ)] + flutes(18, 10.0, 0.5, BH - 1.0, 4.4) + [dict(cyl=[8, 2.0], at=[0, 0, -1])],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black, top finely turned",
    detail=["18 flat facets; no pointer."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual tact travel", 0.4)),
    refs=[("NBRW2", "knob close up"), ("NBRW", "from above"), ("NMIX", "at an angle"), ("TOP", "plan"), ("BACK", "side outline")],
    build=["18-sided cone."],
    unknown=["detents per turn"],
)


def ring_part(id, name, a, b, c, src, refs, h, z):
    P.part(
        id,
        name,
        "ring",
        dict(dia=a, h=h),
        dims=dict(inner_dia=c, lip_dia=b, opening_dia=a),
        look=dict(type="ring"),
        profile=dict(kind="solids", c="photo", src=src, tol=0.4, solids=[dict(rz=z)]),
        material="glossy red plastic",
        colour="#d8180f",
        finish="gloss; the inner slope looks darker",
        refs=refs,
        build=["Turned ring with a flat lip and a slope inward."],
        unknown=["depth below the panel"],
    )


ring_part(
    "browse_ring",
    "Red ring round BROWSE",
    T["F6144"].w,
    T["F6629"].w,
    drw(16.9, "TOP", "just outside the knob", 0.5),
    "NBRW2+NBRW",
    [("NBRW", "ring from above"), ("NBRW2", "ring at an angle"), ("TOP", "two circles"), ("NMIX", "ring at an angle")],
    photo(0.3, "ANGF+ANGL", "outer edge of the lip on the solved pictures", 0.4),
    [[8.5, -1.5], [10.4, -1.5], [10.4, 0.1], [10.2, 0.3], [9.6, 0.3], [8.7, -0.5], [8.5, -1.5]],
)
ring_part(
    "jog_ring",
    "Red ring round the wheel",
    T["F6140"].w,
    T["F6630"].w,
    drw(49.5, "TOP", "inner circle", 0.4),
    "NDECK+NPAD+SIDEL",
    [
        ("NTOP", "bright lip and dark slope"),
        ("NPAD", "lip close up"),
        ("NDECK", "ring at an angle"),
        ("TOP", "three circles"),
        ("ANGL", "ring at an angle"),
    ],
    photo(0.2, "ANGF+ANGL", "outer edge of the lip on the solved pictures: level with the plate or a hair above", 0.4),
    [[24.75, -2.9], [27.2, -2.9], [27.2, 0.1], [27.0, 0.2], [26.6, 0.2], [26.2, -0.2], [24.75, -2.4], [24.75, -2.9]],
)
JZ = [[22.4, WH], [23.2, WH - 0.5], [23.7, WH - 1.6], [24.1, 1.0]]
P.part(
    "jog",
    "Jog wheel with a flat touch top",
    "jog",
    dict(
        dia=drw(48.2, "TOP", "outer edge of the grip", 0.3),
        h=hgt(WH, "top of the wheel", 0.5),
        hub_dia=drw(41.8, "TOP", "fine line round the touch plate", 0.3),
    ),
    look=dict(
        type="jog_wheel",
        style="scalloped",
        top_finish="satin",
        top_color="#2a2b2c",
        rim_color="#141415",
        hub_color="#2a2b2c",
        scallops=30,
    ),
    dims=dict(
        gap_outer_dia=T["F6140"].w,
        scallop_count=drw(30, "TOP", "joints counted: one every 12 degrees", 0),
        scallop_depth=drw(0.5, "TOP", "zigzag of the outer line, 24.1 to 23.5 radius", 0.2),
        top_edge_dia=drw(44.6, "TOP", "inner zigzag", 0.5),
        line_w=photo(0.2, "NTOP", "fine groove", 0.1),
        dot_ring_outer_dia=drw(19.7, "TOP", "39 larger dots", 0.3),
        dot_ring_inner_dia=drw(16.8, "TOP", "39 smaller dots", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="turned outline with 30 shallow hollows",
        base="top face",
        c="photo",
        src="SIDEL+FRONT+TOP",
        tol=0.5,
        solids=[
            dict(rz=[[0, -1.0], [24.1, -1.0]] + JZ[::-1] + [[21.0, WH], [21.0, WH - 0.2], [20.8, WH - 0.2], [20.8, WH], [0, WH]])
        ]
        + flutes(30, 27.2, 0, WH + 1, 7.4),
    ),
    material="hard black plastic",
    colour="#232425",
    finish="satin black, sides a little glossier",
    detail=[
        "30 shallow hollows round the grip.",
        "A hair-fine groove at 41.8 mm marks the touch plate; it is level with the edge.",
        "Two rings of white dots in the middle.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the plate senses the hand"),
    refs=[
        ("NTOP", "wheel from above"),
        ("NDECK", "grip and dots at an angle"),
        ("SIDEL", "side outline"),
        ("FRONT", "side outline"),
        ("TOP", "plan"),
        ("RDESK", "real unit from above"),
    ],
    build=["Revolve the outline, cut 30 hollows, groove at 41.8 mm.", "Print the dots."],
    unknown=["how deep it goes below the ring"],
)
P.part(
    "jog_well",
    "Dark floor under the wheel",
    "panel",
    dict(dia=est(50.5, "closes the opening", 1), h=est(1, "not visible", 0.5)),
    look=dict(type="plate"),
    material="not seen",
    colour="#050505",
    finish="dark",
    refs=[("NTOP", "dark gap round the wheel"), ("TOP", "place")],
    build=["Only a dark disc below the wheel."],
)


def keyp(id, name, w, d, ow, od, fw, fd, colour, lit, refs, h=None, style="framed lit_text", kind="button", field="#1b1c1d", **k):
    hh = h or KEY
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=hgt(hh, "top of the keys", 0.4), corner_r=drw(1.9, "TOP", "corner", 0.3)),
        dims=dict(
            opening_w=ow,
            opening_d=od,
            opening_corner_r=drw(2.0, "TOP", "corner of the opening", 0.3),
            field_w=fw,
            field_d=fd,
            travel=est(0.5, "rubber dome or tact switch", 0.3),
        ),
        look=dict(
            dict(
                type="performance_pad" if kind == "pad" else "button",
                style=style,
                hole=dict(w=round(float(ow), 2), d=round(float(od), 2)),
            ),
            **({"light": lit} if lit and kind != "pad" else {}),
        ),
        colour=colour,
        profile=dict(
            kind="solids",
            c="photo",
            src="NKEYS+NPAD+NMODE",
            tol=0.4,
            solids=[
                dict(
                    inset=[[0, -1.5], [0, hh - 0.7], [0.15, hh - 0.3], [0.5, hh - 0.02]],
                    w=float(w),
                    d=float(d),
                    r=1.9,
                    colour=colour,
                    **({"glow": 0.2} if lit else {}),
                )
            ]
            + ([dict(box=[float(fw), float(fd), 0.06], r=0.9, at=[0, 0, hh - 0.04], colour=field)] if field else []),
        ),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber dome or tact switch", 0.3)),
        refs=refs,
        **k,
    )


R_ = "edge of the opening"
dl = lambda v, how, tol=0.25: drw(v, "TOP", how, tol)
SQ = (
    dl(15.75, "piece, second line pair"),
    dl(15.75, "piece, second line pair"),
    dl(16.25, R_),
    dl(16.25, R_),
    dl(14.3, "inner line"),
    dl(14.3, "inner line"),
)
LG = (
    dl(15.75, "piece, second line pair"),
    dl(5.75, "piece, second line pair"),
    dl(16.25, R_),
    dl(6.25, R_),
    dl(14.3, "inner line"),
    dl(4.3, "inner line"),
)
MK = dict(material="milky plastic with a black printed top", finish="satin; frame and print are clear and light up")
FB = ["Rounded block of milky plastic.", "Black field on top, lettering cut out."]
keyp(
    "pad",
    "Pad with a lit red frame",
    *SQ,
    "#ff3a2c",
    "#ff3a2c",
    [
        ("NPAD", "pads close up"),
        ("NPAD2", "pads close up"),
        ("NDECK", "four pads at an angle"),
        ("TOP", "plan"),
        ("FRONT", "height over the edge"),
    ],
    style="framed pad_rgb",
    kind="pad",
    light=dict(colour="red", where="frame and sides"),
    detail=["Rubber-like red body, black field 14.3 mm wide on top."],
    build=FB,
    **MK,
)
keyp(
    "key_cue",
    "CUE key, red",
    *SQ,
    "#ff3a2c",
    "#ff3a2c",
    [("NKEYS", "key close up"), ("NTOP", "from above"), ("TOP", "plan"), ("SIDEL", "height")],
    light=dict(colour="red", where="frame, sides and lettering"),
    build=FB,
    **MK,
)
keyp(
    "key_play",
    "PLAY key, white",
    *SQ,
    MILK,
    "#ffffff",
    [("NKEYS", "key close up"), ("NTOP", "from above"), ("TOP", "plan"), ("SIDEL", "height")],
    light=dict(colour="white", where="frame, sides and signs"),
    build=FB,
    **MK,
)
keyp(
    "key_long",
    "White oblong key (ACAPEL, INSTRU, SYNC)",
    *LG,
    MILK,
    "#ffffff",
    [("NKEYS", "INSTRU close up"), ("NTOP", "from above"), ("NDECK", "SYNC at an angle"), ("TOP", "plan"), ("SIDEL", "height")],
    light=dict(colour="white", where="frame, sides and lettering"),
    build=FB,
    **MK,
)
keyp(
    "key_mode",
    "MODE key, black",
    *LG,
    "#1b1c1d",
    None,
    [("NMODE", "key close up"), ("NTOP", "from above"), ("NDECK", "at an angle"), ("TOP", "plan")],
    style="plain",
    field=None,
    material="black plastic",
    finish="satin black, white print",
    build=["Rounded block, edges 0.5."],
)
keyp(
    "key_fade",
    "FADE FX key, red",
    dl(17.7, "piece, second line pair"),
    dl(7.7, "piece, second line pair"),
    dl(18.2, R_),
    dl(8.2, R_),
    dl(16.3, "inner line"),
    dl(6.3, "inner line"),
    "#ff3a2c",
    "#ff3a2c",
    h=2.9,
    refs=[("NBRW2", "key close up"), ("NBRW", "from above"), ("NMIX", "at an angle"), ("TOP", "plan")],
    light=dict(colour="red", where="frame, sides and lettering"),
    build=FB,
    **MK,
)
P.part(
    "key_round",
    "White round key (LOAD, headphones)",
    "button",
    dict(dia=drw(10.5, "TOP", "second line pair", 0.2), h=hgt(RND, "top of the round keys", 0.4)),
    dims=dict(
        opening_dia=drw(10.85, "TOP", "outer line"),
        top_dia=drw(9.97, "TOP", "inner line", 0.2),
        field_dia=drw(7.7, "TOP", "black disc"),
    ),
    look=dict(type="button", style="round_icon", hole_dia=10.85, cap_color=MILK, light="#ffffff"),
    colour=MILK,
    light=dict(colour="white", where="ring, sides and sign"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber dome or tact switch", 0.3)),
    profile=dict(
        kind="solids",
        c="photo",
        src="NFILT+NBRW2",
        tol=0.4,
        solids=[
            dict(rz=[[0, -1.5], [5.25, -1.5], [5.25, RND - 0.7], [5.0, RND - 0.2], [4.7, RND], [0, RND]], colour=MILK, glow=0.2),
            dict(cyl=[7.7, 0.06], at=[0, 0, RND - 0.02], colour="#1b1c1d"),
        ],
    ),
    refs=[
        ("NFILT", "headphone key close up"),
        ("NBRW", "LOAD keys from above"),
        ("NBRW2", "LOAD keys at an angle"),
        ("TOP", "plan"),
    ],
    build=["Low cylinder with a soft edge, black disc on top."],
    **MK,
)
P.part(
    "led",
    "Oblong lamp window",
    "led",
    dict(
        w=drw(4.65, "TOP", "middle of the outline", 0.2),
        d=drw(2.45, "TOP", "middle of the outline", 0.2),
        h=est(0.2, "level with the plate or a hair above", 0.2),
        corner_r=drw(1.2, "TOP", "round ends"),
    ),
    look=dict(type="led"),
    light=dict(colour="#ff2a4c", where="whole window"),
    material="milky lens, dusky pink when off",
    colour="#a0606a",
    finish="satin",
    refs=[
        ("NPAD", "lamps close up, on and off"),
        ("NMODE", "HOT CUE lamp close up"),
        ("NPAD2", "lamps close up"),
        ("TOP", "plan"),
    ],
    build=["Oblong window with round ends, sunk 0.2 mm in a dark edge."],
)


# caps: a ridge on a body with hollow flanks. Across the ridge (z over y), then along it
def capz(b, t, h):
    return [
        [-b, 0.8],
        [-b, 2.6],
        [-b + 1.0, 4.0],
        [-t - 1.9, 5.6],
        [-t - 0.8, 7.6],
        [-t, h - 1.0],
        [-t + 0.5, h - 0.1],
        [-t + 1.0, h],
        [t - 1.0, h],
        [t - 0.5, h - 0.1],
        [t, h - 1.0],
        [t + 0.8, 7.6],
        [t + 1.9, 5.6],
        [b - 1.0, 4.0],
        [b, 2.6],
        [b, 0.8],
    ]


capg = lambda **k: dict(dict(color="#141415", finish="satin", line=True, line_color=WHITE), **k)
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=capg(
            w=drw(17.2, "TOP", "cap outline, x 92.6 to 109.8"),
            d=drw(18.3, "TOP", "cap outline, y 18.28 to 36.6"),
            h=hgt(PCH, "top of the pitch cap", 0.5),
            shape="fin",
        )
    ),
    look=dict(type="channel_fader", style="plastic"),
    dims=dict(
        ridge_d=drw(6.45, "TOP", "ridge, y 24.21 to 30.67"),
        ridge_w=drw(15.6, "TOP", "ridge along the width", 0.5),
        line_w=drw(0.8, "TOP", "white line", 0.15),
        line_len=photo(12.6, "NTOP", "white line on the ridge", 0.5),
        corner_r=drw(3.2, "TOP", "corner of the foot", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="outline across the ridge, seen from the right end",
        c="photo",
        src="SIDER+FRONT+TOP",
        tol=0.5,
        solids=[
            dict(
                side=capz(9.15, 3.2, PCH),
                w=17.2,
                round=0.4,
                within=dict(inset=[[0, 0], [0, 2.5], [0.8, 6], [1.1, PCH + 1]], w=17.2, d=18.3, r=3.2),
            ),
            dict(box=[12.6, 0.8, 0.08], at=[0, 0, PCH - 0.02], r=0.35, colour=WHITE),
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black",
    motion=dict(kind="slide", travel_mm=drw(30.8, "TOP", "end marks, y 12.02 to 42.85", 0.5)),
    detail=["A ridge with round ends stands on a wide foot; the flanks between them are hollow.", "White line along the ridge."],
    refs=[
        ("SIDER", "outline across the ridge"),
        ("FRONT", "outline along the ridge"),
        ("NTOP", "from above"),
        ("NDECK", "at an angle"),
        ("TOP", "plan"),
    ],
    build=["Pull the outline 17.2 mm, round the corners in plan to 3.2."],
    unknown=["stem"],
)
P.part(
    "xf_cap",
    "Crossfader cap",
    "fader_cap",
    dict(
        cap=capg(
            w=drw(23.4, "TOP", "cap length, y 68.46 to 91.86"),
            d=drw(11.0, "TOP", "cap width, x 156.51 to 167.52"),
            h=hgt(XFH, "top of the crossfader cap", 0.5),
            shape="fin",
        )
    ),
    look=dict(type="channel_fader", style="plastic"),
    dims=dict(
        ridge_w=drw(6.4, "TOP", "ridge, x 158.81 to 165.23"),
        ridge_len=drw(20.3, "TOP", "ridge, y 70.0 to 90.3"),
        line_w=drw(1.0, "TOP", "white line at each end", 0.15),
        line_len=drw(6.3, "TOP", "white line, y 68.5 to 74.8", 0.4),
    ),
    profile=dict(
        kind="solids",
        what="outline across the ridge; drawn with the ridge along the width, turned in place",
        c="photo",
        src="FRONT+SIDEL+TOP",
        tol=0.5,
        solids=[
            dict(
                side=[
                    [-5.5, 0.8],
                    [-5.5, 2.2],
                    [-4.6, 6.0],
                    [-3.7, 11.0],
                    [-3.2, XFH - 1.0],
                    [-2.7, XFH - 0.1],
                    [-2.2, XFH],
                    [2.2, XFH],
                    [2.7, XFH - 0.1],
                    [3.2, XFH - 1.0],
                    [3.7, 11.0],
                    [4.6, 6.0],
                    [5.5, 2.2],
                    [5.5, 0.8],
                ],
                w=23.4,
                round=0.3,
                within=dict(inset=[[0, 0], [0, 2], [1.2, 9], [1.55, XFH + 1]], w=23.4, d=11.0, r=4.6),
            ),
            dict(box=[4.6, 1.0, 0.08], at=[-7.8, 0, XFH - 0.02], colour=WHITE),
            dict(box=[4.6, 1.0, 0.08], at=[7.8, 0, XFH - 0.02], colour=WHITE),
            dict(box=[0.5, 1.0, XFH - 3], at=[-11.05, 0, 2.6], colour=WHITE, tilt=0),
            dict(box=[0.5, 1.0, XFH - 3], at=[11.05, 0, 2.6], colour=WHITE),
        ],
    ),
    material="plastic",
    colour="#141415",
    finish="satin black",
    motion=dict(kind="slide", travel_mm=drw(44.8, "TOP", "end marks, x 139.55 to 184.34", 0.5)),
    detail=[
        "Tall blade with round ends on a wider foot.",
        "A white line runs up each end and 5 mm onto the top; the middle is free.",
    ],
    refs=[
        ("FRONT", "outline from the front"),
        ("SIDEL", "outline from the end"),
        ("NMIX", "at an angle"),
        ("NWHITE", "at an angle, white version"),
        ("TOP", "plan"),
    ],
    build=["Pull the outline 23.4 mm, round the ends in plan."],
    unknown=["stem"],
)
P.part(
    "xf_floor",
    "Red channel under the crossfader",
    "panel",
    dict(
        w=drw(52.4, "TOP", "inner line", 0.3),
        d=drw(3.2, "TOP", "inner line", 0.3),
        h=est(1.0, "floor of the channel", 0.5),
        corner_r=est(0.4, "corner", 0.2),
    ),
    dims=dict(slit_w=drw(1.2, "TOP", "two middle lines", 0.2)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.4,
        solids=[dict(box=[52.4, 3.2, 1.0], colour="#a81410"), dict(box=[52.0, 1.2, 0.06], at=[0, 0, 1.0], colour="#050505")],
    ),
    material="red plastic",
    colour="#a81410",
    finish="satin",
    refs=[
        ("NMIX", "red channel at an angle"),
        ("NWHITE", "channel of the white version"),
        ("TOP", "plan"),
        ("NTOP", "from above"),
    ],
    build=["Red strip with a dark slit, 1 mm below the plate."],
    unknown=["depth"],
)
P.part(
    "jack_35",
    "3.5 mm socket",
    "socket",
    dict(dia=hs(4.1, "dark hole", 0.2), protrude=est(0, "level with the wall", 0.2)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=pub(3.5, "SPEC", "1/8 inch (3.5 mm)")),
    material="black plastic",
    colour="#0d0d0e",
    finish="satin",
    standard="jack-3.5-panel",
    refs=[("SIDEL", "MAIN socket straight on"), ("SIDER", "headphone socket straight on"), ("SIDEP", "place on the panel")],
    build=["Plain round hole in the wall, socket behind it."],
)
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=hs(9.5, "outer edge of the opening", 0.3),
        hgt=hs(3.8, "outer edge of the opening", 0.3),
        recess=est(0.3, "nearly level with the wall", 0.3),
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#b9bbbd",
    finish="plated",
    standard="usb-c-receptacle",
    refs=[("SIDER", "socket straight on"), ("SIDEP", "place on the panel")],
    build=["Shared USB-C socket."],
)

# ---- placement -----------------------------------------------------------------------------------------------------------
zf = float(H)
at = lambda x, y, how="middle of the piece": (drw(x, "TOP", how), drw(y, "TOP", how))
PX = (42.08, 61.78, 81.48, 101.2)
for s, dx in (("deck_left", 0), ("deck_right", 202.78)):
    X = lambda v: round(v + dx, 2)
    P.put("key_long", f"{s}.acapel", at(X(20.06), 22.94), s, "Acapella", cap_text="ACAPEL", light="#ffffff", manual_ref="18")
    P.put("key_long", f"{s}.instru", at(X(20.06), 35.65), s, "Instrumental", cap_text="INSTRU", light="#ffffff", manual_ref="19")
    P.put("key_cue", f"{s}.cue", at(X(20.06), 54.65), s, "Cue", cap_text="CUE", light="#ff3a2c", manual_ref="13")
    P.put(
        "key_play",
        f"{s}.play",
        at(X(20.06), 77.36),
        s,
        "Play / pause",
        cap_icon="play triangle and two pause bars",
        light="#ffffff",
        manual_ref="14",
    )
    P.put(
        "key_mode", f"{s}.mode", at(X(42.08), 59.64), s, "Pad mode; held: shift", cap_text="MODE", label="SHIFT", manual_ref="16"
    )
    P.put("key_long", f"{s}.sync", at(X(101.2), 59.64), s, "Sync", cap_text="SYNC", light="#ffffff", manual_ref="12")
    for i, x in enumerate(PX):
        P.put("pad", f"{s}.pad{i + 1}", at(X(x), 77.36), s, f"Pad {i + 1}", photo_color="#ff3a2c", manual_ref="15")
    for x, n, t in (
        (56.18, "hot_cue", "HOT CUE"),
        (66.49, "loops", "LOOPS"),
        (76.79, "sampler", "SAMPLER"),
        (87.1, "stems", "STEMS"),
    ):
        P.put("led", f"{s}.lamp_{n}", at(X(x), 59.66), s, f"{t.capitalize()} mode lamp", label=t, manual_ref="17")
    jc = T["F6140" if not dx else "F6139"]
    P.put("jog", f"{s}.jog", jc, s, "Jog wheel", manual_ref="10")
    P.place("jog_ring", f"{s}.jog_ring", jc.x, jc.y, zf, parent=f"{s}.jog")
    P.place("jog_well", f"{s}.jog_well", jc.x, jc.y, zf - 3.0)
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        at(X(101.2), 27.44, "cap as drawn"),
        s,
        "Pitch",
        type="pitch_fader",
        slot=dict(x=X(101.2), y0=8.8, y1=46.05, w=2.7),
        scale=dict(x0=X(91.0), x1=X(111.0), y0=12.02, y1=42.85, ticks=9, major_every=4),
        manual_ref="11",
    )
for i, x, y, t, l, r in (
    ("level_1", 124.8, 16.32, "Channel level 1", "LEVEL", 6),
    ("level_2", 199.23, 16.32, "Channel level 2", "LEVEL", 6),
    ("main_level", 146.4, 11.34, "Main level", "MAIN LEVEL", 4),
    ("cue_level", 177.63, 11.34, "Cue level", "CUE LEVEL", 9),
    ("filter_1", 124.8, 38.87, "Filter / low 1", "FILTER/LOW", 5),
    ("filter_2", 199.23, 38.87, "Filter / low 2", "FILTER/LOW", 5),
):
    P.put("knob", f"mixer.{i}", at(x, y, "middle of the knob"), "mixer", t, sublabel=l, manual_ref=str(r))
bc = T["F6144"]
P.put("browse_knob", "mixer.browse", bc, "mixer", "Browse, press to open", sublabel="BROWSE", manual_ref="1")
P.place("browse_ring", "mixer.browse_ring", bc.x, bc.y, zf, parent="mixer.browse")
for n, i, f in ((1, "load_1", "F6191"), (2, "load_2", "F6190")):
    P.put(
        "key_round",
        f"mixer.{i}",
        T[f],
        "mixer",
        f"Load to deck {n}",
        cap_text=str(n),
        sublabel="LOAD",
        light="#ffffff",
        manual_ref="2",
    )
for n, i, f in ((1, "pfl_1", "F6192"), (2, "pfl_2", "F6894")):
    P.put(
        "key_round",
        f"mixer.{i}",
        T[f],
        "mixer",
        f"Headphone cue, channel {n}",
        cap_icon="headphones",
        light="#ffffff",
        manual_ref="8",
    )
P.put("key_fade", "mixer.fade_fx", at(162.02, 52.76), "mixer", "Fade FX", cap_text="FADE FX", light="#ff3a2c", manual_ref="20")
P.put("led", "mixer.lamp_bluetooth", at(162.0, 11.34), "mixer", "Bluetooth lamp", light="#ffffff", manual_ref="3")
P.put(
    "xf_cap",
    "mixer.crossfader",
    at(162.02, 80.16, "cap as drawn"),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=80.16, x0=135.41, x1=188.63, w=3.7),
    scale=dict(x0=139.55, x1=184.34, y0=70.98, y1=89.65, ticks=2, major_every=1),
    manual_ref="7",
)
P.place(
    "xf_floor",
    "mixer.xf_floor",
    drw(162.02, "TOP", "middle of the channel"),
    drw(80.16, "TOP", "middle of the channel"),
    zf - 2.4,
)
P.put(
    "jack_35",
    "left.main",
    (hs(11.6, "middle of the hole; the printed bracket ends at 11.8", 0.5), hs(10.6, "middle of the hole above the desk", 0.5)),
    "left",
    "Main out",
    face="left",
    manual_ref="21",
)
P.put(
    "jack_35",
    "right.phones",
    (hs(47.0, "middle of the hole; the printed bracket ends at 47.5", 0.5), hs(10.6, "middle of the hole above the desk", 0.5)),
    "right",
    "Headphones",
    face="right",
    manual_ref="23",
)
P.put(
    "usb_c",
    "right.usb",
    (hs(15.1, "middle; the printed bracket ends at 15.5", 0.5), hs(9.9, "middle above the desk", 0.5)),
    "right",
    "USB-C",
    face="right",
    manual_ref="22",
)

# ---- printing ------------------------------------------------------------------------------------------------------------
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


def dots(pts, d, c=WHITE, **k):
    P.print(
        "printed_dots",
        [
            r2(min(p[0] for p in pts) - d / 2),
            r2(min(p[1] for p in pts) - d / 2),
            r2(max(p[0] for p in pts) + d / 2),
            r2(max(p[1] for p in pts) + d / 2),
        ],
        "TOP",
        points=[[r2(a), r2(b)] for a, b in pts],
        dot_mm=d,
        color=c,
        **k,
    )


def shape(fid, name, dx=0, c=WHITE, on=None):
    f = T.F[fid]
    q = [[r2(u + dx), r2(v)] for u, v in f["pts"]]
    P.print(
        "printed_icon",
        [r2(f["x0"] + dx), r2(f["y0"]), r2(f["x1"] + dx), r2(f["y1"])],
        "TOP",
        icon=name,
        color=c,
        outlines=[q],
        **({"on": on} if on else {}),
    )


P.brand([4.4, 4.2, 41.1, 8.9], "TOP", "model name, white")
P.brand([215.0, 6.2, 238.0, 11.3], "TOP", "partner logo, white")
P.brand([141.4, 58.3, 183.2, 66.1], "TOP", "maker logo, white")
say("MAIN", 7.87, 13.4, 15.5, 15.6)
path([[1.5, 11.85], [3.5, 11.85], [4.05, 12.4], [4.05, 14.1], [4.65, 14.7], [6.6, 14.7]], 0.4)
path([[318.6, 4.4], [320.0, 4.4], [320.6, 5.0], [320.6, 14.9], [321.2, 15.5], [322.7, 15.5]], 0.4)
path([[318.5, 50.0], [319.8, 50.0], [320.4, 49.4], [320.4, 48.2], [321.0, 47.55], [322.4, 47.55]], 0.4)
shape("F459", "headphones")
P.print("printed_frame", [305.4, 3.25, 308.1, 5.3], "TOP", corner_r=0.2, line_mm=0.35, color=WHITE, note="laptop")
lines([[304.7, 5.95, 308.8, 5.95]], 0.5)
P.print("printed_frame", [310.6, 3.2, 312.75, 6.3], "TOP", corner_r=0.4, line_mm=0.35, color=WHITE, note="phone")
say("/", 313.6, 3.2, 314.8, 6.3)
path([[316.9, 3.1], [315.5, 4.9], [317.0, 4.6], [315.7, 6.4]], 0.5)
for s, dx in (("deck_left", 0), ("deck_right", 202.78)):
    X = lambda v: r2(v + dx)
    jx = 61.72 + dx if not dx else 264.5
    say("ACAPEL", X(14.5), 21.86, X(25.5), 23.95, on=f"{s}.acapel")
    say("INSTRU", X(14.87), 34.57, X(25.14), 36.67, on=f"{s}.instru")
    say("CUE", X(16.48), 53.37, X(23.45), 55.98, "#ff3a2c", on=f"{s}.cue")
    say("MODE", X(38.4), 58.61, X(46.5), 60.7, on=f"{s}.mode")
    say("SYNC", X(97.17), 58.62, X(104.66), 60.72, on=f"{s}.sync")
    P.print(
        "printed_icon",
        [X(17.11), 75.41, X(22.91), 79.4],
        "TOP",
        icon="play and pause",
        on=f"{s}.play",
        color=WHITE,
        outlines=[
            [[X(17.11), 75.41], [X(19.38), 77.4], [X(17.11), 79.4]],
            [[X(21.26), 75.52], [X(21.86), 75.52], [X(21.86), 79.31], [X(21.26), 79.31]],
            [[X(22.31), 75.52], [X(22.91), 75.52], [X(22.91), 79.31], [X(22.31), 79.31]],
        ],
    )
    lines([[X(20.15), 63.8, X(20.15), 67.7]], 0.7)
    lines([[X(36.1), 54.3, X(37.9), 54.3]], 0.35)
    say("SHIFT", X(38.89), 53.23, X(46.2), 55.32, GREY, weight="light")
    for t, a, b in (("HOT CUE", 52.04, 60.58), ("LOOPS", 63.26, 69.51), ("SAMPLER", 72.16, 81.43), ("STEMS", 83.86, 90.34)):
        say(t, X(a), 61.69, X(b), 63.12)
    say("FX", X(70.6), 58.94, X(72.76), 60.33)
    lines([[X(69.55), 59.65, X(70.05), 59.65], [X(73.2), 59.65, X(73.75), 59.65]], 0.3)
    lines([[X(a), y, X(b), y] for y in (12.02, 27.44, 42.85) for a, b in ((91.3, 97.7), (104.4, 110.7))], 0.7)
    lines(
        [[X(a), y, X(b), y] for y in (15.88, 19.73, 23.58, 31.29, 35.15, 39.0) for a, b in ((92.35, 97.7), (104.35, 109.7))], 0.35
    )
    say("-%", X(87.2), 10.12, X(90.41), 12.28, GREY)
    say("+%", X(86.53), 42.5, X(90.05), 44.66, GREY)
    dots(
        [
            [
                jx + 9.85 * math.cos(2 * math.pi * (i + 0.25) / 39 - math.pi / 2),
                29.55 + 9.85 * math.sin(2 * math.pi * (i + 0.25) / 39 - math.pi / 2),
            ]
            for i in range(39)
        ],
        1.35,
        on=f"{s}.jog",
        level=WH,
    )
    dots(
        [
            [
                jx + 8.4 * math.cos(2 * math.pi * (i + 0.25) / 39 - math.pi / 2),
                29.55 + 8.4 * math.sin(2 * math.pi * (i + 0.25) / 39 - math.pi / 2),
            ]
            for i in range(39)
        ],
        0.85,
        on=f"{s}.jog",
        level=WH,
    )
for x in (113.05, 210.98):
    lines([[x, 6.5, x, 86.4]], 1.35, "#e02218", note="red strip between deck and mixer")


def ends(x, y, a="MIN", b="MAX"):
    lx = {
        124.8: (116.34, 122.9, 126.96, 134.04),
        199.23: (190.77, 197.33, 201.39, 208.47),
        146.4: (137.84, 144.4, 148.65, 155.73),
        177.63: (168.99, 175.55, 179.81, 186.88),
    }[x]
    say(a, lx[0], r2(y + 5.5), r2(lx[0] + 3.7), r2(y + 7.0))
    say(b, r2(lx[3] - 4.2), r2(y + 5.2), lx[3], r2(y + 6.7))
    path([[x - 2.6, y + 4.2], [x - 3.5, y + 5.9], [x - 4.2, y + 6.4]], 0.5)
    path([[x + 2.7, y + 4.0], [x + 3.7, y + 5.7], [x + 4.5, y + 6.2]], 0.5)


for x, y in ((124.8, 16.32), (199.23, 16.32), (146.4, 11.34), (177.63, 11.34)):
    ends(x, y)
say("LEVEL", 120.96, 25.5, 129.31, 27.6)
say("LEVEL", 195.07, 25.44, 203.42, 27.47)
say("MAIN LEVEL", 137.96, 20.7, 154.82, 22.72)
say("CUE LEVEL", 169.91, 20.7, 185.06, 22.76)
for x, a in ((124.6, 116.46), (199.15, 191.06)):
    path(
        [[x + 7.85 * math.sin(math.radians(t)), 38.8 - 7.85 * math.cos(math.radians(t))] for t in range(-150, 151, 6)],
        0.45,
        note="ring round the knob, open at the front",
    )
    P.print(
        "printed_frame",
        [r2(x - 0.6), 30.35, r2(x + 0.6), 31.55],
        "TOP",
        corner_r=0.6,
        line_mm=0.25,
        color=WHITE,
        note="small ring at the middle position",
    )
    say("LO", r2(x - 3.35), 45.3, r2(x - 1.0), 47.2, GREY)
    say("HI", r2(x + 1.3), 45.3, r2(x + 3.45), 47.2, GREY)
    say("FILTER/LOW", a, 48.3, r2(a + 16.6), 50.5)
for x, y in ((144.82, 0), (179.35, 0)):
    say("LOAD", r2(x - 3.63), 36.4, r2(x + 3.63), 38.49)
say("FILTER/LOW", 137.82, 39.74, 151.71, 41.69, GREY, weight="light")
say("VINYL", 175.89, 39.77, 182.72, 41.55, GREY, weight="light")
say("BROWSE", 156.26, 42.87, 168.15, 44.96)
say("FADE FX", 156.23, 51.78, 167.65, 53.81, "#ff3a2c", on="mixer.fade_fx")
say("1", 143.91, 27.97, 145.83, 31.52, on="mixer.load_1")
say("2", 178.04, 27.91, 180.44, 31.52, on="mixer.load_2")
for x, i in ((124.75, 1), (199.07, 2)):
    f = min(
        (f for f in T.F.values() if abs(f["x"] - x) < 0.2 and abs(f["y"] - 58.9) < 0.3 and 5 < f["w"] < 6.5 and f.get("pts")),
        key=lambda f: -len(f["pts"]),
    )
    shape(f["id"], "headphones", on=f"mixer.pfl_{i}")
bt = min(
    (f for f in T.F.values() if abs(f["x"] - 161.9) < 0.2 and abs(f["y"] - 7.5) < 0.3 and f.get("pts")), key=lambda f: -f["w"]
)
P.print(
    "printed_icon",
    [160.67, 5.84, 163.15, 9.15],
    "TOP",
    icon="bluetooth",
    color=WHITE,
    outlines=[[[r2(u), r2(v)] for u, v in bt["pts"]]],
)
lines([[x, a, x, b] for x in (139.55, 184.34) for a, b in ((71.3, 76.2), (84.1, 89.3))], 0.7)

# ---- rest ----------------------------------------------------------------------------------------------------------------
P.gaps = [
    "bottom: no picture of the underside was found (the picture on the Serato page answers with an error); feet, screws, vents and label are not known, the feet are a guess.",
    "inside: no service manual, spare part or inside picture was found; the unit is new (2026).",
    "How deep the two hollows run under the case and the thickness of the walls are not visible.",
    "Second-hand shops have no used unit yet; the photos are the maker's and Serato's own.",
    "The maker also sells a white version: white top, light grey case, grey wheels, caps and knobs, the same print in black.",
]
P.brief = dict(
    summary="Pocket controller, a 324 x 93 mm bar: matt black top on a white tub, two small wheels in glossy red rings, a row of four red-framed pads a deck, white and red milky keys, tall black faceted knobs, red strips between decks and mixer.",
    start_from="A rounded box 324 x 92.9 x 21.4 mm with corner radius 6.",
    new_shapes=[
        "Wheel 48.2 mm with 30 shallow hollows, flat top with two rings of white dots.",
        "Glossy red rings with a lip and an inner slope.",
        "Milky keys with a black field and cut-out lettering.",
        "Faceted cone knobs: 19 sides small, 18 sides BROWSE.",
        "Fader caps with a ridge and hollow flanks.",
        "White tub with a long finger hollow under the front and the rear edge.",
    ],
)
P.play = [
    "ACAPEL and INSTRU isolate the voice or the music at once.",
    "MODE steps through the pad modes, shown by the four lamps; held it is SHIFT.",
    "Jog: the top scratches in vinyl mode, the edge bends the pitch.",
    "CUE, PLAY, SYNC; pitch slider.",
    "LEVEL and FILTER/LOW for each channel, MAIN LEVEL and CUE LEVEL.",
    "FADE FX: the crossfader then drives the fade effect.",
    "BROWSE turns through the library, LOAD 1 and 2 put a track on a deck; with SHIFT they switch FILTER/LOW and vinyl mode.",
    "Headphone keys send a channel to the headphones.",
]
R = P.raw
for k, f in (("ANGL", "angl"), ("ANGR", "angr"), ("ANGF", "angf"), ("NHERO", "nhero")):
    if os.path.exists(f"{R}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if os.path.exists(f"{R}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json")
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
