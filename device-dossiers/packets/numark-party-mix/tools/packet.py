"""Numark Party Mix (first version, 2016) packet. Run from the packet folder:
     MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python -I tools/packet.py        (needs the private raw folder, see sources.json)
Almost every number comes from the vector drawings of the own user guide: the top view (p.3) and the rear and front panel (p.5), all three to
scale. The underside, colours and walls are read on photos of a used unit and on the maker's 3000 px photos."""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-party-mix"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES ----------------------------------------------------------------------------------------------------------
M = "manual/Party_Mix_-_User_Guide_-_v1.1.pdf"
P.source("TOP", M, page=3, title="User guide v1.1 p.3: top view drawing", tag="drw", tol=0.2)
P.source("REAR_D", M, page=5, title="User guide v1.1 p.5: rear panel drawing", tag="drw", tol=0.2)
P.source("FRONT_D", M, page=5, title="User guide v1.1 p.5: front panel drawing", tag="drw", tol=0.2)
P.source("SPEC", M, page=27, title="User guide v1.1 p.27: technical specifications")
P.source(
    "FLAT",
    "sera_party-mix-top-down-xl.jpg",
    title="Serato hardware page, straight-on top view on white, 1800 px",
    tag="photo",
    tol=0.3,
)
P.source("ORTHO", "numark_PartyMix_ortho_3000x1875_web.jpg", title="Maker photo from straight above, 3000 px")
P.source("ALT", "numark_PartyMix_altangle_3000x1875_web.jpg", title="Maker photo, front left close up, 3000 px")
P.source("DETAIL", "numark_PartyMix_detail1_3000x1875_web.jpg", title="Maker photo, mixer and right jog close up, 3000 px")
P.source("ANGLE", "numark_PartyMix_angle_3000x1875.jpg", title="Maker render on white, three-quarter view, 3000 px")
P.source(
    "LIGHTS", "numark_PartyMix_angle_lights_3000x1875.jpg", title="Maker render with party lights, three-quarter view, 3000 px"
)
P.source("FRONT", "numark_PartyMix_front_3000x1875_web.jpg", title="Maker photo from the front, 3000 px")
P.source("REAR", "numark_PartyMix_rear_3000x1875_web.jpg", title="Maker photo from behind, party lights on, 3000 px")
P.source("REAR_A", "numark_PartyMix_rear_angle_3000x1875.jpg", title="Maker photo from the rear left, 3000 px")
P.source("SIDE", "numark_PartyMix_side_lights_3000x1875.jpg", title="Maker photo of the right end, 3000 px")
P.source(
    "S_ANGLE",
    "sera_numark-party-mix-top-down-angle-xl.jpg",
    title="Serato hardware page, maker render, three-quarter view, 1800 px",
)
P.source("S_HERO", "sera_numark-party-mix-hero-shot-xl.jpg", title="Serato hardware page, front view from above, 1800 px")
P.source("S_REAR", "sera_numark-party-mix-reverse-xl.jpg", title="Serato hardware page, from behind, 1800 px")
P.source("DDT", "digitaldjtips_Numark-Party-Mix-Review.jpg", title="Digital DJ Tips review: maker picture on white, 1204 px")
P.source("A_TOP", "imageflux_2026_11_22_19_31_53.jpg", title="Used unit A from above, lights off, 1280 px")
P.source("A_DECK", "imageflux_2026_11_22_19_32_01.jpg", title="Used unit A, left deck from above, 720 px")
P.source("A_MIX", "imageflux_2026_11_22_19_32_03.jpg", title="Used unit A, mixer from above, 720 px")
P.source("A_DECK2", "imageflux_2026_11_22_19_32_04.jpg", title="Used unit A, right deck from above, 720 px")
P.source("A_FRONT1", "imageflux_2026_11_22_19_32_06.jpg", title="Used unit A, front left corner, 1280 px")
P.source("A_FRONT2", "imageflux_2026_11_22_19_32_08.jpg", title="Used unit A, front right with the headphone socket, 1280 px")
P.source("A_RIGHT", "imageflux_2026_11_22_19_32_09.jpg", title="Used unit A from the right end, 1280 px")
P.source("A_LEFT", "imageflux_2026_11_22_19_32_12.jpg", title="Used unit A from the left end, 1280 px")
P.source(
    "A_REAR1", "imageflux_2026_11_22_19_32_15.jpg", title="Used unit A, rear: sockets, light button, balls switched off, 1280 px"
)
P.source("A_REAR2", "imageflux_2026_11_22_19_32_17.jpg", title="Used unit A, rear: balls, cable boot and USB plug, 1280 px")
P.source("A_CABLE", "imageflux_2026_11_22_19_32_19.jpg", title="Used unit A, the whole fixed cable bundled, 720 px")
P.source(
    "A_UNDER",
    "imageflux_2026_11_22_19_32_25.jpg",
    title="Used unit A, whole underside: bottom plate, screws, feet, labels, 1280 px",
)
P.source("A_LABEL", "imageflux_2026_11_22_19_32_27.jpg", title="Used unit A, both labels close up, 720 px")
P.source("B_TOP", "marktplaats_6e6fed86-5781-4fef-8754-b754d3eb17be.jpg", title="Used unit B from above, lights off, 1600 px")
P.source("B_REAR", "marktplaats_859e564d-a5f7-4f8c-b898-41d4876c6342.jpg", title="Used unit B from behind, 1600 px")
P.source("B_LEFT", "marktplaats_3a5976a2-be7f-4862-8ae4-d36ba892fca1.jpg", title="Used unit B from the left end, 1600 px")
SIS = "Sister unit with the same light balls and caps (Party Mix Live): "
P.source(
    "L_BALL",
    url="https://cf1.zzounds.com/media/productmedia/fit%2C2018by3200/quality%2C85/2_835453-efd1442574d41cfcb2b8fd3f58cb8be4.jpg",
    title=SIS + "maker photo of a real unit, three lit balls close up, 2018 px",
    kind="photo",
)
P.source(
    "L_CAPS",
    url="https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0212/user/06a8846597379c22a8b6b03b8956df5d606fefd730685b48e6bd018bc6baf50c/i-img1200x900-17974546478214mba7x536.jpg",
    title=SIS + "used unit, caps close up",
    kind="photo",
)
P.source(
    "L_SIDE",
    url="https://www.numark.com/images/product_downloads/Party_Mix_Live_-_User_Guide_-_v1.3.pdf",
    page=6,
    title=SIS + "user guide v1.3 p.6, left side drawing",
    kind="manual",
)

T = P.drawing("work/top.json", "TOP")
TP = P.drawing("work/top.json", "TOP")  # the printed layer alone, without the round callouts
TP.F = {k: v for k, v in TP.F.items() if int(k[1:]) >= 9465 and not (17 < v["w"] < 19 and 17 < v["h"] < 19)}
d = lambda v, how, tol=0.2: drw(v, "TOP", how, tol)
re_ = lambda v, how, tol=0.2: drw(v, "REAR_D", how, tol)
fr_ = lambda v, how, tol=0.2: drw(v, "FRONT_D", how, tol)
WHITE, RED = "#eceef0", "#d8403c"  # print: white, and the coral red of lines, frames and marks
AMBER, REDL, GREEN, BLUE, MODEL = (
    "#ff6a3a",
    "#ff4038",
    "#1fe06a",
    "#5560ff",
    "#ffb8c4",
)  # lit colours on the maker's 3000 px photos

# ---- 2. BODY -------------------------------------------------------------------------------------------------------------
W = pub(325.0, "SPEC", "the top drawing is scaled to this width")
D = d(184.34, "outline, without light balls and sockets")
H = re_(30.78, "top face above the desk; the front drawing gives 30.76", 0.15)
FOOT = re_(3.97, "flat bottom above the desk", 0.15)
JX, JY = (58.252, 266.739), 60.561
P.identity = dict(
    brand="Numark",
    model="Party Mix",
    maker="inMusic",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=est(2016, "review and shop pages of early 2016", 1),
    status="discontinued",
    naming='Show as "in the style of a compact party controller"; never as the maker\'s product.',
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=d(3.0, "corner of the outline", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=pub(197, "SPEC", "overall; the drawings give 192.8 with the light balls"),
        height_mm=pub(51, "SPEC", "desk to knob tops"),
        weight_kg=pub(0.8, "SPEC"),
    ),
    measured=dict(
        body_bottom_above_desk_mm=FOOT,
        overall_depth_mm=d(192.84, "case and light balls"),
        overall_height_mm=re_(50.57, "desk to knob tops"),
        top_edge_fillet_mm=d(0.5, "second outline line", 0.15),
    ),
    feet=dict(
        count=4,
        dia_mm=19.86,
        centres_mm=[[48.3, 21.6], [276.7, 21.6], [48.3, 147.4], [276.7, 147.4]],
        note="four equal round feet, each on a low round step",
    ),
    engine=dict(
        body_color="#1a1a1c",
        face_color="#1d1d20",
        top_color="#222226",
        legend_color=WHITE,
        legend_dim_color=WHITE,
        top_roughness=0.55,
        top_metalness=0.0,
        body_roughness=0.6,
        edge_round_mm=0.5,
        profile_yz=[[0, 4.3], [162.2, 3.97], [181.6, 10.2], [184.34, 11.0], [183.7, 30.78], [0.5, 30.78]],
    ),
    modules=[
        dict(id="deck_left", x=[0, 111.5], y=[0, 184.34]),
        dict(id="mixer", x=[113.9, 211.2], y=[0, 184.34]),
        dict(id="deck_right", x=[213.6, 325.0], y=[0, 184.34]),
    ],
)
P.materials = [
    dict(
        part="case frame and top plate",
        material="ABS (est)",
        finish="matt black, very fine grain",
        color="#1d1d20",
        src="ALT+A_REAR1",
    ),
    dict(part="bottom plate", material="ABS (est)", finish="matt black, fine grain", color="#1a1a1c", src="A_UNDER"),
    dict(part="mixer panel", material="plastic", finish="gloss black", color="#060608", src="DETAIL+A_MIX"),
    dict(
        part="jog rims",
        material="plastic",
        finish="silver, frosted, slightly see-through at the sides",
        color="#a9adb3",
        src="ALT+DETAIL",
    ),
    dict(
        part="light balls",
        material="clear plastic",
        finish="clear, cut in flat facets like a gem",
        color="#e8eef2",
        src="A_REAR1",
    ),
    dict(
        part="keys",
        material="milky plastic, printed black on top",
        finish="satin edge; grey blue milky when off (#8f94a3), glowing when lit",
        color="#8f94a3",
        src="A_LEFT+A_RIGHT",
    ),
]
P.specs = dict(
    power="USB, 5 V, 0.5 A (rating label)",
    weight_kg=0.8,
    software="Serato DJ Lite, VirtualDJ LE",
    jog="touch top",
    pads="8, hard plastic",
    lights="three RGB party lights at the rear",
)
P.io = [
    dict(panel="rear", what="MASTER out, RCA pair", count=1),
    dict(panel="rear", what="party light mode button", count=1),
    dict(panel="rear", what="party light behind a faceted ball", count=3),
    dict(panel="rear", what="fixed USB cable with type A plug", count=1),
    dict(panel="front", what="headphones, 3.5 mm stereo jack", count=1),
]
P.check("height, desk to knob tops in the rear drawing", 50.57, 51, "REAR_D", 0.6)
P.check("depth of the case on the straight-on picture, width as scale", 184.26, 184.34, "FLAT", 0.7)
P.check("jog axis from the left: top drawing against rear drawing (right deck)", 266.739, 266.785, "REAR_D", 0.2)
P.check("top face above the desk: front drawing against rear drawing", 30.76, 30.78, "FRONT_D", 0.2)
P.check(
    "depth over the light balls: drawing against the published 197 mm (rounded up or with the cable boot)",
    192.84,
    197,
    "SPEC",
    5.0,
)

