"""Numark Party Mix III (2025) packet. Run from the packet folder:
     MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python -I tools/packet.py        (needs the private raw folder, see sources.json)
Places come from the maker's own top view drawing (a picture of 1401 px, to scale, read to about 0.15 mm); heights, walls and side outlines
from straight-on photos of all four sides, 1800 px, and from cameras solved for the angled photos."""

import json, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-party-mix-iii"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. SOURCES ----------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    "drawing/numark_drex_features_screen.png",
    title="Maker's online guide: top view drawing with numbers, 1401 px",
    tag="drw",
    tol=0.2,
)
P.source("SPEC", url="https://www.numark.com/new/party-mix-3/", title="Maker's product page: size, weight, power, audio")
P.source(
    "FLAT", "sera_top-down-flat-xl.jpg", title="Serato hardware page, straight from above on white, 1800 px", tag="photo", tol=0.3
)
P.source("FRONT", "sera_front-xl.jpg", title="Serato hardware page, straight from the front, 1800 px", tag="photo", tol=0.3)
P.source("REAR", "sera_back-xl.jpg", title="Serato hardware page, straight from behind, 1800 px", tag="photo", tol=0.3)
P.source("LEFT", "sera_side-left-xl.jpg", title="Serato hardware page, left end straight on, 1800 px", tag="photo", tol=0.2)
P.source("RIGHT", "sera_side-right-xl.jpg", title="Serato hardware page, right end straight on, 1800 px", tag="photo", tol=0.2)
P.source("ANGLE", "sera_top-down-angle-xl.jpg", title="Serato hardware page, from the front and above, 1800 px")
P.source("ANGLE_L", "sera_top-left-angle-xl.jpg", title="Serato hardware page, from the front left and above, 1800 px")
P.source("ANGLE_R", "sera_top-right-angle-xl.jpg", title="Serato hardware page, from the front right and above, 1800 px")
P.source("HERO", "sera_hero-xl.jpg", title="Serato hardware page, from above on black, 1800 px")
P.source(
    "MIX", "djkit_Close-up_of_a_Numark_DJ_mixer_party_mix_iii.jpg", title="DJkit shop page, maker photo: mixer close up, 1920 px"
)
P.source(
    "CORNER_R",
    "djkit_DJ_Controller_with_Built-in_Light_Show.jpg",
    title="DJkit shop page, maker photo: right deck and front right corner, 1920 px",
)
P.source("CORNER_L", "djkit_Numark_dj_controller_uk.jpg", title="DJkit shop page, maker photo: front left corner, 1920 px")
P.source("K_LEFT", "djkit_Party_Mix_3_side_view.jpg", title="DJkit shop page, maker photo: left end with its shadow, 1920 px")
P.source(
    "K_RIGHT",
    "djkit_DJ_Controller_and_Lights_-_Numark_Party_Mix_III.jpg",
    title="DJkit shop page, maker photo: right end, 1920 px",
)
P.source("K_REAR", "djkit_Built_in_light_show_Numark_Party_Mix_III.jpg", title="DJkit shop page, maker photo: rear, 1920 px")
P.source(
    "MT_REAR",
    "musictech_Party-Mix_2000x1500.jpg",
    title="MusicTech news: real unit from behind in the dark, three lit balls, 2000 px",
)
P.source("CF_DARK", "co_Numark-Party-Mix_d.png", title="Review picture: real unit in the dark, all keys lit, 1920 px")
P.source(
    "U_BOX", "marktplaats_51ca08c7-3c2b-4961-81c4-14582d49f7dd.jpg", title="Used unit in its box from above, lights off, 1600 px"
)
P.source("U_TOP", "marktplaats_f35afadd-8ad1-4648-af63-2df8c635182b.jpg", title="Used unit on its box from above, lights off")
P.source(
    "II_BALL",
    url="https://cf1.zzounds.com/media/productmedia/fit%2C2018by3200/quality%2C85/2_835453-efd1442574d41cfcb2b8fd3f58cb8be4.jpg",
    title="Sister unit with the same light balls (Party Mix Live): maker photo of a real unit, three lit balls close up, 2018 px",
    kind="photo",
)

d = lambda v, how, tol=0.2: drw(v, "TOP", how, tol)
fr = lambda v, how, tol=0.3: photo(v, "FRONT", how, tol)
le = lambda v, how, tol=0.2: photo(v, "LEFT", how, tol)
ri = lambda v, how, tol=0.2: photo(v, "RIGHT", how, tol)
be = lambda v, how, tol=0.3: photo(v, "REAR", how, tol)
fl = lambda v, how, tol=0.25: photo(v, "FLAT", how, tol)
WHITE, RED = "#eef0f1", "#b3141a"
REDL, MILK, DARK = "#ff4238", "#f2f4f8", "#0a0a0b"
RAS = json.load(open(f"{RAW}/work/ras.json"))  # black marks and white fields of the drawing with their boxes in mm


def B(x0, y0, x1, y1, m=0.3):
    """box round all black marks of the drawing that lie inside this window"""
    L = [
        q
        for q in RAS
        if q["kind"] == "mark" and q["x0"] >= x0 - m and q["x1"] <= x1 + m and q["y0"] >= y0 - m and q["y1"] <= y1 + m
    ]
    if not L:
        raise SystemExit(f"no mark in {x0, y0, x1, y1}")
    return [r2(min(q["x0"] for q in L)), r2(min(q["y0"] for q in L)), r2(max(q["x1"] for q in L)), r2(max(q["y1"] for q in L))]


r2 = lambda v, n=2: round(float(v), n) + 0.0
cs = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))

