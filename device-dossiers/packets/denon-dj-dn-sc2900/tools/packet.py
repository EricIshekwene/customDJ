"""Denon DJ DN-SC2900 packet. Run:  /home/user/envs/measure/bin/python tools/packet.py   (needs the private raw folder)
Main source: the maker's own dimension drawing (manual p.50), three vector views at exactly 1:4. x from the left edge, y from the rear edge,
z above the desk. Heights of the jog come from five solved photos, because the drawing contradicts itself there (see the gaps)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "denon-dj-dn-sc2900"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
OUT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "outlines.json")))

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
M, S = "manual/sc2900em-om-20130513-owners-manual-en.pdf", "manual/sc2900_datasheet.pdf"
P.source("DT", M, page=56, title="Owner's manual p.50: dimension drawing, top view, vector, exactly 1:4", tag="drw", tol=0.2)
P.source("DF", M, page=56, title="Owner's manual p.50: dimension drawing, front view, vector, exactly 1:4", tag="drw", tol=0.2)
P.source("DS", M, page=56, title="Owner's manual p.50: dimension drawing, side view, vector, exactly 1:4", tag="drw", tol=0.2)
P.source("DR", M, page=17, title="Owner's manual p.11: rear panel drawing, vector", tag="drw", tol=0.3)
P.source("DF2", M, page=17, title="Owner's manual p.11: front panel drawing, vector", tag="drw", tol=0.3)
P.source("M5", M, page=11, title="Owner's manual p.5: top panel, names of the controls")
P.source("M6", M, page=12, title="Owner's manual p.6: top panel, names and functions")
P.source("M9", M, page=15, title="Owner's manual p.9: display")
P.source("SPEC", M, page=60, title="Owner's manual p.54: specifications")
P.source("SHEET", S, title="Maker data sheet with front and rear pictures")
B = "Denon-SC2900-2048x1205.jpg"
P.source("TEASER", "bonedo_Teaser_Denon-SC2900.jpg", title="Bonedo review, photo from the front left, 3232 px")
P.source("FRONTAL", "bonedo_Frontal_" + B, title="Bonedo review, photo from high in front")
P.source("SCHRAEG", "bonedo_schraeg_" + B, title="Bonedo review, photo from the front right")
P.source("BACK", "bonedo_Backpanel_" + B, title="Bonedo review, photo of the rear panel")
P.source("BLACK", "djworx_sc2900_full.jpg", title="DJWorx review, whole unit, 2000 px")
P.source("AF", "audiofanzine_denon-dj-sc2900-153765.jpg", title="Audiofanzine, maker picture from high in front, 1500 px")
P.source("FLAT", "sonovente_36347_2.jpg", title="Sonovente, straight-on top picture", tag="photo", tol=0.8)
P.source("JOGCU", "googleapis_Jogwheel_closeup-2048x1205.jpg", title="Bonedo review, close-up of the jog wheel")
P.source("JOGLIT", "bonedo_Jog-Illum-2048x1205.jpg", title="Bonedo review, jog ring lit")
P.source("TORQ", "bonedo_Torqu_" + B, title="Bonedo review, close-up of the torque slider")
P.source("PLAYCU", "bonedo_Playpause_Lit-2048x1205.jpg", title="Bonedo review, close-up of CUE and PLAY, lit")
P.source("NAVI", "bonedo_Navigation_" + B, title="Bonedo review, close-up of the SEL knob and its keys")
P.source("DISP", "googleapis_Display_Wave_SC2900-2048x1205.jpg", title="Bonedo review, close-up of the display, lit")
P.source(
    "PITCHCU", "googleapis_Pitch_Denon-SC2900_20copy-1012537-2048x1205.jpg", title="Bonedo review, close-up of the pitch slider"
)
P.source("USBCU", "googleapis_USB_Drive-2048x1205.jpg", title="Bonedo review, close-up of the open USB port")
P.source("SEARCH", "bonedo_Search_" + B, title="Bonedo review, close-up of the search keys")
P.source("SLIPCU", "bonedo_SlipShift_" + B, title="Bonedo review, close-up of SLIP and SHIFT")
P.source("LOOPCU", "bonedo_Loop_Cues_off-2048x1205.jpg", title="Bonedo review, close-up of the loop and hot cue keys, unlit")
P.source("AUTOCU", "bonedo_Autolloping_" + B, title="Bonedo review, close-up of the AUTO LOOP keys")
P.source("BANKCU", "bonedo_MIDI_BAnk2_Denon-SC2900-2048x1204.jpg", title="Bonedo review, close-up of MIDI BANK 2")
P.source("REVCU", "bonedo_reverse_active-2048x1205.jpg", title="Bonedo review, close-up of REVERSE, lit")
P.source(
    "PAGE",
    url="https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-sc2900-spare-parts-dnsc-2900/",
    title="Spare parts of the DN-SC2900",
    kind="page",
)
t = lambda v, how=None, tol=0.2: drw(v, "DT", how, tol)
f = lambda v, how=None, tol=0.2: drw(v, "DF", how, tol)
s = lambda v, how=None, tol=0.25: drw(v, "DS", how, tol)
r = lambda v, how=None, tol=0.3: drw(v, "DR", how, tol)
ph = lambda v, src, how, tol=0.5: photo(v, src, how, tol)
n = float

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W, D = pub(326.0, "DT", "dimension line in the drawing; the line itself measures 326.0"), pub(
    366.0, "DS", "dimension line in the drawing; measures 365.97"
)
H = f(90.3, "top face, line at z 90.3; the maker writes 90 (16 + 74)", 0.2)
CX, CY = t(163.0, "all jog circles"), t(215.0, "all jog circles")
JZ = -2.6  # base of the jog wheel against the top face (87.7 above the desk)
P.identity = dict(
    brand="Denon DJ",
    model="DN-SC2900",
    maker="Denon DJ (D&M Holdings; now inMusic Brands)",
    category="media-player",
    decks=1,
    mixer_channels=0,
    year_released=tp(2012, "FRONTAL", "year of the reviews"),
    status="discontinued",
    naming='Show as "in the style of a CD and USB media player"; never as the maker\'s product.',
    colours=["black, fine speckled paint"],
)
P.body(
    W,
    D,
    H,
    pub(16.0, "DF", "height of the feet in the drawing"),
    corner_r=t(20.0, "outer corners"),
    published=dict(
        width_mm=W, depth_mm=D, height_mm=pub(123.8, "DS", "desk to the source keys on the display"), weight_kg=pub(4.35, "SPEC")
    ),
    measured=dict(
        body_bottom_above_desk_mm=f(16.3),
        overall_height_mm=f(123.8),
        bottom_pan_above_desk_mm=f(2.29),
        edge_bevel_run_mm=f(6.0),
        edge_bevel_rise_mm=f(3.47),
        side_recess_mm=t(3.0),
        side_recess_y0=t(71.0),
        side_recess_y1=t(292.0),
        rear_recess_mm=t(3.0),
        rear_recess_x0=t(63.0),
        rear_recess_x1=t(263.0),
    ),
    feet=dict(
        count=4,
        dia_mm=55.0,
        centres_mm=[[38.0, 42.0], [288.0, 42.0], [38.0, 322.0], [288.0, 322.0]],
        note="published: 55 wide, 38 from the ends, 42 from the rear, 44 from the front",
    ),
    engine=dict(
        body_color="#131314",
        face_color="#131314",
        top_color="#17171a",
        legend_color="#e4e4e6",
        legend_dim_color="#a9a9ab",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case and top panel",
        material="painted resin, metal sheets at the rear and below (est)",
        finish="satin black with a very fine sparkle",
        color="#17171a",
        src="TEASER",
    ),
    dict(part="feet", material="aluminium look, turned (est)", finish="bright satin", color="#c9c9cc", src="BACK"),
    dict(part="jog wheel", material="resin", finish="matt black, silky", color="#1a1a1b", src="JOGCU"),
    dict(part="light keys", material="milky silicone or resin", finish="matt, translucent", color="#dfe5e8", src="LOOPCU"),
]
P.specs = dict(
    power="AC 120 V 60 Hz or 230 V 50 Hz, 30 W",
    weight_kg=4.35,
    disc="slot-in CD drive",
    usb="USB A for memory, USB B for computer (audio and MIDI)",
    network="LINK (RJ45)",
    outputs="LINE OUT L/R RCA, DIGITAL OUT RCA coaxial",
    jog="direct touch jog, does not turn by motor",
    display="vacuum fluorescent, white and red",
)
P.io = [
    dict(panel="rear", what="LINE OUT, RCA pair", count=1),
    dict(panel="rear", what="DIGITAL OUT, RCA", count=1),
    dict(panel="rear", what="FADER, 3.5 mm mini jack", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="LINK, RJ45", count=1),
    dict(panel="rear", what="AC inlet, 2 pins", count=1),
    dict(panel="rear", what="POWER switch", count=1),
    dict(panel="top", what="USB type A under a flap", count=1),
    dict(panel="front", what="disc slot", count=1),
]
P.check("width of the drawing against the published width", 326.0, 326, "DT", 0.1)
P.check("depth of the side view against the published depth", 365.97, 366, "DS", 0.1)
P.check("overall height of the front view against the published height", 123.84, 123.8, "DF", 0.1)
P.check("distance of the feet in the side view against the published distance", 280.0, 280, "DS", 0.2)
P.check("foot diameter in the front view against the published width", 55.0, 55, "DF", 0.2)

# ---- 3. case --------------------------------------------------------------------------------------------------------------
mid = lambda L: [[round(x - 163.0, 2), round(y - 183.0, 2)] for x, y in L]
BODY = [q for q in OUT["body"][:-1]]


def moved(L, by):
    """the outline moved in by `by` mm (it runs anticlockwise or clockwise, the sign is found by itself)"""
    k = len(L)
    area = sum(L[i][0] * L[(i + 1) % k][1] - L[(i + 1) % k][0] * L[i][1] for i in range(k))
    sg = 1 if area > 0 else -1
    R = []
    for i in range(k):
        (ax, ay), (bx, by_) = L[i - 1], L[(i + 1) % k]
        a, b = bx - ax, by_ - ay
        q = math.hypot(a, b) or 1
        R.append([L[i][0] - sg * b / q * by, L[i][1] + sg * a / q * by])
    return R


dense = []
for i, a in enumerate(BODY):
    b = BODY[(i + 1) % len(BODY)]
    k = max(1, int(math.dist(a, b) / 3))
    dense += [[a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k] for j in range(k)]
INNER = moved(dense, 1.45)


def field(x, y, m=0.0):
    """is this point of the outline in one of the four corner fields? m = how much smaller the field is"""
    x = min(x, 326 - x)
    return y < 62 - m and x < 33.5 - m or y > 301.2 + m and x < 54 - m


groove = [b if field(*a) else a for a, b in zip(dense, INNER)]


def panel(left, rear):
    """one raised panel of a corner: from the outline 5 mm inward"""
    ok = lambda x, y: (x < 163) == left and (y < 183) == rear and field(x, y, 6.0)
    L = [(a, b) for a, b in zip(dense, moved(dense, 5.0)) if ok(*a)]
    # the run may be split where the list starts again
    cut = max(range(len(L)), key=lambda i: math.dist(L[i][0], L[i - 1][0]))
    L = L[cut:] + L[:cut]
    return [a for a, _ in L] + [b for _, b in L][::-1]


FM = lambda y: [q for q in BODY if 67.9 < q[0] < 258.1 and q[1] > 200]
front_arc = sorted(FM(0))


def without_front(L):
    """the outline without the curved middle of the front: that is a body of its own with the sloping badge face"""
    return [q for q in L if not (68.05 < q[0] < 257.95 and q[1] > 355)]


def back_line(L):
    """swap the front middle for a straight line at y 345"""
    R, done = [], False
    for q in L:
        if 68.05 < q[0] < 257.95 and q[1] > 355:
            if not done:
                R += [[68.0, 345.0], [258.0, 345.0]]
                done = True
            continue
        R.append(q)
    return R


# the leaning name face: part of a cone whose upright axis stands 893.6 in front of the unit (x 163, y 1259.6); it meets the top at r 904.6
FACETS = [(-1) * (6.03 - 1.206 * (i + 0.5)) for i in range(10)]


def facet(a, outline, **kw):
    """one flat strip of that face, 19 mm wide; a = degrees from the middle; outline = [toward the player, height], 0, 0 is its upper edge"""
    q = math.radians(a)
    return dict(
        side=outline,
        w=19.06,
        at=[round(904.6 * math.sin(q), 3), round(1259.6 - 904.6 * math.cos(q) - 183.0, 3), 74.0],
        turn=round(a, 3),
        **kw,
    )


FACE = [facet(a, [[-4.4, 6.0], [14.67, -20.0], [40.0, -20.0], [40.0, 6.0]], cut=True) for a in FACETS]
CASE = [
    dict(xy=mid(back_line(BODY)), h=10.0),
    dict(xy=mid(back_line(groove)), h=52.4, at=[0, 0, 10.0]),
    dict(
        xy=mid(back_line(BODY)),
        h=11.6,
        at=[0, 0, 62.4],
        within=dict(inset=[[0, 0], [0, 70.53], [6.0, 74.0]], w=326, d=367.4, r=20),
    ),
    # bevel along the slanted front of the two corner blocks
    dict(
        side=[[0.2, 70.4], [-6.0, 74.05], [-6.0, 80], [4, 80], [4, 70.4]],
        w=62,
        at=[36.25 - 163, 362.55 - 183, 0],
        turn=9.24,
        cut=True,
    ),
    dict(
        side=[[0.2, 70.4], [-6.0, 74.05], [-6.0, 80], [4, 80], [4, 70.4]],
        w=62,
        at=[163 - 36.25, 362.55 - 183, 0],
        turn=-9.24,
        cut=True,
    ),
    dict(xy=mid(front_arc + [[258.0, 344.0], [68.0, 344.0]]), h=74.0),
    *FACE,
]
CASE += [dict(xy=mid(panel(a, b)), h=16.0, at=[0, 0, z]) for a in (True, False) for b in (True, False) for z in (16.5, 39.5)]
SLOT = [
    [-61.8, 20.1],
    [-63.6, 19.3],
    [-64.3, 17.3],
    [-63.6, 15.3],
    [-62.0, 14.4],
    [-29.5, 13.0],
    [-26, 10.7],
    [-20, 8.2],
    [-12, 6.0],
    [-4, 4.9],
    [4, 4.9],
    [12, 6.0],
    [20, 8.2],
    [26, 10.7],
    [29.5, 13.0],
    [62.0, 14.4],
    [63.6, 15.3],
    [64.3, 17.3],
    [63.6, 19.3],
    [61.8, 20.1],
]
REAR = [
    [-115.4, -8.0],
    [115.4, -8.0],
    [115.4, 36.0],
    [107.0, 44.0],
    [107.0, 56.5],
    [105.5, 58.2],
    [-105.5, 58.2],
    [-107.0, 56.5],
    [-107.0, 44.0],
    [-115.4, 36.0],
]
CASE += [
    dict(pts=SLOT, d=30, at=[0, 178, 0], cut=True),
    dict(pts=[[-61.0, 38.3], [61.0, 38.3], [61.0, 42.6], [-61.0, 42.6]], d=4, at=[0, 181.0, 0], cut=True),
    dict(pts=REAR, d=20, at=[0, -183.0 - 10 + 6.0 + 1.0, 0], cut=True),
    dict(box=[312.0, 346.5, 30], r=12.0, at=[0, 180.25 - 183, 62.0], cut=True),
    *[
        dict(pts=[[-4, 40.0], [-3.7, 41.0], [4, 41], [4, 69.7], [-4, 69.7]], d=4, at=[a, -183.0, 0], cut=True)
        for a in (-115.0, 115.0)
    ],
]
P.part(
    "case",
    "Case",
    "chassis",
    dict(w=W, d=D, h=f(74.0, "from 16.3 to 90.3")),
    dims=dict(
        corner_r=t(20.0),
        bevel_run=f(6.0),
        bevel_rise=f(3.47),
        side_recess=t(3.0),
        rear_recess=t(3.0),
        corner_field_z0=f(25.8),
        corner_field_z1=f(78.8),
        corner_panel_z=[f(32.8), f(48.8), f(55.8), f(71.8)],
        corner_groove_depth=s(1.45),
        corner_field_front_x=f(54.0),
        corner_panel_front_x=f(48.0),
        corner_field_rear_x=r(33.5),
        corner_panel_rear_x=r(27.5),
        corner_field_rear_side_y=s(62.0),
        corner_panel_rear_side_y=s(56.0),
        corner_field_side_y=s(301.2),
        corner_panel_side_y=s(307.2),
        face_top_y_middle=t(355.0),
        face_top_y_ends=t(360.0),
        face_bottom_z_middle=f(75.3),
        face_bottom_z_ends=f(90.3),
        face_lean_deg=f(53.7, "both elevations; the lettering seen by three solved cameras gives 53.9", 1.0),
        front_bulge_y=t(366.0),
        rear_channel_w=r(8.0),
        rear_channel_z0=r(56.3),
        rear_channel_z1=r(85.8),
        rear_channel_depth=est(2.0, "shadow in the rear photo", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="underside of the case, 16.3 above the desk; x and y from the middle of the unit",
        solids=CASE,
        c="drw",
        src="DT+DF+DS",
        tol=0.4,
    ),
    look=dict(type="chassis"),
    material="painted resin (est)",
    colour="#131314",
    finish="satin black, very fine sparkle",
    detail=[
        "Seen from above the four corner blocks stand out 3 mm at the ends and at the rear; the front runs in two slanted lines (9 degrees) that end in a gently bent middle part.",
        "A bevel 6 mm wide and 3.5 mm high runs round the whole top edge.",
        "Every corner block has a sunk field with two raised panels that run round the corner; the grooves are 1.45 mm deep.",
        "The middle of the front is cut away at the top by a glossy hollow-curved face that leans 53.7 degrees from level. It is 15 mm high in the middle and runs out to a point at both ends (x 68 and 258): that is where the maker lettering sits (piece name_face).",
        "The top panel is one surface with the case: no joint is visible in any photo. It is split here only so that the openings can be cut.",
    ],
    refs=[
        ("DT", "outline and bevel from above"),
        ("DF", "front view with corner panels"),
        ("DS", "side view with corner panels"),
        ("TEASER", "front left corner"),
        ("SCHRAEG", "front right corner"),
        ("BACK", "rear"),
    ],
    build=[
        "Pull the plan outline up from 16.3 to 90.3.",
        "Sink the four corner fields 1.45 mm and set the two raised panels in each.",
        "Bevel the top edge.",
        "Cut the leaning badge face into the front middle.",
        "Cut disc slot, light strip and the opening for the rear sheet.",
    ],
    unknown=["wall thickness", "true joint between top panel and case"],
)
SLAB = mid(front_arc + [[258.0, 344.0], [68.0, 344.0]])
P.part(
    "name_face",
    "Glossy name face in the front",
    "panel",
    dict(
        w=t(190.0, "from x 68 to 258"), d=t(11.0, "from y 355 to 366 in the middle"), h=f(15.0, "from 75.3 to 90.3 in the middle")
    ),
    dims=dict(
        end_height=f(0.0, "it runs out to a point"),
        lower_edge=[[68.0, f(90.3)], [81.3, f(86.3)], [99.2, f(82.0)], [117.3, f(78.7)], [135.5, f(76.5)], [163.0, f(75.3)]],
        upper_edge_r=t(904.6, "bends away from the player"),
        lean_deg=f(53.7, None, 1.0),
    ),
    profile=dict(
        kind="solids",
        base="16.3 above the desk; x and y from the middle of the unit",
        solids=[
            facet(a, [[0.05, 0.03], [14.72, -19.97], [14.27, -20.3], [-0.4, -0.3]], within=dict(xy=SLAB, h=74.0)) for a in FACETS
        ],
        c="drw",
        src="DT+DF",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="painted resin (est)",
    colour="#070708",
    finish="gloss black with a fine sparkle; the case round it is satin and looks lighter",
    refs=[
        ("DF", "lower edge"),
        ("DT", "upper edge"),
        ("FRONTAL", "dark lens under the lettering"),
        ("TEASER", "dark lens with its curved lower edge"),
        ("SCHRAEG", "lettering and lower edge"),
        ("JOGCU", "gloss and sparkle"),
    ],
    build=[
        "One smooth hollow face, 190 mm long, 15 mm high in the middle, pointed at both ends.",
        "It is flush with the case; only its gloss differs.",
    ],
    unknown=["whether it is a part of its own or only painted glossy"],
)
P.part(
    "top_cover",
    "Top panel",
    "plate",
    dict(
        w=t(314.0, "inside the bevel"),
        d=t(348.5, "inside the bevel, up to the badge face"),
        h=est(2.0, "usual wall of a moulded top panel", 0.7),
    ),
    dims=dict(corner_r=t(14.0)),
    look=dict(type="plate"),
    material="painted resin (est)",
    colour="#17171a",
    finish="satin black, very fine sparkle, printing white",
    refs=[("DT", "outline and every opening"), ("FLAT", "straight-on picture"), ("TEASER", "paint and printing")],
    build=["Flat plate flush with the case.", "Cut one opening for every control from assembly.json."],
    unknown=["true thickness"],
)
P.part(
    "front_wedge",
    "Raised step in front of the jog",
    "plate",
    dict(w=t(124.0), d=t(32.4, "from y 324.6 to 357.0"), h=f(3.0, "from 90.3 to 93.3")),
    dims=dict(
        top_w=t(116.0),
        rear_arc_bottom_r=t(125.9, "round the jog centre"),
        rear_arc_top_r=t(129.9),
        front_bevel_run=s(3.0),
        side_bevel_run=f(4.0),
    ),
    profile=dict(
        kind="solids",
        base="top face; x 163, y 215 is the jog centre",
        solids=[
            dict(
                inset=[[0, 0], [3.6, 3.0]],
                w=124,
                d=70,
                r=0.3,
                at=[0, 107.0, 0],
                within=dict(rz=[[125.9, -0.5], [125.9, 0], [129.9, 3.0], [129.9, 4], [200, 4], [200, -0.5], [125.9, -0.5]]),
            ),
            dict(
                xy=[
                    [round(q * math.sin(math.radians(a)), 3), round(-q * math.cos(math.radians(a)), 3)]
                    for q, A in ((125.0, range(17)), (129.0, range(16, -1, -1)))
                    for a in [167.4 + 25.2 * i / 16 for i in A]
                ],
                h=6,
                at=[0, 0, -1],
                cut=True,
            ),
            dict(box=[123.8, 6.9, 3.0], at=[0, 138.45, -3.0]),
        ],
        c="drw",
        src="DT+DF+DS",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="painted resin (est)",
    colour="#17171a",
    finish="as the top panel",
    refs=[
        ("DT", "plan with its bevels"),
        ("DS", "height"),
        ("PLAYCU", "bright left bevel"),
        ("JOGCU", "step behind the lettering"),
    ],
    build=[
        "Low plate, bevelled on all sides, its rear edge follows the jog ring.",
        "Cut the curved seat of the touch sensor lamp into the rear bevel.",
    ],
)

# ---- under and behind -----------------------------------------------------------------------------------------------------
P.part(
    "bottom_pan",
    "Bottom pan",
    "panel",
    dict(w=f(177.0), d=s(349.4, "from y 7.9 to 357.3"), h=f(14.0, "from 2.3 to 16.3")),
    dims=dict(edge_r=f(1.0), front_lip_z=s(12.7), front_lip_y=s(366.0)),
    profile=dict(
        kind="solids",
        base="2.3 above the desk",
        solids=[
            dict(inset=[[1.0, 0], [0, 1.0], [0, 14.0]], w=177, d=349.4, r=1.5),
            dict(box=[177, 20, 3.4], at=[0, 171.5, 10.5]),
        ],
        c="drw",
        src="DF+DS",
        tol=0.4,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#161617",
    finish="black",
    refs=[("DF", "front view"), ("DS", "side view"), ("DR", "rear view"), ("BACK", "lower edge at the rear")],
    build=["Shallow tray between the feet.", "A low lip carries on under the front edge."],
    unknown=["its underside: vents, labels and screws; no picture from below was found"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(dia=pub(55.0, "DF", "width in the drawing"), h=f(15.0, "from 1.3 to 16.3")),
    dims=dict(upper_dia=f(54.0), upper_z=f(12.8)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [27.0, 0], [27.5, 0.5], [27.5, 11.5], [27.0, 11.5], [27.0, 15.0], [0, 15.0]],
        base="1.3 above the desk",
        c="drw",
        src="DF",
        tol=0.2,
    ),
    look=dict(type="foot"),
    material="aluminium (est)",
    colour="#c9c9cc",
    finish="bright turned metal",
    refs=[("DF", "outline"), ("DS", "outline from the side"), ("BACK", "bright metal, turned")],
    build=["Revolve the profile."],
    unknown=["how it is fixed"],
)
P.part(
    "foot_pad",
    "Rubber sole of the foot",
    "foot",
    dict(dia=f(30.0), h=f(1.3)),
    look=dict(type="foot"),
    material="rubber",
    colour="#1b1b1c",
    finish="matt",
    refs=[("DF", "sole under the foot"), ("DR", "sole under the foot from behind")],
    build=["Flat disc."],
)
ring = lambda x, z, d, k=20: [
    [round(x + d / 2 * math.cos(2 * math.pi * i / k), 3), round(z + d / 2 * math.sin(2 * math.pi * i / k), 3)] for i in range(k)
]
rx = lambda x: 163.0 - x  # as seen from behind: right is a smaller x
rz_ = lambda z: 44.0 - z  # down is positive
pill = lambda x, z0, z1, w: [
    [round(rx(x) + a, 2), round(rz_(b), 2)]
    for a, b in [(w / 2 * math.cos(q * math.pi / 8), z1 - w / 2 + w / 2 * math.sin(q * math.pi / 8)) for q in range(9)]
    + [(-w / 2 * math.cos(q * math.pi / 8), z0 + w / 2 - w / 2 * math.sin(q * math.pi / 8)) for q in range(9)]
]
rect = lambda x0, z0, x1, z1: [[rx(x1), rz_(z1)], [rx(x0), rz_(z1)], [rx(x0), rz_(z0)], [rx(x1), rz_(z0)]]
VENTS = [169.0 + 6 * i for i in range(10)] + [239.0 + 6 * i for i in range(5)]
SHEET = [(-114.4, 73.7 - 46.0), (114.4, 73.7 - 46.0)]
sheet = [
    [rx(277.4), rz_(16.3)],
    [rx(277.4), rz_(52.3)],
    [rx(270.0), rz_(60.3)],
    [rx(270.0), rz_(72.6)],
    [rx(268.6), rz_(74.2)],
    [rx(57.4), rz_(74.2)],
    [rx(56.0), rz_(72.6)],
    [rx(56.0), rz_(60.3)],
    [rx(48.6), rz_(52.3)],
    [rx(48.6), rz_(16.3)],
    [rx(77.0), rz_(16.3)],
    [rx(77.0), rz_(4.3)],
    [rx(249.0), rz_(4.3)],
    [rx(249.0), rz_(16.3)],
]
P.part(
    "rear_sheet",
    "Rear sheet",
    "panel",
    dict(w=r(228.8), hgt=r(69.9, "from 4.3 to 74.2"), protrude=est(1.0, "usual sheet", 0.4)),
    dims=dict(
        depth_behind_edge=photo(
            6.0, "BACK", "camera solved on its printed words and on the top panel fits best with the sheet 6 mm in", 2.0
        ),
        vent_w=r(3.0),
        vent_h=r(15.0),
        vent_pitch=r(6.0),
        upper_w=r(214.0),
        lower_flap_w=r(172.0),
    ),
    profile=dict(
        kind="solids",
        base="its middle is x 163, z 44",
        solids=[
            dict(
                xy=sheet,
                holes=[pill(x, 55.8, 70.8, 3.0) for x in VENTS]
                + [
                    ring(rx(63), rz_(44.4), 9.6),
                    ring(rx(63), rz_(30.4), 9.6),
                    ring(rx(111), rz_(30.4), 9.6),
                    ring(rx(128.5), rz_(30.4), 6.6),
                    rect(136.0, 55.6, 152.4, 69.8),
                    rect(109.8, 56.6, 120.1, 66.4),
                    rect(259.0, 36.4, 267.0, 40.2),
                    rect(218.8, 27.7, 239.2, 45.1),
                    rect(189.5, 24.4, 208.5, 35.8),
                    ring(rx(273), rz_(49.3), 2.9),
                    ring(rx(253), rz_(27.3), 2.9),
                ],
                h=1.0,
            )
        ],
        c="drw",
        src="DR",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="steel sheet (est)",
    colour="#151516",
    finish="black, fine texture, printing white",
    refs=[("DR", "outline and openings"), ("BACK", "photo of the whole rear"), ("SHEET", "maker picture of the rear")],
    build=[
        "Flat sheet let into the rear.",
        "Fifteen round-ended vents, 3 x 15 mm, six mm apart, in a group of five and a group of ten; behind them it is dark, a few wires show.",
    ],
    unknown=["how deep it lies: 6 mm is good to 2 mm"],
)
P.part(
    "vent_back",
    "Dark space behind the vents",
    "other",
    dict(
        w=est(102.0, "covers all fifteen vents", 3),
        hgt=est(17.0, "covers the vents", 2),
        protrude=est(0.4, "only a dark backing", 0.3),
    ),
    look=dict(type="vent"),
    material="dark inside",
    colour="#040404",
    finish="matt",
    refs=[("BACK", "dark, with a few wires"), ("DR", "vents")],
    build=["Leave it dark."],
)
screw = dict(look=dict(type="screw"), material="steel", colour="#1c1c1e", finish="black, a little glossy, cross recess")
P.part(
    "panel_screw",
    "Screw with a round head, 6.3 mm",
    "screw",
    dict(dia=r(6.3), h=ph(1.8, "BACK", "round heads, seen from above right", 0.6)),
    dims=dict(cross_w=r(4.6, "circle inside the head", 0.3), cross_line=r(1.43)),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [3.15, 0], [3.0, 0.9], [2.2, 1.5], [1.0, 1.8], [0, 1.8]]),
            dict(box=[3.0, 0.8, 2], at=[0, 0, 1.0], cut=True),
            dict(box=[0.8, 3.0, 2], at=[0, 0, 1.0], cut=True),
        ],
        c="drw",
        src="DR",
        tol=0.4,
    ),
    refs=[("DR", "heads with their cross"), ("BACK", "round black heads"), ("TEASER", "the same heads at the ends")],
    build=["Round head with a cross recess."],
    unknown=["thread"],
    **screw,
)
P.part(
    "cord_holder",
    "AC cord holder",
    "other",
    dict(w=r(9.5), hgt=r(18.9, "from 25.05 to 43.9"), protrude=ph(3.5, "BACK", "thickness of the milky clip", 1.5)),
    dims=dict(top_r=r(4.75)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [-4.75, 9.45],
                    [-4.75, -6.0],
                    [-4.1, -8.2],
                    [-2.4, -9.2],
                    [0, -9.45],
                    [2.4, -9.2],
                    [4.1, -8.2],
                    [4.75, -6.0],
                    [4.75, 9.45],
                ],
                h=1.5,
            ),
            dict(box=[9.5, 9.0, 2.0], r=0.4, at=[0, 4.9, 1.5]),
        ],
        c="drw",
        src="DR",
        tol=0.4,
    ),
    look=dict(type="hinge"),
    material="milky nylon",
    colour="#dfe2e4",
    finish="matt, translucent",
    refs=[("DR", "outline"), ("BACK", "milky clip with its screw"), ("SHEET", "maker picture")],
    build=["Flat clip with a round top; its lower half is bent out so that the cord can be held."],
    unknown=["shape seen from the side"],
)
P.part(
    "rca",
    "Phono socket",
    "socket",
    dict(
        dia=r(8.3, "outer ring of the socket", 0.3),
        protrude=ph(8.0, "BACK", "how far the ring stands out", 1.5),
        recess_dia=r(11.0, "printed ring or washer", 0.4),
    ),
    look=dict(type="socket", style="rca"),
    material="nickel plated shell, coloured insulator",
    colour="#c9c7c0",
    finish="bright metal",
    standard="rca-jack",
    refs=[("DR", "circles"), ("BACK", "white, red and orange"), ("PAGE", "spare part RCA 2 pin")],
    build=["Use the shared RCA socket.", "Insulator white (L), red (R), orange (digital)."],
)
P.part(
    "mini_jack",
    "FADER mini jack",
    "socket",
    dict(dia=r(6.0), protrude=est(0.6, "flush black sleeve", 0.4), recess_dia=r(7.4)),
    dims=dict(hole_dia=r(3.6)),
    look=dict(type="socket", style="jack_3_5mm"),
    material="black plastic",
    colour="#0b0b0c",
    finish="satin",
    standard="jack-3-5mm",
    refs=[("DR", "three circles"), ("BACK", "all black jack")],
    build=["Black sleeve with a 3.6 mm hole."],
)
P.part(
    "rj45",
    "LINK network socket",
    "socket",
    dict(w=r(16.5), hgt=r(14.3), protrude=est(0.3, "metal frame flush with the sheet", 0.3)),
    dims=dict(opening_z0=r(56.3), opening_z1=r(67.0)),
    look=dict(type="socket", style="rj45"),
    material="nickel plated shell, black inside",
    colour="#cfccc4",
    finish="bright metal",
    standard="rj45-jack",
    refs=[("DR", "shell and opening"), ("BACK", "metal shell, latch at the top")],
    build=["Use the shared RJ45 socket, latch upward."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=r(10.4), hgt=r(10.0), protrude=est(0.3, "flush with the sheet", 0.3)),
    look=dict(type="socket", style="usb_b"),
    material="steel shell, orange tongue",
    colour="#d9d6ce",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("DR", "shell and tongue"), ("BACK", "orange inside")],
    build=["Use the shared USB-B socket with an orange inside."],
)
P.part(
    "ac_inlet",
    "AC inlet, 2 pins",
    "socket",
    dict(w=r(19.0), hgt=r(11.4), protrude=est(1.0, "frame just outside the sheet", 0.5)),
    dims=dict(body_w=r(16.5), body_h=r(8.2)),
    look=dict(type="socket", style="iec_c8"),
    material="black plastic, metal pins",
    colour="#101011",
    finish="satin",
    standard="iec-c8-inlet",
    refs=[("DR", "frame and figure-eight opening"), ("BACK", "two pins")],
    build=["Use the shared C8 inlet; one side of the opening is square, the other round."],
)
P.part(
    "power_switch",
    "POWER switch",
    "switch",
    dict(w=r(15.6), hgt=r(12.0), protrude=est(2.0, "the button stays inside its frame when it is on", 1.0)),
    dims=dict(frame_w=r(20.6), frame_h=r(17.6), field_w=r(28.5), field_h=r(17.6)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -1], [0, 1.4], [0.4, 2.0]], w=15.6, d=12.0, r=0.6),
            dict(
                xy=[[-10.3, -8.8], [10.3, -8.8], [10.3, 8.8], [-10.3, 8.8]],
                holes=[[[-8.2, -6.4], [8.2, -6.4], [8.2, 6.4], [-8.2, 6.4]]],
                h=2.4,
                at=[0, 0, -1.0],
            ),
        ],
        c="drw",
        src="DR",
        tol=0.4,
    ),
    look=dict(type="switch", style="push"),
    material="black plastic",
    colour="#131314",
    finish="satin",
    motion=dict(kind="press", axis="y", travel_mm=est(3.0, "usual push switch", 1.0)),
    refs=[("DR", "frame and button"), ("BACK", "button in its frame")],
    build=["Square frame, square button."],
)
P.part(
    "rear_peg",
    "Bright peg in a small hole beside the USB B lettering",
    "other",
    dict(
        w=ph(2.2, "BACK", "rear laid flat", 0.5),
        hgt=ph(2.8, "BACK", "rear laid flat", 0.6),
        protrude=est(0.3, "just out of its hole", 0.3),
    ),
    look=dict(type="vent"),
    material="metal or white plastic (est)",
    colour="#cfd2d4",
    finish="bright, upper half in the shade",
    refs=[("BACK", "white spot right of (PC/MIDI)"), ("SHEET", "the same spot in the maker picture of the rear")],
    build=["Small bright block, dark gap above it."],
    unknown=["what it is: the drawing does not show it"],
)
P.part(
    "kensington",
    "Security slot",
    "other",
    dict(w=r(8.0), hgt=r(4.0), protrude=est(0.2, "bright edge of the hole", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-4, -2], [4, -2], [4, 2], [-4, 2]], holes=[[[-3.5, -1.5], [3.5, -1.5], [3.5, 1.5], [-3.5, 1.5]]], h=0.2)
        ],
        c="drw",
        src="DR",
        tol=0.3,
    ),
    look=dict(type="vent"),
    material="bare metal edge",
    colour="#b9b9ba",
    finish="bright",
    refs=[("DR", "slot"), ("BACK", "slot with a bright edge")],
    build=["Rounded slot with a bare edge."],
)
P.part(
    "side_groove",
    "Side plate, joint lines",
    "panel",
    dict(
        w=s(221.0, "from y 71 to 292"),
        hgt=s(51.6, "from 26.4 to 78.0", 0.4),
        protrude=est(0.3, "the plate lies flush, a dark line above and below it", 0.3),
    ),
    dims=dict(gap=ph(1.2, "TEASER+SCHRAEG", "dark line above and below", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[220.0, 49.0, 0.3]),
            dict(box=[220.6, 1.2, 0.05], at=[0, -25.2, 0], colour="#030303"),
            dict(box=[220.6, 1.2, 0.05], at=[0, 25.2, 0], colour="#030303"),
        ],
        c="drw",
        src="DS",
        tol=0.5,
    ),
    look=dict(type="plate"),
    material="painted sheet or resin (est)",
    colour="#151517",
    finish="satin black",
    refs=[
        ("DS", "plate and lettering"),
        ("TEASER", "left end laid flat through the solved camera"),
        ("SCHRAEG", "right end laid flat through the solved camera"),
    ],
    build=["Flat plate between two dark lines.", "Five screws: two at each end, one in the middle below."],
    unknown=["thickness"],
)

# ---- front ----------------------------------------------------------------------------------------------------------------
arc_y = lambda x: 366.0 - 366.0 + (755.2 - math.sqrt(755.2**2 - (x) ** 2))


def bowed(x0, x1, h, deep, k=24):
    X = [x0 + (x1 - x0) * i / k for i in range(k + 1)]
    return [[x, -arc_y(x)] for x in X] + [[x, -arc_y(x) - deep] for x in X[::-1]]


P.part(
    "light_bar",
    "Light strip in the front",
    "light",
    dict(w=f(120.8, "from x 102.6 to 223.4"), d=est(2.0, "let into the front", 1.0), h=f(3.8, "from 54.9 to 58.7")),
    profile=dict(
        kind="solids",
        base="54.9 above the desk; y 366 is the front",
        solids=[dict(xy=bowed(-60.4, 60.4, 3.8, 2.0), h=3.8)],
        c="drw",
        src="DF",
        tol=0.3,
    ),
    look=dict(type="lamp"),
    light=dict(colour="#3a6cff", where="whole strip"),
    material="milky resin",
    colour="#b9bcc0",
    finish="matt, light grey when off",
    refs=[("DF", "outline"), ("FRONTAL", "light grey when off"), ("SCHRAEG", "follows the bend of the front")],
    build=["Bent strip with round ends, flush with the front."],
    unknown=["colour when lit was not seen in a photo"],
)
P.part(
    "disc_slot",
    "Disc slot",
    "other",
    dict(
        w=f(128.6, "from x 98.7 to 227.3"),
        hgt=f(15.4, "from 21.1 to 36.5"),
        protrude=est(0.5, "dark lips inside the opening", 0.5),
    ),
    dims=dict(slot_h=f(6.0), notch_w=f(57.0), notch_z=f(21.1), lip_z=f(33.4)),
    profile=dict(
        kind="solids",
        base="x 163, z 28.8; 12 mm behind the front",
        solids=[
            dict(xy=[[-x, 28.8 - 16.3 - z] for x, z in SLOT], h=0.5),
            dict(box=[124.0, 1.2, 1.5], at=[0, -4.6, 0.5], colour="#1f1f20"),
        ],
        c="drw",
        src="DF",
        tol=0.4,
    ),
    look=dict(type="vent", style="disc_slot"),
    material="felt lips in a black frame (est)",
    colour="#060606",
    finish="matt",
    detail=["A round notch below the middle lets you take the disc; it is a smooth hollow that gets shallower toward its edge."],
    refs=[("DF", "outline"), ("DF2", "front panel drawing"), ("FRONTAL", "slot and notch"), ("TEASER", "slot from the left")],
    build=["Slot through the front with a dark back.", "Hollow notch below its middle."],
    unknown=["shape of the hollow in depth"],
)

# ---- jog ------------------------------------------------------------------------------------------------------------------
jz = lambda v, how, tol=0.6: photo(v, "AF+TEASER+SCHRAEG", how, tol)
sector = lambda r0, r1, a0, a1, k=16: [
    [round(q * math.sin(math.radians(a)), 3), round(-q * math.cos(math.radians(a)), 3)]
    for q, A in ((r0, range(k + 1)), (r1, range(k, -1, -1)))
    for a in [a0 + (a1 - a0) * i / k for i in A]
]
P.part(
    "jog_base",
    "Fixed ring round the jog",
    "ring",
    dict(dia=t(247.2), h=jz(2.4, "groove at 88.0, flat ring at 90.4", 0.5)),
    dims=dict(
        opening_dia=t(247.2),
        ring_outer_dia=t(240.4),
        light_ring_outer_dia=t(220.0),
        bevel_dia=jz(242.8, "bright bevel, straight in the picture at 88.0", 0.5),
        torque_slot_w=t(5.6),
        torque_slot_a0=t(55.0, "degrees from the rear edge, clockwise", 0.5),
        torque_slot_a1=t(72.5, "degrees from the rear edge, clockwise", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="2.4 below the top face",
        solids=[
            dict(rz=[[100, -5], [123.55, -5], [123.55, 0.1], [121.4, 0.1], [120.2, 2.4], [110.2, 2.4], [110.2, -5], [100, -5]]),
            dict(xy=sector(110.6, 123.4, 52.9, 73.6), holes=[sector(115.4, 121.0, 55.0, 72.5)[::-1]], h=2.6),
            dict(xy=sector(115.0, 121.4, 54.6, 72.9), h=0.6, at=[0, 0, -0.1], colour="#060606"),
        ],
        c="drw",
        src="DT",
        tol=0.4,
    ),
    look=dict(type="ring"),
    material="painted resin (est)",
    colour="#17171a",
    finish="satin black, the bevel shines",
    detail=[
        "A flat ring level with the top panel, then a bright bevel and a groove 3 mm wide.",
        "At the right the ring grows outward into a frame for the torque slider; the groove runs round that frame.",
    ],
    refs=[
        ("DT", "circles and frame of the torque slider"),
        ("AF", "ring, bevel and groove"),
        ("TORQ", "frame of the torque slider"),
        ("PLAYCU", "groove and bevel"),
    ],
    build=["Revolve the ring.", "Add the frame with its curved slot."],
    unknown=["how deep the groove is below 88.0"],
)
TOUCH = sector(125.9, 129.0, 167.4, 192.6)
P.part(
    "touch_lamp",
    "Touch sensor lamp",
    "light",
    dict(
        w=t(56.6, "from x 134.7 to 191.3"),
        d=t(6.2, "bent strip 3.1 wide, with the height of its arc"),
        h=s(2.3, "it fills the rear bevel of the raised step", 0.6),
    ),
    dims=dict(arc_r0=t(125.9, "round the jog centre"), arc_r1=t(129.0), arc_half_deg=t(12.6, None, 0.3)),
    profile=dict(
        kind="solids",
        base="top face; x and y from the jog centre",
        solids=[
            dict(
                xy=TOUCH,
                h=4,
                at=[0, 0, -0.5],
                within=dict(
                    rz=[[124.0, -1.0], [124.0, 0.0], [125.9, 0.0], [129.0, 2.3], [131.0, 3.784], [131.0, -1.0], [124.0, -1.0]]
                ),
            )
        ],
        c="drw",
        src="DT",
        tol=0.4,
    ),
    look=dict(type="lamp"),
    light=dict(colour="#ff4a2a", where="whole strip, red while the top of the jog is touched"),
    material="dark see-through resin (est)",
    colour="#1a1416",
    finish="as good as black when off",
    refs=[("DT", "outline"), ("FLAT", "glows red"), ("TEASER", "dark when off")],
    build=["Bent strip that carries on the rear bevel of the raised step, right in front of the jog."],
    unknown=["surface when off: no close-up"],
)
P.part(
    "jog_light",
    "Light ring round the jog",
    "ring",
    dict(dia=t(220.0), h=jz(3.0, "outer edge at 90.4, inner edge near 87.5 where the jog hides it", 0.8)),
    dims=dict(
        inner_dia=t(204.0),
        edge_line_dia=t(216.0),
        lamp_count=photo(48, "FLAT", "counted as the beat of the brightness round the lit ring", 0),
    ),
    profile=dict(
        kind="solids",
        base="87.4 above the desk",
        solids=[dict(rz=[[100.5, -2], [110.1, -2], [110.1, 3.0], [108.0, 3.0], [101.0, 0.2], [100.5, 0], [100.5, -2]])],
        c="photo",
        src="AF+TEASER+SCHRAEG",
        tol=0.8,
    ),
    look=dict(type="ring"),
    light=dict(
        colour="#4f7dff",
        where="whole ring; the playback point is red, the cue point purple; the colours can be changed in the Utility menu",
    ),
    material="milky resin",
    colour="#b4b7b9",
    finish="matt, light grey when off",
    refs=[
        ("DT", "circles"),
        ("AF", "light grey ring"),
        ("JOGLIT", "lit blue with red spots"),
        ("TORQ", "lamps behind it, about 9 mm apart"),
    ],
    build=["Ring that slopes down toward the jog."],
    unknown=["true slope: only its outer edge is measured"],
)
rot = lambda L, a: [
    [
        round(x * math.cos(math.radians(a)) - y * math.sin(math.radians(a)), 3),
        round(x * math.sin(math.radians(a)) + y * math.cos(math.radians(a)), 3),
    ]
    for x, y in L
]
COMMA = [
    [(130 + u / 26) - 163, (285 + v / 26) - 215]
    for u, v in [
        (57, 355),
        (62, 330),
        (85, 315),
        (130, 310),
        (240, 314),
        (380, 332),
        (520, 348),
        (680, 364),
        (856, 370),
        (1000, 364),
        (1200, 340),
        (1370, 303),
    ]
]
tail = lambda rr, a: [rr * math.sin(math.radians(a)), -rr * math.cos(math.radians(a))]
COMMA += [
    tail(83.75, 162),
    tail(83.7, 157),
    tail(83.8, 153.6),
    tail(84.3, 153.2),
    tail(84.8, 153.6),
    tail(84.95, 157),
    tail(85.15, 162),
    tail(85.4, 166),
]
COMMA += [
    [(130 + u / 26) - 163, (285 + v / 26) - 215]
    for u, v in [
        (1200, 385),
        (1000, 413),
        (856, 430),
        (700, 458),
        (620, 485),
        (580, 515),
        (560, 545),
        (575, 600),
        (610, 645),
        (680, 695),
        (728, 712),
        (725, 730),
        (705, 735),
        (590, 708),
        (470, 670),
        (380, 632),
        (270, 575),
        (180, 515),
        (110, 455),
        (75, 405),
    ]
]
SC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scoop.json")))


def flank(u, v, w, k=0):
    """a place on the 45 degree flank in jog coordinates: u = mm along the edge clockwise at r 92.2, v = mm down the slope from r 86.5, w = mm above it; k = which eighth"""
    a = math.radians(190.0 + 45 * k) + u / 92.2
    rr = 86.5 + v / math.sqrt(2) + w / math.sqrt(2)
    return [
        round(rr * math.sin(a), 3),
        round(-rr * math.cos(a), 3),
        round(102.25 - 86.5 - v / math.sqrt(2) + w / math.sqrt(2), 3),
    ]


def spindle(q, k):
    """a turned body that is taken away: its axis runs from a to b above the flank"""
    a, b = flank(*q["a"], k), flank(*q["b"], k)
    ln = math.dist(a, b)
    m = len(q["r"]) - 1
    pts = []
    for i in range(3 * m + 1):
        g = i / 3
        g0 = min(m - 1, int(g))
        f0 = g - g0
        R = q["r"]
        p0, p1, p2, p3 = R[max(0, g0 - 1)], R[g0], R[g0 + 1], R[min(m, g0 + 2)]
        pts.append(
            [
                round(
                    max(
                        0.01,
                        0.5
                        * (
                            2 * p1
                            + (p2 - p0) * f0
                            + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f0**2
                            + (3 * p1 - p0 - 3 * p2 + p3) * f0**3
                        ),
                    ),
                    3,
                ),
                round(ln * g / m, 3),
            ]
        )
    return dict(rz=[[0, 0]] + pts + [[0, pts[-1][1]]], at=a, axis=[round((b[i] - a[i]) / ln, 5) for i in range(3)], cut=True)


TUBE = 4.0
groove_tail = lambda k: dict(
    path=[flank(u, v, math.sqrt((TUBE / 2) ** 2 - h * h), k) for u, v, h in SC["tail"]], dia=TUBE, cut=True
)


def bowl(a):
    """an oval bowl 16.4 along the edge, 14.85 down the slope, 2.1 deep: a barrel that lies along the edge"""
    q = math.radians(a)
    up = 14.2 - 2.1
    rr = 92.2 + up / math.sqrt(2)
    z = 10.05 + up / math.sqrt(2)
    return dict(
        rz=[[0, 0]]
        + [[round(14.2 - 18.2 + math.sqrt(18.2**2 - v * v), 3), round(v + 10.5, 3)] for v in [-10.5 + 1.5 * i for i in range(15)]]
        + [[0, 21.0]],
        at=[round(rr * math.sin(q) - 10.5 * math.cos(q), 3), round(-rr * math.cos(q) - 10.5 * math.sin(q), 3), round(z, 3)],
        axis=[round(math.cos(q), 5), round(math.sin(q), 5), 0],
        cut=True,
    )


CONE = [[0, -0.5], [102.25, -0.5], [102.25, 0], [87.65, 14.6], [85.9, 16.4], [83.9, 18.3], [0, 18.3]]
P.part(
    "jog_wheel",
    "Jog wheel",
    "jog",
    dict(
        dia=s(204.5, "foot of the cone, 102.25 radius in both elevations"),
        top_dia=s(167.8),
        h=s(18.3, "height of the drawn outline in both elevations; the photos give 18.3 as well", 0.4),
    ),
    dims=dict(
        hub_print_dia=t(70.1),
        flange_dia=t(204.0),
        cone_angle_deg=s(45.0, None, 0.5),
        rim_inner_dia=t(165.0),
        plate_dia=t(162.0),
        dimple_count=t(16, "counted", 0),
        dimple_w=t(16.4, "along the edge; the unrolled photos give 16.2", 0.4),
        dimple_slope_len=t(14.85, "down the slope, 10.5 in plan; the unrolled photos give 14.8", 0.4),
        dimple_spacing_deg=t(13.1, "photos 13.0", 0.3),
        dimple_centre_r=t(92.2),
        dimple_angles_deg=[t(27.0, "and every 45 degrees", 0.5), t(40.1, "and every 45 degrees", 0.5)],
        dimple_depth=photo(
            2.1,
            "TEASER+FRONTAL+SCHRAEG",
            "brightness across the bowl compared with the brightness of the flank at the same slant: radius 16 to 20 in the clear cases",
            0.5,
        ),
        scoop_count=t(8, "counted", 0),
        scoop_depth=photo(
            2.4,
            "TEASER+FRONTAL+SCHRAEG",
            "at its deepest, 4 mm behind the nose; the same comparison agrees best between 2.4 and 3.0",
            0.6,
        ),
        scoop_len=t(28.0, "nose to the tip of the short horn, along the edge; photos 28"),
        scoop_tail_len=t(53.0, "from its middle to the end of the thin tail"),
        scoop_tail_w=t(2.0, "2.9 at its root, 1.8 at its end", 0.4),
        centre_above_desk=jz(106.0, "top edge above the desk; straight line in the unrolled pictures", 0.5),
    ),
    profile=dict(
        kind="solids",
        base="87.7 above the desk, 2.6 below the top face",
        solids=[dict(rz=CONE)]
        + [spindle(q, k) for k in range(8) for q in SC["spindles"]]
        + [groove_tail(k) for k in range(8)]
        + [bowl(a + 45 * k) for k in range(8) for a in (27.0, 40.1)]
        + [dict(rz=[[0, 17.0], [81.0, 17.0], [81.0, 18.35], [0, 18.35]], colour="#1b1b1c")],
        c="drw",
        src="DT+DF+DS",
        tol=0.4,
    ),
    look=dict(type="jog_wheel", style="jog_large dimpled", top_color="#1b1b1c", rim_color="#1a1a1b"),
    material="resin",
    colour="#1a1a1b",
    finish="matt black; the flat top has a fine record-like grain",
    detail=[
        "A cone of 45 degrees with a flat top.",
        "Eight times round: two smooth oval bowls and one crescent-shaped scoop with a blunt nose, a short horn that points down and a long thin tail that runs along the upper edge over the next pair of bowls.",
        "They are hollows, not bumps: with light from above the lower half of a bowl is bright, with only the ring below it lit the upper half is (AF), and the drawing shows the scoops as dents in the outline.",
        "Every scoop is soft inside: its bottom runs from the nose and forks into tail and horn. The profile makes it from four turned bodies and a tube that are taken away; the drawn outline is kept to 5 % of its area. Its edge against the flank is crisp.",
        "Outline of one scoop, x and y from the jog centre: " + json.dumps([[round(a, 1), round(b, 1)] for a, b in COMMA]) + ".",
        "The hub print is 70 mm wide with two rings of eight hook-shaped swirls. It is a matter of gloss: in the photos the field is dark with lighter swirls, in the straight-on maker picture the field is grey with dark swirls and a dark middle.",
        "The jog does not turn by itself: it is a static platter (data sheet).",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=None, touch="the top feels the hand"),
    refs=[
        ("DT", "circles, hollows and scoops from above"),
        ("DF", "cone from the front"),
        ("DS", "cone from the side"),
        ("JOGCU", "hollows and scoops close up"),
        ("TEASER", "whole jog"),
        ("AF", "whole jog from above"),
    ],
    build=[
        "Revolve the cone.",
        "Cut 16 smooth oval bowls and 8 soft scoops.",
        "Set the flat top plate 162 mm wide.",
        "Print the hub.",
    ],
    unknown=["true depth of the hollows and scoops", "bearing"],
)
P.part(
    "torque_cap",
    "Torque slider cap",
    "switch",
    dict(w=t(5.0), d=t(9.3), h=ph(1.6, "TORQ", "stands just above the frame", 0.8)),
    dims=dict(gap_w=t(0.7), track_r=t(118.3), step_count=t(5, "dots", 0)),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, -2], [0, 1.2], [0.4, 1.6]], w=5.0, d=9.3, r=0.4),
            dict(box=[6, 0.8, 1.2], at=[0, 0, 0.9], cut=True),
        ],
        c="drw",
        src="DT",
        tol=0.4,
    ),
    look=dict(type="switch", style="slide"),
    material="black plastic",
    colour="#202021",
    finish="satin",
    motion=dict(kind="slide along an arc round the jog centre", range_deg=t(16.0, "first to last dot", 1.0), positions=5),
    refs=[("DT", "plan"), ("TORQ", "cap with a groove across its middle"), ("M6", "TORQUE ADJUST")],
    build=["Small block with a groove across the middle.", "It runs on a circle of 118.3 mm radius."],
)

# ---- display --------------------------------------------------------------------------------------------------------------
LEAN = math.degrees(math.atan2(105.48 - 121.54, 97.93 - 37.16)) * -1
P.plane(
    "screen",
    (s(105.1), s(35.7), s(121.65, "glass face carried on to its rear edge")),
    s(round(LEAN, 2), "121.27 at y 37.2 to 105.21 at y 97.9", 0.3),
    (t(115.8), t(66.0)),
    "DS",
    "the display glass",
)
P.plane("hood", (f(102.1), s(6.3), f(122.3)), 0.0, (f(121.8), s(23.9)), "DF", "flat top of the display housing")
P.plane("source_keys", (f(102.1), s(6.3), f(123.85)), 0.0, (f(121.8), s(23.9)), "DF", "top of the four source keys")
HOOD = [
    [4.9, 90.0],
    [6.55, 120.4],
    [7.1, 121.6],
    [8.2, 122.15],
    [9.8, 122.3],
    [30.2, 122.4],
    [101.4, 103.2],
    [104.0, 102.6],
    [105.0, 101.6],
    [105.5, 100.4],
    [106.3, 90.0],
]
P.part(
    "display_housing",
    "Display housing",
    "bezel",
    dict(w=f(124.2, "at the foot, from x 100.9 to 225.1"), d=s(101.4, "from y 4.9 to 106.3"), h=f(32.0, "from 90.3 to 122.3")),
    dims=dict(
        top_w=f(121.8),
        top_flat_y1=s(30.2),
        slope_deg=s(round(LEAN, 2)),
        glass_seat_deg=s(round(LEAN, 2)),
        front_arc_r=t(124.6, "front edge follows the jog ring"),
        side_corner_r=t(2.0),
    ),
    profile=dict(
        kind="solids",
        base="top face; x 163, y 55.6",
        solids=[
            dict(
                side=[[a - 55.6, b - 90.3] for a, b in HOOD],
                w=130,
                within=dict(
                    pts=[
                        [-62.1, -0.4],
                        [62.1, -0.4],
                        [60.6, 30.1],
                        [60.0, 31.2],
                        [58.6, 32.0],
                        [-58.6, 32.0],
                        [-60.0, 31.2],
                        [-60.6, 30.1],
                    ],
                    d=140,
                ),
            ),
            dict(cyl=[249.2, 60], at=[0, 215.0 - 55.6, -5], cut=True),
        ]
        + [dict(box=[17.7, 9.7, 5], r=2.4, at=[x - 163.0, 19.5 - 55.6, 30.6], cut=True) for x in (125.5, 150.5, 175.5, 200.5)],
        c="drw",
        src="DS+DF+DT",
        tol=0.4,
    ),
    look=dict(type="bezel"),
    material="painted resin (est)",
    colour="#131314",
    finish="glossier than the top panel, fine sparkle",
    detail=[
        "Flat top with four source keys, then a face that leans 14.8 degrees down to the player.",
        "Its front edge is hollowed so that it follows the jog ring.",
        "The rear wall leans in and carries the maker lettering.",
    ],
    refs=[
        ("DS", "outline from the side"),
        ("DF", "outline from the front"),
        ("DT", "plan with the curved front edge"),
        ("DISP", "housing close up"),
        ("BACK", "rear wall"),
    ],
    build=[
        "Side outline pulled across, narrowed by the front outline.",
        "Hollow the front edge with the jog ring.",
        "Cut the four key openings and let in the glass.",
    ],
    unknown=["how it is fixed to the top panel"],
)
GL = [[round(x - 163.0, 2), round((y - 67.6) / math.cos(math.radians(LEAN)), 2)] for x, y in OUT["glass"]]
P.part(
    "display_glass",
    "Display glass",
    "display",
    dict(
        w=t(115.8, "from x 105.1 to 220.9"), d=t(66.0, "63.8 in plan, on the slope"), h=s(0.9, "it stands 0.9 above the housing")
    ),
    dims=dict(top_corner_r=t(2.8), lower_arc_r=t(128.6)),
    profile=dict(kind="solids", solids=[dict(xy=GL, h=0.9)], c="drw", src="DT+DS", tol=0.3),
    look=dict(type="display", color="#0a0506"),
    light=dict(colour="#ffe9d6", where="white and red signs of the vacuum fluorescent display behind the glass"),
    material="tinted acrylic",
    colour="#0b0708",
    finish="gloss, dark with a red-brown tint",
    detail=[
        "Lower edge bent round the jog.",
        "In use: track number, time, pitch, waveform and one or two lines of text in white, frames and small signs in red.",
        "When off it looks nearly black; the unlit red filter shows as a dark red field.",
    ],
    refs=[("DT", "outline"), ("DS", "slope and thickness"), ("DISP", "lit"), ("M9", "every sign of the display")],
    build=["Dark glossy sheet on the slope.", "Live content behind it: see display in the dossier."],
    unknown=["exact place of the lit field behind the glass"],
)

# ---- keys and knobs --------------------------------------------------------------------------------------------------------
MILK, INK, RUB = "#dde3e6", "#3b3b3e", "#19191a"


def shape(w, d, cr, h, edge=0.45, left=None, right=None):
    """a key as solids; left or right = radius of that side when it is rounder than the rest"""
    if left or right:
        k, big = 7, left or right
        L = [
            [-w / 2 + q - q * math.cos(a), -d / 2 + q - q * math.sin(a)]
            for q in ((left or cr),)
            for a in [i * math.pi / 2 / k for i in range(k + 1)]
        ]
        L += [
            [w / 2 - q + q * math.sin(a), -d / 2 + q - q * math.cos(a)]
            for q in ((right or cr),)
            for a in [i * math.pi / 2 / k for i in range(k + 1)]
        ]
        L += [
            [w / 2 - q + q * math.cos(a), d / 2 - q + q * math.sin(a)]
            for q in ((right or cr),)
            for a in [i * math.pi / 2 / k for i in range(k + 1)]
        ]
        L += [
            [-w / 2 + q - q * math.sin(a), d / 2 - q + q * math.cos(a)]
            for q in ((left or cr),)
            for a in [i * math.pi / 2 / k for i in range(k + 1)]
        ]
        L = [[round(a, 3), round(b, 3)] for a, b in L]
        s1 = 1 - 2 * edge / w
        return [
            dict(xy=L, h=h + 2.0 - edge, at=[0, 0, -2.0]),
            dict(xy=[[round(a * s1, 3), round(b * (1 - 2 * edge / d), 3)] for a, b in L], h=edge, at=[0, 0, h - edge]),
        ]
    return [dict(inset=[[0, -2.0], [0, h - edge], [edge, h]], w=w, d=d, r=cr)]


KH = f(1.5, "key tops at 91.8, top face at 90.3")


def key(id, name, w, d, ow, od, cr, colour, refs, light=None, finish=None, h=KH, left=None, right=None, **kw):
    milk = colour == MILK
    P.part(
        id,
        name,
        "button",
        dict(w=t(w), d=t(d), h=h),
        dims=dict(
            dict(corner_r=t(cr), top_edge=f(0.3)),
            **(dict(opening_w=t(ow), opening_d=t(od), opening_corner_r=t(min(cr + 1.4, od / 2))) if ow else {}),
            **(dict(outer_end_r=t(left or right)) if left or right else {}),
        ),
        profile=dict(
            kind="solids", base="top face", solids=shape(w, d, cr, n(h), left=left, right=right), c="drw", src="DT+DF", tol=0.3
        ),
        look=dict(
            type="button",
            style="milky" if milk else "rubber",
            photo_color=colour,
            cap_color=colour,
            **({"light": light} if light else {}),
        ),
        light=dict(colour=light, where="the whole key glows; off it is milky white") if light else None,
        material="milky translucent resin" if milk else "black rubber",
        colour=colour,
        finish=finish or ("matt, milky white when off, dark lettering" if milk else "matt black, white lettering"),
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "key over a tact switch", 0.5)),
        refs=refs,
        build=["Rounded block with a small top bevel.", "Opening 1.4 mm larger all round."],
        unknown=["travel"],
        **kw,
    )


def round_key(id, name, dia, hole, colour, refs, light=None, h=KH, **kw):
    milk = colour == MILK
    P.part(
        id,
        name,
        "button",
        dict(dia=t(dia), h=h),
        dims=dict(opening_dia=t(hole), top_edge=f(0.3)),
        profile=dict(
            kind="solids",
            base="top face",
            solids=[dict(rz=[[0, -2.0], [dia / 2, -2.0], [dia / 2, n(h) - 0.4], [dia / 2 - 0.4, n(h)], [0, n(h)]])],
            c="drw",
            src="DT+DF",
            tol=0.3,
        ),
        look=dict(
            type="button",
            style="milky" if milk else "rubber",
            photo_color=colour,
            cap_color=colour,
            **({"light": light} if light else {}),
        ),
        light=dict(colour=light, where="the whole key glows; off it is milky white") if light else None,
        material="milky translucent resin" if milk else "black rubber",
        colour=colour,
        finish="matt, milky white when off" if milk else "matt black",
        motion=dict(kind="press", axis="z", travel_mm=est(0.8, "key over a tact switch", 0.5)),
        refs=refs,
        build=["Low round key.", "Round opening 1.4 mm larger all round."],
        unknown=["travel"],
        **kw,
    )


BLUE = "#3f7bff"
key(
    "key_loop",
    "Loop and hot cue key, milky",
    18,
    12,
    20.74,
    14.74,
    2.5,
    MILK,
    [("DT", "plan"), ("DS", "height"), ("LOOPCU", "unlit"), ("USBCU", "side of the keys")],
    light=BLUE,
)
key(
    "key_loop_black",
    "EXIT/RELOOP and CLR key, black",
    18,
    12,
    20.74,
    14.74,
    2.5,
    RUB,
    [("DT", "plan"), ("LOOPCU", "black keys"), ("USBCU", "side of the keys")],
)
key("key_auto", "AUTO LOOP key", 18, 8, 20.74, 10.74, 1.7, MILK, [("DT", "plan"), ("AUTOCU", "close up")], light=BLUE)
key("key_halve", "Loop - key", 18, 8, 20.74, 10.74, 1.7, RUB, [("DT", "plan"), ("AUTOCU", "close up")], left=3.95)
key("key_double", "Loop + key", 18, 8, 20.74, 10.74, 1.7, RUB, [("DT", "plan"), ("AUTOCU", "close up")], right=3.95)
key(
    "key_shift",
    "SHIFT key",
    18,
    8,
    20.74,
    10.74,
    1.7,
    "#e9e4d2",
    [("DT", "plan"), ("SLIPCU", "close up"), ("NAVI", "ivory key")],
    finish="matt ivory, dark lettering",
)
P.parts["key_shift"]["material"] = "ivory resin"
key(
    "key_reverse",
    "REVERSE and VINYL key",
    16,
    8,
    18.74,
    10.74,
    1.7,
    MILK,
    [("DT", "plan"), ("REVCU", "REVERSE lit"), ("TORQ", "VINYL lit blue")],
    light=BLUE,
)
key("key_hotlist", "HOT LIST key", 14, 8, 16.74, 10.74, 3.95, RUB, [("DT", "plan"), ("NAVI", "close up")])
key("key_back", "BACK key", 13, 11, 15.74, 13.74, 1.6, RUB, [("DT", "plan"), ("NAVI", "close up")], left=5.4)
key("key_enter", "Forward key", 13, 11, 15.74, 13.74, 1.6, RUB, [("DT", "plan"), ("NAVI", "close up")], right=5.4)
key(
    "key_seek_l",
    "Search and pitch bend key, left half",
    12.5,
    11,
    None,
    None,
    1.6,
    RUB,
    [("DT", "plan"), ("SEARCH", "search keys in their well"), ("PITCHCU", "pitch bend keys")],
    left=5.4,
)
key(
    "key_seek_r",
    "Search and pitch bend key, right half",
    12.5,
    11,
    None,
    None,
    1.6,
    RUB,
    [("DT", "plan"), ("SEARCH", "search keys in their well"), ("PITCHCU", "pitch bend keys")],
    right=5.4,
)
P.part(
    "source_key",
    "Source key (CD, USB, LINK, MIDI)",
    "button",
    dict(w=t(15.0), d=t(7.0), h=f(1.55, "from 122.3 to 123.85; four photos put the top at 123.5", 0.4)),
    dims=dict(opening_w=t(17.74), opening_d=t(9.74), corner_r=t(1.2), top_edge=f(0.5)),
    profile=dict(
        kind="solids", solids=[dict(inset=[[0, -1.5], [0, 1.05], [0.5, 1.55]], w=15, d=7, r=1.2)], c="drw", src="DT+DF", tol=0.2
    ),
    look=dict(type="button", style="milky", photo_color=MILK, cap_color=MILK, light=BLUE),
    light=dict(colour=BLUE, where="the chosen source is blue, the others stay milky white"),
    material="milky translucent resin",
    colour=MILK,
    finish="matt, dark lettering",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "key over a tact switch", 0.5)),
    refs=[("DT", "plan"), ("DF", "height"), ("DISP", "CD lit blue")],
    build=["Rounded block in its opening of the display housing."],
)
round_key(
    "key_small",
    "Small round key, black, 8 mm",
    8.0,
    10.74,
    RUB,
    [("DT", "plan"), ("NAVI", "four keys in a row"), ("BANKCU", "MIDI BANK 2")],
)
round_key(
    "key_usb_eject", "USB eject key", 6.0, 8.74, RUB, [("DT", "plan"), ("USBCU", "key beside the USB port")], maker_part=None
)
round_key(
    "key_sync",
    "SLIP and BPM SYNC key",
    11.0,
    13.74,
    MILK,
    [("DT", "plan"), ("TORQ", "SLIP lit red"), ("PLAYCU", "BPM SYNC unlit")],
    light="#ff5a66",
)
round_key("key_tap", "TAP key", 15.0, 17.74, RUB, [("DT", "plan"), ("PITCHCU", "TAP close up")])
P.part(
    "key_disc_eject",
    "DISC EJECT key",
    "button",
    dict(dia=t(11.0), h=ph(2.0, "AF+SCHRAEG+TEASER+FRONTAL", "upper part; its top lies 1.0 below the top panel", 0.4)),
    dims=dict(
        opening_dia=t(14.72),
        dish_foot_dia=t(11.8, None, 0.4),
        top_below_panel=ph(1.0, "AF+SCHRAEG+TEASER+FRONTAL", "the sign on the key seen by four solved cameras lies at 89.3", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="87.3 above the desk",
        solids=[
            dict(rz=[[0, 0], [5.5, 0], [5.5, 1.6], [5.1, 2.0], [0, 2.0]]),
            dict(
                rz=[[5.8, 0.4], [7.4, 0.4], [7.4, 3.0], [7.2, 3.0], [6.7, 2.7], [6.2, 1.9], [5.9, 1.0], [5.8, 0.4]],
                colour="#050506",
            ),
        ],
        c="photo",
        src="AF+SCHRAEG+TEASER+FRONTAL",
        tol=0.4,
    ),
    look=dict(type="button", style="milky", photo_color="#c3ced8", cap_color="#c3ced8", light="#cfe83a"),
    light=dict(colour="#d8e84a", where="yellow-green while a disc is in; off it is milky, bluish white"),
    material="milky translucent resin",
    colour="#c3ced8",
    finish="matt, dark grey eject sign",
    motion=dict(kind="press", axis="z", travel_mm=est(0.8, "key over a tact switch", 0.5)),
    refs=[
        ("DT", "plan"),
        ("NAVI", "unlit: milky, sunk in a glossy black dish"),
        ("SCHRAEG", "unlit"),
        ("FRONTAL", "unlit, in the shade of the dish"),
        ("AF", "lit yellow-green"),
        ("DISP", "lit"),
    ],
    build=["Low round key, sunk 1 mm below the panel.", "Round it a glossy black dish that slopes down from the panel edge."],
    unknown=["travel"],
)
P.part(
    "key_play",
    "CUE and PLAY key",
    "button",
    dict(w=t(30.0), d=t(23.1), h=f(2.0, "top at 92.3")),
    dims=dict(
        opening_w=t(35.12),
        opening_d=t(28.12),
        opening_corner_r=t(4.0),
        inner_w=t(27.0),
        inner_d=t(20.7),
        corner_r=t(1.2),
        line_frame=ph(26.0, "PLAYCU", "thin grey line on the face", 1.0),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        solids=[dict(inset=[[-0.9, -2.0], [0, -0.4], [0, 1.4], [0.6, 2.0]], w=30.0, d=23.1, r=1.2)],
        c="drw",
        src="DT+DF",
        tol=0.3,
    ),
    look=dict(type="button", style="transport", photo_color="#151517", cap_color="#151517", light="#ff3b52"),
    light=dict(colour="#ff3b52", where="CUE: red lettering; PLAY: yellow-green sign. The face itself stays black."),
    material="resin with a dark see-through face",
    colour="#151517",
    finish="satin black, thin grey frame line; off, the lettering is dark grey",
    motion=dict(kind="press", axis="z", travel_mm=est(1.0, "large key over a tact switch", 0.6)),
    refs=[("DT", "plan"), ("DF", "height"), ("PLAYCU", "both lit"), ("TEASER", "both unlit")],
    build=["Rounded block with a bevelled edge in a deep black well.", "Thin frame line and glowing sign on the face."],
    unknown=["depth of the well"],
)
P.part(
    "well",
    "Shared well of two keys",
    "panel",
    dict(w=t(36.0), d=t(16.0), h=est(0.6, "dark floor", 0.4)),
    dims=dict(
        opening_w=t(36.0),
        opening_d=t(16.0),
        opening_corner_r=t(7.95),
        depth=est(1.6, "shadow round the keys in the close-ups", 0.8),
    ),
    profile=dict(kind="solids", solids=[dict(box=[36.0, 16.0, 0.6], r=7.95)], c="drw", src="DT", tol=0.3),
    look=dict(type="plate"),
    material="painted resin (est)",
    colour="#0c0c0d",
    finish="satin black",
    refs=[("DT", "plan"), ("SEARCH", "well of the search keys"), ("PITCHCU", "well of the pitch bend keys")],
    build=["Sunk floor with round ends."],
    unknown=["depth"],
)
P.part(
    "time_field",
    "Sunk field of the START and STOP TIME knobs",
    "panel",
    dict(w=t(27.0), d=t(64.0), h=est(0.8, "floor of the field", 0.4)),
    dims=dict(
        opening_w=t(27.0),
        opening_d=t(64.0),
        opening_corner_r=t(3.5),
        floor_w=t(22.2),
        floor_d=t(59.2),
        floor_below_top=est(1.2, "bevelled edge seen in the close-up", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[27.0, 64.0, 0.4], r=3.5),
            dict(
                xy=[[-13.5, -32], [13.5, -32], [13.5, 32], [-13.5, 32]],
                holes=[[[-11.1, -29.6], [11.1, -29.6], [11.1, 29.6], [-11.1, 29.6]]],
                h=1.1,
                at=[0, 0, 0.3],
                within=dict(box=[27.0, 64.0, 4], r=3.5),
            ),
        ],
        c="drw",
        src="DT",
        tol=0.3,
    ),
    look=dict(type="plate"),
    material="painted resin (est)",
    colour="#141415",
    finish="satin black, printing white",
    refs=[("DT", "three frames"), ("NAVI", "sunk field"), ("TORQ", "lower corner")],
    build=["Sunk floor with a bevelled edge."],
    unknown=["depth"],
)
gear = lambda r0, r1, k: [
    [round(q * math.cos(2 * math.pi * (i + o) / k), 3), round(q * math.sin(2 * math.pi * (i + o) / k), 3)]
    for i in range(k)
    for q, o in ((r1, -0.22), (r1, 0.22), (r0, 0.36), (r0, 0.64))
]
P.part(
    "sel_knob",
    "SEL knob",
    "encoder",
    dict(dia=t(16.0), h=f(10.0, "from 90.3 to 100.3"), top_dia=t(14.0)),
    dims=dict(ribs=t(18, "counted in the plan", 1), rib_depth=t(0.55), top_edge=f(1.0)),
    profile=dict(
        kind="solids",
        solids=[dict(xy=gear(7.45, 8.0, 18), h=9.0), dict(rz=[[0, 8.9], [7.6, 8.9], [7.55, 9.2], [7.0, 10.0], [0, 10.0]])],
        c="drw",
        src="DT+DF",
        tol=0.3,
    ),
    look=dict(type="encoder", style="encoder metal fluted", cap_color="#c4c4c6"),
    material="resin, silver plated (est)",
    colour="#c4c4c6",
    finish="bright silver, ribbed side, turned top",
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.8, "usual encoder", 0.4)),
    refs=[("DT", "ribs from above"), ("DF", "outline and height"), ("NAVI", "close up"), ("BACK", "silver knob from behind")],
    build=["Ribbed cylinder with a small top bevel."],
    unknown=["detents"],
)
P.part(
    "sel_ring",
    "Light ring round the SEL knob",
    "ring",
    dict(dia=t(25.2), h=ph(0.8, "NAVI", "low dished ring", 0.5)),
    dims=dict(opening_dia=t(26.65), inner_dia=t(17.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[8.6, -1.5], [12.6, -1.5], [12.6, 0.1], [11.6, 0.8], [8.6, 0.3], [8.6, -1.5]])],
        c="drw",
        src="DT",
        tol=0.4,
    ),
    look=dict(type="ring"),
    light=dict(colour="#4f7dff", where="whole ring"),
    material="milky resin",
    colour="#c9d2dc",
    finish="matt",
    refs=[("DT", "circles"), ("NAVI", "ring unlit"), ("DISP", "ring lit blue")],
    build=["Low dished ring round the knob."],
)
P.part(
    "time_knob",
    "START TIME and STOP TIME knob",
    "knob",
    dict(dia=s(9.9, "at the foot"), h=s(12.7, "from 90.3 to 103.0"), top_dia=s(9.1)),
    dims=dict(
        skirt_dia=s(11.6),
        skirt_h=s(0.8),
        ribs=t(12, "counted in the plan", 1),
        pointer_w=t(0.8),
        pointer_len=t(2.5),
        opening_dia=t(13.0, "ring round the knob"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -1.0], [5.8, -1.0], [5.8, 1.55], [5.3, 1.8], [0, 1.8]]),
            dict(xy=gear(4.35, 4.85, 12), h=9.9, at=[0, 0, 1.6]),
            dict(rz=[[0, 11.4], [4.55, 11.4], [4.3, 12.0], [3.0, 12.45], [0, 12.7]]),
            dict(box=[0.8, 2.5, 0.35], at=[0, -2.9, 12.25], colour="#f0f0f0"),
        ],
        c="drw",
        src="DS+DT",
        tol=0.4,
    ),
    look=dict(type="knob", style="knob_small fluted", cap_color="#151516", ribs=12),
    material="plastic",
    colour="#151516",
    finish="satin black, white pointer",
    motion=dict(kind="rotate", axis="z", range_deg=t(300, "eleven dots", 5)),
    refs=[("DT", "plan with ribs and pointer"), ("DS", "outline"), ("NAVI", "close up"), ("BACK", "from behind")],
    build=["Ribbed slim knob on a round skirt.", "White pointer from the edge toward the middle of the top."],
    unknown=["shaft"],
)
P.part(
    "pitch_cap",
    "Pitch slider cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(15.4, "AF+FRONTAL", "foot of the cap laid flat through the solved cameras; the drawing gives 16.0", 0.5),
            d=t(19.4),
            h=s(11.95, "from 90.3 to 102.25"),
            color="#161617",
            line=True,
            line_color="#f2f2f2",
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        ridge_d=t(7.0),
        base_h=s(2.4),
        base_above_panel=s(1.55),
        top_w=ph(14.4, "AF", "ridge laid flat at 102.25; the drawing gives 16.0", 0.4),
        line_w=ph(13.9, "AF+FRONTAL", "white line laid flat at 102.25; the drawing gives 15.0", 0.4),
        line_d=t(1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                side=[
                    [-9.7, 1.55],
                    [9.7, 1.55],
                    [9.7, 3.95],
                    [8.7, 4.05],
                    [7.1, 4.5],
                    [5.75, 5.3],
                    [4.75, 6.4],
                    [4.0, 7.7],
                    [3.6, 9.2],
                    [3.5, 11.6],
                    [2.7, 11.8],
                    [0, 11.95],
                    [-2.7, 11.8],
                    [-3.5, 11.6],
                    [-3.6, 9.2],
                    [-4.0, 7.7],
                    [-4.75, 6.4],
                    [-5.75, 5.3],
                    [-7.1, 4.5],
                    [-8.7, 4.05],
                    [-9.7, 3.95],
                ],
                w=15.4,
                within=dict(inset=[[0, 0], [0, 1.55], [0.5, 12.5]], w=15.4, d=24, r=0.5),
            ),
            dict(box=[2.6, 8, 3], at=[0, 0, -1.4], colour="#0a0a0a"),
            dict(box=[13.9, 1.0, 0.12], at=[0, 0, 11.9], colour="#f2f2f2"),
        ],
        c="drw",
        src="DS+DF",
        tol=0.3,
    ),
    motion=dict(kind="slide", axis="y", travel_mm=t(99.85, "first to last line of the scale"), centre="notch at 0"),
    material="plastic",
    colour="#161617",
    finish="satin black, white line",
    refs=[("DT", "plan"), ("DS", "outline from the side"), ("DF", "width and height"), ("PITCHCU", "close up")],
    build=["Side outline pulled across the width; the two ends lean in by 0.5 mm toward the top.", "White line on the ridge."],
)
P.part(
    "usb_flap",
    "Flap over the USB port",
    "lens",
    dict(w=t(26.0), d=t(18.0), h=est(1.0, "thin flap", 0.4)),
    dims=dict(opening_w=t(26.6), opening_d=t(18.6), corner_r=t(2.0), tab_w=t(14.0), tab_d=t(7.6)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[26.0, 18.0, 1.0], r=2.0), dict(box=[14.0, 7.6, 0.5], r=1.0, at=[0, 9.5, 0.8])],
        c="drw",
        src="DT",
        tol=0.3,
    ),
    look=dict(type="label", style="flap"),
    material="smoked resin or rubber (est)",
    colour="#0d0d0e",
    finish="gloss black",
    motion=dict(kind="flap", axis="x", hinge="rear edge (est)"),
    refs=[
        ("DT", "outline with its tab and USB sign"),
        ("USBCU", "port with the flap open, a stick in it"),
        ("BACK", "dark flap from behind"),
    ],
    build=["Flush flap with a small finger tab in front.", "Under it a USB type A socket that points up."],
    unknown=["how it opens", "exact place of the socket under it"],
)
P.part(
    "usb_a",
    "USB type A socket under the flap",
    "socket",
    dict(
        w=est(13.1, "shared part usb-a-receptacle", 0.3),
        d=est(5.7, "shared part usb-a-receptacle", 0.3),
        h=est(0.5, "below the flap", 0.5),
    ),
    look=dict(type="socket", style="usb_a"),
    material="steel",
    colour="#b9b9bb",
    finish="plated",
    standard="usb-a-receptacle",
    refs=[("USBCU", "stick in the port, contacts up"), ("DT", "flap over it")],
    build=["Use the shared USB-A socket, opening upward, under the flap."],
)
P.part(
    "led",
    "Small lamp",
    "led",
    dict(dia=t(2.5), h=est(0.2, "flush lens", 0.2)),
    look=dict(type="lamp"),
    light=dict(colour="#3f7bff", where="lens"),
    material="clear resin",
    colour="#2a2a2c",
    finish="gloss, dark when off",
    refs=[("DT", "circle"), ("PITCHCU", "blue and red lamps lit"), ("BANKCU", "lamp of MIDI BANK 2")],
    build=["Small round lens flush with the top."],
)

# ---- 4. places ------------------------------------------------------------------------------------------------------------
mx, my = 163.0, 183.0
P.place("case", "body", t(163.0), t(183.0), f(16.3))
P.place("name_face", "name_face", t(163.0), t(183.0), f(16.3))
P.place("top_cover", "cover", t(163.0), t(180.25), H - 2.0)
P.place("front_wedge", "front_step", t(163.0), t(215.0), H)
P.place("bottom_pan", "bottom_pan", f(163.0), s(182.6), f(2.3))
for i, x in enumerate((38, 288)):
    for j, y in enumerate((42, 322)):
        P.place("foot", f"foot_{i}{j}", pub(x, "DF"), pub(y, "DS"), f(1.3))
        P.place("foot_pad", f"foot_pad_{i}{j}", pub(x, "DF"), pub(y, "DS"), 0)
P.place("rear_sheet", "rear_sheet", r(163.0), photo(6.0, "BACK", "camera fit", 2.0), r(44.0), face="rear")
P.place("vent_back", "vent_back", r(216.0), est(8.0, "just behind the sheet", 2), r(63.3), face="rear")
P.place("disc_slot", "disc_slot", f(163.0), est(354.0, "12 mm behind the front", 4), f(28.8), face="front")
P.place("light_bar", "light_bar", f(163.0), f(366.0), f(54.9))
P.place("side_groove", "side_plate_left", t(3.0), s(181.5), s(52.2), face="left")
P.place("side_groove", "side_plate_right", t(323.0), s(181.5), s(52.2), face="right")
for side, x, face in (("left", 3.0, "left"), ("right", 323.0, "right")):
    for k, (y, z) in enumerate(((79, 35), (79, 61), (183, 35), (287, 35), (287, 61))):
        P.place(
            "panel_screw",
            f"screw_{side}_{k}",
            x,
            photo(y, "TEASER+SCHRAEG", "end laid flat through both solved cameras", 1.0),
            photo(z, "TEASER+SCHRAEG", "end laid flat through both solved cameras", 1.0),
            face=face,
        )
RS = [
    (273, 27.3, 1),
    (253, 49.3, 1),
    (199, 39.1, 1),
    (167.1, 39.0, 0),
    (231.0, 68.7, 0),
    (95.0, 68.8, 0),
    (128.6, 60.8, 0),
    (144.0, 44.4, 0),
    (152.7, 29.0, 0),
    (77.2, 60.5, 0),
    (77.1, 44.4, 0),
    (77.0, 28.9, 0),
    (104.0, 38.1, 0),
    (56.3, 37.5, 0),
]
for k, (x, z, d) in enumerate(RS):
    q = (lambda v: r(v)) if d else (lambda v: photo(v, "BACK", "read off the solved rear photo", 0.5))
    P.place(
        "panel_screw",
        f"screw_rear_{k}",
        q(x),
        est(2.5 if k == 3 else 6.0, "on the rear sheet or on the cord holder", 2),
        q(z),
        face="rear",
    )
for k, x in enumerate((48.0, 278.0)):
    P.place(
        "panel_screw", f"screw_case_{k}", r(x), est(2.0, "at the foot of the channel in the rear wall", 1), r(60.3), face="rear"
    )
P.place("jog_base", "jog_base", CX, CY, H - 2.4)
P.place("touch_lamp", "touch_lamp", CX, CY, H)
P.place("jog_light", "jog_light", CX, CY, jz(87.4, "inner edge of the ring", 0.8))
P.place("well", "well_track", t(30.5), t(124.9), H - 1.6)
P.place("well", "well_fast", t(30.5), t(150.1), H - 1.6)
P.place("well", "well_bend", t(298.0), t(338.0), H - 1.6)
P.place("time_field", "time_field", t(304.0), t(125.5), H - 1.4)
P.place("sel_ring", "sel_ring", t(276.0), t(47.0), H)
P.place(
    "usb_a",
    "usb_a_socket",
    est(33.0, "middle of the flap", 2),
    est(16.0, "the stick stands near the rear edge of the port", 4),
    H - 4.0,
)
P.place("display_housing", "display_housing", f(163.0), s(55.6), H)

put = P.put
put("jog_wheel", "jog.wheel", (CX, CY), "jog", "Jog wheel", z_base=n(H) + JZ, manual_ref="top panel")
P.put(
    "torque_cap",
    "jog.torque",
    (t(269.2), t(162.8)),
    "jog",
    "Torque adjust",
    label="TORQUE ADJUST",
    rot_deg=-26.2 + 0.0,
    positions=5,
)
for id, name, x, lab in (
    ("cd", "Source CD", 125.5, "CD"),
    ("usb", "Source USB", 150.5, "USB"),
    ("link", "Source LINK", 175.5, "LINK"),
    ("midi", "Source MIDI", 200.5, "MIDI"),
):
    put("source_key", f"source.{id}", (t(x), t(19.5)), "display", name, on="hood", cap_text=lab)
put("display_glass", "display.screen", (t(163.0), t(67.6)), "display", "Display", on="screen", h_seat=-0.9)
L = "loop"
put("key_halve", "loop.minus", (t(25), t(40)), L, "Loop -", cap_icon="minus")
put("key_auto", "loop.auto", (t(50), t(40)), L, "Auto loop", cap_text="AUTO LOOP")
put("key_double", "loop.plus", (t(75), t(40)), L, "Loop +", cap_icon="plus")
put("key_loop", "loop.a", (t(25), t(57)), L, "Loop A", cap_text="A", label="A TRIM")
put("key_loop", "loop.b", (t(50), t(57)), L, "Loop B", cap_text="B", label="B TRIM")
put("key_loop_black", "loop.exit", (t(75), t(57)), L, "Exit / reloop", cap_text="EXIT/RELOOP")
for k, (x, y) in enumerate(((25, 80), (50, 80), (25, 99), (50, 99)), 1):
    put("key_loop", f"hotcue.{k}", (t(x), t(y)), "hot cue", f"Hot cue {k}", cap_text=str(k), light="#3f7bff")
put("key_loop_black", "hotcue.clr", (t(75), t(80)), "hot cue", "Hot cue clear", cap_text="CLR")
put("key_small", "hotcue.midi_bank_2", (t(75), t(99)), "hot cue", "MIDI bank 2", label="MIDI BANK 2")
put("led", "hotcue.midi_bank_2_led", (t(84), t(93.5)), "hot cue", "Lamp MIDI bank 2", light="#ff4a3a")
put("usb_flap", "usb.flap", (t(33.0), t(17.7)), "usb", "USB port under its flap", h_seat=-0.95, z_base=n(H) - 0.95)
put("led", "usb.led", (t(58.74), t(26)), "usb", "Lamp USB drive", light="#3f7bff")
put("key_usb_eject", "usb.eject", (t(78.25), t(26)), "usb", "USB eject", label="-USB")
put("key_seek_l", "search.track_back", (t(21.24), t(124.89)), "search", "Track search back", cap_icon="skip_back")
put("key_seek_r", "search.track_next", (t(39.74), t(124.89)), "search", "Track search forward", cap_icon="skip_next")
put("key_seek_l", "search.fast_back", (t(21.24), t(150.11)), "search", "Fast search back", cap_icon="rewind")
put("key_seek_r", "search.fast_next", (t(39.74), t(150.11)), "search", "Fast search forward", cap_icon="fast_forward")
put("key_reverse", "deck.reverse", (t(24), t(177)), "transport", "Reverse", cap_text="REVERSE", light="#ff5a66")
put("key_reverse", "deck.vinyl", (t(304), t(173)), "transport", "Vinyl mode", cap_text="VINYL", label="TOUCH ADJ.")
put("key_play", "deck.cue", (t(31), t(296)), "transport", "Cue", cap_text="CUE", light="#ff3b52")
put("key_play", "deck.play", (t(31), t(332)), "transport", "Play / pause", cap_icon="play_pause", light="#c8d83a")
put("key_sync", "deck.sync", (t(75), t(338)), "transport", "BPM sync", label="BPM SYNC", light="#3f7bff")
put("key_sync", "deck.slip", (t(276), t(123.5)), "transport", "Slip", label="SLIP", light="#ff5a66")
put("key_tap", "deck.tap", (t(251), t(338)), "transport", "Tap tempo", cap_text="TAP")
N = "browse"
put("key_hotlist", "browse.hot_list", (t(248.5), t(26)), N, "Hot list", label="HOT LIST")
put(
    "key_disc_eject",
    "disc.eject",
    (t(303.5), t(26)),
    "disc",
    "Disc eject",
    label="DISC EJECT",
    cap_icon="eject",
    z_base=n(H) - 3.0,
)
put("key_back", "browse.back", (t(248), t(47)), N, "Back", label="BACK", cap_icon="arrow_left")
put("key_enter", "browse.forward", (t(304), t(47)), N, "Forward", cap_icon="arrow_right")
put("sel_knob", "browse.sel", (t(276), t(47)), N, "Select", label="SEL.")
for id, nm, x, lab in (
    ("time", "Time", 248.25, "TIME"),
    ("display", "Display", 266.75, "DISPLAY"),
    ("single", "Single / continue", 285.25, "SINGLE/"),
    ("memo", "Memo / utility", 303.75, "MEMO"),
):
    put("key_small", f"browse.{id}", (t(x), t(80)), N, nm, label=lab)
put("key_shift", "browse.shift", (t(251), t(99)), N, "Shift", cap_text="SHIFT")
put("key_small", "browse.lock", (t(276), t(99)), N, "Shift lock", label="LOCK")
put("led", "browse.lock_led", (t(285), t(93.5)), N, "Lamp shift lock", light="#ff4a3a")
put("time_knob", "time.start", (t(304), t(111.25)), "start and stop", "Start time", label="START TIME", z_base=n(H))
put("time_knob", "time.stop", (t(304), t(135.75)), "start and stop", "Stop time", label="STOP TIME", z_base=n(H))
put(
    "pitch_cap",
    "pitch.slider",
    (t(304), t(251.0)),
    "pitch",
    "Pitch slider",
    slot=dict(x=304.0, y0=196.0, y1=306.0, w=3.2),
    scale=dict(x0=295.2, x1=312.8, y0=200.92, y1=300.77, ticks=41, major_every=5, line_mm=0.3, major_line_mm=0.57),
)
put("key_small", "pitch.range", (t(272), t(297)), "pitch", "Pitch range", label="PITCH")
put("key_small", "pitch.key_adjust", (t(272), t(319)), "pitch", "Key adjust", label="KEY ADJUST")
put("led", "pitch.range_led", (t(280), t(289)), "pitch", "Lamp pitch off", light="#3f7bff")
put("led", "pitch.key_led", (t(280), t(311)), "pitch", "Lamp key adjust", light="#ff4a3a")
put("key_seek_l", "pitch.bend_minus", (t(288.75), t(338)), "pitch", "Pitch bend -", cap_icon="minus")
put("key_seek_r", "pitch.bend_plus", (t(307.25), t(338)), "pitch", "Pitch bend +", cap_icon="plus")
R_ = "rear"
RY = dict(face="rear", y_wall=6.0)
put("rca", "rear.line_l", (r(63.0), r(44.4)), R_, "Line out left", face="rear", label="L", style="rca_white")
put("rca", "rear.line_r", (r(63.0), r(30.4)), R_, "Line out right", face="rear", label="R", style="rca_red")
put("rca", "rear.digital", (r(111.0), r(30.4)), R_, "Digital out", face="rear", label="DIGITAL OUT", style="rca_orange")
put("mini_jack", "rear.fader", (r(128.5), r(30.4)), R_, "Fader start", face="rear", label="FADER")
put("rj45", "rear.link", (r(144.2), r(62.7)), R_, "Link", face="rear", label="LINK")
put("usb_b", "rear.usb", (r(114.95), r(61.5)), R_, "USB B", face="rear", label="USB B")
put("ac_inlet", "rear.ac", (r(199.0), r(30.1)), R_, "AC inlet", face="rear", label="AC IN")
put("power_switch", "rear.power", (r(229.0), r(36.4)), R_, "Power", face="rear", label="POWER")
P.place("cord_holder", "cord_holder", r(167.0), est(6.0, "on the rear sheet", 2), r(34.5), face="rear")
P.place(
    "rear_peg",
    "rear_peg",
    photo(107.0, "BACK", "rear laid flat", 0.6),
    est(6.0, "in the rear sheet", 2),
    photo(48.8, "BACK", "rear laid flat", 0.6),
    face="rear",
)
P.place("kensington", "security_slot", r(263.0), est(5.0, "on the rear sheet", 2), r(38.3), face="rear")

# ---- 5. printing ----------------------------------------------------------------------------------------------------------
WH, BK = "#e4e4e6", "#17171a"
T_ = lambda text, x0, y0, x1, y1, **kw: P.text(text, [x0, y0, x1, y1], "DT", **{"color": WH, **kw})
for a in (
    ("USB", 55.63, 18.04, 61.96, 20.01),
    ("DRIVE", 53.92, 21.0, 63.62, 22.98),
    ("-USB", 70.83, 18.0, 78.54, 19.98),
    ("HOT CUE", 26.53, 88.27, 48.42, 90.81),
    ("MIDI BANK 2", 65.2, 105.9, 84.9, 107.85),
    ("TRACK SEARCH", 17.36, 135.44, 43.59, 137.42),
    ("FAST SEARCH", 18.62, 160.51, 42.35, 162.48),
    ("AAC", 19.55, 225.38, 29.22, 228.92),
    ("AIFF", 19.56, 231.31, 29.21, 234.72),
    ("MP3", 19.72, 236.78, 29.05, 240.51),
    ("WAV", 19.69, 242.43, 29.08, 245.83),
    ("BPM SYNC", 67.52, 347.42, 84.32, 349.4),
    ("•SYNC/-MASTER", 61.13, 350.3, 89.23, 352.28),
    ("POWER", 267.1, 7.72, 276.28, 9.46),
    ("ON", 280.6, 7.72, 284.4, 9.46),
    ("OFF", 287.7, 7.72, 292.85, 9.46),
    ("HOT LIST", 241.91, 14.42, 256.71, 16.4),
    ("•ADD/-REMOVE", 235.59, 17.39, 261.41, 19.37),
    ("DISC EJECT", 293.77, 14.42, 313.22, 16.43),
    ("SEL.", 271.77, 27.79, 279.83, 30.05),
    ("BACK", 243.5, 37.0, 252.6, 38.9),
    ("•CLR/-ALL CLR", 263.3, 61.9, 288.9, 63.86),
    ("SINGLE/", 277.69, 68.56, 292.8, 70.53),
    ("•MEMO", 297.35, 68.62, 310.09, 70.59),
    ("TIME", 243.7, 71.55, 252.8, 73.53),
    ("DISPLAY", 258.44, 71.56, 275.05, 73.53),
    ("CONT.", 280.41, 71.52, 290.72, 73.5),
    ("-UTIL.", 298.52, 71.58, 308.98, 73.56),
    ("LOCK", 271.68, 106.04, 280.32, 108.06),
    ("SLIP", 272.3, 110.9, 279.7, 112.9),
    ("OFF", 277.8, 284.5, 282.2, 286.3),
    ("±6", 279.0, 292.3, 282.5, 294.1),
    ("±10", 279.0, 294.9, 283.6, 296.7),
    ("±16", 279.0, 297.6, 283.6, 299.4),
    ("±100", 279.0, 300.2, 285.9, 302.0),
    ("PITCH", 267.2, 303.5, 277.0, 305.4),
    ("RANGE", 266.35, 306.35, 277.61, 308.32),
    ("KEY ADJUST", 261.71, 325.33, 282.29, 327.33),
    ("0", 291.6, 250.2, 293.8, 252.0),
    ("PITCH BEND", 288.08, 348.43, 307.92, 350.41),
    ("•LOCK", 245.79, 349.2, 255.97, 351.17),
    ("-AUTO", 246.06, 351.86, 256.2, 353.84),
):
    T_(*a)
F_ = dict(level=-1.0)
for a in (
    ("FAST", 296.37, 119.28, 302.41, 120.98),
    ("SLOW", 305.97, 119.26, 311.95, 120.95),
    ("START TIME", 296.06, 122.59, 311.91, 124.57),
    ("FAST", 296.37, 143.78, 302.41, 145.48),
    ("SLOW", 305.97, 143.76, 311.95, 145.45),
    ("STOP TIME", 296.6, 147.09, 311.37, 149.07),
):
    T_(*a, level=0.05)
for cy in (111.25, 135.75):
    P.print(
        "printed_dots",
        [295.5, cy - 8.5, 312.5, cy + 8.5],
        "DT",
        color=WH,
        dot_mm=0.8,
        points=[
            [round(304 + 8.45 * math.sin(math.radians(a)), 2), round(cy - 8.05 * math.cos(math.radians(a)), 2)]
            for a in range(-150, 151, 30)
        ],
        level=0.05,
    )
for txt, x0, y0, x1, y1, box in (
    ("A TRIM", 18.4, 66.9, 31.6, 68.7, (16.61, 66.2, 33.37, 69.38)),
    ("B TRIM", 43.4, 66.9, 56.3, 68.7, (41.62, 66.2, 58.37, 69.38)),
    ("HOT LIST", 240.9, 87.5, 255.5, 89.3, (239.87, 86.78, 256.63, 89.96)),
    ("CRATE", 260.0, 87.5, 273.4, 89.3, (258.37, 86.78, 275.13, 89.96)),
    ("PLAYLIST", 278.2, 87.5, 292.3, 89.3, (276.87, 86.78, 293.63, 89.96)),
    ("FOLDER", 296.1, 87.5, 311.3, 89.3, (295.37, 86.78, 312.13, 89.96)),
    ("TOUCH ADJ.", 296.1, 180.8, 311.9, 182.5, (295.14, 180.06, 312.87, 183.24)),
):
    P.print("printed_box", list(box), "DT", color=WH, corner_r=0.6, note="white box with dark letters")
    T_(txt, x0, y0, x1, y1, color=BK)
for a in (
    ([47.49, 18.8, 52.43, 19.15],),
    ([35.73, 39.44, 39.14, 39.8],),
    ([60.84, 39.44, 64.25, 39.8],),
    ([262.68, 98.92, 269.23, 99.39],),
    ([80.41, 19.81, 83.62, 20.55],),
    ([297.3, 197.1, 299.2, 197.5],),
):
    P.print("printed_line", a[0], "DT", color=WH)
P.print(
    "printed_icon",
    [80.41, 17.11, 83.62, 19.22],
    "DT",
    icon="eject",
    color=WH,
    outline=[[80.41, 19.22], [82.0, 17.11], [83.62, 19.22]],
)
P.print(
    "printed_lines",
    [297.2, 302.9, 299.4, 305.1],
    "DT",
    color=WH,
    line_mm=0.45,
    points=[[297.3, 304.0, 299.3, 304.0], [298.3, 303.0, 298.3, 305.0]],
)
P.print(
    "printed_path",
    [12.16, 71.11, 15.16, 110.18],
    "DT",
    color=WH,
    line_mm=0.36,
    points=[[15.1, 71.3], [13.6, 71.5], [12.6, 72.4], [12.34, 73.8], [12.34, 107.5], [12.6, 108.9], [13.6, 109.8], [15.1, 110.0]],
)
P.print(
    "printed_path",
    [85.1, 71.11, 87.83, 110.18],
    "DT",
    color=WH,
    line_mm=0.36,
    points=[[85.1, 71.3], [86.4, 71.5], [87.4, 72.4], [87.65, 73.8], [87.65, 107.5], [87.4, 108.9], [86.4, 109.8], [85.1, 110.0]],
)
P.print(
    "printed_path", [229.97, 6.47, 266.5, 9.0], "DT", color=WH, line_mm=0.36, points=[[230.15, 6.47], [230.15, 8.8], [266.5, 8.8]]
)
P.print(
    "printed_path",
    [249.4, 56.4, 262.2, 63.1],
    "DT",
    color=WH,
    line_mm=0.36,
    points=[[249.6, 56.5], [249.6, 62.2], [250.4, 62.9], [262.2, 62.9]],
)
P.print(
    "printed_path",
    [289.7, 56.4, 302.6, 63.1],
    "DT",
    color=WH,
    line_mm=0.36,
    points=[[302.4, 56.5], [302.4, 62.2], [301.6, 62.9], [289.7, 62.9]],
)
P.print(
    "printed_arc",
    [261.0, 32.0, 291.0, 58.0],
    "DT",
    color=WH,
    centre=[276.0, 47.0],
    r_outer=15.1,
    arcs=[dict(a0=-135, a1=135, w0=0.36, w1=0.36)],
    note="an arrow head at both ends",
)
P.print(
    "printed_lines",
    [260.8, 55.5, 291.2, 57.8],
    "DT",
    color=WH,
    line_mm=0.36,
    points=[[265.5, 57.7, 260.9, 56.0], [286.5, 57.7, 290.8, 55.9]],
)
P.print("printed_frame", [266.5, 109.6, 285.5, 133.1], "DT", color=WH, line_mm=0.36, corner_r=2.8, title="SLIP")
P.print("printed_line", [266.5, 113.8, 285.5, 114.15], "DT", color=WH)
P.print(
    "printed_path",
    [282.6, 253.5, 292.9, 289.2],
    "DT",
    color=WH,
    line_mm=0.3,
    points=[[292.7, 253.7], [292.7, 289.0], [282.8, 289.0]],
)
P.print(
    "printed_icon",
    [277.79, 7.9, 280.0, 9.46],
    "DT",
    icon="button pressed in",
    color=WH,
    outline=[[277.8, 9.46], [277.8, 9.1], [278.3, 9.1], [278.3, 8.7], [279.4, 8.7], [279.4, 9.1], [279.9, 9.1], [279.9, 9.46]],
)
P.print(
    "printed_icon",
    [285.0, 7.72, 287.2, 9.46],
    "DT",
    icon="button standing out",
    color=WH,
    outline=[[285.0, 9.46], [285.0, 9.1], [285.4, 9.1], [285.4, 7.72], [286.8, 7.72], [286.8, 9.1], [287.2, 9.1], [287.2, 9.46]],
)
P.print(
    "printed_arc_text",
    [265.0, 137.5, 271.5, 145.5],
    "DT",
    text="LIGHT",
    centre=[163.0, 215.0],
    r_mm=127.4,
    from_deg=52.9,
    to_deg=57.0,
    size_mm=2.0,
    color=WH,
)
P.print(
    "printed_arc_text",
    [273.0, 144.6, 286.4, 169.6],
    "DT",
    text="TORQUE ADJUST",
    centre=[163.0, 215.0],
    r_mm=129.7,
    from_deg=57.6,
    to_deg=69.8,
    size_mm=2.0,
    color=WH,
)
P.print(
    "printed_arc_text",
    [282.6, 171.8, 287.7, 182.0],
    "DT",
    text="HEAVY",
    centre=[163.0, 215.0],
    r_mm=127.4,
    from_deg=70.4,
    to_deg=75.1,
    size_mm=2.0,
    color=WH,
)
P.print(
    "printed_dots",
    [270.6, 146.2, 283.3, 171.0],
    "DT",
    color=WH,
    dot_mm=0.8,
    points=[[271.03, 146.64], [274.45, 152.35], [277.58, 158.31], [280.38, 164.4], [282.87, 170.6]],
)
P.brand([18.93, 254.13, 29.84, 262.73], "DT", "compact disc sign")
P.brand([130.68, 38.91, 197.25, 44.63], "DT", "model lettering on the display glass", on="screen")
# on the keys
K_ = lambda txt, on, x0, y0, x1, y1, color=INK: T_(txt, x0, y0, x1, y1, on=on, color=color)
K_("AUTO", "loop.auto", 44.16, 37.17, 56.67, 39.43)
K_("LOOP", "loop.auto", 44.19, 40.56, 56.43, 42.81)
K_("EXIT/", "loop.exit", 68.96, 53.62, 80.36, 56.33, WH)
K_("RELOOP", "loop.exit", 68.94, 57.67, 81.36, 60.37, WH)
K_("CLR", "hotcue.clr", 69.6, 78.8, 80.5, 81.3, WH)
K_("A", "loop.a", 22.8, 55.6, 27.0, 57.8)
K_("B", "loop.b", 48.2, 56.5, 51.9, 58.6)
for on, sg, x in (("loop.a", 1, 25.0), ("loop.b", -1, 50.0)):
    P.print(
        "printed_path",
        [x - 5.4, 54.3, x + 5.4, 59.7],
        "DT",
        on=on,
        color=INK,
        line_mm=0.32,
        points=[
            [x - 2.8 * sg, 57 - 2.45 * sg],
            [x - 4.2 * sg, 57 - 2.0 * sg],
            [x - 5.2 * sg, 57],
            [x - 4.2 * sg, 57 + 2.0 * sg],
            [x - 2.8 * sg, 57 + 2.45 * sg],
            [x + 5.1 * sg, 57 + 2.45 * sg],
        ],
    )
    P.print(
        "printed_icon",
        [x - 5.4, 54.3, x + 5.4, 59.7],
        "DT",
        icon="loop arrow head",
        on=on,
        color=INK,
        outline=[[x + 5.1 * sg, 57 + 2.6 * sg], [x + 2.9 * sg, 57 + 1.5 * sg], [x + 2.9 * sg, 57 + 2.6 * sg]],
    )
for k, bx in (
    (1, (23.55, 78.28, 25.08, 81.96)),
    (2, (47.17, 78.29, 53.07, 81.97)),
    (3, (22.13, 97.31, 28.04, 100.99)),
    (4, (47.04, 97.2, 53.19, 100.88)),
):
    K_(str(k), f"hotcue.{k}", *bx)
K_("SHIFT", "browse.shift", 244.53, 97.67, 257.46, 100.21)
K_("VINYL", "deck.vinyl", 297.91, 171.79, 310.03, 174.33)
K_("REVERSE", "deck.reverse", 16.98, 176.03, 30.95, 178.0)
K_("TAP", "deck.tap", 246.28, 336.63, 255.95, 339.45, WH)
K_("CUE", "deck.cue", 22.96, 294.09, 39.17, 297.86, "#5a5a5e")
ic = lambda on, name, L, color=WH, x=None: P.print(
    "printed_icon",
    [
        min(q[0] for o in L for q in o),
        min(q[1] for o in L for q in o),
        max(q[0] for o in L for q in o),
        max(q[1] for o in L for q in o),
    ],
    "DT",
    icon=name,
    on=on,
    color=color,
    outlines=L,
)
tri = lambda x0, x1, y, hh: [[x0, y - hh], [x1, y], [x0, y + hh]]
bar = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
ic(
    "deck.play",
    "play / pause",
    [tri(25.16, 31.0, 331.97, 2.45), bar(32.0, 329.49, 34.0, 334.46), bar(35.0, 329.49, 36.97, 334.46)],
    "#5a5a5e",
)
ic(
    "search.track_back",
    "skip back",
    [bar(18.36, 123.55, 18.7, 126.37), tri(21.5, 18.8, 124.96, 1.2), tri(24.3, 21.6, 124.96, 1.2)],
)
ic(
    "search.track_next",
    "skip forward",
    [tri(36.48, 39.2, 124.96, 1.2), tri(39.3, 42.0, 124.96, 1.2), bar(42.07, 123.55, 42.41, 126.37)],
)
ic("search.fast_back", "rewind", [tri(21.5, 18.63, 150.0, 1.2), tri(24.33, 21.5, 150.0, 1.2)])
ic("search.fast_next", "fast forward", [tri(36.48, 39.35, 150.0, 1.2), tri(39.35, 42.18, 150.0, 1.2)])
ic("loop.minus", "minus", [bar(23.48, 39.72, 26.54, 40.44)])
ic("loop.plus", "plus", [bar(73.58, 39.65, 76.44, 40.35), bar(74.65, 38.62, 75.35, 41.37)])
ic("pitch.bend_minus", "minus", [bar(286.89, 337.65, 290.93, 338.45)])
ic("pitch.bend_plus", "plus", [bar(304.95, 337.6, 309.07, 338.45), bar(306.6, 336.02, 307.4, 340.07)])
ic("browse.back", "arrow left", [tri(249.0, 245.1, 47.0, 1.3), bar(248.9, 46.75, 251.0, 47.25)])
ic("browse.forward", "arrow right", [tri(303.1, 306.88, 47.0, 1.3), bar(301.0, 46.75, 303.2, 47.25)])
ic("disc.eject", "eject", [[[301.89, 26.32], [303.5, 24.21], [305.11, 26.32]], bar(301.89, 26.92, 305.11, 27.65)], INK)
for txt, x0, x1 in (("CD", 122.21, 128.78), ("USB", 145.75, 155.25), ("LINK", 170.03, 180.97), ("MIDI", 195.82, 205.17)):
    P.text(txt, [x0, 18.49, x1, 20.54], "DT", on="source_keys", color=INK)
# hub print of the jog
TOPZ = 15.8
P.print(
    "printed_fill",
    [163 - 35.05, 215 - 35.05, 163 + 35.05, 215 + 35.05],
    "DT",
    level=TOPZ,
    corner_r=35.0,
    color="#0b0b0c",
    note="round field",
)
rot2 = lambda L, a: [
    [
        round(163 + (x - 163) * math.cos(math.radians(a)) - (y - 215) * math.sin(math.radians(a)), 2),
        round(215 + (x - 163) * math.sin(math.radians(a)) + (y - 215) * math.cos(math.radians(a)), 2),
    ]
    for x, y in L
]
P.print(
    "printed_icon",
    [163 - 28, 215 - 28, 163 + 28, 215 + 28],
    "DT",
    icon="two rings of eight hook-shaped swirls",
    level=TOPZ + 0.05,
    color="#4b4b4e",
    outlines=[rot2(OUT["swirls"][8], 45 * k) for k in range(8)] + [rot2(OUT["swirls"][3], 45 * k) for k in range(8)],
)
P.print(
    "printed_arc",
    [163 - 12.7, 215 - 12.7, 163 + 12.7, 215 + 12.7],
    "DT",
    level=TOPZ + 0.05,
    color="#4b4b4e",
    centre=[163.0, 215.0],
    r_outer=12.7,
    arcs=[dict(a0=0, a1=360, w0=0.4, w1=0.4)],
)
# rear
RT = lambda text, x0, z0, x1, z1: P.text(text, [x0, z0, x1, z1], "DR", face="rear", color=WH)
for a in (
    ("LINE", 59.4, 20.97, 66.68, 23.45),
    ("OUT", 59.4, 17.78, 66.5, 20.39),
    ("DIGITAL", 104.34, 20.91, 117.49, 23.52),
    ("OUT", 107.39, 17.78, 114.5, 20.39),
    ("FADER", 122.84, 20.97, 134.05, 23.45),
    ("LINK", 139.97, 51.59, 147.77, 54.07),
    ("USB B", 109.81, 51.54, 120.13, 54.16),
    ("(PC/MIDI)", 109.71, 47.89, 120.29, 51.15),
    ("AC IN", 194.6, 19.75, 203.57, 22.36),
    ("POWER", 222.71, 23.04, 235.18, 25.65),
    ("ON / OFF", 221.59, 19.73, 236.34, 22.34),
    ("MADE IN CHINA", 80.72, 8.14, 106.92, 10.75),
    ("L", 54.25, 42.64, 56.0, 45.12),
    ("R", 53.93, 28.57, 56.0, 31.05),
    ("CAUTION", 213.35, 13.85, 231.36, 17.99),
):
    RT(*a)
P.print("printed_frame", [210.82, 8.51, 233.92, 18.95], "DR", face="rear", color=WH, line_mm=0.36, title="CAUTION")
P.text("RISK OF ELECTRIC SHOCK", [212.3, 11.2, 232.4, 12.6], "DR", face="rear", color=WH)
P.text("DO NOT OPEN", [216.8, 9.1, 228.0, 10.5], "DR", face="rear", color=WH)
P.print(
    "printed_icon",
    [199.19, 8.51, 210.22, 18.03],
    "DR",
    face="rear",
    icon="warning triangle with an exclamation mark",
    color=WH,
    line_mm=0.5,
    outline=[[199.4, 8.7], [210.0, 8.7], [204.7, 17.8]],
)
P.print(
    "printed_icon",
    [234.52, 8.51, 245.54, 18.03],
    "DR",
    face="rear",
    icon="warning triangle with a flash",
    color=WH,
    line_mm=0.5,
    outline=[[234.7, 8.7], [245.3, 8.7], [240.0, 17.8]],
)
P.brand([260.92, 43.47, 265.26, 49.69], "DR", "lock sign of the security slot maker", face="rear")
P.brand(
    [113.1, 101.0, 211.8, 108.9], "DR", "maker lettering, white, on the rear wall of the display housing (y 5.5)", face="rear"
)
P.brand([121.69, 81.3, 204.62, 87.4], "DF", "maker lettering on the leaning front face", face="front")
P.brand(
    [85.5, 48.2, 273.7, 62.2],
    "TEASER",
    "maker lettering, printed white; on this end it sits 3 mm higher than on the other",
    face="left",
)
P.brand([88.3, 45.6, 275.5, 59.2], "DS", "maker lettering, printed white", face="right")

# ---- 6. spares, proof, words ----------------------------------------------------------------------------------------------
Q, G = (
    "https://instrumentalparts.com/denon-audio-and-dj-parts/denon-dn-sc2900-spare-parts-dnsc-2900/",
    "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/",
)
pics = {q["file"].split("/")[-1].split("_")[1][:6]: q["url"] for q in P.saved if "bigcommerce" in q["file"]}
P.spare(["key_loop", "key_small"], "963662100110S", pics["switch"], Q, "tact switch under the keys")
P.spare("disc_slot", "963302100110S", pics["mechan"], Q, "disc mechanism behind the slot")
P.spare("rca", "963643101420S", pics["rca-2p"], Q, "phono sockets, 2 pin")
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("FLAT", "work/flat.json", note="shop picture, only 542 px wide")
for k, src in (
    ("af", "AF"),
    ("teaser", "TEASER"),
    ("schraeg", "SCHRAEG"),
    ("frontal", "FRONTAL"),
    ("black", "BLACK"),
    ("rear", "BACK"),
):
    P.camera_file(src, f"work/cam-{k}.json")
P.gaps = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gaps.json")))
P.brief = dict(
    summary="A black table-top CD and USB player: one large cone-shaped jog wheel with hollows in its edge, a lit ring round it, a display housing that rises behind the jog, milky keys at both sides, a long pitch slider and four bright round metal feet.",
    start_from="The DN-SC3900 is the sister unit with a motor platter; take over pieces only where its packet agrees with this one.",
    new_shapes=[
        "Jog cone with 16 round hollows and 8 comma-shaped scoops.",
        "Case with four corner blocks, sunk fields and raised panels that run round the corner.",
        "Front with a leaning face that gets narrower toward both ends.",
        "Display housing whose front edge follows the jog ring.",
        "Slider that runs on an arc round the jog.",
    ],
    look_first=["Jog height: use 106.0 above the desk, not the 111 to 115 of the elevations."],
)
P.play = [
    "PLAY/PAUSE: starts and pauses the track.",
    "CUE: goes back to the cue point.",
    "Jog: scratch with VINYL on, bend the speed with VINYL off, search when paused.",
    "SLIP: the track runs on silently while you scratch or loop.",
    "REVERSE: plays backward.",
    "HOT CUE 1 to 4: jump to stored points; CLR with a number clears it.",
    "A, B, EXIT/RELOOP: loop in, loop out, leave and return.",
    "AUTO LOOP with - and +: loop of a set length, halved or doubled.",
    "SEL: turn to browse, push to choose.",
    "PITCH RANGE: 6, 10, 16 or 100 %.",
    "KEY ADJUST: keeps the key when the pitch changes.",
    "PITCH BEND - and +: short speed change.",
    "BPM SYNC and TAP: tempo from the partner deck or by hand.",
    "START TIME, STOP TIME: how fast the track starts and stops.",
    "TORQUE ADJUST: how heavy the jog feels.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