# ---- 3. CASE -------------------------------------------------------------------------------------------------------------
CX, CY = 162.5, 92.17
r2 = lambda v, n=2: round(float(v), n) + 0.0
cs = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))
WELLS = [
    (9.9, 11.1, 7.7),
    (9.9, 85.5, 7.7),
    (9.9, 174.9, 7.7),
    (315.1, 11.1, 7.7),
    (315.1, 85.5, 7.7),
    (315.1, 174.9, 7.7),
    (109.6, 17.1, 3.97),
    (215.4, 17.1, 3.97),
    (117.9, 86.4, 3.97),
    (207.1, 86.4, 3.97),
    (116.6, 174.7, 7.8),
    (206.7, 150.0, 3.97),
]  # x, y, height of the mouth
BALLS = ((1, 130.7), (2, 162.5), (3, 194.27))
LX0, LY0, LX1, LY1 = 131.6, 67.4, 186.0, 98.4
SX0, SY0, SX1, SY1 = 131.2, 98.9, 187.4, 112.1
EDGE = [
    [0.27, 11.04],
    [2.73, 10.18],
    [18.88, 4.53],
    [20.4, 4.1],
    [22.16, 3.97],
]  # lower slope of both ends and the front: distance from the edge, height
P.part(
    "case_frame",
    "Case frame: four walls and the raised rim round the top",
    "chassis",
    dict(w=W, d=D, h=re_(19.78, "from the lower edge at z 11.0 to the top of the rim at z 30.78")),
    dims=dict(
        wall_bottom_z=re_(11.0, "lower edge of the walls"),
        rim_top_z=H,
        wall_lean=re_(0.65, "each wall leans in by this much from bottom to top", 0.15),
        top_edge_r=d(0.5, "second outline line", 0.15),
        rim_w=d(0.5, "flat rim between the edge rounding and the groove: 0.65 to 1.15 from the side", 0.15),
        groove_w=d(
            1.0,
            "groove between rim and top plate: 1.15 to 2.16 from the side, 1.0 at the front and 0.99 to 1.49 at the rear",
            0.2,
        ),
        groove_depth=est(0.8, "looks nearly as deep as wide on the close-up", 0.4),
        corner_r=d(3.0, "corner of the outline", 0.3),
        ball_opening_dia=re_(
            21.55, "round openings for the three light balls, their lower half is in the tab of the bottom plate", 0.2
        ),
        jack_opening_dia=fr_(6.36, "front wall", 0.1),
        rca_opening_dia=re_(10.43, "two round openings", 0.1),
        button_opening_dia=re_(3.97, "light button", 0.1),
        tab_x0=re_(113.9, "cut-out in the rear wall that takes the tab of the bottom plate"),
        tab_x1=re_(211.1, "its other side"),
        tab_top_z=re_(16.6, "its top, corners 3.0 mm round"),
        wall_t=est(2.2, "usual wall of a moulded case of this size", 0.6),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1d1d20",
    finish="matt black, very fine grain",
    detail=[
        "The walls lean in by 0.65 mm and end at z 11.0; below them the bottom plate slopes in at 19.3 degrees on the left, the right and the front. At the rear the wall runs straight down to the flat bottom.",
        "Round the top plate runs a raised rim with a rounded edge and a dark groove 1.0 mm wide.",
        "Front wall from the left: maker word, dotted model logo (both blank), headphone jack in a printed oval at x 202 to 221. Rear wall from behind, left to right: two phono sockets, dotted logo (blank), light button in a printed oval, three balls, maker word (blank), cable boot. A maker word (blank) stands on both end walls.",
        "A black cross-head screw sits in the rear wall between and a little below the two phono sockets.",
    ],
    refs=[
        ("TOP", "outline, rim and groove"),
        ("REAR_D", "rear wall with every opening"),
        ("FRONT_D", "front wall and jack"),
        ("ALT", "front and left wall, rim and groove close up"),
        ("A_REAR1", "real unit: rear wall with sockets and balls"),
        ("A_REAR2", "real unit: rear wall with cable boot"),
        ("A_LEFT", "real unit: left wall"),
        ("SIDE", "right wall"),
    ],
    build=[
        "Rounded frame with 3 mm corners, walls 2.2 mm (estimate), leaning in 0.65 mm.",
        "Rim 0.5 mm wide with a 0.5 mm rounded outer edge.",
        "Cut the wall openings and the notch for the tab of the bottom plate.",
    ],
    unknown=["wall thickness", "ribs and screw posts inside"],
)
P.part(
    "bottom_plate",
    "Bottom plate with sloped edges and upright tab",
    "chassis",
    dict(
        w=re_(324.46, "from x 0.27 to 324.73"),
        d=d(183.8, "inside the wall outline, estimated the same gap as at the ends", 0.6),
        h=re_(12.63, "from the flat bottom at z 3.97 to the top of the tab at z 16.6"),
    ),
    dims=dict(
        bottom_z=FOOT,
        slope_deg=re_(19.3, "slope at both ends; the front is the same on the photo from below", 0.5),
        flat_from_end=re_(22.2, "the flat bottom begins this far from each end", 0.3),
        flat_from_front=photo(22.2, "A_UNDER", "the bend at the front lies as far in as at the ends", 1.0),
        rear_edge_z=re_(4.3, "the rear wall goes straight down to here", 0.4),
        tab_w=re_(97.2, "x 113.9 to 211.1: upright tab in the rear wall"),
        tab_corner_r=re_(3.0, "upper corners of the tab", 0.3),
        tab_seam_w=est(0.3, "fine line round the tab", 0.15),
        ball_opening_dia=re_(21.55, "the lower half of each round opening is in the tab"),
        screw_well_count=photo(
            12, "A_UNDER", "counted: five near the ends and the front slope on each side line and four in the flat", 0
        ),
        screw_well_dia=photo(6.6, "A_UNDER", "dark round wells, 6.2 to 7.0", 0.5),
        foot_step_dia=re_(22.75, "low round step round each foot", 0.2),
        foot_step_h=re_(1.19, "z 2.78 to 3.97", 0.1),
        wall_t=est(2.2, "usual wall", 0.6),
        slope_line=dict(
            pts=EDGE,
            c="drw",
            src="REAR_D+A_UNDER",
            tol=0.3,
            what="slope of the left, right and front side: distance from the outer edge, height above the desk",
        ),
        screw_well_places=dict(
            xy=[[x, y] for x, y, z in WELLS],
            c="photo",
            src="A_UNDER",
            tol=1.0,
            what="middle of all twelve wells on the photo from below laid flat; the two near the front do not mirror each other: the left one stands on the front slope, the right one on the flat",
        ),
    ),
    look=dict(type="chassis"),
    material="ABS (est)",
    colour="#1a1a1c",
    finish="matt black, fine grain",
    detail=[
        "A plate of its own, let into the walls: a fine seam runs round it.",
        "Flat in the middle, sloped up at 19.3 degrees on three sides with a soft bend; the slopes meet in straight hip lines at both front corners.",
        "At the rear it turns up into a tab with rounded corners that carries the lower half of the three light balls.",
        "Twelve round screw wells with black cross-head screws close under the mouth.",
        "Four round feet, each on a low round step. On used unit A one foot has come off and was stuck beside its place: the empty step shows the true one.",
        "No vents.",
    ],
    refs=[
        ("A_UNDER", "real unit: whole underside"),
        ("A_LABEL", "real unit: grain and labels"),
        ("REAR_D", "slopes, tab, feet from behind"),
        ("FRONT_D", "slopes from the front"),
        ("A_REAR1", "real unit: tab and seam"),
        ("SIDE", "sloped lower edge at the right end"),
    ],
    build=[
        "Pull the front outline along the depth and cut it with the side outline.",
        "Add the tab in the rear wall and cut the lower half of the three openings.",
        "Cut the twelve wells.",
    ],
    unknown=["wall thickness", "ribs inside"],
)
P.part(
    "top_plate",
    "Top plate",
    "plate",
    dict(w=d(320.68, "x 2.16 to 322.84"), d=d(180.69, "y 1.49 to 182.18", 0.3), h=est(2.0, "usual wall of a moulded cover", 0.6)),
    dims=dict(corner_r=d(1.99, "corner arc", 0.2), edge_r=d(0.5, "second line at 2.65", 0.15)),
    look=dict(type="plate"),
    material="ABS (est)",
    colour="#222226",
    finish="matt black, very fine grain; white and coral red print",
    detail=[
        "Lies level with the rim; a groove 1.0 mm wide runs round it.",
        "The round wells of the jogs have a sloped edge (91.6 to 87.6 mm).",
    ],
    refs=[
        ("TOP", "outline and every opening"),
        ("FLAT", "straight from above"),
        ("ORTHO", "straight from above, 3000 px"),
        ("ALT", "edge with groove close up"),
        ("A_TOP", "real unit from above, lights off"),
        ("B_TOP", "another real unit from above"),
    ],
    build=["Rounded plate with a 0.5 mm edge.", "Cut one opening for every control from assembly.json."],
    unknown=["true thickness"],
)
P.part(
    "mixer_panel",
    "Gloss panel under the middle knobs",
    "plate",
    dict(
        w=d(34.15, "x 145.42 to 179.57", 0.1),
        d=d(141.87, "y 7.25 to 149.12", 0.1),
        h=est(0.3, "thin let-in panel; its thickness is not seen", 0.2),
        corner_r=d(3.2, "outer line", 0.2),
    ),
    dims=dict(
        border_w=d(0.5, "second line inside the outline: a bevelled edge", 0.1),
        proud=est(0.05, "level with the top plate or a hair above it", 0.05),
    ),
    look=dict(type="plate", style="gloss"),
    material="plastic",
    colour="#060608",
    finish="gloss black, mirrors the knobs; bright line along its bevelled edge",
    refs=[
        ("TOP", "two outlines"),
        ("DETAIL", "gloss surface with mirrored knobs"),
        ("A_MIX", "real unit: the whole panel"),
        ("A_REAR1", "real unit: its rear corner with the bevelled edge", [1080, 380, 1280, 640]),
    ],
    build=["Thin rounded plate level with the top plate, bevel 0.5 mm.", "Gloss black."],
    unknown=["thickness"],
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=re_(19.86, "three feet drawn", 0.15), h=re_(3.97, "desk to the flat bottom; 2.78 of it below the round step", 0.15)),
    dims=dict(edge_r=est(0.4, "soft edge", 0.3)),
    look=dict(type="foot"),
    material="rubber",
    colour="#161616",
    finish="matt",
    detail=["All four are the same, stuck into a low round step of 22.75 mm."],
    refs=[
        ("REAR_D", "foot and step from behind"),
        ("A_UNDER", "real unit: four feet, one empty step"),
        ("REAR", "feet from behind"),
    ],
    build=["Short cylinder with a small edge rounding."],
)
P.part(
    "case_screw",
    "Case screw",
    "screw",
    dict(dia=photo(5.4, "A_UNDER", "dark head that fills the well, 5 to 5.8", 0.5), h=est(2.4, "ISO 7045 M3 head", 0.3)),
    dims=dict(well_dia=photo(6.6, "A_UNDER", "twelve round wells", 0.5)),
    look=dict(type="screw"),
    material="steel, blackened",
    colour="#1c1c1d",
    finish="black, cross recess with bright edges",
    standard="screw_pan_phillips_iso7045",
    refs=[
        ("A_UNDER", "real unit: cross-head screws in the wells", [30, 640, 120, 700]),
        ("REAR", "screw between the phono sockets", [560, 800, 620, 860]),
        ("A_REAR1", "real unit: the same screw behind the sockets"),
    ],
    build=["Pan head with a cross recess."],
    unknown=["thread"],
)
P.part(
    "rating_label",
    "Rating label on the underside",
    "label",
    dict(
        w=photo(54.4, "A_LABEL+A_UNDER", "x 131.6 to 186.0", 0.8),
        d=photo(31.0, "A_LABEL+A_UNDER", "0.571 of its width on the close-up", 0.6),
        h=est(0.12, "usual plastic label", 0.05),
        corner_r=photo(1.6, "A_LABEL", "rounded corners", 0.4),
    ),
    look=dict(type="label"),
    material="plastic film, printed",
    colour="#101011",
    finish="satin black with white print",
    detail=[
        "Its printing is listed line by line in dossier.json under bottom_panel.",
        "Maker word, model logo and address line stay blank.",
    ],
    refs=[("A_LABEL", "real unit: every line"), ("A_UNDER", "real unit: its place", [570, 210, 790, 370])],
    build=["Flat label with rounded corners.", "White print from the list bottom_panel."],
)
P.part(
    "serial_label",
    "Serial number label on the underside",
    "label",
    dict(
        w=photo(56.2, "A_LABEL+A_UNDER", "x 131.2 to 187.4", 0.8),
        d=photo(13.2, "A_LABEL+A_UNDER", "0.234 of its width", 0.5),
        h=est(0.1, "usual paper label", 0.05),
        corner_r=photo(1.6, "A_LABEL", "rounded corners", 0.4),
    ),
    look=dict(type="label"),
    material="paper or film, printed",
    colour="#f0f0ee",
    finish="satin white with black print",
    detail=["Bar code and one line of digits; every unit has its own number, so use a made-up one."],
    refs=[("A_LABEL", "real unit: bars and digits"), ("A_UNDER", "real unit: its place", [580, 305, 790, 365])],
    build=["Flat label with rounded corners.", "Black bars and one line of digits."],
)

# ---- LIGHT BALLS ---------------------------------------------------------------------------------------------------------
BR, OUTB = 10.95, 8.5
BIN = BR - OUTB  # centre of the dome behind the wall
ball = [
    [round(math.sqrt(max(0, BR**2 - (h + BIN) ** 2)), 2), h]
    for h in (-2.45, -1.0, 0.0, 1.5, 3.0, 4.2, 5.4, 6.4, 7.2, 7.8, 8.2, 8.4)
] + [[0.0, 8.5]]
FACETS = [
    [4.30, 7.41, 5.4],
    [7.07, 5.45, 20.4],
    [8.96, 2.96, 5.4],
    [10.06, 0.17, 20.4],
]  # rings of 12 corners: radius, height above the wall, angle of the first corner
P.part(
    "light_ball",
    "Party light: clear dome with facets inside",
    "lens",
    dict(
        dia=d(21.7, "arc of the dome seen from above, radius 10.86; the sister's ball has 10.95", 0.3),
        protrude=d(8.5, "stands out of the rear wall", 0.2),
    ),
    dims=dict(
        hole_dia=re_(21.55, "round opening in the rear wall", 0.15),
        centre_behind_wall=d(2.45, "radius less what stands out", 0.2),
        pitch=re_(31.79, "130.7, 162.5, 194.27", 0.1),
        facets_per_ring=photo(12, "L_BALL", "corners per ring, fitted on the sister unit", 0),
        facet_corners=dict(
            rings=FACETS,
            c="photo",
            src="L_BALL+A_REAR1",
            tol=0.5,
            what="rings of 12 corners, one every 30 degrees: [radius from the axis, height above the wall, angle of the first corner]. Measured on the sister unit's ball, moved 1.2 mm out as this ball stands out further; the pattern of triangles on this unit's photos is the same",
        ),
        shell_t=est(0.4, "the corners lie a little under the smooth dome", 0.3),
    ),
    profile=dict(
        kind="revolve", rz=ball, base="rear wall of the case; negative heights lie inside it", c="drw", src="TOP+REAR_D", tol=0.3
    ),
    look=dict(type="lamp", style="lens faceted clear"),
    material="clear acrylic or polycarbonate (est)",
    colour="#e8eef2",
    finish="clear and glossy: smooth outside, sharp flat facets under it",
    detail=[
        "Smooth round outline; the facets are seen through it: a 12-sided table at the tip, then three rings of 24 triangles.",
        "Switched off the balls look like cut glass, silvery white and grey (two used units).",
        "When lit, each ball shows one white-hot star at its lamp; the facets throw coloured triangles on the desk behind the unit.",
    ],
    light=dict(
        colour="any colour (RGB), changes with the music; on the maker's photo from behind, left to right: green, red, blue",
        where="whole ball, brightest at its lamp",
        rgb=["#2ee06a", "#ff3b5c", "#2f9bff"],
    ),
    refs=[
        ("A_REAR1", "real unit: balls off, every facet", [880, 160, 1100, 340]),
        ("A_REAR2", "real unit: balls off"),
        ("REAR", "three lit balls from behind", [1180, 700, 1820, 860]),
        ("REAR_D", "round openings"),
        ("TOP", "arcs from above"),
        ("L_BALL", "sister unit: facets close up"),
    ],
    build=[
        "Outer skin: sphere of radius 10.95, its centre 2.45 mm inside the wall, smooth.",
        "Inner skin: flat facets through the four rings of corners.",
        "Clear glass shader between both skins, air inside.",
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
        ("REAR", "one bright star in each ball"),
        ("S_REAR", "the same from another picture"),
        ("L_BALL", "sister unit: bright points close up"),
    ],
    build=["Small emissive square on the axis of the ball, behind the wall."],
    unknown=["type of the lamp"],
)