# ---- 2. BODY -------------------------------------------------------------------------------------------------------------
F0 = 1.5  # gap between the lower edge of the case and the desk
W = pub(339.0, "SPEC", "the top drawing is scaled to this width")
D = d(197.7, "outline without the light balls; 197.6 on the straight photo from above", 0.3)
FOOT = est(
    F0,
    "no picture shows the underside; the photos of both ends show a thin shadow gap, and the published height is 2 to 3 mm more than case and knobs together",
    1.2,
)
H = photo(
    27.0 + F0,
    "FRONT+LEFT+REAR",
    "case from its lower edge to the top face: 26.9 at the front, 26.9 at the left end, 27.2 at the rear; plus the gap over the desk",
    0.4,
)
Z = float(H)
JX, JY = (64.15, 275.0), 64.35
P.identity = dict(
    brand="Numark",
    model="Party Mix III",
    maker="inMusic",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2025, "shop and news pages", 1),
    status="current",
    naming='Show as "in the style of a compact party controller"; never as the maker\'s product.',
    colours=["black and white"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(8.0, "corner of the outline", 0.4),
    published=dict(
        width_mm=W,
        depth_mm=pub(205, "SPEC", "over the light balls; the drawing gives 205.3"),
        height_mm=pub(47, "SPEC", "desk to knob tops"),
        weight_kg=pub(1.1, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_depth_mm=d(205.25, "case and light balls", 0.3),
        cover_height_mm=photo(6.3, "FRONT+LEFT", "black cover: 6.0 at the front, 6.4 at the left end", 0.3),
        top_edge_fillet_mm=d(1.2, "second outline line", 0.2),
    ),
    feet=dict(
        count=4,
        note="the case itself stands on its four corners: arched cut-outs in all four walls leave four corner blocks 64 to 78 mm wide; pads under them are not seen on any picture",
    ),
    engine=dict(
        body_color="#ececee",
        face_color="#1b1c1e",
        top_color="#202124",
        legend_color=WHITE,
        legend_dim_color=WHITE,
        top_roughness=0.6,
        top_metalness=0.0,
        body_roughness=0.45,
        edge_round_mm=1.2,
    ),
    modules=[
        dict(id="deck_left", x=[0, 125.2], y=[0, 197.7]),
        dict(id="mixer", x=[127.8, 211.4], y=[0, 197.7]),
        dict(id="deck_right", x=[214.0, 339.0], y=[0, 197.7]),
    ],
)
P.materials = [
    dict(part="top cover", material="ABS (est)", finish="matt black, very fine grain", color="#202124", src="MIX+CORNER_R"),
    dict(part="lower case", material="ABS (est)", finish="satin white", color="#ececee", src="CORNER_L+CORNER_R"),
    dict(part="red rings, strips and slot liners", material="plastic", finish="satin deep red", color=RED, src="MIX+CORNER_R"),
    dict(
        part="jog wheel",
        material="plastic",
        finish="rim satin black, disc smooth black with a faint shine, bright silver ring between them",
        color="#141415",
        src="MIX+U_BOX",
    ),
    dict(
        part="keys",
        material="milky plastic, printed black on top",
        finish="satin",
        color="#8b8d90 off, glowing when lit",
        src="CORNER_R+U_BOX",
    ),
    dict(
        part="light balls",
        material="clear plastic",
        finish="clear, cut in flat facets like a gem",
        color="#e8eef2",
        src="REAR+MT_REAR",
    ),
]
P.specs = dict(
    power="USB-C, 5 V, 500 mA",
    weight_kg=1.1,
    software="Serato DJ Lite",
    audio="24 bit, 48 kHz",
    bluetooth="audio in",
    jog="touch top, 93.6 mm disc",
    pads="8 per deck",
    lights="three RGB party lights at the rear",
)
P.io = [
    dict(panel="left", what="USB-C", count=1),
    dict(panel="left", what="party light mode button", count=1),
    dict(panel="right", what="main out, 3.5 mm stereo jack", count=1),
    dict(panel="right", what="headphones, 3.5 mm stereo jack", count=1),
    dict(panel="rear", what="party light behind a faceted ball", count=3),
]
P.check("depth over the light balls: drawing against the published 205 mm", 205.25, 205, "SPEC", 0.6)
P.check("depth of the case on the straight-on photo, width as scale", 197.6, 197.7, "FLAT", 0.4)
P.check("height of the case: left end against front", 26.9, 26.9, "LEFT", 0.3)
P.check("jog axis to jog axis: drawing against straight-on photo", 210.85, 210.7, "FLAT", 0.5)
P.check("height, desk to knob tops, against the published 47 mm", 46.1, 47, "SPEC", 2.0)

# ---- 3. CASE -------------------------------------------------------------------------------------------------------------
CX, CY = 169.5, 98.85
SEAM = 20.7 + F0  # lower edge of the black cover above the desk
ARCHX = [
    [64.8, 0.0],
    [68.0, 2.2],
    [71.5, 4.3],
    [74.5, 5.6],
    [77.8, 6.05],
]  # arch in front and rear wall: distance from the end, height over the lower edge
ARCHY = [
    [45.6, 0.0],
    [48.8, 2.6],
    [52.0, 4.7],
    [55.0, 6.0],
    [58.0, 6.4],
]  # the same in both end walls: distance from the rear edge
DIP = [
    [104.3, 20.7],
    [108.5, 19.9],
    [111.5, 18.3],
    [114.0, 16.2],
    [116.5, 14.3],
    [119.8, 13.4],
]  # black part of the rear wall between the balls: x, height
BALLS = ((1, 137.45), (2, 169.55), (3, 201.55))
P.part(
    "lower_case",
    "Lower case, white",
    "chassis",
    dict(
        w=fr(338.4, "0.3 narrower than the cover at each end"),
        d=le(197.1, "0.3 inside the cover at both ends"),
        h=photo(20.7, "FRONT+LEFT", "lower edge to the seam under the black cover: 21.0 at the front, 20.5 at the left end", 0.3),
    ),
    dims=dict(
        corner_r=d(7.7, "follows the cover", 0.5),
        wall_t=est(2.2, "usual wall of a moulded case of this size", 0.6),
        arch_h_front=fr(6.05, "flat middle of the cut-out in front and rear wall"),
        arch_h_end=le(6.4, "the same in both end walls"),
        arch_front=dict(
            pts=ARCHX,
            c="photo",
            src="FRONT",
            tol=0.5,
            what="left half of the cut-out in the front wall: x from the end, height above the lower edge; right half is its mirror image",
        ),
        arch_end=dict(
            pts=ARCHY,
            c="photo",
            src="LEFT+RIGHT",
            tol=0.5,
            what="rear half of the cut-out in the end walls: y from the rear edge, height above the lower edge; front half is its mirror image",
        ),
        rear_dip=dict(
            pts=DIP,
            c="photo",
            src="REAR",
            tol=0.5,
            what="upper edge of the white rear wall beside the balls: x from the left end of the unit, height above the lower edge; mirrored on the other side; between them the edge runs level at 13.4",
        ),
        ball_opening_dia=be(21.9, "round openings, upper half in the black cover"),
        pocket_left_y0=le(84.3, "sunk field in the left end: y from the rear edge, at its upper end"),
        pocket_left_y1=le(114.3, "its other side"),
        pocket_right_y0=ri(86.5, "sunk field in the right end"),
        pocket_right_y1=ri(111.1, "its other side"),
        pocket_bottom_z=photo(
            12.0, "LEFT+RIGHT", "lower edge of both sunk fields, corners 2.5 mm round, above the lower edge of the case", 0.3
        ),
        pocket_depth=est(1.0, "shadow at its edge", 0.5),
        bottom_z=est(
            6.4, "underside between the corner blocks: not lower than the arches, else it would be seen through them", 1.0
        ),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#ececee",
    finish="satin white, smooth",
    detail=[
        "Four walls with round corners. In the middle of all four walls an arch is cut out below, so the case stands on four corner blocks.",
        "Both end walls have a sunk field for the sockets; its upper part is black (cover), its lower part white.",
        "In the middle of the rear wall the white edge dips and the black cover comes down between and beside the balls.",
        "Maker word front left, partner word front right, the same at the rear (blank zones).",
    ],
    refs=[
        ("CORNER_L", "front left corner, arches"),
        ("CORNER_R", "front right corner"),
        ("FRONT", "arch in the front wall"),
        ("REAR", "rear wall"),
        ("LEFT", "left end with sunk field"),
        ("RIGHT", "right end with sunk field"),
        ("K_LEFT", "left end with shadow"),
    ],
    build=[
        "Rounded box, open on top, wall 2.2 mm (estimate).",
        "Cut the arches through from front to rear and from end to end.",
        "Cut dip, ball openings and sunk fields.",
    ],
    unknown=["underside: screws, labels, vents, pads", "wall thickness", "ribs inside"],
)
P.part(
    "top_cover",
    "Top cover, black",
    "plate",
    dict(w=W, d=D, h=est(2.0, "usual wall of a moulded cover", 0.6), corner_r=d(8.0, "corner of the outline", 0.4)),
    dims=dict(edge_r=d(1.2, "second outline line, 1.2 inside", 0.2)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#202124",
    finish="matt black, very fine grain; white print",
    detail=[
        "One piece over the whole unit with a rounded edge. Red parts under it show through its openings: round both jogs, in the two long seams, round BROWSE and in three fader slots."
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("FLAT", "straight from above"),
        ("HERO", "from above on black"),
        ("MIX", "surface, slots and seams close up"),
        ("U_BOX", "real unit from above"),
        ("CORNER_R", "edge close up"),
    ],
    build=["Rounded plate, edge 1.2 mm.", "Cut one opening for every control from assembly.json, two seams, two jog wells."],
    unknown=["true thickness"],
)
P.part(
    "cover_skirt",
    "Top cover, side walls (one moulding with the top cover)",
    "chassis",
    dict(w=W, d=D, h=photo(13.6, "FRONT+REAR", "from the lowest point under the balls to the top face; 6.3 all round", 0.4)),
    dims=dict(
        skirt_h=photo(6.3, "FRONT+LEFT", "all round", 0.3),
        corner_r=d(8.0, "corner of the outline", 0.4),
        wall_t=est(2.2, "usual wall", 0.6),
        tab_x0=be(104.3, "the middle of the rear wall comes down from here", 0.6),
        tab_x1=be(234.7, "to here", 0.6),
        tab_bottom_z=be(13.4, "lower edge of the tab above the lower edge of the case"),
        lip=photo(0.5, "LEFT+CORNER_L", "fine step along the lower edge", 0.2),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1b1c1e",
    finish="matt black, very fine grain",
    detail=[
        "At the rear it comes down in a soft curve to the height of the ball axes.",
        "At both ends a black field reaches 3.4 mm lower and lies 1 mm deeper.",
    ],
    refs=[
        ("REAR", "rear tab"),
        ("LEFT", "left field"),
        ("RIGHT", "right field"),
        ("CORNER_L", "front left corner"),
        ("MT_REAR", "real unit: rear tab"),
    ],
    build=["Rounded frame under the top cover.", "Add the rear tab, cut the balls."],
    unknown=["wall thickness"],
)
RR = 57.75
P.part(
    "red_ring",
    "Red ring round the jog wheel",
    "ring",
    dict(dia=d(115.5, "outer drawn line pair 114.3 and 116.2", 0.5), h=est(1.2, "only its top is seen", 0.8)),
    dims=dict(
        opening_dia=d(116.1, "round opening in the top cover: outer line", 0.4),
        inner_dia=d(110.4, "inner line", 0.4),
        sunk=photo(0.2, "MIX+CORNER_R", "a hair below the black top", 0.3),
    ),
    look=dict(type="trim"),
    material="plastic",
    colour=RED,
    finish="satin deep red",
    refs=[
        ("MIX", "ring close up", [1480, 250, 1920, 1280]),
        ("CORNER_R", "ring close up"),
        ("FLAT", "both rings from above"),
        ("TOP", "lines"),
        ("U_BOX", "real unit"),
    ],
    build=["Flat ring in the round opening of the cover."],
    unknown=["how deep it goes"],
)
P.part(
    "red_strip",
    "Red strip in the seam between deck and mixer",
    "strip",
    dict(
        w=photo(1.3, "FLAT+MIX", "red between two dark edges", 0.2),
        d=d(192.4, "y 2.4 to 194.8", 0.4),
        h=est(1.2, "only its top is seen", 0.8),
    ),
    dims=dict(
        opening_w=d(1.9, "opening in the cover: between the middles of both line pairs", 0.4),
        opening_d=d(192.6, "y 2.3 to 194.9", 0.4),
        sunk=photo(0.4, "MIX", "a little below the black top", 0.3),
    ),
    look=dict(type="trim"),
    material="plastic",
    colour=RED,
    finish="satin deep red",
    refs=[
        ("MIX", "strip close up"),
        ("CORNER_R", "strip and its front end"),
        ("FLAT", "both strips"),
        ("TOP", "lines"),
        ("U_BOX", "real unit"),
    ],
    build=["Straight strip in the seam."],
    unknown=["how deep it goes"],
)
P.part(
    "red_slot",
    "Red liner of a fader slot",
    "fader_slot",
    dict(
        w=photo(3.6, "FLAT+MIX", "red frame inside the slot, 3.8 with its dark edge", 0.25),
        d=d(52.9, "y 110.8 to 163.7", 0.4),
        h=est(3.0, "red walls go down into the dark", 1.5),
    ),
    dims=dict(
        slit_w=fl(2.1, "dark slit inside the red frame", 0.3),
        corner_r=photo(0.8, "MIX", "corners", 0.3),
        sunk=photo(0.3, "MIX", "a little below the black top", 0.3),
    ),
    look=dict(type="trim"),
    material="plastic",
    colour=RED,
    finish="satin deep red",
    refs=[
        ("MIX", "liner close up", [450, 1020, 1000, 1280]),
        ("CORNER_R", "liner of channel 2 and crossfader"),
        ("FLAT", "all three"),
        ("TOP", "lines"),
        ("U_BOX", "real unit"),
    ],
    build=["Long frame with a slit."],
    unknown=["how deep it goes"],
)
P.part(
    "corner_pad",
    "Pad under a corner block",
    "foot",
    dict(dia=est(12.0, "not seen on any picture; a plain pad that fills the gap", 5.0), h=FOOT),
    look=dict(type="foot"),
    material="rubber (est)",
    colour="#1a1a1b",
    finish="matt",
    refs=[("K_LEFT", "thin shadow gap under the corner blocks"), ("CORNER_L", "shadow under the front left block")],
    build=["Low round pad."],
    unknown=["shape, size and place: no photo of the underside was found"],
)

BR, BIN = 10.9, 3.35
ball = [
    [round(math.sqrt(max(0, BR**2 - (h + BIN) ** 2)), 2), h] for h in (-3.35, -2.0, 0.0, 1.5, 3.0, 4.2, 5.2, 6.0, 6.7, 7.2, 7.45)
] + [[0.0, 7.55]]
FACETS = [[4.30, 6.46, 5.4], [7.07, 4.5, 20.4], [8.96, 2.0, 5.4], [10.06, -0.8, 20.4]]
P.part(
    "light_ball",
    "Party light: clear dome with facets inside",
    "lens",
    dict(
        dia=d(21.8, "arc of the dome seen from above, radius 10.9; 21.4 on the straight photo of the rear", 0.3),
        protrude=d(7.55, "stands out of the rear wall", 0.2),
    ),
    dims=dict(
        hole_dia=be(21.9, "round opening in the rear wall"),
        centre_behind_wall=d(3.35, "radius less what stands out", 0.3),
        pitch=d(32.05, "137.45, 169.55, 201.55", 0.15),
        facets_per_ring=photo(
            12, "II_BALL", "corners per ring on the sister unit; the same pattern of triangles is seen here", 0
        ),
        facet_corners=dict(
            rings=FACETS,
            c="photo",
            src="II_BALL+REAR",
            tol=0.5,
            what="rings of 12 corners, one every 30 degrees: [radius from the axis, height above the wall, angle of the first corner], from the sister unit's ball, moved 0.26 mm out",
        ),
        shell_t=est(0.4, "the corners lie a little under the smooth dome", 0.3),
    ),
    profile=dict(
        kind="revolve", rz=ball, base="rear wall of the case; negative heights lie inside it", c="drw", src="TOP+REAR", tol=0.3
    ),
    look=dict(type="lamp", style="lens faceted clear"),
    material="clear acrylic or polycarbonate (est)",
    colour="#e8eef2",
    finish="clear and glossy: smooth outside, sharp flat facets under it",
    detail=[
        "Smooth round outline; the facets are seen through it: a 12-sided table at the tip, then rings of 24 triangles.",
        "Switched on, each ball glows in one colour and throws spots on desk and wall behind the unit.",
    ],
    light=dict(
        colour="any colour (RGB), changes with the music; on the photo from behind, left to right: red, green, blue",
        where="whole ball, brightest at its lamp",
        rgb=["#ff2a5a", "#1fe06a", "#22c8f0"],
    ),
    refs=[
        ("REAR", "three lit balls straight on", [700, 590, 1110, 700]),
        ("MT_REAR", "real unit: three lit balls", [600, 560, 1280, 900]),
        ("TOP", "arcs from above"),
        ("FLAT", "balls from above"),
        ("II_BALL", "sister unit: facets close up"),
        ("K_REAR", "rear view"),
    ],
    build=[
        "Outer skin: sphere of radius 10.9, its centre 3.35 mm inside the wall, smooth.",
        "Inner skin: flat facets through the four rings of corners.",
        "Clear glass shader between both skins.",
        "Put ball_led behind it.",
    ],
    unknown=["thickness of the shell"],
)
P.part(
    "ball_led",
    "Lamp behind the light ball",
    "led",
    dict(
        w=est(5.0, "RGB lamp of the 5050 kind; hidden behind the ball", 1.5),
        d=est(5.0, "as its width", 1.5),
        h=est(1.6, "5050 package", 0.4),
    ),
    look=dict(type="led"),
    material="white SMD package",
    colour="#f2f2ee",
    finish="matt white, clear window",
    light=dict(colour="RGB", count=3),
    standard="led_smd_5050",
    refs=[
        ("MT_REAR", "one bright star in each ball"),
        ("REAR", "bright point in each ball"),
        ("II_BALL", "sister unit: bright points close up"),
    ],
    build=["Small emissive square on the axis of the ball, behind the wall."],
    unknown=["type of the lamp"],
)

# ---- 4. DECKS AND MIXER --------------------------------------------------------------------------------------------------
TACT = est(0.4, "tact switch under the key", 0.3)
KH = 2.3
UNLIT = "Switched off the edge is milky dark grey (about #6d6f72) and letters are grey: seen on two used units."


def key(id, name, opening, body, field, refs, light, legend, kind="button", style="framed", lit=True, **kw):
    ow, od = opening
    P.part(
        id,
        name,
        kind,
        dict(
            w=fl(body[0], "lit edge of the key", 0.25),
            d=fl(body[1], "lit edge of the key", 0.25),
            h=photo(KH, "LEFT+ANGLE", "white and red key sides at the left end, 2.3 over the top face", 0.3),
            corner_r=photo(1.3, "CORNER_R+TOP", "corner of the key", 0.4),
        ),
        dims=dict(
            opening_w=d(ow, "outer edge of the thick line", 0.25),
            opening_d=d(od, "outer edge of the thick line", 0.25),
            opening_corner_r=d(1.8, "corner of the opening", 0.3),
            top_w=r2(body[0] - 1.0),
            top_d=r2(body[1] - 1.0),
            field_w=photo(field[0], "TOP+FLAT", "black field: inner line of the drawing and dark field on the photo", 0.25),
            field_d=photo(field[1], "TOP+FLAT", "black field", 0.25),
        ),
        look=dict(type=kw.pop("type", "button"), style=style, light=light, hole=dict(w=ow, d=od), **kw.pop("look", {})),
        material="milky plastic, printed black on top; hard, not rubber" if lit else "plastic",
        colour=f"{light} edge when lit; #101012 top" if lit else "#141416",
        finish="satin edge, matt black top" if lit else "satin black",
        detail=[legend] + ([UNLIT] if lit else []),
        light=dict(colour=light, where="edge, sides and lettering; the black field stays dark") if lit else None,
        motion=dict(kind="press", axis="z", travel_mm=TACT),
        refs=refs,
        build=["Rounded box with a 0.5 mm rounded top edge."]
        + (["Black field on the flat top with the letters left out, so that they glow."] if lit else []),
        **kw,
    )


KR = [
    ("TOP", "plan"),
    ("CORNER_R", "right deck close up, lit"),
    ("CORNER_L", "left deck close up, lit"),
    ("FLAT", "straight from above, lit"),
    ("U_BOX", "real unit: keys off, dark grey"),
    ("LEFT", "height from the left end"),
    ("CF_DARK", "real unit lit in the dark"),
]
SQ = dict(opening=(17.0, 17.0), body=(16.4, 16.4), field=(14.2, 14.2), refs=KR)
FLK = dict(opening=(17.0, 7.1), body=(16.3, 6.4), refs=KR)
key(
    "pad",
    "Performance pad",
    light=REDL,
    legend="Black field without any print.",
    kind="pad",
    type="performance_pad",
    style="framed pad_rgb",
    look=dict(photo_color=REDL),
    **SQ,
)
key("key_cue", "CUE key", light=REDL, legend="Word CUE in the middle, 2.9 mm high, glows red.", **SQ)
key("key_play", "PLAY/PAUSE key", light=MILK, legend="Mark: triangle and two bars, 2.9 mm high, glows white.", **SQ)
key("key_sync", "SYNC key", light=MILK, field=(14.1, 4.1), legend="Word SYNC, 2.4 mm high.", **FLK)
key(
    "key_mode",
    "MODE key",
    light="#141416",
    field=(14.1, 4.1),
    legend="All black with a white word MODE, 2.4 mm high; it is not lit. Held down it is SHIFT.",
    lit=False,
    style="text_key unlit",
    **FLK,
)
key("key_stem", "ACAPELLA or INSTRUMENTAL key", (23.4, 7.1), (22.7, 6.4), (20.6, 4.1), KR, MILK, "Word 1.8 mm high.")
key(
    "key_fade",
    "FADE FX key",
    (18.8, 8.9),
    (18.2, 8.2),
    (16.0, 6.6),
    [
        ("TOP", "plan"),
        ("FLAT", "straight from above, lit"),
        ("MIX", "corner of the key, lit", [180, 1180, 430, 1280]),
        ("ANGLE", "lit, from the front"),
        ("U_BOX", "real unit, off"),
        ("CF_DARK", "real unit lit in the dark"),
    ],
    REDL,
    "Words FADE FX, 2.1 mm high, glow red.",
)

RH = 2.3
P.part(
    "key_phones",
    "Headphone cue key",
    "button",
    dict(dia=fl(10.0, "white ring from above", 0.2), h=photo(RH, "MIX+ANGLE", "white side of the key", 0.4)),
    dims=dict(
        opening_dia=d(11.3, "outer edge of the thick ring", 0.25),
        field_dia=photo(8.3, "FLAT+MIX", "black disc", 0.3),
        top_dia=photo(9.0, "MIX", "flat top", 0.4),
    ),
    look=dict(type="button", style="round_icon framed", hole_dia=11.3, light=MILK),
    material="milky plastic, printed black on top",
    colour=f"{MILK} edge when lit; #101012 top",
    finish="satin edge, matt black disc",
    light=dict(colour=MILK, where="edge and mark; the black disc stays dark"),
    motion=dict(kind="press", axis="z", travel_mm=TACT),
    detail=["Black disc with a headphone mark; the lit rim round it is 0.8 mm wide.", UNLIT],
    refs=[
        ("MIX", "both keys close up", [640, 860, 840, 1000]),
        ("TOP", "plan"),
        ("FLAT", "one lit, one off"),
        ("U_BOX", "real unit, off"),
        ("CF_DARK", "real unit, lit"),
    ],
    build=["Low cylinder with a rounded top edge."],
)
P.part(
    "key_load",
    "LOAD key",
    "button",
    dict(
        dia=photo(7.9, "REAR+FLAT", "7.8 seen from behind", 0.4),
        h=photo(1.6, "REAR+MIX", "1.4 seen from behind above the edge of the panel", 0.4),
    ),
    dims=dict(opening_dia=d(9.0, "outer edge of the thick ring", 0.25), top_dia=d(7.0, "inner line", 0.3)),
    look=dict(type="button", style="round_text", hole_dia=9.0),
    material="plastic",
    colour="#141416",
    finish="satin black, white number; not lit",
    motion=dict(kind="press", axis="z", travel_mm=TACT),
    refs=[
        ("MIX", "right key close up", [1020, 440, 1130, 560]),
        ("TOP", "plan"),
        ("FLAT", "from above"),
        ("REAR", "from behind", [820, 560, 1000, 585]),
        ("U_BOX", "real unit"),
    ],
    build=["Low cylinder with a soft top edge."],
)

KT = 17.6
KG = 1.0
KZ = [
    [5.7, KG],
    [5.62, 1.6],
    [5.35, 5.0],
    [5.05, 9.0],
    [4.8, 12.5],
    [4.55, r2(KT - 0.6)],
    [4.35, r2(KT - 0.12)],
    [4.1, KT],
    [0.0, r2(KT - 0.25)],
]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=d(11.4, "outer ring of all eleven knobs", 0.2),
        h=photo(
            KT,
            "ANGLE+ANGLE_L+ANGLE_R+REAR",
            "top of the knob over the top face, from the solved cameras; 17.3 read on the rear photo",
            0.5,
        ),
        top_dia=photo(9.0, "LEFT+REAR", "8.4 on the rear, 9.0 at the left end", 0.4),
    ),
    dims=dict(
        gap_below=be(KG, "dark gap between knob and top face", 0.3),
        opening_dia=est(8.0, "hidden under the knob", 1.5),
        flute_count=d(19, "flats round the knob, counted by the steps of the drawing", 0),
        pointer_w=fl(0.9, "white line on the top", 0.2),
        pointer_len=fl(4.6, "from near the middle over the rim", 0.5),
        disc_dia=d(7.2, "black disc in the drawing", 0.3),
    ),
    profile=dict(kind="revolve", rz=KZ, base="top face", c="photo", src="LEFT+REAR+MIX", tol=0.3),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#2a2b2d", body_color="#111113", ribs=19),
    material="plastic",
    colour="#131315",
    finish="satin black sides; top finely turned, so it shows a bright bow tie of light; white pointer",
    detail=[
        "Slightly hollow cone with 19 flats: wider at the bottom.",
        "The top is a shallow dish with fine turned rings.",
        "White pointer from near the middle of the top to the rim and down the whole side.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=d(300, "MIN and MAX leads at about -150 and +150", 6),
        start="the drawing shows all at MIN, the photos at 12 o'clock",
    ),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        ("MIX", "eleven knobs close up"),
        ("REAR", "outline and pointer from behind", [740, 490, 1060, 580]),
        ("LEFT", "outline from the left end", [990, 425, 1070, 540]),
        ("TOP", "plan with 19 flats"),
        ("FLAT", "from above"),
        ("U_BOX", "real unit from above"),
        ("MT_REAR", "real unit from behind"),
    ],
    build=["Revolve the outline.", "Cut 19 flats.", "Add the white pointer 0.9 mm wide over top and side."],
    unknown=["shaft bore"],
)
BT = 17.8
BZ = [
    [8.1, KG],
    [8.0, 1.8],
    [7.55, 5.0],
    [7.1, 9.0],
    [6.8, 12.5],
    [6.6, r2(BT - 0.6)],
    [6.35, r2(BT - 0.12)],
    [6.1, BT],
    [0.0, r2(BT - 0.4)],
]
P.part(
    "browse_knob",
    "BROWSE knob",
    "encoder",
    dict(
        dia=d(16.2, "outer ring of the knob", 0.2),
        h=photo(BT, "ANGLE+ANGLE_L+MIX", "top over the top face, from the solved cameras", 0.6),
        top_dia=photo(13.0, "MIX+TOP", "flat top; the drawing has 12.8 for the inner ring", 0.4),
        ring_dia=d(20.8, "outer edge of the red ring", 0.3),
    ),
    dims=dict(
        ring_inner_dia=d(17.8, "inner edge of the red ring", 0.3),
        flute_count=d(19, "flats round the knob, counted by the steps of the drawing", 0),
        gap_below=est(KG, "as the small knobs", 0.4),
    ),
    profile=dict(kind="revolve", rz=BZ, base="top face", c="photo", src="MIX+TOP+LEFT", tol=0.4),
    look=dict(type="encoder", style="large fluted", cap_color="#2a2b2d", body_color="#111113", ribs=19),
    material="plastic",
    colour="#131315",
    finish="satin black sides; top finely turned with a bright bow tie of light; no pointer",
    detail=["The same shape as the small knobs, 1.42 times as wide.", "It stands in a red ring 1.5 mm wide."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        ("MIX", "knob and red ring close up", [740, 360, 1000, 680]),
        ("TOP", "plan with 19 flats"),
        ("FLAT", "from above"),
        ("U_BOX", "real unit"),
        ("ANGLE", "from the front"),
    ],
    build=["Revolve the outline.", "Cut 19 flats.", "Turned top as a brushed normal map."],
    unknown=["clicks per turn"],
)
P.part(
    "browse_ring",
    "Red ring round BROWSE",
    "ring",
    dict(dia=d(20.8, "outer line", 0.3), h=est(1.2, "only its top is seen", 0.8)),
    dims=dict(opening_dia=d(20.9, "round opening in the top cover: outer line", 0.3), inner_dia=d(17.8, "next line", 0.3)),
    look=dict(type="trim"),
    material="plastic",
    colour=RED,
    finish="satin deep red",
    refs=[("MIX", "ring close up"), ("TOP", "lines"), ("FLAT", "from above"), ("U_BOX", "real unit")],
    build=["Flat ring level with the top face."],
    unknown=["how deep it goes"],
)

JH = 11.0
k_ = JH / 11.0
RIM = [
    [54.4, 0.0],
    [54.2, r2(0.6 * k_)],
    [53.1, r2(2.7 * k_)],
    [52.1, r2(5.4 * k_)],
    [51.2, r2(8.1 * k_)],
    [50.0, r2(10.0 * k_)],
    [49.2, r2(10.7 * k_)],
    [48.4, JH],
    [46.85, JH],
    [46.85, r2(JH - 0.8)],
    [0.0, r2(JH - 0.8)],
]
P.part(
    "jog_rim",
    "Jog wheel, black rim with 63 flutes",
    "jog",
    dict(
        dia=photo(108.6, "TOP+LEFT", "drawn tips of the flutes 107.4; at the top face about 108.6", 0.6),
        top_dia=d(96.6, "where the flutes end on top", 0.3),
        h=photo(
            JH,
            "ANGLE+ANGLE_L+ANGLE_R+LEFT",
            "top of the wheel over the top face, from the solved cameras; 11.0 read at the left end",
            0.5,
        ),
        recess_dia=d(110.4, "inner edge of the red ring", 0.4),
    ),
    dims=dict(
        well_depth=est(2.0, "dark gap between wheel and red ring", 1.5),
        flute_count=d(63, "counted by the steps of the drawing", 0),
        flute_pitch_deg=d(5.714, "360 / 63", 0.02),
        first_rib_deg=d(4.3, "first ridge clockwise from the rear", 0.4),
        flute_depth=d(0.45, "hollow between two ridges", 0.2),
        disc_seat_dia=d(93.7, "edge of the disc", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=RIM,
        base="top face",
        c="photo",
        src="LEFT+RIGHT+TOP",
        tol=0.4,
        note="outline over the ridges, read at the left end; last points are the recess for the disc",
    ),
    look=dict(
        type="jog_wheel",
        style="jog_scalloped",
        scallops=63,
        scallop_len_mm=9.0,
        scallop_w_mm=5.0,
        scallop_r_mm=51.5,
        scallop_first_deg=1.45,
        rim_color="#1a1a1b",
        top_color="#0b0b0c",
        top_finish="gloss",
        top_ring=dict(inner_dia=90.4, outer_dia=93.7, color="#d5d7da"),
    ),
    material="plastic",
    colour="#151516",
    finish="satin black",
    detail=[
        "The side leans in and bulges a little; 63 shallow hollows run up it with soft ridges between them.",
        "The hollows run out on the round shoulder; the flat edge round the disc is plain.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.3, "touch top", 0.3)),
    refs=[
        ("LEFT", "outline and flutes", [260, 450, 1040, 550]),
        ("CORNER_R", "flutes close up"),
        ("CORNER_L", "flutes close up"),
        ("MIX", "right wheel close up", [1440, 270, 1920, 1280]),
        ("TOP", "plan with 63 flutes"),
        ("U_BOX", "real unit"),
        ("MT_REAR", "real unit from behind"),
    ],
    build=["Revolve the outline.", "Cut 63 shallow round hollows along the side.", "Recess for ring and disc."],
    unknown=["depth of the well"],
)
P.part(
    "jog_ring",
    "Jog wheel, silver ring",
    "jog",
    dict(
        dia=photo(93.6, "FLAT+TOP", "47.1 as radius on the photo, less what its height adds; drawn 93.6", 0.3),
        h=est(0.8, "thin ring let into the rim", 0.4),
    ),
    dims=dict(inner_dia=fl(90.4, "inner edge of the bright ring", 0.4)),
    look=dict(type="jog_ring"),
    material="metal or metallised plastic (est)",
    colour="#d5d7da",
    finish="bright satin silver, sloped a little",
    refs=[("MIX", "ring close up"), ("FLAT", "from above"), ("CORNER_R", "ring close up"), ("U_BOX", "real unit: silver ring")],
    build=["Flat ring 1.6 mm wide level with the rim."],
    unknown=["material"],
)
P.part(
    "jog_disc",
    "Jog wheel, black disc",
    "jog",
    dict(dia=fl(90.4, "inner edge of the bright ring", 0.4), h=est(0.7, "thin disc", 0.4)),
    dims=dict(
        dot_ring_outer_r=d(16.36, "middle of the large dots", 0.1),
        dot_outer=d(2.35, "large dot", 0.15),
        dot_ring_inner_r=d(13.91, "middle of the small dots", 0.1),
        dot_inner=d(1.5, "small dot", 0.15),
        dots=d(39, "in each ring; the small ones stand half a step further", 0),
    ),
    look=dict(type="jog_plate", centre_print=dict(logo_dia=35.0, line_mm=0.3)),
    material="plastic",
    colour="#0b0b0c",
    finish="smooth black, soft shine on the used unit",
    detail=["Two rings of 39 silver dots in the middle: large ones outside, small ones inside. They shine like foil."],
    refs=[
        ("FLAT", "dots from above", [310, 350, 500, 550]),
        ("TOP", "dots"),
        ("MIX", "disc close up"),
        ("U_BOX", "real unit: disc and dots"),
        ("MT_REAR", "real unit"),
    ],
    build=["Flat disc.", "Print the dots with a metallic silver."],
)

P.part(
    "led_window",
    "Pad mode lamp window",
    "led",
    dict(w=fl(5.3, "lit window", 0.2), d=fl(2.5, "lit window", 0.2), h=est(1.6, "light pipe: only its top can be seen", 0.8)),
    dims=dict(
        opening_w=d(6.0, "between inner and outer edge of the thick line", 0.4),
        opening_d=d(3.1, "the same", 0.3),
        sunk=photo(0.2, "CORNER_R", "about level", 0.3),
    ),
    look=dict(type="led", style="lens"),
    material="milky plastic",
    colour="#8a2a28 dim, #ff4238 lit",
    finish="milky, round ends",
    light=dict(colour=REDL, where="whole window"),
    refs=[
        ("CORNER_R", "red windows close up"),
        ("FLAT", "one bright, three dim"),
        ("TOP", "plan"),
        ("CORNER_L", "red windows"),
        ("U_BOX", "real unit, off"),
    ],
    build=["Small bar with round ends, level with the top face."],
)
P.part(
    "led_white",
    "White lamp window: BEAT ALIGN and Bluetooth",
    "led",
    dict(w=fl(5.3, "lit window", 0.2), d=fl(2.5, "lit window", 0.2), h=est(1.6, "light pipe: only its top can be seen", 0.8)),
    dims=dict(
        opening_w=d(6.0, "between inner and outer edge of the thick line", 0.4),
        opening_d=d(3.1, "the same", 0.3),
        sunk=photo(0.2, "CORNER_R", "about level", 0.3),
    ),
    look=dict(type="led", style="lens"),
    material="milky plastic",
    colour="#d9dce2 off, #f2f4f8 lit",
    finish="milky, round ends",
    light=dict(colour=MILK, where="whole window"),
    refs=[
        ("CORNER_R", "white windows close up"),
        ("FLAT", "all of them"),
        ("TOP", "plan"),
        ("U_BOX", "real unit, off"),
        ("MIX", "Bluetooth lamp"),
    ],
    build=["Small bar with round ends, level with the top face."],
)
P.part(
    "led_dot",
    "Lamp window, round",
    "led",
    dict(dia=fl(3.2, "lit window", 0.2), h=est(1.6, "light pipe", 0.8)),
    dims=dict(opening_dia=d(4.0, "between inner and outer edge of the thick ring", 0.4)),
    look=dict(type="led", style="lens", hole_dia=4.0),
    material="milky plastic",
    colour=REDL,
    finish="milky",
    light=dict(colour=REDL, where="whole window"),
    refs=[("CORNER_R", "close up"), ("FLAT", "from above"), ("TOP", "plan")],
    build=["Small round window, level with the top face."],
)

PT = 13.2
PG = 0.8
PN = [
    [-9.05, 0.0],
    [-8.9, 1.5],
    [-8.3, 2.6],
    [-6.9, 4.1],
    [-5.3, 5.0],
    [-4.1, 6.1],
    [-3.5, 7.2],
    [-3.05, 8.9],
    [-2.8, 10.5],
    [-2.65, 11.7],
    [-2.2, 12.15],
]
PN = [[y, r2(PG + z * (PT - PG) / 12.15)] for y, z in PN]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(17.0, "x 106.2 to 123.2", 0.3),
            d=photo(18.1, "RIGHT+TOP", "at the right end; drawn 18.1", 0.3),
            h=photo(
                PT,
                "ANGLE+ANGLE_L+RIGHT",
                "top of the ridge over the top face, from the solved cameras; 13.0 at the right end",
                0.5,
            ),
            color="#19191b",
            finish="satin",
            shape="fin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=ri(PG, "dark gap under the cap", 0.3),
        ridge_d=ri(5.3, "just under the top", 0.4),
        ridge_w=fr(15.8, "top edge from the front", 0.4),
        line_w=fl(12.2, "white line along the ridge", 0.4),
        line_d=fl(1.0, "white line", 0.2),
        lip_h=ri(2.6, "upper edge of both low lips", 0.5),
    ),
    profile=dict(
        kind="side outline, pulled along x",
        narrow=PN + [[-a, h] for a, h in reversed(PN)],
        wide=[
            [-8.5, PG],
            [-8.2, 3.2],
            [-7.95, 6.5],
            [-7.85, r2(PT - 1.0)],
            [-7.4, r2(PT - 0.15)],
            [-6.9, PT],
            [6.9, PT],
            [7.4, r2(PT - 0.15)],
            [7.85, r2(PT - 1.0)],
            [7.95, 6.5],
            [8.2, 3.2],
            [8.5, PG],
        ],
        base="top face; narrow = y from the middle and height, wide = x from the middle and height",
        c="photo",
        src="RIGHT+LEFT+FRONT",
        tol=0.4,
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#19191b",
    finish="satin black, white line on the ridge",
    detail=[
        "A rounded ridge in the middle, two hollow wings that sweep down to thick round lips.",
        "White line 1.0 mm wide along the ridge, 12 mm long.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=d(45.6, "first to last line of the scale", 0.3)),
    refs=[
        ("CORNER_R", "right cap close up", [1330, 560, 1580, 800]),
        ("RIGHT", "outline from the right end", [355, 430, 525, 555]),
        ("FRONT", "outline from the front", [620, 505, 720, 575]),
        ("TOP", "plan"),
        ("FLAT", "from above"),
        ("U_BOX", "real unit from above"),
    ],
    build=[
        "Pull the side outline along x, taper the ends to the wide outline.",
        "Round all edges about 0.6 mm.",
        "White line on the ridge.",
    ],
    unknown=["underside"],
)
FT = 15.8
FG = 0.9
FS = (FT - FG) / 15.3
FN = [[-5.5, 0.0], [-5.05, 1.4], [-4.55, 3.4], [-4.0, 6.5], [-3.6, 9.9], [-3.4, 12.9], [-3.25, 14.6], [-2.9, 15.15], [-2.4, 15.3]]
FN = [[x, r2(FG + z * FS)] for x, z in FN]
FN = FN + [[-x, z] for x, z in reversed(FN)]
FI = [
    [0, FG],
    [0.45, r2(FG + 1.8 * FS)],
    [0.8, r2(FG + 4.5 * FS)],
    [1.05, r2(FG + 8.0 * FS)],
    [1.25, r2(FG + 12.0 * FS)],
    [1.35, r2(FG + 14.6 * FS)],
    [1.6, r2(FG + 15.1 * FS)],
    [2.0, FT],
]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(23.0, "long side", 0.3),
            d=d(11.0, "short side; 11.0 on the straight photo of the front", 0.3),
            h=photo(
                FT, "ANGLE+ANGLE_L+ANGLE_R+FRONT", "top over the top face, from the solved cameras; 16.2 from the front", 0.5
            ),
            color="#19191b",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=fr(FG, "dark gap under the caps", 0.3),
        top_w=d(20.1, "inner oval", 0.4),
        top_d=photo(6.7, "TOP+LEFT", "inner oval; 6.6 at the left end", 0.3),
        end_line_len=fl(5.0, "white line on the top at each end", 0.4),
        end_line_w=fl(1.0, "white line on the top; 0.9 down the end", 0.2),
    ),
    profile=dict(
        kind="two outlines",
        narrow=FN,
        wide=[[r2(s * (11.5 - i)), z] for s, L in ((-1, FI), (1, FI[::-1])) for i, z in L],
        base="top face; narrow = across the short side, wide = along the long side; the plan is an oval with half-circle ends",
        c="photo",
        src="LEFT+FRONT+TOP",
        tol=0.35,
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#19191b",
    finish="satin black, white marks at both ends",
    detail=[
        "Long oval with half-circle ends that flares out in a soft hollow curve toward the bottom.",
        "Flat top. At each end a white line runs 5 mm in from the end and down the whole end.",
        "All three caps are the same piece; the one on the crossfader is turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=d(45.6, "first to last line of the channel scale", 0.3)),
    refs=[
        ("MIX", "cap of channel 2 close up", [580, 1000, 900, 1280]),
        ("LEFT", "outline of the short side", [1090, 430, 1170, 540]),
        ("FRONT", "outline of the long side", [730, 500, 840, 575]),
        ("TOP", "plan of all three"),
        ("FLAT", "from above"),
        ("CORNER_R", "cap from the right"),
        ("U_BOX", "real unit"),
        ("ANGLE", "crossfader from the front"),
    ],
    build=["Loft the oval from bottom to top along both outlines.", "Soft top edge 0.6 mm.", "White inlay at both ends."],
    unknown=["underside and stem"],
)

# ---- END PARTS -----------------------------------------------------------------------------------------------------------
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=le(9.1, "steel shell, outside", 0.15),
        hgt=le(3.4, "steel shell, outside", 0.15),
        recess=est(0.3, "nearly level with the sunk field", 0.4),
    ),
    dims=dict(
        wall_opening_w=le(9.7, "dark edge round the shell", 0.2),
        wall_opening_h=le(4.0, "dark edge round the shell", 0.2),
        shell_t=le(0.35, "bright rim", 0.1),
        tongue_w=le(6.3, "tongue", 0.2),
        tongue_h=le(0.7, "tongue", 0.15),
    ),
    look=dict(type="socket", style="usb_c"),
    material="steel shell, black tongue",
    colour="#b9b3a4",
    finish="plated, bright rim",
    standard="usb-c-receptacle",
    refs=[("LEFT", "socket straight on", [800, 610, 890, 660]), ("K_LEFT", "left end")],
    build=["Oval shell with round ends, tongue in the middle."],
)
P.part(
    "jack_3_5",
    "3.5 mm jack",
    "socket",
    dict(dia=ri(5.3, "dark grey ring", 0.2), recess=est(0.2, "nearly level with the sunk field", 0.3)),
    dims=dict(wall_opening_dia=ri(5.7, "round notch in the white field", 0.2), hole_dia=ri(3.7, "hole", 0.15)),
    look=dict(type="socket", style="jack_3_5"),
    material="black plastic",
    colour="#1e1e20",
    finish="satin black ring, dark hole",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[("RIGHT", "both jacks straight on", [810, 600, 990, 665]), ("K_RIGHT", "right end")],
    build=["Round nose with a hole."],
)
P.part(
    "key_light",
    "Party light mode button",
    "button",
    dict(dia=le(3.1, "button", 0.15), protrude=est(1.0, "throws a soft shadow", 0.5)),
    dims=dict(wall_opening_dia=le(3.8, "dark ring round the button", 0.2)),
    look=dict(type="button", style="rubber unlit"),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin black",
    motion=dict(kind="press", axis="x", travel_mm=TACT),
    refs=[("LEFT", "button straight on", [950, 595, 990, 640]), ("K_LEFT", "left end")],
    build=["Small cylinder with a rounded edge."],
)

# ---- 5. REAL SHAPES -------------------------------------------------------------------------------------------------------
# Every piece as solids in its own axes: x right, y toward the player, z up from its base. On a wall: x right and y down as seen by
# someone who looks at that wall, z out of it. A cut takes away from everything that stands before it. Words: SHAPES.md of the kit.


def shape(id, *solids, **kw):
    """solids may be single entries or lists of them"""
    q = P.parts[id]
    q["profile"] = {
        "kind": "solids",
        **(q["profile"] or {}),
        "solids": [e for t in solids for e in (t if isinstance(t, list) else [t])],
        **kw,
    }


WALL = 2.2
mir = lambda L, c: [[r2(x - c), r2(z + F0)] for x, z in L] + [[r2(c - x), r2(z + F0)] for x, z in reversed(L)]
AX = [[r2(ARCHX[0][0] - CX), -1]] + mir(ARCHX, CX) + [[r2(CX - ARCHX[0][0]), -1]]
AY = [[r2(ARCHY[0][0] - CY), -1]] + mir(ARCHY, CY) + [[r2(CY - ARCHY[0][0]), -1]]
DP = mir(DIP, CX)
PLU = lambda y0, y1, z0, z1, i: [
    [r2(y0 - CY), z1],
    [r2(y0 - CY + i), z0 + 2.5],
    [r2(y0 - CY + i + 0.8), z0 + 0.7],
    [r2(y0 - CY + i + 2.6), z0],
    [r2(y1 - CY - i - 2.6), z0],
    [r2(y1 - CY - i - 0.8), z0 + 0.7],
    [r2(y1 - CY - i), z0 + 2.5],
    [r2(y1 - CY), z1],
]
PK = ((-1, PLU(84.3, 114.3, 12.0 + F0, 22.4 + F0, 1.4)), (1, PLU(86.5, 111.1, 12.0 + F0, 22.6 + F0, 1.2)))
ZU, ZL, ZJ = 15.8 + F0, 18.4 + F0, 16.95 + F0
YU, YL, YM, YP = 92.0, 107.95, 92.8, 105.1


def walls(z0):
    """openings in rear wall and ends, cut through both halves; z0 = level of the piece's own base"""
    at = lambda x, y, z: [r2(x), r2(y), r2(z - z0)]
    return (
        [dict(cyl=[21.9, 12], at=at(x - CX, 4 - CY, 13.1 + F0), axis=[0, -1, 0], cut=True) for _, x in BALLS]
        + [
            dict(box=[9.7, 4.0, 14], r=1.9, at=at(8 - CX, YU - CY, ZU), axis=[-1, 0, 0], cut=True),
            dict(cyl=[3.8, 14], at=at(8 - CX, YL - CY, ZL), axis=[-1, 0, 0], cut=True),
        ]
        + [dict(cyl=[5.7, 14], at=at(CX - 8, y - CY, ZJ), axis=[1, 0, 0], cut=True) for y in (YM, YP)]
    )


shape(
    "lower_case",
    dict(inset=[[0.7, F0], [0.4, r2(F0 + 0.3)], [0.3, SEAM]], w=339.0, d=197.7, r=8.0),
    dict(inset=[[0, r2(6.4 + F0 + WALL)], [0, 40]], w=r2(338.4 - 2 * WALL), d=r2(197.1 - 2 * WALL), r=5.5, cut=True),
    dict(pts=AX, d=220, cut=True),
    dict(pts=AY, d=360, turn=90, cut=True),
    dict(pts=DP + [[DP[-1][0], 40], [DP[0][0], 40]], d=8, at=[0, -CY, 0], cut=True),
    [dict(pts=q, d=2.6, at=[s * CX, 0, 0], turn=90, cut=True) for s, q in PK],
    [
        dict(
            pts=q,
            d=1.6,
            at=[r2(s * (CX - 2.1)), 0, 0],
            turn=90,
            within=dict(pts=[[-CY, 0], [CY, 0], [CY, 17.2 + F0], [-CY, 17.2 + F0]], d=360, turn=90),
        )
        for s, q in PK
    ],
    walls(0),
    solids_note="rounded box with the estimated wall; arches cut through both ways (the shape of the blocks inward is an estimate); white part of the sunk fields put back 1.3 mm deeper",
)
shape(
    "cover_skirt",
    dict(box=[339.0, 197.7, r2(Z - 2.0 - SEAM)], r=8.0, at=[0, 0, SEAM]),
    dict(box=[r2(339 - 2 * WALL), r2(197.7 - 2 * WALL), 30], r=5.8, at=[0, 0, r2(SEAM - 2)], cut=True),
    dict(pts=DP + [[DP[-1][0], r2(SEAM + 0.4)], [DP[0][0], r2(SEAM + 0.4)]], d=2.2, at=[0, r2(1.13 - CY), 0]),
    [dict(pts=q, d=2.6, at=[s * CX, 0, 0], turn=90, cut=True) for s, q in PK],
    [dict(pts=[[u, max(z, 17.2 + F0)] for u, z in q], d=1.6, at=[r2(s * (CX - 2.1)), 0, 0], turn=90) for s, q in PK],
    walls(0),
    base="desk",
)
shape(
    "top_cover",
    dict(inset=[[0, 0], [0, 0.8], [0.35, 1.65], [1.2, 2.0]], w=339.0, d=197.7, r=8.0),
    [dict(cyl=[116.1, 6], at=[r2(x - CX), r2(JY - CY), -1], cut=True) for x in JX],
    [dict(box=[1.9, 192.6, 6], r=0.5, at=[r2(x - CX), r2(98.6 - CY), -1], cut=True) for x in (126.45, 212.65)],
    dict(cyl=[20.9, 6], at=[0, r2(60.1 - CY), -1], cut=True),
    base="underside of the plate",
    solids_note="openings for jogs, seams and BROWSE ring are cut here; those for keys and faders come from their places",
)
ringy = lambda ro, ri_, h: dict(rz=[[ri_, 0], [ro, 0], [ro, h], [ri_, h], [ri_, 0]])
shape(
    "red_ring",
    ringy(57.95, 55.2, 1.2),
    dict(rz=[[0, 0], [55.3, 0], [55.3, 0.2], [0, 0.2]], colour="#0c0c0d"),
    base="its underside",
    solids_note="ring and a dark floor under the wheel",
)
shape(
    "browse_ring",
    ringy(10.4, 8.9, 1.2),
    dict(rz=[[0, 0], [9.0, 0], [9.0, 0.2], [0, 0.2]], colour="#0c0c0d"),
    base="its underside",
)
shape(
    "red_strip",
    dict(box=[1.9, 192.4, 1.2]),
    [dict(box=[0.3, 192.4, 0.5], at=[s * 0.8, 0, 0.9], cut=True) for s in (-1, 1)],
    base="its underside",
    solids_note="the narrow steps on both sides stand for the dark lines beside the red",
)
shape(
    "red_slot", dict(box=[3.7, 52.9, 3.0], r=0.8), dict(box=[2.1, 51.3, 8], r=0.4, at=[0, 0, -2], cut=True), base="its underside"
)
shape("corner_pad", dict(cyl=[12.0, F0]), base="desk; estimate")

RING = [[(r * cs(a + 30 * i)[0], r * cs(a + 30 * i)[1], h) for i in range(12)] for r, h, a in FACETS]


def plate(corners, t=0.1, **look):
    """a flat triangle as a thin plate: its outer face lies on the three corners, its height runs up the slope"""
    p, q, r = [(x, -y, z) for x, y, z in corners]  # y to the rear while we reckon, as in Blender
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))
    cross = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    unit = lambda u: tuple(a / math.sqrt(dot(u, u)) for a in u)
    n = unit(cross([a - b for a, b in zip(q, p)], [a - b for a, b in zip(r, p)]))
    n = n if n[2] > 0 else tuple(-a for a in n)
    up = unit((-n[2] * n[0], -n[2] * n[1], 1 - n[2] * n[2]))
    side = cross(n, up)
    o = [sum(c[m] for c in (p, q, r)) / 3 - t / 2 * n[m] for m in range(3)]
    pts = [[r2(dot([a - b for a, b in zip(c, o)], side), 3), r2(dot([a - b for a, b in zip(c, o)], up), 3)] for c in (p, q, r)]
    return dict(
        pts=pts, d=t, at=[r2(o[0], 3), r2(-o[1], 3), r2(o[2], 3)], axis=[r2(up[0], 4), r2(-up[1], 4), r2(up[2], 4)], **look
    )


