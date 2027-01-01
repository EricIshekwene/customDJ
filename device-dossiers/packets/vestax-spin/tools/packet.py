"""Vestax Spin (2009) packet. Run:  python3 -I packet.py [out folder]   (needs the private raw folder; see sources.json)

x right, y toward the player, origin = rear-left corner of the white frame seen from above. z counts from the desk. Heights h count from
the printed face of the silver sheets, which lie H above the desk; the white frame stands a little above them.
Plan places come from work/layout.json (tools/layout_readings.py), read on the maker's straight-on picture. Heights come from the maker's straight
rear and front pictures, solved together (tools/heights.py), and are checked on photos of real units. The underside comes from two photos from below
solved together (tools/underside.py)."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-spin"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)
POSE_OF = os.environ.get("POSE")  # only for overlay tests: "maker" = faders as they stand on the maker's straight-on picture

# ---- sources ---------------------------------------------------------------------------------------------------------------
P.source(
    "TOP",
    "audiofanzine_vestax-spin-95552.jpg",
    title="Maker's straight-on picture of the top, 3,932 px, on the Audiofanzine product page",
    tag="photo",
    tol=0.15,
)
P.source(
    "REAR", "pcdn_Vestax_Spin_Rear1.jpg", title="Maker's straight rear view, 900 px, DJ TechTools news page of November 2009"
)
P.source(
    "FRONT", "pcdn_Vestax_Spin_Front.jpg", title="Maker's straight front view, 900 px, DJ TechTools news page of November 2009"
)
P.source(
    "BELOW1", "yimg_i-img1200x800-1786016851741357k3cf337.jpg", title="Used unit straight from below, Yahoo Auctions o1239881988"
)
P.source(
    "BELOW2", "yimg_i-img1200x900-178987184187991l4is933.jpg", title="Used unit straight from below, Yahoo Auctions j1245261834"
)
P.source(
    "REAR_R",
    "yimg_i-img1200x800-178601685157462h00sl337.jpg",
    title="Used unit, right half of the rear panel (left in the picture)",
)
P.source(
    "REAR_L",
    "yimg_i-img1200x800-17860168516557wlap8l337.jpg",
    title="Used unit, left half of the rear panel (right in the picture)",
)
P.source("LABEL", "yimg_i-img1200x800-17860168518318ywmkvd337.jpg", title="Used unit, label on the underside")
P.source("END_L", "yimg_i-img1200x900-17898718353842gpkvwa15340.jpg", title="Used unit seen from its left end")
P.source("END_R", "yimg_i-img1200x900-17898718177435hqt2nv18371.jpg", title="Used unit seen from its right end")
P.source("TOTAL", "bonedo_Vestax_Spin_Totale.jpg", title="bonedo review: the whole unit at an angle, lit, 2,846 px")
P.source("B_FRONT", "bonedo_Vestax_Spin_Frontpanel-2048x1195.jpg", title="bonedo review: front of the unit")
P.source("B_REAR", "bonedo_Vestax_Spin_Backpanel-2048x1011.jpg", title="bonedo review: rear of the unit")
P.source("B_EQ", "bonedo_Vestax_Spin_EQs_mit_Levelmeter-2048x1362.jpg", title="bonedo review: small faders and level lamps, lit")
P.source("B_JOG", "bonedo_Vestax_Spin_Jogwheel-2048x1362.jpg", title="bonedo review: jog wheel, lit blue")
P.source("B_HUB", "bonedo_Vestax_Spin_Jogplatter_Closeup-2048x1362.jpg", title="bonedo review: middle of the jog wheel")
P.source("B_TOUCH", "bonedo_Vestax_Spin_Touchsensor.jpg", title="bonedo review: edge of the jog wheel, red while it is touched")
P.source("B_PLAY", "googleapis_Vestax_Spin_Transportsektion-2048x1497.jpg", title="bonedo review: play, Set and jump keys")
P.source("B_SPEED", "googleapis_Vestax_Spin_Sync_und_Pitch-2048x1439.jpg", title="bonedo review: SPEED fader and SYNC keys")
P.source("B_CROSS", "googleapis_Vestax_Crossfader-2048x1347.jpg", title="bonedo review: crossfader and channel faders")
P.source(
    "B_PHONES",
    "bonedo_Vestax_Spin_Kopfhoereranschluss-2048x1496.jpg",
    title="bonedo review: headphones socket and its level knob",
)
P.source(
    "B_MIC", "bonedo_Vestax_Spin_Mikrofonanschluss-2048x1361.jpg", title="bonedo review: microphone socket and its level knob"
)
P.source(
    "B_LEVEL", "bonedo_Vestax_Spin_Output_levelmeter-2048x1462.jpg", title="bonedo review: output meter, lit, and the OUTPUT knob"
)
P.source("B_LABEL", "bonedo_Vestax_Spin_Label.jpg", title="bonedo review: headphones keys and the status window, lit")
P.source("B_KNOB", "bonedo_Vestax_Spin_Vestax_for_the_people.jpg", title="bonedo review: left rear corner with the MIC FX knob")
P.source("B_TRIM", "bonedo_Vestax_Spin_Toch_Sensor_potis.jpg", title="bonedo review: touch sensor trims")
P.source("OWNER", "audiofanzine_vestax-spin-3593271.jpg", title="Owner's photo of the right rear corner, daylight")
P.source("OWNER2", "audiofanzine_vestax-spin-3834548.jpg", title="Owner's photo of the whole unit from the front")
P.source(
    "SAMY", "yimg_i-img1200x1200-17925478094138samy0425063.jpg", title="Used unit from the front, Yahoo Auctions v1249140187"
)
P.source("LP9", "yimg_i-img1200x800-17860168512098lp9n0k337.jpg", title="Used unit at an angle, Yahoo Auctions o1239881988")
P.source(
    "CAPS",
    "yimg_i-img900x1200-1794931998685673eala8c8.jpg",
    title="Maker's spare colour cap set seen from below: knob, front knob, long cap, tempo cap",
)
P.source(
    "OPENERS",
    url="https://openers.jp/en/design/design_digital/7942",
    title="openers.jp, November 2009: Vestax Spin, 354 (W) x 240 (D) x 35 (H) mm without protrusions, 45 mm with them, 1.5 kg, USB 5 V 500 mA, adaptor DC 7.5 V 1 A sold separately",
    kind="page",
)
P.source(
    "BONEDO",
    url="https://www.bonedo.de/artikel/vestax-spin",
    title="bonedo review, March 2010: plastic case, 60 mm channel faders, 45 mm pitch faders, 30 mm EQ faders, jogs blue and red when touched",
    kind="page",
)
P.source(
    "DJTT",
    url="https://djtechtools.com/2009/11/06/vestax-spin_apple_stores_controller/",
    title="DJ TechTools, 6 November 2009: new controller, maker's pictures",
    kind="page",
)
P.source(
    "AUCTION1",
    url="https://auctions.yahoo.co.jp/jp/auction/o1239881988",
    title="Used unit, 10 photos: all sides, underside, rear panel close, label",
    kind="page",
)
P.source(
    "AUCTION2",
    url="https://auctions.yahoo.co.jp/jp/auction/j1245261834",
    title="Used unit, 6 photos: all sides and underside",
    kind="page",
)
P.source(
    "CAPSHOP",
    url="https://auctions.yahoo.co.jp/jp/auction/w1252731183",
    title="Maker's COLOR KNOB PACK with all caps and knobs (the listing names Spin and VCI)",
    kind="page",
)
P.source(
    "SPIN2",
    url="https://auctions.yahoo.co.jp/jp/auction/v1252943037",
    title="Used Spin2, 10 photos: top, rear, front corner, label, box",
    kind="page",
)
P.source(
    "SPIN2_T",
    url="https://www.bonedo.de/artikel/einzelansicht/vestax-spin-2-test/2.html",
    title="bonedo review of the Spin2 with pictures",
    kind="page",
)
P.source(
    "TYPHOON",
    url="https://serato.com/dj/hardware/vestax-typhoon",
    title="Serato hardware page of the sister unit Typhoon (packet vestax-typhoon)",
    kind="page",
)
T = P.drawing("work/layout.json", "TOP")

# ---- the levels: change them here only ------------------------------------------------------------------------------------
UP = "REAR+FRONT"
ph = lambda v, how, tol=0.3, src=UP: photo(v, src, how, tol)
fl = lambda v, how, tol=0.15: photo(v, "TOP", how, tol)
rr = lambda v, how, tol=0.4: photo(v, "REAR", how, tol)
fr = lambda v, how, tol=0.4: photo(v, "FRONT", how, tol)
un = lambda v, how, tol=1.5: photo(v, "BELOW1+BELOW2", how, tol)
FRAME_TOP = ph(37.7, "upper edge of the frame above the desk, both pictures solved together", 0.3)
FRAME_UP = photo(
    0.3,
    "TOTAL+B_REAR+OWNER2",
    "inner edges of the frame and the cross bar against the print, five solved photos: 0.1 to 0.35",
    0.2,
)
H = photo(round(37.7 - 0.3, 2), UP, "frame top less the step to the sheet", 0.35)
FRAME_LOW, CASE_TOP, FOOT = (
    ph(31.0, "lower edge of the white band", 0.3),
    rr(30.2, "upper edge of the case below the dark gap", 0.4),
    ph(2.6, "flat bottom of the case above the desk", 0.3),
)
over = lambda z: round(z - float(H), 2)
KNOB, EQCAP, SPEED, FADER = (
    photo(
        17.2,
        "TOTAL+B_REAR+OWNER2+REAR",
        "outline laid over three knobs in five solved photos; the straight rear picture gives 17.6",
        0.4,
    ),
    photo(
        11.5,
        "TOTAL+OWNER2+REAR",
        "coloured lines of all caps laid over their slots in the solved photos: 11.4; outline over the rear edge, put right by the knobs: 11.7",
        0.3,
    ),
    photo(12.2, "REAR", "outline above the frame, corrected in the same way", 0.4),
    photo(13.7, "REAR+FRONT", "outline above the frame, corrected in the same way; channel caps 13.8, crossfader cap 13.65", 0.4),
)
CAPBASE = photo(
    1.3,
    "B_EQ+B_SPEED+TYPHOON",
    "lower edge of the caps over the sheet; value read on the Typhoon, same shadow gap on the Spin",
    0.5,
)
JOGTOP, RIMTOP, RIMLOW = (
    photo(
        9.0,
        "TOTAL+B_REAR+OWNER2+REAR",
        "the 60 dots of both plates found in five solved photos: 8.8 together, 8.1 to 9.7 one by one; the straight pictures give 9.4, the shift on the top picture 8 to 9",
        0.4,
    ),
    photo(7.6, "REAR+FRONT", "upper edge of the rim", 0.4),
    photo(2.4, "REAR+FRONT", "lower edge of the rim", 0.5),
)
JOGPLATE = photo(0.9, "B_TOUCH+B_JOG", "thickness of the bright edge of the plate against the wall of the rim", 0.25)
KEY = photo(0.65, "TOTAL+B_REAR+OWNER2", "signs on ten keys laid over five solved photos: 0.4 to 0.9", 0.25)
KEYX = photo(0.8, "TOTAL+B_REAR+OWNER2", "cross key laid over five solved photos", 0.25)
PANEL_R, PANEL_F = photo(
    6.0,
    "B_REAR+REAR",
    "nine marks of the rear printing in the solved photo from behind, laid at their heights from the straight picture: 4.3 to 5.2, plus 0.7 by which the frame edge reads too far out",
    1.0,
), photo(
    233.5,
    "TYPHOON+SAMY",
    "front recess of the Typhoon laid out through its camera (232.9); jacks of the Spin in a solved photo (234.3)",
    1.2,
)

W, D = T["frame"].w, T["frame"].h
P.identity = dict(
    brand="Vestax",
    model="Spin",
    maker="Vestax Corporation (closed 2014)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2009, "DJTT", "presented on 6 November 2009"),
    status="discontinued",
    naming='Show as "in the style of a compact silver and white 2-channel controller"; never as the maker\'s product.',
    colours=["silver sheets, white frame, white caps"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=fl(15.4, "circle through the corners", 0.3),
    published=dict(
        width_mm=tp(354, "OPENERS"),
        depth_mm=tp(240, "OPENERS"),
        height_mm=tp(35, "OPENERS", "without protrusions: without feet, caps and jogs"),
        height_with_protrusions_mm=tp(
            45, "OPENERS", "agrees with the desk to the rim of the jogs (45.3); the tips of the knobs stand higher"
        ),
        weight_kg=tp(1.5, "OPENERS"),
    ),
    measured=dict(
        frame_top_above_desk_mm=FRAME_TOP,
        frame_lower_edge_above_desk_mm=FRAME_LOW,
        case_top_above_desk_mm=CASE_TOP,
        case_bottom_above_desk_mm=FOOT,
        overall_height_mm=H + KNOB,
        case_width_mm=rr(351.5, "widest line of the case below the frame, the same step as on the Typhoon", 0.6),
        case_depth_mm=photo(239.1, "TOP+REAR", "the case steps in by 1.25 mm on all sides", 0.8),
        scale_proof="354 mm is the published width; with it the fader scales of the same picture come out at 60.1, 45.1 and 45.0 mm and the keys at whole millimetres. The widely copied 380 x 265 x 47 mm is not the unit.",
    ),
    feet=dict(
        count=4,
        dia_mm=19.3,
        centres_mm=[[41, 36.4], [313, 36.4], [41, 199.1], [313, 199.1]],
        note="x from the rear and front pictures, y from two photos from below (their distance +-0.5 mm, both pairs together +-1.5 mm)",
    ),
    engine=dict(
        body_color="#1f1f21",
        face_color="#262628",
        top_color="#c9c9cd",
        accent_color="#f2f2f0",
        legend_color="#5a5850",
        legend_dim_color="#818181",
        top_roughness=0.42,
        top_metalness=0.35,
    ),
    modules=[
        dict(id="upper_sheet", y=[2.9, 83.0], finish="silver, fine sparkling grain"),
        dict(id="lower_sheet", y=[86.4, 237.9], finish="silver, fine sparkling grain"),
    ],
)
P.materials = [
    dict(
        part="frame",
        material="hard plastic (bonedo: plastic case)",
        finish="white, satin gloss; old units turn cream",
        color="#f2f2f0",
        src="B_SPEED",
    ),
    dict(
        part="sheets",
        material="clear plastic sheet printed silver on its back (est)",
        finish="satin with a fine grain and sparkle; dark grey under flash light, light silver in daylight",
        color="#c9c9cd",
        src="OWNER",
    ),
    dict(part="case", material="hard plastic", finish="fine leather-like texture, matt black", color="#1f1f21", src="B_PHONES"),
    dict(
        part="jog plate",
        material="thin metal plate on a plastic wheel (bonedo calls the wheel plastic with a metal look)",
        finish="spun, bright",
        color="#c4c2c2",
        src="B_JOG",
    ),
    dict(
        part="jog rim",
        material="frosted translucent plastic",
        finish="satin above, clear wall; lit blue, red while touched",
        color="#a9acb8",
        src="B_JOG",
    ),
    dict(
        part="caps and knobs",
        material="hard plastic",
        finish="white, satin gloss; old units turn cream",
        color="#f4f4f2",
        src="B_EQ",
    ),
]
P.specs = dict(
    power="USB bus 5 V 500 mA, or adaptor DC 7.5 V 1 A (sold separately); a slide switch at the rear chooses ADAPTOR, OFF or USB",
    weight_kg=1.5,
    jog="touch plate, sensitivity set by two trims at the rear",
    software="algoriddim djay 3 for Mac",
    accessories="gooseneck microphone, USB cable, 6.35 mm to 3.5 mm headphones adaptor, software disc, cloth bag",
)
P.io = [
    dict(panel="rear", what="MASTER OUT, RCA pair", count=1),
    dict(panel="rear", what="TOUCH SENSOR LEVEL trims", count=2),
    dict(panel="rear", what="DC in 7.5 V 1 A", count=1),
    dict(panel="rear", what="power source switch ADAPTOR / OFF / USB", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="microphone 6.35 mm jack with level knob", count=1),
    dict(panel="front", what="headphones 6.35 mm jack with level knob", count=1),
]
P.check("depth of the frame against the published depth", D, 240, "OPENERS", 1.0)
P.check("frame top to case bottom against the published height without protrusions", FRAME_TOP - FOOT, 35, "OPENERS", 1.0)
P.check("rim of the jogs above the desk against the published height with protrusions", H + RIMTOP, 45, "OPENERS", 1.5)
P.check(
    "channel fader scale, first to last tick, against the 60 mm fader",
    fl(60.1, "11 ticks, both channels", 0.15),
    60.0,
    "BONEDO",
    1.0,
)
P.check("SPEED scale, first to last tick, against the 45 mm fader", fl(45.13, "11 ticks, both decks", 0.15), 45.0, "BONEDO", 1.0)
P.check(
    "small fader scale, first to last tick, against the 30 mm fader",
    fl(30.05, "11 ticks, eight faders", 0.15),
    30.0,
    "BONEDO",
    1.0,
)
P.check("crossfader scale, mark to mark (45 mm fader)", fl(44.97, "outer marks", 0.15), 45.0, "TOP", 1.0)
P.check("jog plate against the Typhoon's plate with the same print", fl(102.52, "circle, both jogs", 0.15), 102.4, "TYPHOON", 1.0)
P.check("shell of the USB type B socket, width (standard 12.0)", photo(12.1, "REAR", "shell", 0.3), 12.0, "REAR", 2.0)


# ---- helpers for outlines --------------------------------------------------------------------------------------------------
def rrect(x0, y0, x1, y1, r, n=8):
    """rounded rectangle as points; r = one radius or (rear-left, rear-right, front-right, front-left)"""
    a, b, c, d = r if isinstance(r, tuple) else (r,) * 4
    out = []
    for cx, cy, q, w0 in ((x1 - b, y0 + b, b, 0), (x1 - c, y1 - c, c, 90), (x0 + d, y1 - d, d, 180), (x0 + a, y0 + a, a, 270)):
        for i in range(n + 1):
            t = math.radians(w0 + 90 * i / n)
            out.append([round(cx + q * math.sin(t), 3), round(cy - q * math.cos(t), 3)])
    return out


def barrel(w, d_mid, d_end, r=0.8, n=10):
    """a bar along x whose long sides bulge"""
    top = [
        [w / 2 * (2 * i / n - 1) * (1 - 0.0), -(d_end / 2 + (d_mid - d_end) / 2 * (1 - (2 * i / n - 1) ** 2))]
        for i in range(n + 1)
    ]
    return [[round(x, 3), round(y, 3)] for x, y in top + [[-x, -y] for x, y in top]]


polar = lambda cx, cy, r, a: [round(cx + r * math.sin(math.radians(a)), 3), round(cy - r * math.cos(math.radians(a)), 3)]
hw, hd = float(W) / 2, float(D) / 2

# ---- case, frame, sheets ---------------------------------------------------------------------------------------------------
Z0 = float(FOOT)
SIDE = [
    [24.0, 2.6],
    [20.0, 2.95],
    [15.55, 3.5],
    [12.25, 4.5],
    [10.35, 5.65],
    [8.95, 6.8],
    [7.75, 7.9],
    [6.85, 9.0],
    [5.85, 10.1],
    [4.85, 11.25],
    [4.15, 12.35],
    [3.55, 14.7],
    [2.35, 19.1],
    [0.95, 23.5],
    [0.0, 30.2],
]
REARW = [
    [12.4, 2.6],
    [7.2, 3.0],
    [4.9, 3.5],
    [2.7, 4.5],
    [2.1, 5.65],
    [1.9, 7.9],
    [1.6, 11.25],
    [1.3, 14.7],
    [0.6, 23.5],
    [0.0, 30.2],
]
FRONTW = [
    [16.8, 2.6],
    [11.8, 3.0],
    [9.5, 3.5],
    [7.1, 4.5],
    [5.9, 5.65],
    [5.4, 7.9],
    [4.6, 11.25],
    [3.7, 14.7],
    [1.6, 23.5],
    [0.0, 30.2],
]
RC, FC = (31.2 - 3.1 + 325.9) / 2, (18.6 + 335.3) / 2  # middle of the rear and of the front recess
FEET = [(41.0, 36.4), (313.0, 36.4), (41.0, 199.1), (313.0, 199.1)]
SCREWS = [
    (14.8, 16.8),
    (339.2, 16.8),
    (242.8, 33.5),
    (79.4, 18.6),
    (14.2, 121.0),
    (339.8, 121.0),
    (239.6, 120.9),
    (114.2, 120.9),
    (176.9, 152.9),
    (14.0, 206.4),
    (340.0, 206.4),
    (230.8, 215.7),
    (123.2, 215.7),
]
DIMPLES = [
    (190.7, 40.2),
    (141.0, 40.2),
    (89.8, 29.6),
    (240.3, 69.9),
    (89.5, 69.9),
    (324.8, 171.2),
    (284.2, 171.4),
    (69.2, 171.4),
    (28.8, 171.2),
    (284.5, 205.2),
    (69.1, 205.2),
    (325.0, 216.9),
    (28.7, 216.9),
]


def rise(x, y):
    """height of the outer face over a place of the underside: the highest of the four walls there"""

    def one(wall, e):
        return next((z1 + (z0 - z1) * (i1 - e) / (i1 - i0) for (i0, z0), (i1, z1) in zip(wall, wall[1:]) if i1 <= e <= i0), Z0)

    return max(one(SIDE, min(x - 1.25, 352.75 - x)), one(REARW, y - 1.25), one(FRONTW, 240.3 - y))


def lean(wall, z):
    """how far a wall has moved in at height z"""
    return next((i0 + (i1 - i0) * (z - z0) / (z1 - z0) for (i0, z0), (i1, z1) in zip(wall, wall[1:]) if z0 <= z <= z1), 0.0)


def corner_cut(turn):
    """the outline of the case in a slanting direction: with these the corners stay round (radius 14) at every height"""
    c, s, r = abs(math.cos(math.radians(turn))), abs(math.sin(math.radians(turn))), 14.15
    zs = sorted({z for w in (SIDE, REARW, FRONTW) for _, z in w})
    reach = lambda wall, z: round((175.75 - lean(SIDE, z) - r) * c + (119.55 - lean(wall, z) - r) * s + r, 2)
    low, high = (REARW, FRONTW) if turn > 0 else (FRONTW, REARW)
    return dict(
        pts=[[-reach(low, z), round(z - Z0, 2)] for z in zs[::-1]] + [[reach(high, z), round(z - Z0, 2)] for z in zs],
        d=500,
        turn=turn,
    )


P.part(
    "bottom_case",
    "Lower case with the socket recesses",
    "chassis",
    dict(
        w=rr(351.5, "widest line of the case", 0.6),
        d=photo(239.1, "TOP+REAR", "steps in as much as at the ends", 0.8),
        h=CASE_TOP - FOOT,
    ),
    dims=dict(
        corner_r=fl(14.15, "frame corner less the step", 0.5),
        step_behind_frame=rr(1.25, "frame edge to case edge, both ends", 0.4),
        gap_under_frame=ph(0.8, "dark line between the white band and the case", 0.3),
        side_profile=[
            [
                photo(
                    a,
                    "REAR+TYPHOON",
                    "outline of both ends; read on the 1,800 px picture of the Typhoon, lies on the outline of the Spin",
                    0.5,
                ),
                photo(b, "REAR+TYPHOON", "outline of both ends", 0.4),
            ]
            for a, b in SIDE
        ],
        rear_recess_x0=rr(27.8, "outer edge", 0.6),
        rear_recess_x1=rr(325.9, "outer edge", 0.6),
        rear_recess_top_z=rr(26.8, "outer edge", 0.6),
        rear_recess_border=rr(3.1, "sloped border between the edge and the flat panel", 0.4),
        rear_profile=[
            [
                photo(
                    a,
                    "END_L+END_R",
                    "outline of the case in both photos of the ends, cameras solved: inset, height above the desk",
                    1.2,
                ),
                b,
            ]
            for a, b in REARW
        ],
        front_profile=[
            [
                photo(
                    a,
                    "END_L+END_R",
                    "outline of the case in both photos of the ends, cameras solved: inset, height above the desk",
                    1.2,
                ),
                b,
            ]
            for a, b in FRONTW
        ],
        rear_panel_y=PANEL_R,
        rear_panel_low_z=rr(6.0, "lower edge of the flat panel", 0.6),
        rear_recess_corner_r=rr(4.0, "upper corners", 0.8),
        front_recess_x0=fr(18.6, "outer edge", 0.8),
        front_recess_x1=fr(335.3, "outer edge", 0.8),
        front_recess_top_z=fr(26.9, "outer edge", 0.6),
        front_panel_y=PANEL_F,
        front_panel_low_z=fr(7.0, "lower edge of the flat panel", 0.8),
        foot_ring_dia=ph(27.3, "raised ring round each foot", 0.4),
        foot_ring_h=ph(1.2, "raised ring below the flat bottom", 0.3),
        screw_hole_dia=un(6.3, "13 sunk screw holes", 0.5),
        screw_hole_depth=est(9.0, "the screw heads lie deep in the shade", 4.0),
        pin_mark_dia=un(1.7, "13 small dents", 0.4),
        wall=est(2.5, "usual wall of a moulded case", 0.7),
    ),
    profile=dict(
        what="rounded box whose sides lean and curve in toward the flat bottom, the rear one least, a narrower neck up into the frame, one recess in the rear and one in the front wall, four raised rings for the feet, 13 screw holes",
        base="lowest point of the case, without the rings",
        c="photo",
        src="REAR+BELOW1",
        tol=0.6,
        solids=[
            dict(
                inset=[[a, round(b - Z0, 2)] for a, b in REARW],
                w=351.5,
                d=239.1,
                r=14.15,
                within=[
                    dict(
                        pts=[[round(-175.75 + a, 2), round(b - Z0, 2)] for a, b in SIDE[::-1]]
                        + [[round(175.75 - a, 2), round(b - Z0, 2)] for a, b in SIDE],
                        d=300,
                    ),
                    dict(
                        pts=[[round(-119.55 + a, 2), round(b - Z0, 2)] for a, b in REARW[::-1]]
                        + [[round(119.55 - a, 2), round(b - Z0, 2)] for a, b in FRONTW],
                        d=400,
                        turn=90,
                    ),
                ]
                + [corner_cut(t) for t in (15, 30, 45, 60, 75, -15, -30, -45, -60, -75)],
            ),
            dict(inset=[[0, 0], [0, 6.6]], w=346.6, d=234.5, r=12.0, at=[0, 0, 27.2]),
            dict(box=[338, 218, 60], r=8, at=[0, 0, 13], cut=True),
            dict(
                inset=[[-0.35, 0], [3.1, 7.0]],
                w=298.1,
                d=36.8,
                r=4.0,
                at=[round(RC - hw, 2), round(-hd - 1.0, 2), round(8.4 - Z0, 2)],
                axis=[0, 1, 0],
                cut=True,
            ),
            dict(
                inset=[[-0.35, 0], [3.1, 9.05]],
                w=316.0,
                d=36.8,
                r=9.0,
                at=[round(FC - hw, 2), round(hd + 1.0, 2), round(7.9 - Z0, 2)],
                axis=[0, -1, 0],
                cut=True,
            ),
        ]
        + [
            dict(cyl=[6.3, 18], at=[round(x - hw, 2), round(y - hd, 2), round(rise(x, y) - Z0 - 9.0, 2)], cut=True)
            for x, y in SCREWS
        ]
        + [
            dict(
                rz=[[9.7, -1.2], [12.9, -1.2], [13.65, 0.2], [9.7, 0.2], [9.7, -1.2]], at=[round(x - hw, 2), round(y - hd, 2), 0]
            )
            for x, y in FEET
        ],
    ),
    look=dict(type="chassis"),
    material="hard plastic",
    colour="#1f1f21",
    finish="fine leather-like texture, matt black",
    detail=[
        "Seen from above every level of the case is a rectangle with corners of about 14 mm radius, down to the flat bottom: the leaning ends and the front run round the corners without an edge.",
        "The four walls differ: the two ends curve in most (24 mm), the front leans in 5 mm and then turns in, the rear wall is nearly upright with a small round at its foot.",
        "Between the white frame and the case runs a dark gap about 0.8 mm high; the case steps in 1.25 mm behind the frame.",
        "Rear recess 298 mm wide with a sloped border; the flat panel in it carries all sockets. Front recess 316 mm wide with round upper corners; jacks and level knobs sit at its two ends.",
        "Underside: one piece with the walls, no plate of its own and no vents. 13 sunk screw holes 6.3 mm wide, four raised rings 27.3 mm wide with the feet in them, 13 small dents 1.7 mm wide.",
    ],
    refs=[
        ("REAR", "outline of both ends, rear recess"),
        ("FRONT", "front recess, feet and their rings"),
        ("BELOW1", "underside: screws, feet, rings, dents, front recess"),
        ("BELOW2", "underside of a second unit"),
        ("B_PHONES", "texture, front recess and right front corner"),
        ("END_L", "left end"),
        ("END_R", "right end"),
    ],
    build=[
        "Rounded box 351.5 x 239.1 mm, corner radius 14.15; move the ends in by side_profile, the rear wall by rear_profile and the front wall by front_profile [inset, height above the desk]; keep the corners round.",
        "Neck 2.5 mm further in, up into the white frame.",
        "Hollow it with 2.5 mm walls.",
        "Cut the rear and the front recess with a sloped border.",
        "13 screw holes and four rings on the underside.",
        "Fine leather-like texture on every outer face.",
    ],
    unknown=["ribs and screw posts inside", "depth of the two recesses, better than 1.5 mm", "how deep the screw heads lie"],
)
P.part(
    "case_screw",
    "Case screw, sunk deep",
    "screw",
    dict(dia=est(5.0, "fills most of its 6.3 mm hole", 0.6), h=est(1.6, "usual pan head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(3.0, "usual cross", 0.5)),
    material="steel",
    colour="#26282c",
    finish="black or dark zinc",
    profile=dict(
        what="pan head with a cross",
        c="est",
        src="BELOW1",
        tol=0.6,
        solids=[
            dict(rz=[[0, 0], [2.5, 0], [2.4, 0.9], [1.6, 1.5], [0, 1.6]]),
            dict(box=[3.0, 0.7, 1.2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 1.2], at=[0, 0, 0.8], cut=True),
        ],
    ),
    refs=[("BELOW1", "cross heads seen in several holes"), ("BELOW2", "13 holes"), ("LABEL", "hole beside the label")],
    build=["Pan head 5 mm wide with a cross, 9 mm down in its hole."],
    unknown=["thread and length"],
)
P.part(
    "under_label",
    "Printed label on the underside",
    "label",
    dict(w=un(92.6, "edges", 1.0), d=un(44.0, "edges", 1.0), h=est(0.1, "thin foil", 0.05)),
    look=dict(type="label"),
    material="plastic foil",
    colour="#0f0f10",
    finish="black, satin, white and silver print",
    refs=[("LABEL", "the whole label, readable"), ("BELOW1", "its place"), ("BELOW2", "its place on a second unit")],
    build=["Flat foil 92.6 x 44 mm.", "Leave the maker's words out; three framed text boxes at its right half."],
)
P.part(
    "foot",
    "Round rubber foot",
    "foot",
    dict(dia=ph(19.3, "width of all four feet", 0.3), h=ph(2.6, "from the desk to the bottom of the case, inside the ring", 0.3)),
    look=dict(type="foot"),
    material="rubber",
    colour="#4a4a48",
    finish="matt, dark grey, slightly rough",
    profile=dict(
        what="round disc with a small round at its lower edge",
        c="photo",
        src="FRONT",
        tol=0.3,
        solids=[dict(rz=[[0, 0], [9.2, 0], [9.65, 0.45], [9.65, 2.6], [0, 2.6]])],
    ),
    refs=[
        ("BELOW1", "all four feet"),
        ("BELOW2", "all four feet of a second unit"),
        ("FRONT", "front pair with their rings"),
        ("REAR", "rear pair with their rings"),
    ],
    build=[
        "Round disc 19.3 mm wide, lower edge rounded 0.45 mm.",
        "It stands in a raised ring of the case and comes out of it by 1.4 mm.",
    ],
)
P.part(
    "white_frame",
    "White frame with its cross bar",
    "bezel",
    dict(w=W, d=D, h=FRAME_TOP - FRAME_LOW),
    dims=dict(
        corner_r=fl(15.4, "circle through the corner", 0.3),
        side_bar_w=fl(2.95, "left and right", 0.2),
        rear_bar_w=fl(2.8, "rear", 0.2),
        front_bar_w=fl(3.3, "front", 0.3),
        inner_corner_r=fl(12.5, "circle through the inner corner", 0.4),
        crossbar_y0=fl(83.0, "rear edge", 0.2),
        crossbar_y1=fl(86.4, "front edge", 0.2),
        crossbar_corner_r=fl(5.1, "corners where the cross bar meets the sides", 0.5),
        outer_edge_r=photo(0.8, "B_SPEED", "bright line along the rounded upper edge", 0.3),
        stands_above_sheet=FRAME_UP,
        crossbar_h=est(6.7, "taken as high as the frame; how deep it goes is not visible", 3.0),
    ),
    profile=dict(
        what="outline from above with two windows, pulled up; heights from the lower edge of the white band",
        c="photo",
        src="TOP+REAR",
        tol=0.3,
        solids=[
            dict(
                xy=rrect(-hw, -hd, hw, hd, 15.4),
                h=6.7,
                round=0.45,
                holes=[
                    rrect(2.95 - hw, 2.8 - hd, 351.05 - hw, 83.0 - hd, (12.5, 12.5, 5.1, 5.1)),
                    rrect(2.95 - hw, 86.4 - hd, 351.05 - hw, 238.25 - hd, (5.1, 5.1, 12.5, 12.5)),
                ],
            )
        ],
    ),
    look=dict(type="bezel"),
    material="hard plastic",
    colour="#f2f2f0",
    finish="white, satin gloss; used units are cream (#e6dfc6)",
    detail=[
        "One piece all round, 6.7 mm high at the outside, with a rounded upper edge.",
        "A cross bar 3.4 mm wide parts the two silver sheets at y 83.0 to 86.4.",
        "A thin dark line runs between the frame and the sheets.",
    ],
    refs=[
        ("TOP", "outline, bars and corners"),
        ("B_SPEED", "left rear corner"),
        ("B_PHONES", "right front corner"),
        ("REAR", "height of the band"),
        ("END_L", "yellowed frame of a used unit"),
    ],
    build=[
        "Outline from above, pulled up 6.7 mm.",
        "Cut the two windows; corners 12.5 mm outside, 5.1 mm at the cross bar.",
        "Round the outer upper edge 0.8 mm.",
        "White satin plastic.",
    ],
    unknown=["how the cross bar goes down between the sheets", "how the frame is fixed"],
)
P.part(
    "top_cover",
    "Two silver sheets with all the printing (upper and lower sheet)",
    "plate",
    dict(
        corner_r=fl(12.3, "corners at the frame", 0.5),
        w=fl(347.4, "both sheets, mean", 0.3),
        d=T["sheet_low"].y1 - T["sheet_up"].y0,
        h=est(1.5, "usual sheet for a printed cover; the bright edge of the openings is about 1 mm deep", 0.7),
    ),
    dims=dict(
        upper_sheet_y0=T["sheet_up"].y0,
        upper_sheet_y1=T["sheet_up"].y1,
        lower_sheet_y0=T["sheet_low"].y0,
        lower_sheet_y1=T["sheet_low"].y1,
        sheet_x0=T["sheet_up"].x0,
        sheet_x1=T["sheet_up"].x1,
        inner_corner_r=fl(4.5, "corners at the cross bar", 0.8),
        edge_line=fl(0.4, "dark line round each sheet", 0.2),
    ),
    look=dict(type="plate"),
    material="plastic sheet, printed",
    colour="#c9c9cd",
    finish="silver with a fine grain and sparkle, satin; it mirrors a glowing light softly",
    detail=[
        "Really two sheets: the upper one from y 2.9 to 83.0, the lower one from 86.4 to 237.9; the white cross bar lies between them. Here they are one part so that all openings and all printing stay on one plate: cut out the strip between them.",
        "The colour changes with the light: #dedde3 in the maker's picture, #66656d under a flash, #b9babd in daylight. Take silver paint with fine metal grain.",
        "Each opening shows a bright cut edge about 0.4 mm wide.",
    ],
    refs=[
        ("TOP", "all printing, both sheets"),
        ("OWNER", "grain in daylight"),
        ("B_KNOB", "sparkle under a flash"),
        ("B_PLAY", "cut edges of the openings"),
    ],
    build=[
        "Two flat sheets with rounded corners.",
        "Cut one opening for every control from assembly.json.",
        "Silver metal grain, roughness about 0.42.",
    ],
    unknown=["true thickness", "how the sheets are fixed"],
)

# ---- keys ------------------------------------------------------------------------------------------------------------------


def key(id, name, k, refs, lit=None, **kw):
    a, o = T[k], T["o_" + k]
    w, d = float(a.w), float(a.h)
    K_ = float(KEY)
    P.part(
        id,
        name,
        "button",
        dict(w=a.w, d=a.h, h=KEY, corner_r=fl(1.2, "corner of the key", 0.2)),
        dims=dict(
            opening_w=o.w - 0.2,
            opening_d=o.h - 0.2,
            opening_corner_r=fl(1.8, "corner of the opening", 0.3),
            gap=fl(0.55, "dark line round the key", 0.15),
            top_bevel=photo(0.45, "B_PLAY", "rounded upper edge", 0.15),
            **kw.pop("dims", {}),
        ),
        profile=dict(
            what="flat key with rounded upper edges; it goes down through the sheet",
            c="photo",
            src="B_PLAY+TOP",
            tol=0.25,
            solids=[
                dict(
                    inset=[[0, 0], [0, round(1.5 + K_ - 0.45, 2)], [0.13, round(1.5 + K_ - 0.13, 2)], [0.45, round(1.5 + K_, 2)]],
                    w=w,
                    d=d,
                    r=1.2,
                    at=[0, 0, -1.5],
                )
            ],
        ),
        look=dict(type="button", style="flat"),
        material="translucent plastic",
        colour=kw.pop("colour", "#e6e9ea"),
        finish=kw.pop("finish", "milky white, satin gloss, slightly see-through"),
        light=dict(colour=lit[0], where="the whole key glows", seen=lit[1]) if lit else None,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        refs=refs,
        build=[
            "Rounded box, 1.2 mm corners, upper edges rounded 0.45 mm.",
            "Opening about 0.55 mm larger on every side.",
            "Milky plastic that can glow in one colour.",
        ]
        + kw.pop("build", []),
        **kw,
    )


R2 = lambda what, src: [("TOP", what), (src, what + ", close"), ("OWNER" if src != "OWNER" else "B_LEVEL", what + ", real unit")]
BLUE, GREEN, AMBER, RED = "#8f9cff", "#8fd43a", "#ffa030", "#ff2a3a"
key(
    "key_16",
    "Small key 16 x 6 mm (AUTO, IN/OUT, FX, AUTOMIX, SHIFT)",
    "auto_l",
    R2("AUTO, IN/OUT, FX, AUTOMIX and SHIFT keys", "B_LEVEL"),
)
key("key_8", "Small key 8 x 6 mm (pitch bend - and +)", "nudge_minus_r", R2("keys - and + beside SYNC", "B_SPEED"))
key("key_14", "SYNC key 14 x 6 mm", "sync_r", R2("SYNC keys", "B_SPEED"))
key(
    "key_20",
    "Scratch and headphones key 20 x 10 mm",
    "cue_l",
    R2("scratch and headphones keys", "B_LABEL"),
    (BLUE, "both headphones keys lit blue-white"),
    printed="dark sign on the top",
)
key(
    "key_24",
    "Play key 24 x 14 mm",
    "play_l",
    R2("play keys", "B_PLAY"),
    (BLUE, "play key lit blue: the frame and the play sign glow"),
    dims=dict(
        window_w=fl(20.3, "grey field", 0.15), window_d=fl(10.75, "grey field", 0.15), window_corner_r=fl(0.9, "corners", 0.2)
    ),
    printed="grey field with a light play sign; the rim round it glows",
)
key(
    "key_cue",
    "Set and jump key 20 x 10 mm with a grey field",
    "set_l",
    R2("Set and jump keys", "B_PLAY"),
    dims=dict(
        window_w=fl(17.15, "grey field", 0.15), window_d=fl(7.6, "grey field", 0.15), window_corner_r=fl(0.8, "corners", 0.2)
    ),
    printed="grey field with light signs: the word Set and a dot, or a bent arrow to a dot",
)
K_ = float(KEY)
for id, name, k, extra in (
    ("key_round", "Round key MIC ON/OFF", "mic_onoff", {}),
    (
        "key_rec",
        "Round key REC with a red dot",
        "rec",
        dict(
            printed="red dot 4.95 mm wide, #ce2d02 to #c8102a",
            light=dict(colour=RED, where="the red dot", seen="not seen lit; est"),
        ),
    ),
):
    P.part(
        id,
        name,
        "button",
        dict(dia=T[k].dia, h=KEY),
        dims=dict(
            opening_dia=T["o_round"].dia - 0.2,
            gap=fl(0.5, "dark ring round the key", 0.15),
            top_bevel=photo(0.45, "B_LEVEL", "rounded edge", 0.15),
        ),
        profile=dict(
            what="flat round key with a rounded edge, goes down through the sheet",
            c="photo",
            src="B_LEVEL+TOP",
            tol=0.25,
            solids=[
                dict(
                    rz=[
                        [0, 0],
                        [4.31, 0],
                        [4.31, round(1.05 + K_, 2)],
                        [4.18, round(1.37 + K_, 2)],
                        [3.86, round(1.5 + K_, 2)],
                        [0, round(1.5 + K_, 2)],
                    ],
                    at=[0, 0, -1.5],
                )
            ],
        ),
        look=dict(type="button", style="flat round"),
        material="translucent plastic",
        colour="#e6e9ea",
        finish="milky white, satin gloss",
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch under the key", 0.3)),
        refs=[
            ("TOP", name),
            ("B_LEVEL" if k == "rec" else "B_EQ", name + ", close"),
            ("OWNER", "the round key REC in daylight") if k == "rec" else ("END_L", "among the knobs"),
        ],
        build=["Low cylinder with a rounded edge in a round opening."],
        **extra,
    )


def cross_outline(w, d, a, b, r):
    """a cross of two bars w x b and a x d, arm ends rounded with r, inner corners sharp"""
    out = []
    for q, (l, t) in enumerate(((d, a), (w, b), (d, a), (w, b))):  # rear, right, front, left arm
        o = (b if q % 2 == 0 else a) / 2
        arm = (
            [[-t / 2, o]]
            + [[-t / 2 + r - r * math.cos(math.radians(v)), l / 2 - r + r * math.sin(math.radians(v))] for v in range(0, 91, 15)]
            + [[t / 2 - r + r * math.sin(math.radians(v)), l / 2 - r + r * math.cos(math.radians(v))] for v in range(0, 91, 15)]
        )
        c, s = math.cos(math.radians(90 * q)), math.sin(math.radians(90 * q))
        out += [[round(x * c + y * s, 3), round(x * s - y * c, 3)] for x, y in arm]
    return out


KX = float(KEYX)
CROSS = cross_outline(24.9, 24.8, 6.86, 6.89, 1.1)
P.part(
    "key_cross",
    "Four-way browse key",
    "button",
    dict(w=T["cross_h"].w, d=T["cross_v"].h, h=KEYX),
    dims=dict(
        arm_w=T["cross_v"].w,
        arm_d=T["cross_h"].h,
        corner_r=fl(1.1, "corners of the arms", 0.2),
        opening_arm=fl(8.0, "opening round the arms", 0.2),
        opening_w=T["o_cross_h"].w - 0.2,
        opening_d=fl(7.95, "opening round the arm", 0.2),
    ),
    profile=dict(
        what="a cross with rounded arm ends and rounded upper edges; it goes down through the sheet",
        c="photo",
        src="TOP+B_EQ",
        tol=0.25,
        solids=[dict(xy=CROSS, h=round(1.5 + KX, 2), at=[0, 0, -1.5], round=0.45)],
    ),
    look=dict(type="button", style="cross"),
    material="plastic",
    colour="#efefec",
    finish="white, satin gloss, not see-through",
    motion=dict(kind="rock, four ways", axis="z", travel_mm=est(0.5, "tact switches under the arms", 0.3)),
    refs=R2("cross key between the LOAD signs", "B_EQ"),
    build=[
        "Two bars 24.9 x 6.9 mm crossed, 1.1 mm corners, upper edges rounded 0.5 mm.",
        "Opening of the same outline, 0.55 mm larger on every side.",
    ],
)

# ---- knobs and caps --------------------------------------------------------------------------------------------------------
KT = float(KNOB)
KRZ = [
    [5.92, -1.5],
    [5.92, 3.1],
    [5.82, 4.4],
    [5.77, 5.6],
    [5.62, 6.7],
    [5.5, 7.2],
    [5.28, 8.0],
    [5.1, 9.0],
    [4.85, 10.3],
    [4.6, 11.3],
    [4.1, 12.9],
    [3.55, 14.4],
    [2.9, 15.6],
    [2.1, 16.5],
    [1.1, 17.05],
    [0, KT],
]
flute = lambda a: dict(
    path=[
        [round(r * math.sin(math.radians(a)), 3), round(r * math.cos(math.radians(a)), 3), z]
        for r, z in ((5.85, 7.3), (5.6, 8.6), (5.3, 10.2), (5.05, 11.2), (4.5, 13.0), (4.1, 14.3))
    ],
    dia=1.45,
    cut=True,
)
FIN = [
    [1.2, 14.0],
    [1.6, 16.75],
    [2.6, 16.6],
    [3.9, 16.2],
    [4.6, 15.6],
    [4.95, 14.6],
    [5.3, 11.0],
    [5.6, 8.2],
    [5.75, 6.4],
    [5.5, 5.6],
    [3.0, 5.6],
]
P.part(
    "knob",
    "Bullet knob, white, fluted, with a pointer fin (MIC FX, MIC PITCH, OUTPUT)",
    "knob",
    dict(
        dia=photo(
            11.84, "TOTAL+B_REAR+OWNER2+TYPHOON", "smooth skirt; the outline lies on three knobs in five solved photos", 0.2
        ),
        h=KNOB,
        top_dia=photo(6.6, "B_LEVEL+B_REAR", "smooth dome above the flutes", 0.6),
    ),
    dims=dict(
        opening_dia=fl(13.4, "dark ring, three knobs", 0.2),
        opening_edge_dia=T["knob_out"].dia,
        flute_count=photo(18, "B_KNOB+TYPHOON", "one every 20 degrees, one of them taken by the pointer fin", 0),
        flute_z0=photo(6.8, "B_REAR+B_LEVEL", "lower round ends", 0.4),
        flute_z1=photo(14.0, "B_REAR+B_LEVEL", "upper ends, they run out on the dome", 0.6),
        flute_w=photo(1.35, "B_LEVEL", "between two ribs", 0.3),
        flute_depth=est(0.45, "from the light on the ribs", 0.2),
        pointer_fin_w=photo(1.3, "B_LEVEL+B_KNOB", "raised fin", 0.3),
        pointer_fin_r_top=photo(4.6, "B_LEVEL", "outer corner of the fin near the top", 0.4),
        pointer_fin_z_top=photo(16.2, "B_LEVEL", "the fin leaves the dome a little below its top and runs out nearly level", 0.5),
        pointer_fin_z_low=photo(6.0, "B_LEVEL+B_KNOB", "where it runs into the skirt", 0.6),
    ),
    profile=dict(
        kind="revolve",
        rz=KRZ,
        base="print of the sheet; the smooth skirt goes on down into the hole",
        c="photo",
        src="B_REAR+TOTAL",
        tol=0.35,
        solids=[dict(rz=KRZ)]
        + [flute(20 * i) for i in range(18) if i != 9]
        + [dict(pts=[[-x, z] for x, z in FIN], d=1.3, turn=90)],
    ),
    look=dict(type="knob", style="knob_bullet fluted", cap_color="#f4f4f2", body_color="#f4f4f2", ribs=18),
    material="hard plastic",
    colour="#f4f4f2",
    finish="white, satin gloss",
    detail=[
        "Smooth skirt that runs down into a 13.4 mm hole, 0.8 mm clear all round.",
        "17 flutes with round lower ends between 6.8 and 14 mm, a smooth dome above them.",
        "The pointer is a raised fin, not a groove and not a printed line: it leaves the dome just below its top, runs out nearly level to 4.6 mm and goes straight down to the skirt.",
        "A bright line 0.4 mm wide runs round the hole.",
    ],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=photo(294, "TOP", "from the open ring to the full dot printed beside the knob, seen from its middle", 12),
    ),
    mount="push fit on a shaft (est)",
    refs=[
        ("B_LEVEL", "OUTPUT knob from the side with its fin"),
        ("B_KNOB", "MIC FX knob, flutes and fin"),
        ("B_REAR", "all three from behind"),
        ("TOP", "from above, hole and end marks"),
        ("CAPS", "inside of the knob"),
    ],
    build=[
        "Turn the outline.",
        "Cut 17 round-ended flutes at 20 degree steps.",
        "Add the fin 1.3 mm wide where the 18th flute would be.",
        "Black hole 13.4 mm wide under it.",
    ],
    unknown=["shaft"],
)
EQT = float(EQCAP)
OVAL = [
    [
        round(5.6 * math.copysign(abs(math.cos(t)) ** 0.87, math.cos(t)), 3),
        round(4.1 * math.copysign(abs(math.sin(t)) ** 0.87, math.sin(t)), 3),
    ]
    for t in (2 * math.pi * i / 48 for i in range(48))
]
P.part(
    "eq_cap",
    "Small fader cap with a coloured line (LOW, MID, HIGH: turquoise; GAIN: orange)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(11.2, "TOP+B_EQ", "widest at the base", 0.3),
            d=photo(8.2, "TOP+B_EQ+TOTAL", "base, front to rear", 0.4),
            h=EQCAP,
            color="#f4f4f2",
            finish="satin gloss",
            line=True,
        )
    ),
    dims=dict(
        top_w=fl(10.2, "round ends of the top", 0.2),
        top_d=fl(5.7, "between the two flat faces at the top", 0.3),
        base_above_sheet=CAPBASE,
        line_w=fl(0.6, "coloured line across the top, left to right", 0.15),
        line_depth=photo(0.2, "B_EQ", "the line lies in a shallow groove", 0.15),
        line_goes_down=photo(1.0, "B_EQ", "it bends over both ends of the top", 0.5),
    ),
    profile=dict(
        what="an oval body cut by two flat faces that lean out and run out in the round of the base; heights from the print of the sheet",
        c="photo",
        src="B_EQ+TOP",
        tol=0.4,
        solids=[
            dict(
                xy=OVAL,
                h=round(EQT + 0.5, 2),
                within=[
                    dict(
                        pts=[
                            [-5.6, 1.3],
                            [-5.15, round(EQT - 0.6, 2)],
                            [-4.9, round(EQT - 0.15, 2)],
                            [-4.4, EQT],
                            [4.4, EQT],
                            [4.9, round(EQT - 0.15, 2)],
                            [5.15, round(EQT - 0.6, 2)],
                            [5.6, 1.3],
                        ],
                        d=20,
                    ),
                    dict(
                        pts=[
                            [-4.1, 1.3],
                            [-2.95, round(EQT - 0.4, 2)],
                            [-2.65, EQT],
                            [2.65, EQT],
                            [2.95, round(EQT - 0.4, 2)],
                            [4.1, 1.3],
                        ],
                        d=20,
                        turn=90,
                    ),
                ],
            ),
            dict(box=[12, 0.6, 2], at=[0, 0, round(EQT - 0.2, 2)], cut=True),
            dict(box=[9.6, 0.58, 0.12], at=[0, 0, round(EQT - 0.24, 2)], colour="#2fb5ae"),
        ],
    ),
    look=dict(type="channel_fader"),
    material="hard plastic",
    colour="#f4f4f2",
    finish="white, satin gloss; line #2fb5ae on LOW, MID and HIGH, #f07a20 on GAIN",
    motion=dict(kind="slide", axis="y", travel_mm=fl(30.05, "first to last tick", 0.15)),
    refs=[
        ("B_EQ", "HIGH and GAIN caps from the side, close"),
        ("TOP", "all eight from above"),
        ("B_REAR", "all eight from behind"),
        ("OWNER", "right-hand caps in daylight"),
    ],
    build=[
        "Oval 11.2 x 8.2 mm at the base, sides lean in to 10.2 mm at the top.",
        "Cut it with two leaning planes, 5.7 mm apart at the top and 8.2 mm at the base.",
        "Shallow groove 0.6 mm wide across the top, filled with colour: turquoise, on the GAIN caps orange.",
        "Round the upper edge 0.4 mm.",
    ],
    unknown=["inside and lever"],
)
CT = float(FADER)
arch = lambda w, top, drop, n=8: [
    [round(w * (2 * i / n - 1), 3), round(top - drop * (2 * i / n - 1) ** 2, 3)] for i in range(n + 1)
]
crest = arch(8.9, CT, 0.7)
P.part(
    "fader_cap",
    "Fader cap (both channel faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(19.4, "TOP+B_CROSS", "base, long side", 0.3),
            d=photo(8.6, "TOP+B_CROSS", "base, short side", 0.4),
            h=FADER,
            color="#f4f4f2",
            finish="satin gloss",
            line=False,
        )
    ),
    dims=dict(
        top_w=fl(18.6, "from above", 0.2),
        top_d=photo(7.0, "OWNER2+TOTAL", "crest laid on its own height", 0.4),
        base_d_ends=fl(8.0, "at the two ends, from above", 0.3),
        side_hollow=photo(
            1.2, "B_CROSS+TOP+OWNER2", "both long sides are hollow at the base, the hollow fades out below the crest", 0.4
        ),
        base_above_sheet=CAPBASE,
        crest_w=rr(17.8, "crest over the rear edge", 0.3),
        crest_drop=rr(0.7, "both ends lower than the middle", 0.2),
        groove_w=fl(1.2, "along the middle of the top", 0.2),
        groove_depth=photo(0.55, "B_CROSS", "notch at the end of the crest", 0.2),
    ),
    profile=dict(
        what="bar with an arched top; its long sides are hollow toward the base; heights from the print of the sheet",
        c="photo",
        src="B_CROSS+TOP+REAR",
        tol=0.4,
        solids=[
            dict(
                xy=barrel(19.4, 8.75, 8.0),
                h=CT + 0.5,
                within=[
                    dict(
                        pts=[[-9.7, 1.3], [-9.3, CT - 1.3], [-8.9, CT - 0.7]]
                        + crest[1:-1]
                        + [[8.9, CT - 0.7], [9.3, CT - 1.3], [9.7, 1.3]],
                        d=14,
                    ),
                    dict(
                        pts=[[-4.3, 1.3], [-3.6, CT - 0.7], [-3.3, CT + 0.3], [3.3, CT + 0.3], [3.6, CT - 0.7], [4.3, 1.3]],
                        d=30,
                        turn=90,
                    ),
                ],
            ),
            dict(
                pts=[[-11, CT - 1.4], [-8.9, CT - 1.25]]
                + [[x, round(z - 0.55, 3)] for x, z in crest[1:-1]]
                + [[8.9, CT - 1.25], [11, CT - 1.4], [11, CT + 2], [-11, CT + 2]],
                d=1.2,
                cut=True,
            ),
            dict(cyl=[76, 40], at=[0, 40.67, -5], axis=[0, 0.085, 1], cut=True),
            dict(cyl=[76, 40], at=[0, -40.67, -5], axis=[0, -0.085, 1], cut=True),  # hollow long sides
            dict(box=[1.5, 1.2, 20], at=[-9.6, 0, 0], cut=True),
            dict(box=[1.5, 1.2, 20], at=[9.6, 0, 0], cut=True),
        ],
    ),
    look=dict(type="channel_fader"),
    material="hard plastic",
    colour="#f4f4f2",
    finish="white, satin gloss",
    motion=dict(
        kind="slide", axis="y (channel), x (crossfader)", travel_mm=fl(60.1, "channel, first to last tick; crossfader 45", 0.15)
    ),
    detail=[
        "The same cap is used three times: it stands across its slot on both channel faders and is turned by 90 degrees on the crossfader."
    ],
    refs=[
        ("B_CROSS", "all three caps from the side, close"),
        ("TOP", "all three from above"),
        ("REAR", "crests above the rear edge"),
        ("CAPS", "inside of the cap"),
    ],
    build=[
        "Bar 19.4 x 8.6 mm at the base.",
        "Taper it to 18.6 x 7.0 mm and arch the top by 0.7 mm.",
        "Hollow both long sides: 1.2 mm deep in the middle of the base, running out below the crest.",
        "Groove 1.2 mm wide and 0.55 mm deep along the top and down both ends.",
        "Round all edges about 0.4 mm.",
    ],
    unknown=["inside and lever"],
)
TT = float(SPEED)
SWEEP = [
    (8.15, 1.3),
    (8.1, 2.4),
    (7.3, 3.4),
    (6.45, 4.6),
    (5.65, 6.0),
    (4.9, 7.5),
    (4.25, 9.0),
    (3.7, 10.4),
    (3.2, round(TT - 0.4, 2)),
    (2.7, round(TT + 0.2, 2)),
]
P.part(
    "speed_cap",
    "SPEED fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(15.6, "TOP+B_SPEED", "base", 0.3),
            d=fl(16.3, "lip to lip, from above", 0.3),
            h=SPEED,
            color="#f4f4f2",
            finish="satin gloss",
            line=False,
        )
    ),
    dims=dict(
        top_w=fl(14.0, "ridge", 0.2),
        ridge_d=fl(5.8, "ridge from above", 0.2),
        base_above_sheet=CAPBASE,
        lip_h=photo(2.4, "B_SPEED", "upper edge of the front lip", 0.6),
        hollow_top_h=photo(11.5, "B_SPEED", "the hollow face runs in one sweep up to the ridge", 0.8),
        lip_bulge=fl(1.1, "front and rear edge curve out in the middle", 0.2),
        crest_drop=rr(0.6, "both ends lower than the middle", 0.2),
        groove_w=fl(1.0, "along the middle of the ridge", 0.2),
        groove_depth=est(0.5, "as on the other caps", 0.2),
    ),
    profile=dict(
        what="a ridge between two hollow faces that run out into low lips; heights from the print of the sheet",
        c="photo",
        src="B_SPEED+TOP+REAR",
        tol=0.5,
        solids=[
            dict(
                xy=[
                    [round(x, 3), round(y, 3)]
                    for x, y in [[7.83 * (2 * i / 10 - 1), -(7.05 + 1.1 * (1 - (2 * i / 10 - 1) ** 2))] for i in range(11)]
                    + [[7.83 * (1 - 2 * i / 10), 7.05 + 1.1 * (1 - (2 * i / 10 - 1) ** 2)] for i in range(11)]
                ],
                h=TT + 0.5,
                within=[
                    dict(
                        pts=[
                            [-7.83, 1.3],
                            [-7.75, 3.0],
                            [-7.15, 6.0],
                            [-7.0, TT - 0.9],
                            [-6.7, TT - 0.6],
                            [-3.5, TT - 0.15],
                            [0, TT],
                            [3.5, TT - 0.15],
                            [6.7, TT - 0.6],
                            [7.0, TT - 0.9],
                            [7.15, 6.0],
                            [7.75, 3.0],
                            [7.83, 1.3],
                        ],
                        d=30,
                    ),
                    dict(pts=[[-x, z] for x, z in SWEEP] + [[x, z] for x, z in SWEEP[::-1]], d=30, turn=90),
                ],
            ),
            dict(box=[20, 1.0, 3], at=[0, 0, TT - 0.75], cut=True),
            dict(box=[1.6, 1.0, 20], at=[-7.9, 0, 0], cut=True),
            dict(box=[1.6, 1.0, 20], at=[7.9, 0, 0], cut=True),
        ],
    ),
    look=dict(type="pitch_fader"),
    material="hard plastic",
    colour="#f4f4f2",
    finish="white, satin gloss",
    motion=dict(kind="slide", axis="y", travel_mm=fl(45.13, "first to last tick", 0.15)),
    refs=[
        ("B_SPEED", "left cap from the side, close"),
        ("TOP", "both from above"),
        ("REAR", "crests above the rear edge"),
        ("CAPS", "inside of the cap"),
    ],
    build=[
        "Side outline: low lip, hollow face, ridge, hollow face, low lip.",
        "Front outline 15.6 mm wide at the base, 14.0 mm at the ridge.",
        "Groove 1 mm wide along the ridge and down both ends.",
        "Round all edges about 0.4 mm.",
    ],
    unknown=["inside and lever"],
)

# ---- jog wheels ------------------------------------------------------------------------------------------------------------
JX, JY = {
    "l": photo(
        63.9,
        "TOP+TOTAL+B_REAR+OWNER2",
        "middle of the plate: 64.15 when the top picture is put back by the height of the plate, 63.7 in five solved photos",
        0.4,
    ),
    "r": photo(
        289.6,
        "TOP+TOTAL+B_REAR+OWNER2",
        "middle of the plate: 289.85 when the top picture is put back, 289.6 in five solved photos",
        0.4,
    ),
}, photo(
    147.2,
    "TOP+TOTAL+B_REAR+OWNER2",
    "middle of the plate: 147.35 when the top picture is put back, 146.9 in five solved photos",
    0.4,
)
RT, RL, PT, PH = float(RIMTOP), float(RIMLOW), float(JOGTOP), float(JOGPLATE)
DOTS = ((27.7, 17.3), (31.9, 24.3), (36.45, 29.55), (41.25, 33.66), (46.2, 36.89))
P.part(
    "jog_rim",
    "Jog wheel, frosted rim that glows",
    "jog",
    dict(
        dia=photo(115.4, "TOP+REAR", "outer edge", 0.4),
        h=RIMTOP,
        top_dia=photo(114.8, "B_JOG+TOP", "upper edge", 0.5),
        recess_dia=photo(115.4, "TOP", "no recess: the disc stands above the sheet", 0.4),
    ),
    dims=dict(
        wall_z0=RIMLOW,
        wall_z1=RIMTOP,
        top_ring_inner_dia=photo(102.5, "TOP", "edge of the metal plate", 0.2),
        top_ring_w=photo(6.4, "TOP", "frosted ring outside the metal plate", 0.3),
        step_dia=photo(103.6, "B_TOUCH", "low step that carries the metal plate", 0.6),
        step_h=JOGTOP - JOGPLATE - RIMTOP,
    ),
    profile=dict(
        what="flat disc with an upright clear wall and a low step under the metal plate; heights from the print of the sheet",
        c="photo",
        src="REAR+FRONT+B_TOUCH",
        tol=0.5,
        solids=[
            dict(
                rz=[
                    [0, RL],
                    [57.7, RL],
                    [57.55, round(RT - 0.4, 2)],
                    [57.2, RT],
                    [51.8, RT],
                    [51.5, round(PT - PH, 2)],
                    [0, round(PT - PH, 2)],
                ]
            )
        ],
    ),
    look=dict(
        type="jog_wheel",
        style="jog_flat_disc",
        top_finish="frosted",
        rim_color="#a9acb8",
        top_color="#c4c2c2",
        hub_color="#c4c2c2",
        light="#4a5cff",
    ),
    material="frosted translucent plastic",
    colour="#a9acb8",
    finish="satin above, clear and smooth wall; pale grey unlit",
    detail=[
        "The wall is upright, smooth and clear, without grips or scallops; the inside of the disc shows through it as soft bands.",
        "Lit it glows blue; the side where the plate is touched turns red.",
        "It floats above the sheet, which mirrors it softly as pale rings.",
    ],
    light=dict(
        colour="#4a5cff, #ff3040 while touched",
        where="lamps under the disc; the light comes through the wall and the ring outside the metal plate",
        seen="blue in B_JOG and B_PLAY, red in B_TOUCH",
    ),
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("B_JOG", "rim from the side, lit blue"),
        ("B_TOUCH", "edge close, red"),
        ("B_PLAY", "front of the left rim"),
        ("REAR", "rims above the rear edge"),
        ("TOP", "ring outside the metal plate"),
    ],
    build=[
        "Disc 115.4 mm wide with an upright wall 5.2 mm high.",
        "Low step 103 mm wide under the metal plate.",
        "Clear, slightly frosted material with a blue light below.",
    ],
    unknown=["bearing and board inside"],
)
P.part(
    "jog_base",
    "Black ring under the jog",
    "ring",
    dict(dia=photo(52, "REAR+FRONT", "dark part under the rim", 4), h=est(4.0, "upper end, hidden by the disc", 1.0)),
    profile=dict(
        what="low black drum in the shade under the disc",
        c="photo",
        src="REAR+FRONT",
        tol=1.5,
        solids=[dict(rz=[[26, 0], [26, 2.9], [22, 4.0], [0, 4.0]])],
    ),
    look=dict(type="ring"),
    material="plastic (est)",
    colour="#141416",
    finish="black",
    refs=[("REAR", "dark part under both rims"), ("FRONT", "dark part under both rims"), ("TOP", "covered by the disc")],
    build=["Low drum 52 mm wide."],
    unknown=["its true shape: only its outline shows in the shade under the rim"],
)
P.part(
    "jog_plate",
    "Jog wheel, spun metal plate",
    "jog",
    dict(dia=fl(102.5, "edge, both jogs", 0.2), h=JOGPLATE),
    dims=dict(
        top_above_print=JOGTOP,
        dot_dia=fl(1.5, "black dots", 0.15),
        dot_radii=[fl(v, "mean of 12 dots on each jog", 0.15) for v, _ in DOTS],
        dot_angles_deg=[fl(v, "clockwise from the rear, then every 30 degrees", 0.3) for _, v in DOTS],
        hub_print_dia=fl(45.9, "outermost ring line", 0.2),
        screw_circle_r=fl(13.45, "three screws at 0, 120 and 240 degrees", 0.2),
        countersink_dia=fl(6.5, "ring round each screw", 0.4),
        edge_bevel=est(0.2, "bright edge line", 0.1),
    ),
    profile=dict(
        what="flat disc with a small bevel, three countersunk screw holes",
        c="photo",
        src="TOP+B_HUB",
        tol=0.3,
        solids=[dict(rz=[[0, 0], [51.25, 0], [51.25, round(PH - 0.2, 2)], [51.05, PH], [0, PH]])]
        + [
            dict(
                rz=[[0, round(PH - 0.75, 2)], [2.4, round(PH - 0.75, 2)], [3.25, PH + 0.01], [0, PH + 0.01]],
                at=[round(13.45 * math.sin(math.radians(a)), 3), round(-13.45 * math.cos(math.radians(a)), 3), 0],
                cut=True,
            )
            for a in (0, 120, 240)
        ],
    ),
    look=dict(type="jog_plate"),
    material="metal",
    colour="#c4c2c2",
    finish="spun: fine circles, bright fans of light",
    detail=[
        "60 black dots, dia 1.5 mm, in 12 bent rows of five.",
        "Middle: ring lines 0.75 mm apart from r 22.95 down to 12, left free in a three-armed field with a screw in each arm.",
        "The maker sign in the middle is white: leave it blank.",
    ],
    refs=[
        ("TOP", "print and screws"),
        ("B_HUB", "middle, close"),
        ("B_JOG", "spun finish and edge"),
        ("OWNER", "right plate in daylight"),
    ],
    build=[
        "Disc 102.5 x 0.9 mm with a spun metal finish.",
        "Three countersunk holes on a 13.45 mm radius.",
        "Print the dots and the ring lines.",
    ],
    unknown=["thickness better than 0.25 mm"],
)
P.part(
    "jog_screw",
    "Cross-head countersunk screw",
    "screw",
    dict(dia=photo(4.8, "B_HUB+TOP", "head", 0.3), h=est(0.3, "head level with the plate", 0.2)),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(3.2, "B_HUB", "end to end of the cross", 0.3)),
    material="steel, bright",
    colour="#b8babd",
    finish="bright with a dark ring round it",
    profile=dict(
        what="flat head with a cross",
        c="photo",
        src="B_HUB",
        tol=0.3,
        solids=[
            dict(rz=[[2.0, 0], [2.4, 0.3], [0, 0.3]]),
            dict(box=[3.2, 0.8, 1], at=[0, 0, 0.12], cut=True),
            dict(box=[0.8, 3.2, 1], at=[0, 0, 0.12], cut=True),
        ],
    ),
    refs=[("B_HUB", "three screws, close"), ("TOP", "three screws in each jog")],
    build=["Flat countersunk head 4.8 mm wide with a cross slot."],
    unknown=["thread, probably M2.5 or M3"],
)

# ---- lamps -----------------------------------------------------------------------------------------------------------------
P.part(
    "status_lamp",
    "Round status window (platter sign)",
    "lens",
    dict(dia=T["status"].dia, h=est(0.05, "level with the sheet; its print reads 0.2 mm below the other print", 0.2)),
    look=dict(type="lamp", light="#e0202c"),
    material="translucent window in the print",
    colour="#fafafa",
    finish="milky, grey print of a small platter",
    light=dict(colour="#e0202c", where="the middle glows red", seen="on B_LABEL"),
    refs=[("TOP", "small platter sign between the headphones keys"), ("B_LABEL", "close, lit"), ("OWNER", "in daylight")],
    build=["Flat window 10.7 mm wide.", "Print 36 dots, three grey lens-shaped fields and a dark dot 2.3 mm wide in the middle."],
    unknown=["its use: no page that could be opened names it"],
)
P.part(
    "channel_led",
    "Round lamp (five beside each GAIN fader)",
    "led",
    dict(dia=T["led_l0"].dia, h=est(0.05, "level with the sheet", 0.1)),
    look=dict(type="led"),
    material="window in the print",
    colour="#55555a (unlit)",
    finish="smooth",
    light=dict(colour="red at the rear, then orange, then three green", where="the whole dot", seen="all five lit on B_EQ"),
    refs=[("B_EQ", "left column, all lit"), ("TOP", "two columns of five lamps"), ("OWNER", "right column")],
    build=["Flat round window 2.2 mm wide; pitch 7.5 mm."],
)
P.part(
    "meter_bar",
    "Output meter bar",
    "led",
    dict(w=T["seg_l1"].w, d=T["seg_l1"].h, h=est(0.05, "level with the sheet", 0.1)),
    look=dict(type="led"),
    material="window in the print",
    colour="#55555a (unlit)",
    finish="smooth",
    light=dict(colour="1 to 4 green, 5 orange, 6 and 7 red", where="the whole bar", seen="all lit on B_LEVEL"),
    refs=[("B_LEVEL", "both rows, all lit"), ("TOP", "two rows of seven bars"), ("OWNER", "unlit")],
    build=["Flat bar 4.2 x 1.3 mm; pitch 6.0 mm; rows 6.0 mm apart."],
)

# ---- front and rear parts --------------------------------------------------------------------------------------------------
P.part(
    "jack_635",
    "6.35 mm jack socket (microphone, headphones)",
    "socket",
    dict(
        dia=fr(11.2, "collar in its hole", 0.4),
        protrude=photo(0.4, "B_PHONES", "the collar lies nearly level with the panel", 0.4),
    ),
    dims=dict(
        hole_dia=photo(6.35, "std:6.35 mm jack", "plug diameter", 0.1),
        inner_ring_dia=photo(9.6, "B_PHONES", "rounded inner ring", 0.5),
        hole_depth=est(12, "dark", 5),
    ),
    profile=dict(
        what="round collar with a rounded inner ring and the hole",
        c="photo",
        src="B_PHONES+FRONT",
        tol=0.4,
        solids=[
            dict(rz=[[3.2, -3], [5.6, -3], [5.6, 0.0], [4.95, 0.1], [4.8, 0.4], [4.1, 0.35], [3.2, -0.6], [3.2, -3]]),
            dict(cyl=[6.6, 0.2], at=[0, 0, -3], colour="#050505"),
        ],
    ),
    look=dict(type="socket", style="jack_6_35"),
    material="black plastic",
    colour="#151517",
    finish="gloss",
    refs=[
        ("B_PHONES", "headphones socket, close"),
        ("B_MIC", "microphone socket, close"),
        ("FRONT", "both, straight from the front"),
    ],
    build=["Ring 11.2 mm wide with a rounded inner ring and a 6.35 mm hole.", "No nut."],
)
P.part(
    "front_knob",
    "Level knob at the front, white, with a pointer rib",
    "knob",
    dict(
        dia=fr(9.3, "widest part, both knobs", 0.3),
        protrude=photo(
            6.1, "BELOW1+SAMY+LP9+TOTAL", "tips at y 239.6 from below and in three solved photos, panel at 233.5", 1.3
        ),
        top_dia=photo(7.6, "B_PHONES", "flat end inside its rounded edge", 0.6),
    ),
    dims=dict(
        panel_hole_dia=photo(11.4, "B_PHONES+FRONT", "dark hole round the knob", 0.6),
        rib_w=photo(1.0, "B_PHONES", "pointer rib", 0.3),
        rib_h=photo(0.5, "B_PHONES", "above the flat end", 0.25),
    ),
    profile=dict(
        what="smooth taper with a flat end and a rounded edge; a rib runs from the middle of the end over the edge and down the side",
        c="photo",
        src="B_PHONES+FRONT",
        tol=0.6,
        solids=[
            dict(rz=[[0, -2], [4.65, -2], [4.65, 0], [4.55, 1.6], [4.3, 4.3], [4.1, 5.1], [3.6, 5.65], [2.8, 5.75], [0, 5.7]]),
            dict(pts=[[0.3, 5.0], [0.3, 6.1], [3.3, 6.1], [4.3, 5.5], [4.75, 4.3], [4.95, 0.6], [4.6, 0.1], [3.0, 0.1]], d=1.0),
            dict(cyl=[11.4, 0.1], at=[0, 0, -0.05], colour="#050505"),
        ],
    ),
    look=dict(type="knob", style="knob_bullet smooth", cap_color="#f4f4f2", body_color="#f4f4f2"),
    material="hard plastic",
    colour="#f4f4f2",
    finish="white, satin gloss",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "as the other knobs", 15)),
    refs=[
        ("B_PHONES", "headphones level, close, with the rib"),
        ("B_MIC", "microphone level, close"),
        ("FRONT", "both, straight from the front"),
        ("CAPS", "inside"),
    ],
    build=[
        "Turn the outline.",
        "Add the rib 1 mm wide from the middle of the end down one side.",
        "Dark hole 11.4 mm wide round it.",
    ],
)
RP = lambda x, z, tx=0.3: (rr(x, "rear picture through its camera", tx), rr(z, "rear picture through its camera", tx))
for col, nam, code in (("red", "right", "#c8202c"), ("white", "left", "#e9e6e4")):
    P.part(
        f"rca_{col}",
        f"RCA socket, {col} ring ({nam} channel)",
        "socket",
        dict(
            dia=rr(8.4, "metal barrel (standard 8.3)", 0.2),
            protrude=photo(6.2, "B_REAR", "base and tip in the solved photo from behind", 1.0),
        ),
        dims=dict(
            ring_dia=rr(5.95, "coloured insulator", 0.2),
            hole_dia=rr(3.2, "centre hole", 0.2),
            bush_dia=rr(9.0, "black bush behind the barrel", 0.3),
        ),
        profile=dict(
            what="barrel with the coloured insulator; the base is the panel",
            c="photo",
            src="REAR",
            tol=0.3,
            solids=[
                dict(rz=[[2.98, 0], [4.2, 0], [4.2, 6.0], [4.0, 6.2], [2.98, 6.2], [2.98, 0]], metal=True, colour="#b9babd"),
                dict(rz=[[1.6, 0], [2.97, 0], [2.97, 5.8], [1.6, 5.8], [1.6, 0]], colour=code),
                dict(cyl=[3.2, 1.0], colour="#0a0a0a"),
                dict(cyl=[9.0, 0.8], colour="#0d0d0e"),
            ],
        ),
        look=dict(type="socket", style="rca"),
        material="nickel-plated metal, plastic insulator",
        colour=code,
        finish="bright barrel",
        refs=[
            ("REAR", "MASTER OUT pair straight from behind"),
            ("REAR_R", "rear panel of a used unit, close"),
            ("B_REAR", "real unit from behind"),
        ],
        build=["Metal barrel 8.4 mm wide.", f"{col.title()} insulator with a 3.2 mm hole.", "Black bush 9 mm wide behind it."],
        same_as="rca_red" if col == "white" else None,
    )
P.part(
    "rca_screw",
    "Screw between the RCA sockets",
    "screw",
    dict(dia=rr(6.1, "head", 0.3), h=est(1.6, "low round head", 0.5)),
    look=dict(type="screw"),
    dims=dict(cross_w=est(3.0, "usual cross", 0.5)),
    material="steel",
    colour="#1a1a1b",
    finish="black",
    refs=[("REAR", "head above and between the two sockets"), ("REAR_R", "rear panel of a used unit, close")],
    build=["Round head 6.1 mm wide with a cross."],
    profile=dict(
        what="low round head",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(rz=[[3.05, 0], [3.0, 0.8], [2.3, 1.4], [0, 1.6]]),
            dict(box=[3.0, 0.7, 1.2], at=[0, 0, 0.8], cut=True),
            dict(box=[0.7, 3.0, 1.2], at=[0, 0, 0.8], cut=True),
        ],
    ),
    unknown=["thread"],
)
P.part(
    "trim_knob",
    "Touch sensor trim (small round knob that stands out)",
    "knob",
    dict(
        dia=rr(5.9, "black cap", 0.3), protrude=photo(6.0, "B_REAR+B_TRIM", "base and tip in the solved photo from behind", 1.0)
    ),
    dims=dict(ring_dia=rr(7.4, "hole or ring round it", 0.3), notch_w=est(0.8, "small notch at the top", 0.3)),
    profile=dict(
        what="small round stub with a notch",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(cyl=[7.4, 0.15], colour="#050506"),
            dict(rz=[[2.95, 0], [2.95, 5.5], [2.6, 6.0], [0, 6.0]]),
            dict(box=[0.7, 1.6, 1], at=[0, -2.2, 5.6], cut=True),
        ],
    ),
    look=dict(type="knob", style="trim"),
    material="black plastic",
    colour="#19171a",
    finish="satin",
    motion=dict(kind="rotate", axis="y", range_deg=est(280, "MIN and MAX stand to the lower left and right", 30)),
    refs=[
        ("REAR", "two trims with MIN and MAX"),
        ("B_TRIM", "both trims, close"),
        ("REAR_R", "rear panel of a used unit, close"),
    ],
    build=["Round stub 5.9 mm wide and 6 mm long in a 7.4 mm ring, with a small notch as pointer."],
    unknown=["length better than 1.5 mm"],
)
P.part(
    "dc_jack",
    "DC socket 7.5 V",
    "socket",
    dict(w=rr(9.5, "block", 0.3), hgt=rr(11.3, "block", 0.3), protrude=est(0.3, "block level with the panel", 0.5)),
    dims=dict(
        hole_dia=rr(5.95, "round hole", 0.2),
        pin_ring_dia=rr(3.65, "metal round the pin", 0.3),
        hole_above_block_middle=rr(1.1, "hole centre", 0.2),
    ),
    profile=dict(
        what="block with a round hole and a pin",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(box=[9.5, 11.3, 3.3], at=[0, 0, -3]),
            dict(cyl=[5.95, 4], at=[0.0, -1.1, -2.5], cut=True),
            dict(cyl=[2.0, 2.6], at=[0.0, -1.1, -2.6], metal=True, colour="#b9babd"),
        ],
    ),
    look=dict(type="socket", style="dc_barrel"),
    material="black plastic",
    colour="#111012",
    finish="satin",
    refs=[("REAR", "socket above DC 7.5V 1A"), ("REAR_R", "rear panel of a used unit, close"), ("OPENERS", "power data")],
    build=["Block 9.5 x 11.3 mm with a 5.95 mm hole and a pin."],
    unknown=["pin 2.1 or 2.5 mm"],
)
P.part(
    "power_switch",
    "Slide switch ADAPTOR / OFF / USB",
    "switch",
    dict(w=rr(8.2, "opening", 0.2), hgt=rr(4.2, "opening", 0.2), protrude=est(1.5, "ribbed slider in the opening", 0.8)),
    dims=dict(
        slider_w=rr(2.4, "ribbed slider in its middle position", 0.2),
        slider_hgt=rr(4.0, "slider", 0.3),
        travel_each_way=rr(2.8, "from the three printed dots, 4 mm apart, and the free space", 0.6),
    ),
    profile=dict(
        what="opening with a small ribbed slider",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[dict(box=[8.2, 4.2, 0.1], colour="#060607"), dict(box=[2.4, 3.9, 1.5], bevel=0.2)]
        + [dict(box=[0.3, 5, 0.6], at=[x, 0, 1.2], cut=True) for x in (-0.7, 0, 0.7)],
    ),
    look=dict(type="switch", style="slide_3"),
    material="black plastic",
    colour="#1b1a1c",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=["ADAPTOR", "OFF", "USB"]),
    refs=[
        ("REAR", "switch in OFF, straight from behind"),
        ("REAR_R", "rear panel of a used unit, close"),
        ("OPENERS", "USB or adaptor power"),
    ],
    build=["Opening 8.2 x 4.2 mm.", "Ribbed slider 2.4 mm wide in the middle (OFF)."],
    unknown=["how far the slider stands out"],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=rr(12.1, "metal shell (standard 12.0)", 0.2),
        hgt=rr(10.5, "metal shell (standard 10.7 to 11.0)", 0.3),
        protrude=est(0.3, "about level with the panel", 0.5),
    ),
    dims=dict(
        opening_w=rr(9.4, "inner opening", 0.3),
        opening_hgt=rr(8.4, "inner opening", 0.3),
        tongue_w=photo(5.6, "std:USB type B", "tongue", 0.2),
        tongue_hgt=photo(3.2, "std:USB type B", "tongue", 0.2),
    ),
    profile=dict(
        what="shell with the opening and its tongue",
        c="photo",
        src="REAR",
        tol=0.3,
        solids=[
            dict(box=[12.1, 10.5, 4.3], at=[0, 0, -4], metal=True, colour="#a9abae"),
            dict(
                xy=[[-4.7, 4.2], [4.7, 4.2], [4.7, -2.4], [3.1, -4.2], [-3.1, -4.2], [-4.7, -2.4]], h=9, at=[0, 0, -3.7], cut=True
            ),
            dict(box=[9.3, 8.3, 0.1], at=[0, 0, -3.7], colour="#0a0a0b"),
            dict(box=[5.6, 3.2, 3.9], at=[0, 0, -4], colour="#e6e4e0"),
        ],
    ),
    look=dict(type="socket", style="usb_b"),
    material="nickel-plated shell, white tongue",
    colour="#a9abae",
    finish="bright",
    refs=[("REAR", "socket above (DC5V-500mA)"), ("REAR_R", "rear panel of a used unit, close"), ("OPENERS", "USB connection")],
    build=["Shell 12.1 x 10.5 mm.", "Opening with two cut upper corners.", "White tongue 5.6 x 3.2 mm."],
    unknown=["how deep it sits"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(
        w=rr(3.3, "slot, stands upright", 0.2), hgt=rr(7.6, "slot (standard 3 x 7)", 0.2), protrude=est(0.1, "only a hole", 0.1)
    ),
    dims=dict(depth=est(6, "standard slot", 3)),
    look=dict(type="socket", style="kensington"),
    material="hole in the case",
    colour="#050505",
    finish="dark",
    refs=[("REAR", "upright slot beside the lock sign"), ("REAR_R", "rear panel of a used unit, close")],
    build=["Rounded slot 3.3 x 7.6 mm."],
)
P.part(
    "maker_plate",
    "Printed maker field at the rear",
    "label",
    dict(
        w=rr(36.9, "frame of the field", 0.3), hgt=rr(15.5, "frame of the field", 0.3), protrude=est(0.05, "a thin label", 0.05)
    ),
    look=dict(type="label"),
    material="label",
    colour="#2c2c2e",
    finish="upper half as the panel with light lettering, lower half white with the serial number",
    refs=[("REAR", "field with the maker lettering and the serial number"), ("REAR_R", "the same on a used unit")],
    build=["Leave as a blank zone: maker lettering above, white strip 7 mm high below."],
)

# ---- places: top -----------------------------------------------------------------------------------------------------------
P.place("bottom_case", "body.case", W / 2, D / 2, FOOT, note="lowest point of the case")
P.place("white_frame", "body.frame", W / 2, D / 2, FRAME_LOW, parent="body.case")
P.place("top_cover", "body.sheets", W / 2, D / 2, H - P.parts["top_cover"]["size"]["h"], parent="body.frame")
for i, (x, y) in enumerate(FEET):
    P.place(
        "foot",
        f"body.foot{i + 1}",
        ph(x, "rear and front pictures and two photos from below", 0.5),
        un(y, "two photos from below", 1.5),
        0.0,
        parent="body.case",
    )
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "case_screw",
        f"body.screw{i + 1}",
        un(x, "screw hole"),
        un(y, "screw hole"),
        est(round(rise(x, y) + 7.4, 2), "deep in its hole", 4.0),
        parent="body.case",
        face="bottom",
    )
P.place(
    "under_label",
    "body.label",
    un(176.75, "middle of the label", 1.0),
    un(112.9, "middle of the label", 1.0),
    FOOT,
    parent="body.case",
    face="bottom",
)

SL = lambda n: dict(x=T[n].x, y0=T[n].y0, y1=T[n].y1, w=T[n].w)
POSES = dict(total=dict())
if os.path.exists(f"{P.raw}/work/poses.json"):
    import json

    POSES = json.load(open(f"{P.raw}/work/poses.json"))
at = lambda n, v: POSES.get(POSE_OF, {}).get(n, v) if POSE_OF else v
knob_turn = lambda n: at("turn_" + n, 0) or None
for s, deck, n in (("l", "deck_left", 1), ("r", "deck_right", 2)):
    side = "left" if n == 1 else "right"
    m = lambda k: T[f"{k}_{s}"]
    P.put("key_16", f"{deck}.auto", m("auto"), deck, f"Automatic loop, {side} deck", label="AUTO")
    P.put("key_16", f"{deck}.in_out", m("inout"), deck, f"Loop in and out, {side} deck", label="IN/OUT")
    P.put("key_16", f"{deck}.fx", m("fx"), deck, f"Effect, {side} deck", label="FX")
    P.put("key_8", f"{deck}.nudge_minus", m("nudge_minus"), deck, f"Pitch bend down, {side} deck", label="−")
    P.put("key_14", f"{deck}.sync", m("sync"), deck, f"Sync, {side} deck", label="SYNC")
    P.put("key_8", f"{deck}.nudge_plus", m("nudge_plus"), deck, f"Pitch bend up, {side} deck", label="+")
    P.put(
        "speed_cap",
        f"{deck}.speed",
        (T[f"slot_speed_{s}"].x, fl(at(f"speed_{s}", 37.3), "middle position, beside the dots", 0.3)),
        deck,
        f"Speed fader, {side} deck",
        label="SPEED",
        slot=SL(f"slot_speed_{s}"),
        scale=dict(
            x0=22.15 if n == 1 else 312.28,
            x1=40.89 if n == 1 else 331.1,
            y0=14.67 if n == 1 else 14.87,
            y1=59.8 if n == 1 else 60.0,
            ticks_note="11 ticks on each side, drawn as prints",
        ),
    )
    P.put("jog_rim", f"{deck}.jog", (JX[s], JY), deck, f"Jog wheel, {side} deck")
    P.place("jog_base", f"{deck}.jog_base", JX[s], JY, H, parent="body.sheets")
    P.place(
        "jog_plate", f"{deck}.jog_plate", JX[s], JY, H + JOGTOP - JOGPLATE, parent=f"{deck}.jog", rot=at(f"jog_{s}", 0) or None
    )
    for i, a in enumerate((0, 120, 240)):
        x, y = polar(float(JX[s]), float(JY), 13.45, a + at(f"jog_{s}", 0))
        P.place(
            "jog_screw",
            f"{deck}.jog_screw{i + 1}",
            fl(x, "13.45 mm from the middle", 0.2),
            fl(y, "13.45 mm from the middle", 0.2),
            H + JOGTOP - 0.55,
            parent=f"{deck}.jog_plate",
            face="top",
            rot=[8, 25, -20][i],
        )
    P.put("key_24", f"{deck}.play", m("play"), deck, f"Play / pause, {side} deck", light=BLUE, sublabel="|◄")
    P.put("key_cue", f"{deck}.set", m("set"), deck, f"Set a start point, {side} deck", label="Set", sublabel="◄◄")
    P.put("key_cue", f"{deck}.jump", m("jump"), deck, f"Jump to the start point, {side} deck", sublabel="►►")
    P.put("key_20", f"mixer.scratch_{n}", m("scratch"), "mixer", f"Jog scratches or bends, {side} deck")
    P.put("key_20", f"mixer.phones_{n}", m("cue"), "mixer", f"Headphones cue, {side} deck", light=BLUE)
    for k, nam in (("low", "LOW"), ("mid", "MID"), ("high", "HIGH"), ("gain", "GAIN")):
        P.put(
            "eq_cap",
            f"mixer.{k}_{n}",
            (T[f"slot_{k}_{s}"].x, fl(at(f"{k}_{s}", 59.9), "middle position", 0.4)),
            "mixer",
            f"{nam}, {side} deck",
            label=nam,
            slot=SL(f"slot_{k}_{s}"),
            note="line colour " + ("orange #f07a20" if k == "gain" else "turquoise #2fb5ae"),
        )
    P.put(
        "fader_cap",
        f"mixer.channel_{n}",
        (T[f"slot_ch_{s}"].x, fl(at(f"ch_{s}", 153.7), "middle position", 0.3)),
        "mixer",
        f"Channel fader, {side} deck",
        slot=SL(f"slot_ch_{s}"),
    )
    for i in range(5):
        P.put(
            "channel_led",
            f"mixer.led_{n}_{i + 1}",
            T[f"led_{s}{i}"],
            "mixer",
            f"Level lamp {i + 1} from the rear, {side} deck",
            light=(RED, AMBER, GREEN, GREEN, GREEN)[i],
            inside=True,
        )
    for i in range(7):
        P.put(
            "meter_bar",
            f"mixer.meter_{'LR'[n - 1]}{i + 1}",
            T[f"seg_{s}{i + 1}"],
            "mixer",
            f"Output level {'LR'[n - 1]}, bar {i + 1} from the left",
            light=((GREEN,) * 4 + (AMBER, RED, RED))[i],
            label="LR"[n - 1] if i == 0 else None,
        )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (fl(at("cross", 176.9), "middle position", 0.3), T["slot_cross"].y),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=T["slot_cross"].y, x0=T["slot_cross"].x0, x1=T["slot_cross"].x1, w=T["slot_cross"].h),
)
P.put("knob", "mixer.mic_fx", T["knob_micfx"], "mixer", "Microphone effect", label="MIC FX", rot=knob_turn("micfx"))
P.put("knob", "mixer.mic_pitch", T["knob_micpitch"], "mixer", "Microphone pitch", label="MIC PITCH", rot=knob_turn("micpitch"))
P.put("knob", "mixer.output", T["knob_out"], "mixer", "Output level", label="OUTPUT", rot=knob_turn("out"))
P.put("key_round", "mixer.mic_on_off", T["mic_onoff"], "mixer", "Microphone on or off", label="MIC ON/OFF")
P.put("key_rec", "mixer.rec", T["rec"], "mixer", "Record", label="REC")
P.put("key_16", "browse.automix", T["automix"], "browse", "Automix", label="AUTOMIX")
P.put("key_16", "browse.shift", T["shift"], "browse", "Shift: second use of the keys on the same grey ground", label="SHIFT")
CH, CV = T["cross_h"], T["cross_v"]
P.put(
    "key_cross",
    "browse.cross",
    (CH.x, CV.y),
    "browse",
    "Browse up and down, load left and right",
    label="UP",
    sublabel="DOWN",
    slot=dict(x=CV.x, y0=T["o_cross_v"].y0, y1=T["o_cross_v"].y1, w=fl(8.0, "opening round the arm", 0.2)),
)
P.put("status_lamp", "browse.status", T["status"], "browse", "Status window with a small platter sign")

# ---- places: rear and front ------------------------------------------------------------------------------------------------
rear = dict(face="rear", face_y=PANEL_R)
P.put("rca_red", "rear.master_r", RP(230.6, 16.0), "rear", "Master out, right", label="MASTER OUT", **rear)
P.put("rca_white", "rear.master_l", RP(216.6, 16.0), "rear", "Master out, left", **rear)
P.place("rca_screw", "rear.rca_screw", *[RP(223.6, 19.5)[0], PANEL_R, RP(223.6, 19.5)[1]], face="rear")
P.put("trim_knob", "rear.touch_1", RP(176.45, 16.2), "rear", "Touch sensor level, one deck", label="TOUCH SENSOR LEVEL", **rear)
P.put("trim_knob", "rear.touch_2", RP(156.45, 16.2), "rear", "Touch sensor level, the other deck", **rear)
P.put("dc_jack", "rear.dc", RP(136.5, 15.2), "rear", "DC in 7.5 V", label="DC 7.5V⎓1A", **rear)
P.put(
    "power_switch",
    "rear.power",
    RP(116.4, 14.7),
    "rear",
    "Power source: ADAPTOR, OFF or USB",
    label="ADAPTOR",
    sublabel="USB",
    **rear,
)
P.put("usb_b", "rear.usb", RP(96.2, 15.25), "rear", "USB", label="(DC5V-500mA)", **rear)
P.put("kensington", "rear.lock", RP(248.4, 18.1), "rear", "Security slot", **rear)
P.put("maker_plate", "rear.maker_plate", RP(278.9, 14.5), "rear", "Maker field, left blank", **rear)
FP = lambda x, z: (
    photo(x, "SAMY+LP9+TOTAL+BELOW1", "marks in solved photos of three units, laid on the front panel", 1.2),
    photo(z, "FRONT", "front picture through its camera", 0.6),
)
front = dict(face="front", face_y=PANEL_F)
P.put("jack_635", "front.mic", FP(38.4, 16.8), "front", "Microphone in", **front)
P.put("front_knob", "front.mic_level", FP(66.2, 16.8), "front", "Microphone level", **front)
P.put("front_knob", "front.phones_level", FP(287.4, 16.8), "front", "Headphones level", **front)
P.put("jack_635", "front.phones", FP(314.3, 16.8), "front", "Headphones", **front)

# ---- printing on the sheets ------------------------------------------------------------------------------------------------
INK, FIELD, KEYINK, WINDOW, PALE = "#5a5850", "#818181", "#4a4b4d", "#919191", "#e6e9ea"
KL, PL = float(KEY), round(PT + 0.03, 2)


def say(t, x0, y0, x1, y1, src="TOP", size=None, **k):
    P.print("printed_text", [x0, y0, x1, y1], src, text=t, size_mm=round(size or y1 - y0, 2), color=k.pop("color", INK), **k)


def line(points, w, src="TOP", **k):
    x, y = [p[0] for p in points], [p[1] for p in points]
    P.print("printed_line", [min(x), min(y), max(x), max(y)], src, points=points, line_mm=w, color=k.pop("color", INK), **k)


def fill(x0, y0, x1, y1, color, src="TOP", r=0.2, **k):
    P.print("printed_fill", [x0, y0, x1, y1], src, color=color, corner_r=r, **k)


def arc(cx, cy, r_outer, w, a0, a1, src="TOP", **k):
    P.print(
        "printed_arc",
        [round(cx - r_outer, 2), round(cy - r_outer, 2), round(cx + r_outer, 2), round(cy + r_outer, 2)],
        src,
        centre=[cx, cy],
        r_outer=r_outer,
        w_centre=w,
        w_ends=w,
        arcs=[dict(a0=a0, a1=a1, w0=w, w1=w)],
        color=k.pop("color", INK),
        **k,
    )


def spots(points, dia, src="TOP", **k):
    x, y = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_dots",
        [round(min(x) - dia / 2, 2), round(min(y) - dia / 2, 2), round(max(x) + dia / 2, 2), round(max(y) + dia / 2, 2)],
        src,
        points=points,
        dot_mm=dia,
        color=k.pop("color", INK),
        **k,
    )


def shape(points, src="TOP", **k):
    x, y = [p[0] for p in points], [p[1] for p in points]
    P.print(
        "printed_icon",
        [round(min(x), 2), round(min(y), 2), round(max(x), 2), round(max(y), 2)],
        src,
        outline=[[round(a, 2), round(b, 2)] for a, b in points],
        color=k.pop("color", INK),
        icon=k.pop("icon", "sign"),
        **k,
    )


for t, *q in (
    ("SPEED", 26.61, 5.1, 36.35, 7.49),
    ("SPEED", 316.68, 5.28, 326.42, 7.67),
    ("MIC FX", 87.18, 7.76, 98.3, 10.06),
    ("MIC PITCH", 112.08, 7.76, 128.35, 10.06),
    ("MIC ON/OFF", 134.88, 10.8, 154.27, 13.1),
    ("AUTOMIX", 168.33, 11.72, 184.51, 14.01),
    ("REC", 205.19, 10.75, 211.62, 13.05),
    ("OUTPUT LEVEL", 233.59, 9.88, 257.67, 12.18),
    ("OUTPUT", 276.7, 7.86, 290.03, 10.15),
    ("L", 222.8, 14.3, 224.31, 16.6),
    ("R", 222.5, 20.1, 224.4, 22.4),
    ("AUTO", 64.93, 35.34, 74.49, 37.64),
    ("AUTO", 278.44, 35.34, 287.91, 37.64),
    ("IN/OUT", 63.83, 51.51, 75.96, 53.81),
    ("IN/OUT", 277.34, 51.51, 289.38, 53.81),
    ("FX", 67.97, 67.93, 71.74, 70.21),
    ("FX", 281.48, 67.93, 285.25, 70.21),
    ("LOOP", 51.7, 49.4, 60.52, 51.7),
    ("LOOP", 292.78, 49.4, 301.61, 51.7),
    ("EQ", 106.48, 32.9, 110.71, 35.3),
    ("EQ", 242.42, 32.9, 246.55, 35.3),
    ("LOW", 89.38, 36.53, 95.91, 38.5),
    ("MID", 105.83, 36.53, 111.26, 38.5),
    ("HIGH", 121.09, 36.53, 127.89, 38.5),
    ("GAIN", 140.39, 36.45, 148.48, 38.45),
    ("GAIN", 204.36, 36.5, 212.45, 38.5),
    ("LOW", 225.32, 36.75, 231.94, 38.72),
    ("MID", 241.86, 36.75, 247.29, 38.72),
    ("HIGH", 257.03, 36.75, 263.83, 38.72),
    ("UP", 174.68, 30.65, 178.17, 32.58),
    ("DOWN", 171.83, 61.62, 181.02, 63.6),
    ("LOAD", 160.89, 36.9, 168.61, 38.83),
    ("1", 164.2, 39.93, 165.03, 41.86),
    ("LOAD", 184.05, 36.9, 191.86, 38.83),
    ("2", 187.27, 39.9, 188.56, 41.86),
    ("SYNC", 27.34, 68.7, 35.89, 71.0),
    ("SYNC", 317.32, 68.98, 325.87, 71.28),
    ("−", 15.21, 69.53, 17.97, 69.95),
    ("−", 305.28, 69.81, 308.04, 70.22),
    ("+", 45.17, 68.33, 48.02, 71.09),
    ("+", 335.25, 68.61, 338.1, 71.37),
):
    say(t, *q)
for a, b, c, d in (
    (92.05, 103.97, 112.52, 125.12),
    (227.98, 239.82, 248.41, 260.95),
):  # brackets that tie LOW, MID and HIGH to the word EQ
    line([[a, 34.88], [a, 33.66], [b, 33.66]], 0.36, note="bracket beside EQ")
    line([[c, 33.66], [d, 33.66], [d, 34.88]], 0.36, note="bracket beside EQ")
for a, b in ((55.9, 58.22), (297.2, 294.9)):  # brackets that tie AUTO and IN/OUT to the word LOOP
    line([[b, 42.6], [a, 42.6], [a, 48.3]], 0.36, note="bracket beside LOOP")
    line([[a, 52.8], [a, 58.5], [b, 58.5]], 0.36, note="bracket beside LOOP")


def ticks(xs, y0, step, count):
    for i in range(count):
        y = round(y0 + step * i, 2)
        line([[xs[0], y], [xs[1], y]], 0.33)
        line([[xs[2], y], [xs[3], y]], 0.33)


for xs in (
    (85.28, 89.7, 95.28, 99.69),
    (101.29, 105.69, 111.28, 115.68),
    (117.27, 121.67, 127.27, 131.65),
    (137.38, 141.76, 147.35, 151.72),
):
    ticks(xs, 44.81, 3.005, 11)
for xs in (
    (201.34, 205.69, 211.34, 215.66),
    (221.26, 225.59, 231.21, 235.6),
    (237.24, 241.61, 247.2, 251.59),
    (253.2, 257.6, 263.2, 267.6),
):
    ticks(xs, 44.96, 3.005, 11)
ticks((22.15, 28.89, 34.17, 40.89), 14.67, 4.513, 11)
ticks((312.28, 319.07, 324.28, 331.1), 14.87, 4.513, 11)
for xs in ((143.91, 153.51, 159.09, 168.66), (184.89, 194.44, 200.04, 209.61)):
    ticks(xs, 123.63, 6.006, 11)
for x in (154.4, 176.9, 199.4):
    line([[x, 207.6], [x, 216.2]], 0.33)
    line([[x, 223.3], [x, 232.0]], 0.33)
spots([[84.18, 59.84], [132.8, 59.86], [220.08, 60.0], [268.73, 59.97]], 1.17, note="middle position of LOW, MID and HIGH")
spots([[20.25, 37.23], [43.0, 37.23], [310.37, 37.44], [333.14, 37.41]], 1.17, note="middle position of the SPEED faders")
spots([[120.2, 11.0]], 1.15, note="middle position of MIC PITCH")
for x, y in ((88.06, 27.02), (115.53, 27.02), (278.93, 26.93)):
    arc(x, y, 0.85, 0.35, 0, 360, note="open ring: turned down")
spots([[97.17, 26.9], [124.63, 26.92], [287.85, 27.05]], 1.48, note="full dot: turned up")

# grey grounds that show the second use of a key with SHIFT
f = T["field_shift"]
fill(f.x0, f.y0, f.x1, f.y1, "#7e7e86", r=1.2, note="ground round the SHIFT key")
say("SHIFT", 172.47, 68.79, 180.1, 70.72, color=PALE)
for n, t in (("play_l", "|◄"), ("set_l", "◄◄"), ("jump_l", "►►"), ("play_r", "|◄"), ("set_r", "◄◄"), ("jump_r", "►►")):
    f = T[f"field_{n}"]
    fill(f.x0, f.y0, f.x1, f.y1, FIELD, r=0.3, note="ground of the second use with SHIFT")
    c, v = float(f.x), float(f.y)
    a = 0.97 if t == "|◄" else 1.6
    say(t, round(c - a, 2), round(v - 1.0, 2), round(c + a, 2), round(v + 1.0, 2), color=PALE)


def headphones(cx, cy, r, w, box, cup, color, **k):
    """band as an arc, two cushions and two outer shells; all in mm from the middle of the band"""
    arc(cx, cy, r, w, -112, 112, color=color, icon="headphones", **k)
    for s in (-1, 1):
        fill(
            *[
                round(v, 2)
                for v in (min(cx + s * box[0], cx + s * box[1]), cy + box[2], max(cx + s * box[0], cx + s * box[1]), cy + box[3])
            ],
            color,
            r=0.1,
            icon="headphones",
            **k,
        )
        fill(
            *[
                round(v, 2)
                for v in (min(cx + s * cup[0], cx + s * cup[1]), cy + cup[2], max(cx + s * cup[0], cx + s * cup[1]), cy + cup[3])
            ],
            color,
            r=0.4,
            icon="headphones",
            **k,
        )


headphones(335.3, 230.05, 4.27, 0.66, (1.18, 2.33, -0.65, 3.65), (2.52, 3.32, -0.05, 3.1), "#26262a")
arc(19.75, 228.05, 1.7, 1.65, 0, 360, icon="microphone", color="#26262a", note="head of the microphone, a full disc 3.4 mm wide")
shape([[18.0, 228.5], [20.1, 229.75], [17.5, 233.0], [16.0, 232.15]], icon="microphone", color="#26262a", note="body, full")
line([[16.7, 232.8], [16.75, 234.0], [16.4, 234.7], [15.75, 235.25]], 0.5, icon="microphone", color="#26262a", note="cable")

# prints on the keys (level: the top of the key)
for dx, n in ((0.0, "l"), (225.6, "r")):
    fill(round(26.06 + dx, 2), 212.7, round(46.36 + dx, 2), 223.46, WINDOW, r=0.9, level=KL, note="grey field of the play key")
    shape(
        [[33.88 + dx, 214.88], [33.88 + dx, 221.36], [40.64 + dx, 218.12]],
        level=KL,
        color=PALE,
        icon="play sign",
        note="full triangle",
    )
    fill(round(59.13 + dx, 2), 214.28, round(76.31 + dx, 2), 221.85, WINDOW, r=0.8, level=KL, note="grey field of the Set key")
    say("Set", round(61.6 + dx, 2), 216.5, round(68.4 + dx, 2), 219.7, level=KL, color=PALE)
    spots([[round(72.3 + dx, 2), 218.15]], 2.9, level=KL, color=PALE, note="dot beside the word Set")
    fill(round(85.07 + dx, 2), 214.3, round(102.17 + dx, 2), 221.98, WINDOW, r=0.8, level=KL, note="grey field of the jump key")
    line(
        [
            [round(x + dx, 2), y]
            for x, y in ((87.97, 218.93), (89.03, 217.33), (90.7, 216.4), (92.7, 216.13), (94.37, 216.6), (95.87, 217.5))
        ],
        0.55,
        level=KL,
        color=PALE,
        icon="jump arrow",
        note="bent arrow, its head 1.6 mm wide points at the dot",
    )
    shape([[96.67 + dx, 216.13], [97.43 + dx, 218.4], [95.1 + dx, 218.27]], level=KL, color=PALE, icon="head of the jump arrow")
    spots([[round(98.63 + dx, 2), 219.1]], 2.47, level=KL, color=PALE, note="dot of the jump key")
for cx in (154.7, 198.65):
    headphones(cx, 95.75, 3.93, 0.35, (1.17, 2.02, -0.62, 3.45), (2.33, 2.93, 0.0, 2.85), KEYINK, level=KL)
for dx, dy in ((0.0, 0.0), (96.37, 0.1)):  # needle of a pickup with two bent arrows, the same way round on both keys
    q = lambda pts: [[round(x + dx, 2), round(y + dy, 2)] for x, y in pts]
    body = q(
        (
            (125.87, 98.23),
            (126.2, 98.57),
            (129.5, 95.83),
            (131.4, 94.07),
            (131.2, 93.73),
            (132.4, 92.53),
            (131.8, 91.93),
            (130.57, 93.07),
            (130.27, 92.93),
            (128.67, 94.6),
            (128.4, 94.53),
            (128.17, 94.9),
            (128.57, 95.27),
        )
    )
    shape(body, level=KL, color=KEYINK, icon="pickup needle", note="full")
    line(q(((129.33, 95.83), (131.5, 97.67))), 0.35, level=KL, color=KEYINK, icon="pickup needle", note="finger lift")
    line(q(((126.9, 96.17), (125.83, 95.0), (125.4, 93.67))), 0.4, level=KL, color=KEYINK, icon="bent arrow to the rear")
    shape(
        q(((124.97, 92.6), (125.97, 93.6), (124.83, 94.0))),
        level=KL,
        color=KEYINK,
        icon="bent arrow to the rear",
        note="arrow head, full",
    )
    line(q(((128.23, 97.5), (129.5, 98.43), (130.77, 98.93))), 0.4, level=KL, color=KEYINK, icon="bent arrow to the front")
    shape(
        q(((131.77, 99.37), (130.83, 98.43), (130.4, 99.47))),
        level=KL,
        color=KEYINK,
        icon="bent arrow to the front",
        note="arrow head, full",
    )

spots([[208.75, 20.3]], 4.95, level=KL, color="#c8102a", note="red dot on the REC key")

# status window: a small platter
SX, SY = 176.87, 95.62
spots(
    [polar(SX, SY, r, a + 30 * i) for i in range(12) for r, a in ((4.7, 3.7), (3.9, -3.0), (3.15, -13.2))],
    0.4,
    level=0.06,
    color="#77787c",
    note="12 bent rows of three dots",
)
arc(SX, SY, 1.155, 1.13, 0, 360, level=0.06, color="#4a3a3c", note="dark dot 2.3 mm wide in the middle; it glows red")
for a in (60, 180, 300):
    arc(
        SX,
        SY,
        2.6,
        0.72,
        a - 34,
        a + 34,
        level=0.06,
        color="#77787c",
        note="grey lens: outer edge r 2.6, inner edge a flat arc 1.5 mm from the middle",
    )

# jog plates (level: the top of the plate); angles clockwise from the rear
for s in "lr":
    cx, cy = float(JX[s]), float(JY)
    turn = at(f"jog_{s}", 0)
    spots(
        [polar(cx, cy, r, a + 30 * i + turn) for i in range(12) for r, a in DOTS],
        1.5,
        level=PL,
        color="#1a1a1c",
        note="12 bent rows of five dots",
    )
    arc(cx, cy, 23.1, 0.3, 0, 360, level=PL, color="#1a1a1c", note="outer ring line of the middle")
    for i in range(1, 16):
        r = round(23.1 - 0.75 * i, 2)
        c = (r * r + 59.1**2 - 47.0**2) / (2 * r * 59.1)
        if c < 1:
            q = round(math.degrees(math.acos(max(-1, c))), 2)
            P.print(
                "printed_arc",
                [round(cx - r, 2), round(cy - r, 2), round(cx + r, 2), round(cy + r, 2)],
                "TOP",
                level=PL,
                centre=[cx, cy],
                r_outer=r,
                w_centre=0.32,
                w_ends=0.32,
                color="#1a1a1c",
                arcs=[dict(a0=a - q + turn, a1=a + q + turn, w0=0.32, w1=0.32) for a in (60, 180, 300)],
                note="ring lines, only inside three arcs of radius 47",
            )
    for a in (60, 180, 300):
        px, py = polar(cx, cy, 59.1, a + turn)
        arc(
            px,
            py,
            47.15,
            0.3,
            a + 180 + turn - 21.4,
            a + 180 + turn + 21.4,
            level=PL,
            color="#1a1a1c",
            note="edge of the free three-armed field",
        )
    P.brand([round(cx - 5.3, 2), 142.4, round(cx + 5.3, 2), 152.0], "TOP", "white maker sign in the middle of the jog", level=PL)
P.brand([46.0, 12.1, 80.0, 26.1], "TOP", "maker lettering and slogan, left rear")
P.brand([164.7, 105.0, 187.9, 116.6], "TOP", "model name, white, middle")
P.brand([160.4, 191.3, 193.0, 202.2], "TOP", "clear sticker with the sign of the software maker, middle front")

# ---- printing on the rear panel (x, z; it lies on the rear panel at y 6) ---------------------------------------------
RI = "#d9d9db"
for t, *q in (
    ("MASTER OUT", 213.9, 8.4, 232.2, 10.75),
    ("MIN", 178.7, 9.4, 182.8, 11.2),
    ("MAX", 169.4, 9.4, 174.2, 11.2),
    ("MIN", 158.8, 9.4, 162.9, 11.2),
    ("MAX", 149.6, 9.4, 154.4, 11.2),
    ("TOUCH SENSOR LEVEL", 151.8, 6.75, 180.7, 8.8),
    ("ADAPTOR", 119.5, 20.05, 130.6, 22.2),
    ("OFF", 113.6, 20.05, 118.5, 22.2),
    ("USB", 106.8, 20.05, 112.0, 22.2),
    ("(DC5V-500mA)", 88.0, 6.7, 103.7, 8.8),
):
    say(t, *q, src="REAR", face="rear", color=RI)
say(
    "DC 7.5V⎓1A",
    128.6,
    6.8,
    144.6,
    8.8,
    src="REAR_R+REAR",
    face="rear",
    color=RI,
    note="the maker's first pictures show DC 9V 500mA here; used units and the manual page data say 7.5 V 1 A",
)
spots(
    [[120.5, 19.15], [116.5, 19.15], [112.5, 19.15]],
    1.0,
    src="REAR",
    face="rear",
    color=RI,
    note="the three places of the switch",
)
for x in (176.45, 156.45):
    line(
        [[round(x + 2.4, 2), 12.6], [round(x + 1.9, 2), 13.5]],
        0.35,
        src="REAR",
        face="rear",
        color=RI,
        note="end tick of the trim",
    )
    line(
        [[round(x - 2.4, 2), 12.6], [round(x - 1.9, 2), 13.5]],
        0.35,
        src="REAR",
        face="rear",
        color=RI,
        note="end tick of the trim",
    )
    line([[x, 21.0], [x, 22.4]], 0.35, src="REAR", face="rear", color=RI, note="middle tick of the trim")
rp = lambda pts, w, **k: P.print(
    "printed_path" if len(pts) > 2 else "printed_line",
    [min(a for a, _ in pts), min(b for _, b in pts), max(a for a, _ in pts), max(b for _, b in pts)],
    "REAR",
    face="rear",
    points=[[round(a, 2), round(b, 2)] for a, b in pts],
    line_mm=w,
    color=k.pop("color", RI),
    **k,
)
rs = lambda pts, icon, **k: P.print(
    "printed_icon",
    [min(a for a, _ in pts), min(b for _, b in pts), max(a for a, _ in pts), max(b for _, b in pts)],
    "REAR",
    face="rear",
    outline=[[round(a, 2), round(b, 2)] for a, b in pts],
    icon=icon,
    color=k.pop("color", RI),
    **k,
)
ring = lambda cx, cz, r, a0, a1, n=16: [
    [cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
    for i in range(n + 1)
]
rs(ring(125.2, 10.85, 0.6, 0, 360), "polarity of the DC plug: centre plus", note="dot in the middle")
rp(ring(125.2, 10.85, 1.4, 50, 310), 0.4, note="polarity sign: ring open toward the plus")
rp([[128.4, 10.85], [125.2, 10.85]], 0.35)
rp([[123.8, 10.85], [121.5, 10.85]], 0.35)
rp([[129.0, 10.85], [130.0, 10.85]], 0.35, note="plus")
rp([[129.5, 10.35], [129.5, 11.35]], 0.35, note="plus")
rp([[119.6, 10.85], [120.6, 10.85]], 0.35, note="minus")
rs([[239.6, 7.7], [245.4, 7.7], [245.4, 12.1], [239.6, 12.1]], "plain padlock, body")
rp(
    [[240.9, 12.1]] + ring(242.5, 13.4, 1.6, 180, 0) + [[244.1, 12.1]],
    0.75,
    icon="plain padlock, shackle",
    note="on the unit a dark K stands on the body: leave it out",
)
P.print("printed_icon", [313.2, 11.4, 320.2, 17.2], "REAR", face="rear", icon="CE sign", color=RI)
rs([[303.6, 7.7], [309.1, 7.7], [309.1, 8.9], [303.6, 8.9]], "crossed-out bin, bar below")
rp([[310.0, 10.2], [302.9, 18.2]], 0.35, icon="crossed-out bin")
rp([[302.9, 10.2], [310.0, 18.2]], 0.35, icon="crossed-out bin")
rp([[308.3, 16.2], [307.6, 10.4], [305.0, 10.4], [304.5, 16.2], [308.3, 16.2]], 0.35, icon="crossed-out bin, body")
rp([[308.7, 16.9], [304.0, 16.9]], 0.5, icon="crossed-out bin, lid")
P.print(
    "printed_frame",
    [32.0, 16.0, 86.2, 22.6],
    "REAR",
    face="rear",
    line_mm=0.35,
    corner_r=1.0,
    color=RI,
    note="frame with two warning lines",
)
say("WARNING : SHOCK HAZARD - DO NOT OPEN.", 39.2, 19.65, 84.6, 21.45, src="REAR", face="rear", color=RI)
say("AVIS : RISQUE DE CHOC ELECTRIQUE-NE PAS OUVRIR.", 33.2, 17.15, 84.6, 18.95, src="REAR", face="rear", color=RI)
P.print(
    "printed_frame",
    [32.0, 6.4, 73.9, 15.4],
    "REAR",
    face="rear",
    line_mm=0.35,
    corner_r=0.6,
    color=RI,
    note="frame with a warning triangle at each end",
)
P.print(
    "printed_fill",
    [42.4, 11.4, 63.6, 15.1],
    "REAR",
    face="rear",
    color=RI,
    corner_r=0.1,
    note="light bar behind the word CAUTION",
)
say("CAUTION", 43.6, 11.9, 62.7, 14.6, src="REAR", face="rear", color="#2c2c2e")
say("RISK OF ELECTRIC", 44.0, 9.4, 62.1, 11.0, src="REAR", face="rear", color=RI)
say("SHOCK, DO NOT OPEN", 42.9, 6.9, 62.7, 8.5, src="REAR", face="rear", color=RI)
rs([[64.5, 7.3], [72.8, 7.3], [68.65, 14.5]], "warning triangle with a flash")
rp([[68.2, 13.0], [69.3, 10.8], [68.1, 10.9], [68.9, 8.3]], 0.45, color="#2c2c2e", icon="flash in the triangle")
rs([[33.3, 7.3], [41.6, 7.3], [37.45, 14.5]], "warning triangle with an exclamation mark")
rp([[37.45, 12.6], [37.45, 9.6]], 0.8, color="#2c2c2e", icon="exclamation mark")
rs(ring(37.45, 8.5, 0.45, 0, 360), "exclamation mark, dot", color="#2c2c2e")
P.brand([260.4, 6.75, 297.4, 22.3], "REAR", "maker name and serial number", face="rear")

# ---- variants, gaps, brief -------------------------------------------------------------------------------------------------
# the rear printing and the label lie on the sunk rear panel, not on the plane of the rear edge
for f in P.prints["rear"]:
    f.setdefault("level", round(-float(PANEL_R), 2))

P.extra["variants"] = [
    dict(name="Spin", colours="silver sheets, white frame, white caps", measured=True),
    dict(
        name="maker's COLOR KNOB PACK",
        colours="all caps and knobs in another colour, sold separately; same shapes",
        measured=False,
        src="CAPSHOP",
    ),
    dict(
        name="Spin2 (2012)",
        measured=False,
        src="SPIN2 + SPIN2_T",
        colours="silver; a white and a red limited edition were sold",
        differs=[
            "Another panel: do not recolour this packet for it.",
            "Matt grey surface.",
            "Rotary knobs for the three bands and GAIN in place of the eight small faders, and FILTER knobs.",
            "Channel faders 45 mm long, not 60 mm.",
            "Level lamps moved in between the two channels.",
            "Keys for cue points and loops above each jog; four keys in the lower row, SYNC among them.",
            "One touch strip per deck at the rear edge of the panel.",
            "Jog plates with a print like the grooves of a record.",
            "No microphone socket, no MIC knobs.",
            "Rear: fixed 30-pin dock cable, mode switch for iOS, master level knob, two more cut-outs in the edge for the cable.",
            "Front: headphones socket with its knob only.",
        ],
        same="jog wheels 115 mm wide (bonedo; 115.4 mm here), touch trims, power switch, USB socket and security slot at the rear; the case looks alike in the used unit's pictures, but no size of the Spin2 case was found or measured",
    ),
]
P.extra["sister_unit"] = dict(
    id="vestax-typhoon",
    same_parts=[
        "bottom_case",
        "white_frame / red_frame",
        "knob",
        "front_knob",
        "eq_cap",
        "fader_cap",
        "speed_cap / tempo_cap",
        "jog_rim",
        "jog_plate",
        "jog_screw",
        "all rear sockets",
    ],
    other=[
        "one round key and one more knob: the Spin has MIC FX, MIC PITCH, MIC ON/OFF, REC where the Typhoon has FX 1, FX 2 with DRY / WET",
        "coloured lines on the small caps",
        "silver printed sheets, no mirror gloss, no chequered print",
        "all printing and most key names",
        "the four large key fields read 0.4 mm further in on the right side",
    ],
    proof="Read independently on each unit's own straight-on picture: frame 354.0 x 241.6 and 354.0 x 242.1 mm with corners of 15.4 mm; all slots, keys, lamps and knobs at the same x within 0.35 mm; keys 16 x 6, 8 x 6, 14 x 6, 20 x 10 and 24 x 14 mm; jog plates 102.5 and 102.4 mm with the same 60 dots and ring lines; rear sockets at the same x within 0.45 mm; the outline of the case of the one lies on the other.",
    note_for_typhoon=[
        "its underside, unknown there, is measured here: feet at x 41 / 313 and y 36.4 / 199.1, 13 sunk screws, four foot rings, no vents and no plate of its own",
        "the walls differ: the rear wall is nearly upright, the front leans in 5 mm, only the ends curve in as drawn there",
        "the pointer of the bullet knob is a raised fin, not a groove",
        "the two touch trims stand out by about 6 mm; the rear panel lies 6 mm inside the edge, not 9",
    ],
)
P.gaps = [
    "No picture of the inside was found: ribs, boards, bearings and shafts are not known.",
    "The maker's manual is on manualslib.com, which is closed from here; no drawing with sizes was seen.",
    "Straight pictures of the left and the right end do not exist among the sources: END_L and END_R show both ends at an angle; the end outline comes from the straight rear picture.",
    "Depth of the rear and front recess: +-1.2 mm. Places on the underside along the depth: +-1.5 mm, all together.",
    "The maker's first front picture (FRONT, November 2009) shows the front sockets and knobs 9 mm further in (x 47.5, 74.6, 279.0, 306.1) than all units that were sold (38.4, 66.2, 287.4, 314.3); the sold units are drawn. The same first pictures show DC 9V 500mA and DC5V-150mA in place of DC 7.5V 1A and DC5V-500mA.",
    "Printing on the rear lies on the rear panel, about 6 mm inside the rear edge (y 6.0), not on the plane of the edge: every rear print carries level -6.0.",
    "The large faint lettering across TOP is the watermark of the site, not a print of the unit.",
    "Corners of the silver sheets: 12.3 mm as listed, close to the frame. The kit's test build rounds them with the 15.4 mm of the frame, which leaves a dark gap in its pictures that the unit does not have.",
    "Lower front edge of the case: the test build stands about 1.4 mm lower there than the photo SAMY shows; the front wall near the foot is known to +-1.2 mm.",
    "Case screw: its width (5.0) and height (1.6) are estimates only. All 13 heads lie deep in the shade of their 6.3 mm holes, so no picture gives an edge to measure.",
    "Slots are dark inside; what lies under them is not visible.",
    "The status window between the headphones keys: no page names its use.",
    "The size 380 x 265 x 47 mm that circulates is wrong for this unit: it was published as 354 x 240 x 35 mm.",
]
P.brief = dict(
    summary="Small two-deck, two-channel controller: white plastic frame with a cross bar, two silver sheets with fine metal grain, dark grey printing, milky white keys, white bullet knobs and fader caps, spun metal jogs on clear blue-lit discs, black case.",
    start_from="Build the Typhoon (vestax-typhoon) and this unit from the same parts: case, frame, caps, knobs, jogs and sockets are the same. New here: colours, all printing, the coloured cap lines and the underside.",
    new_shapes=[
        "White frame with two windows, 0.3 mm proud of the sheets.",
        "Case that curves in all round to a small flat bottom with four raised foot rings and 13 deep screw holes.",
        "Flat milky keys 0.65 mm proud of the sheet, each in a bright-edged opening.",
        "Bullet knob with 17 flutes and a raised pointer fin that dips into a wide hole.",
        "Front knob with a flat end and a pointer rib.",
        "Three fader caps: small oval cone with two flats and a coloured line, long grooved bar, SPEED cap with hollow faces.",
        "Jog: clear disc with an upright glowing wall, low step, thin spun metal plate, print of 60 dots and ring lines.",
    ],
)
P.play = [
    "SPEED faders: speed of each deck. - and + beside SYNC: bend the pitch; SYNC: match the beats.",
    "AUTO: loop of a set length; IN/OUT: loop by hand; FX: effect on.",
    "LOW, MID, HIGH, GAIN: faders, not knobs, for each channel.",
    "MIC FX, MIC PITCH, MIC ON/OFF: the microphone; REC: record; AUTOMIX: mix by itself.",
    "Cross key: browse up and down, load left and right.",
    "Key with the needle: the jog scratches or bends. Key with the headphones: listen to that deck.",
    "Jog: scratch on the metal plate; the rim glows blue and turns red while it is touched.",
    "Play, Set and jump; with SHIFT back to the start, search back, search forward.",
    "Microphone and headphones level: white knobs at the front.",
]

# ---- cameras ---------------------------------------------------------------------------------------------------------------
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("TOP", "work/flat.json", note="")
for n in ("TOTAL", "B_REAR", "OWNER2", "SAMY", "LP9"):
    if os.path.exists(f"{P.raw}/work/cam-{n}.json"):
        P.camera_file(
            n,
            f"work/cam-{n}.json",
            note="matched against the maker's straight-on picture on printed marks, plus the dots of both jog plates found in the photo",
        )

if __name__ == "__main__":
    out = [a for a in sys.argv[1:] if not a.startswith("-")]
    sys.exit(0 if P.write(out[0] if out else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1)