# ---- 4. DECKS AND MIXER --------------------------------------------------------------------------------------------------
TACT = est(0.4, "tact switch under the key", 0.3)
UNLIT = "Switched off the whole key is milky grey blue (about #8f94a3), the field stays black and letters are dim grey: seen on used unit A."


def key(id, name, opening, body, top, field, refs, light, legend, kind="button", style="framed", **kw):
    ow, od = opening
    P.part(
        id,
        name,
        kind,
        dict(
            w=d(body[0], "outer line of the key", 0.12),
            d=d(body[1], "outer line of the key", 0.12),
            h=re_(1.95, "keys stand 1.95 mm above the top face; the front drawing gives the same", 0.12),
            corner_r=d(1.0, "corner of the key", 0.3),
        ),
        dims=dict(
            opening_w=d(ow, "opening in the plate", 0.12),
            opening_d=d(od, "opening in the plate", 0.12),
            opening_corner_r=d(1.5, "corner of the opening", 0.2),
            top_w=d(top[0], "flat top", 0.12),
            top_d=d(top[1], "flat top", 0.12),
            field_w=d(field[0], "black field", 0.1),
            field_d=d(field[1], "black field", 0.1),
        ),
        look=dict(type=kw.pop("type", "button"), style=style, light=light, hole=dict(w=ow, d=od), **kw.pop("look", {})),
        material="milky plastic, printed black on top; hard, not rubber",
        colour=f"{light} edge when lit, #8f94a3 milky when off; #0d0d10 top",
        finish="satin edge, matt black top",
        detail=["The coloured edge shows as a rim of about 0.7 mm round the black field and down all four sides.", legend, UNLIT],
        light=dict(colour=light, where="edge, sides and lettering; the black field stays dark"),
        motion=dict(kind="press", axis="z", travel_mm=TACT),
        refs=refs,
        build=[
            "Rounded box with a 0.5 mm rounded top edge.",
            "Black field on the flat top with the letters left out, so that they glow.",
            "Opening in the plate 0.5 mm larger all round.",
        ],
        **kw,
    )


KR = [
    ("TOP", "plan"),
    ("ALT", "lit, close up: rim and sides", [1180, 1020, 2660, 1420]),
    ("ORTHO", "lit, straight from above"),
    ("A_LEFT", "real unit: keys off, milky sides", [800, 0, 1200, 240]),
    ("REAR_D", "height behind the jog"),
    ("A_DECK", "real unit from above, off"),
]
KEY = dict(opening=(19.26, 14.30), body=(18.27, 13.30), top=(17.28, 12.31), field=(16.80, 11.77), refs=KR)
key(
    "pad",
    "Performance pad",
    light=AMBER,
    legend="The number stands in the rear left corner of the field, 4.0 mm high. Orange on the maker's close-ups, yellow on their three-quarter view: two lit states.",
    kind="pad",
    type="performance_pad",
    style="framed pad_rgb",
    look=dict(photo_color=AMBER),
    **KEY,
)
key(
    "key_mode",
    "PAD MODE key",
    (19.26, 8.34),
    (18.27, 7.34),
    (17.27, 6.36),
    (16.73, 5.96),
    KR,
    MODEL,
    "Mark: four small rounded squares, two by two, together 6.8 x 4.9 mm.",
)
key("key_sync", "SYNC key", light=BLUE, legend="Word SYNC in the middle, 4.7 mm high; violet blue sides.", **KEY)
key("key_cue", "CUE key", light=REDL, legend="Word CUE in the middle, 4.7 mm high.", **KEY)
key("key_play", "PLAY/PAUSE key", light=GREEN, legend="Mark: triangle and two bars, 4.6 mm high.", **KEY)


def round_key(id, name, bevel, opening, dia, top, h, refs, colour, finish, light=None, **kw):
    P.part(
        id,
        name,
        "button",
        dict(dia=d(dia, "outer line of the key", 0.12), h=h),
        dims=dict(
            opening_dia=d(opening, "opening in the plate", 0.12),
            **({"opening_bevel_dia": d(bevel, "outer edge of the round dish round the opening", 0.15)} if bevel else {}),
            top_dia=d(top, "flat top", 0.12),
            **kw.pop("dims", {}),
        ),
        look=dict(type="button", style=kw.pop("style"), hole_dia=opening, **({"light": light} if light else {})),
        colour=colour,
        finish=finish,
        light=dict(colour=light, where="edge and mark; the black disc stays dark") if light else None,
        motion=dict(kind="press", axis="z", travel_mm=TACT),
        refs=refs,
        build=["Low cylinder with a rounded top edge."] + kw.pop("build", []),
        **kw,
    )


RK = lambda what: [
    ("TOP", "plan"),
    ("ORTHO", f"{what} lit, from above"),
    ("DETAIL", "headphone key lit, close up", [1730, 1380, 1900, 1520]),
    ("ALT", "both keys lit, close up"),
    ("A_LEFT", "real unit: scratch key off, milky", [630, 200, 720, 270]),
    ("A_RIGHT", "real unit: both keys off"),
]
for id, name, w in (("key_phones", "Headphone cue key", "headphone key"), ("key_scratch", "SCRATCH key", "scratch key")):
    round_key(
        id,
        name,
        14.30,
        10.92,
        9.93,
        8.94,
        re_(1.95, "as the keys; seen beside the jog", 0.2),
        RK(w),
        f"{REDL} edge when lit, #8f94a3 milky when off; #0d0d10 top",
        "satin edge, matt black disc",
        light=REDL,
        style="round_icon framed",
        material="milky plastic, printed black on top",
        dims=dict(print_disc_dia=d(7.94, "black printed disc", 0.1)),
        detail=[
            "Stands in a shallow round dish.",
            "Black disc of 7.94 mm on the top; the lit rim round it is 1.0 mm wide.",
            UNLIT,
        ],
        build=["Dish of 14.3 mm sloping down to the opening."],
    )
round_key(
    "key_load",
    "LOAD key",
    None,
    8.54,
    7.94,
    6.95,
    est(1.8, "looks as high as the round lit keys", 0.4),
    [("TOP", "plan"), ("DETAIL", "both keys close up", [1410, 660, 1660, 800]), ("ORTHO", "from above"), ("A_MIX", "real unit")],
    "#141416",
    "satin black, white number; not lit",
    style="round_text",
    material="plastic",
)