def facets(**look):
    for k in range(3):
        A, B, ahead = RING[k], RING[k + 1], FACETS[k + 1][2] > FACETS[k][2]
        for i in range(12):
            j = i if ahead else (i + 1) % 12
            yield plate((A[i], A[(i + 1) % 12], B[j]), **look)
            yield plate((A[i], B[(j - 1) % 12], B[j]), **look)


shape(
    "light_ball",
    dict(rz=[q for q in ball if q[1] >= -2.0], alpha=0.25),
    dict(xy=[[r2(x), r2(y)] for x, y, z in RING[0]], h=0.1, at=[0, 0, r2(FACETS[0][1] - 0.1)], alpha=0.6),
    list(facets(alpha=0.6)),
    solids_note="first the smooth dome, then the flat table, then the 72 triangles as plates of 0.1 mm",
)
shape(
    "ball_led",
    dict(inset=[[0, 0], [0, 1.4], [0.2, 1.6]], w=5.0, d=5.0, r=0.3),
    dict(cyl=[3.6, 0.1], at=[0, 0, 1.55], colour="#ffffff", glow=1.0),
    base="back of the lamp; estimate",
)

GLOW = 0.8
for id in ("pad", "key_cue", "key_play", "key_sync", "key_mode", "key_stem", "key_fade"):
    q = P.parts[id]
    w, dd, fw, fd = (float(v) for v in (q["size"]["w"], q["size"]["d"], q["dims"]["field_w"], q["dims"]["field_d"]))
    lit = dict(colour=q["light"]["colour"], glow=GLOW) if q["light"] else {}
    shape(
        id,
        dict(inset=[[0, -1.5], [0, r2(KH - 0.5)], [0.15, r2(KH - 0.15)], [0.5, KH]], w=r2(w), d=r2(dd), r=1.3, **lit),
        [dict(box=[r2(fw), r2(fd), 0.04], r=0.6, at=[0, 0, r2(KH - 0.03)], colour="#101012")] if lit else [],
        base="top face; z -1.5 to 0 stands in the opening and is not measured",
    )
for id, ro, h, f in (("key_phones", 5.0, RH, 8.3), ("key_load", 3.95, 1.6, None)):
    rz = [[0, -1.5], [ro, -1.5], [ro, r2(h - 0.5)], [r2(ro - 0.15), r2(h - 0.15)], [r2(ro - 0.5), h], [0, h]]
    shape(
        id,
        dict(rz=rz, **(dict(colour=MILK, glow=GLOW) if f else {})),
        [dict(cyl=[f, 0.04], at=[0, 0, r2(h - 0.03)], colour="#101012")] if f else [],
        base="top face; z -1.5 to 0 stands in the opening and is not measured",
    )


def flats(n, z0, r0, z1, r1, wide, first=0.0, R=None):
    """n leaning cutters round an axis; R: round hollows of that radius, else plain flats"""
    lean = (r0 - r1) / (z1 - z0)
    L = math.hypot(z1 - z0, r0 - r1)
    out = []
    for k in range(n):
        c, s = cs(-90 + first + 360 / n * k)
        ax = [r2(-lean * c, 4), r2(-lean * s, 4), 1]
        if R:
            out.append(dict(cyl=[r2(2 * R), r2(L, 3)], at=[r2((r0 + R) * c, 3), r2((r0 + R) * s, 3), z0], axis=ax, cut=True))
        else:
            out.append(
                dict(
                    box=[wide, 2.0, r2(L, 3)],
                    at=[r2((r0 + 1.0) * c, 3), r2((r0 + 1.0) * s, 3), z0],
                    axis=ax,
                    turn=r2(first + 360 / n * k),
                    cut=True,
                )
            )
    return out