KZ = [
    [6.62, 0.0],
    [6.55, 3.99],
    [5.54, 6.5],
    [5.2, 19.3],
    [4.95, 19.55],
    [4.36, 19.79],
    [4.21, 19.79],
    [3.87, 19.34],
    [0.0, 19.3],
]
P.part(
    "knob",
    "Rotary knob",
    "knob",
    dict(
        dia=re_(11.09, "body where the flutes start", 0.15),
        skirt_dia=re_(13.24, "foot of the knob", 0.15),
        h=re_(19.79, "top of the cap", 0.1),
        top_dia=d(8.6, "flat top", 0.2),
    ),
    dims=dict(
        opening_dia=d(14.89, "opening in the plate", 0.1),
        foot_h=re_(3.99, "nearly straight foot", 0.1),
        shoulder_h=re_(6.51, "slope between foot and body", 0.1),
        body_dia_top=re_(10.4, "body under the top rounding", 0.2),
        flute_count=d(10, "drawn round the knob", 0),
        flute_pitch_deg=d(32.73, "360 / 11: the pointer takes the eleventh place", 0.3),
        pointer_w=d(0.72, "white line", 0.1),
        top_sunk=drw(0.5, "L_SIDE", "sunk disc in the top; the same knob on the sister unit", 0.2),
    ),
    profile=dict(kind="revolve", rz=KZ, base="top face", c="drw", src="REAR_D+TOP", tol=0.15),
    look=dict(type="knob", style="knob_pointer fluted", cap_color="#1d1d20", body_color="#101012", ribs=11),
    material="plastic",
    colour="#131315",
    finish="satin black; white pointer",
    detail=[
        "Three steps: a straight foot, a slope inwards, then a slightly tapered body.",
        "Ten flutes, narrow at the bottom and wide at the top; the pointer takes the eleventh place. They cut the rounded top edge, so the rim looks scalloped.",
        "White pointer from the middle of the dished top over the rim and down the side.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=d(300, "MIN and MAX ends of the printed ring at -150 and +150", 4),
        start="the drawing shows all at MIN, the photos at 12 o'clock",
    ),
    mount="push fit on a 6 mm shaft (est)",
    refs=[
        ("REAR_D", "side outline of the rear row"),
        ("TOP", "plan with flutes and pointer"),
        ("DETAIL", "nine knobs close up"),
        ("ALT", "knobs from the front left"),
        ("A_MIX", "real unit from above"),
        ("SIDE", "outline from the right end"),
    ],
    build=[
        "Revolve the outline.",
        "Cut ten flutes with leaning cylinders.",
        "Add the white rib 0.72 mm wide over top, rim and side.",
    ],
    unknown=["shaft bore"],
)
BZ = [[9.55, 0.0], [9.5, 4.2], [8.25, 6.5], [7.3, 19.2], [6.6, 19.79], [6.0, 19.79], [5.48, 19.2], [0.0, 19.2]]
P.part(
    "browse_knob",
    "BROWSE knob",
    "encoder",
    dict(
        dia=d(16.5, "body where the flutes start", 0.15),
        skirt_dia=d(19.11, "foot of the knob", 0.15),
        h=re_(19.79, "top of the knob", 0.1),
        top_dia=d(13.1, "flat top", 0.2),
        ring_dia=d(22.75, "outer edge of the printed red ring", 0.15),
    ),
    dims=dict(
        opening_dia=d(20.85, "opening in the plate", 0.12),
        flute_count=d(18, "drawn round the knob", 0),
        flute_pitch_deg=d(20.0, "eighteen equal steps", 0.3),
        foot_h=drw(4.2, "L_SIDE", "nearly straight foot; the same knob on the sister unit", 0.2),
        shoulder_h=drw(6.5, "L_SIDE", "the same knob on the sister unit", 0.2),
    ),
    profile=dict(kind="revolve", rz=BZ, base="top face", c="drw", src="TOP+REAR_D+L_SIDE", tol=0.25),
    look=dict(type="encoder", style="large fluted", cap_color="#1d1d20", body_color="#101012", ribs=18),
    material="plastic",
    colour="#131315",
    finish="satin black, no pointer",
    detail=[
        "The same shape as the small knobs, 1.45 times as wide, with the same dished top.",
        "A coral red ring is printed round its opening.",
    ],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.6, "usual travel of a push encoder", 0.4)),
    refs=[
        ("TOP", "plan with flutes"),
        ("DETAIL", "knob and red ring close up", [1580, 360, 1850, 690]),
        ("REAR", "from behind"),
        ("ORTHO", "from above"),
        ("A_MIX", "real unit"),
        ("SIDE", "outline from the right end"),
    ],
    build=["Revolve the outline.", "Cut 18 flutes with leaning cylinders.", "Sunk disc in the top."],
    unknown=["clicks per turn"],
)
RIM = [[42.65, 0.0], [38.84, 6.95], [38.55, 7.2], [38.3, 7.25], [35.9, 7.25], [35.75, 7.1], [35.75, 6.6], [0.0, 6.6]]
P.part(
    "jog_rim",
    "Jog wheel, silver rim with 22 flats",
    "jog",
    dict(
        dia=d(85.51, "widest line of the wheel seen from above; at the top face the ribs measure 85.3", 0.2),
        top_dia=d(77.1, "edge of the flat top at a rib", 0.2),
        h=re_(7.25, "top of the rim, z 38.03", 0.1),
        recess_dia=d(91.63, "outer edge of the round well", 0.1),
    ),
    dims=dict(
        opening_dia=d(87.56, "well in the plate", 0.1),
        opening_bevel_dia=d(91.63, "outer edge of the sloped rim of the well", 0.1),
        well_depth=est(3.0, "dark gap round the wheel: the floor is not seen", 1.5),
        inner_dia=d(71.99, "edge of the black disc", 0.1),
        rib_count=d(22, "counted", 0),
        rib_pitch_deg=d(16.364, "360 / 22", 0.05),
        first_rib_deg=d(0.0, "one rib points exactly to the rear", 0.3),
        rib_w_top=re_(3.5, "rib between two flats at the top edge", 0.2),
        rib_w_bottom=re_(3.3, "at the top face", 0.2),
        flat_w_top=d(5.52, "flat at its upper edge, corners at radius 38.02", 0.2),
        flat_w_bottom=re_(8.2, "flat at the top face", 0.4),
        flat_r_top=d(37.92, "middle of a flat from the axis at its upper edge", 0.15),
        flat_r_bottom=d(42.1, "at the top face", 0.3),
        side_lean_deg=re_(28.7, "the side leans in: 3.8 mm over 6.95 mm of height", 1.0),
        scoop_depth=d(0.9, "rib over flat at the top edge; it fades to about 0.3 at the bottom", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=RIM,
        base="top face",
        c="drw",
        src="REAR_D+TOP",
        tol=0.2,
        note="outline over the ribs; the last points are the recess for the disc",
    ),
    look=dict(
        type="jog_wheel",
        style="jog_scalloped",
        scallops=22,
        scallop_len_mm=6.9,
        scallop_w_mm=7.0,
        scallop_r_mm=40.0,
        scallop_first_deg=8.2,
        rim_color="#b4b8bd",
        top_color="#0c0c0d",
        top_finish="satin",
        top_ring=dict(inner_dia=72.0, outer_dia=77.1, color="#c4c8cc"),
    ),
    material="plastic",
    colour="#a9adb3",
    finish="silver: flat top satin and bright; the sides frosted and slightly see-through, red key light shines through them",
    detail=[
        "The side is a cone that leans in by 28.7 degrees. 22 wide flats are cut into it, deeper at the top (0.9 mm) than at the bottom (0.3 mm); a narrow rib stays between two flats, with short steep walls on both sides.",
        "Seen from above the flats make the outer edge of the silver top ring look scalloped.",
        "The top is a flat silver ring 2.5 mm wide round the black disc.",
        "It stands in a round well with a sloped edge.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch_press_mm=est(0.3, "touch top", 0.3)),
    refs=[
        ("ALT", "left rim close up: flats, ribs, frosted side", [350, 700, 1250, 1100]),
        ("DETAIL", "right rim close up", [1950, 950, 3000, 1800]),
        ("TOP", "plan with 22 ribs"),
        ("REAR_D", "side view with leaning ribs"),
        ("FRONT_D", "side view from the front"),
        ("A_LEFT", "real unit: rim close up"),
        ("A_RIGHT", "real unit: rim close up"),
    ],
    build=[
        "Revolve the outline over the ribs.",
        "Cut 22 flats, 8.2 degrees beside each rib, with steep side walls (see solids).",
        "Recess for the disc.",
    ],
    unknown=["depth of the well", "what the wheel looks like below the top face"],
)
GROOVES = [float(T.F[f"F{n}"]["w"]) / 2 for n in range(7793, 7889)] if False else None
P.part(
    "jog_disc",
    "Jog wheel, black disc with record grooves",
    "jog",
    dict(dia=d(71.2, "edge of the disc", 0.1), h=est(0.8, "thin disc let into the rim", 0.4)),
    dims=dict(
        groove_r0=d(19.7, "innermost groove"),
        groove_r1=d(34.95, "outermost groove"),
        groove_pairs=d(24, "pairs of circles, about 0.6 mm apart", 1),
        groove_pitch=d(0.63, "pair to pair", 0.08),
        emblem_zone_dia=d(35.9, "field of the emblem", 0.2),
        emblem_h=photo(0.8, "ALT", "side wall of the raised emblem on the close-up, 24 degrees above the panel", 0.25),
        below_rim=photo(0.6, "ALT+REAR_D", "disc below the silver ring: the emblem tops out at z 38.2 and is 0.8 high", 0.3),
    ),
    look=dict(type="jog_plate", centre_print=dict(logo_dia=35.9, line_mm=0.25)),
    material="plastic",
    colour="#0c0c0d",
    finish="satin black with fine round grooves that shine like a record",
    printed=["Emblem zone 35.9 mm wide: the maker's emblem stands there as a raised silver piece of 0.8 mm. Leave it blank."],
    detail=["Fine ring grooves from radius 19.7 to 34.95, like a record.", "The middle field of 35.9 mm is smooth."],
    refs=[
        ("TOP", "every groove"),
        ("ALT", "grooves close up", [500, 740, 1120, 1000]),
        ("DETAIL", "grooves close up", [2050, 980, 2850, 1650]),
        ("A_RIGHT", "real unit: shine on the grooves"),
    ],
    build=["Flat disc.", "Grooves as a normal map or thin turned rings."],
    unknown=["depth of the grooves"],
)
P.part(
    "led_window",
    "Pad mode lamp window",
    "led",
    dict(w=d(5.06, "glass", 0.1), d=d(2.04, "glass", 0.1), h=est(1.65, "light pipe: only its top can be seen", 0.8)),
    dims=dict(
        opening_w=d(5.26, "opening in the plate", 0.1),
        opening_d=d(2.19, "opening in the plate", 0.1),
        sunk=photo(0.3, "ALT", "looks a little sunk", 0.2),
    ),
    look=dict(type="led", style="lens"),
    material="amber plastic",
    colour="#5a2c14 off, #ff9a1c lit",
    finish="slightly see-through; off: brown; lit: yellow orange",
    light=dict(
        colour="#ff9a1c",
        where="whole window; one of the three is lit, all three stand for four modes: none lit but EFFECT line is a guess",
    ),
    refs=[
        ("TOP", "six windows"),
        ("ALT", "one lit, two off, close up", [1390, 1090, 1480, 1150]),
        ("ORTHO", "one lit, two off, from above"),
        ("A_RIGHT", "real unit: off, brown", [420, 180, 480, 250]),
    ],
    build=["Small bar 0.3 mm below the top face in a sharp-edged opening."],
)
PN = [
    [-8.97, 0.98],
    [-8.97, 2.9],
    [-8.55, 3.2],
    [-7.2, 3.5],
    [-6.0, 4.0],
    [-4.9, 4.75],
    [-3.95, 5.8],
    [-3.25, 7.1],
    [-2.65, 8.9],
    [-2.3, 10.4],
    [-1.95, 11.2],
    [-1.3, 11.75],
    [-0.7, 11.9],
]
P.part(
    "pitch_cap",
    "Pitch fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(16.88, "x 297.02 to 313.89", 0.12),
            d=d(17.94, "y 134.49 to 152.43", 0.12),
            h=re_(11.90, "top of the ridge, z 42.68", 0.12),
            color="#1a1a1c",
            finish="satin",
            shape="fin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=re_(0.98, "lower edge of the cap, z 31.76", 0.12),
        lip_h=re_(3.0, "outer edge of both wings, z 33.8", 0.15),
        ridge_d=d(3.35, "y 140.8 to 146.1 over the roundings, flat part 142.3 to 144.66", 0.4),
        ridge_w=re_(14.8, "flat length of the ridge", 0.15),
        line_w=d(14.49, "white line along the ridge", 0.12),
        line_d=d(0.99, "y 142.97 to 143.96", 0.1),
        stem_d=est(4.0, "stem in the slot", 1.0),
    ),
    profile=dict(
        kind="side outline, pulled along x",
        narrow=PN + [[-a, h] for a, h in reversed(PN)],
        wide=[
            [-8.44, 0.98],
            [-8.3, 3.1],
            [-7.94, 10.6],
            [-7.6, 11.6],
            [-7.3, 11.9],
            [7.3, 11.9],
            [7.6, 11.6],
            [7.94, 10.6],
            [8.3, 3.1],
            [8.44, 0.98],
        ],
        base="top face; narrow = y from the middle and height, wide = x from the middle and height",
        c="drw+photo",
        src="REAR_D+TOP+A_LEFT+A_RIGHT",
        tol=0.4,
        note="wide outline from the rear drawing; the hollow of the wings from both end photos of a used unit, its places in y from the top drawing",
    ),
    look=dict(type="pitch_fader"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black, white line on the ridge",
    detail=[
        "A thin ridge in the middle with two hollow wings that sweep down to low lips.",
        "White line 1.0 mm wide along the ridge.",
    ],
    motion=dict(kind="slide", axis="y", travel_mm=d(44.45, "first to last line of the scale", 0.3)),
    refs=[
        ("REAR_D", "outline from behind"),
        ("TOP", "plan"),
        ("ALT", "cap close up", [550, 1140, 800, 1330]),
        ("A_LEFT", "real unit: outline from the left end", [880, 130, 1030, 270]),
        ("A_RIGHT", "real unit: outline from the right end"),
        ("ORTHO", "from above"),
    ],
    build=["Pull the side outline along x, taper the ends to the wide outline.", "White line on the ridge."],
    unknown=["underside"],
)
FN = [
    [-4.46, 0.98],
    [-3.2, 14.1],
    [-3.05, 14.9],
    [-2.4, 15.6],
    [-1.5, 15.87],
    [1.5, 15.87],
    [2.4, 15.6],
    [3.05, 14.9],
    [3.2, 14.1],
    [4.46, 0.98],
]
FW = [[-9.93, 0.98], [-9.66, 14.08], [-9.62, 15.5], [-9.3, 15.87], [9.3, 15.87], [9.62, 15.5], [9.66, 14.08], [9.93, 0.98]]
P.part(
    "fader_cap",
    "Channel and crossfader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=d(19.86, "x 120.80 to 140.66", 0.12),
            d=d(8.93, "y 116.26 to 125.19", 0.12),
            h=re_(15.87, "top of the caps, z 46.65; it fits the solved close-up within 0.5", 0.5),
            color="#1a1a1c",
            finish="satin",
            line=True,
            line_color=WHITE,
        )
    ),
    dims=dict(
        base_above_panel=re_(0.98, "lower edge of the caps", 0.15),
        end_slot_len=d(5.0, "open slot in the top at each end, inner end round", 0.3),
        end_slot_w=d(1.93, "slot width at the top", 0.2),
        end_slot_depth=photo(1.3, "L_CAPS+DETAIL", "white floor below the top, measured on the sister's cap", 0.4),
        top_d=est(6.1, "just under the rounding, as the sister's cap", 0.4),
    ),
    profile=dict(
        kind="two outlines",
        narrow=FN,
        wide=FW,
        base="top face; narrow = across the short side, wide = along the long side",
        c="drw",
        src="REAR_D+TOP+L_SIDE",
        tol=0.4,
        note="wide outline from the rear drawing; taper of the short side from the sister's side drawing",
    ),
    look=dict(type="channel_fader"),
    material="plastic",
    colour="#1a1a1c",
    finish="satin black, white marks at both ends",
    detail=[
        "Wedge: 8.9 mm deep at the bottom, about 6 mm at the top, with rounded long edges.",
        "At each end an open slot of 5 mm with a round inner end; its floor is white and runs down the end face as a white line of 0.7 mm.",
        "All three caps are the same piece; the one on the crossfader is turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=d(44.58, "first to last line of the channel scale", 0.3)),
    refs=[
        ("REAR_D", "outline from behind"),
        ("TOP", "plan of all three"),
        ("DETAIL", "channel cap close up", [1230, 1140, 1520, 1440]),
        ("ALT", "cap from the left"),
        ("A_MIX", "real unit from above"),
        ("A_FRONT1", "real unit: caps from the front", [900, 60, 1280, 270]),
        ("L_CAPS", "sister unit: the same cap close up"),
    ],
    build=[
        "Loft from the base to the top.",
        "Round the long top edges 1.6 mm.",
        "Cut the two end slots, floor white, white line down both end faces.",
    ],
    unknown=["underside and stem"],
)

# ---- REAR AND FRONT PARTS ------------------------------------------------------------------------------------------------
P.part(
    "rca",
    "Phono socket",
    "socket",
    dict(dia=re_(8.24, "sleeve", 0.1), protrude=d(5.06, "out of the rear wall", 0.2)),
    dims=dict(
        wall_opening_dia=re_(10.43, "round opening in the wall", 0.1),
        collar_dia=re_(9.93, "black collar round the sleeve", 0.1),
        insulator_dia=re_(6.65, "inner edge of the sleeve", 0.1),
        insert_dia=re_(5.36, "coloured insert", 0.1),
        hole_dia=re_(3.38, "hole for the pin", 0.1),
        pitch=re_(13.9, "289.63 and 303.53", 0.1),
    ),
    look=dict(type="socket", style="rca_white"),
    material="gold-coloured metal sleeve, plastic insert",
    colour="#c9a866 sleeve; insert red (R) and white (L)",
    finish="polished pale gold; tarnished on the used unit",
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    refs=[
        ("REAR_D", "six circles each"),
        ("A_REAR1", "real unit close up", [110, 210, 310, 300]),
        ("REAR", "both from behind", [490, 740, 670, 850]),
        ("TOP", "how far they stand out"),
        ("SIDE", "from the right end"),
    ],
    build=["Tube with a coloured ring insert and a pin hole; black collar in the wall."],
)
P.part(
    "jack_3_5",
    "3.5 mm headphone jack",
    "socket",
    dict(dia=fr_(5.96, "round nose", 0.1), recess=est(0.2, "nearly flush with the wall", 0.2)),
    dims=dict(wall_opening_dia=fr_(6.36, "opening in the wall", 0.1), hole_dia=fr_(3.58, "hole of the jack", 0.1)),
    look=dict(type="socket", style="jack_3_5"),
    material="metal ring, dark inside",
    colour="#c8b98a",
    finish="bright brass-coloured ring",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("FRONT_D", "three circles"),
        ("A_FRONT2", "real unit close up", [440, 300, 620, 380]),
        ("FRONT", "in the front wall", [1830, 1610, 2060, 1690]),
        ("S_HERO", "from the front"),
    ],
    build=["Round hole in the wall, bright ring in it, dark hole in that."],
)
P.part(
    "key_light",
    "Party light mode button",
    "button",
    dict(dia=re_(3.57, "button", 0.1), protrude=d(1.29, "out of the rear wall", 0.15)),
    dims=dict(wall_opening_dia=re_(3.97, "opening in the wall", 0.1)),
    look=dict(type="button", style="rubber unlit"),
    material="black plastic",
    colour="#161618",
    finish="satin black",
    motion=dict(kind="press", axis="y", travel_mm=TACT),
    refs=[("REAR_D", "two circles"), ("A_REAR1", "real unit close up", [590, 190, 680, 310]), ("REAR", "button in its oval")],
    build=["Small cylinder with a rounded edge."],
)
P.part(
    "cable_boot",
    "Cable boot with the fixed USB cable",
    "cable",
    dict(
        dia=re_(11.9, "flange at the wall, x 27.4 to 39.35", 0.4),
        h=photo(24.0, "A_REAR2+B_LEFT", "length of the ribbed boot, 22 to 26", 3),
    ),
    dims=dict(
        end_dia=photo(6.5, "A_REAR2", "thin end of the boot", 1),
        cable_dia=photo(4.4, "A_REAR2", "black round cable beside the 12 mm wide USB plug", 0.6),
        rib_count=photo(6, "A_REAR2+SIDE", "ribs with gaps", 1),
        cable_len=est(1200, "usual length; the whole cable is only seen bundled", 400),
    ),
    look=dict(type="cable"),
    material="soft PVC",
    colour="#111112",
    finish="satin black",
    detail=[
        "Ribbed boot moulded round the cable, bends down by its own weight.",
        "The cable is fixed: it ends in a black type A plug with a metal shell and a ribbed grip.",
    ],
    refs=[
        ("A_REAR2", "real unit: boot and plug close up"),
        ("A_CABLE", "real unit: whole cable bundled"),
        ("REAR_D", "boot from behind"),
        ("REAR", "boot and cable"),
        ("SIDE", "boot from the right end"),
        ("B_LEFT", "real unit: boot from the left end"),
    ],
    build=["Tapered cylinder with six cut rings.", "Tube of 4.4 mm along a loose curve."],
    unknown=["length of the cable"],
)
P.part(
    "usb_plug",
    "USB type A plug on the fixed cable",
    "cable",
    dict(
        w=est(12.0, "USB type A shell by its norm", 0.1),
        d=photo(52.0, "A_REAR2", "shell and grip, 4.3 times the shell width", 4),
        h=est(8.0, "grip", 1.0),
    ),
    dims=dict(
        shell_w=est(12.0, "norm", 0.1),
        shell_h=est(4.5, "norm", 0.1),
        shell_len=photo(14.0, "A_REAR2", "free part of the shell; the grip hides the rest", 2),
        grip_w=photo(17.5, "A_REAR2", "1.45 times the shell", 1.5),
    ),
    look=dict(type="cable"),
    material="metal shell, black PVC grip",
    colour="#111112",
    finish="satin black grip with a sunk field, bright shell",
    refs=[
        ("A_REAR2", "real unit close up", [680, 190, 940, 560]),
        ("A_CABLE", "real unit"),
        ("A_TOP", "real unit: cable behind the unit"),
    ],
    build=["Box 17.5 x 8 with rounded corners, shell 12.0 x 4.5."],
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


def openings():
    rear, front = dict(axis=[0, -1, 0], cut=True), dict(axis=[0, 1, 0], cut=True)
    at = lambda x, y, z: [r2(x - CX), y, z]
    return (
        [dict(cyl=[21.55, 12], at=at(x, r2(7 - CY), 16.6), **rear) for _, x in BALLS]
        + [dict(cyl=[10.43, 12], at=at(x, r2(7 - CY), 16.57), **rear) for x in (289.63, 303.53)]
        + [
            dict(cyl=[3.97, 12], at=at(238.97, r2(7 - CY), 18.86), **rear),
            dict(cyl=[10.5, 12], at=at(33.4, r2(7 - CY), 15.6), **rear),
            dict(cyl=[6.36, 12], at=at(207.02, r2(CY - 7), 23.12), **front),
        ]
    )


TAB = [[113.9, 0], [113.9, 13.6], [114.8, 15.7], [116.9, 16.6], [208.1, 16.6], [210.2, 15.7], [211.1, 13.6], [211.1, 0]]
TABC = [[r2(x - CX), z] for x, z in TAB]
shape(
    "case_frame",
    dict(inset=[[0.05, 11.0], [0.0, 11.5], [0.65, 30.28], [0.8, 30.63], [1.15, 30.78]], w=325.0, d=184.34, r=3.0),
    dict(box=[r2(325 - 2 * WALL), r2(184.34 - 2 * WALL), 30], r=2.0, at=[0, 0, 5], cut=True),
    [
        dict(
            xy=[[r2(a), r2(b)] for a, b in ((-160.9, -91.0), (160.9, -91.0), (160.9, 91.0), (-160.9, 91.0))],
            holes=[[[-158.3, -88.4], [158.3, -88.4], [158.3, 88.4], [-158.3, 88.4]]],
            h=1.2,
            at=[0, 0, 28.7],
        )
    ],  # shelf under the groove and the plate
    dict(
        box=[325, 2.2, 7.5],
        r=0.4,
        at=[0, r2(1.1 - CY), 4.0],
        within=dict(
            pts=[
                [r2(x - CX), z]
                for x, z in [(0.3, 12)]
                + [(q[0], q[1] + 0.02) for q in EDGE]
                + [(325 - q[0], q[1] + 0.02) for q in reversed(EDGE)]
                + [(324.7, 12)]
            ],
            d=400,
        ),
    ),
    dict(pts=[[x, z + 0.3 if 1 < z else z] for x, z in TABC], d=8, at=[0, r2(1.0 - CY), 0], cut=True),
    openings(),
    solids_note="walls of 2.2 mm (estimate) with the leaning outside; under the groove runs a shelf that carries the top plate (estimate); at the rear the wall goes down to the flat bottom",
)
OUTX = [[-162.23, 13.0]] + [[r2(x - CX), z] for x, z in EDGE] + [[r2(CX - x), z] for x, z in reversed(EDGE)] + [[162.23, 13.0]]
SIDEY = [[r2(2.3 - CY), 13.0], [r2(2.3 - CY), 3.97]] + [[r2(CY - x), z] for x, z in reversed(EDGE)] + [[r2(CY - 0.27), 13.0]]
up = lambda L, t: [[x * (1 - 0.0) - (t if x > 0 else -t) * 0.6 if abs(x) > 60 else x, z + t] for x, z in L]
FEET = (("rear_left", 48.3, 21.6), ("rear_right", 276.7, 21.6), ("front_left", 48.3, 147.4), ("front_right", 276.7, 147.4))
shape(
    "bottom_plate",
    dict(pts=OUTX, d=200, within=[dict(pts=SIDEY, d=340, turn=90), dict(inset=[[0, 0], [0, 11.0]], w=324.2, d=183.6, r=2.7)]),
    dict(pts=[[r2(a), r2(b)] for a, b in up(OUTX, WALL)], d=100, at=[0, -37.0, 0], cut=True),
    dict(inset=[[r2(e + 1.03), r2(z + WALL)] for e, z in reversed(EDGE)] + [[1.3, 20.0]], w=324.46, d=183.8, r=2.7, cut=True),
    dict(pts=TABC, d=2.2, at=[0, r2(1.1 - CY), 0]),
    dict(pts=[[-49, 0], [49, 0], [49, 3.97], [-49, 3.97]], d=5, at=[0, r2(1.1 - CY), 0], cut=True),
    openings()[:3],
    [dict(cyl=[6.6, 14], at=[r2(x - CX), r2(y - CY, 3), 0], cut=True) for x, y, z in WELLS],
    [
        dict(
            rz=[
                [3.3, r2(z + 1.6)],
                [4.6, r2(z + 1.6)],
                [4.6, 14],
                [0, 14],
                [0, r2(z + 4.0)],
                [3.3, r2(z + 4.0)],
                [3.3, r2(z + 1.6)],
            ],
            at=[r2(x - CX), r2(y - CY, 3), 0],
        )
        for x, y, z in WELLS
    ],
    [
        dict(rz=[[9.95, 2.78], [11.37, 2.78], [11.37, 4.5], [9.95, 4.5], [9.95, 2.78]], at=[r2(x - CX), r2(y - CY, 3), 0])
        for _, x, y in FEET
    ],
    solids_note="plate with the estimated wall of 2.2 mm, sloped on three sides, the tab in the rear wall, twelve wells and the four round steps",
)
shape("foot", dict(rz=[[0, 0], [9.5, 0], [9.93, 0.4], [9.93, 3.97], [0, 3.97]]), base="desk")
shape(
    "case_screw",
    dict(rz=[[0, 0], [2.7, 0], [2.7, 0.9], [2.45, 1.5], [1.9, 2.0], [1.1, 2.3], [0, 2.4]]),
    [dict(box=[3.0, 0.7, 1.4], at=[0, 0, 1.2], turn=t, cut=True) for t in (0, 90)],
    base="underside of the head; its width is seen on a photo, its height is the norm",
)
for id, w, dd, r, t in (("rating_label", 54.4, 31.0, 1.6, 0.12), ("serial_label", 56.2, 13.2, 1.6, 0.1)):
    shape(id, dict(box=[w, dd, t], r=r), base="flat bottom; the printing is in dossier.json, bottom_panel")

# light ball: a clear dome and, on its inner side, 73 flat facets: a table with 12 sides and three rings of 24 triangles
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
    solids_note="first the smooth dome, then the flat table, then the 72 triangles as plates of 0.1 mm whose outer faces meet in the corners of facet_corners",
)
shape(
    "ball_led",
    dict(inset=[[0, 0], [0, 1.4], [0.2, 1.6]], w=5.0, d=5.0, r=0.3),
    dict(cyl=[3.6, 0.1], at=[0, 0, 1.55], colour="#ffffff", glow=1.0),
    base="back of the lamp; estimate",
)