foot = lambda r: dict(cyl=[r2(2 * r), 3.0], at=[0, 0, -1.5], colour="#0d0d0e")
PO = [
    [1.2, r2(KT - 0.35)],
    [1.2, r2(KT + 0.02)],
    [4.1, r2(KT + 0.06)],
    [4.5, r2(KT - 0.1)],
    [4.72, r2(KT - 0.6)],
    [4.95, 12.5],
    [5.2, 9.0],
    [5.5, 5.0],
    [5.8, 1.3],
    [5.3, 1.3],
    [5.0, 5.0],
    [4.5, 12.5],
    [4.2, r2(KT - 1.0)],
]
shape(
    "knob",
    dict(rz=[[0, KG]] + KZ),
    flats(19, 0.0, 5.62, 21.0, 4.27, None, 360 / 38, R=9.0),
    dict(pts=PO, d=0.9, turn=-90, colour=WHITE),
    foot(3.6),
    solids_note="the pointer stands at 12 o'clock (toward the rear); the collar under the knob is an estimate",
)
shape(
    "browse_knob",
    dict(rz=[[0, KG]] + BZ),
    flats(19, 0.0, 7.97, 21.0, 6.17, None, 360 / 38, R=14.0),
    foot(5.0),
    solids_note="the collar under the knob is an estimate",
)
shape(
    "jog_rim",
    dict(rz=[[0, -1.5], [54.4, -1.5]] + RIM),
    flats(63, -2.0, 54.45, r2(JH + 1.0), 49.4, None, 1.45, R=8.3),
    solids_note="turned outline with 63 round hollows. z -1.5 to 0 stands in the well and is not measured",
)
shape("jog_ring", dict(rz=[[45.2, 0], [46.8, 0], [46.8, 0.75], [45.2, 0.85], [45.2, 0]], metal=True), base="recess of the rim")
shape("jog_disc", dict(rz=[[0, 0], [45.2, 0], [45.2, 0.6], [45.0, 0.7], [0, 0.7]]), base="recess of the rim")
shape("led_window", dict(box=[5.3, 2.5, 1.6], r=1.2, colour="#c8322c", glow=0.5), base="1.6 mm below the top face")
shape("led_white", dict(box=[5.3, 2.5, 1.6], r=1.2, colour=MILK, glow=0.6), base="1.6 mm below the top face")
shape("led_dot", dict(cyl=[3.2, 1.6], colour=REDL, glow=0.9), base="1.6 mm below the top face")
q = P.parts["pitch_cap"]["profile"]
shape(
    "pitch_cap",
    dict(pts=q["narrow"], d=24, turn=90, within=[dict(pts=q["wide"], d=24), dict(box=[17.0, 18.1, 20], r=2.4)]),
    dict(box=[12.2, 1.0, 0.1], r=0.45, at=[0, 0, r2(PT - 0.05)], colour=WHITE),
    dict(box=[1.6, 5.0, 5.0], at=[0, 0, -4.0], colour="#0e0e0f"),
    solids_note="cap, white line, stem in the slot (stem is an estimate)",
)
q = P.parts["fader_cap"]["profile"]
shape(
    "fader_cap",
    dict(inset=FI, w=23.0, d=16.0, r=5.5, within=dict(pts=q["narrow"], d=30, turn=90)),
    [dict(box=[5.0, 1.0, 0.1], at=[s * 7.1, 0, r2(FT - 0.05)], colour=WHITE) for s in (-1, 1)],
    [
        dict(pts=[[r2(s * (11.5 - i + e)), z] for e, L in ((0.06, FI), (-0.5, FI[::-1])) for i, z in L], d=0.9, colour=WHITE)
        for s in (-1, 1)
    ],
    dict(box=[5.0, 1.6, 5.0], at=[0, 0, -4.0], colour="#0e0e0f"),
    solids_note="oval cap, white inlays at both ends, stem in the slot (the stem is an estimate)",
)
shape(
    "usb_c",
    dict(box=[9.1, 3.4, 7.0], r=1.65, at=[0, 0, -7.3], metal=True),
    dict(box=[8.4, 2.7, 7.0], r=1.3, at=[0, 0, -6.8], cut=True),
    dict(box=[8.3, 2.6, 0.2], r=1.2, at=[0, 0, -6.8], colour=DARK),
    dict(box=[6.3, 0.7, 5.6], at=[0, 0, -6.7], colour="#242426"),
    base="outer face of the sunk field; the shell ends 0.3 mm behind it",
)
shape(
    "jack_3_5",
    dict(rz=[[1.85, -10], [2.65, -10], [2.65, -0.35], [2.5, -0.2], [2.0, -0.2], [1.85, -0.35], [1.85, -10]]),
    dict(cyl=[3.7, 0.2], at=[0, 0, -10], colour="#050505"),
    base="outer face of the sunk field",
)
shape("key_light", dict(rz=[[0, -2.6], [1.55, -2.6], [1.55, 0.7], [1.25, 1.0], [0, 1.0]]), base="outer face of the sunk field")