# keys and knobs reach 1.5 mm below the top face, so that no gap shows under them (that part is hidden, not measured)
GLOW = 0.8
for id in ("pad", "key_mode", "key_sync", "key_cue", "key_play"):
    q = P.parts[id]
    w, dd, tw, fw, fd = (
        float(v) for v in (q["size"]["w"], q["size"]["d"], q["dims"]["top_w"], q["dims"]["field_w"], q["dims"]["field_d"])
    )
    b, t = r2((w - tw) / 2), 1.95
    shape(
        id,
        dict(
            inset=[[0, -1.5], [0, r2(t - b)], [r2(0.29 * b), r2(t - 0.29 * b)], [b, t]],
            w=r2(w),
            d=r2(dd),
            r=1.0,
            colour=q["light"]["colour"],
            glow=GLOW,
        ),
        dict(box=[r2(fw), r2(fd), 0.04], r=0.5, at=[0, 0, r2(t - 0.03)], colour="#0d0d10"),
        base="top face; z -1.5 to 0 stands in the opening and is not measured",
    )
for id in ("key_load", "key_phones", "key_scratch"):
    q = P.parts[id]
    ro, rt, top = float(q["size"]["dia"]) / 2, float(q["dims"]["top_dia"]) / 2, float(q["size"]["h"])
    b, lit = r2(ro - rt), q["light"]
    rz = (
        [[0, -1.5], [r2(ro), -1.5]]
        + [[r2(ro - b + b * cs(t)[0]), r2(top - b + b * cs(t)[1])] for t in (0, 22.5, 45, 67.5)]
        + [[r2(rt), top], [0, top]]
    )
    shape(
        id,
        dict(rz=rz, **(dict(colour=lit["colour"], glow=GLOW) if lit else {})),
        [dict(cyl=[7.94, 0.04], at=[0, 0, r2(top - 0.03)], colour="#0d0d10")] if lit else [],
        base="top face; z -1.5 to 0 stands in the opening and is not measured",
    )


def flutes(angles, z, *cutters, high=14.0):
    """round grooves cut by leaning cylinders; cutters = (radius of the groove floor at the lower end, at the upper end, radius of the cylinder): a slim deep one and a wide shallow one that softens its edges"""
    out = []
    for r_low, r_high, R in cutters:
        lean = (r_low - r_high) / high
        out += [
            dict(
                cyl=[r2(2 * R, 3), r2(high * math.hypot(1, lean), 3)],
                at=[r2((r_low + R) * cs(a)[0], 3), r2((r_low + R) * cs(a)[1], 3), z],
                axis=[r2(-lean * cs(a)[0], 4), r2(-lean * cs(a)[1], 4), 1],
                cut=True,
            )
            for a in angles
        ]
    return out


POINTER = [
    [0, 19.72],
    [3.45, 19.72],
    [3.75, 19.84],
    [4.0, 19.92],
    [4.3, 19.94],
    [4.7, 19.93],
    [5.0, 19.87],
    [5.25, 19.76],
    [5.44, 19.5],
    [5.6, 19.1],
    [5.72, 18.5],
    [5.86, 8.0],
    [5.95, 6.75],
    [6.5, 5.1],
    [6.76, 4.3],
    [6.8, 3.9],
    [6.8, 0],
    [6.3, 0],
    [6.2, 4.0],
    [5.2, 6.5],
    [4.8, 19.0],
    [0, 19.0],
]
shape(
    "knob",
    dict(rz=[[0, -1.5], [6.62, -1.5]] + KZ),
    flutes([-90 + 360 / 11 * k for k in range(1, 11)], 6.6, (5.54, 4.73, 1.07), (5.54, 4.93, 2.3)),
    dict(pts=POINTER, d=0.72, turn=-90, colour=WHITE),
    solids_note="the pointer stands at 12 o'clock (toward the rear); z -1.5 to 0 stands in the opening and is not measured",
)
shape(
    "browse_knob",
    dict(rz=[[0, -1.5], [9.55, -1.5]] + BZ),
    flutes([10 + 20 * k for k in range(18)], 6.55, (8.25, 6.94, 1.055), (8.25, 7.10, 2.4)),
    solids_note="z -1.5 to 0 stands in the opening and is not measured",
)


def flats():
    """22 cutters: a plate 3 mm thick whose inner face is the flat of the rim, narrower at the top"""
    (r0, z0), (r1, z1) = (42.1, 0.0), (37.92, 6.95)
    n = math.hypot(r1 - r0, z1 - z0)
    ur, uz = (r1 - r0) / n, (z1 - z0) / n  # up the slope
    nr, nz = uz, -ur  # out of the slope
    for k in range(22):
        c, s = cs(-90 + 360 / 44 + 360 / 22 * k)
        o = (r0 + nr * 1.5, z0 + nz * 1.5)
        yield dict(
            pts=[[-4.85, -2.6], [4.85, -2.6], [3.3, r2(n)], [3.0, r2(n + 3)], [-3.0, r2(n + 3)], [-3.3, r2(n)]],
            d=3.0,
            at=[r2(o[0] * c, 3), r2(o[0] * s, 3), r2(o[1], 3)],
            axis=[r2(ur * c, 4), r2(ur * s, 4), r2(uz, 4)],
            cut=True,
        )