# ---- 6. PLACES -----------------------------------------------------------------------------------------------------------
P.place("lower_case", "body", CX, CY, 0, note="heights count from the desk")
P.place("cover_skirt", "skirt", CX, CY, 0, note="heights count from the desk; one moulding with the top cover", parent="body")
P.place("top_cover", "top_cover", CX, CY, est(Z - 2.0, "top face less the estimated thickness of 2.0", 0.6), parent="body")
for n, x, y in (("rear_left", 32, 22), ("rear_right", 307, 22), ("front_left", 32, 175), ("front_right", 307, 175)):
    P.place(
        "corner_pad",
        f"pad_{n}",
        est(x, "middle of the corner block", 15),
        est(y, "middle of the corner block", 12),
        0,
        parent="body",
    )
for i, s in enumerate(("left", "right")):
    P.place(
        "red_ring",
        f"red_ring_{s}",
        d(JX[i], "axis of the jog", 0.1),
        d(JY, "axis of the jog", 0.1),
        photo(Z - 1.4, "MIX+CORNER_R", "top 0.2 below the top face", 0.3),
        parent="top_cover",
    )
    P.place(
        "red_strip",
        f"red_strip_{s}",
        d((126.45, 212.65)[i], "middle of the four lines", 0.1),
        d(98.6, "y 2.4 to 194.8", 0.2),
        photo(Z - 1.6, "MIX", "top 0.4 below the top face", 0.3),
        parent="top_cover",
    )
    P.place(
        "red_slot",
        f"red_slot_{i + 1}",
        d((140.5, 198.5)[i], "middle of the slot", 0.1),
        d(137.3, "y 110.8 to 163.7", 0.2),
        photo(Z - 3.3, "MIX", "top 0.3 below the top face", 0.3),
        parent="top_cover",
    )
P.place(
    "red_slot",
    "red_slot_x",
    d(169.5, "x 143.1 to 196.0", 0.2),
    d(177.9, "middle of the slot", 0.15),
    photo(Z - 3.3, "MIX", "top 0.3 below the top face", 0.3),
    rot=90,
    parent="top_cover",
)
P.place(
    "browse_ring",
    "browse_ring",
    d(169.5, "axis of BROWSE", 0.1),
    d(60.1, "axis of BROWSE", 0.1),
    photo(Z - 1.2, "MIX", "level with the top face", 0.3),
    parent="top_cover",
)
for n, x in BALLS:
    P.put(
        "light_ball",
        f"rear.light_{n}",
        (
            d(x, "middle of the arc from above", 0.15),
            be(13.1 + F0, "middle of the ball: 13.1 over the lower edge of the case", 0.3),
        ),
        "rear",
        f"Party light {n}",
        face="rear",
        manual_ref="31 party lights",
    )
    P.place(
        "ball_led",
        f"rear.led_{n}",
        photo(x, "MT_REAR+REAR", "on the axis of the ball", 0.8),
        photo(4.7, "II_BALL", "behind the wall, measured on the sister unit", 1.5),
        photo(13.1 + F0, "MT_REAR+REAR", "on the axis of the ball", 0.8),
        parent="body",
        face="rear",
    )