shape(
    "jog_rim",
    dict(rz=[[0, -2.0], [43.3, -2.0]] + RIM),
    list(flats()),
    solids_note="one turned cone and 22 flat cuts, one 8.18 degrees beside each rib; their side walls lean a little on the real wheel. z -2 to 0 stands in the well and is not measured",
)
CIRC = sorted(
    {r2(float(q["w"]) / 2) for k, q in T.F.items() if 7793 <= int(k[1:]) <= 7888 and q["kind"] == "circle" and q["x1"] < 112}
)
shape(
    "jog_disc",
    dict(
        rz=[[0, 0], [35.6, 0], [35.6, 0.5]]
        + [p for a in reversed(CIRC[::4]) for p in ([a + 0.35, 0.5], [a + 0.12, 0.38], [a - 0.12, 0.38], [a - 0.35, 0.5])]
        + [[0, 0.5]]
    ),
    base="recess of the rim; the drawn grooves lie closer, here every second one is cut",
    solids_note="cut 0.12 mm deep (estimate) so that the light plays on them",
)
shape("led_window", dict(box=[5.06, 2.04, 1.65], r=0.1), base="2 mm below the top face")
q = P.parts["pitch_cap"]["profile"]
shape(
    "pitch_cap",
    dict(pts=q["narrow"], d=24, turn=90, within=dict(pts=q["wide"], d=24)),
    dict(box=[14.49, 0.99, 0.1], at=[0, 0, 11.86], colour=WHITE),
    dict(box=[2.0, 4.0, 6.0], at=[0, 0, -4.4], colour="#0e0e0f"),
    solids_note="cap, white line, stem in the slot (stem is an estimate)",
)
q = P.parts["fader_cap"]["profile"]
END = lambda s, L: [[s * x, z] for x, z in L]
shape(
    "fader_cap",
    dict(pts=q["wide"], d=14, within=dict(pts=q["narrow"], d=30, turn=90)),
    [
        dict(inset=[[0.235, 14.57], [0, 15.77], [-0.12, 15.89], [-0.12, 18]], w=6.0, d=1.93, r=0.96, at=[s * 7.9, 0, 0], cut=True)
        for s in (-1, 1)
    ],
    [dict(pts=END(s, [[9.8, 0.5], [11, 0.5], [11, 14.8], [9.52, 14.8]]), d=0.8, cut=True) for s in (-1, 1)],
    [
        dict(
            xy=[
                [r2(s * x), y]
                for x, y in [[5.785 - 0.75 * cs(t)[1], r2(0.75 * cs(t)[0])] for t in range(0, 181, 20)]
                + [[8.9, -0.75], [9.5, -0.35], [9.5, 0.35], [8.9, 0.75]]
            ],
            h=0.1,
            at=[0, 0, 14.52],
            colour=WHITE,
        )
        for s in (-1, 1)
    ],
    [dict(pts=END(s, [[9.45, 1.4], [9.87, 1.4], [9.62, 14.6], [9.25, 14.6]]), d=0.7, colour=WHITE) for s in (-1, 1)],
    dict(box=[2.0, 4.0, 6.0], at=[0, 0, -4.4], colour="#0e0e0f"),
    solids_note="cap, slots in both ends of the top, white floors and lines, stem in the slot (the stem is an estimate)",
)
DARK = "#0a0a0b"
shape(
    "rca",
    dict(rz=[[4.2, -3], [4.96, -3], [4.96, 0.3], [4.2, 0.3], [4.2, -3]], colour="#121214"),
    dict(
        rz=[[3.32, -3], [4.12, -3], [4.12, 4.9], [3.98, 5.06], [3.45, 5.06], [3.32, 4.9], [3.32, -3]],
        colour="#c9a866",
        metal=True,
    ),
    dict(rz=[[1.69, -3], [3.32, -3], [3.32, 4.3], [2.68, 4.5], [1.69, 4.5], [1.69, -3]]),
    dict(cyl=[3.38, 0.2], at=[0, 0, -3], colour=DARK),
    base="outer face of the wall",
)
shape(
    "jack_3_5",
    dict(rz=[[1.79, -10], [2.98, -10], [2.98, -0.3], [2.85, -0.2], [1.9, -0.2], [1.79, -0.3], [1.79, -10]], metal=True),
    dict(cyl=[3.58, 0.2], at=[0, 0, -10], colour="#050505"),
    base="outer face of the wall",
)
shape("key_light", dict(rz=[[0, -2.6], [1.785, -2.6], [1.785, 0.95], [1.45, 1.29], [0, 1.29]]), base="outer face of the wall")
BOOT = [[0, -2], [5.2, -2], [5.2, 0], [5.95, 0], [5.95, 2.6]]
for k in range(6):
    a, z = 5.6 - 0.36 * k, 3.4 + 3.4 * k
    BOOT += [[a - 1.3, z - 0.75], [a - 1.3, z], [a, z], [a - 0.15, z + 2.6]]
BOOT += [[2.6, 24.0], [2.2, 24.0], [0, 24.0]]
shape(
    "cable_boot",
    dict(rz=[[r2(a), r2(b)] for a, b in BOOT]),
    dict(path=[[0, 0, 22], [0, 1, 30], [0, 8, 40], [2, 11.9, 55], [10, 13.3, 80], [40, 13.3, 110], [80, 13.3, 118]], dia=4.4),
    base="outer face of the rear wall; x right and y down as seen from behind",
    solids_note="boot drawn straight, then a short piece of the loose cable down to the desk (the course of the cable is free)",
)
shape(
    "usb_plug",
    dict(inset=[[1.0, 0], [0, 1.0], [0, 7.0], [1.0, 8.0]], w=17.5, d=28, r=3, at=[0, 5, 0]),
    dict(inset=[[0.5, 0.5], [0, 1.0], [0, 6.5], [0.5, 7.0]], w=10, d=10, r=2, at=[0, 21, 0]),
    dict(box=[12.0, 14, 4.5], r=0.3, at=[0, -16, 1.75], metal=True, colour="#c9cacc"),
    [dict(box=[2.2, 2.4, 0.2], at=[x, -18, 6.15], colour="#111111") for x in (-2.6, 2.6)],
    base="desk",
)

# ---- 6. PLACES -----------------------------------------------------------------------------------------------------------
P.place("bottom_plate", "body", CX, CY, 0, note="its outlines count from the desk: put their z = 0 on the desk")
P.place("case_frame", "frame", CX, CY, 0, note="heights count from the desk")
P.place(
    "top_plate",
    "top_plate",
    CX,
    r2((1.49 + 182.18) / 2, 3),
    est(28.78, "top face less the estimated thickness of 2.0", 0.6),
    parent="frame",
)
P.place(
    "mixer_panel",
    "mixer_panel",
    d(162.495, "middle", 0.05),
    d(78.185, "middle", 0.05),
    est(30.53, "0.05 above the top face less its thickness", 0.2),
    parent="top_plate",
)
for n, x, y in FEET:
    P.place(
        "foot",
        f"foot_{n}",
        re_(x, "middle of the foot; the front drawing agrees", 0.3),
        photo(y, "A_UNDER", "middle of the foot or of its empty step on the photo from below laid flat", 1.0),
        0,
        parent="body",
    )
NAMES = (
    "end_left_rear",
    "end_left_middle",
    "end_left_front",
    "end_right_rear",
    "end_right_middle",
    "end_right_front",
    "rear_left",
    "rear_right",
    "middle_left",
    "middle_right",
    "front_left",
    "front_right",
)
for n, (x, y, z) in zip(NAMES, WELLS):
    P.place(
        "case_screw",
        f"screw_{n}",
        photo(x, "A_UNDER", "middle of the well on the photo from below", 1.0),
        photo(y, "A_UNDER", "middle of the well", 1.0),
        est(z + 4.0, "head a little below the mouth of the well", 1.5),
        parent="body",
        face="bottom",
    )
P.place(
    "case_screw",
    "screw_rear_wall",
    photo(296.0, "REAR+A_REAR1", "between the two phono sockets", 0.7),
    est(0.6, "head sunk in the wall by about half", 0.8),
    photo(12.2, "REAR", "4.4 mm below the middle of the sockets", 0.8),
    parent="frame",
    face="rear",
)
P.place(
    "rating_label",
    "rating_label",
    photo((LX0 + LX1) / 2, "A_UNDER", "middle of the label", 0.8),
    photo((LY0 + LY1) / 2, "A_UNDER", "middle of the label", 0.8),
    re_(3.97, "flat bottom"),
    parent="body",
    face="bottom",
    note="read with the rear edge of the unit on top",
)
P.place(
    "serial_label",
    "serial_label",
    photo((SX0 + SX1) / 2, "A_UNDER", "middle of the label", 0.8),
    photo((SY0 + SY1) / 2, "A_UNDER", "middle of the label", 0.8),
    re_(3.97, "flat bottom"),
    parent="body",
    face="bottom",
    note="read with the rear edge of the unit on top; stuck on by hand, so it sits a little differently on every unit",
)

for n, x in BALLS:
    P.put(
        "light_ball",
        f"rear.light_{n}",
        (re_(x, "middle of the round opening", 0.1), re_(16.6, "middle of the round opening", 0.1)),
        "rear",
        f"Party light {n}",
        face="rear",
        manual_ref="rear: party lights",
    )
    P.place(
        "ball_led",
        f"rear.led_{n}",
        photo(x, "REAR+L_BALL", "on the axis of the ball", 0.8),
        photo(4.7, "L_BALL", "behind the wall, measured on the sister unit", 1.5),
        photo(16.6, "REAR+L_BALL", "on the axis of the ball", 0.8),
        parent="frame",
        face="rear",
    )

DX = 184.645  # the keys of the right deck stand this much further right
for i, s in enumerate(("deck_left", "deck_right")):
    a, jx = DX * i, JX[i]
    c = lambda x, y, what: (d(x, what, 0.1), d(y, what, 0.1))
    P.put("jog_rim", f"{s}.jog", c(jx, JY, "axis of the jog"), s, "Jog wheel", manual_ref="top 12")
    P.place(
        "jog_disc",
        f"{s}.jog_disc",
        d(jx, "axis of the jog", 0.1),
        d(JY, "axis of the jog", 0.1),
        H + photo(6.6, "ALT+REAR_D", "disc 0.6 below the silver ring", 0.3),
        parent=f"{s}.jog",
    )
    for n, (x, y) in enumerate(((46.35, 122.06), (70.16, 122.06), (46.35, 140.92), (70.16, 140.92))):
        P.put(
            "pad",
            f"{s}.pad{n + 1}",
            c(x + a, y, "middle of the field"),
            s,
            f"Pad {n + 1}",
            cap_text=str(n + 1),
            cap_text_place="rear left corner of the field",
            manual_ref="top 18",
        )
    P.put(
        "key_mode",
        f"{s}.pad_mode",
        c(94.08 + a, 124.04, "middle of the field"),
        s,
        "Pad mode",
        cap_icon="four squares",
        group_label="PAD MODE",
        manual_ref="top 19",
    )
    for k, x, t in (("sync", 46.44, "SYNC"), ("cue", 70.23, "CUE"), ("play", 94.07, None)):
        P.put(
            f"key_{k}",
            f"{s}.{k}",
            c(x + a, 164.77, "middle of the field"),
            s,
            dict(sync="Sync", cue="Cue", play="Play / pause")[k],
            **(dict(cap_text=t) if t else dict(cap_icon="play_pause")),
            manual_ref=dict(sync="top 15", cue="top 16", play="top 17")[k],
        )
    for n, (w, y) in enumerate((("CUE", 136.01), ("LOOP", 140.97), ("SAMPLER", 145.95))):
        P.put(
            "led_window",
            f"{s}.mode_led_{n + 1}",
            c(98.60 + a, y, "middle of the window"),
            s,
            f"{w.title()} mode lamp",
            label=w,
            lit=n == 0,
            h=photo(-0.3, "ALT", "a little sunk", 0.2),
            z_base=H - 2.0,
            manual_ref="top 20",
        )
    P.put(
        "key_scratch",
        f"{s}.scratch",
        c((19.50, 305.49)[i], 99.31, "middle of the key"),
        s,
        "Scratch",
        cap_text="SCRATCH",
        manual_ref="top 13",
    )
    P.put(
        "key_phones",
        f"{s}.phones",
        c((97.00, 227.99)[i], 99.31, "middle of the key"),
        s,
        f"Headphone cue, channel {i + 1}",
        cap_icon="headphones",
        manual_ref="top 11",
    )
    P.put(
        "pitch_cap",
        f"{s}.pitch",
        c((19.53, 305.46)[i], 143.46, "middle of the cap and of its slot"),
        s,
        "Pitch",
        slot=dict(x=(19.53, 305.46)[i], y0=117.40, y1=169.53, w=3.18),
        manual_ref="top 14",
    )
KN = [
    (f"{k}_{c}", n + f", channel {c}", w, x, y)
    for k, n, w, y in (
        ("gain", "Channel gain", "GAIN", 24.82),
        ("treble", "High EQ", "TREBLE", 49.64),
        ("bass", "Low EQ", "BASS", 74.46),
    )
    for c, x in ((1, 130.727), (2, 194.27))
] + [
    ("master_gain", "Master gain", "MASTER GAIN", 162.497, 74.46),
    ("cue_mix", "Cue mix", "CUE MIX", 162.497, 99.28),
    ("cue_gain", "Cue gain", "CUE GAIN", 162.497, 124.10),
]
for id, n, w, x, y in KN:
    P.put(
        "knob",
        f"mixer.{id}",
        (d(x, "axis of the knob", 0.1), d(y, "axis of the knob", 0.1)),
        "mixer",
        n,
        label=w,
        angle_deg=0,
        manual_ref=(
            "top " + dict(gain="6", treble="7", bass="8", master="3", cue="4")[id.split("_")[0]] if id != "cue_gain" else "top 5"
        ),
    )
P.put(
    "browse_knob",
    "mixer.browse",
    (d(162.495, "axis of the knob", 0.1), d(24.82, "axis of the knob", 0.1)),
    "mixer",
    "Browse",
    label="BROWSE",
    manual_ref="top 1",
)
for c, x, fx, x0 in ((1, 155.546, 130.725, 118.64), (2, 169.445, 194.27, 182.18)):
    P.put(
        "key_load",
        f"mixer.load_{c}",
        (d(x, "middle of the key", 0.1), d(49.64, "middle of the key", 0.1)),
        "mixer",
        f"Load, deck {c}",
        cap_text=str(c),
        label="LOAD",
        manual_ref="top 2",
    )
    P.put(
        "fader_cap",
        f"mixer.fader_{c}",
        (d(fx, "middle of the cap and of its slot", 0.1), d(120.73, "middle of the cap", 0.1)),
        "mixer",
        f"Channel volume {c}",
        slot=dict(x=fx, y0=94.67, y1=146.79, w=3.17),
        manual_ref="top 9",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (d(162.497, "middle of the cap", 0.1), d(166.2, "middle of the cap and of its slot", 0.1)),
    "mixer",
    "Crossfader",
    cap=dict(
        w=d(8.93, "x 158.03 to 166.96", 0.12),
        d=d(19.85, "y 156.27 to 176.12", 0.12),
        h=re_(15.87, "the same piece as the channel caps", 0.5),
        color="#1a1a1c",
        finish="satin",
        line=True,
        line_color=WHITE,
    ),
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=166.2, x0=136.44, x1=188.56, w=3.18),
    manual_ref="top 10",
)
P.put(
    "rca",
    "rear.master_r",
    (re_(303.53, "middle of the circles", 0.1), re_(16.57, "middle of the circles", 0.1)),
    "rear",
    "Master out, right",
    face="rear",
    label="R",
    style="rca_red",
    manual_ref="rear: master out",
)
P.put(
    "rca",
    "rear.master_l",
    (re_(289.63, "middle of the circles", 0.1), re_(16.57, "middle of the circles", 0.1)),
    "rear",
    "Master out, left",
    face="rear",
    label="L",
    style="rca_white",
    manual_ref="rear: master out",
)
P.put(
    "key_light",
    "rear.light_mode",
    (re_(238.97, "middle of the circles", 0.1), re_(18.86, "middle of the circles", 0.1)),
    "rear",
    "Party light mode",
    face="rear",
    manual_ref="rear: light button",
)
P.put(
    "jack_3_5",
    "front.phones",
    (fr_(207.02, "middle of the circles", 0.1), fr_(23.12, "middle of the circles", 0.1)),
    "front",
    "Headphones",
    face="front",
    manual_ref="front: headphones",
)
P.place(
    "cable_boot",
    "usb_cable",
    re_(33.4, "middle of the boot", 0.3),
    0,
    re_(15.6, "middle of the boot; the flange spans 9.8 to 21.5", 0.4),
    parent="frame",
    face="rear",
)
P.place(
    "usb_plug",
    "usb_plug",
    est(120.0, "loose end of the cable, anywhere behind the unit", 100),
    est(-160.0, "loose", 100),
    0,
    shown=False,
    note="hangs on the fixed cable",
)

# ---- 7. PRINTING ---------------------------------------------------------------------------------------------------------
NARROW, WIDE = "narrow bold", "wide bold"


def say(text, x0, y0, x1, y1, dx=0.0, **k):
    """a printed word: the box round its letters is measured on the drawing"""
    k.setdefault("font", NARROW)
    q = TP.box(x0 + dx, y0, x1 + dx, y1)
    P.print(
        "printed_text",
        q.rect,
        "TOP",
        text=text,
        size_mm=q.h,
        text_size=round(float(q.h) / 0.716, 2),
        color=k.pop("color", WHITE),
        **k,
    )


def outline(x0, y0, x1, y1, D=None):
    return [
        simplify([[round(a, 2), round(b, 2)] for a, b in q["pts"]], 0.03)
        for q in (D or TP).inside(x0, y0, x1, y1)
        if q.get("pts") and len(q["pts"]) > 2
    ]


def icon(name, x0, y0, x1, y1, dx=0.0, color=WHITE, **k):
    q = TP.box(x0 + dx, y0, x1 + dx, y1)
    P.print("printed_icon", q.rect, "TOP", icon=name, color=color, outlines=outline(x0 + dx, y0, x1 + dx, y1), **k)


def bar(x0, y0, x1, y1, color=WHITE, **k):
    P.print("printed_line", [r2(x0), r2(y0), r2(x1), r2(y1)], "TOP", line_mm=r2(min(x1 - x0, y1 - y0)), color=color, **k)


for i, s in enumerate(("deck_left", "deck_right")):
    a, n = DX * i, str(i + 1)
    f = (6.91, 305.86)[i]
    P.print(
        "printed_frame",
        [f, 5.02, f + 13.28, 17.82],
        "TOP",
        what=f"frame round the deck number {n}",
        color=RED,
        line_mm=0.97,
        corner_r=1.6,
        note="rounded square, outside 13.77 x 13.76",
    )
    say(n, (10.8, 309.5)[i], 7.6, (14.6, 315.6)[i], 15.0, font=WIDE)
    k = TP.box((37.0, 245.0)[i], 4.6, (79.0, 288.0)[i], 12.4)
    P.brand(k.rect, "TOP", f"maker word behind the {('left', 'right')[i]} jog")
    P.print(
        "printed_frame",
        [34.60 + a, 113.10, 105.75 + a, 150.12],
        "TOP",
        what="frame round the pads",
        color=WHITE,
        line_mm=0.4,
        corner_r=1.5,
    )
    P.print(
        "printed_frame",
        [34.60 + a, 155.12, 105.75 + a, 174.64],
        "TOP",
        what="frame round the transport keys",
        color=RED,
        line_mm=0.4,
        corner_r=1.5,
    )
    P.print(
        "printed_fill",
        [84.91 + a, 114.88, 102.92 + a, 118.83],
        "TOP",
        color=WHITE,
        corner_r=0.4,
        note="white field behind PAD MODE",
    )
    say("PAD MODE", 87.2, 115.4, 100.9, 118.4, a, color="#111113", note="black letters on the white field")
    for w, x, y in (("EFFECT", 86.6, 130.6), ("CUE", 89.5, 134.7), ("LOOP", 88.4, 139.7), ("SAMPLER", 84.6, 144.7)):
        say(w, x, y, 93.75, y + 2.6, a)
    P.print(
        "printed_path",
        [94.1 + a, 131.5, 98.7 + a, 134.9],
        "TOP",
        points=[[94.1 + a, 131.9], [98.55 + a, 131.9], [98.55 + a, 134.9]],
        line_mm=0.35,
        color=WHITE,
        note="line from EFFECT to the column of lamps",
    )
    P.print(
        "printed_lines",
        [94.1 + a, 135.8, 98.7 + a, 146.1],
        "TOP",
        points=[[94.1 + a, y, 96.05 + a, y] for y in (136.01, 140.97, 145.95)]
        + [[98.55 + a, y, 98.55 + a, y + 2.75] for y in (137.12, 142.08)],
        line_mm=0.35,
        color=WHITE,
        note="short lines from the words to the lamps and between the lamps",
    )
    sx = (19.53, 305.46)[i]
    for k in range(11):
        y, wide = 121.15 + 4.445 * k, k in (0, 10)
        t = 0.515 if wide else 0.17
        y += 0.0 if not i else 0.17
        for x0, x1 in ((sx - 8.27, sx - 1.59), (sx + 1.59, sx + 8.61)):
            bar(x0, y - t, x1, y + t, note="line of the pitch scale; it stops at the slot")
    px = (4.6, 315.9)[i]
    say("−%", px, 119.8, px + 5.2, 122.9), say("0%", px, 142.2, px + 5.2, 145.3), say("+%", px, 164.3, px + 5.2, 167.4)
    for y0, y1, w in ((138.8, 141.6, "up"), (145.8, 148.6, "down")):
        icon(f"arrow_{w}", px + 0.4, y0, px + 5.0, y1, color=RED, note="plain triangle")
    # letters on the keys: they stand 1.95 mm above the top face
    on = lambda k: dict(on=f"{s}.{k}", level=1.95)
    for t, x0, y0, x1, y1, k in (
        ("1", 39.0, 116.7, 42.2, 121.6, "pad1"),
        ("2", 62.7, 116.7, 67.2, 121.6, "pad2"),
        ("3", 38.6, 135.6, 43.1, 140.5, "pad3"),
        ("4", 62.5, 135.6, 67.2, 140.5, "pad4"),
    ):
        say(t, x0, y0, x1, y1, a, color="#ffc9a8", font=WIDE, **on(k))
    say("SYNC", 39.7, 162.2, 53.0, 167.4, a, color="#8c9cff", **on("sync")), say(
        "CUE", 65.3, 162.2, 75.2, 167.4, a, color="#ff8a80", **on("cue")
    )
    icon("play_pause", 89.5, 162.0, 98.6, 167.6, a, color="#5dff9c", text="play and pause mark", **on("play"))
    icon("four rounded squares, two by two", 90.3, 121.2, 97.8, 126.9, a, color="#ffd2da", **on("pad_mode"))
    say("SCRATCH", (15.6, 301.6)[i], 97.9, (23.4, 309.6)[i], 100.7, color="#ff8a80", **on("scratch"))
    icon("headphones", (93.9, 224.9)[i], 96.4, (100.1, 231.1)[i], 102.2, color="#ff8a80", **on("phones"))
    # curved white marks round the jog, tapering, with slashes at one end
    for x0, y0, x1, y1 in ((8.5, 24.3, 26.5, 58.5), (91.0, 25.0, 109.5, 60.0), (38.8, 105.0, 77.5, 111.5)):
        for q in TP.inside(x0 + 208.49 * i, y0, x1 + 208.49 * i, y1):
            if q.get("pts") and len(q["pts"]) > 2 and q["kind"] != "circle":
                pts = simplify([[r2(u), r2(v)] for u, v in q["pts"]], 0.03)
                P.print(
                    "printed_icon",
                    [q["x0"], q["y0"], q["x1"], q["y1"]],
                    "TOP",
                    icon="tapered arc or slash beside the jog",
                    color=WHITE,
                    outline=pts,
                )
    P.brand(
        [JX[i] - 18, JY - 18, JX[i] + 18, JY + 18],
        "TOP",
        "raised silver maker emblem in the middle of the jog",
        on=f"{s}.jog",
        level=7.4,
    )
for x0, x1 in ((111.54, 113.90), (211.18, 213.54)):
    bar(x0, 2.3, x1, 96.5, note="white bar between deck and mixer"), bar(
        x0, 144.6, x1, 181.4, note="white bar between deck and mixer"
    )
    P.print(
        "printed_lines",
        [x0, 98.0, x1, 143.3],
        "TOP",
        points=[[x0, r2(98.72 + 2.57 * k), x1, r2(98.72 + 2.57 * k)] for k in range(18)],
        line_mm=1.35,
        color=WHITE,
        note="18 dashes between the two solid parts of the bar",
    )
# mixer
P.print(
    "printed_fill",
    [145.42, 7.25, 179.57, 149.12],
    "TOP",
    color="#050507",
    corner_r=3.2,
    note="NOT PRINTED: the gloss black of the let-in mixer panel",
)
P.print(
    "printed_frame",
    [145.67, 7.5, 179.32, 148.87],
    "TOP",
    what="bevelled edge of the gloss panel, seen as a fine lighter line",
    color="#3a3a40",
    line_mm=0.25,
    corner_r=3.0,
    note="NOT PRINTED",
)
for id, n, w, x, y in KN:
    seg = []
    for q in TP.inside(x - 9.8, y - 9.8, x + 9.8, y + 9.8):
        if q.get("pts") and len(q["pts"]) > 3 and 7.8 < math.hypot(q["x"] - x, q["y"] - y) < 9.4 and max(q["w"], q["h"]) < 5.2:
            m = math.degrees(math.atan2(q["x"] - x, y - q["y"]))
            A = [(math.degrees(math.atan2(u - x, y - v)) - m + 180) % 360 - 180 for u, v in q["pts"]]
            seg.append([r2(m + min(A), 1), r2(m + max(A), 1)])
    seg = [q for q in sorted(seg) if q[1] - q[0] > 12]
    P.print(
        "printed_arc",
        [x - 9.23, y - 9.23, x + 9.23, y + 9.23],
        "TOP",
        centre=[x, y],
        arcs=[dict(a0=q[0] + 4.2, a1=q[1] - 4.2) for q in seg],
        arcs_true=seg,
        r_outer=9.23,
        r_inner=7.97,
        w_centre=1.26,
        w_ends=1.26,
        color=WHITE,
        note=f"{len(seg)} square-ended segments round the knob; arcs_true lists their real ends in degrees from the rear, clockwise (arcs is shortened for a round brush)",
    )
    if id.split("_")[0] in ("treble", "bass"):
        bar(x - 0.36, y - 10.45, x + 0.36, y - 8.0, note="middle mark")
for c, x in ((1, 0.0), (2, 63.545)):
    for w, y in (("GAIN", 24.82), ("TREBLE", 49.64), ("BASS", 74.46)):
        e = (0.0, 0.7)[c - 1]
        say("MIN", 123.4 + x + e, y + 7.9, 128.2 + x + e, y + 10.3), say(
            "MAX", (133.0, 195.8)[c - 1], y + 7.9, (138.1, 201.0)[c - 1], y + 10.3
        )
        say(w, (125.5, 189.0)[c - 1], y + 10.15, (136.4, 199.8)[c - 1], y + 13.4)
for y, l, r, w, x0, x1 in (
    (74.46, "MIN", "MAX", "MASTER GAIN", 153.0, 171.9),
    (99.28, "CUE", "PGM", "CUE MIX", 156.4, 168.6),
    (124.10, "MIN", "MAX", "CUE GAIN", 155.8, 169.2),
):
    say(l, 155.2, y + 7.9, 159.7, y + 10.3), say(r, 164.8, y + 7.9, 169.9, y + 10.3), say(w, x0, y + 10.5, x1, y + 13.7)