DX = 210.85
c = lambda x, y, what: (d(x, what, 0.15), d(y, what, 0.15))
for i, s in enumerate(("deck_left", "deck_right")):
    a = DX * i
    P.put("jog_rim", f"{s}.jog", c(JX[i], JY, "axis of the jog"), s, "Jog wheel", manual_ref="13")
    P.place(
        "jog_ring", f"{s}.jog_ring", JX[i], JY, photo(Z + JH - 0.8, "ANGLE+MIX", "level with the rim", 0.5), parent=f"{s}.jog"
    )
    P.place(
        "jog_disc", f"{s}.jog_disc", JX[i], JY, photo(Z + JH - 0.8, "ANGLE+MIX", "a hair below the rim", 0.5), parent=f"{s}.jog"
    )
    for n in range(8):
        P.put(
            "pad",
            f"{s}.pad{n + 1}",
            c((34.9, 54.6, 74.2, 94.1)[n % 4] + a, (157.7, 178.7)[n // 4], "middle of both outlines"),
            s,
            f"Pad {n + 1}",
            manual_ref="22",
        )
    P.put("key_cue", f"{s}.cue", c(14.2 + a, 157.7, "middle of both outlines"), s, "Cue", cap_text="CUE", manual_ref="20")
    P.put(
        "key_play",
        f"{s}.play",
        c(14.2 + a, 178.7, "middle of both outlines"),
        s,
        "Play / pause",
        cap_icon="play_pause",
        manual_ref="21",
    )
    P.put("key_sync", f"{s}.sync", c(14.2 + a, 139.4, "middle of both outlines"), s, "Sync", cap_text="SYNC", manual_ref="19")
    P.put(
        "key_mode",
        f"{s}.mode",
        c(34.9 + a, 139.4, "middle of both outlines"),
        s,
        "Pad mode / shift",
        cap_text="MODE",
        group_label="SHIFT",
        manual_ref="24",
    )
    P.put(
        "key_stem",
        f"{s}.acapella",
        c(63.75 + a, 139.4, "middle of both outlines"),
        s,
        "Acapella",
        cap_text="ACAPELLA",
        manual_ref="25",
    )
    P.put(
        "key_stem",
        f"{s}.instrumental",
        c(90.85 + a, 139.4, "middle of both outlines"),
        s,
        "Instrumental",
        cap_text="INSTRUMENTAL",
        manual_ref="26",
    )
    for n, (w, x) in enumerate((("HOT CUE", 34.8), ("LOOPS", 54.45), ("SAMPLE", 73.85), ("STEMS", 93.45))):
        P.put(
            "led_window",
            f"{s}.mode_led_{n + 1}",
            c(x + a, 125.15, "middle of the window"),
            s,
            f"{w.title()} mode lamp",
            label=w,
            lit=n == 0,
            h=photo(-0.05, "CORNER_R", "about level", 0.3),
            z_base=Z - 1.65,
            manual_ref="23",
        )
    for n, x, ref in (("fwd", 101.35, "16"), ("rev", 119.35, "18")):
        P.put(
            "led_white",
            f"{s}.align_{n}",
            c(x + a, 119.2, "middle of the window"),
            s,
            f"Beat align, {n}",
            label=n.upper(),
            group_label="BEAT ALIGN",
            h=photo(-0.05, "CORNER_R", "about level", 0.3),
            z_base=Z - 1.65,
            lit=True,
            manual_ref=ref,
        )
    P.put(
        "led_dot",
        f"{s}.align_centre",
        c(110.35 + a, 119.1, "middle of the window"),
        s,
        "Beat align, centre",
        h=photo(-0.05, "CORNER_R", "about level", 0.3),
        z_base=Z - 1.65,
        manual_ref="17",
    )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        c(114.75 + a, 157.65, "middle of the cap and of its slot"),
        s,
        "Pitch",
        slot=dict(x=r2(114.75 + a), y0=131.7, y1=183.4, w=1.9),
        manual_ref="15",
    )
KN = [
    (f"{k}_{ch}", n + f", channel {ch}", w, x, y, ref)
    for k, n, w, y, ref in (
        ("high", "High EQ", "HIGH", 22.0, "5"),
        ("mid", "Mid EQ", "MID", 46.1, "6"),
        ("low", "Low EQ", "LOW", 70.1, "7"),
        ("filter", "Filter", "FILTER", 94.1, "8"),
    )
    for ch, x in ((1, 140.5), (2, 198.5))
] + [("main", "Main level", "MAIN", 169.5, 22.0, "4"), ("cue_level", "Headphone level", "LEVEL", 169.5, 122.1, "12")]
for id, n, w, x, y, ref in KN:
    P.put(
        "knob",
        f"mixer.{id}",
        c(x, y, "axis of the knob, fitted to its outer ring"),
        "mixer",
        n,
        label=w,
        angle_deg=0,
        manual_ref=ref,
    )
P.put(
    "browse_knob",
    "mixer.browse",
    c(169.5, 60.1, "axis of the knob, fitted to its outer ring"),
    "mixer",
    "Browse",
    label="BROWSE",
    manual_ref="1",
)
P.put(
    "led_white",
    "mixer.bluetooth_led",
    c(169.5, 40.05, "middle of the window"),
    "mixer",
    "Bluetooth lamp",
    h=photo(-0.05, "MIX", "about level", 0.3),
    z_base=Z - 1.65,
    lit=True,
    manual_ref="3",
)
for ch, x, fx in ((1, 157.5, 140.5), (2, 181.45, 198.5)):
    P.put(
        "key_load",
        f"mixer.load_{ch}",
        c(x, 40.1, "middle of the key"),
        "mixer",
        f"Load, deck {ch}",
        cap_text=str(ch),
        label="LOAD",
        manual_ref="2",
    )
    P.put(
        "key_phones",
        f"mixer.phones_{ch}",
        c(x, 104.1, "middle of the key"),
        "mixer",
        f"Headphone cue, channel {ch}",
        cap_icon="headphones",
        manual_ref="11",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{ch}",
        c(fx, 137.3, "middle of the cap and of its slot"),
        "mixer",
        f"Channel volume {ch}",
        slot=dict(x=fx, y0=110.75, y1=163.85, w=3.9),
        manual_ref="9",
    )
P.put("key_fade", "mixer.fade_fx", c(169.5, 151.65, "middle of the key"), "mixer", "Fade FX", cap_text="FADE FX", manual_ref="14")
P.put(
    "fader_cap",
    "mixer.crossfader",
    (d(169.5, "middle of the cap", 0.15), d(177.9, "middle of the cap and of its slot", 0.15)),
    "mixer",
    "Crossfader",
    cap=dict(
        w=d(11.0, "short side", 0.3),
        d=d(23.0, "long side", 0.3),
        h=photo(FT, "ANGLE+FRONT", "the same piece as the channel caps", 0.5),
        color="#19191b",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=177.9, x0=142.95, x1=196.05, w=3.9),
    manual_ref="10",
)
P.put(
    "usb_c",
    "left.usb",
    (le(YU, "middle of the shell", 0.2), le(ZU, "middle of the shell: 15.8 over the lower edge of the case", 0.2)),
    "left",
    "USB-C",
    face="left",
    manual_ref="29",
)
P.put(
    "key_light",
    "left.light_mode",
    (le(YL, "middle of the button", 0.2), le(ZL, "middle of the button: 18.4 over the lower edge", 0.2)),
    "left",
    "Party light mode",
    face="left",
    manual_ref="30",
)
P.put(
    "jack_3_5",
    "right.main_out",
    (ri(YM, "middle of the hole", 0.2), ri(ZJ, "middle of the hole: 16.95 over the lower edge", 0.2)),
    "right",
    "Main out",
    face="right",
    manual_ref="27",
    note="MAIN is printed on the top face",
)
P.put(
    "jack_3_5",
    "right.phones",
    (ri(YP, "middle of the hole", 0.2), ri(ZJ, "middle of the hole", 0.2)),
    "right",
    "Headphones",
    face="right",
    manual_ref="28",
    note="a headphone mark is printed on the top face",
)

# ---- 7. PRINTING ---------------------------------------------------------------------------------------------------------
NARROW, THIN = "narrow bold", "narrow regular"


def say(text, box, a=0.0, src="TOP", **k):
    """a printed word: the box round its capitals"""
    k.setdefault("font", NARROW)
    x0, y0, x1, y1 = box
    P.print(
        "printed_text",
        [r2(x0 + a), r2(y0), r2(x1 + a), r2(y1)],
        src,
        text=text,
        size_mm=r2(y1 - y0),
        text_size=round((y1 - y0) / 0.716, 2),
        color=k.pop("color", WHITE),
        **k,
    )


def bar(x0, y0, x1, y1, color=WHITE, **k):
    P.print("printed_line", [r2(x0), r2(y0), r2(x1), r2(y1)], "TOP", line_mm=r2(min(x1 - x0, y1 - y0)), color=color, **k)


def path(pts, w, a=0.0, src="TOP", **k):
    pts = [[r2(x + a), r2(y)] for x, y in pts]
    P.print(
        "printed_path",
        [
            r2(min(p[0] for p in pts) - w / 2),
            r2(min(p[1] for p in pts) - w / 2),
            r2(max(p[0] for p in pts) + w / 2),
            r2(max(p[1] for p in pts) + w / 2),
        ],
        src,
        points=pts,
        line_mm=w,
        color=k.pop("color", WHITE),
        **k,
    )


arc = lambda x, y, r, a0, a1, n=16: [
    [x + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), y - r * math.cos(math.radians(a0 + (a1 - a0) * k / n))]
    for k in range(n + 1)
]


def phones(x, y, r, color=WHITE, **k):
    """headphone mark: open bow and two ear pads, drawn by its measures"""
    t = 0.16 * r
    bow = arc(x, y, r - t, -128, 128, 24) + arc(x, y, r - 2.4 * t, 128, -128, 24)
    pads = [
        [
            [x + s * 0.28 * r, y + 0.2 * r],
            [x + s * 0.62 * r, y + 0.2 * r],
            [x + s * 0.62 * r, y + 1.0 * r],
            [x + s * 0.28 * r, y + 1.0 * r],
        ]
        for s in (-1, 1)
    ]
    P.print(
        "printed_icon",
        [r2(x - r), r2(y - r), r2(x + r), r2(y + r)],
        "TOP",
        icon="headphones",
        color=color,
        outlines=[[[r2(u), r2(v)] for u, v in L] for L in [bow] + pads],
        **k,
    )


for i, s in enumerate(("deck_left", "deck_right")):
    a = DX * i
    on = lambda k, lv=KH: dict(on=f"{s}.{k}", level=lv)
    say("FWD", (99.6, 115.1, 103.5, 116.8), a, font=THIN), say("REV", (117.5, 115.1, 121.3, 116.8), a, font=THIN), say(
        "BEAT ALIGN", (102.1, 122.2, 118.6, 124.3), a
    )
    bar(110.15 + a, 114.9, 110.75 + a, 116.7, note="mark over the round lamp")
    for w, x0, x1 in (
        ("HOT CUE", 30.3, 38.9),
        ("LOOPS", 51.1, 57.3),
        ("FX", 62.8, 65.1),
        ("SAMPLE", 69.9, 77.6),
        ("STEMS", 90.3, 96.6),
    ):
        say(w, (x0, 127.4, x1, 129.0), a, font=THIN)
    P.print(
        "printed_lines",
        [38.5 + a, 124.9, 89.8 + a, 125.4],
        "TOP",
        points=[[r2(u + a), 125.15, r2(v + a), 125.15] for u, v in ((38.5, 50.8), (58.1, 70.2), (77.5, 89.8))],
        line_mm=0.45,
        color=WHITE,
        note="line that joins the mode lamps",
    )
    P.print(
        "printed_dots",
        [63.3 + a, 124.35, 64.9 + a, 125.95],
        "TOP",
        points=[[r2(64.1 + a), 125.15]],
        dot_mm=1.6,
        color=WHITE,
        note="dot over FX",
    )
    bar(34.6 + a, 129.6, 35.1 + a, 135.6, note="line from HOT CUE to MODE")
    bar(28.8 + a, 144.25, 30.9 + a, 144.8, note="dash before SHIFT"), say("SHIFT", (31.4, 143.7, 38.2, 145.5), a, font=THIN)
    for y0, y1 in ((151.3, 164.1), (172.3, 185.1)):
        bar(24.3 + a, y0, 24.8 + a, y1, note="line between transport keys and pads")
    say("SYNC", (10.4, 138.2, 18.0, 140.6), a, color=MILK, **on("sync")), say("MODE", (30.6, 138.2, 39.0, 140.6), a, **on("mode"))
    say("ACAPELLA", (57.6, 138.5, 69.9, 140.3), a, color=MILK, **on("acapella")), say(
        "INSTRUMENTAL", (81.4, 138.5, 100.3, 140.3), a, color=MILK, **on("instrumental")
    )
    say("CUE", (10.7, 156.3, 17.8, 159.2), a, color=REDL, **on("cue"))
    P.print(
        "printed_icon",
        [r2(11.7 + a), 177.2, r2(17.0 + a), 180.1],
        "TOP",
        icon="play_pause",
        text="play and pause mark",
        color="#ffffff",
        outlines=[
            [[r2(u + a), v] for u, v in L]
            for L in (
                [[11.7, 177.2], [14.1, 178.65], [11.7, 180.1]],
                [[15.1, 177.2], [15.9, 177.2], [15.9, 180.1], [15.1, 180.1]],
                [[16.2, 177.2], [17.0, 177.2], [17.0, 180.1], [16.2, 180.1]],
            )
        ],
        **on("play"),
    )
    for k in range(9):
        y, big = 134.9 + 5.7 * k, k in (0, 8)
        t = 0.4 if big else 0.22
        for x0, x1 in ((105.0, 112.3), (117.0, 124.4)) if big or k == 4 else ((106.0, 112.1), (117.3, 123.6)):
            bar(x0 + a, y - t, x1 + a, y + t, note="line of the pitch scale")
    say("-%", (105.1, 131.8, 108.4, 133.8), a, font=THIN), say("+%", (105.0, 181.8, 108.9, 183.8), a, font=THIN)
    x, y = JX[i], JY
    for n, r, dia, off in (("large", 16.36, 2.35, 0.0), ("small", 13.91, 1.5, 180 / 39)):
        P.print(
            "printed_dots",
            [r2(x - r - dia / 2), r2(y - r - dia / 2), r2(x + r + dia / 2), r2(y + r + dia / 2)],
            "TOP",
            points=[
                [r2(x + r * math.sin(math.radians(off + 360 / 39 * k))), r2(y - r * math.cos(math.radians(off + 360 / 39 * k)))]
                for k in range(39)
            ],
            dot_mm=dia,
            color="#d9dbde",
            metal=True,
            note=f"ring of 39 {n} silver dots",
            on=f"{s}.jog",
            level=JH,
        )