say("BROWSE", 154.5, 37.0, 170.4, 41.0), say("LOAD", 151.8, 54.2, 159.1, 57.4), say("LOAD", 166.0, 54.2, 173.3, 57.4)
for c, x0, x1 in ((1, 153.8, 157.0), (2, 167.8, 171.4)):
    say(str(c), x0, 47.5, x1, 51.7, on=f"mixer.load_{c}", level=1.8, font=WIDE)
P.print(
    "printed_arc",
    [162.495 - 11.375, 24.82 - 11.375, 162.495 + 11.375, 24.82 + 11.375],
    "TOP",
    centre=[162.495, 24.82],
    arcs=[dict(a0=0, a1=360)],
    r_outer=11.375,
    w_centre=0.75,
    w_ends=0.75,
    color=RED,
    note="printed red ring round the browse knob, 20.65 to 22.75 in the drawing; about 0.75 mm of it is seen round the opening of 20.85",
)
P.brand([146.6, 138.0, 178.3, 147.9], "TOP", "dotted model logo at the front end of the gloss panel: red dots, white words")
for c, x0, fx in ((1, 118.64, 130.725), (2, 182.18, 194.27)):
    for k in range(10):
        y, wide = 98.445 + 4.953 * k, k in (0, 2, 9)
        t = 0.355 if wide else 0.175
        for u, v in ((x0, fx - 1.585), (fx + 1.585, x0 + 23.83)):
            bar(
                u,
                y - t,
                v,
                y + t,
                WHITE if wide else RED,
                note="line of the channel scale; the first, third and last are white and thick, the others red and thin",
            )
for x, w in ((140.22, 0.52), (162.50, 1.3), (185.0, 0.52)):
    for y0, y1 in ((155.24, 164.61), (167.79, 177.29)):
        bar(
            x - w / 2,
            y0,
            x + w / 2,
            y1,
            note="line square to the crossfader"
            + (", the middle one is the thickest (its width read on the straight photo)" if w > 1 else ""),
        )
say("1", 127.8, 163.7, 131.2, 169.4, font=WIDE), say("2", 192.6, 163.7, 197.2, 169.4, font=WIDE)
icon("three chevrons to the left", 117.5, 163.5, 127.4, 169.7, color=RED), icon(
    "three chevrons to the right", 197.4, 163.5, 207.3, 169.7, color=RED
)
icon("half sun with rays and a line to the rear edge (party light)", 235.9, 2.0, 241.7, 9.3, color=RED)
# walls: x from the left of the unit, z above the desk
RD, FD = P.drawing("work/rear.json", "REAR_D"), P.drawing("work/front.json", "FRONT_D")


def wall(D, src, face, kind, box, color=WHITE, **k):
    L = [
        q
        for q in D.F.values()
        if q["x0"] >= box[0] and q["x1"] <= box[2] and min(q["y0"], q["y1"]) >= box[1] and max(q["y0"], q["y1"]) <= box[3]
    ]
    if not L:
        raise SystemExit(f"nothing in {box} on {face}")
    r = [min(q["x0"] for q in L), min(q["y0"] for q in L), max(q["x1"] for q in L), max(q["y1"] for q in L)]
    P.print(
        kind,
        r,
        src,
        face=face,
        color=color,
        **(
            dict(size_mm=r2(r[3] - r[1]), text_size=r2((r[3] - r[1]) / 0.716))
            if kind == "printed_text"
            else dict(
                outlines=[simplify([[r2(u), r2(v)] for u, v in q["pts"]], 0.03) for q in L if q.get("pts") and len(q["pts"]) > 2]
            )
        ),
        **k,
    )


wall(RD, "REAR_D", "rear", "printed_text", (291.3, 24.5, 301.2, 27.0), text="MASTER", font=NARROW)
wall(RD, "REAR_D", "rear", "printed_text", (302.7, 8.2, 304.5, 10.7), text="R", font=NARROW), wall(
    RD, "REAR_D", "rear", "printed_text", (288.7, 8.2, 290.1, 10.7), text="L", font=NARROW
)
P.print(
    "printed_lines",
    [287.2, 22.82, 305.75, 25.97],
    "REAR_D",
    face="rear",
    points=[
        [287.37, 22.82, 287.37, 25.4],
        [287.8, 25.8, 291.01, 25.8],
        [301.59, 25.8, 305.1, 25.8],
        [305.58, 22.82, 305.58, 25.4],
    ],
    line_mm=0.35,
    color=WHITE,
    note="bracket from MASTER to both sockets, corners rounded",
)
P.print(
    "printed_frame",
    [235.17, 8.46, 242.64, 23.75],
    "REAR_D",
    face="rear",
    what="upright oval round light button and mark",
    color=WHITE,
    line_mm=0.36,
    corner_r=3.8,
)
wall(RD, "REAR_D", "rear", "printed_icon", (236.2, 11.4, 241.6, 15.2), icon="half sun with rays (party light)")
P.brand([246.0, 10.9, 282.0, 21.8], "REAR_D", "dotted model logo on the rear wall", face="rear"), P.brand(
    [47.3, 12.4, 107.0, 22.8], "REAR_D", "maker word on the rear wall", face="rear"
)
P.print(
    "printed_frame",
    [202.15, 18.78, 220.91, 27.34],
    "FRONT_D",
    face="front",
    what="long oval round headphone jack and mark",
    color=WHITE,
    line_mm=0.36,
    corner_r=4.4,
)
wall(FD, "FRONT_D", "front", "printed_icon", (213.1, 20.7, 218.6, 25.8), icon="headphones")
P.brand([7.4, 15.9, 60.3, 25.2], "FRONT", "maker word on the front wall", face="front"), P.brand(
    [64.6, 15.4, 96.2, 24.6], "FRONT", "dotted model logo on the front wall", face="front"
)
P.brand([65.5, 16.4, 118.8, 25.7], "B_LEFT", "maker word on the left wall", face="left"), P.brand(
    [65.3, 16.4, 118.5, 25.7], "SIDE", "maker word on the right wall", face="right"
)

# underside: the printing of both labels, with its places on the unit
K = 54.4 / 1310  # mm per px of the close-up, enlarged three times
lx, ly = lambda u: r2(LX1 - (u - 70) * K), lambda v: r2(LY0 + (v - 95) * K)
line = lambda text, u0, u1, v0, v1: dict(
    kind="printed_text", text=text, x0=lx(u0), x1=lx(u1), y0=ly(v0), y1=ly(v1), size_mm=r2((v1 - v0) * K), color=WHITE
)
blank = lambda what, u0, u1, v0, v1: dict(
    kind="brand_mark", what=what, x0=lx(u0), x1=lx(u1), y0=ly(v0), y1=ly(v1), note="leave blank"
)
sign = lambda what, u0, u1, v0, v1: dict(kind="approval_mark", what=what, x0=lx(u0), x1=lx(u1), y0=ly(v0), y1=ly(v1), color=WHITE)
P.extra["bottom_panel"] = dict(
    reads="Seen from below with the rear edge of the unit on top x runs to the left. x0 = start and x1 = end of the line, y0 = top of the capitals (nearer the rear), y1 = their foot; all in unit coordinates, mm.",
    c="photo",
    src="A_LABEL+A_UNDER",
    tol_mm=1.0,
    rating_label=dict(
        rect=[LX0, LY0, LX1, LY1],
        z=3.97,
        colour="#101011",
        font="plain sans serif capitals, bold (Helvetica Bold kind)",
        prints=[
            blank("maker word", 115, 775, 142, 262),
            blank("dotted model logo", 918, 1338, 150, 275),
            dict(kind="printed_line", x0=lx(105), x1=lx(1345), y0=ly(291), y1=ly(302), line_mm=0.45, color=WHITE),
            line("THIS DEVICE COMPLIES WITH PART 15 OF THE FCC RULES. OPERATION", 105, 1255, 350, 378),
            line("IS SUBJECT TO THE FOLLOWING TWO CONDITIONS: (1)THIS DEVICE MAY", 105, 1275, 386, 414),
            line("NOT CAUSE HARMFUL INTERFERENCE,AND (2) THIS DEVICE MUST", 105, 1172, 422, 450),
            line("ACCEPT ANY INTERFERENCE RECEIVED, INCLUDING INTERFERENCE THAT", 105, 1320, 457, 485),
            line("MAY CAUSE UNDESIRED OPERATION.", 105, 705, 491, 519),
            sign("CE mark", 102, 305, 582, 727),
            sign("RCM mark: tick in a triangle with round corners", 370, 588, 565, 725),
            sign("crossed-out bin with a bar under it", 653, 794, 560, 735),
            line("CAN ICES-3(B)/NMB-3(B)", 877, 1335, 572, 602),
            line("INPUT: 5V \u2393 0.5A", 877, 1202, 645, 676),
            line("MADE IN CHINA", 877, 1180, 705, 733),
            blank("address line of the maker", 90, 1282, 772, 808),
        ],
    ),
    serial_label=dict(
        rect=[SX0, SY0, SX1, SY1],
        z=3.97,
        colour="#f0f0ee",
        prints=[
            dict(
                kind="bar_code",
                what="upright black bars, Code 128 look; draw made-up bars",
                x0=lx(145),
                x1=lx(1260),
                y0=r2(SY0 + 2.2),
                y1=r2(SY0 + 9.4),
                color="#111111",
            ),
            dict(
                kind="printed_text",
                text="(21)N00000000000000",
                x0=lx(293),
                x1=lx(1100),
                y0=r2(SY0 + 10.2),
                y1=r2(SY0 + 12.3),
                size_mm=2.1,
                color="#111111",
                note="made-up number: every unit has its own",
            ),
        ],
    ),
)

# ---- 8. PROOF AND WORDS --------------------------------------------------------------------------------------------------
P.gaps = [
    "inside: no teardown, service manual, exploded view or board photo was found (searched: maker, shops, reviews, used listings), so boards, wall thickness and the way the light balls are held are unknown.",
    "The maker publishes 325 x 197 x 51 mm. The drawings are to scale and give 325 x 184.3 mm for the case and 192.8 mm with the light balls; phono sockets stand out 5.1 mm. Nothing on the unit reaches 197 but the cable boot, so 197 is not used.",
    "Underside: one photo laid flat by its edges, good to about 1 mm; feet in x and the slopes come from the rear and front drawings.",
    "Light balls: outline and opening are drawn, the corners of the facets are those of the sister unit's ball (Party Mix Live), which shows the same pattern.",
    "Fader caps: size and height as drawn; laid over the maker's real close-up (solved camera ALT) the drawn height fits within about 0.5 mm. The caps of the sister unit stand 1.1 mm higher.",
    "Thickness of the gloss panel, depth of the grooves, of the jog well and of the groove round the plate are estimates.",
    "ball_led: hidden behind the ball; its size is that of a common RGB lamp.",
    "Spare parts: instrumentalparts.com lists fader knobs, rotary knobs and potentiometers for this unit without pictures; none of the numbers is tied to a piece here.",
    "The EFFECT mode has no lamp of its own: its line joins the column of the three lamps. Which lamps are lit in that mode is not known.",
    "Pictures: the shop pages zzounds, sweetwater, thomann and fullcompass refused the tool and were left alone.",
]
P.brief = dict(
    summary="Small flat black two-deck controller with three clear light balls in its rear wall. Silver jog wheels with 22 flats round a leaning rim, black record-groove discs, orange, blue, red and green lit keys, a gloss black panel in the middle, white and coral red print.",
    start_from="Nothing of the Party Mix II case fits; knobs, browse knob, fader caps and light balls have the same shape as there within 0.2 mm.",
    new_shapes=[
        "Case of three shells: frame with leaning walls and a raised rim, top plate let in behind a 1 mm groove, bottom plate that slopes up on three sides and turns up into a tab at the rear.",
        "Jog rim: cone with 22 flats, deeper at the top than at the bottom, narrow ribs between them; frosted silver, light of the red keys shines through.",
        "Disc like a record: fine rings from radius 19.7 to 34.95.",
        "Round lit keys in a shallow dish of 14.3 mm.",
        "White rings of square-ended segments round nine knobs; dashed bars between decks and mixer; tapered arcs with slashes round the jogs (outlines in dossier.json).",
        "Lettering: narrow bold capitals for all labels, wide bold for the numbers on pads, LOAD keys, deck frames and beside the crossfader.",
    ],
)
P.play = [
    "BROWSE: turn to move through the library, push to open. LOAD 1 / 2: put the chosen track on deck 1 or 2.",
    "GAIN, TREBLE, BASS: level and two-band EQ of each channel. MASTER GAIN: main level. CUE MIX: blend of cue and master in the headphones. CUE GAIN: headphone level.",
    "Two channel faders and the crossfader mix the decks. The headphone key sends its channel to the headphones.",
    "Jog wheel: nudge or, with SCRATCH lit, scratch with the touch top. Pitch fader: speed of the track.",
    "SYNC, CUE, PLAY/PAUSE. PAD MODE steps the four pads through cue, loop, sampler and effect; the lamps show which one.",
    "Rear: master out (phono), light button that changes the party light mode, three party lights, fixed USB cable. Front: headphones.",
]
P.flat_file(
    "FLAT",
    "work/flat.json",
    note="Pieces on the list of large differences are tall caps, whose tops lean outwards on a picture taken from close by, and small lamp windows.",
)
AUTO = "found by the kit from marks shared with the straight-on picture; tested on marks the solve did not use"
P.camera_file("ANGLE", "work/cam-angle.json", name="Three-quarter view on white, maker, 3000 px", note=AUTO)
P.camera_file("S_ANGLE", "work/cam-sangle.json", name="Three-quarter view, Serato", note=AUTO)
P.camera_file("ALT", "work/cam-alt.json", name="Front left close up, maker, 3000 px", note=AUTO)
P.camera_file("FRONT", "work/cam-front.json", name="From the front, maker, 3000 px", note=AUTO)
P.camera_file("S_HERO", "work/cam-shero.json", name="From the front and above, Serato", note=AUTO)
P.camera_file("A_TOP", "work/cam-atop.json", name="Real photo of used unit A from above", note=AUTO)
P.camera_file("B_TOP", "work/cam-btop.json", name="Real photo of used unit B from above", note=AUTO)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