say(
    "PARTY MIX",
    (5.8, 7.4, 29.3, 10.9),
    src="FLAT",
    note="plain model word; the drawing has it under the maker word instead, all photos have it here",
)
P.brand([218.5, 6.8, 242.0, 11.4], "FLAT", "partner word behind the right jog"), P.brand(
    [152.0, 84.0, 187.3, 90.4], "FLAT", "maker word in the middle of the mixer"
)
# mixer
for id, n, w, x, y, ref in KN:
    lx = lambda u: r2(x + u)
    if id.startswith("filter"):
        path(arc(x, y - 0.1, 7.95, 7, 148, 24), 0.45, note="ring round FILTER, right half"), path(
            arc(x, y - 0.1, 7.95, -7, -148, 24), 0.45, note="ring round FILTER, left half"
        ), path(arc(x, y - 8.05, 0.65, 0, 360), 0.35, note="small circle at the top of the ring")
        for sg in (-1, 1):
            path(
                [[x + sg * r * math.sin(math.radians(148)), y - 0.1 - r * math.cos(math.radians(148))] for r in (6.6, 8.2)],
                0.45,
                note="end mark of the ring",
            )
        say("LO", (x - 3.1, 100.8, x - 0.8, 102.6), rot_deg=24, font=THIN), say(
            "HI", (x + 1.1, 100.8, x + 3.2, 102.6), rot_deg=-24, font=THIN
        ), say("FILTER", (x - 4.85, 103.6, x + 4.65, 106.0))
        continue
    path([[x - 6.65, y + 7.8], [x - 4.45, y + 7.8], [x - 2.75, y + 5.3]], 0.45, note="lead to MIN"), path(
        [[x + 2.75, y + 5.0], [x + 4.6, y + 7.8], [x + 6.7, y + 7.8]], 0.7, note="lead to the upper end"
    )
    say("MIN", (x - 10.6, y + 7.0, x - 7.0, y + 8.6), font=THIN)
    if id in ("main", "cue_level"):
        say("MAX", (x + 7.1, y + 7.0, x + 11.4, y + 8.6), font=THIN)
    else:
        say("+6dB", (x + 7.2, y + 7.0, x + 12.2, y + 8.6), font=THIN), bar(
            x - 0.35, y - 8.2, x + 0.35, y - 6.0, note="middle mark"
        )
    if id != "cue_level":
        u, v = dict(HIGH=(-3.3, 3.5), MID=(-2.5, 3.0), LOW=(-2.8, 3.3), MAIN=(-3.6, 3.8))[w]
        say(w, (x + u, y + 9.4, x + v, y + 11.5))
phones(169.45, 131.9, 1.9), say("LEVEL", (165.4, 134.9, 174.0, 137.0)), say("BROWSE", (163.6, 72.2, 175.8, 74.4)), say(
    "LOAD", (153.7, 45.5, 161.3, 47.6)
), say("LOAD", (177.7, 45.5, 185.3, 47.6))
for ch, x in ((1, 157.5), (2, 181.45)):
    say(str(ch), (x - 1.05, 38.2, x + 1.05, 41.9), on=f"mixer.load_{ch}", level=1.6), phones(
        x, 104.0, 2.9, color="#ffffff", on=f"mixer.phones_{ch}", level=RH
    )
P.brand([168.0, 42.5, 170.8, 46.1], "TOP", "Bluetooth sign under its lamp")
say("FADE FX", (163.7, 150.6, 174.9, 152.7), color=REDL, on="mixer.fade_fx", level=KH)
for x in (140.5, 198.5):
    for k in range(9):
        y, big = 114.5 + 5.7 * k, k in (0, 8)
        t = 0.4 if big else 0.22
        for sg in (-1, 1):
            u, v = sorted((x + sg * 3.6, x + sg * 11.9))
            bar(u, y - t, v, y + t, note="line of the channel scale")
for x in (147.0, 192.1):
    for y0, y1 in ((165.7, 174.6), (181.2, 189.8)):
        bar(x - 0.38, y0, x + 0.38, y1, note="line square to the crossfader")
# marks beside the sockets of both ends
path([[1.6, 87.95], [6.6, 87.95], [6.6, 89.9]], 0.45, note="lead from the USB-C socket")
P.print(
    "printed_icon",
    [1.5, 90.3, 11.2, 93.7],
    "TOP",
    icon="flash, stroke, laptop, phone",
    color=WHITE,
    note="four small marks in a row: power flash 1.5 to 3.4, slanted stroke 3.6 to 4.7, laptop 4.7 to 8.6, phone 9.1 to 11.2",
    outlines=[
        [[2.9, 90.8], [1.5, 92.3], [2.3, 92.3], [1.9, 93.4], [3.4, 91.9], [2.6, 91.9]],
        [[4.4, 90.3], [4.7, 90.3], [3.9, 93.7], [3.6, 93.7]],
        [[5.2, 90.5], [8.1, 90.5], [8.1, 92.7], [7.75, 92.7], [7.75, 90.85], [5.55, 90.85], [5.55, 92.7], [5.2, 92.7]],
        [[4.7, 92.8], [8.6, 92.8], [8.6, 93.4], [4.7, 93.4]],
        [
            [9.1, 90.5],
            [11.2, 90.5],
            [11.2, 93.4],
            [9.1, 93.4],
            [9.1, 90.85],
            [9.45, 90.85],
            [9.45, 93.05],
            [10.85, 93.05],
            [10.85, 90.85],
            [9.1, 90.85],
        ],
    ],
)
path([[2.0, 104.5], [2.0, 109.6]], 0.4, note="half sun (party light): its straight side"), path(
    arc(2.0, 107.05, 1.6, 0, 180, 12), 0.4, note="half sun: its bow"
)
P.print(
    "printed_lines",
    [4.0, 104.2, 6.4, 109.9],
    "TOP",
    points=[
        [r2(2 + 2.3 * math.cos(t)), r2(107.05 + 2.3 * math.sin(t)), r2(2 + 3.7 * math.cos(t)), r2(107.05 + 3.7 * math.sin(t))]
        for t in (-1.0, -0.5, 0.0, 0.5, 1.0)
    ],
    line_mm=0.35,
    color=WHITE,
    note="half sun: five rays; on the photo the rays are broken lines",
)
say("MAIN", (329.4, 91.9, 337.0, 93.9)), phones(335.05, 104.8, 1.8)
P.brand([12.5, 7.5 + F0, 53.5, 14.8 + F0], "FRONT", "maker word on the front wall", face="front"), P.brand(
    [299.5, 7.5 + F0, 329.5, 14.8 + F0], "FRONT", "partner word on the front wall", face="front"
)
P.brand([279.0, 6.8 + F0, 329.5, 15.8 + F0], "REAR", "maker word on the rear wall", face="rear"), P.brand(
    [11.0, 6.8 + F0, 49.5, 15.8 + F0], "REAR", "partner word on the rear wall", face="rear"
)

# ---- 8. PROOF AND WORDS --------------------------------------------------------------------------------------------------
P.gaps = [
    "bottom: no photo of the underside was found (searched: maker, shops, reviews, used listings in Europe and Japan). Screws, pads, labels and vents are unknown; the bottom plate, the four pads and the inner shape of the corner blocks are estimates.",
    "inside: no teardown, service manual, exploded view or board photo was found, so boards, wall thickness and how the red parts are held are unknown.",
    "The top view drawing is a picture of 1401 px (3.8 px per mm) with thick lines: single edges are good to about 0.2 mm, middles to 0.1 mm. Red number tags hide a few spots; those were taken from the other deck or the straight-on photo.",
    "The published height is 47 mm. Case (27.0) and knobs give less, so a gap of 1.5 mm under the case is assumed (tolerance 1.2); the rest stays open.",
    "How deep the red rings, strips and slot liners reach is not seen; only their top faces are measured.",
    "Light balls: outline from the drawing, facets from the sister unit's ball, which shows the same pattern.",
    "ball_led: hidden behind the ball; its size is that of a common RGB lamp.",
    "Spare parts: instrumentalparts.com lists fader knobs, rotary knobs and potentiometers for this unit without pictures; none of the numbers is tied to a piece here.",
    "Pictures: the shop pages of mediaexpert, bhphotovideo, guitarcenter, adorama, fullcompass, thomann, zzounds and sweetwater refused the tool and were left alone; two used listings on audiofanzine were already gone.",
]
P.brief = dict(
    summary="Flat two-deck controller: black top cover on a white lower case that stands on four corner blocks, three clear light balls in the rear wall. Large black fluted jog wheels in red rings, red seams beside the mixer, red-lined fader slots, 16 square red-lit pads.",
    start_from="Nothing of the Party Mix or Party Mix II case, knobs or caps fits; only the light balls are the same.",
    new_shapes=[
        "Lower case: white shell with arched cut-outs in all four walls; sunk socket fields in both ends.",
        "Top cover with a skirt of 6.3 mm that comes down between the balls at the rear.",
        "Red pieces under the cover: two jog rings, two seam strips, three slot liners, BROWSE ring.",
        "Jog wheel: 63 shallow flutes on a bulging side, silver ring, smooth disc with two rings of 39 silver dots.",
        "Oval fader caps that flare toward the bottom; pitch caps with a ridge and two sweeping wings.",
        "Knobs with 19 flats and a finely turned top that shows a bow tie of light.",
        "Lettering: narrow capitals, bold for names, thinner for scales.",
    ],
)
P.play = [
    "BROWSE: turn to move through the library, push to open. LOAD 1 / 2: put the chosen track on deck 1 or 2.",
    "HIGH, MID, LOW: three-band EQ. FILTER: low pass to the left, high pass to the right, off in the middle. MAIN: main level. LEVEL: headphone level.",
    "Two channel faders and the crossfader mix the decks. FADE FX: transition effect. The headphone key sends its channel to the headphones.",
    "Jog wheel: nudge or scratch with the touch top. Pitch fader: speed. BEAT ALIGN lamps show whether to push forward or hold back.",
    "SYNC, CUE, PLAY/PAUSE. MODE steps the eight pads through hot cue, loops, sampler and stems; held down it is SHIFT. ACAPELLA and INSTRUMENTAL split the track.",
    "Bluetooth lamp: a phone can play into the mixer. Left end: USB-C, button for the party lights. Right end: main out and headphones. Rear: three party lights.",
]
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="Pieces on the list of large differences are tall caps and knobs, whose tops lean outwards on a picture taken from close by, and small lamp windows.",
)
AUTO = "found by the kit from marks shared with the straight-on picture; tested on marks the solve did not use"
P.camera_file("ANGLE", "work/cam-angle.json", name="From the front and above, Serato", note=AUTO)
P.camera_file("ANGLE_L", "work/cam-lang.json", name="From the front left and above, Serato", note=AUTO)
P.camera_file("ANGLE_R", "work/cam-rang.json", name="From the front right and above, Serato", note=AUTO)
P.camera_file("MIX", "work/cam-mix.json", name="Mixer close up", note=AUTO)
P.camera_file("CORNER_R", "work/cam-cornr.json", name="Right deck close up", note=AUTO)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
