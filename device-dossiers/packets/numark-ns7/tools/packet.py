"""Numark NS7 packet (2009, two motorised 7 inch decks and a two channel mixer in one folded steel case).
Run from the packet folder:  MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python tools/packet.py
It needs the private raw folder /home/user/raw/numark-ns7/ (manual, quick start poster, pictures, converted drawings).

How the numbers were read
  TOP, FRONT, REAR, BIG   vector drawings of the reference manual, converted with vec.py, scaled to a width of 760.0 mm
  POSTER                  exact CAD line drawings on the quick start poster (angled views without perspective). Each view was solved from
                          33 to 41 known screw centres (largest error 0.12 mm), so x, y and z of every edge in them can be read: tolerance 0.15
  FLAT, FRONTP, REARP     straight pictures laid flat to the same size (rms 0.21, 0.44 and 0.34 mm)
  REALTOP, DX...          photographs of units that were sold. The maker's launch pictures (FLAT, FRONTP, REARP, HERO) show an early print and an early
                          rear panel; this packet describes the unit as it was sold, and says where the launch pictures differ
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "numark-ns7"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---------------------------------------------------------------------------------------------------------------- 1. sources
MAN = "manual/ns7_reference_manual___v1.1.pdf"
P.source("TOP", MAN, page=32, title="Reference manual v1.1, pdf page 32: top view drawing", tag="drw", tol=0.2)
P.source("FRONT", MAN, page=32, title="Reference manual v1.1, pdf page 32: front view drawing", tag="drw", tol=0.25)
P.source("BIG", MAN, page=30, title="Reference manual v1.1, pdf page 30: large top view drawing", tag="drw", tol=0.2)
P.source("REAR", MAN, page=8, title="Reference manual v1.1, pdf page 8: rear view drawing", tag="drw", tol=0.25)
P.source("SPECM", MAN, page=34, title="Reference manual v1.1, pdf page 34: specifications")
P.source("BOX", MAN, page=4, title="Reference manual v1.1, pdf page 4: box contents")
P.source("ASM", MAN, page=5, title="Reference manual v1.1, pdf page 5: platter assembly, step by step")
P.source("FUNC", MAN, page=10, title="Reference manual v1.1, pdf pages 9 to 11: names and functions of all controls")
P.source(
    "POSTER",
    "manual/ns7_quickstart_03.pdf",
    page=1,
    title="Quick start poster: exact line drawings of the unit, the bare unit, the platter assembly and the 45 adapter",
    tag="drw",
    tol=0.15,
)
P.source("SPEC", url="https://www.numark.com/product/ns7", title="Maker's product page: size, weight and features", kind="page")
P.source("FLAT", "photo/sera_numark-ns7-top-down-flat-xl.jpg", title="Straight-on top picture, 1800 px", tag="photo", tol=0.3)
P.source("FRONTP", "photo/sera_numark-ns7-front-xl.jpg", title="Straight front picture, 1800 px", tag="photo", tol=0.5)
P.source("REARP", "photo/sera_numark-ns7-reverse-xl.jpg", title="Straight rear picture, 1800 px", tag="photo", tol=0.4)
P.source(
    "HERO",
    "photo/numark_ns7_angle_lg_26.jpg",
    title="Maker picture, three-quarter view from the front left",
    tag="photo",
    tol=0.6,
)
P.source("HIGH", "photo/numark_ns7_top_angle_lg_26.jpg", title="Maker picture, high front view", tag="photo", tol=0.6)
P.source("TOPP", "photo/numark_ns7_top_lg_26.jpg", title="Maker picture, top view", tag="photo", tol=0.6)
P.source("BACKP", "photo/numark_ns7_back_large_26.jpg", title="Maker picture, rear view", tag="photo", tol=0.8)
P.source(
    "CASEP", "photo/numark_ns7_case_open_large.jpg", title="Maker picture, the unit in its transport case", tag="photo", tol=2.0
)
P.source("FXP", "photo/numark_ns7fx_lg.jpg", title="Maker picture, NS7 with the add-on effects bar", tag="photo", tol=1.0)
P.source(
    "V7REAR",
    "photo/sera_numark-v7-reverse-xl.jpg",
    title="Numark V7 (single deck, same platter parts), straight rear picture",
    tag="photo",
    tol=0.4,
)
P.source(
    "V7ANGLE",
    "photo/numark_v7_angle_lg_00.jpg",
    title="Numark V7 (single deck, same platter parts), angled picture",
    tag="photo",
    tol=1.0,
)
P.source(
    "KIT45",
    "photo/bigcommerce_ns7-v7-vinyl-adapter-kit-rpm-adapter-plate-screws-used-10__47097.1544686579.jpg",
    title="Spare part NS7-VAK: 45 adapter with its collar and set screw",
    tag="photo",
    tol=0.6,
)
P.source(
    "KITDISC",
    "photo/bigcommerce_ns7-v7-vinyl-adapter-kit-rpm-adapter-plate-screws-used-11__15683.1544686579.jpg",
    title="Spare part NS7-VAK: clamp disc and its flat screws",
    tag="photo",
    tol=0.8,
)
P.source(
    "COVERP",
    "photo/bigcommerce_yhst-15436568105612_2269_9223361__46013.1544683800.jpg",
    title="Spare part MT113005102: the mixer cover on its own",
    tag="photo",
    tol=0.6,
)
DJW = "photo/djworx_numark-ns7_%s"
P.source(
    "REALTOP",
    "photo/audiofanzine_numark-ns7-6090499.jpg",
    title="Real unit from straight above, 3,791 px, laid flat for this packet (rest error 0.4 mm in the middle, up to 1.5 mm at the left edge)",
    tag="photo",
    tol=0.4,
)
P.source(
    "RFRONTL", "photo/audiofanzine_numark-ns7fx-6147227.jpg", title="Real unit, left part of the front", tag="photo", tol=0.6
)
P.source("RFRONTM", "photo/audiofanzine_numark-ns7fx-6147228.jpg", title="Real unit, middle of the front", tag="photo", tol=0.6)
P.source(
    "RFRONTR", "photo/audiofanzine_numark-ns7fx-6147226.jpg", title="Real unit, right part of the front", tag="photo", tol=0.6
)
for _k, _f, _t, _tol in (
    ("DXFS", "3487022044_o-scaled.jpg", "Real unit, FADER START A switch straight on", 0.15),
    ("DXMT", "3486208313_o-scaled.jpg", "Real unit, MOTOR TORQUE switch straight on", 0.15),
    ("DXXR", "3487022640_o.jpg", "Real unit, XFADER REVERSE switch and the black screw beside it, straight on", 0.15),
    ("DXXLR", "3486215275_o-scaled.jpg", "Real unit, both XLR sockets straight on", 0.3),
    ("DXREAR", "3486215927_o-scaled.jpg", "Real unit, sockets of the rear at an angle", 0.6),
    ("DXUSB", "3487030476_o-scaled.jpg", "Real unit, USB socket straight on", 0.15),
    ("DXPOW", "3487019990_o-scaled.jpg", "Real unit, power key, fan vent and screws straight on", 0.2),
    ("DXBACK", "3487033098_o-scaled.jpg", "Real unit from behind with the laptop stand", 2.0),
    ("DXCORNER", "3486196221_o-scaled.jpg", "Real unit, right front corner: end wall, tray edge and screws", 0.5),
    ("DXFRONT", "3487033440_o-scaled.jpg", "Real unit, mixer and the middle of the front at an angle", 0.6),
    ("DXCUE", "3486199643_o-scaled.jpg", "Real unit, CUE key close", 0.2),
    ("DXSYNC", "3487026568_o-scaled.jpg", "Real unit, SYNC key close", 0.3),
    ("DXONE", "3487014900_o-scaled.jpg", "Real unit, cue key 1, macro", 0.1),
    ("DXCUES", "3486211877_o-scaled.jpg", "Real unit, cue keys lit", 0.6),
    ("DXLOOP", "3487027770_o-scaled.jpg", "Real unit, loop keys and their printing", 0.4),
    ("DXONOFF", "3487015584_o-scaled.jpg", "Real unit, LOOP CONTROL key close", 0.3),
    ("DXBROWSE", "3487028334_o-scaled.jpg", "Real unit, browse keys, scroll knob and BPM meter", 0.4),
    ("DXBPM", "3487028896_o-scaled.jpg", "Real unit, BPM meter close", 0.3),
    ("DXTAP", "3486204615_o-scaled.jpg", "Real unit, TAP, MOTOR OFF, start and stop time, BLEEP lever", 0.3),
    ("DXBEND", "3486203629_o-scaled.jpg", "Real unit, PITCH BEND keys straight on", 0.1),
    ("DXPITCH", "3486202441_o-scaled.jpg", "Real unit, pitch slider cap and 0 % lamp", 0.3),
    ("DXPITCH2", "3486203193_o-scaled.jpg", "Real unit, pitch slider cap from the side", 0.3),
    ("DXSTRIP", "3486201635_o-scaled.jpg", "Real unit, touch strip close", 0.3),
    ("DXKNOBS", "3486209425_o-scaled.jpg", "Real unit, mixer knobs close", 0.3),
    ("DXMIX", "3486210181_o-scaled.jpg", "Real unit, headphone slider, mode switches and lamps", 0.3),
    ("DXMETER", "3486210689_o-scaled.jpg", "Real unit, level meters lit", 0.4),
    ("DXMETER2", "3486211019_o-scaled.jpg", "Real unit, level meters lit, second picture", 0.4),
    ("DXXF", "3487010240_o-scaled.jpg", "Real unit, crossfader cap and slot", 0.3),
    ("DXOPEN", "3486206665_o-scaled.jpg", "Real unit with the mixer cover taken off: frame, boards, slider modules", 1.0),
    ("DXMOD", "3486207573_o-scaled.jpg", "Real unit, slider modules taken out", 1.0),
    ("DXPLAT", "3486197363_o-scaled.jpg", "Real unit, bare platter from above", 0.8),
    ("DXUNDER", "3486196719_o-scaled.jpg", "Real unit, platter from below with its drive pins", 0.8),
    ("DXSKIRT", "3486198655_o-scaled.jpg", "Real unit, skirt of the platter with its slots", 0.5),
    ("DXTIP", "3486217491_o-scaled.jpg", "Real unit, spindle tip and slipmat", 0.4),
    ("DXRIM", "3486217869_o-scaled.jpg", "Real unit, rim of the platter and edge of the vinyl", 0.4),
    ("DXDISC", "3487031002_o-scaled.jpg", "Real unit, 45 adapter from below with its clamp disc, and the label", 0.6),
):
    P.source(_k, DJW % _f, title=_t, tag="photo", tol=_tol)
P.source("RENDL", "photo/audiofanzine_1037208.jpg", title="Real unit, left end wall straight on", tag="photo", tol=1.5)
P.source("RENDR", "photo/audiofanzine_344379.jpg", title="Real unit, right end wall close", tag="photo", tol=1.5)
P.source(
    "STANDP",
    "photo/numark_laptopstand_pro_lg_00.jpg",
    title="Maker picture of a laptop stand of the same maker",
    tag="photo",
    tol=2.0,
)

P.source(
    "FAN",
    "photo/bigcommerce_dc-fan-40x40x20mm-12v-400mm-2__72077.1544683812.jpg",
    title="Spare part OTD04063930G-00: fan 40 x 40 x 20 mm",
    tag="photo",
    tol=1.0,
)
P.source(
    "HOLDERP",
    "photo/bigcommerce_yhst-15436568105612_2268_9173817__76218.1544686158.jpg",
    title="Spare part TWMT1104410502: holder of the laptop stand",
    tag="photo",
    tol=10,
)
P.source(
    "BLADEP",
    "photo/bigcommerce_yhst-15436568105612_2268_9267031__13085.1544686159.jpg",
    title="Spare part TWMT112023302: blade of the laptop stand",
    tag="photo",
    tol=20,
)
P.source(
    "SCREWP",
    "photo/bigcommerce_yhst-15436568105612_2269_179631275__59835.1544686109.jpg",
    title="Spare part MT1104498: thumb screw of the laptop stand",
    tag="photo",
    tol=2,
)
P.source(
    "BRACKETP",
    "photo/bigcommerce_yhst-15436568105612_2270_14034846__53634.1544683798.jpg",
    title="Spare part MT112022601: bracket of the laptop stand",
    tag="photo",
    tol=20,
)
W, D, H, FOOT = (
    drw(760.0, "TOP", "width of the drawing's outline, end wall to end wall", 0.3),
    drw(378.4, "TOP", "front face to rear face", 0.2),
    drw(72.45, "FRONT", "desk to the top face of the covers", 0.25),
    drw(4.0, "REAR", "foot height in the front and rear drawings", 0.3),
)
HZ = float(H)
g = lambda v, how=None, tol=0.2: drw(v, "TOP", how, tol)
q = lambda v, how=None, tol=0.15: drw(v, "POSTER", how, tol)
rt = lambda v, how=None, tol=0.4: photo(v, "REALTOP", how, tol)
f = lambda v, how=None, tol=0.25: drw(v, "FRONT", how, tol)
r_ = lambda v, how=None, tol=0.25: drw(v, "REAR", how, tol)
ph = lambda v, how=None, tol=0.3: photo(v, "FLAT", how, tol)
WHITE, RED, GREY = "#e6e8ea", "#ef2a30", "#8b8d92"
BLUE = "#dbe9ff"  # the "white" lamps of the keys are cool, bluish white
DECK, MIX, SILVER = "#3d3f45", "#0b0d0f", "#c9cbca"
FRAME = "#17181a"


def box(x0, y0, x1, y1, src="FLAT", tol=0.25, tag="photo"):
    """a printed word: the box round its letters, read on the flat picture (y = z above the desk on the front and rear)"""
    return Shape(dict(x0=x0, y0=y0, x1=x1, y1=y1, x=(x0 + x1) / 2, y=(y0 + y1) / 2, w=x1 - x0, h=y1 - y0), src, tag, tol, "print")


def circle(cx, cy, dia, n=48):
    return [[cx + dia / 2 * math.cos(2 * math.pi * i / n), cy + dia / 2 * math.sin(2 * math.pi * i / n)] for i in range(n)]


def rrect(cx, cy, w, d, r, n=6):
    """rounded rectangle as points"""
    r = max(0.01, min(r, w / 2 - 0.005, d / 2 - 0.005))
    out = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            t = math.radians(a + 90 * i / n)
            out.append([cx + sx * (w / 2 - r) + r * math.cos(t), cy + sy * (d / 2 - r) + r * math.sin(t)])
    return out


def fillet(points, radii, n=5):
    """a polygon with rounded corners (the bends of folded sheet)"""
    out, m = [], len(points)
    for i, (p, rad) in enumerate(zip(points, radii)):
        a, b = points[i - 1], points[(i + 1) % m]
        if not rad:
            out.append(list(p))
            continue
        ua, ub = [(a[k] - p[k]) / math.dist(a, p) for k in (0, 1)], [(b[k] - p[k]) / math.dist(b, p) for k in (0, 1)]
        cosang = ua[0] * ub[0] + ua[1] * ub[1]
        half = math.acos(max(-1, min(1, cosang))) / 2
        t = rad / math.tan(half)
        mid = [(ua[k] + ub[k]) for k in (0, 1)]
        L = math.hypot(*mid)
        c = [p[k] + mid[k] / L * rad / math.sin(half) for k in (0, 1)]
        s, e = [p[k] + ua[k] * t for k in (0, 1)], [p[k] + ub[k] * t for k in (0, 1)]
        a0, a1 = math.atan2(s[1] - c[1], s[0] - c[0]), math.atan2(e[1] - c[1], e[0] - c[0])
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [[c[0] + rad * math.cos(a0 + d * j / n), c[1] + rad * math.sin(a0 + d * j / n)] for j in range(n + 1)]
    return [[round(x, 3), round(y, 3)] for x, y in out]


# ------------------------------------------------------------------------------------------------------------------- 2. body
P.identity = dict(
    brand="Numark",
    model="NS7",
    maker="Numark Industries (inMusic)",
    category="controller",
    decks=2,
    mixer_channels=2,
    year_released=tp(2009, "SPEC", "given with the task; the maker's pages carry no launch date"),
    status="discontinued",
    colours=["dark grey-blue brushed decks, gloss black mixer, silver case edge"],
    note="First motorised two-deck controller of the NS7 family. Made for Serato ITCH.",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(0.3, "TOP", "square corners of folded sheet", 0.3),
    published=dict(
        width_mm=pub(758.8, "SPEC", "29.875 in"),
        depth_mm=pub(377.8, "SPEC", "14.875 in"),
        height_mm=pub(95.25, "SPEC", "3.75 in"),
        weight_kg=pub(15.7, "SPEC", "34.6 lb; 17.4 kg (38.3 lb) with the laptop stand"),
        manual_width_mm=pub(762.0, "SPECM", "30 in"),
        manual_depth_mm=pub(403.2, "SPECM", "15 7/8 in, over the knobs and sockets"),
        manual_height_mm=pub(98.4, "SPECM", "3 7/8 in, with the platters on"),
        manual_weight_kg=pub(16.1, "SPECM", "35.5 lb"),
    ),
    measured=dict(
        spindle_top_above_desk_mm=q(103.1, "top of the spindle", 0.3),
        case_wall_top_above_desk_mm=f(73.9, "silver end walls stand 1.45 above the covers", 0.25),
        depth_over_knobs_and_sockets_mm=q(401.1, "front knobs 14.7 out of the wall, rear RCA barrels 8 out", 0.6),
    ),
    feet=dict(count=8, dia_mm=40.0, centres_mm=None),
    modules=[
        dict(x=[0, 299.1], color=DECK, name="left deck cover"),
        dict(x=[299.1, 460.9], color=MIX, name="mixer cover"),
        dict(x=[460.9, 760], color=DECK, name="right deck cover"),
    ],
    engine=dict(
        body_color="#0d0e10",
        face_color="#0d0e10",
        top_color=DECK,
        legend_color=WHITE,
        legend_dim_color="#c9cbce",
        top_roughness=0.38,
        top_metalness=0.55,
        modules=[
            dict(x=[0, 299.1], color=DECK),
            dict(x=[299.1, 460.9], color=MIX),
            dict(x=[460.9, 760], color=DECK),
        ],
    ),
)
P.materials = [
    dict(
        part="case tray",
        material="folded sheet metal, 2 mm (maker: solid, all-metal construction)",
        finish="satin silver",
        color=SILVER,
        src="FRONTP",
    ),
    dict(
        part="deck covers",
        material="folded sheet metal",
        finish="fine brushed lines along x, dark grey-blue, satin",
        color=DECK,
        src="FLAT",
    ),
    dict(part="mixer cover and wall panels", material="folded sheet metal", finish="smooth gloss black", color=MIX, src="FLAT"),
    dict(part="platters", material="aluminium", finish="spun, bare", color="#b9bcbe", src="FLAT"),
    dict(
        part="keys",
        material="silicone rubber, laser-etched legends lit from below",
        finish="matt black",
        color="#111214",
        src="FLAT",
    ),
    dict(part="knobs and slider caps", material="ABS plastic", finish="satin black, white pointer", color="#141516", src="FLAT"),
]
P.specs = dict(
    power="mains inlet 100 to 240 V, 60/50 Hz, 125 W (rear print)",
    platter="two 7 inch motorised direct-drive aluminium platters with adjustable torque",
    crossfader="replaceable CP-PRO",
    line_faders="D-type digital VCA line faders",
    pitch_fader_travel_mm=pub(100, "SPEC", "100 mm pitch sliders"),
    audio="24 bit, 44.1 kHz analogue outputs, USB",
    weight_kg=pub(15.7, "SPEC"),
)
P.io = [
    dict(panel="front", what="MIC input 6.35 mm", count=1),
    dict(panel="front", what="AUX input RCA", count=2),
    dict(panel="front", what="headphones 3.5 mm", count=1),
    dict(panel="front", what="headphones 6.35 mm", count=1),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="MASTER balanced XLR male", count=2),
    dict(panel="rear", what="MASTER RCA", count=2),
    dict(panel="rear", what="BOOTH RCA", count=2),
    dict(panel="rear", what="IEC mains inlet", count=1),
    dict(panel="rear", what="power key", count=1),
]
P.check("overall width, against the maker's page", 760.0, 758.8, "SPEC", 0.5)
P.check("overall width, against the manual", 760.0, 762.0, "SPECM", 0.5)
P.check("depth of the case", 378.4, 377.8, "SPEC", 0.5)
P.check("height from the case bottom to the spindle top, platter assembly on", 103.1 - 4.0, 98.4, "SPECM", 1.0)
P.check("travel of the pitch slider (scale end to end)", 99.9, 100.0, "SPEC", 0.5)
P.check("depth over front knobs and rear sockets", 401.1, 403.2, "SPECM", 1.0)
P.check("platter vinyl, 7 inch record", 174.9, 177.8, "SPEC", 2.0)

# --------------------------------------------------------------------------------------------------------------- 3a. the case
# The tray: one long folded sheet, seen from the front. x from the left edge, z above the desk (all bends and faces read on FRONT and POSTER)
SHEET = 2.0
outer = [(0, 73.9), (0, 29.02), (49.43, 29.02), (74.40, 4.01), (287.09, 4.01), (299.59, 16.51)]
inner = [(2.0, 73.9), (2.0, 31.02), (50.25, 31.02), (75.22, 6.01), (286.27, 6.01), (298.77, 18.51)]
Ro, Ri = [0, 3.0, 4.03, 4.56, 4.49, 4.0], [0, 1.0, 6.03, 2.56, 2.49, 6.0]
mir = lambda L: [(760.0 - x, z) for x, z in reversed(L)]
whole_o, whole_i = outer + mir(outer), inner + mir(inner)
TRAY = fillet(whole_o + whole_i[::-1], Ro + Ro[::-1] + (Ri + Ri[::-1])[::-1])
low_edge = fillet([(2.03, 52.43)] + inner[1:] + mir(inner[1:]) + [(757.97, 52.43)], [0] + Ri[1:] + Ri[1:][::-1] + [0])
away = lambda L, x0: [[round(x - x0, 3), z] for x, z in L]

P.part(
    "tray",
    "Case tray: end walls, wings, slopes, bottom and raised middle",
    "chassis",
    dict(
        w=W,
        d=q(373.0, "front and rear edge of the sheet lie 2.7 behind the covers' faces"),
        h=f(69.89, "lowest face 4.01, top of the end walls 73.9"),
    ),
    look=dict(type="chassis"),
    dims=dict(
        sheet_thickness=f(SHEET, "outer line to inner line"),
        end_wall_top_z=f(73.9),
        wing_underside_z=f(29.02),
        bottom_z=f(4.01),
        raised_middle_underside_z=f(16.51, "x 301.25 to 458.75"),
        slope_deg=f(45.0, tol=0.5),
        bend_radius_inside=f(1.0, tol=0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(pts=away(TRAY, 380.0), d=373.0)],
        c="drw",
        src="FRONT",
        tol=0.25,
        base="the desk; x from the middle of the unit",
    ),
    material="folded sheet metal, 2 mm",
    colour=SILVER,
    finish="satin silver, metal; seen as a bright 2 mm edge round both ends and below the black panels",
    detail=[
        "One sheet: up at both ends, out over a 48 mm wide wing, down a 45 degree slope, flat bottom under each deck, up again to a raised middle.",
        "The end walls stand 1.45 above the covers and form the bright line along both ends.",
        "The paint is a fine-grained silver; at the front corners the cut edge of the sheet is fully visible.",
        "The end walls carry the maker's name in black near the middle (blank zone).",
        "The bottom, its vents, labels and screws were not seen on any picture.",
    ],
    mount="the covers and panels are screwed on; five screws in each end wall",
    refs=[
        ("FRONT", "outline of both sheet faces"),
        ("POSTER", "bends, end walls and screws in three views"),
        ("FRONTP", "bright edge"),
        ("HERO", "bright edge at the left end"),
        ("DXCORNER", "thickness, bends and paint of a real unit"),
        ("RENDL", "left end wall straight on"),
    ],
    build=[
        "Draw the section as one closed outline (outer and inner face).",
        "Pull it 373 mm along the depth.",
        "Round the cut edges 0.2.",
        "Leave the end walls plain, add their five screws.",
    ],
    unknown=["pressed vents, label and screws of the underside", "flanges inside"],
)
P.place("tray", "tray", 380.0, q(189.18), 0.0, note="outline is counted from the desk")


def wall_panel(id, name, src, cuts, detail, refs, unknown=()):
    """the black lower panel of the front or the rear; cuts: solids taken away, x from the left edge as seen from above, z above the desk"""
    s = 1 if id == "front_panel" else -1  # the shown face points to y+ (front) or y- (rear)
    body = [
        dict(pts=away(low_edge[1:-1] + [[757.97, 51.0], [2.03, 51.0]], 380.0), d=1.5),
        dict(
            pts=[
                [s * v[0], v[1]]
                for v in (
                    [0.75, 51.0],
                    [0.75, 51.06],
                    [0.35, 52.03],
                    [-0.62, 52.43],
                    [-9.0, 52.43],
                    [-9.0, 50.93],
                    [-0.75, 50.93],
                    [-0.75, 51.0],
                )
            ],
            d=755.94,
            turn=90,
        ),
    ]
    P.part(
        id,
        name,
        "panel",
        dict(
            w=f(755.94, "x 2.03 to 757.97"),
            d=est(1.5, "same sheet as the covers", 0.4),
            h=f(46.42, "lower edge z 6.01, upper bend z 52.43"),
        ),
        look=dict(type="panel"),
        dims=dict(
            top_bend_radius=q(1.4),
            top_bend_start_z=q(51.06),
            fold_depth=est(9.0, "the sheet turns inward at its upper edge; how far is hidden", 4),
        ),
        profile=dict(
            kind="solids",
            solids=body + cuts,
            c="drw",
            src=src,
            tol=0.25,
            base="the desk; x from the middle of the unit, y from the middle of the sheet",
        ),
        material="folded sheet metal",
        colour="#0c0d0f",
        finish="smooth gloss black, painted or printed white",
        detail=[
            "Its lower edge follows the inside of the silver tray, so that a 2 mm bright line shows all along it.",
            "The upper edge is bent inward: under the grey covers it catches the light as a thin bright line.",
        ]
        + detail,
        mount="four countersunk screws in each half",
        refs=refs,
        build=["Pull the outline 1.5 mm.", "Round the upper edge 1.4.", "Cut the openings.", "Print the lettering last."],
        unknown=list(unknown),
    )


def slot(x, z, w, h, r=None, deep=6):
    """a rounded opening in a wall: a stretched box cut along the depth"""
    r = min(w, h) / 2 - 0.01 if r is None else r
    return dict(pts=[[a, b] for a, b in rrect(x - 380.0, z, w, h, r, 5)], d=deep, cut=True)


wall_panel(
    "front_panel",
    "Front panel (black, lower half of the front)",
    "FRONT",
    [slot(x, z, 11.49, 7.5) for x, z in ((171.04, 20.93), (329.93, 29.0), (357.50, 29.0), (402.50, 29.0), (430.0, 29.0))]
    + [slot(x, z, 16.0, 16.0) for x, z in ((193.06, 22.45), (218.02, 22.45), (243.16, 22.45), (379.93, 30.5), (609.24, 22.38))]
    + [
        slot(120.0, 25.95, 12.0, 12.0),
        slot(579.3, 25.9, 12.0, 12.0),
        slot(554.24, 22.46, 7.97, 7.97),
        slot(148.56, 36.48, 10.5, 10.5),
        slot(148.56, 22.46, 10.5, 10.5),
    ]
    + [
        slot(x, z, 6.47, 6.47)
        for x, z in (
            (10.05, 44.03),
            (290.26, 44.03),
            (469.75, 44.03),
            (749.96, 44.03),
            (78.55, 13.51),
            (283.0, 13.51),
            (476.95, 13.51),
            (681.46, 13.51),
        )
    ],
    [
        "Five round-ended slots for the slide switches (11.49 x 7.5), five 16 mm holes for the knobs, holes for three jacks and two RCA sockets."
    ],
    [
        ("FRONT", "outline and openings"),
        ("FRONTP", "gloss, printing, bright edge"),
        ("HIGH", "angled look"),
        ("POSTER", "upper bend and openings in three views"),
        ("DXFRONT", "gloss of a real unit"),
        ("RFRONTL", "left part of a real unit"),
    ],
)
VENTS = (100.2, 104.7, 109.1, 113.6, 118.1, 122.5, 637.2, 641.8, 646.4, 651.0, 655.5, 660.0)
wall_panel(
    "rear_panel",
    "Rear panel (black, lower half of the rear)",
    "REAR",
    [slot(x, 31.05, 1.8, 24.2) for x in VENTS]
    + [slot(x, z, 7.0, 7.0) for x in (95.3, 127.4, 632.6, 664.6) for z in (47.0, 15.0)]
    + [
        slot(x, z, 6.47, 6.47)
        for x, z in (
            (10.05, 44.03),
            (290.26, 44.03),
            (469.75, 44.03),
            (749.96, 44.03),
            (78.55, 13.51),
            (283.0, 13.51),
            (476.95, 13.51),
            (681.46, 13.51),
            (154.0, 44.2),
            (154.0, 10.4),
        )
    ]
    + [
        slot(608.87, 22.08, 13.55, 12.3, 0.9),
        slot(576.86, 28.97, 24.0, 24.0),
        slot(549.88, 28.97, 24.0, 24.0),
        slot(153.98, 27.07, 17.87, 17.87),
        slot(202.77, 27.25, 27.0, 19.6, 1.5),
    ]
    + [slot(x, z, 10.6, 10.6) for x in (524.37, 509.38) for z in (37.12, 23.12)],
    [
        "Two groups of six upright vent slots, 1.8 x 24.2 with round ends, pitch 4.45; a 40 mm fan sits behind each group and its white and green label shows through. (The maker's launch picture has eight slots, 1.9 x 25.1.)",
        "Openings for USB, two XLR, four RCA, the mains inlet and the round power key.",
    ],
    [
        ("REAR", "outline, vents and openings"),
        ("REARP", "gloss, printing"),
        ("DXPOW", "vents, power key and screws of a real unit"),
        ("DXXLR", "sockets of a real unit"),
        ("BACKP", "second picture of the rear"),
    ],
)
P.place("front_panel", "front_panel", 380.0, 377.64, 0.0, parent="tray", note="shown face at y 378.39")
P.place("rear_panel", "rear_panel", 380.0, 0.74, 0.0, parent="tray", note="shown face at y -0.01")

# The three covers: folded sheets, flat top with a bent-down flange at the front and the rear. Their openings are added at the end from
# the places of the pieces (see "openings").
COVERS = dict(
    deck_cover_left=(2.29, 297.77, "Left deck cover", DECK, 9),
    mixer_cover=(300.52, 459.50, "Mixer cover", MIX, 4),
    deck_cover_right=(462.24, 757.71, "Right deck cover", DECK, 9),
)
COVER = {k: [] for k in COVERS}  # filled at the end of this file
for id, (x0, x1, name, colour, n) in COVERS.items():
    mixer = id == "mixer_cover"
    P.part(
        id,
        name + " (top sheet with front and rear flange)",
        "panel",
        dict(w=q(x1 - x0), d=q(378.4, "y -0.01 to 378.39"), h=q(19.48, "flange edge z 52.97, top face z 72.45", 0.25)),
        look=dict(type="panel"),
        dims=dict(
            sheet_thickness=photo(1.5, "COVERP", "cut edge of the spare cover; the drawn countersink is 1.2 deep", 0.4),
            bend_radius_outside=q(2.7),
            flange_edge_z=q(52.97, tol=0.2),
        ),
        profile=dict(
            kind="solids",
            solids=COVER[id],
            c="drw",
            src="POSTER",
            tol=0.2,
            base="lower edge of the flanges, z 52.97 above the desk",
        ),
        material="folded sheet metal",
        colour=colour,
        finish="smooth gloss black" if mixer else "fine brushed lines along x, dark grey-blue, metal, satin",
        detail=[
            "One folded sheet: flat top, bent down at the front and the rear with a 2.7 mm outside radius.",
            f"{n} countersunk hex-socket screws on the top" + (", two in each flange." if mixer else ", three in each flange."),
            "Every opening of the top is listed with the piece that sits in it (dims.opening_* and slot).",
        ]
        + (
            [
                "Units that were sold and the spare MT113005102 carry a line with the word VIEW between the first two rows of keys; the manual drawing and the launch pictures do not have it yet.",
                "Below it lies a grained black steel frame that holds the slider modules and boards.",
            ]
            if mixer
            else ["The colour changes with the light: nearly black from the front, dark blue-grey in a raking light."]
        ),
        mount="screwed to the tray",
        refs=[
            ("POSTER", "bends, edges and screws in three views"),
            ("TOP", "outline and all openings"),
            ("FLAT", "finish and printing"),
            ("HERO", "flange and bend"),
        ]
        + (
            [("COVERP", "the cover on its own"), ("DXBROWSE", "gloss and printing of a real unit")]
            if mixer
            else [
                ("REALTOP", "a real unit from above"),
                ("DXBEND", "brushed lines, close"),
                ("DXCORNER", "front flange and its bend, close"),
            ]
        ),
        build=["Cut the flat top with all openings.", "Bend both flanges.", "Print the lettering on the finished sheet."]
        + ([] if mixer else ["Brushed lines run along x, also on the flanges."]),
        unknown=["sheet thickness (read on a spare part picture only)", "end flanges toward the tray walls, if any"],
    )
    P.place(id, id, drw((x0 + x1) / 2, "POSTER", tol=0.15), q(189.19), q(52.97, tol=0.2), parent="tray")

P.part(
    "divider",
    "Dividing strip between deck and mixer cover",
    "strip",
    dict(w=q(1.76), d=q(378.4), h=q(20.4, "top face down to z 52.05", 0.3)),
    look=dict(type="strip"),
    material="folded sheet metal",
    colour="#33373b",
    finish="satin dark grey, bright cut edge at the front and rear ends",
    detail=["Fills the joint between a deck cover and the mixer cover; a dark gap of about 0.5 mm stays on each side."],
    mount="part of the frame under the covers (est)",
    refs=[("POSTER", "both edges in three views"), ("FLAT", "dark line with gaps"), ("FRONTP", "bright end on the front")],
    build=["A plain strip with 0.2 mm edges.", "Keep the gaps on both sides open."],
    unknown=["what it is fixed to"],
)
P.place("divider", "divider_left", q(299.12), q(189.19), q(52.05, tol=0.3), parent="tray")
P.place("divider", "divider_right", q(460.88), q(189.19), q(52.05, tol=0.3), parent="tray")

P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=r_(40.0, "width in the front and rear drawings", 0.5), h=FOOT),
    look=dict(type="foot"),
    dims=dict(v7_photo_dia=photo(40.6, "V7REAR", "same foot under the V7", 1.0), v7_photo_h=photo(3.7, "V7REAR", None, 0.4)),
    profile=dict(
        kind="revolve", rz=[[18.6, 0], [19.6, 0.5], [20.0, 1.2], [20.0, 4.0]], base="the desk", c="photo", src="V7REAR", tol=0.5
    ),
    material="rubber",
    colour="#101012",
    finish="matt",
    detail=["Flat round disc. The spare part RU1330701 is round and stands on the same list."],
    mount="glued or screwed under the tray (not seen)",
    refs=[
        ("FRONT", "width, height and place along x"),
        ("REAR", "the same from behind"),
        ("V7REAR", "the same foot on the sister unit"),
    ],
    build=["Revolve the outline.", "Round the lower edge 1 mm."],
    unknown=[
        "screw in the middle",
        "places along the depth",
        "whether there are eight or fewer: the two views show four places along x",
    ],
)
for i, x in enumerate((111.28, 250.22, 509.8, 648.7)):
    for j, y in enumerate((45, 333)):
        P.place(
            "foot",
            f"foot_{i + 1}{'ab'[j]}",
            f(x, "front view", 0.4),
            est(y, "no picture from below; one row near the rear and one near the front edge of the bottom", 25),
            0.0,
            parent="tray",
        )

# ------------------------------------------------------------------------------------------------------------------- 3b. screws
SOCKET = [[1.155 * math.cos(math.radians(60 * i)), 1.155 * math.sin(math.radians(60 * i))] for i in range(6)]
P.part(
    "screw_cover",
    "Countersunk hex-socket screw of the covers and panels",
    "screw",
    dict(dia=q(6.47, "outer circle of the countersink"), h=est(1.7, "ISO 10642 M3 head", 0.3)),
    look=dict(type="screw"),
    dims=dict(
        opening_dia=q(6.47),
        head_face_dia=ph(5.4, "dark face of the head", 0.4),
        socket_across_flats=ph(2.0, "hexagon in the head", 0.3),
        hole_dia=q(4.10, "bottom of the drawn countersink"),
        countersink_depth=q(1.2),
        thread=est(3.0, "M3, from the head size", 0.5),
    ),
    profile=dict(
        kind="solids",
        rz=[[1.5, 0], [2.7, 1.2], [3.23, 1.7]],
        solids=[
            dict(rz=[[2.05, 0.35], [3.23, 1.7], [2.72, 1.62], [1.7, 0.35], [2.05, 0.35]], colour="#8a8d8f", metal=True),
            dict(rz=[[1.5, 0], [1.5, 0.4], [2.7, 1.62]]),
            dict(cyl=[2.31, 1.4], at=[0, 0, 0.62], cut=True),
        ],
        c="drw",
        src="POSTER",
        tol=0.2,
        base="under the head",
    ),
    material="steel",
    colour="#6b5d46",
    finish="dark bronze-grey plating, metal, satin; the rim of the countersink shows as a thin bright ring on the black panels",
    detail=[
        "Flat head flush with the sheet, hexagon socket 2 mm. From above the head looks nearly black, in a side light it is a warm brown-grey metal.",
        "The two screws over and under the power key are the same.",
    ],
    mount="into the tray's frame",
    refs=[
        ("POSTER", "33 of them in one view, used to solve the views"),
        ("TOP", "places on the covers"),
        ("FLAT", "look on the decks and the mixer"),
        ("FRONTP", "look on the front"),
        ("DXCORNER", "colour and shape, close"),
        ("DXPOW", "straight on"),
    ],
    build=["Revolve head and countersink.", "Cut the hexagon.", "Set the head flush."],
    unknown=["length"],
)
top_screws = [
    (154.0, 84.47), (10.03, 98.79), (290.19, 109.69), (43.39, 164.72), (264.61, 164.76), (290.19, 273.69), (85.64, 294.79), (222.36, 294.79), (10.03, 279.5),
    (606.0, 84.39), (749.93, 98.82), (469.79, 109.68), (716.59, 164.78), (495.38, 164.78), (469.79, 273.68), (674.35, 294.80), (537.63, 294.80), (750.0, 279.5),
    (308.05, 109.69), (451.95, 109.69), (308.05, 273.69), (451.94, 273.69),
]  # fmt: skip
for i, (x, y) in enumerate(top_screws):
    own = "deck_cover_left" if x < 299 else "mixer_cover" if x < 460 else "deck_cover_right"
    P.place("screw_cover", f"screw_top_{i + 1}", q(x), q(y), HZ - 1.72, parent=own, face="top")
wall_screws = [(x, 61.34) for x in (10.05, 154.0, 290.2, 308.05, 451.96, 469.8, 606.0, 749.97)]
wall_screws += [(x, 44.03) for x in (10.05, 290.26, 469.75, 749.96)] + [(x, 13.51) for x in (78.55, 283.0, 476.95, 681.46)]
for face, y in (("front", 378.39 - 1.68), ("rear", -0.01 + 1.68)):
    for i, (x, z) in enumerate(wall_screws):
        own = f"{face}_panel" if z < 50 else "deck_cover_left" if x < 299 else "mixer_cover" if x < 460 else "deck_cover_right"
        P.place("screw_cover", f"screw_{face}_{i + 1}", q(x), y, q(z), parent=own, face=face)
P.part(
    "screw_end",
    "Screw of the end walls",
    "screw",
    dict(dia=q(5.5, "circle on the end wall", 0.3), h=est(1.6, "flat head M3", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        rz=[[1.5, 0], [1.5, 0.3], [2.75, 1.55], [2.75, 1.6]],
        solids=[dict(rz=[[1.5, 0], [1.5, 0.3], [2.75, 1.55], [2.75, 1.6]]), dict(cyl=[2.31, 1.4], at=[0, 0, 0.75], cut=True)],
        c="drw",
        src="POSTER",
        tol=0.3,
        base="under the head",
    ),
    material="steel, nickel plated",
    colour="#b4b7ba",
    finish="bright",
    detail=["Five in each end wall, flush: two at the front edge, two at the rear edge, one in the middle of the upper row."],
    refs=[
        ("POSTER", "five circles on the left end wall in two views"),
        ("DXCORNER", "bright countersunk screws in the right end wall"),
        ("RENDR", "hexagon in the head"),
        ("V7ANGLE", "sister unit"),
    ],
    build=["Revolve the head.", "Cut the hexagon.", "Set it flush in the end wall."],
    unknown=["length"],
)
for side, x in (("left", 1.55), ("right", 758.45)):
    for i, (y, z) in enumerate(((362.62, 61.4), (362.62, 45.33), (189.28, 61.47), (15.71, 61.45), (15.71, 45.36))):
        P.place("screw_end", f"screw_{side}_{i + 1}", x, q(y), q(z), parent="tray", face=side)
P.part(
    "screw_pan",
    "Black Phillips pan head screw (XLR and RCA sockets)",
    "screw",
    dict(dia=photo(5.6, "DXXLR", "77 px of 13.27 px/mm, less 3 % for its height", 0.2), h=est(1.9, "pan head M3", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        rz=[[2.8, 0], [2.8, 0.7], [2.45, 1.4], [1.6, 1.9]],
        solids=[
            dict(rz=[[2.8, 0], [2.8, 0.7], [2.45, 1.4], [1.6, 1.9]]),
            dict(box=[0.75, 3.0, 2.0], at=[0, 0, 0.9], cut=True),
            dict(box=[3.0, 0.75, 2.0], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="REARP",
        tol=0.4,
        base="the panel",
    ),
    material="steel",
    colour="#141517",
    finish="black, satin",
    refs=[
        ("DXXLR", "four beside the XLR sockets, straight on"),
        ("REARP", "one between the RCA sockets"),
        ("REAR", "places"),
        ("BACKP", "second picture"),
    ],
    build=["Revolve the head.", "Cut the cross 0.75 wide and 1 deep."],
    unknown=["head height"],
)
PAN = [[0, 0, 0.9], [0.75, 3.0], [3.0, 0.75]]
for i, (x, z) in enumerate(((586.96, 39.07), (566.76, 18.87), (559.98, 39.07), (539.78, 18.87))):
    P.place(
        "screw_pan",
        f"screw_xlr_{i + 1}",
        photo(x, "DXXLR", "10.1 beside and above or below the middle of its socket", 0.3),
        -0.01,
        photo(z, "DXXLR", None, 0.3),
        parent="rear_panel",
        face="rear",
    )
P.place("screw_pan", "screw_rca", r_(516.7), -0.01, r_(30.0), parent="rear_panel", face="rear")
P.part(
    "screw_fan",
    "Bright Phillips screw of the fans",
    "screw",
    dict(dia=photo(5.6, "DXPOW", "straight on", 0.2), h=est(1.9, "pan head M3", 0.4)),
    look=dict(type="screw"),
    dims=dict(hole_dia=photo(7.0, "DXPOW", "dark clearance hole round the head", 0.3)),
    profile=dict(
        kind="solids",
        rz=[[2.8, 0], [2.8, 0.7], [2.45, 1.4], [1.6, 1.9]],
        solids=[
            dict(rz=[[2.8, 0], [2.8, 0.7], [2.45, 1.4], [1.6, 1.9]]),
            dict(box=[0.8, 3.2, 2.0], at=[0, 0, 0.9], cut=True),
            dict(box=[3.2, 0.8, 2.0], at=[0, 0, 0.9], cut=True),
        ],
        c="photo",
        src="DXPOW",
        tol=0.4,
        base="the fan's flange behind the panel",
    ),
    material="steel, zinc plated",
    colour="#a9a49a",
    finish="bright metal, slightly worn",
    detail=["Four round each fan. Each head stands in a 7 mm hole of the panel and reaches about to its face."],
    mount="goes through the hole of the panel into the fan",
    refs=[("DXPOW", "four screws straight on"), ("REARP", "places"), ("REAR", "places in the drawing")],
    build=["Revolve the head.", "Cut the cross 0.8 wide and 1 deep.", "Set it 1.5 deep into the hole."],
    unknown=["head height"],
)
for i, (x, z) in enumerate((x, z) for x in (95.3, 127.4, 632.6, 664.6) for z in (47.0, 15.0)):
    P.place(
        "screw_fan",
        f"screw_fan_{i + 1}",
        photo(x, "DXPOW", None, 0.3),
        1.5,
        photo(z, "DXPOW", None, 0.4),
        parent="rear_panel",
        face="rear",
    )
for i, z in enumerate((44.2, 10.4)):
    P.place("screw_cover", f"screw_power_{i + 1}", r_(154.0), 1.67, r_(z), parent="rear_panel", face="rear")
P.part(
    "screw_pot",
    "Black Phillips screw beside each front knob",
    "screw",
    dict(
        dia=photo(4.8, "DXXR", "132 px of 67.2 px/mm in the 1,712 px picture", 0.15),
        h=est(1.7, "round head M2.6 to M3, from the angled picture", 0.4),
    ),
    look=dict(type="screw"),
    dims=dict(cross_w=photo(2.9, "DXXR", "span of the cross", 0.2)),
    profile=dict(
        kind="solids",
        rz=[[2.4, 0], [2.4, 0.4], [2.15, 1.1], [1.5, 1.6], [0.02, 1.7]],
        solids=[
            dict(rz=[[2.4, 0], [2.4, 0.4], [2.15, 1.1], [1.5, 1.6], [0.02, 1.7]]),
            dict(box=[0.7, 2.8, 2.0], at=[0, 0, 0.7], cut=True),
            dict(box=[2.8, 0.7, 2.0], at=[0, 0, 0.7], cut=True),
        ],
        c="photo",
        src="DXXR",
        tol=0.3,
        base="the front panel",
    ),
    material="steel",
    colour="#1b1a18",
    finish="black, glossy round head",
    detail=[
        "One beside each of the five front knobs: it holds the knob's circuit board. The manual drawing and the launch pictures do not show these screws."
    ],
    refs=[
        ("DXXR", "straight on, beside XFADER REVERSE"),
        ("DXFRONT", "two of them at an angle"),
        ("RFRONTL", "right of GAIN, BASS and TREBLE"),
        ("RFRONTR", "left of HEADPHONE VOLUME"),
    ],
    build=["Revolve the head.", "Cut the cross."],
    unknown=["head height to better than 0.4"],
)
for n, x, z, src in (
    ("gain", 205.4, 22.6, "RFRONTL"),
    ("bass", 230.4, 22.5, "RFRONTL"),
    ("treble", 255.5, 22.6, "RFRONTL"),
    ("contour", 392.6, 30.6, "DXXR"),
    ("volume", 597.1, 22.7, "RFRONTR"),
):
    P.place(
        "screw_pot",
        f"screw_pot_{n}",
        photo(x, src, "solved picture, 12.3 beside the knob", 0.6),
        378.39,
        photo(z, src, "solved picture", 0.5),
        parent="front_panel",
        face="front",
    )

# ------------------------------------------------------------------------------------------------------------ 3c. platter group
PLX, PLY = {"left": q(154.0), "right": q(606.01)}, q(200.69)
lift = lambda L, z0: [
    [r, round(z - z0, 3)] for r, z in L
]  # outlines are written with z above the desk, then counted from the piece's own foot

P.part(
    "platter_ring",
    "Fixed ring round the platter",
    "ring",
    dict(dia=q(216.44), h=q(3.29, "part inside the opening included", 0.4)),
    look=dict(type="ring"),
    dims=dict(
        opening_dia=est(210.0, "hole of the cover under the ring: between the well wall (201.1) and the ring (216.4)", 5),
        rises_above_cover=q(0.76),
        inner_dia=q(201.1),
        inner_edge_below_cover=q(1.03),
        outer_flat_dia=q(215.51),
    ),
    profile=dict(
        kind="revolve",
        rz=lift(
            [
                [100.55, 69.92],
                [100.55, 71.42],
                [107.755, 73.21],
                [108.22, 72.5],
                [108.22, 72.45],
                [104.9, 72.45],
                [104.9, 69.92],
                [100.55, 69.92],
            ],
            69.92,
        ),
        base="z 69.92 above the desk",
        c="drw",
        src="POSTER",
        tol=0.15,
    ),
    material="aluminium or painted metal",
    colour="#b4bcbf",
    finish="flat silver grey, very fine satin, metal; much smoother and greyer than the platter",
    detail=["The face is a shallow funnel: highest near its outer edge, falling 1.8 mm toward the platter."],
    mount="stands in the hole of the deck cover; one piece with the wall of the well or fixed to it (not known)",
    refs=[
        ("POSTER", "four circles in three views"),
        ("TOP", "plan"),
        ("FLAT", "colour and finish"),
        ("HERO", "how it catches light"),
    ],
    build=["Revolve the outline.", "Outer lip 0.76 above the cover with a 0.5 chamfer."],
    unknown=["whether it is one piece with the well"],
)
P.part(
    "platter_well",
    "Well under the platter (wall and gutter)",
    "ring",
    dict(
        dia=est(204.0, "inner wall 201 and an assumed sheet of 1.5", 1),
        h=q(9.9, "gutter floor z 61.5 up to the ring, sheet included", 0.6),
    ),
    look=dict(type="ring"),
    dims=dict(wall_inner_dia=q(201.0), gutter_floor_z=q(61.5), gutter_width=q(6.98)),
    profile=dict(
        kind="revolve",
        rz=lift([[93.47, 60.0], [102.0, 60.0], [102.0, 69.9], [100.5, 69.9], [100.5, 61.5], [93.47, 61.5], [93.47, 60.0]], 60.0),
        base="z 60.0 above the desk",
        c="drw",
        src="POSTER",
        tol=0.2,
    ),
    material="metal",
    colour="#8f9497",
    finish="satin silver grey (no picture shows it; the drawing only gives its shape)",
    detail=["The platter's skirt (dia 197.1) runs 1.9 mm inside this wall."],
    refs=[("POSTER", "bare unit and exploded platter, two views"), ("TOP", "gap round the platter")],
    build=["Revolve the outline."],
    unknown=["sheet thickness", "colour"],
)
FLOOR_HOLES = [circle(s * a, dy, 4.0, 20) for s in (-1, 1) for a in (65, 74) for dy in (-18, -9, 0, 9, 18)]
FLOOR_HOLES += [circle(dx, a, 4.0, 20) for a in (65, 74) for dx in (-18, -9, 0, 9, 18)]
FLOOR_HOLES += [circle(dx, -a, 4.0, 20) for a in (65, 74) for dx in (-18, -9, 9, 18)]
FLOOR_HOLES += [circle(sx * 40, sy * 69.3, 3.2, 16) for sx in (-1, 1) for sy in (-1, 1)] + [
    circle(s * 80, 0, 3.2, 16) for s in (-1, 1)
]
FLOOR_HOLES += [circle(sx * 49, sy * 49.04, 4.45, 20) for sx in (-1, 1) for sy in (-1, 1)]
P.part(
    "well_floor",
    "Floor plate of the well with its cooling holes",
    "panel",
    dict(dia=q(186.94), h=q(7.23, "z 61.5 to 68.73")),
    look=dict(type="panel"),
    dims=dict(
        floor_z=q(66.91),
        inner_step_z=q(68.73),
        inner_step_dia=q(120.92, "foot; 116.94 at the top"),
        cooling_holes=dict(count=38, dia=q(4.0), pitch_across=q(9.0), rows_at_radius=[65, 74]),
        small_holes=dict(count=6, dia=q(3.2), at="(+-40, +-69.3) and (+-80, 0)"),
        screw_holes=dict(count=4, dia=q(4.45), at="(+-49, +-49.04)"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=lift([[91.4, 61.5], [93.47, 61.5], [93.47, 64.9], [92.97, 66.91], [91.4, 66.91], [91.4, 61.5]], 61.5)),
            dict(xy=circle(0, 0, 182.9, 96), holes=FLOOR_HOLES + [circle(0, 0, 118.0, 72)], h=1.9, at=[0, 0, 3.51]),
            dict(
                rz=lift(
                    [
                        [59.0, 65.01],
                        [60.46, 66.91],
                        [58.47, 68.73],
                        [49.9, 68.73],
                        [49.9, 67.2],
                        [57.8, 67.2],
                        [59.0, 66.0],
                        [59.0, 65.01],
                    ],
                    61.5,
                )
            ),
        ],
        c="drw",
        src="POSTER",
        tol=0.15,
        base="z 61.5 above the desk; x right, y toward the player",
    ),
    material="metal",
    colour="#8f9497",
    finish="satin silver grey (est)",
    detail=[
        "Four fields of 4 mm holes, two rows of five each, at the left, right, front and rear; the rear field leaves out the middle hole of each row for a small screw.",
        "Four 4.45 mm holes on the diagonals line up with the motor's posts.",
    ],
    refs=[("POSTER", "all holes in two views"), ("TOP", "place of the platter")],
    build=["Outline with holes, pulled 1.9 mm.", "Add the raised middle and the outer skirt."],
    unknown=["sheet thickness", "colour"],
)
P.part(
    "well_screw",
    "Small screw in the well floor",
    "screw",
    dict(dia=q(5.92, "outer circle", 0.3), h=est(1.8, "pan head M3", 0.5)),
    look=dict(type="screw"),
    dims=dict(inner_circle_dia=q(4.0, tol=0.3)),
    profile=dict(
        kind="revolve",
        rz=[[2.96, 0], [2.96, 0.8], [2.5, 1.4], [2.0, 1.8]],
        base="floor of the well",
        c="drw",
        src="POSTER",
        tol=0.4,
    ),
    material="steel",
    colour="#9a9da0",
    finish="bright",
    refs=[("POSTER", "two circles at the rear hole field"), ("ASM", "place of the platter")],
    build=["Revolve the head."],
    unknown=["head shape and drive"],
)
P.part(
    "motor_hub",
    "Rotor of the direct-drive motor",
    "ring",
    dict(dia=q(98.9), h=q(10.61, "z 66.8 to 77.41; the part below the floor is not drawn", 0.4)),
    look=dict(type="ring"),
    dims=dict(
        top_z=q(77.41),
        top_flat_dia=q(89.24),
        pin_holes=dict(count=2, dia=q(4.23), apart=q(47.0)),
        funnel_dia=q(39.94),
        funnel_bottom_z=q(74.92),
        bearing_ring_dia=q(19.88),
    ),
    profile=dict(
        kind="solids",
        rz=lift([[49.0, 66.8], [49.45, 68.71], [47.54, 75.29], [44.62, 77.41], [19.97, 77.41]], 66.8),
        solids=[
            dict(
                rz=lift(
                    [
                        [49.45, 66.8],
                        [49.45, 68.71],
                        [47.54, 75.29],
                        [44.62, 77.41],
                        [19.97, 77.41],
                        [15.31, 74.92],
                        [12.6, 71.0],
                        [12.6, 68.2],
                        [10.2, 68.2],
                        [10.2, 66.8],
                        [49.45, 66.8],
                    ],
                    66.8,
                )
            ),
            dict(cyl=[4.23, 14], at=[23.5, 0, -1], cut=True),
            dict(cyl=[4.23, 14], at=[-23.5, 0, -1], cut=True),
            dict(
                rz=lift([[6.2, 66.8], [9.94, 66.8], [9.94, 68.28], [9.47, 68.9], [6.2, 68.9], [6.2, 66.8]], 66.8),
                colour="#b9984a",
                metal=True,
            ),
        ],
        c="drw",
        src="POSTER",
        tol=0.15,
        base="z 66.8 above the desk",
    ),
    material="steel cup, brass bearing",
    colour="#b9bbbd",
    finish="polished steel, mirror-like; brass ring in the middle",
    detail=["The two drive pins under the platter drop into the two 4.23 mm holes.", "Seen only with the platter taken off."],
    motion=dict(kind="rotate", axis="z", range_deg=est(360, "endless", 0)),
    mount="the motor stands on its circuit board; four brass posts go up to the floor plate",
    refs=[("POSTER", "side steps and pin holes in two views"), ("ASM", "pins and holes named in the text")],
    build=["Revolve the cup.", "Cut the two pin holes.", "Add the brass ring."],
    unknown=["part below the floor plate"],
)
P.part(
    "motor_board",
    "Motor board with four brass posts",
    "other",
    dict(
        w=est(118.0, "scaled on the rotor in the spare part picture", 6),
        d=est(92.0, "scaled on the rotor in the spare part picture", 6),
        h=est(1.6, "usual board", 0.3),
    ),
    look=dict(type="other"),
    dims=dict(
        posts=dict(
            count=4,
            dia=est(7.0, "scaled on the rotor", 1.5),
            at="(+-49, +-49.04) by the holes of the floor plate would need a wider board: the posts stand near the corners",
        )
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[118, 110, 1.6], r=5)]
        + [dict(cyl=[7, 16], at=[sx * 49, sy * 49.04, 1.6], colour="#b9984a", metal=True) for sx in (-1, 1) for sy in (-1, 1)],
        c="est",
        src=None,
        tol=6,
        base="underside of the board",
    ),
    material="glass-fibre circuit board, brass posts",
    colour="#1d7a4a",
    finish="green solder mask",
    detail=["Hidden under the floor plate. Only needed for an opened model."],
    refs=[("POSTER", "the four post holes in the floor plate"), ("ASM", "motor named in the text")],
    build=["A plate with four posts."],
    unknown=["exact outline and height"],
)
P.part(
    "spindle",
    "Spindle",
    "other",
    dict(dia=q(12.06, "at the foot"), h=q(25.75, "z 66.8 to 92.55")),
    look=dict(type="spindle"),
    dims=dict(
        cone_top_dia=q(9.9),
        shaft_dia=q(6.94, "up to z 87.5"),
        neck_dia=q(5.92),
        notch=dict(depth=q(0.57), z0=q(87.6), z1=q(92.55), side="player"),
        thread_hole_dia=q(2.96),
    ),
    profile=dict(
        kind="solids",
        rz=lift(
            [[6.03, 66.8], [6.03, 68.86], [4.95, 85.7], [4.43, 86.22], [3.47, 86.22], [3.47, 87.5], [2.96, 87.5], [2.96, 92.55]],
            66.8,
        ),
        solids=[
            dict(
                rz=lift(
                    [
                        [6.03, 66.8],
                        [6.03, 68.86],
                        [4.95, 85.7],
                        [4.43, 86.22],
                        [3.47, 86.22],
                        [3.47, 87.5],
                        [2.96, 87.5],
                        [2.96, 92.55],
                    ],
                    66.8,
                )
            ),
            dict(box=[7, 2, 4.95], at=[0, 3.39, 20.8], cut=True),
        ],
        c="drw",
        src="POSTER",
        tol=0.15,
        base="z 66.8 above the desk",
    ),
    material="steel",
    colour="#b4b6b8",
    finish="turned, bright",
    detail=["The flat notch near the top takes the set screw of the 45 adapter (manual, step 4)."],
    motion=dict(kind="rotate", axis="z", range_deg=est(360, "endless", 0)),
    refs=[("POSTER", "bare unit and exploded platter"), ("ASM", "notch named in step 4")],
    build=["Revolve the outline.", "Cut the notch."],
    unknown=[],
)
P.part(
    "spindle_tip",
    "Spindle screw: round tip on the spindle",
    "other",
    dict(dia=q(6.06, "assembly drawing; the overview drawings show 6.9", 0.4), h=q(10.55, "z 92.55 to 103.1", 0.3)),
    look=dict(type="spindle"),
    dims=dict(
        dome_radius=q(3.03),
        v7_photo_dia=photo(5.1, "V7REAR", "the V7's tip looks thinner", 0.3),
        v7_photo_top_above_vinyl=photo(14.4, "V7REAR", "drawing 14.1", 0.3),
    ),
    profile=dict(
        kind="revolve",
        rz=[[3.03, 0], [3.03, 7.52]]
        + [
            [round(3.03 * math.cos(math.radians(a)), 3), round(7.52 + 3.03 * math.sin(math.radians(a)), 3)]
            for a in (15, 30, 45, 60, 75, 89)
        ],
        base="end of the spindle's neck, z 92.55",
        c="drw",
        src="POSTER",
        tol=0.3,
    ),
    material="steel",
    colour="#c4c6c8",
    finish="polished",
    detail=[
        "Listed in the box as Spindle Screw.",
        "The launch pictures show a thicker 7 mm tip without a collar round it; the assembly drawing, the spare part and the V7 show the version described here.",
    ],
    refs=[
        ("POSTER", "assembly drawing of the 45 adapter, dome and cylinder"),
        ("BOX", "listed as Spindle Screw"),
        ("DXTIP", "tip of a real unit, close"),
        ("REARP", "height over the platter"),
        ("V7REAR", "shape on the sister unit"),
    ],
    build=["Cylinder with a half ball on top."],
    unknown=["thread length"],
)
# underside read on the poster (drive pins, boss) and in the exploded view; top edges on POSTER and BIG
GROOVES = [163.5, 157.4, 153.5, 147.4, 143.7, 137.4, 133.6, 127.4, 123.7, 117.4, 113.6, 107.5, 103.5]
top_line, level = [[83.7, 85.32]], 84.85
for i, dia in enumerate(GROOVES):
    a, b = (84.85, 82.7) if i % 2 == 0 else (82.7, 84.85)
    top_line += [[dia / 2, a], [dia / 2 - 0.05, b]]
PLATTER = (
    [[5.0, 77.45], [5.0, top_line[-1][1]]]
    + top_line[::-1]
    + [[87.45, 85.32], [98.56, 71.0], [94.2, 71.0], [84.6, 80.4], [46.0, 80.4], [46.0, 77.45], [5.0, 77.45]]
)
slope = math.atan2(98.56 - 87.45, 85.32 - 71.0)
SLOTS = []
for k in range(52):
    a = 2 * math.pi * k / 52
    rr, zz = 98.56 - (73.2 + 1 - 71.0) * math.tan(slope), 73.2 + 1 - 66.0
    L = (83.3 - 73.2 - 1.6) / math.cos(slope)
    ax = [math.sin(a) * -math.sin(slope), -math.cos(a) * -math.sin(slope), math.cos(slope)]
    cap = [[0.02, -1.0], [0.5, -0.87], [0.87, -0.5], [1.0, 0], [1.0, L], [0.87, L + 0.5], [0.5, L + 0.87], [0.02, L + 1.0]]
    SLOTS.append(
        dict(
            rz=cap,
            at=[round(rr * math.sin(a), 3), round(-rr * math.cos(a), 3), round(zz - 5.0, 3)],
            axis=[round(v, 5) for v in ax],
            cut=True,
        )
    )
P.part(
    "platter",
    "Aluminium platter",
    "platter",
    dict(dia=q(197.12, "lower edge of the skirt"), h=q(14.32, "z 71.0 to 85.32")),
    look=dict(type="platter"),
    dims=dict(
        top_dia=q(174.9, "outer edge of the flat rim"),
        rim_inner_dia=q(167.4),
        groove_edges_dia=[q(v) for v in GROOVES],
        ridge_top_z=q(84.85, tol=0.3),
        groove_bottom_z=q(82.7, tol=0.4),
        finger_holes=dict(count=2, dia=q(20.1), at_radius=q(65.0)),
        centre_hole_dia=q(10.0),
        slots=dict(count=52, width=q(2.0), z0=q(73.2), z1=q(83.3), first_at_deg=0, shape="half round with round ends"),
        skirt_slope_deg=q(37.8, "from upright", 0.3),
    ),
    profile=dict(
        kind="solids",
        rz=lift([[94.2, 71.0], [98.56, 71.0], [87.45, 85.32], [83.7, 85.32]], 71.0),
        solids=[
            dict(rz=lift(PLATTER, 71.0)),
            dict(cyl=[20.1, 30], at=[65.0, 0, -5], cut=True),
            dict(cyl=[20.1, 30], at=[-65.0, 0, -5], cut=True),
        ]
        + [dict(s, at=[s["at"][0], s["at"][1], round(s["at"][2], 3)]) for s in SLOTS],
        c="drw",
        src="POSTER",
        tol=0.15,
        base="lower edge of the skirt, z 71.0 above the desk",
    ),
    material="cast and turned aluminium",
    colour="#b9bcbe",
    finish="spun, bare metal: fine turning lines on the sloping skirt, satin inside, polished edge at the top",
    detail=[
        "52 upright slots all round the sloping skirt, 2 mm wide, half round, round ends.",
        "Under the slipmat: flat rim, then six rings of raised bands with grooves between them, smooth satin middle, two finger holes.",
        "Whether the 3.05 or the 1.95 wide bands are the raised ones could not be told from the drawing.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(360, "motor driven", 0)),
    mount="two pins under it stand in the holes of the motor's rotor",
    refs=[
        ("POSTER", "skirt, slots, rings and holes in three views; underside"),
        ("DXPLAT", "bare platter of a real unit"),
        ("DXSKIRT", "slots, close"),
        ("BIG", "rings and slots in plan"),
        ("HERO", "metal look"),
        ("REARP", "slots seen from the side"),
        ("ASM", "how it is set on"),
    ],
    build=["Revolve the outline.", "Cut 52 slots along the skirt.", "Cut the two finger holes and the centre hole."],
    unknown=["wall thickness inside the skirt (est 4)", "underside of the web"],
)
P.part(
    "drive_pin",
    "Drive pin under the platter",
    "other",
    dict(dia=q(5.04, "root, underside drawing", 0.4), h=est(9.5, "must reach into the rotor's holes", 2)),
    look=dict(type="other"),
    dims=dict(tip_dia=est(4.0, "fits the 4.23 mm holes", 0.3), apart=q(47.0)),
    profile=dict(
        kind="revolve",
        rz=[[1.6, 0], [2.0, 0.5], [2.0, 6.4], [2.52, 6.4], [2.52, 9.5]],
        base="lower end",
        c="drw",
        src="POSTER",
        tol=0.4,
    ),
    material="steel",
    colour="#a5a8ab",
    finish="bright",
    detail=["Hidden when the platter is on."],
    mount="pressed into the platter",
    refs=[
        ("POSTER", "platter seen from below"),
        ("DXUNDER", "stepped pins with light plastic tips"),
        ("ASM", "pins named in step 2"),
    ],
    build=["Two cylinders."],
    unknown=["length"],
)
P.part(
    "slipmat",
    "Slipmat",
    "other",
    dict(dia=q(170.0), h=q(1.55, "z 85.35 to 86.9")),
    look=dict(type="other"),
    dims=dict(hole_dia=q(7.7, tol=0.5)),
    profile=dict(
        kind="revolve",
        rz=[[3.85, 0], [84.7, 0], [85.0, 0.3], [85.0, 1.25], [84.7, 1.55], [3.85, 1.55], [3.85, 0]],
        base="rim of the platter",
        c="drw",
        src="POSTER",
        tol=0.2,
    ),
    material="felt",
    colour="#5b5c5e",
    finish="grey felt with a red print; the print is maker artwork, leave it blank or plain red",
    detail=["Almost hidden: the vinyl is 2.5 mm wider all round."],
    refs=[("POSTER", "exploded view"), ("BOX", "listed as a piece"), ("DXTIP", "colour, close"), ("ASM", "step 3")],
    build=["Flat disc, edges softened 0.3."],
    unknown=[],
)
P.part(
    "vinyl",
    "7 inch control vinyl",
    "other",
    dict(dia=q(174.9), h=q(2.0, "z 87.0 to 89.0")),
    look=dict(type="other"),
    dims=dict(
        centre_hole_dia=q(38.2, "arc round the adapter"),
        raised_edge_ring_dia=ph(92.0, "bright ring outside the label", 2),
        groove_start_dia=ph(171.0, None, 3),
    ),
    profile=dict(
        kind="revolve",
        rz=[
            [19.1, 0.45],
            [23.0, 0.45],
            [23.0, 0.0],
            [86.7, 0.0],
            [87.25, 0.4],
            [87.45, 1.0],
            [87.25, 1.6],
            [86.7, 2.0],
            [85.6, 1.85],
            [47.0, 1.8],
            [46.4, 2.0],
            [19.1, 2.0],
            [19.1, 0.45],
        ],
        base="z 87.0 above the desk",
        c="drw",
        src="POSTER",
        tol=0.2,
    ),
    material="vinyl",
    colour="#100c0b",
    finish="gloss black, very fine circular grooves that show as fans of light",
    detail=[
        "Real pressed record with a large 38.2 mm hole; plain grooves without time code, a wider run-out ring near the label.",
        "The shallow recess below for the clamp disc is an estimate, so that disc and slipmat do not meet.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(360, "turns with the platter, can be held back by hand", 0)),
    mount="clamped between the 45 adapter and a thin disc below it",
    refs=[
        ("POSTER", "exploded view and assembled unit"),
        ("REALTOP", "real unit"),
        ("FLAT", "grooves, ring and label"),
        ("DXRIM", "edge, close"),
        ("HERO", "gloss"),
    ],
    build=["Revolve the outline.", "Fine groove normal map between dia 94 and 171."],
    unknown=["recess on the underside"],
)
P.part(
    "vinyl_label",
    "Paper label of the vinyl",
    "label",
    dict(dia=ph(84.6, "outer edge of the red ring, corrected for its height", 0.5), h=est(0.12, "paper", 0.06)),
    look=dict(type="label"),
    dims=dict(
        hole_dia=q(38.2),
        red_ring_inner_dia=ph(78.6, None, 0.5),
        inner_red_ring_dia=ph(41.9, None, 0.6),
        drawn_dia=q(80.3, "the drawing shows a smaller circle", 0.4),
    ),
    profile=dict(
        kind="revolve",
        rz=[[19.1, 0], [42.3, 0], [42.3, 0.12], [19.1, 0.12], [19.1, 0]],
        base="top of the vinyl",
        c="photo",
        src="FLAT",
        tol=0.4,
    ),
    material="paper",
    colour="#120805",
    finish="matt black with bright red print",
    printed="red outer ring, red splash behind the adapter, two slanting red bands, maker's name and model name (blank zones)",
    refs=[
        ("REALTOP", "label of a real unit"),
        ("FLAT", "straight look at both labels"),
        ("HERO", "colour"),
        ("HIGH", "second look"),
    ],
    build=["Thin disc.", "Print two rings and the slanting bands; leave the names blank."],
    unknown=["label on the underside"],
)
AD = [[-6.69, -19.93], [-8.56, -19.26], [-10.31, -18.38], [-12.34, -17.08], [-13.61, -16.06], [-14.06, -15.13], [-14.04, -14.23], [-13.46, -13.13], [-12.56, -12.18], [-10.99, -11.33], [-9.36, -11.13], [-8.14, -11.26], [-6.89, -11.6], [-4.56, -12.53], [-1.86, -13.28], [0.04, -13.48], [2.19, -13.33], [4.74, -12.61], [6.19, -11.83], [6.86, -10.83], [6.96, -10.08], [6.79, -9.28], [6.06, -8.33], [5.11, -7.91], [-9.21, -7.88], [-10.41, -8.01], [-12.31, -8.48], [-14.34, -9.46], [-15.86, -10.66], [-16.56, -10.86], [-17.14, -10.68], [-19.21, -6.38], [-19.09, -5.73], [-18.56, -5.31], [-18.24, -4.78], [-18.66, -1.18], [-18.69, 0.74], [-18.14, 4.59], [-17.26, 7.22], [-16.34, 9.12], [-14.91, 11.29], [-14.1, 12.08], [-13.71, 12.52], [-13.64, 13.52], [-14.14, 14.79], [-14.14, 15.22]]  # fmt: skip
turned_by = lambda L, deg: [
    [
        round(x * math.cos(math.radians(deg)) - y * math.sin(math.radians(deg)), 3),
        round(x * math.sin(math.radians(deg)) + y * math.cos(math.radians(deg)), 3),
    ]
    for x, y in L
]
# one third of the outline (from the shoulder of one arm to the root of the next), then the same turned by 240 and 120 degrees
ADAPTER = AD + [p for d in (240, 120) for p in turned_by(AD, d)]
LOBE = [
    [-8.84, -18.81],
    [-10.61, -17.88],
    [-12.59, -16.56],
    [-13.39, -15.88],
    [-13.76, -15.18],
    [-13.76, -14.28],
    [-12.94, -12.93],
    [-11.66, -11.93],
    [-10.16, -11.43],
    [-9.79, -11.41],
]
SLOPE = [
    [-6.64, -19.63],
    [-8.84, -18.81],
    [-9.79, -11.41],
    [-8.16, -11.53],
    [-4.66, -13.03],
    [-2.06, -13.73],
    [-1.21, -13.83],
    [-0.59, -18.16],
    [-3.84, -17.81],
    [-4.54, -18.01],
    [-5.09, -18.41],
    [-5.89, -19.41],
]
arms = []
for d in (0, 120, 240):
    arms += [
        dict(xy=turned_by(LOBE, d), h=3.4, at=[0, 0, 3.25]),
        dict(
            xy=turned_by(SLOPE, d),
            h=3.4,
            at=[0, 0, 3.25],
            within=dict(pts=[[-12, 3.0], [-0.7, 3.0], [-0.7, 3.27], [-9.3, 6.65], [-12, 6.65]], d=60, turn=d),
        ),
    ]
P.part(
    "adapter_45",
    "45 adapter with three spring arms",
    "other",
    dict(dia=drw(42.2, "BIG", "circle round the outermost points", 0.3), h=q(6.65, "z 87.35 to 94.0", 0.4)),
    look=dict(type="ep_adaptor"),
    dims=dict(
        low_top_z=q(90.6),
        lobe_top_z=q(94.0),
        inner_body_dia=est(38.0, "fills the 38.2 mm hole of the vinyl", 0.3),
        arm_height_on_v7_photo=photo(4.9, "V7REAR", "lobes above the vinyl; drawing 5.0", 0.3),
        centre_hole_dia=drw(6.92, "BIG", "circle in the middle", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=ADAPTER, h=1.65, at=[0, 0, 0], within=dict(cyl=[38.0, 3], at=[0, 0, -0.5])),
            dict(xy=ADAPTER, h=1.6, at=[0, 0, 1.65]),
        ]
        + arms,
        c="drw",
        src="BIG",
        tol=0.2,
        base="its underside, z 87.35 (est); x right, y toward the player, before it is turned in place",
    ),
    material="cast aluminium",
    colour="#c0c2c5",
    finish="polished casting, soft edges, small dents; slightly uneven shine",
    detail=[
        "Three equal arms: each starts flat, climbs 3.4 mm and ends in a broad raised lobe beside an open slot.",
        "Edges rounded about 0.5; the three outer tabs lie on the vinyl round its hole.",
    ],
    mount="screwed to the clamp disc from below with three flat screws, vinyl between them; its collar is fixed to the spindle with a set screw",
    refs=[
        ("BIG", "outline in plan, largest drawing"),
        ("POSTER", "steps in three views"),
        ("KIT45", "the piece on its own"),
        ("V7REAR", "heights from the side"),
        ("FLAT", "in place"),
    ],
    build=["Pull the outline.", "Raise the arms with a ramp to the lobes.", "Round all edges 0.5."],
    unknown=["underside"],
)
P.part(
    "adapter_collar",
    "Collar in the 45 adapter",
    "ring",
    dict(dia=q(14.0, "foot, assembly drawing", 0.3), h=q(6.1, "above the flat of the adapter; V7 picture 6.4", 0.4)),
    look=dict(type="ring"),
    dims=dict(
        top_dia=q(12.06, tol=0.3),
        shoulder_dia=q(12.8, tol=0.3),
        bore_dia=photo(6.1, "KIT45", "against the top edge", 0.3),
        side_hole=dict(dia=q(3.65, tol=0.3), above_foot=q(3.0, tol=0.3)),
    ),
    profile=dict(
        kind="solids",
        rz=[[7.0, 0], [6.4, 5.7], [6.03, 6.1], [3.05, 6.1]],
        solids=[
            dict(rz=[[3.05, 0], [7.0, 0], [6.4, 5.7], [6.03, 6.1], [3.05, 6.1], [3.05, 0]]),
            dict(cyl=[3.65, 10], at=[0, 0, 3.0], axis=[0.728, -0.686, 0], cut=True),
        ],
        c="drw",
        src="POSTER",
        tol=0.3,
        base="flat top of the adapter, z 90.6",
    ),
    material="steel, nickel plated",
    colour="#b7b2ac",
    finish="turned, fine rings, slightly warm nickel",
    detail=[
        "Slightly conical, chamfer at the top, threaded hole in its side for the set screw.",
        "Not on the maker's launch pictures; present in the manual's assembly drawing, in the spare part and on the V7.",
    ],
    mount="pressed into the adapter",
    refs=[("POSTER", "assembly drawing with the Allen key"), ("KIT45", "the piece on its own"), ("V7REAR", "from the side")],
    build=["Revolve the outline.", "Cut the side hole.", "Chamfer the bore."],
    unknown=["turn of the side hole against the arms (read on one drawing)"],
)
P.part(
    "set_screw",
    "Set screw of the collar",
    "screw",
    dict(dia=q(3.65, "hole in the collar", 0.4), h=photo(4.0, "KIT45", "beside the collar", 0.8)),
    look=dict(type="screw"),
    dims=dict(socket_across_flats=est(2.0, "Allen key of the box", 0.3)),
    profile=dict(
        kind="solids",
        rz=[[1.3, 0], [1.8, 0.5], [1.8, 4.0]],
        solids=[dict(rz=[[1.3, 0], [1.8, 0.5], [1.8, 4.0]]), dict(cyl=[2.31, 2.5], at=[0, 0, 2.0], cut=True)],
        c="photo",
        src="KIT45",
        tol=0.6,
        base="its inner end",
    ),
    material="steel",
    colour="#17181a",
    finish="black",
    refs=[("KIT45", "lying beside the collar"), ("POSTER", "being tightened with the Allen key"), ("ASM", "step 4")],
    build=["Cylinder with a hexagon socket."],
    unknown=["thread (M4 by its size)"],
)
P.part(
    "clamp_disc",
    "Clamp disc under the vinyl",
    "other",
    dict(dia=photo(44.9, "KIT45", "against the adapter lying on it", 1.0), h=est(0.4, "thin spring steel", 0.2)),
    look=dict(type="other"),
    dims=dict(hole_dia=photo(6.3, "KITDISC", None, 0.6), screw_circle_radius=photo(17.2, "KITDISC", None, 0.7)),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=circle(0, 0, 44.9, 72),
                holes=[circle(0, 0, 6.3, 24)]
                + [circle(17.2 * math.sin(math.radians(a)), -17.2 * math.cos(math.radians(a)), 4.2, 16) for a in (295, 55, 175)],
                h=0.4,
            )
        ],
        c="photo",
        src="KITDISC",
        tol=0.8,
        base="its underside",
    ),
    material="steel sheet",
    colour="#1a1b1c",
    finish="black on the side toward the vinyl, bare grey below, dished round the three screw holes",
    refs=[("KITDISC", "underside with screws"), ("KIT45", "under the adapter"), ("DXDISC", "on a real unit")],
    build=["Thin disc with four holes."],
    unknown=["thickness"],
)
P.part(
    "clamp_screw",
    "Flat screw of the clamp disc",
    "screw",
    dict(dia=photo(5.5, "KITDISC", "M3 flat head beside the disc", 0.5), h=est(1.6, "M3 flat head", 0.3)),
    look=dict(type="screw"),
    profile=dict(
        kind="revolve",
        rz=[[1.5, 0], [1.5, 0.2], [2.75, 1.5], [2.75, 1.6]],
        base="under the head",
        c="photo",
        src="KITDISC",
        tol=0.4,
    ),
    material="steel",
    colour="#1b1c1e",
    finish="black",
    detail=["Phillips flat head M3, thread about 5 mm long, seen from below only."],
    refs=[("KITDISC", "one loose and two in place"), ("KIT45", "same kit")],
    build=["Revolve the head, add the thread."],
    unknown=["exact length"],
)
# The arms of the adapter are placed as on the maker's straight picture (-40 degrees). The set screw then points to 6.7 degrees, and the notch of
# the spindle must face it, so rotor, spindle and platter are turned together by the same angle (their drawings have the notch toward the player).
TURN = round(46.7 - 40 - 180, 1)
for side in ("left", "right"):
    x, d = PLX[side], f"deck_{side}"
    P.place("platter_well", f"{d}.well", x, PLY, 60.0, parent=f"deck_cover_{side}")
    P.place("well_floor", f"{d}.well_floor", x, PLY, 61.5, parent=f"{d}.well")
    P.place("well_screw", f"{d}.well_screw", x, PLY - 70.8, 66.91, parent=f"{d}.well_floor", face="top")
    P.place(
        "motor_board",
        f"{d}.motor_board",
        x,
        PLY,
        est(47.0, "below the floor plate", 6),
        parent=f"{d}.well_floor",
        shown=False,
        note="hidden, for an opened model only",
    )
    P.place("motor_hub", f"{d}.motor_hub", x, PLY, 66.8, rot=TURN, parent=f"{d}.well_floor")
    P.place("spindle", f"{d}.spindle", x, PLY, 66.8, rot=TURN, parent=f"{d}.motor_hub")
    P.place("spindle_tip", f"{d}.spindle_tip", x, PLY, 92.55, parent=f"{d}.spindle")
    P.place("platter_ring", f"{d}.platter_ring", x, PLY, 69.92, parent=f"deck_cover_{side}")
    P.place("platter", f"{d}.platter_metal", x, PLY, 71.0, rot=TURN, parent=f"{d}.motor_hub")
    for i, dx in enumerate((-23.5, 23.5)):
        P.place(
            "drive_pin",
            f"{d}.drive_pin_{i + 1}",
            x + dx * math.cos(math.radians(TURN)),
            PLY + dx * math.sin(math.radians(TURN)),
            71.05,
            parent=f"{d}.platter_metal",
        )
    P.place("slipmat", f"{d}.slipmat", x, PLY, 85.35, parent=f"{d}.platter_metal")
    P.place("vinyl", f"{d}.vinyl", x, PLY, 87.0, parent=f"{d}.slipmat")
    P.place("vinyl_label", f"{d}.label", x, PLY, 89.0, parent=f"{d}.vinyl")
    P.place("clamp_disc", f"{d}.clamp_disc", x, PLY, 86.94, rot=-40, parent=f"{d}.adapter")
    for i, a in enumerate((295, 55, 175)):
        t = math.radians(a - 40)
        P.place(
            "clamp_screw",
            f"{d}.clamp_screw_{i + 1}",
            x + 17.2 * math.sin(t),
            PLY - 17.2 * math.cos(t),
            est(88.5, "head under the clamp disc", 0.4),
            parent=f"{d}.clamp_disc",
            face="bottom",
        )
    P.place(
        "adapter_45",
        f"{d}.adapter",
        x,
        PLY,
        est(87.35, "level with the vinyl's recess", 0.4),
        rot=ph(-40, "turn of the arms on the straight picture", 3),
        parent=f"{d}.vinyl",
    )
    P.place("adapter_collar", f"{d}.adapter_collar", x, PLY, 90.6, rot=-40, parent=f"{d}.adapter")
    t = math.radians(46.7 - 40)
    P.place(
        "set_screw",
        f"{d}.set_screw",
        x + 2.6 * math.sin(t),
        PLY - 2.6 * math.cos(t),
        93.6,
        axis=(math.sin(t), -math.cos(t), 0),
        parent=f"{d}.adapter_collar",
    )
    P.control_of(
        [
            f"{d}.{n}"
            for n in (
                "platter_ring",
                "platter_metal",
                "slipmat",
                "vinyl",
                "label",
                "adapter",
                "adapter_collar",
                "spindle",
                "spindle_tip",
            )
        ],
        f"{d}.platter",
        (x, PLY),
        d,
        f"Motorised platter, {side} deck",
        "jog_wheel",
        src="POSTER",
        tol=0.15,
        style="platter motorised",
        dia=197.12,
        ring_dia=216.44,
        top_dia=174.9,
        vinyl_dia=174.9,
        h=16.55,
        platter_color="#b9bcbe",
        slipmat_color="#161617",
        vinyl_color="#100c0b",
        label_color="#120805",
        label_dia=84.6,
        recess_dia=216.44,
        manual_ref="13",
    )

# ---------------------------------------------------------------------------------------------------------- 3d. flush frames
RIGHT = 452.01  # the loop keys, cue keys, big keys and the platter of the right deck are the left ones moved by this; the side controls are mirrored
FLUSH = 2.0
PITCH_Y = {"left": 262.225, "right": 261.54}  # the drawing sets the right slider 0.7 nearer to the rear


def frame(id, name, w, d, top_w, top_d, in_w, in_d, colour, refs, detail, r=0.6):
    P.part(
        id,
        name,
        "bezel",
        dict(w=q(w), d=q(d), h=est(FLUSH, "flush with the cover on top, depth hidden", 1.0)),
        look=dict(type="bezel"),
        dims=dict(
            opening_w=q(w),
            opening_d=q(d),
            opening_corner_r=q(r, tol=0.2),
            top_w=q(top_w),
            top_d=q(top_d),
            inner_w=q(in_w),
            inner_d=q(in_d),
            key_gap=q((in_w - (16.0 if w < 30 else 30.0)) / 2, tol=0.1),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(xy=rrect(0, 0, w, d, r), holes=[rrect(0, 0, in_w, in_d, 0.5)], h=FLUSH - 0.25),
                dict(
                    xy=rrect(0, 0, top_w, top_d, r - 0.15), holes=[rrect(0, 0, in_w, in_d, 0.5)], h=0.25, at=[0, 0, FLUSH - 0.25]
                ),
            ],
            c="drw",
            src="POSTER",
            tol=0.15,
            base="2 mm below the top face",
        ),
        material="ABS plastic",
        colour=colour,
        finish="black, flat face finely grained: it shines light grey in a side light",
        detail=detail,
        mount="stands in the opening of the cover from below",
        refs=refs,
        build=["Flat frame, flush with the cover.", "Outer edge stepped 0.25, so that a fine line shows round it."],
        unknown=["depth below the cover"],
    )


KEYREF = [("POSTER", "frame, groove and key in three views"), ("TOP", "plan"), ("FLAT", "colour and line round it")]
frame(
    "key_frame_small",
    "Flush frame of a small key, decks",
    20.0,
    12.0,
    19.5,
    11.5,
    17.04,
    9.03,
    FRAME,
    KEYREF + [("DXONE", "macro: grained face, black edge"), ("DXBEND", "straight on")],
    ["Black moulded frame: flat grained face 1.2 wide, black edge outside and a deep black gap to the key."],
)
frame(
    "key_frame_small_mixer",
    "Flush frame of a small key, mixer",
    20.0,
    12.0,
    19.5,
    11.5,
    17.04,
    9.03,
    FRAME,
    KEYREF + [("COVERP", "openings in the bare cover"), ("DXBROWSE", "real unit")],
    ["Same frame as on the decks, in the gloss black cover."],
)
frame(
    "key_frame_big",
    "Flush frame of a big key",
    34.0,
    27.0,
    33.5,
    26.5,
    31.1,
    24.1,
    FRAME,
    KEYREF + [("DXCUE", "close"), ("DXSYNC", "close")],
    ["One round each of SYNC, CUE and PLAY/PAUSE."],
    r=0.8,
)


def ring(id, name, dia, top, inner, colour, refs, detail, hole=True, unknown=("depth below the cover",)):
    P.part(
        id,
        name,
        "ring",
        dict(dia=q(dia), h=est(FLUSH, "flush with the cover on top, depth hidden", 1.0)),
        look=dict(type="ring"),
        dims=dict(opening_dia=q(dia), top_dia=q(top), inner_dia=q(inner)),
        profile=dict(
            kind="revolve",
            rz=[[inner / 2, 0], [dia / 2, 0], [dia / 2, FLUSH - 0.4], [top / 2, FLUSH], [inner / 2, FLUSH], [inner / 2, 0]],
            base="2 mm below the face",
            c="drw",
            src="POSTER",
            tol=0.15,
        ),
        material="ABS plastic",
        colour=colour,
        finish="satin",
        detail=detail,
        refs=refs,
        build=["Revolve the outline; flat face flush with the cover, outer edge bevelled 0.5."],
        unknown=list(unknown),
    )


RREF = [("POSTER", "three circles in the angled views"), ("BIG", "plan"), ("DXTAP", "close, real unit"), ("FLAT", "look")]
ring(
    "knob_ring",
    "Flush ring under a knob",
    16.0,
    15.0,
    13.1,
    "#1b1d20",
    RREF + [("FRONTP", "ring round each front knob")],
    [
        "Under GAIN, BOOTH, START TIME, STOP TIME and the five front knobs.",
        "The front drawing shows only a 13.45 circle there; the front picture shows the same 16 mm ring.",
    ],
)
ring(
    "knob_ring_eq",
    "Flush ring under an EQ or MASTER knob",
    17.0,
    16.0,
    13.9,
    "#121416",
    RREF,
    ["Under TREBLE, MID, BASS and MASTER."],
)
ring("knob_ring_scroll", "Flush ring under the scroll knob", 23.47, 22.5, 20.65, "#121416", RREF, ["Under the scroll knob only."])
ring(
    "tap_ring", "Flush ring of the TAP key", 15.4, 14.4, 12.5, "#2a2d31", RREF, ["Reads as a dark ring with a fine bright edge."]
)
ring(
    "round_ring",
    "Flush ring of a small round key",
    10.6,
    9.6,
    8.6,
    "#2a2d31",
    RREF,
    ["Round MOTOR OFF, KEYLOCK and RANGE.", "Black, with a fine bright rim."],
)

# --------------------------------------------------------------------------------------------------------------------- 3e. keys
SOFT = "silicone rubber, laser-etched (spare part name: RUBBER KNOB LASER ETCHING)"
KEY_S = [[0.35, -3.0], [0.0, -2.6], [0.0, 1.08], [0.18, 1.42], [0.5, 1.62]]
KEY_B = [[0.35, -3.0], [0.0, -2.6], [0.0, 1.08], [0.18, 1.42], [0.5, 1.62]]


def key(id, name, w, d, light, words, refs, detail=()):
    P.part(
        id,
        name,
        "button",
        dict(w=q(w), d=q(d), h=q(1.62, "top z 74.07")),
        look=dict(type="button", style="rect rubber framed_icon", light=light, cap_color="#111214"),
        dims=dict(
            corner_r=q(0.5, tol=0.3),
            top_w=q(w - 1.0),
            top_d=q(d - 1.0),
            side_wall_h=q(1.08),
            hole_w=q(w + 1.04),
            hole_d=q(d + 1.03),
        ),
        profile=dict(
            kind="inset",
            inset=KEY_S,
            w=w,
            d=d,
            r=0.5,
            solids=[dict(inset=KEY_S, w=w, d=d, r=0.5)],
            base="the top face; the foot below 0 goes down into the frame",
            c="drw",
            src="POSTER",
            tol=0.15,
        ),
        material=SOFT,
        colour="#111214",
        finish="matt black",
        detail=["Soft bevel 0.5 wide round the top."] + list(detail),
        light=dict(colour=light, where="only the etched legend lights, from below; off it looks dull grey"),
        printed=words,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "rubber key on a tact switch with a 5 mm stem", 0.3)),
        mount="rubber key on a tact switch of the transport board",
        refs=refs,
        build=["Rounded box, sides upright, 0.5 bevel at the top.", "Print the legend 0.02 above the top face."],
        unknown=["depth below the frame"],
    )


key(
    "key_small_white",
    "Small key, legend lit cool white",
    16.0,
    8.0,
    BLUE,
    "ON/OFF and 1 to 5",
    KEYREF + [("DXONE", "macro of key 1"), ("DXONOFF", "ON/OFF lit")],
)
key(
    "key_small_red",
    "Small key, legend lit red",
    16.0,
    8.0,
    RED,
    "MODE, four dashes, 1/2X, 2X, two arrows, track back and forward, DELETE, minus and plus, and the eight keys of the mixer",
    KEYREF + [("DXBEND", "straight on, lit"), ("DXLOOP", "loop keys, lit and unlit"), ("DXBROWSE", "keys of the mixer")],
)
key(
    "key_big_white",
    "Big key, legend lit cool white",
    30.0,
    23.0,
    BLUE,
    "play and pause signs",
    KEYREF + [("DXCUE", "part of the key, lit")],
)
key(
    "key_big_red",
    "Big key, legend lit red",
    30.0,
    23.0,
    RED,
    "SYNC and CUE",
    KEYREF + [("DXCUE", "CUE lit, close"), ("DXSYNC", "SYNC lit, close")],
)
P.part(
    "key_tap",
    "TAP key",
    "button",
    dict(dia=q(11.75), h=q(1.6, "top z 74.05")),
    look=dict(type="button", style="rubber", light=RED, cap_color="#1d2024"),
    dims=dict(top_dia=q(10.75), side_wall_h=q(1.2)),
    profile=dict(
        kind="solids",
        rz=[[5.6, -2.8], [5.875, -2.4], [5.875, 1.2], [5.7, 1.45], [5.375, 1.6]],
        solids=[dict(rz=[[0.02, -2.8], [5.6, -2.8], [5.875, -2.4], [5.875, 1.2], [5.7, 1.45], [5.375, 1.6], [0.02, 1.6]])],
        base="the top face",
        c="drw",
        src="POSTER",
        tol=0.15,
    ),
    material=SOFT,
    colour="#1d2024",
    finish="matt black",
    light=dict(colour=RED, where="only the word TAP; off it looks dull grey"),
    printed="TAP",
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "tact switch", 0.3)),
    refs=RREF,
    build=["Revolve the outline.", "Print TAP on it."],
    unknown=["depth below the ring"],
)
P.part(
    "key_round",
    "Small round key with a red lamp",
    "button",
    dict(dia=q(8.05), h=q(1.58, "top z 74.03")),
    look=dict(type="button", style="round_icon", light=RED, cap_color="#16181a"),
    dims=dict(top_dia=q(6.94), side_wall_h=q(1.15), lens_dia=photo(3.3, "DXTAP", "55 px of the 175 px wide ring", 0.2)),
    profile=dict(
        kind="solids",
        rz=[[4.0, -2.8], [4.025, 1.15], [3.85, 1.4], [3.47, 1.58]],
        solids=[
            dict(rz=[[4.0, -2.8], [4.025, 1.15], [3.85, 1.4], [3.47, 1.58]]),
            dict(cyl=[3.4, 0.14], at=[0, 0, 1.5], colour=RED, glow=0.9),
        ],
        base="the top face",
        c="drw",
        src="POSTER",
        tol=0.15,
    ),
    material="ABS plastic with a clear red middle",
    colour="#16181a",
    finish="satin black",
    light=dict(colour=RED, where="round lens in the middle; off it is milky grey"),
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch", 0.3)),
    refs=RREF + [("HERO", "red spots")],
    build=["Revolve the outline.", "Set the red lens in the middle."],
    unknown=["lens size to better than 0.4"],
)

# -------------------------------------------------------------------------------------------------------------------- 3f. knobs


def fluted(rz, n, cut_dia, at_r, z0, z1, skip=True):
    """a turned knob with n upright flutes; one place in n + 1 is left for the pointer, which points to the rear"""
    m = n + 1 if skip else n
    out = [dict(rz=rz)]
    for i in range(1 if skip else 0, m):
        a = 2 * math.pi * i / m
        out.append(
            dict(cyl=[cut_dia, round(z1 - z0, 2)], at=[round(at_r * math.sin(a), 3), round(-at_r * math.cos(a), 3), z0], cut=True)
        )
    return out


def pointer(points, wide=1.0):
    """white raised bar: outline [toward the rear, height] seen from the side"""
    return dict(pts=[[-a, z] for a, z in points], d=wide, turn=90, colour="#f0f0f0")


def knob(
    id, name, dia, h, rz, solids, dims, refs, detail, style="pointer", typ="knob", range_deg=300, unknown=("shaft and bore",)
):
    P.part(
        id,
        name,
        "knob",
        dict(dia=q(dia), h=q(h)),
        look=dict(type=typ, style=style, cap_color="#17181a", body_color="#141516"),
        dims=dims,
        profile=dict(kind="revolve", rz=rz, solids=solids, base="the face it stands on", c="drw", src="POSTER", tol=0.15),
        material="ABS plastic",
        colour="#141516",
        finish="satin black, white pointer",
        detail=detail,
        motion=(
            dict(kind="rotate", axis="z", range_deg=est(range_deg, "print of the end marks; usual for a pot", 10))
            if typ == "knob"
            else dict(
                kind="rotate",
                axis="z",
                range_deg=est(360, "endless encoder, also pressed (manual)", 0),
                press_mm=est(0.5, "usual push switch", 0.3),
            )
        ),
        mount="push fit on the shaft",
        refs=refs,
        build=(
            ["Revolve the outline.", "Cut the flutes.", "Add the pointer as a raised bar."]
            if typ == "knob"
            else ["Revolve the outline.", "Cut the ribs.", "Hollow the top."]
        ),
        unknown=list(unknown),
    )


KREF = [
    ("POSTER", "side steps in three views"),
    ("FRONT", "side outline over the case"),
    ("BIG", "plan with flutes and pointer"),
    ("DXKNOBS", "flutes, pointer and flush ring, close"),
]
K1 = [[5.95, 0], [5.95, 2.1], [5.75, 2.43], [5.2, 2.75], [5.02, 3.6], [5.0, 4.8], [4.65, 16.15], [4.45, 16.5], [3.9, 16.7]]
knob(
    "knob_gain", "Small mixer knob (GAIN, BOOTH)", 11.9, 16.7, K1,
    fluted(K1, 11, 1.6, 5.42, 4.4, 17.2) + [pointer([[0, 16.4], [0, 16.95], [4.0, 16.95], [4.85, 16.3], [5.25, 4.6], [4.7, 4.6], [4.2, 16.0]])],
    dict(collar_dia=q(11.9), body_dia_low=q(10.0), body_dia_top=q(9.3), top_flat_dia=q(7.8), flutes=11, pointer_width=q(1.0)),
    KREF + [("FLAT", "pointer and top"), ("HERO", "side look")], ["Low round collar, then a slightly conical body with 11 narrow flutes.", "White raised bar from the middle over the edge and down the side."],
)  # fmt: skip
K2 = [[6.7, 0], [6.7, 2.1], [6.5, 2.47], [5.95, 2.8], [5.75, 3.6], [5.72, 4.7], [5.1, 17.6], [4.9, 18.0], [4.375, 18.24]]
knob(
    "knob_eq", "Large mixer knob (TREBLE, MID, BASS, MASTER)", 13.4, 18.24, K2,
    fluted(K2, 11, 1.7, 6.05, 4.4, 18.8) + [pointer([[0, 17.9], [0, 18.5], [4.5, 18.5], [5.35, 17.8], [5.98, 4.6], [5.4, 4.6], [4.7, 17.5]])],
    dict(collar_dia=q(13.4), body_dia_low=q(11.45), body_dia_top=q(10.2), top_flat_dia=q(8.75), flutes=11, pointer_width=q(1.0)),
    KREF + [("FLAT", "pointer and top"), ("HERO", "side look")], ["Same shape as the small one, 12 percent larger and 1.5 mm taller.", "White raised bar from the middle over the edge and down the side."],
)  # fmt: skip
K3 = [
    [5.925, 0],
    [5.925, 2.05],
    [5.75, 2.35],
    [5.2, 2.7],
    [5.0, 3.6],
    [4.975, 4.7],
    [4.725, 13.9],
    [4.465, 14.25],
    [4.0, 14.65],
    [3.49, 14.65],
    [3.08, 14.28],
    [0.02, 14.28],
]
knob(
    "knob_short", "Short knob (START TIME, STOP TIME and the five front knobs)", 11.85, 14.65, K3,
    fluted(K3, 11, 1.6, 5.42, 4.4, 14.9) + [pointer([[0, 14.0], [0, 14.85], [4.1, 14.85], [4.9, 14.05], [5.2, 4.6], [4.65, 4.6], [4.4, 13.6]])],
    dict(collar_dia=q(11.85), body_dia_low=q(9.95), body_dia_top=q(9.45), top_flat_dia=q(8.0), dish=dict(dia=q(6.97), bottom_dia=q(6.15), deep=q(0.37)), flutes=11, pointer_width=q(1.0)),
    KREF + [("FLAT", "pointer and top"), ("FRONTP", "straight look at its face"), ("HERO", "side look")], ["Shallow dish in the top.", "White raised bar from the middle over the edge and down the side."],
)  # fmt: skip
K4 = [
    [9.625, 0],
    [9.625, 2.0],
    [9.4, 2.35],
    [8.5, 2.9],
    [8.2, 3.8],
    [8.175, 4.85],
    [7.285, 17.65],
    [7.0, 18.0],
    [6.625, 18.23],
    [5.95, 18.23],
    [5.44, 17.73],
    [0.02, 17.73],
]
knob(
    "knob_scroll", "Scroll knob", 19.25, 18.23, K4,
    fluted(K4, 26, 1.1, 8.35, 4.6, 18.9, skip=False),
    dict(collar_dia=q(19.25), body_dia_low=q(16.35), body_dia_top=q(14.57), top_flat_dia=q(13.25), dish=dict(dia=q(11.9), bottom_dia=q(10.88), deep=q(0.5)), ribs=photo(26, "REARP", "counted on the rear and top pictures", 2)),
    KREF + [("REARP", "ribs from behind"), ("HIGH", "side look")], ["No pointer.", "Fine upright ribs all round, shallow dish in the top."], style="large", typ="encoder",
)  # fmt: skip

# ------------------------------------------------------------------------------------------------------------------- 3g. sliders
half = lambda L: [[-a, z] for a, z in L] + [[a, z] for a, z in reversed(L)]  # an outline that is the same on both sides
PC_side = half(
    [
        [8.7, 1.6],
        [8.7, 3.6],
        [8.2, 4.1],
        [7.2, 4.11],
        [5.73, 4.63],
        [4.55, 5.63],
        [3.37, 7.1],
        [2.97, 9.05],
        [2.8, 10.75],
        [2.2, 11.4],
    ]
)
PC_front = half([[10.0, 1.6], [10.0, 4.1], [9.75, 11.0], [9.5, 11.4]])


def cap(id, name, w, d, h, front, side, marks, stem, kind, dims, refs, detail, motion, colour="#121315", unknown=()):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=q(w), d=q(d), h=q(h, None, 0.2), color=colour, finish="satin", shape="fin", line=True, line_color="#f0f0f0"
            )
        ),
        look=dict(type=kind),
        dims=dims,
        profile=dict(
            kind="solids",
            wide=front,
            narrow=side,
            solids=[dict(pts=front, d=3 * d, within=dict(pts=side, d=3 * w, turn=90))]
            + marks
            + [dict(box=stem, at=[0, 0, -4.0], colour="#2a2b2d")],
            base="the top face",
            c="drw",
            src="POSTER",
            tol=0.15,
        ),
        material="ABS plastic",
        colour=colour,
        finish="satin black, white line inlaid at both ends",
        detail=detail,
        motion=motion,
        mount="push fit on the slider's lever",
        refs=refs,
        build=[
            "The body that the front and the side outline share.",
            "Round its edges 0.3.",
            "Inlay the white lines at both ends.",
        ],
        unknown=list(unknown),
    )


end = lambda x, w0, z0, z1: dict(box=[0.16, w0, z1 - z0], at=[x, 0, z0], colour="#f0f0f0")
CREF = [("POSTER", "side steps in three views"), ("FRONT", "seen from the front"), ("BIG", "plan")]
cap(
    "pitch_cap", "Pitch slider cap", 20.0, 17.4, 11.4, PC_front, PC_side,
    [dict(box=[4.2, 1.3, 0.16], at=[s * 7.4, 0, 11.3], colour="#f0f0f0") for s in (-1, 1)] + [end(s * 9.72, 1.6, 4.4, 11.3) for s in (-1, 1)],
    [8.0, 1.6, 6.0], "pitch_fader",
    dict(base_slab_h=q(2.5), base_corner_cut=q(1.0), fin_thickness_top=q(4.4), fin_thickness_mid=q(5.9), top_z=q(84.0, "photo 83.7", 0.2), gap_under_cap=q(1.6), mark=dict(len=ph(4.2, None, 0.4), width=q(1.3))),
    CREF + [("DXPITCH", "close, from the front"), ("DXPITCH2", "close, from the side"), ("FLAT", "white marks"), ("FRONTP", "height")], ["A flat slab with cut corners, a hollow curve on both sides up to an upright fin.", "Stands 1.6 above the cover."],
    dict(kind="slide", axis="y", travel_mm=pub(100, "SPEC", "100 mm pitch sliders")),
)  # fmt: skip
FC_front = half([[10.0, 1.55], [9.75, 15.2], [9.4, 16.3], [8.9, 16.55]])
FC_side = half([[4.225, 1.55], [2.95, 15.0], [2.6, 15.9], [2.1, 16.35], [1.6, 16.55]])
FCM = [dict(box=[3.6, 1.26, 0.16], at=[s * 7.6, 0, 16.45], colour="#f0f0f0") for s in (-1, 1)] + [
    end(s * 9.86, 1.55, 2.2, 15.6) for s in (-1, 1)
]
cap(
    "fader_cap", "Channel fader and crossfader cap", 20.0, 8.45, 16.55, FC_front, FC_side, FCM, [8.0, 1.6, 6.0], "channel_fader",
    dict(top_len=q(19.5), shoulder_depth=q(5.7), shoulder_h=q(15.25), top_flat_depth=q(3.2), mark=dict(on_top=q(3.6), width_foot=q(1.8), width_top=q(1.26)), gap_under_cap=q(1.55)),
    CREF + [("DXXF", "close"), ("DXFRONT", "three caps at an angle"), ("FLAT", "white marks"), ("FRONTP", "height")], ["Upright wedge: flat ends, both long sides lean in, rounded top.", "The crossfader carries the same cap, turned by 90 degrees."],
    dict(kind="slide", axis="y (crossfader: x)", travel_mm=drw(45.1, "TOP", "first to last scale line", 0.5)),
)  # fmt: skip
MC_front = half([[8.65, 1.55], [8.35, 11.5], [8.05, 12.35], [7.6, 12.55]])
MC_side = half([[3.85, 1.55], [2.65, 11.05], [2.3, 11.95], [1.8, 12.4], [1.3, 12.55]])
cap(
    "mix_cap", "Headphone mix slider cap", 17.3, 7.7, 12.55, MC_front, MC_side,
    [dict(box=[3.1, 1.26, 0.16], at=[s * 6.55, 0, 12.45], colour="#f0f0f0") for s in (-1, 1)] + [end(s * 8.5, 1.5, 2.2, 11.8) for s in (-1, 1)],
    [7.0, 1.4, 6.0], "crossfader",
    dict(top_len=q(16.1), shoulder_depth=q(5.3), shoulder_h=q(11.05), gap_under_cap=q(1.55)),
    CREF + [("DXMIX", "close"), ("FLAT", "white marks"), ("HERO", "side look")], ["The fader cap once more, smaller and 4 mm lower."],
    dict(kind="slide", axis="x", travel_mm=drw(30.0, "TOP", "first to last scale line", 0.5)),
)  # fmt: skip
TEE = lambda e: [
    [-12.9 + e, -55.975 + e],
    [-7.1 - e, -55.975 + e],
    [-7.1 - e, -2.66 + e],
    [12.88 - e, -2.66 + e],
    [12.88 - e, 2.12 - e],
    [-7.1 - e, 2.12 - e],
    [-7.1 - e, 55.975 - e],
    [-12.9 + e, 55.975 - e],
]
# TEE: x from 10 mm right of the slot, y from the middle of the slot (262.225); e = how far the outline moves inward
P.part(
    "pitch_frame",
    "Slot frame of the pitch slider with its branch for the 0 % lamp",
    "bezel",
    dict(
        w=q(25.78, "slot frame 5.8 and the branch to x 49.56"),
        d=q(111.95),
        h=est(FLUSH, "flush with the cover on top, depth hidden", 1.0),
    ),
    look=dict(type="bezel"),
    dims=dict(
        frame_w=q(5.8),
        branch_d=g(4.8, "y 259.56 to 263.9 with its rim"),
        slot_w=q(2.8),
        slot_d=q(109.5),
        lamp_window_w=g(5.2),
        lamp_window_d=g(2.2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=TEE(0), holes=[rrect(-10.0, 0, 2.8, 109.5, 0.3), rrect(8.6, -0.265, 5.2, 2.2, 0.3)], h=FLUSH - 0.25),
            dict(xy=TEE(0), holes=[TEE(0.45)], h=0.25, at=[0, 0, FLUSH - 0.25]),
        ],
        base="2 mm below the top face; x from 10 mm right of the slot, y from the middle of the slot",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    material="ABS plastic",
    colour="#111214",
    finish="satin black, finely grained",
    detail=[
        "One T-shaped black piece: a border round the slit, and at the middle a branch to the lamp.",
        "Its outer rim stands 0.25 above the floor of the piece.",
        "Mirrored on the right deck.",
    ],
    refs=[
        ("TOP", "both outlines"),
        ("POSTER", "flush with the cover"),
        ("DXPITCH", "rim, floor and lamp, close"),
        ("DXPITCH2", "slit, close"),
        ("REALTOP", "plan of a real unit"),
    ],
    build=["T-shaped plate with a slit and a small window.", "Add the thin raised rim."],
    unknown=["depth below the cover"],
)
P.part(
    "zero_led",
    "0 % lamp of the pitch slider",
    "led",
    dict(w=g(4.98), d=g(1.95), h=est(0.1, "flush", 0.2)),
    look=dict(type="led", style="rect", light="#ffffff"),
    profile=dict(
        kind="inset",
        inset=[[0, -1.8], [0, 0.02], [0.08, 0.1]],
        w=4.98,
        d=1.95,
        r=0.2,
        base="the top face",
        c="drw",
        src="TOP",
        tol=0.2,
    ),
    material="clear plastic light guide",
    colour="#f2f4f4",
    finish="milky",
    light=dict(colour="#e4eeff", where="whole face, lit when the slider stands at 0 %; off it looks light grey"),
    refs=[("TOP", "outline"), ("DXPITCH", "lit, close"), ("FLAT", "lit"), ("FUNC", "pitch slider: lamp at 0 %")],
    build=["Small bar, flush."],
    unknown=[],
)

# ----------------------------------------------------------------------------------------------- 3h. bleep lever, strip, switches
PADDLE_front = half([[7.55, 0], [7.51, 0.6], [6.83, 10.2], [6.0, 11.4]])
PADDLE_side = half([[3.0, 0], [2.95, 0.8], [2.32, 10.4], [2.0, 11.0], [1.3, 11.4]])
P.part(
    "bleep_lever",
    "BLEEP / REVERSE lever",
    "lever",
    dict(w=q(15.67, "over the side cheeks"), d=q(26.6, "drum, partly below the cover"), h=q(10.85, "upright, top z 83.3", 0.3)),
    look=dict(type="paddle_lever", style="rocker", cap_color="#2d2c2d"),
    dims=dict(
        drum_radius=q(13.3),
        drum_width=q(12.92),
        pivot_below_cover=q(13.85, "z 58.6", 0.3),
        paddle_above_pivot=q(24.7, tol=0.3),
        paddle_width_foot=q(15.1),
        paddle_width_top=q(12.0),
        paddle_thickness_foot=q(5.95),
        paddle_thickness_top=q(4.4, tol=0.3),
        tilt_deg=q(29, "the drawing shows it pushed to BLEEP", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[26.6, 12.92], at=[-6.46, 0, -13.85], axis=[1, 0, 0]),
            dict(cyl=[25.4, 1.2], at=[-7.83, 0, -13.85], axis=[1, 0, 0]),
            dict(cyl=[25.4, 1.2], at=[6.63, 0, -13.85], axis=[1, 0, 0]),
            dict(
                pts=[[x, z - 0.55] for x, z in PADDLE_front],
                d=20,
                within=dict(pts=[[y, z - 0.55] for y, z in PADDLE_side], d=40, turn=90),
            ),
        ],
        base="the top face; the drum turns round an axis along x, 13.85 below it",
        c="drw",
        src="POSTER",
        tol=0.2,
    ),
    material="ABS plastic",
    colour="#2d2c2d",
    finish="satin black",
    detail=["A drum with a flat radial paddle.", "Upright at rest, springs back from BLEEP, stays in REVERSE (manual)."],
    motion=dict(
        kind="tilt",
        axis="x",
        positions_deg=[-29, 0, 29],
        note="to the rear = BLEEP (momentary), middle = off, to the player = REVERSE (stays)",
    ),
    refs=[
        ("POSTER", "drum, cheeks and paddle in three views"),
        ("TOP", "plan"),
        ("DXTAP", "close, real unit"),
        ("FLAT", "upright, from above"),
        ("FRONTP", "height from the front"),
        ("HERO", "side look"),
    ],
    build=[
        "Cylinder along x.",
        "Two thin cheeks.",
        "Paddle from its front and side outline.",
        "Turn all of it round the drum's axis for the other positions.",
    ],
    unknown=[],
)
P.part(
    "bleep_frame",
    "Flush frame of the BLEEP / REVERSE lever",
    "bezel",
    dict(w=q(20.49), d=q(31.0), h=est(FLUSH, "flush, depth hidden", 1.0)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=q(20.49),
        opening_d=q(31.0),
        opening_corner_r=q(0.6, tol=0.3),
        inner_w=q(17.57),
        inner_d=q(27.39),
        top_w=q(19.5),
        top_d=q(30.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 20.49, 31.0, 0.6), holes=[rrect(0, 0, 17.57, 27.39, 0.6)], h=FLUSH - 0.25),
            dict(xy=rrect(0, 0, 19.5, 30.0, 0.5), holes=[rrect(0, 0, 17.57, 27.39, 0.6)], h=0.25, at=[0, 0, FLUSH - 0.25]),
        ],
        base="2 mm below the top face",
        c="drw",
        src="POSTER",
        tol=0.15,
    ),
    material="ABS plastic",
    colour=FRAME,
    finish="black, flat face finely grained",
    refs=[("POSTER", "both outlines, flush"), ("TOP", "plan"), ("DXTAP", "close, real unit"), ("FLAT", "dark line round it")],
    build=["Flat frame with a stepped outer edge."],
    unknown=["depth below the cover"],
)
P.part(
    "strip_bezel",
    "Bezel of the touch strip",
    "bezel",
    dict(w=q(99.5), d=q(17.97), h=q(2.08, "0.08 above the cover, 2 below it", 0.8)),
    look=dict(type="bezel"),
    dims=dict(
        opening_w=q(99.5),
        opening_d=q(17.97),
        opening_corner_r=q(0.6, tol=0.3),
        ridge_w=q(96.63),
        ridge_d=q(14.95),
        window_w=q(90.27),
        window_d=q(9.01),
        window_below_cover=q(0.45),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 2.0], [1.44, 2.08]], w=99.5, d=17.97, r=0.6),
            dict(inset=[[3.18, -1], [3.18, 1.55], [0, 2.08], [0, 3.0]], w=96.63, d=15.3, r=0.4, cut=True),
        ],
        base="2 mm below the top face",
        c="drw",
        src="POSTER",
        tol=0.15,
    ),
    material="ABS plastic, painted",
    colour="#cfd1cd",
    finish="cream silver, satin",
    detail=[
        "Four faces slope inward to the sunk strip; with light from the rear the front face is dark and the others bright.",
        "The hidden holder behind it is the spare PT1104504.",
    ],
    refs=[
        ("POSTER", "ridge and window heights in three views"),
        ("TOP", "four outlines"),
        ("DXSTRIP", "close, real unit"),
        ("FLAT", "colour"),
    ],
    build=["Rounded box, inner faces sloping to the window."],
    unknown=["depth below the cover"],
)
P.part(
    "strip_sensor",
    "Touch strip (STRIP SEARCH)",
    "strip",
    dict(w=q(90.27), d=q(9.01), h=est(0.3, "film on a sensor", 0.2)),
    look=dict(type="touch_strip", cap_color="#3b3c3d"),
    dims=dict(below_cover=q(0.45)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[90.6, 9.4, 0.3], r=0.2, at=[0, 0, -0.75])],
        base="the top face; the film lies 0.45 below it",
        c="drw",
        src="POSTER",
        tol=0.15,
    ),
    material="plastic film on a force sensor",
    colour="#3b3c3d",
    finish="matt dark grey",
    refs=[("POSTER", "level of the strip"), ("TOP", "outline"), ("DXSTRIP", "close, real unit"), ("FLAT", "colour")],
    build=["Flat strip 0.45 below the cover."],
    unknown=[],
)
P.part(
    "pin_top",
    "Slide switch pin on the mixer",
    "switch",
    dict(w=q(5.2, tol=0.2), d=q(5.2, tol=0.2), h=q(6.45, "tops z 78.8 and 79.0", 0.3)),
    look=dict(type="switch", style="slide metal round pin", cap_color="#c9ccce"),
    dims=dict(dia=q(5.2, tol=0.2), slot_w=g(10.0), slot_d=g(6.0), throw_mm=g(4.15, "two drawn centres 377.93 and 382.08")),
    profile=dict(
        kind="revolve", rz=[[2.6, -3.0], [2.6, 6.25], [2.4, 6.45]], base="the top face", c="drw", src="POSTER", tol=0.25
    ),
    material="turned aluminium",
    colour="#c9ccce",
    finish="bright, fine turning rings on the end face, sharp edge",
    motion=dict(kind="slide", axis="x", travel_mm=g(4.15)),
    refs=[
        ("POSTER", "height in two views"),
        ("BIG", "slot and both positions"),
        ("DXMIX", "both pins, close"),
        ("FLAT", "round bright pin"),
        ("HIGH", "side look"),
    ],
    build=["Cylinder with a soft edge."],
    unknown=["exact shape of the top"],
)
P.part(
    "pin_front",
    "Slide switch pin on the front",
    "switch",
    dict(
        w=photo(5.7, "DXMT", "face of the pin, 345 px of 60.2 px/mm; the front drawing has 6.0", 0.2),
        hgt=photo(5.7, "DXMT", None, 0.2),
        h=q(4.15, "end face y 382.54", 0.3),
    ),
    look=dict(type="switch", style="slide metal round pin", cap_color="#c9ccce"),
    dims=dict(slot_w=f(11.49), slot_hgt=f(7.5), throw_mm=f(4.0)),
    profile=dict(
        kind="revolve", rz=[[2.85, -3.0], [2.85, 3.95], [2.65, 4.15]], base="the front panel", c="drw", src="POSTER", tol=0.4
    ),
    material="turned aluminium",
    colour="#c9ccce",
    finish="bright, fine turning rings on the end face, sharp edge",
    detail=["Behind the slot lies a black grained slider that moves with the pin; it fills the slot."],
    motion=dict(kind="slide", axis="x", travel_mm=f(4.0)),
    refs=[
        ("FRONT", "slot and pin"),
        ("DXMT", "straight on"),
        ("DXFS", "straight on"),
        ("DXFRONT", "side look"),
        ("POSTER", "how far it stands out"),
    ],
    build=["Cylinder with a soft edge."],
    unknown=["exact shape of the tip"],
)
# ------------------------------------------------------------------------------------------------------------------- 3i. meters
P.part(
    "meter_plate",
    "Black window plate of the meters and lamps",
    "panel",
    dict(w=g(42.5), d=g(99.95), h=est(1.5, "flush window, thickness hidden", 0.6)),
    look=dict(type="panel"),
    dims=dict(
        opening_w=g(42.7),
        opening_d=g(100.15),
        opening_corner_r=g(1.1, tol=0.3),
        corner_r=g(1.0, tol=0.3),
        pin_slot=dict(w=g(10.0), d=g(6.0)),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(inset=[[0, 0], [0, 0.75], [0.7, 1.45]], w=42.5, d=99.95, r=1.0),
            dict(xy=rrect(-0.2, -32.32, 10.05, 6.1, 3.04), h=4.0, at=[0, 0, -1], cut=True),
        ]
        + [dict(xy=rrect(x, 4.65, 5.0, 57.6, 0.05), h=4.0, at=[0, 0, -1], cut=True) for x in (-11.8, 12.25)],
        base="1.5 below the top face",
        c="drw",
        src="TOP",
        tol=0.25,
    ),
    material="acrylic, printed from behind",
    colour="#08090b",
    finish="gloss black, slightly see-through over the meters",
    detail=[
        "Flush with the mixer cover, seen by its fine bright edge.",
        "Carries the lamps, both meters, the METER MODE slot and its words.",
    ],
    refs=[
        ("TOP", "outline"),
        ("DXMIX", "edge and printing, close"),
        ("DXMETER", "with both meters lit"),
        ("COVERP", "opening in the bare cover"),
    ],
    build=["Flat plate, edge bevelled 0.15."],
    unknown=["thickness"],
)
P.part(
    "meter_leds",
    "Level meters, two rows of 20",
    "led",
    dict(w=rt(29.05, "outer edges of both rows"), d=rt(57.6), h=est(0.0, "flush with the window plate", 0.1)),
    look=dict(type="led_meter", style="segments"),
    dims=dict(
        segment_w=rt(5.0, None, 0.2),
        segment_d=photo(2.4, "DXMETER2", "bright part of a segment against the pitch", 0.2),
        pitch=rt(2.88, "57.6 over 20 segments", 0.03),
        rows=2,
        segments=20,
        leds_below_window_top=est(0.25, "just under the smoked window", 0.2),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[4.95, 57.5, 0.12], at=[x, 0, -0.2], colour="#1c1a1b", alpha=0.25) for x in (-12.02, 12.03)]
        + [dict(box=[5.6, 58.4, 0.2], at=[x, 0, -1.4], colour="#0b0b0c") for x in (-12.02, 12.03)],
        base="the top face",
        c="photo",
        src="REALTOP",
        tol=0.4,
    ),
    material="LEDs behind the window",
    colour="#0a0a0c",
    finish="dark when off",
    light=dict(colour="#f3222d", where="the 16 lower segments red, the 4 upper ones cool white; off all look dark grey"),
    refs=[
        ("DXMETER2", "lit, close: four white, then red"),
        ("DXMETER", "both rows lit"),
        ("REALTOP", "off: two lighter grey strips; size and place"),
        ("FLAT", "early print with slightly larger rows"),
        ("TOP", "place; the drawing has 21 segments, the pictures 20"),
    ],
    build=["40 small bars just under the window."],
    unknown=[],
)
P.part(
    "bpm_window",
    "BPM meter window",
    "lens",
    dict(w=ph(67.8, None, 0.3), d=ph(5.0, None, 0.3), h=est(0.02, "flush", 0.05)),
    look=dict(type="display", style="segment"),
    dims=dict(
        opening_w=ph(67.8),
        opening_d=ph(5.0),
        segments=11,
        segment_w=ph(4.9, None, 0.3),
        segment_d=ph(2.0, None, 0.3),
        pitch=ph(6.0, None, 0.05),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[67.8, 5.0, 1.5], r=0.3, at=[0, 0, -1.48])],
        base="the top face",
        c="photo",
        src="FLAT",
        tol=0.3,
    ),
    material="dark red clear plastic",
    colour="#1a0d10",
    finish="gloss, slightly see-through",
    light=dict(
        colour="#ff2a34", where="11 bars; the middle one is cool white, the others red; off dark red, the middle one cream"
    ),
    refs=[
        ("DXBPM", "lit, close"),
        ("DXBROWSE", "middle bar lit"),
        ("FLAT", "window and bars"),
        ("TOP", "place"),
        ("FUNC", "BPM meter with a white middle lamp"),
    ],
    build=["Flat window.", "11 bars just below it."],
    unknown=[],
)
P.part(
    "led_small",
    "Small round lamp in the window plate, red",
    "led",
    dict(dia=g(2.84), h=est(0.05, "flush with the window", 0.1)),
    look=dict(type="led", style="round", light=RED),
    profile=dict(kind="revolve", rz=[[1.42, -1.0], [1.42, 0.03], [1.3, 0.05]], base="the top face", c="drw", src="TOP", tol=0.2),
    material="clear plastic",
    colour="#d9262e",
    finish="milky",
    light=dict(colour=RED, where="whole face, red; off it is a slightly lighter grey disc in the black window"),
    refs=[("TOP", "five circles"), ("DXMIX", "POWER and USB lit, close"), ("FLAT", "colours")],
    build=["Flush disc."],
    unknown=[],
)
P.part(
    "led_small_white",
    "Small round lamp in the window plate, bluish white (POWER)",
    "led",
    dict(dia=g(2.84), h=est(0.05, "flush with the window", 0.1)),
    look=dict(type="led", style="round", light="#dfe9ff"),
    profile=dict(kind="revolve", rz=[[1.42, -1.0], [1.42, 0.03], [1.3, 0.05]], base="the top face", c="drw", src="TOP", tol=0.2),
    material="clear plastic",
    colour="#dfe9ff",
    finish="milky",
    light=dict(colour="#dfe9ff", where="whole face, bluish white; off it is a slightly lighter grey disc in the black window"),
    refs=[("TOP", "five circles"), ("DXMIX", "POWER and USB lit, close"), ("FLAT", "colours")],
    build=["Flush disc."],
    unknown=[],
)

# ================================================================================================ SECOND HALF: 3j to 7
# --------------------------------------------------------------------------------------------- 3j. what lies in and under the slots
P.part(
    "mix_frame",
    "Flush frame of the headphone mix slider",
    "bezel",
    dict(w=g(40.49), d=g(5.59), h=est(FLUSH, "flush with the cover on top, depth hidden", 1.0)),
    look=dict(type="bezel"),
    dims=dict(opening_w=g(40.49), opening_d=g(5.59), rim_inner_w=g(39.49), rim_inner_d=g(4.62), slot_w=g(37.47), slot_d=g(2.71)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 40.49, 5.59, 0.4), holes=[rrect(0, 0, 37.47, 2.71, 0.3)], h=FLUSH - 0.25),
            dict(xy=rrect(0, 0, 40.49, 5.59, 0.4), holes=[rrect(0, 0, 39.49, 4.62, 0.3)], h=0.25, at=[0, 0, FLUSH - 0.25]),
        ],
        c="drw",
        src="TOP",
        tol=0.2,
        base="2 mm below the top face",
    ),
    material="ABS plastic",
    colour="#111214",
    finish="satin black",
    detail=["Black border with a thin raised rim round the slit, like the frame of the pitch slider."],
    refs=[("TOP", "three outlines"), ("DXMIX", "rim and slit, close"), ("COVERP", "opening in the bare cover")],
    build=["Flat frame with a slit.", "Add the thin raised rim."],
    unknown=["depth below the cover"],
)


def shield(id, name, w, d, refs, detail):
    P.part(
        id,
        name,
        "plate",
        dict(w=est(w, "wider than the slot", 3), d=est(d, "longer than the slot", 5), h=est(0.5, "thin sheet", 0.3)),
        look=dict(type="plate"),
        material="black plastic film",
        colour="#0b0b0c",
        finish="matt black, finely grained",
        detail=detail,
        mount="under the panel, moves with the lever",
        refs=refs,
        build=["Thin black sheet below the slot, so that nobody looks into the case."],
        unknown=["size and depth: only its middle is seen through the slot"],
    )


shield(
    "shield_fader",
    "Dark inside of the slider slots",
    11.0,
    66.0,
    [("DXXF", "black in the slot of the crossfader"), ("DXMOD", "slider modules taken out"), ("DXOPEN", "modules in place")],
    ["What is seen through a slider slot is black: the metal slider module lies about 4 mm deeper."],
)
shield(
    "shield_pitch",
    "Dark inside of the pitch slider slot",
    11.0,
    118.0,
    [("DXPITCH2", "slit, close"), ("DXPITCH", "slit, close")],
    ["The slit of the pitch slider looks black."],
)
shield(
    "shield_pin",
    "Grained black slide behind a switch pin",
    18.0,
    9.0,
    [
        ("DXMT", "straight look into the slot"),
        ("DXFS", "straight look into the slot"),
        ("DXMIX", "top switches: grained black slide round the pin"),
    ],
    ["Moves with the pin and always fills the slot; its face is coarse and grained like foam or sandpaper."],
)
P.part(
    "mixer_frame",
    "Steel frame under the mixer cover",
    "panel",
    dict(w=est(150.0, "inside width of the middle part", 6), d=est(360.0, "between the flanges", 8), h=est(1.2, "sheet", 0.4)),
    look=dict(type="panel"),
    material="folded sheet steel",
    colour="#141516",
    finish="black, grained paint",
    detail=[
        "Holds the two boards, the three slider modules and the lamps' light guide. Seen only with the mixer cover taken off (four screws on top, two in each flange)."
    ],
    mount="screwed to the tray",
    refs=[("DXOPEN", "seen from above with the cover off"), ("DXMOD", "slider modules beside it")],
    build=["Plain sheet; only needed for an opened model."],
    unknown=["size, bends and openings (one angled picture)"],
)

# ------------------------------------------------------------------------------------------------------------------ 3k. sockets
hexagon = lambda flats: [
    [flats / math.sqrt(3) * math.sin(math.radians(60 * i)), -flats / math.sqrt(3) * math.cos(math.radians(60 * i))]
    for i in range(6)
]
JR = [[7.75, 0], [7.75, 1.5], [6.235, 2.96]]
P.part(
    "jack_635",
    "6.35 mm jack socket",
    "socket",
    dict(dia=q(15.5, "round collar"), h=q(5.0, "face of the nut", 0.2)),
    look=dict(type="socket", style="jack_635"),
    dims=dict(
        collar_h=q(1.5),
        collar_top_dia=q(12.47),
        nut_across_flats=q(10.82),
        nut_from=q(2.96),
        bore_dia=q(5.98, tol=0.3),
        opening_dia=est(12.0, "hidden under the collar", 1),
    ),
    profile=dict(
        kind="solids",
        rz=JR + [[6.235, 5.0]],
        solids=[
            dict(rz=[[0.02, 0]] + JR + [[0.02, 2.96]]),
            dict(xy=hexagon(10.82), h=2.05, at=[0, 0, 2.95], round=0.25),
            dict(cyl=[11.8, 13.0], at=[0, 0, -13.0]),
            dict(cyl=[6.4, 17.0], at=[0, 0, -11.5], cut=True),
        ],
        c="drw",
        src="POSTER",
        tol=0.2,
        base="the front panel",
    ),
    material="plastic collar and plastic nut",
    colour="#0f1011",
    finish="black, satin",
    detail=[
        "Round collar with a slope, then a hexagon nut with a corner up and a corner down.",
        "Used twice: MIC INPUT and headphones.",
    ],
    mount="nut from outside on the threaded socket",
    refs=[
        ("POSTER", "steps in the view from the front right"),
        ("FRONT", "circles and nut"),
        ("FRONTP", "look"),
        ("RFRONTL", "real unit, MIC"),
        ("RFRONTR", "real unit, headphones"),
    ],
    build=["Revolve the collar.", "Add the hexagon 2 mm thick.", "Drill the bore 11 mm deep."],
    unknown=["contacts inside"],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=q(7.04), h=q(1.9, "face above the panel", 0.2)),
    look=dict(type="socket", style="jack_35"),
    dims=dict(opening_dia=q(8.0), face_dia=q(6.67), bore_dia=q(3.97)),
    profile=dict(
        kind="solids",
        rz=[[3.52, 0], [3.52, 1.75], [3.335, 1.9], [1.985, 1.9]],
        solids=[
            dict(rz=[[0.02, -10], [3.52, -10], [3.52, 1.75], [3.335, 1.9], [0.02, 1.9]]),
            dict(cyl=[3.97, 11.0], at=[0, 0, -8.5], cut=True),
        ],
        c="drw",
        src="POSTER",
        tol=0.2,
        base="the front panel",
    ),
    material="plastic",
    colour="#101112",
    finish="black, satin",
    detail=["Plain round barrel in an 8 mm hole, no nut."],
    mount="sits on the headphone board behind the panel",
    refs=[
        ("POSTER", "rings in the view from the front right"),
        ("FRONT", "circles"),
        ("RFRONTR", "real unit"),
        ("FRONTP", "look"),
    ],
    build=["Revolve the barrel.", "Drill the bore."],
    unknown=["contacts inside"],
)
GOLD = "#c9a13b"
P.part(
    "rca",
    "RCA socket, gold, with a coloured ring inside",
    "socket",
    dict(dia=q(11.9, "flange at the wall; the rear drawing has 12.4", 0.4), h=q(7.8, "front sockets", 0.2)),
    look=dict(type="socket", style="rca_white"),
    dims=dict(
        barrel_dia=q(8.35),
        barrel_end=q(7.2),
        mouth_dia=q(6.3),
        insert_dia=r_(5.0),
        centre_hole_dia=q(3.5, "4.0 in the rear drawing", 0.4),
        opening_dia=est(10.6, "hidden under the flange", 1),
    ),
    profile=dict(
        kind="solids",
        rz=[[5.95, 0], [5.55, 0.33], [5.55, 0.9], [4.175, 1.2], [4.175, 7.2], [3.55, 7.8], [3.15, 7.8]],
        solids=[
            dict(rz=[[1.85, 0.5], [3.12, 0.5], [3.12, 7.35], [2.95, 7.5], [1.85, 7.5], [1.85, 0.5]], colour="#eeeeea"),
            dict(
                rz=[
                    [3.15, 0],
                    [5.95, 0],
                    [5.55, 0.33],
                    [5.55, 0.9],
                    [4.175, 1.2],
                    [4.175, 7.2],
                    [3.55, 7.8],
                    [3.15, 7.8],
                    [3.15, 0],
                ],
                colour=GOLD,
                metal=True,
            ),
            dict(cyl=[3.6, 0.5], colour="#0a0a0a"),
        ],
        c="drw",
        src="POSTER",
        tol=0.25,
        base="the panel",
    ),
    material="brass, gold plated; plastic insert",
    colour="#eeeeea",
    finish="polished gold; the insert is white (left) or red (right)",
    detail=[
        "Only the plastic ring in the mouth is coloured; the whole outside is gold.",
        "colour is the colour of the insert (first solid); red sockets use #d3202a.",
        "Six pieces: two on the front, four on the rear.",
    ],
    mount="on a board behind the panel, one black screw between the rear ones",
    refs=[
        ("DXREAR", "four of them on a real unit, close"),
        ("POSTER", "steps of the front pair"),
        ("REAR", "circles of the rear ones"),
        ("RFRONTL", "front pair of a real unit"),
        ("REARP", "straight on"),
    ],
    build=["Revolve flange and barrel in gold.", "Set the coloured ring into its mouth, 0.3 below the rim."],
    unknown=["contact inside the hole"],
)
XR = [[8.225, -3.0], [11.0, -3.0], [11.0, 0], [11.25, 0.3], [11.25, 2.2], [10.6, 2.9], [9.0, 2.9], [8.225, 2.3], [8.225, -3.0]]
P.part(
    "xlr_male",
    "XLR socket, male, three pins",
    "socket",
    dict(
        dia=photo(22.5, "DXXLR", "outer ring straight on; the rear drawing has 21.95", 0.4),
        h=est(2.9, "ring stands out of the panel; read on the angled picture", 0.6),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        opening_dia=photo(24.0, "DXXLR", "hole in the panel", 0.4),
        bore_dia=photo(16.45, "DXXLR", None, 0.3),
        pin_dia=photo(2.4, "DXXLR", "cable standard 2.4", 0.2),
        pin_places="+-4.5 beside the middle, the third 4.5 below it",
        ear_screws_at=photo(10.1, "DXXLR", "to the right above and to the left below, seen from outside", 0.3),
    ),
    profile=dict(
        kind="solids",
        rz=XR[1:-1],
        solids=[
            dict(rz=XR),
            dict(box=[4.2, 2.4, 4.0], at=[0, -9.1, 0.0], cut=True),
            dict(rz=[[0.02, -15.5], [8.3, -15.5], [8.3, -3.0], [8.225, -3.0], [8.225, -14.5], [0.02, -14.5]]),
            dict(pts=[[-13.6, -1.6], [13.6, -1.6], [13.6, -1.55], [13.6, -1.0], [-13.6, -1.0]], d=26.0, at=[0, 0, -0.4]),
            dict(cyl=[16.45, 3.0], at=[0, 0, -3.0], cut=True),
        ]
        + [
            dict(cyl=[2.4, 13.0], at=[x, y, -14.5], bevel=0.8, colour=GOLD, metal=True)
            for x, y in ((-4.5, 0), (4.5, 0), (0, 4.5))
        ],
        c="photo",
        src="DXXLR",
        tol=0.4,
        base="the rear panel; the bore is 14.5 deep (usual cup, est)",
    ),
    material="black plastic, gold pins",
    colour="#121314",
    finish="black, satin",
    detail=[
        "Round black ring with a key notch at the top of the bore.",
        "Two black Phillips screws hold each socket, one above on one side, one below on the other.",
    ],
    mount="from behind, two screws",
    refs=[
        ("DXXLR", "both sockets straight on"),
        ("DXREAR", "how far the ring stands out"),
        ("REAR", "circles"),
        ("REARP", "straight on"),
    ],
    build=["Revolve the ring.", "Cut the notch.", "Set three pins 1.5 below the panel's face."],
    unknown=["depth of the cup", "ring height to better than 0.6"],
)
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(12.04, "DXUSB", None, 0.15),
        hgt=photo(10.81, "DXUSB", None, 0.15),
        h=est(0.05, "its face lies about 1 behind the panel's face", 0.3),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=photo(13.55, "DXUSB", None, 0.15),
        opening_hgt=photo(12.3, "DXUSB", None, 0.15),
        mouth_w=photo(9.25, "DXUSB", None, 0.15),
        mouth_hgt=photo(8.66, "DXUSB", None, 0.15),
        corner_cut=photo(1.9, "DXUSB", "both upper corners of the mouth", 0.2),
        tongue_w=photo(5.9, "DXUSB", None, 0.15),
        tongue_hgt=photo(3.71, "DXUSB", None, 0.15),
        recess=est(1.0, "shadow round the shell", 0.6),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 12.04, 10.81, 0.35), h=13.0, at=[0, 0, -14.0], colour="#a9a79f", metal=True),
            dict(
                xy=[
                    [-2.75, -4.33],
                    [2.75, -4.33],
                    [4.63, -2.4],
                    [4.63, 4.0],
                    [4.2, 4.33],
                    [-4.2, 4.33],
                    [-4.63, 4.0],
                    [-4.63, -2.4],
                ],
                h=12.0,
                at=[0, 0, -12.6],
                cut=True,
            ),
            dict(box=[5.9, 3.71, 9.0], at=[0, 0, -12.6], bevel=0.5, colour="#5d6470"),
        ],
        c="photo",
        src="DXUSB",
        tol=0.2,
        base="the rear panel's face; the shell begins 1 mm behind it",
    ),
    material="nickel plated steel shell, plastic tongue",
    colour="#a9a79f",
    finish="shiny nickel, black inside, blue-grey tongue",
    detail=["Bright shell inside a slightly larger opening with round corners.", "Mouth with both upper corners cut."],
    mount="on the board behind the panel",
    standard="USB type B receptacle",
    refs=[("DXUSB", "straight on, 91 px/mm"), ("REAR", "place"), ("REARP", "look")],
    build=["Box shell with its mouth cut in.", "Tongue in the middle.", "Set its face 1 mm behind the panel."],
    unknown=["how far it lies back (est 1)"],
)
IEC = [
    [-15.0, -11.26],
    [15.0, -11.26],
    [23.0, -4.9],
    [24.6, -3.0],
    [24.99, -1.2],
    [24.99, 1.2],
    [24.6, 3.0],
    [23.0, 4.9],
    [15.0, 11.26],
    [-15.0, 11.26],
    [-23.0, 4.9],
    [-24.6, 3.0],
    [-24.99, 1.2],
    [-24.99, -1.2],
    [-24.6, -3.0],
    [-23.0, -4.9],
]
MOUTH = [[-13.0, -9.25], [13.0, -9.25], [13.0, 4.2], [8.2, 9.25], [-8.2, 9.25], [-13.0, 4.2]]
P.part(
    "iec_inlet",
    "Mains inlet",
    "socket",
    dict(w=r_(49.98, "over both ears"), hgt=r_(22.53), h=est(2.6, "flange on the panel", 0.6)),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        body_w=r_(30.01),
        mouth_w=r_(26.0),
        mouth_hgt=r_(18.51),
        corner_cut=r_(4.9, "both lower corners", 0.4),
        blades=dict(w=r_(2.0), hgt=r_(4.0), at="+-7.0 beside the middle, 2.25 above it; earth in the middle, 2.25 below it"),
        screw_apart=r_(40.0),
        opening_w=est(27.0, "hidden", 1),
        opening_hgt=est(19.6, "hidden", 1),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=IEC, h=2.6, round=0.4),
            dict(xy=[[x * 1.03, y * 1.03] for x, y in MOUTH], h=16.0, at=[0, 0, -16.0]),
            dict(xy=MOUTH, h=18.0, at=[0, 0, -14.5], cut=True),
            dict(cyl=[3.4, 6], at=[-20.0, 0, -2], cut=True),
            dict(cyl=[3.4, 6], at=[20.0, 0, -2], cut=True),
        ]
        + [
            dict(box=[2.0, 4.0, 14.0], at=[x, y, -14.5], bevel=0.5, colour="#c3c5c7", metal=True)
            for x, y in ((-7.0, -2.25), (7.0, -2.25), (0, 2.25))
        ],
        c="drw",
        src="REAR",
        tol=0.3,
        base="the rear panel",
    ),
    material="black plastic, nickel plated blades",
    colour="#111213",
    finish="satin black",
    detail=["Three-pin inlet of the usual computer type with an ear and a screw on each side."],
    mount="two screws through the ears",
    standard="IEC 60320 C14",
    refs=[
        ("REAR", "outline, mouth, blades and screws"),
        ("REARP", "look"),
        ("BACKP", "second picture"),
        ("DXBACK", "on a real unit"),
    ],
    build=["Flange outline 2.6 thick.", "Cut the mouth 14.5 deep.", "Three blades."],
    unknown=["thickness of the flange"],
)
P.part(
    "screw_iec",
    "Screw of the mains inlet",
    "screw",
    dict(dia=r_(6.3), h=est(1.4, "flat to pan head M3", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        rz=[[3.15, 0], [3.1, 0.6], [2.5, 1.2], [1.6, 1.4]],
        solids=[
            dict(rz=[[3.15, 0], [3.1, 0.6], [2.5, 1.2], [1.6, 1.4]]),
            dict(box=[0.8, 3.4, 2.0], at=[0, 0, 0.5], cut=True),
            dict(box=[3.4, 0.8, 2.0], at=[0, 0, 0.5], cut=True),
        ],
        c="drw",
        src="REAR",
        tol=0.4,
        base="the inlet's flange",
    ),
    material="steel",
    colour="#17181a",
    finish="black",
    refs=[("REAR", "circles and cross"), ("REARP", "look"), ("BACKP", "second picture")],
    build=["Revolve the head.", "Cut the cross."],
    unknown=["head height", "colour on a real unit (black on the launch picture)"],
)
SIGN = [
    [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]
    for r, L in ((4.245, range(38, 323, 5)), (3.12, range(322, 37, -5)))
    for a in L
]
P.part(
    "power_key",
    "Power key",
    "button",
    dict(dia=photo(14.3, "DXPOW", None, 0.2), h=est(2.2, "out: about level with its ring", 0.8)),
    look=dict(type="button", style="round metal_ring", cap_color="#a7a9ab"),
    dims=dict(
        chamfer_from_dia=photo(13.3, "DXPOW", None, 0.2),
        sign=dict(
            arc_outer_dia=photo(8.49, "DXPOW", None, 0.2),
            arc_inner_dia=photo(6.24, "DXPOW", None, 0.2),
            gap_deg=photo(75, "DXPOW", "open at the top", 6),
            bar_w=photo(1.3, "DXPOW", None, 0.15),
            bar_from="0.0 to 4.5 above the middle",
        ),
    ),
    profile=dict(
        kind="solids",
        rz=[[7.15, -6], [7.15, 1.7], [6.65, 2.2], [0.02, 2.2]],
        solids=[
            dict(rz=[[0.02, -6], [7.15, -6], [7.15, 1.7], [6.65, 2.2], [0.02, 2.2]]),
            dict(xy=SIGN, h=2.0, at=[0, 0, 1.7], cut=True),
            dict(xy=rrect(0, -2.28, 1.3, 4.5, 0.6), h=2.0, at=[0, 0, 1.7], cut=True),
        ],
        c="photo",
        src="DXPOW",
        tol=0.2,
        base="the rear panel",
    ),
    material="stainless steel",
    colour="#a7a9ab",
    finish="turned face with fine rings that shine as a double fan",
    detail=["The power sign is sunk into the metal, dark inside, not lit."],
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching push switch: in = on", 1)),
    mount="latching switch, held from behind",
    refs=[("DXPOW", "straight on, 23.4 px/mm"), ("REAR", "place"), ("REARP", "look"), ("DXBACK", "from behind")],
    build=["Cylinder with a 0.5 chamfer.", "Sink the sign 0.5 deep."],
    unknown=["height in both positions"],
)
P.part(
    "power_ring",
    "Black ring round the power key",
    "ring",
    dict(dia=photo(17.87, "DXPOW", None, 0.2), h=est(2.0, "rounded ring, a little above the panel", 0.6)),
    look=dict(type="ring"),
    dims=dict(opening_dia=photo(17.87, "DXPOW", None, 0.2), inner_dia=photo(14.7, "DXPOW", None, 0.2)),
    profile=dict(
        kind="revolve",
        rz=[[7.35, -5.0], [8.6, -5.0], [8.6, 0], [8.93, 0], [8.93, 0.9], [8.5, 1.7], [7.9, 2.0], [7.35, 1.6], [7.35, -5.0]],
        base="the rear panel",
        c="photo",
        src="DXPOW",
        tol=0.3,
    ),
    material="plastic",
    colour="#101112",
    finish="satin black, round edge",
    refs=[("DXPOW", "straight on"), ("REAR", "circle"), ("REARP", "look")],
    build=["Revolve the ring."],
    unknown=["height"],
)
P.part(
    "fan",
    "Fan behind the vents",
    "other",
    dict(w=pub(40.0, "FAN", "spare part text: DC fan 40 x 40 x 20 mm"), hgt=pub(40.0, "FAN"), h=pub(20.0, "FAN")),
    look=dict(type="other"),
    dims=dict(
        hub_dia=photo(22.0, "DXPOW", "white label seen through the slots", 1.0),
        green_band=dict(z0=photo(33.0, "DXPOW", None, 0.6), z1=photo(35.3, "DXPOW", None, 0.6)),
        screw_apart=photo(32.0, "DXPOW", None, 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=rrect(0, 0, 40, 40, 2.5),
                holes=[circle(0, 0, 37.5, 48)] + [circle(sx * 16, sy * 16, 4.3, 16) for sx in (-1, 1) for sy in (-1, 1)],
                h=20.0,
            ),
            dict(cyl=[23.0, 18.5], at=[0, 0, 1.0]),
            dict(cyl=[22.0, 0.1], at=[0, 0, 19.5], colour="#e9ebe8"),
            dict(box=[21.4, 2.3, 0.1], at=[0, -3.1, 19.6], colour="#1f9a4c"),
        ]
        + [
            dict(
                box=[1.6, 8.5, 9.0],
                at=[round(14.6 * math.sin(math.radians(a)), 3), round(-14.6 * math.cos(math.radians(a)), 3), 6.0],
                turn=a,
            )
            for a in range(0, 360, 51)
        ],
        c="photo",
        src="DXPOW",
        tol=0.6,
        base="its inner side; its outer side lies against the rear panel",
    ),
    material="plastic",
    colour="#0d0e0f",
    finish="black; round label white with a green band",
    detail=[
        "Only parts of the hub label show through the six slots: white disc with a green band above its middle; the fan maker's words stay blank."
    ],
    mount="four screws from outside",
    refs=[
        ("DXPOW", "label and frame behind the slots"),
        ("REAR", "places of the vents"),
        ("FAN", "spare part: 40 x 40 x 20 mm, 12 V"),
    ],
    build=["Square frame with a round opening.", "Hub with its label, seven simple blades."],
    unknown=["number of blades"],
)

# ---------------------------------------------------------------------------------------------------- 3l. laptop stand (supplied, taken off)
STANDREF = [
    ("DXBACK", "mounted on a real unit, from behind"),
    ("SPEC", "weight with the stand"),
    ("BLADEP", "spare part pictures"),
]
P.part(
    "stand_holder",
    "Laptop stand: holder on the rear edge of the mixer",
    "other",
    dict(
        w=est(182.0, "scaled on the mixer cover (159 wide) in the angled picture", 20),
        d=est(26.0, "scaled", 6),
        h=est(44.0, "scaled", 8),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[182, 20, 18], r=4, at=[0, 3, 26], round=3),
            dict(box=[132, 9, 20], r=3, at=[0, -4, 10], round=2),
            dict(box=[82, 9, 14], r=3, at=[0, -4, 0], round=2),
        ],
        c="est",
        src=None,
        tol=10,
        base="lower edge of its name plate",
    ),
    material="metal",
    colour="#0c0d0e",
    finish="gloss black, rounded edges",
    detail=[
        "Long rounded bar with a stepped lip that hangs down over the rear flange; the lip carries the maker's name (blank zone).",
        "A knurled thumb screw at each end clamps a blade.",
    ],
    mount="two brackets under the mixer",
    refs=[("HOLDERP", "spare TWMT1104410502 from the front")] + STANDREF[:2],
    build=["Rounded bar.", "Two steps below it."],
    unknown=["all sizes (no picture with a scale)"],
)
P.part(
    "stand_blade",
    "Laptop stand: blade with a rubber pad",
    "other",
    dict(
        w=est(45.0, "scaled on the pictures", 6),
        d=est(290.0, "scaled on the pictures", 30),
        h=est(4.6, "3 mm sheet and a 1.5 mm pad", 1.0),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 45, 290, 9), h=3.0),
            dict(xy=rrect(0, -8, 31, 262, 15), h=1.6, at=[0, 0, 3.0], colour="#2b2c2e"),
        ],
        c="est",
        src=None,
        tol=20,
        base="its underside",
    ),
    material="powder coated sheet metal, rubber pad",
    colour="#141517",
    finish="fine black powder coat, dark grey pad with round ends",
    detail=["Two pieces, spreading outward behind the unit."],
    mount="slides into the holder, one thumb screw",
    refs=[("BLADEP", "spare TWMT112023302"), ("DXBACK", "both blades mounted"), ("SPEC", "weight with the stand")],
    build=["Flat bar with rounded corners.", "Pad 1.6 thick with round ends."],
    unknown=["length and width (no picture with a scale)"],
)
P.part(
    "stand_screw",
    "Laptop stand: thumb screw",
    "screw",
    dict(dia=est(12.0, "scaled on the holder", 2), h=est(8.0, "scaled", 2)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        rz=[[2.0, -12], [2.0, 0], [6.0, 0], [6.0, 7.6], [5.6, 8.0]],
        solids=[dict(rz=[[0.02, -12], [1.6, -12], [2.0, -11], [2.0, 0], [6.0, 0], [6.0, 7.6], [5.6, 8.0], [0.02, 8.0]])]
        + [
            dict(
                cyl=[0.9, 9],
                at=[round(6.15 * math.cos(math.radians(a)), 3), round(6.15 * math.sin(math.radians(a)), 3), -0.5],
                cut=True,
            )
            for a in range(0, 360, 15)
        ],
        c="photo",
        src="SCREWP",
        tol=2.0,
        base="under the head",
    ),
    material="steel, nickel plated",
    colour="#a9aaa6",
    finish="bright, knurled",
    refs=[("SCREWP", "spare MT1104498"), ("HOLDERP", "two of them on the holder")],
    build=["Cylinder with a knurled rim and a thread below."],
    unknown=["thread"],
)
P.part(
    "stand_bracket",
    "Laptop stand: bracket under the mixer",
    "other",
    dict(w=est(45.0, "scaled on the blade", 8), d=est(170.0, "scaled on the blade", 25), h=est(20.0, "bent end", 6)),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rrect(0, 0, 45, 170, 9), holes=[circle(0, -52, 5, 20), circle(0, 48, 5, 20)], h=3.0),
            dict(box=[45, 3, 20], at=[0, -83.5, 0], r=0.3),
        ],
        c="est",
        src=None,
        tol=20,
        base="its underside",
    ),
    material="powder coated sheet metal",
    colour="#2c2d30",
    finish="fine black powder coat",
    detail=["Two are needed (text of the spare MT112022601)."],
    refs=[("BRACKETP", "spare MT112022601"), ("SPEC", "weight with the stand")],
    build=["Flat bar with two holes and one end bent up."],
    unknown=["all sizes and its place"],
)

# ==================================================================================================================== 4. places
LAB = dict(color=WHITE, level=0.01)  # white print on the top: a film just above the face
OFFCOL = "#8d8f91"  # how an unlit legend looks


def word(text, r, src="TOP", **kw):
    """a printed word on the top; r = box round its letters"""
    P.text(text, r, src, **{**LAB, **kw})


def move(r, dx, dy=0.0):
    return [round(r[0] + dx, 2), round(r[1] + dy, 2), round(r[2] + dx, 2), round(r[3] + dy, 2)]


def legend(id, text, x, y, w, h, color, src="REALTOP", dy=0.0, dx=0.0):
    """the etched word on a key, centred on it; w x h read on photographs of a real unit"""
    P.text(
        text,
        [round(v, 2) for v in (x + dx - w / 2, y + dy - h / 2, x + dx + w / 2, y + dy + h / 2)],
        src,
        on=id,
        color=color,
        off_color=OFFCOL,
    )


def sign(id, shapes, x, y, color, src="REALTOP", what=None):
    """an etched sign on a key: outlines round the middle of the key"""
    pts = [[[round(x + a, 2), round(y + b, 2)] for a, b in s] for s in shapes]
    flat_ = [p for s in pts for p in s]
    P.print(
        "printed_icon",
        [min(p[0] for p in flat_), min(p[1] for p in flat_), max(p[0] for p in flat_), max(p[1] for p in flat_)],
        src,
        icon=what,
        outlines=pts,
        on=id,
        color=color,
        off_color=OFFCOL,
    )


bar = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
TRI_L, TRI_R = [[-1.45, 0], [1.45, -1.5], [1.45, 1.5]], [[1.45, 0], [-1.45, -1.5], [-1.45, 1.5]]
PREV = [bar(-2.55, -1.5, -1.95, 1.5), [[-1.9, 0], [0.32, -1.5], [0.32, 1.5]], [[0.33, 0], [2.55, -1.5], [2.55, 1.5]]]
NEXT = [[[-x, y] for x, y in s] for s in PREV]
PLAYPAUSE = [[[-4.8, -2.93], [-0.88, 0.0], [-4.8, 2.93]], bar(1.72, -2.64, 2.93, 2.64), bar(4.13, -2.64, 5.34, 2.64)]
MINUS, PLUS = [bar(-1.84, -0.55, 1.84, 0.55)], [bar(-1.79, -0.55, 1.79, 0.55), bar(-0.55, -1.95, 0.55, 1.95)]
DASH = [bar(-3.0, -0.6, 3.0, 0.6)]

TOPSCREW = {k: [] for k in COVERS}
HOLE = {k: [] for k in COVERS}  # openings of the covers in unit coordinates
for x, y in top_screws:
    HOLE["deck_cover_left" if x < 299 else "mixer_cover" if x < 460 else "deck_cover_right"].append(circle(x, y, 6.47, 28))


def small_key(part, frame_, id, x, y, section, name, cover, **kw):
    P.place(frame_, f"{id}.frame", q(x), q(y), HZ - FLUSH, parent=cover)
    HOLE[cover].append(rrect(x, y, 20.0, 12.0, 0.6))
    P.put(part, id, (q(x), q(y)), section, name, **kw)


def ring_at(part, id, x, y, dia, cover):
    P.place(part, id, q(x), q(y), HZ - FLUSH, parent=cover)
    HOLE[cover].append(circle(x, y, dia, 40))


# ---------------------------------------------------------------------------------------------------------------- 4a. the two decks
for side, dx in (("left", 0.0), ("right", RIGHT)):
    d, cover_, S = f"deck_{side}", f"deck_cover_{side}", f"deck_{side}"
    n, W_ = ("A", "left deck") if side == "left" else ("B", "right deck"), 760.0
    M = (lambda x: x) if side == "left" else (lambda x: round(760.0 - x, 2))  # the side controls are mirrored
    # loop keys: moved, not mirrored
    for id, x, y, part, name, words, w, h, ref in (
        ("loop_on", 154.0, 28.18, "key_small_white", "Loop on / off", "ON/OFF", 11.3, 3.0, "21"),
        ("loop_half", 101.0, 48.70, "key_small_red", "Loop half length", "1/2 X", 8.4, 3.0, "27"),
        ("loop_double", 127.5, 48.70, "key_small_red", "Loop double length", "2 X", 5.7, 3.0, "28"),
        ("shift_left", 180.5, 48.70, "key_small_red", "Shift loop left", TRI_L, 0, 0, "29"),
        ("shift_right", 207.0, 48.70, "key_small_red", "Shift loop right", TRI_R, 0, 0, "30"),
        ("loop_mode", 101.0, 69.19, "key_small_red", "Loop mode: manual or autoloop", "MODE", 9.0, 3.0, "26"),
        ("loop_in", 127.5, 69.19, "key_small_red", "Loop in, or 1 beat", DASH, 0, 0, "22"),
        ("loop_out", 154.0, 69.19, "key_small_red", "Loop out, or 2 beats", DASH, 0, 0, "23"),
        ("loop_select", 180.5, 69.19, "key_small_red", "Loop select, or 4 beats", DASH, 0, 0, "24"),
        ("reloop", 207.0, 69.19, "key_small_red", "Reloop, or 8 beats", DASH, 0, 0, "25"),
        ("delete_cue", 83.5, 321.2, "key_small_red", "Delete hot cue", "DELETE", 12.6, 3.0, "19"),
        ("cue_1", 118.0, 321.2, "key_small_white", "Hot cue 1", "1", 1.6, 4.2, "20"),
        ("cue_2", 144.5, 321.2, "key_small_white", "Hot cue 2", "2", 3.0, 4.2, "20"),
        ("cue_3", 171.0, 321.2, "key_small_white", "Hot cue 3", "3", 3.0, 4.2, "20"),
        ("cue_4", 197.5, 321.2, "key_small_white", "Hot cue 4", "4", 3.2, 4.2, "20"),
        ("cue_5", 224.0, 321.2, "key_small_white", "Hot cue 5", "5", 3.0, 4.2, "20"),
    ):
        x, light = x + dx, BLUE if part.endswith("white") else RED
        kw = dict(manual_ref=ref, light=light)
        if isinstance(words, str):
            kw["cap_text"] = words
        small_key(part, "key_frame_small", f"{d}.{id}", x, y, S, f"{name}, {W_}", cover_, **kw)
        if isinstance(words, str):
            legend(f"{d}.{id}", words, x, y, w, h, light)
        else:
            sign(f"{d}.{id}", words if words is DASH else [words], x, y, light, what="dash" if words is DASH else "triangle")
    for id, x, part, name, words, w, h, ref in (
        ("sync", 113.8, "key_big_red", "Sync", "SYNC", 14.2, 5.5, "16"),
        ("cue", 154.0, "key_big_red", "Cue", "CUE", 10.9, 5.4, "15"),
        ("play", 194.2, "key_big_white", "Play / pause", None, 0, 0, "14"),
    ):
        x, y, light = x + dx, 350.7, RED if words else BLUE
        P.place("key_frame_big", f"{d}.{id}.frame", q(x), q(y), HZ - FLUSH, parent=cover_)
        HOLE[cover_].append(rrect(x, y, 34.0, 27.0, 0.8))
        P.put(
            part,
            f"{d}.{id}",
            (q(x), q(y)),
            S,
            f"{name}, {W_}",
            manual_ref=ref,
            light=light,
            **(dict(cap_text=words) if words else dict(cap_sign="play_pause")),
        )
        if words:
            legend(f"{d}.{id}", words, x, y, w, h, light, "DXSYNC" if words == "SYNC" else "DXCUE")
        else:
            sign(f"{d}.{id}", PLAYPAUSE, x, y, light, what="play_pause")
    # track and pitch bend keys at the outer edge: the order stays "back, forward" and "minus, plus" on both sides
    outer_x = (15.71, 38.2) if side == "left" else (721.8, 744.29)
    for (id, y, name, ref), x, shapes, what in (
        (("track_back", 48.7, "Track back", "33"), outer_x[0], PREV, "previous"),
        (("track_forward", 48.7, "Track forward", "32"), outer_x[1], NEXT, "next"),
        (("bend_minus", 343.2, "Pitch bend minus", "39"), outer_x[0], MINUS, "minus"),
        (("bend_plus", 343.2, "Pitch bend plus", "39"), outer_x[1], PLUS, "plus"),
    ):
        small_key("key_small_red", "key_frame_small", f"{d}.{id}", x, y, S, f"{name}, {W_}", cover_, manual_ref=ref, light=RED)
        sign(f"{d}.{id}", shapes, x, y, RED, "DXBEND" if "bend" in id else "REALTOP", what=what)
    # strip search
    sx = 64.74 if side == "left" else 695.26
    P.place("strip_bezel", f"{d}.strip_bezel", q(sx), q(23.70), HZ - FLUSH, parent=cover_)
    HOLE[cover_].append(rrect(sx, 23.70, 99.5, 17.97, 0.6))
    P.put("strip_sensor", f"{d}.strip_search", (q(sx), q(23.70)), S, f"Strip search, {W_}", label="STRIP SEARCH", manual_ref="31")
    # round keys and time knobs
    rounds = dict(
        tap=(26.95, 80.94),
        motor_off=(58.85, 98.82),
        keylock=(26.95, 164.68),
        range=(26.95, 184.68),
        start=(80.5, 105.68),
        stop=(64.52, 121.18),
    )
    if side == "right":
        rounds = dict(
            tap=(733.03, 80.94),
            motor_off=(701.16, 98.82),
            keylock=(733.05, 164.68),
            range=(733.05, 184.68),
            start=(679.02, 105.7),
            stop=(695.5, 121.17),
        )
    x, y = rounds["tap"]
    ring_at("tap_ring", f"{d}.tap.ring", x, y, 15.4, cover_)
    P.put("key_tap", f"{d}.tap", (q(x), q(y)), S, f"Tap tempo, {W_}", manual_ref="34", cap_text="TAP")
    legend(f"{d}.tap", "TAP", x, y, 6.6, 3.1, RED, "DXTAP")
    for id, name, words, ref in (
        ("motor_off", "Motor off", "MOTOR OFF", "35"),
        ("keylock", "Keylock", "KEYLOCK", "36"),
        ("range", "Pitch range", "RANGE", "37"),
    ):
        x, y = rounds[id]
        ring_at("round_ring", f"{d}.{id}.ring", x, y, 10.6, cover_)
        P.put("key_round", f"{d}.{id}", (q(x), q(y)), S, f"{name}, {W_}", label=words, manual_ref=ref)
    for id, name, words, k in (
        ("start_time", "Start time", "START TIME", "start"),
        ("stop_time", "Stop time", "STOP TIME", "stop"),
    ):
        x, y = rounds[k]
        ring_at("knob_ring", f"{d}.{id}.ring", x, y, 16.0, cover_)
        P.put("knob_short", f"{d}.{id}", (q(x), q(y)), S, f"{name}, {W_}", label=words, manual_ref="17")
        P.print(
            "printed_ticks",
            [round(x - 10, 2), round(y - 10, 2), round(x + 10, 2), round(y + 10, 2)],
            "TOP",
            centre=[x, y],
            r0=8.45,
            r1=9.95,
            marks=[[-150, 0.9], [150, 0.9]],
            **LAB,
        )
        for shapes, px, py in ((bar(-0.52, -0.2, 0.52, 0.2), x - 6.8, y + 7.47), (None, x + 6.72, y + 7.47)):
            if shapes:
                P.print(
                    "printed_icon",
                    [round(px - 0.52, 2), round(py - 0.2, 2), round(px + 0.52, 2), round(py + 0.2, 2)],
                    "TOP",
                    icon="minus",
                    outlines=[[[round(px + a, 2), round(py + b, 2)] for a, b in shapes]],
                    **LAB,
                )
            else:
                P.print(
                    "printed_icon",
                    [round(px - 0.65, 2), round(py - 0.65, 2), round(px + 0.65, 2), round(py + 0.65, 2)],
                    "TOP",
                    icon="plus",
                    outlines=[
                        [[round(px + a, 2), round(py + b, 2)] for a, b in s]
                        for s in (bar(-0.65, -0.2, 0.65, 0.2), bar(-0.2, -0.65, 0.2, 0.65))
                    ],
                    **LAB,
                )
    # bleep lever
    x, y = (26.96, 122.94) if side == "left" else (733.05, 122.94)
    P.place("bleep_frame", f"{d}.bleep.frame", q(x), q(y), HZ - FLUSH, parent=cover_)
    HOLE[cover_].append(rrect(x, y, 20.49, 31.0, 0.6))
    P.put(
        "bleep_lever",
        f"{d}.bleep",
        (q(x), q(y)),
        S,
        f"Bleep / reverse lever, {W_}",
        label="BLEEP",
        sublabel="REVERSE",
        manual_ref="18",
    )
    # pitch slider
    fx, sx2, py = (36.68, 26.68, PITCH_Y["left"]) if side == "left" else (723.32, 733.32, PITCH_Y["right"])
    P.place("pitch_frame", f"{d}.pitch.frame", q(fx), q(py), HZ - FLUSH, parent=cover_, mirror=side == "right" or None)
    tee = [[(x if side == "left" else -x) + fx, y + py] for x, y in TEE(0)]
    HOLE[cover_].append(tee if side == "left" else tee[::-1])
    P.put(
        "pitch_cap",
        f"{d}.pitch",
        (q(sx2), q(py)),
        S,
        f"Pitch slider, {W_}",
        manual_ref="38",
        slot=dict(x=sx2, y0=round(py - 54.75, 2), y1=round(py + 54.75, 2), w=2.8),
    )
    P.put(
        "zero_led",
        f"{d}.pitch_zero",
        (g(45.28 if side == "left" else 714.72), g(py - 0.265)),
        S,
        f"0 % lamp of the pitch slider, {W_}",
        label="0%",
        manual_ref="38",
    )
    P.place("shield_pitch", f"{d}.pitch.shield", sx2, py, HZ - 4.8, parent=cover_)
    # platter opening
    HOLE[cover_].append(circle(PLX[side], PLY, 210.0, 120))

    # ------------------------------------------------------------------------------------------------ printing of the deck
    m = lambda r: move(r, dx)
    word("LOOP CONTROL", [143.30, 17.85, 164.76, 20.47] if side == "left" else [595.29, 17.87, 616.76, 20.49])
    for w_, r in (
        ("SHIFT", [190.05, 38.60, 197.47, 40.95]),
        ("MANUAL", [95.48, 59.11, 106.48, 61.43]),
        ("IN", [126.14, 59.12, 128.52, 61.42]),
        ("OUT", [151.40, 59.09, 156.47, 61.45]),
        ("SELECT", [175.69, 59.09, 185.23, 61.45]),
        ("RELOOP", [202.16, 59.09, 211.92, 61.45]),
        ("HOT", [98.08, 318.13, 103.64, 320.75]),
        ("CUE", [98.00, 321.66, 103.53, 324.28]),
    ):
        word(w_, m(r))
    for w_, r in (
        ("AUTOLOOP", [94.17, 76.95, 107.79, 79.30]),
        ("1", [126.95, 76.95, 127.71, 79.27]),
        ("2", [153.20, 76.95, 154.68, 79.27]),
        ("4", [179.59, 76.98, 181.32, 79.27]),
        ("8", [206.27, 76.95, 207.81, 79.30]),
    ):
        word(w_, m(r), color=RED)
    P.print(
        "printed_path",
        m([90.73, 36.39, 217.27, 39.78]),
        "TOP",
        points=[[round(a + dx, 2), b] for a, b in ((91.0, 39.78), (91.0, 36.66), (217.0, 36.66), (217.0, 39.78))],
        line_mm=0.53,
        **LAB,
    )
    lines_ = [[154.01, 34.18, 154.01, 36.66], [193.75, 42.69, 193.75, 48.69], [190.5, 48.69, 197.0, 48.69]]
    lines_ += [[a, 69.19, b, 69.19] for a, b in ((111.0, 117.5), (137.5, 144.0), (164.0, 170.5), (190.5, 197.0))]
    lines_ += [[a, 321.2, b, 321.2] for a, b in ((128.0, 134.5), (154.5, 161.0), (181.0, 187.5), (207.5, 214.0))]
    P.print(
        "printed_lines",
        m([111.0, 34.18, 214.0, 321.5]),
        "TOP",
        points=[[round(a + dx, 2), b, round(c + dx, 2), e] for a, b, c, e in lines_],
        line_mm=0.53,
        **LAB,
    )
    if side == "left":
        L = (
            ("STRIP SEARCH", [54.41, 10.36, 75.43, 12.98]),
            ("TRACK", [22.34, 38.34, 31.86, 40.96]),
            ("MOTOR OFF", [50.7, 88.84, 67.0, 91.46]),
            ("START TIME", [74.44, 94.38, 86.50, 96.21]),
            ("STOP TIME", [58.85, 110.07, 69.76, 111.91]),
            ("BLEEP", [22.64, 103.06, 31.32, 105.60]),
            ("REVERSE", [20.61, 140.21, 33.35, 142.83]),
            ("KEYLOCK", [20.53, 154.75, 33.44, 157.36]),
            ("RANGE", [22.28, 174.86, 31.69, 177.48]),
            ("-%", [8.72, 210.77, 12.29, 213.09]),
            ("+%", [7.83, 310.55, 12.29, 312.87]),
            ("0%", [50.94, 260.69, 55.31, 263.05]),
            ("PITCH BEND", [17.83, 332.40, 35.05, 335.02]),
        )
        A = ((50.38, 10.51, 52.71, 12.85), (77.27, 10.51, 79.60, 12.85))
        base_, shorts, longs, zero = 212.30, ((15.03, 23.15), (30.55, 38.67)), ((13.59, 23.17), (30.17, 39.75)), [13.59, 23.17]
    else:
        L = (
            ("STRIP SEARCH", [684.41, 10.38, 705.42, 12.99]),
            ("TRACK", [728.09, 38.11, 737.62, 40.73]),
            ("MOTOR OFF", [693.0, 88.86, 709.3, 91.47]),
            ("START TIME", [672.86, 94.03, 684.92, 95.87]),
            ("STOP TIME", [690.07, 109.73, 700.98, 111.57]),
            ("BLEEP", [728.57, 102.81, 737.25, 105.36]),
            ("REVERSE", [726.54, 139.94, 739.28, 142.55]),
            ("KEYLOCK", [726.45, 154.55, 739.36, 157.16]),
            ("RANGE", [728.20, 174.57, 737.61, 177.19]),
            ("-%", [748.02, 210.04, 751.59, 212.37]),
            ("+%", [747.13, 309.83, 751.59, 312.15]),
            ("0%", [704.55, 261.06, 708.91, 263.42]),
            ("PITCH BEND", [724.30, 332.93, 741.52, 335.55]),
        )
        A = ((680.37, 10.53, 682.71, 12.86), (707.26, 10.52, 709.60, 12.86))
        base_, shorts, longs, zero = (
            211.66,
            ((721.09, 729.21), (736.61, 744.73)),
            ((720.03, 729.61), (736.61, 746.19)),
            [736.61, 746.19],
        )
    for w_, r in L:
        word(w_, r, **(dict(style="italic") if w_ == "0%" else {}))
    for (x0, y0, x1, y1), way in zip(A, (0, 1)):
        ym = round((y0 + y1) / 2, 2)
        P.print(
            "printed_icon",
            [x0, y0, x1, y1],
            "TOP",
            icon="triangle",
            outlines=[[[x0, ym], [x1, y0], [x1, y1]] if way == 0 else [[x1, ym], [x0, y0], [x0, y1]]],
            **LAB,
        )
    step = 99.85 / 18
    scale_ = []
    for k in range(19):
        yk = round(base_ + k * step, 2)
        scale_ += [[a, yk, b, yk] for a, b in ([zero] if k == 9 else longs if k in (0, 18) else shorts)]
    P.print(
        "printed_lines",
        [min(v[0] for v in scale_), base_, max(v[2] for v in scale_), round(base_ + 99.85, 2)],
        "TOP",
        points=scale_,
        line_mm=0.46,
        **LAB,
    )

# ------------------------------------------------------------------------------------------------------------------- 4b. the mixer
MC = "mixer_cover"
for id, x, y, name, words, w, h, ref in (
    ("back", 339.27, 27.69, "Back", "BACK", 8.3, 3.0, "42"),
    ("fwd", 420.76, 27.69, "Forward", "FWD", 6.8, 3.0, "42"),
    ("crates", 339.27, 48.18, "Crates", "CRATES", 11.9, 3.0, "43"),
    ("prepare", 380.0, 48.18, "Prepare", "PREPARE", 13.0, 2.6, "44"),
    ("files", 420.76, 48.18, "Files", "FILES", 8.5, 3.0, "45"),
    ("load_a", 339.27, 68.7, "Load A", "LOAD A", 10.9, 3.0, "46"),
    ("load_prepare", 380.0, 68.7, "Load prepare", ["LOAD", "PREPARE"], 0, 0, "47"),
    ("load_b", 420.76, 68.7, "Load B", "LOAD B", 10.9, 3.0, "46"),
):
    small_key(
        "key_small_red",
        "key_frame_small_mixer",
        f"mixer.{id}",
        x,
        y,
        "mixer",
        name,
        MC,
        manual_ref=ref,
        light=RED,
        cap_text=words if isinstance(words, str) else "LOAD PREPARE",
    )
    if isinstance(words, str):
        legend(f"mixer.{id}", words, x, y, w, h, RED, "DXBROWSE")
    else:
        legend(f"mixer.{id}", "LOAD", x, y, 7.2, 2.5, RED, "DXBROWSE", dy=-1.85)
        legend(f"mixer.{id}", "PREPARE", x, y, 12.7, 2.5, RED, "DXBROWSE", dy=1.35)
ring_at("knob_ring_scroll", "mixer.scroll.ring", 380.0, 22.19, 23.47, MC)
P.put("knob_scroll", "mixer.scroll", (q(380.0), q(22.19)), "mixer", "Scroll knob, turn and press", manual_ref="41")
HOLE[MC].append(rrect(379.79, 95.08, 67.8, 5.0, 0.3))
P.put(
    "bpm_window",
    "mixer.bpm_meter",
    (g(379.79), g(95.08)),
    "mixer",
    "BPM meter, 11 lamps",
    manual_ref="40",
    segments=[
        dict(x=round(379.79 + 6.0 * (i - 5), 2), y=95.08, w=4.9, d=2.0, color="#eaf0ff" if i == 5 else "#ff2a34")
        for i in range(11)
    ],
)
P.part(
    "bpm_bar",
    "Red bar of the BPM meter",
    "led",
    dict(w=ph(4.9, None, 0.3), d=ph(2.0, None, 0.3), h=est(0.03, "drawn on the window; the light lies below it", 0.02)),
    look=dict(type="led", style="rect", light="#ff2a34"),
    material="LED behind the red window",
    colour="#8c1a22",
    finish="soft edge",
    light=dict(colour="#ff2a34", where="whole bar; off dark red"),
    refs=[("DXBPM", "lit, close"), ("FLAT", "size and pitch"), ("DXBROWSE", "middle bar lit")],
    build=["Ten bars, pitch 6.0, five on each side of the middle one."],
    unknown=[],
)
P.part(
    "bpm_bar_middle",
    "Middle bar of the BPM meter, white",
    "led",
    dict(w=ph(4.9, None, 0.3), d=ph(2.0, None, 0.3), h=est(0.03, "drawn on the window; the light lies below it", 0.02)),
    look=dict(type="led", style="rect", light="#eaf0ff"),
    material="LED behind the red window",
    colour="#d9cdb4",
    finish="soft edge",
    light=dict(colour="#eaf0ff", where="whole bar, cool white when both tempos are equal; off cream"),
    refs=[("DXBPM", "lit, close"), ("FLAT", "size and pitch"), ("DXBROWSE", "middle bar lit")],
    build=["One bar in the middle."],
    unknown=[],
)
for i in range(11):
    P.place(
        "bpm_bar_middle" if i == 5 else "bpm_bar",
        f"mixer.bpm_meter.bar_{i + 1}",
        ph(379.79 + 6.0 * (i - 5), None, 0.3),
        ph(95.08, None, 0.3),
        HZ + 0.03,
        parent="mixer.bpm_meter",
    )
GAINY, TREBY, MIDY, BASSY = 120.70, 155.68, 185.70, 215.65
for ch, x in ((1, 329.55), (2, 430.50)):
    for id, y, part, ringp, dia, name, ref in (
        ("gain", GAINY, "knob_gain", "knob_ring", 16.0, "GAIN", "1"),
        ("treble", TREBY, "knob_eq", "knob_ring_eq", 17.0, "TREBLE", "2"),
        ("mid", MIDY, "knob_eq", "knob_ring_eq", 17.0, "MID", "3"),
        ("bass", BASSY, "knob_eq", "knob_ring_eq", 17.0, "BASS", "4"),
    ):
        ring_at(ringp, f"mixer.{id}_{ch}.ring", x, y, dia, MC)
        P.put(part, f"mixer.{id}_{ch}", (q(x), q(y)), "mixer", f"{name.capitalize()}, channel {ch}", label=name, manual_ref=ref)
    e = 0.0 if ch == 1 else 100.92
    m = lambda r: move(r, e)
    for w_, r in (
        ("GAIN", [326.18, 131.57, 332.82, 134.19]),
        ("TREBLE", [324.21, 166.71, 334.75, 169.26]),
        ("MID", [326.94, 196.84, 332.20, 199.39]),
        ("BASS", [325.83, 227.18, 333.25, 229.79]),
        ("MIN", [319.64, 127.94, 322.87, 129.47]),
        ("MAX", [336.14, 127.94, 339.97, 129.47]),
    ):
        word(w_, m(r))
    for y in (TREBY, MIDY, BASSY):
        dy = y - TREBY
        for w_, r in (
            ("0dB", [327.93, 142.34, 331.16, 143.91]),
            ("CUT", [318.62, 162.87, 322.00, 164.44]),
            ("BOOST", [337.15, 162.87, 342.75, 164.44]),
        ):
            word(w_, move(r, e, round(dy, 2)))
        P.print(
            "printed_ticks",
            [round(x - 11, 2), round(y - 11, 2), round(x + 11, 2), round(y + 11, 2)],
            "TOP",
            centre=[x, y],
            r0=8.6,
            r1=10.75,
            marks=[[-150, 0.7], [0, 0.7], [150, 0.7]],
            **LAB,
        )
    P.print(
        "printed_ticks",
        [round(x - 10, 2), round(GAINY - 10, 2), round(x + 10, 2), round(GAINY + 10, 2)],
        "TOP",
        centre=[x, GAINY],
        r0=8.2,
        r1=10.0,
        marks=[[-150, 0.7], [150, 0.7]],
        **LAB,
    )
    # channel fader
    fx = 330.20 if ch == 1 else 430.10
    HOLE[MC].append(rrect(fx, 282.65, 3.41, 56.1, 0.3))
    P.put(
        "fader_cap",
        f"mixer.fader_{ch}",
        (g(fx), g(282.65)),
        "mixer",
        f"Channel fader {ch}",
        manual_ref="5",
        slot=dict(x=fx, y0=254.6, y1=310.7, w=3.41),
    )
    P.place("shield_fader", f"mixer.fader_{ch}.shield", fx, 282.65, HZ - 4.8, parent=MC)
    sc = [
        [a, round(260.56 + 4.943 * k, 2), b, round(260.56 + 4.943 * k, 2)]
        for k in range(10)
        for a, b in ((fx - 12.49, fx - 2.25), (fx + 2.09, fx + 12.33))
    ]
    P.print(
        "printed_lines",
        [round(fx - 12.49, 2), 260.56, round(fx + 12.33, 2), 305.05],
        "TOP",
        points=[[round(v, 2) for v in s] for i, s in enumerate(sc) if i // 2 not in (0, 2, 9)],
        line_mm=0.5,
        **LAB,
    )
    P.print(
        "printed_lines",
        [round(fx - 12.49, 2), 260.56, round(fx + 12.33, 2), 305.05],
        "TOP",
        points=[[round(v, 2) for v in s] for i, s in enumerate(sc) if i // 2 in (0, 2, 9)],
        line_mm=0.9,
        **LAB,
    )
ring_at("knob_ring_eq", "mixer.master.ring", 380.22, 120.08, 17.0, MC)
P.put("knob_eq", "mixer.master", (q(380.22), q(120.08)), "mixer", "Master level", label="MASTER", manual_ref="7")
ring_at("knob_ring", "mixer.booth.ring", 379.98, 155.70, 16.0, MC)
P.put("knob_gain", "mixer.booth", (q(379.98), q(155.70)), "mixer", "Booth level", label="BOOTH", manual_ref="8")
for w_, r in (
    ("MASTER", [373.97, 131.57, 385.80, 134.19]),
    ("MIN", [369.11, 128.29, 372.34, 129.82]),
    ("MAX", [387.38, 128.29, 391.22, 129.82]),
    ("BOOTH", [375.22, 166.65, 384.56, 169.26]),
    ("MIN", [369.63, 162.92, 372.86, 164.45]),
    ("MAX", [386.49, 162.92, 390.32, 164.45]),
):
    word(w_, r)
P.print(
    "printed_ticks",
    [369, 109, 391.4, 131.4],
    "TOP",
    centre=[380.22, 120.08],
    r0=8.7,
    r1=11.4,
    marks=[[-150, 0.7], [150, 0.7]],
    **LAB,
)
P.print(
    "printed_ticks",
    [370, 145.7, 390, 165.7],
    "TOP",
    centre=[379.98, 155.70],
    r0=8.2,
    r1=9.95,
    marks=[[-150, 0.7], [150, 0.7]],
    **LAB,
)
# VIEW line between the keys: on units that were sold, not in the drawing
word("VIEW", [376.6, 37.75, 384.1, 40.15], "REALTOP")
P.print(
    "printed_path",
    [329.2, 38.7, 375.4, 40.3],
    "REALTOP",
    points=[[329.5, 40.3], [329.5, 39.0], [375.4, 39.0]],
    line_mm=0.53,
    **LAB,
)
P.print(
    "printed_path",
    [385.1, 38.7, 431.3, 40.3],
    "REALTOP",
    points=[[385.1, 39.0], [431.0, 39.0], [431.0, 40.3]],
    line_mm=0.53,
    **LAB,
)
# headphone mix
P.place("mix_frame", "mixer.hp_mix.frame", g(379.82), g(190.72), HZ - FLUSH, parent=MC)
HOLE[MC].append(rrect(379.82, 190.72, 40.49, 5.59, 0.4))
P.put(
    "mix_cap",
    "mixer.hp_mix",
    (g(379.82), g(190.72)),
    "mixer",
    "Headphone mix slider",
    manual_ref="9",
    orientation="horizontal",
    slot=dict(y=190.72, x0=361.08, x1=398.55, w=2.71),
)
P.place("shield_fader", "mixer.hp_mix.shield", 379.82, 190.72, HZ - 4.8, rot=90, parent=MC)
word("CH1", [352.73, 189.65, 356.90, 191.74])
word("CH2", [402.21, 189.65, 406.79, 191.74])
P.print(
    "printed_lines",
    [365.1, 180.73, 395.0, 200.77],
    "TOP",
    points=[[x, a, x, b] for x in (365.37, 394.77) for a, b in ((180.73, 187.60), (193.90, 200.77))],
    line_mm=0.5,
    **LAB,
)
P.print(
    "printed_lines",
    [379.2, 180.73, 380.1, 200.77],
    "TOP",
    points=[[379.62, 180.73, 379.62, 187.60], [379.62, 193.90, 379.62, 200.77]],
    line_mm=0.95,
    **LAB,
)
# headphone mode and meter mode
slot_top = lambda x, y: [[a, b] for a, b in rrect(x, y, 10.05, 6.1, 3.04)]
HOLE[MC].append(slot_top(380.0, 218.65))
P.put(
    "pin_top",
    "mixer.hp_mode",
    (g(377.93), g(218.65)),
    "mixer",
    "Headphone mode switch",
    label="HEADPHONE MODE",
    manual_ref="10",
    positions=["CH1-CH2", "MASTER"],
    position_x=[377.93, 382.08],
    slot=dict(y=218.65, x0=374.95, x1=385.05, w=6.1),
)
P.place("shield_pin", "mixer.hp_mode.shield", 380.0, 218.65, HZ - 3.6, parent=MC)
P.put(
    "pin_top",
    "mixer.meter_mode",
    (g(377.93), g(245.65)),
    "mixer",
    "Meter mode switch",
    label="METER MODE",
    manual_ref="11",
    positions=["CH1-CH2", "MASTER"],
    position_x=[377.93, 382.08],
    slot=dict(y=245.65, x0=374.8, x1=384.9, w=6.1),
)
P.place("shield_pin", "mixer.meter_mode.shield", 380.0, 245.65, HZ - 3.6, parent=MC)
for w_, r in (
    ("HEADPHONE MODE", [369.2, 211.15, 390.8, 213.55]), ("CH1-CH2", [365.7, 217.0, 373.7, 218.85]), ("MASTER", [387.0, 217.0, 394.3, 218.85]),
    ("METER MODE", [371.8, 238.2, 388.8, 240.6]), ("CH1-CH2", [364.3, 244.1, 373.3, 246.0]), ("MASTER", [387.0, 244.1, 395.3, 246.0]),
    ("POWER", [364.7, 233.1, 371.8, 235.0]), ("USB", [390.1, 233.1, 394.1, 235.0]), ("REVERSE", [376.0, 315.9, 385.0, 317.8]),
    ("FSTARTA", [364.3, 322.7, 373.0, 324.6]), ("XFADER", [376.7, 322.7, 384.4, 324.6]), ("FSTARTB", [388.3, 322.7, 397.2, 324.6]),
):  # fmt: skip
    word(w_, r, "REALTOP")
# window plate, lamps, meters
HOLE[MC].append(rrect(380.05, 277.97, 42.7, 100.15, 1.1))
P.place("meter_plate", "mixer.meter_plate", g(380.05), g(277.97), HZ - 1.5, parent=MC)
P.put(
    "meter_leds",
    "mixer.level_meters",
    (rt(380.27), rt(282.6)),
    "mixer",
    "Level meters, two rows of 20",
    manual_ref="12",
    leds=dict(columns=[368.25, 392.3], count=20, y0=255.24, pitch=2.88, w=5.0, d=2.4, colors=["#e6f0ff"] * 4 + ["#f3222d"] * 16),
)
for id, x, y, name, words, col in (
    ("led_power", 368.2, 237.6, "Power lamp", "POWER", "#dfe9ff"),
    ("led_usb", 392.1, 237.6, "USB lamp", "USB", RED),
    ("led_fstart_a", 368.3, 320.0, "Fader start A lamp", "FSTARTA", RED),
    ("led_xf_reverse", 380.3, 320.0, "Crossfader reverse lamp", "XFADER", RED),
    ("led_fstart_b", 392.3, 320.0, "Fader start B lamp", "FSTARTB", RED),
):
    P.put(
        "led_small" if col == RED else "led_small_white",
        f"mixer.{id}",
        (rt(x), rt(y)),
        "mixer",
        name,
        label=words,
        light=col,
        **(dict(sublabel="REVERSE") if words == "XFADER" else {}),
    )
# crossfader
HOLE[MC].append(rrect(379.87, 346.73, 56.07, 3.34, 0.3))
P.put(
    "fader_cap",
    "mixer.crossfader",
    (g(379.87), g(346.73)),
    "mixer",
    "Crossfader",
    type="crossfader",
    manual_ref="6",
    orientation="horizontal",
    slot=dict(y=346.73, x0=351.83, x1=407.9, w=3.34),
)
P.place("shield_fader", "mixer.crossfader.shield", 379.87, 346.73, HZ - 4.8, rot=90, parent=MC)
P.print(
    "printed_lines",
    [358.6, 334.3, 401.4, 358.2],
    "REALTOP",
    points=[[x, a, x, b] for x in (358.9, 401.1) for a, b in ((334.3, 344.8), (348.6, 358.2))],
    line_mm=0.55,
    **LAB,
)
P.print(
    "printed_lines",
    [379.5, 334.3, 380.7, 358.2],
    "REALTOP",
    points=[[380.1, 334.3, 380.1, 344.8], [380.1, 348.6, 380.1, 358.2]],
    line_mm=1.2,
    **LAB,
)
P.place(
    "mixer_frame",
    "mixer.frame",
    380.0,
    189.2,
    est(52.0, "below the flanges' lower edge", 6),
    parent="tray",
    shown=False,
    note="only seen with the mixer cover off",
)

# ------------------------------------------------------------------------------------------------------------------ 4c. the front
FW = dict(face="front", color=WHITE)


def fword(text, r, src="FRONT", **kw):
    P.text(text, r, src, **{**FW, **kw})


YF = 378.39
for id, x, z, off, name, label, sub, ref, src in (
    ("mic_switch", 171.04, 20.93, -2.0, "Microphone / AUX on", "MIC / AUX", None, "3", "FRONT"),
    ("fader_start_a", 329.93, 29.0, -2.0, "Fader start, side A", "FADER START", "A", "7", "FRONT"),
    ("motor_torque", 357.50, 29.0, -2.0, "Motor torque", "MOTOR", "TORQUE", "8", "FRONT"),
    ("xfader_reverse", 402.50, 29.0, -2.0, "Crossfader reverse", "XFADER", "REVERSE", "10", "FRONT"),
    ("fader_start_b", 430.0, 29.0, -2.0, "Fader start, side B", "FADER START", "B", "7", "FRONT"),
):
    P.put(
        "pin_front",
        f"front.{id}",
        (f(x + off), f(z)),
        "front",
        name,
        face="front",
        label=label,
        manual_ref=ref,
        positions=["LOW", "HIGH"] if id == "motor_torque" else ["OFF", "ON"],
        position_x=[round(x - 2, 2), round(x + 2, 2)],
        slot=dict(y=z, x0=round(x - 5.745, 2), x1=round(x + 5.745, 2), w=7.5),
        **(dict(sublabel=sub) if sub else {}),
    )
    P.place("shield_pin", f"front.{id}.shield", x, YF - 3.5, z, parent="front_panel", face="front")
for id, x, z, name, label, sub, group, ref in (
    ("mic_gain", 193.06, 22.45, "Microphone / AUX gain", "GAIN", None, None, "4"),
    ("mic_bass", 218.02, 22.45, "Microphone / AUX bass", "BASS", None, None, "5"),
    ("mic_treble", 243.16, 22.45, "Microphone / AUX treble", "TREBLE", None, None, "6"),
    ("xfader_contour", 379.93, 30.5, "Crossfader contour", "XFADER", "CONTOUR", None, "9"),
    ("headphone_volume", 609.24, 22.38, "Headphone volume", "HEADPHONE", "VOLUME", None, "12"),
):
    P.place("knob_ring", f"front.{id}.ring", f(x), YF - FLUSH, f(z), parent="front_panel", face="front")
    P.put(
        "knob_short",
        f"front.{id}",
        (f(x), f(z)),
        "front",
        name,
        face="front",
        label=label,
        manual_ref=ref,
        **(dict(sublabel=sub) if sub else {}),
    )
for part, id, x, z, name, label, ref, more in (
    ("jack_635", "mic_in", 120.04, 25.95, "Microphone input 6.35 mm", "MIC INPUT", "1", {}),
    ("rca", "aux_left", 148.55, 36.47, "AUX input left (white)", "AUX INPUT", "2", dict(style="rca_white")),
    ("rca", "aux_right", 148.55, 22.45, "AUX input right (red)", "AUX INPUT", "2", dict(style="rca_red")),
    ("jack_35", "headphones_35", 554.24, 22.45, "Headphones 3.5 mm", None, "11", {}),
    ("jack_635", "headphones_635", 579.25, 25.95, "Headphones 6.35 mm", None, "11", {}),
):
    P.put(
        part,
        f"front.{id}",
        (q(x), q(z)),
        "front",
        name,
        face="front",
        manual_ref=ref,
        **more,
        **(dict(label=label) if label else {}),
    )
fword("MIC INPUT", [113.84, 35.74, 126.13, 37.84])
fword("AUX INPUT", [142.23, 44.54, 155.00, 46.60])
fword("MIC / AUX", [164.9, 25.95, 177.7, 28.05], "RFRONTL")
fword("OFF", [163.9, 14.9, 166.7, 16.4], "RFRONTL")
fword("ON", [175.8, 14.9, 178.0, 16.4], "RFRONTL")
for w_, r in (
    ("GAIN", [190.26, 33.27, 195.56, 35.37]),
    ("BASS", [215.02, 33.27, 220.96, 35.37]),
    ("TREBLE", [238.80, 33.27, 247.22, 35.37]),
    ("MIN", [183.73, 14.27, 186.97, 15.80]),
    ("MAX", [198.84, 14.27, 202.68, 15.80]),
    ("CUT", [208.80, 14.27, 212.18, 15.80]),
    ("BOOST", [223.99, 14.27, 229.59, 15.80]),
    ("CUT", [233.95, 14.27, 237.33, 15.80]),
    ("BOOST", [248.86, 14.27, 254.46, 15.80]),
    ("HEADPHONE", [602.34, 36.86, 616.27, 38.95]),
    ("VOLUME", [604.46, 33.47, 614.00, 35.57]),
    ("MIN", [600.01, 13.56, 603.25, 15.10]),
    ("MAX", [615.13, 13.56, 618.96, 15.10]),
    ("XFADER", [375.48, 42.83, 384.22, 44.87]),
    ("CONTOUR", [374.44, 39.41, 385.37, 41.51]),
):
    fword(w_, r)
for dx, s in ((0.0, "A"), (100.07, "B")):
    fword("FADER START", [round(323.1 + dx, 2), 37.0, round(337.2 + dx, 2), 39.0], "DXFS")
    fword(s, [round(329.74 + dx, 2), 34.1, round(331.1 + dx, 2), 36.0], "DXFS")
    fword("OFF", [round(323.07 + dx, 2), 23.1, round(325.76 + dx, 2), 24.5], "DXFS")
    fword("ON", [round(334.56 + dx, 2), 23.1, round(336.63 + dx, 2), 24.5], "DXFS")
for w_, r in (
    ("MOTOR", [354.0, 37.0, 361.7, 39.05]),
    ("TORQUE", [353.4, 33.9, 362.1, 36.07]),
    ("LOW", [350.0, 22.8, 353.5, 24.3]),
    ("HIGH", [361.9, 22.8, 365.8, 24.3]),
):
    fword(w_, r, "DXMT")
for w_, r in (
    ("XFADER", [398.8, 36.86, 406.8, 38.83]),
    ("REVERSE", [398.1, 33.96, 407.6, 35.96]),
    ("OFF", [396.0, 23.0, 398.7, 24.5]),
    ("ON", [406.9, 23.0, 409.0, 24.5]),
):
    fword(w_, r, "DXXR")
for x, z, src in ((193.06, 22.45, "RFRONTL"), (218.02, 22.45, "RFRONTL"), (243.16, 22.45, "RFRONTL"), (609.24, 22.38, "RFRONTR")):
    P.print(
        "printed_ticks",
        [round(x - 10.5, 2), round(z - 10.5, 2), round(x + 10.5, 2), round(z + 10.5, 2)],
        src,
        face="front",
        centre=[x, z],
        r0=8.6,
        r1=10.3,
        marks=[[-150, 0.7], [0, 0.7], [150, 0.7]],
        color=WHITE,
    )
# the two curve signs of the contour knob: crossing lines (soft) and a plateau (sharp)
P.print(
    "printed_lines",
    [370.06, 22.25, 373.92, 24.05],
    "FRONT",
    face="front",
    points=[[370.06, 22.25, 373.92, 24.05], [370.06, 24.05, 373.92, 22.25]],
    line_mm=0.3,
    color=WHITE,
    icon="curve_soft",
)
P.print(
    "printed_lines",
    [385.77, 22.25, 389.63, 24.05],
    "FRONT",
    face="front",
    points=[[385.77, 24.05, 389.63, 24.05], [385.92, 24.05, 385.92, 22.25], [389.48, 24.05, 389.48, 22.25]],
    line_mm=0.3,
    color=WHITE,
    icon="curve_sharp",
)
# headphone sign with a line from each of the two sockets
HX, HZ0 = 566.77, 33.26
arc = lambda r, a0, a1, cx, cz, n=16: [
    [
        round(cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(cz + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]
P.print("printed_icon", [563.71, 33.26, 569.83, 38.97], "FRONT", face="front", icon="headphones", color=WHITE, outlines=[
    arc(3.06, -90, 90, HX, 35.91) + arc(2.45, 90, -90, HX, 35.91),
    [[563.71, 33.6], [565.35, 33.26], [565.35, 36.0], [563.71, 35.95]],
    [[569.83, 33.6], [568.19, 33.26], [568.19, 36.0], [569.83, 35.95]],
])  # fmt: skip
P.print(
    "printed_path",
    [554.0, 26.5, 561.0, 36.5],
    "FRONT",
    face="front",
    points=[[554.24, 27.6], [554.24, 36.25], [561.0, 36.25]],
    line_mm=0.5,
    color=WHITE,
)
P.print(
    "printed_path",
    [572.63, 33.44, 579.5, 36.5],
    "FRONT",
    face="front",
    points=[[572.63, 36.25], [579.25, 36.25], [579.25, 34.6]],
    line_mm=0.5,
    color=WHITE,
)

# ------------------------------------------------------------------------------------------------------------------- 4d. the rear
RW = dict(face="rear", color=WHITE)


def rword(text, r, src="REAR", **kw):
    P.text(text, r, src, **{**RW, **kw})


P.put(
    "usb_b",
    "rear.usb",
    (photo(608.81, "DXUSB", None, 0.3), photo(22.02, "DXUSB", None, 0.3)),
    "rear",
    "USB to the computer",
    face="rear",
    label="USB",
    manual_ref="1",
    recess_mm=1.0,
)
for id, x, name, label in (
    ("xlr_right", 576.86, "Master output right, XLR", "RIGHT"),
    ("xlr_left", 549.88, "Master output left, XLR", "LEFT"),
):
    P.put(
        "xlr_male",
        f"rear.{id}",
        (photo(x, "DXXLR", None, 0.3), photo(28.97, "DXXLR", None, 0.3)),
        "rear",
        name,
        face="rear",
        label=label,
        group_label="BALANCED OUTPUT",
        manual_ref="2",
    )
for id, x, name, label, ref in (
    ("master", 524.37, "Master output", "MASTER", "3"),
    ("booth", 509.38, "Booth output", "BOOTH", "4"),
):
    for s, z, sty, w_ in (("left", 37.12, "rca_white", "L"), ("right", 23.12, "rca_red", "R")):
        P.put(
            "rca",
            f"rear.{id}_{s}",
            (r_(x), r_(z)),
            "rear",
            f"{name} {s}, RCA",
            face="rear",
            label=label,
            sublabel=w_,
            style=sty,
            manual_ref=ref,
        )
P.put("iec_inlet", "rear.mains", (r_(202.77), r_(27.24)), "rear", "Mains inlet", face="rear", manual_ref="5")
for i, x in enumerate((182.77, 222.78)):
    P.place("screw_iec", f"rear.mains.screw_{i + 1}", r_(x), -0.01 - 2.6, r_(27.26), parent="rear.mains", face="rear")
P.place(
    "power_ring",
    "rear.power.ring",
    photo(153.98, "DXPOW", None, 0.3),
    -0.01,
    photo(27.07, "DXPOW", None, 0.3),
    parent="rear_panel",
    face="rear",
)
P.put(
    "power_key",
    "rear.power",
    (photo(153.98, "DXPOW", None, 0.3), photo(27.07, "DXPOW", None, 0.3)),
    "rear",
    "Power key",
    face="rear",
    label="POWER",
    manual_ref="6",
)
for i, x in enumerate((111.35, 648.6)):
    P.place(
        "fan",
        f"rear.fan_{i + 1}",
        photo(x, "DXPOW", "middle of its four screws", 0.4),
        21.55,
        photo(31.0, "DXPOW", None, 0.4),
        parent="rear_panel",
        face="rear",
        note="its outer side touches the inside of the rear panel",
    )
rword("POWER", [148.6, 37.3, 159.0, 40.1], "DXPOW")
rword("AC IN 100V-240V", [192.6, 43.7, 212.4, 45.9], "DXBACK")
rword("60Hz/50Hz 125W", [191.6, 40.7, 213.2, 42.9], "DXBACK")
rword("USB", [606.78, 30.62, 611.30, 32.71], "DXUSB")
for w_, r in (
    ("BALANCED OUTPUT", [552.32, 45.11, 574.51, 47.21]),
    ("RIGHT", [573.65, 12.8, 580.48, 14.9]),
    ("LEFT", [547.48, 12.8, 552.57, 14.9]),
    ("MASTER", [519.92, 45.47, 529.39, 47.56]),
    ("BOOTH", [505.76, 45.47, 513.23, 47.56]),
    ("L", [532.66, 36.03, 533.68, 38.07]),
    ("L", [500.44, 36.03, 501.46, 38.07]),
    ("R", [532.70, 22.15, 534.03, 24.19]),
    ("R", [500.49, 22.15, 501.82, 24.19]),
):
    rword(w_, r)
P.print(
    "printed_path",
    [549.63, 41.35, 551.78, 46.41],
    "REAR",
    face="rear",
    points=[[549.88, 41.35], [549.88, 45.4], [550.6, 46.16], [551.78, 46.16]],
    line_mm=0.5,
    color=WHITE,
)
P.print(
    "printed_path",
    [575.46, 41.17, 577.16, 46.41],
    "REAR",
    face="rear",
    points=[[575.46, 46.16], [576.2, 46.16], [576.91, 45.4], [576.91, 41.17]],
    line_mm=0.5,
    color=WHITE,
)

# ------------------------------------------------------------------------------------------------ 5. openings of the covers, logos
COVER_X = {"deck_cover_left": 150.03, "mixer_cover": 380.01, "deck_cover_right": 609.975}
FLANGE_SCREWS = {
    "deck_cover_left": (10.05, 154.0, 290.2),
    "mixer_cover": (308.05, 451.96),
    "deck_cover_right": (469.8, 606.0, 749.97),
}
side_bend = (
    [[186.5, 19.48]]
    + [
        [round(186.5 + 2.7 * math.sin(math.radians(a)), 3), round(16.78 + 2.7 * math.cos(math.radians(a)), 3)]
        for a in range(10, 91, 10)
    ]
    + [[189.2, 0.0], [187.7, 0.0]]
    + [
        [round(186.5 + 1.2 * math.sin(math.radians(a)), 3), round(16.78 + 1.2 * math.cos(math.radians(a)), 3)]
        for a in range(90, -1, -15)
    ]
)
for id, (x0, x1, *_rest) in COVERS.items():
    cx, w = (x0 + x1) / 2, x1 - x0
    local = lambda L: [[round(x - cx, 3), round(y - 189.19, 3)] for x, y in L]
    COVER[id][:] = [
        dict(
            xy=[[-w / 2, -186.5], [w / 2, -186.5], [w / 2, 186.5], [-w / 2, 186.5]],
            holes=[local(h) for h in HOLE[id]],
            h=1.5,
            at=[0, 0, 17.98],
        ),
        dict(side=side_bend, w=round(w, 3)),
        dict(side=[[-y, z] for y, z in side_bend][::-1], w=round(w, 3)),
    ] + [
        dict(cyl=[6.47, 5.0], at=[round(x - cx, 3), s * 189.2 - 2.5, 8.37], axis=[0, 1, 0], cut=True)
        for x in FLANGE_SCREWS[id]
        for s in (1, -1)
    ]

P.brand([283.65, 37.72, 293.08, 92.41], "TOP", "maker's name, white, turned (reads from the front edge upward)", level=0.01)
P.brand([286.0, 19.47, 293.19, 34.18], "TOP", "model name, white, turned", level=0.01)
P.brand([465.87, 19.47, 475.30, 74.16], "TOP", "maker's name, white, turned", level=0.01)
P.brand([465.76, 77.69, 472.95, 92.41], "TOP", "model name, white, turned", level=0.01)
P.brand([303.76, 362.50, 335.89, 372.29], "TOP", "software maker's sign and name, white", level=0.01)
P.brand([348.0, 55.8, 412.3, 67.4], "RFRONTM", "maker's name, silver grey, on the front flange of the mixer cover", face="front")
P.brand([316.4, 25.4, 440.6, 46.4], "REARP", "maker's name, silver grey, on the rear panel", face="rear")
END_ZONE = dict(left=[150.0, 38.0, 229.0, 52.0], right=[150.0, 38.0, 229.0, 52.0])
P.brand(END_ZONE["left"], "RENDL", "maker's name, black, on the silver end wall", face="left")
P.brand(END_ZONE["right"], "RENDR", "maker's name, black, on the silver end wall", face="right")

# ------------------------------------------------------------------------------------------------------------ 6. laptop stand, spares
for id, part, x, y, z, rot in (
    ("stand.holder", "stand_holder", 380.0, -8.0, 52.0, None),
    ("stand.blade_left", "stand_blade", 318.0, -150.0, 82.0, 12),
    ("stand.blade_right", "stand_blade", 442.0, -150.0, 82.0, -12),
    ("stand.screw_left", "stand_screw", 296.0, -4.0, 97.0, None),
    ("stand.screw_right", "stand_screw", 464.0, -4.0, 97.0, None),
    ("stand.bracket_left", "stand_bracket", 330.0, 90.0, 0.5, None),
    ("stand.bracket_right", "stand_bracket", 430.0, 90.0, 0.5, None),
):
    P.place(
        part,
        id,
        est(x, "read by eye on DXBACK", 15),
        est(y, "read by eye on DXBACK", 20),
        est(z, "read by eye on DXBACK", 15),
        rot=rot,
        shown=False,
        note="supplied, taken off in the normal view",
        face="top" if "screw" in id else None,
    )
CDN = "https://cdn11.bigcommerce.com/s-pdowf1mync/images/stencil/1280x1280/products/"
SHOP = "https://instrumentalparts.com/"
for parts, number, pic, page, shows in (
    (["fader_cap"], "PT11106163", "358962/116295/PT11106163__28116.1651762357.jpg?c=2", "slide-knob-crossfader-channel-volume/", "cap of the channel faders and the crossfader on its own, white line over one end"),
    (["pitch_cap"], "PT1110612401", "358952/108458/yhst-15436568105612_2269_103204088__35185.1544683868.jpg?c=2", "slide-knob-pitch/", "pitch slider cap on its own"),
    (["mix_cap"], "PT11106178", "358964/108469/yhst-15436568105612_2269_45471653__10050.1544683872.jpg?c=2", "slide-knob-ch1-ch2-slide-knob/", "small slider cap on its own"),
    (["knob_short"], "PT0710621101", "358880/108430/yhst-15436568105612_2269_2893884__20068.1544683849.jpg?c=2", "knob-start-time-stop-time-all-knobs-on-the-front-of-the-unit/", "short knob on its own"),
    (["knob_gain"], "PT1110613801", "358958/108463/yhst-15436568105612_2269_6203467__53933.1544683870.jpg?c=2", "knob-channel-gain-booth/", "small mixer knob on its own"),
    (["knob_eq"], "PT1110613601", "358956/108461/yhst-15436568105612_2269_171777689__40694.1544683869.jpg?c=2", "knob-channel-treble-channel-mid-channel-bass-master/", "large mixer knob on its own"),
    (["knob_scroll"], "PT0710620801", "358879/108429/yhst-15436568105612_2269_2780450__20460.1544683849.jpg?c=2", "knob-scroll-knob-large-located-at-the-top-of-the-unit-in-the-middle/", "scroll knob on its own"),
    (["key_small_red"], "RU111063001", "359180/108558/rubber-buttons-8-buttons-at-top-mid-of-unit-3__91166.1544683919.jpg?c=2", "rubber-buttons-8-buttons-at-top-mid-of-unit/", "rubber mat with the eight keys of the mixer"),
    (["key_small_red"], "RU111061802", "359177/108555/yhst-15436568105612_2269_9921969__29405.1544683918.jpg?c=2", "rubber-knob-mode-laser-etching/", "rubber mat with the loop keys"),
    (["key_small_red"], "RU111061701", "359174/108552/yhst-15436568105612_2269_35541696__23951.1544683918.jpg?c=2", "rubber-knob-laser-etching/", "rubber mat with the minus and plus keys"),
    (["key_small_white"], "RU111061801", "359176/108554/yhst-15436568105612_2269_16162792__66262.1544683918.jpg?c=2", "rubber-knob-asses-key-laser-et/", "rubber mat with the hot cue keys"),
    (["key_big_red", "key_big_white"], "RU111061502", "359170/108548/yhst-15436568105612_2269_108548095__00646.1544683917.jpg?c=2", "rubber-knob-play-laser-etching/", "rubber mat with SYNC, CUE and PLAY/PAUSE"),
    (["key_round"], "PT111068006", "358998/108490/yhst-15436568105612_2269_28862040__11415.1544683880.jpg?c=2", "push-button-motor-off-keylock/", "round key on its own"),
    (["slipmat"], "NM1105101", "376635/111026/yhst-15436568105612_2272_6177953__77142.1544686115.jpg?c=2", "slipmat-ns7-v7/", "slipmat from above"),
    (["adapter_45"], "MT110446301", "376572/111016/yhst-15436568105612_2268_6497456__86549.1544686108.jpg?c=2", "45-rpm-adapter-ns7/", "45 adapter from above"),
    (["adapter_collar", "set_screw", "clamp_disc", "clamp_screw"], "NS7-VAK", "379833/111978/ns7-v7-vinyl-adapter-kit-rpm-adapter-plate-screws-used-10__47097.1544686579.jpg?c=2", "ns7-v7-vinyl-adapter-kit-rpm-adapter-plate-screws-used/", "adapter with collar, set screw, clamp disc and its screws"),
    (["vinyl", "vinyl_label"], "TWMT110446201", "388838/113292/yhst-15436568105612_2269_56309199__31248.1544687661.jpg?c=2", "numark-ns7-v7-vinyl-with-adapter-hold-down-replacement-w-screws-used/", "vinyl with label and adapter"),
    (["platter"], "TWMT11044690101", "359310/108613/yhst-15436568105612_2268_9212760__15712.1544683955.jpg?c=2", "platter-ns7/", "bare platter"),
    (["motor_hub", "motor_board"], "MD-969YH01", "358596/108307/direct-drive-motor-3__07516.1544683791.jpg?c=2", "direct-drive-motor/", "motor with its board and four posts"),
    (["fan"], "OTD04063930G-00", "358748/108339/dc-fan-40x40x20mm-12v-400mm-2__72077.1544683812.jpg?c=2", "dc-fan-40x40x20mm-12v-400mm/", "fan, 40 x 40 x 20 mm, 12 V"),
    (["strip_sensor"], "OTFSR5K", "358750/108340/yhst-15436568105612_2270_17328034__88788.1544683812.jpg?c=2", "strip-search-sensor-pad-numark-spare-ns7-ns6-and-more/", "force sensor under the strip"),
    (["strip_bezel"], "PT1104504", "358949/108456/yhst-15436568105612_2269_64463504__10739.1544683868.jpg?c=2", "fixed-holder-pt1104504/", "hidden holder of the strip sensor"),
    (["foot"], "RU1330701", "379327/111811/yhst-15436568105612_2269_179597425__34457.1544686493.jpg?c=2", "foot-stand/", "round rubber foot"),
    (["mixer_cover"], "MT113005102", "358674/108321/yhst-15436568105612_2269_9223361__46013.1544683800.jpg?c=2", "front-panel-printing-mt113005102-used/", "mixer cover with its printing"),
    (["stand_holder"], "TWMT1104410502", "377014/111103/yhst-15436568105612_2268_9173817__76218.1544686158.jpg?c=2", "blade-holder-laptop-stand-numark-ns7/", "holder from the front"),
    (["stand_blade"], "TWMT112023302", "377020/111105/yhst-15436568105612_2268_9267031__13085.1544686159.jpg?c=2", "ns7-laptop-blade-replacement-single/", "one blade"),
    (["stand_screw"], "MT1104498", "376578/111019/yhst-15436568105612_2269_179631275__59835.1544686109.jpg?c=2", "screw-blade-stand/", "knurled thumb screw"),
    (["stand_bracket"], "MT112022601", "358660/108318/yhst-15436568105612_2270_14034846__53634.1544683798.jpg?c=2", "bottom-for-laptop-stand-attachment-numark-ns7/", "bracket with two holes; the text says two are needed"),
    (["meter_leds"], "TWPC07C048C01", "377069/111113/yhst-15436568105612_2272_10639005__25447.1544686166.jpg?c=2", "pcb-board-assy-meter-ns7/", "board behind the meters"),
    (["rca", "jack_635"], "TWPC07C048D01", "377070/111114/yhst-15436568105612_2272_10689005__94837.1544686166.jpg?c=2", "numark-ns7-input-assembly-pcb-board-rca-digital/", "input board with its sockets"),
    (["bpm_window", "bpm_bar", "bpm_bar_middle"], "TWPC07C047A01", "379750/116336/TWPC07C047A01__17568.1655143975.jpg?c=2", "mixer-pcb-assy-twpc07c047a01/", "mixer board with the lamps of the BPM meter"),
    (["shield_fader"], "TWPC13C02101", "379881/111990/crossfader-assy-23__91979.1544686585.jpg?c=2", "numark-ns7-ns7-ii-ns7-iii-crossfader-replacement/", "crossfader module"),
    (["shield_pitch"], "VRS10310013", "377178/111152/yhst-15436568105612_2268_9997721__45680.1544686183.jpg?c=2", "slide-pot-pitch-fader-1/", "pitch slider module"),
):  # fmt: skip
    P.spare(parts, number, CDN + pic, SHOP + page, shows)

# ------------------------------------------------------------------------------------------------------------ 7. words and proof
P.gaps = [
    "Underside: no picture was found. Looked for pictures on the maker's site and its picture folders, instrumentalparts.com, DJworx, Audiofanzine, Digital DJ Tips, Sera and a web search for the bottom and for opened units. The place of the feet along the depth, the vents, the label and the screws below are therefore open.",
    "Laptop stand: no picture with a scale. Its pieces are rough estimates and are left off in the normal view.",
    "Depths behind the visible faces (frames, rings, keys, slider modules, sockets) are estimates; every such number carries the tag est.",
    "Sheet thickness of the covers: read on one picture of a spare cover (1.5).",
    "Well, floor plate and motor under the platter: shape from the maker's exact drawing, colours not seen on a picture.",
    "The maker's launch pictures and the reference manual show an early print. Units that were sold carry VIEW between the first two rows of keys, MOTOR OFF instead of SCRATCH OFF, larger key legends, six vent slots instead of eight and five small black screws beside the front knobs; this packet describes the unit as sold.",
    "The RCA and XLR sockets on the rear: heights above the panel are read on one angled picture and on the front drawing of the same socket.",
]
P.brief = dict(
    summary="Heavy two-deck motorised controller of folded steel: two dark brushed blue-grey deck covers and a gloss black mixer cover on a silver tray whose bright edge runs round both ends and under the black front and rear panels; two 7 inch aluminium platters with 52 slots in a sloping skirt, black vinyl and a silver 45 adapter.",
    start_from="Build the tray, both wall panels and the three covers first (all are given as sections and outlines with their openings). Then one platter group and mirror nothing: loop, cue and transport keys of the right deck are the left ones moved by 452.01 mm; only the keys and sliders at the outer edge are mirrored. The Numark V7 uses the same platter group, keys and side controls.",
    new_shapes=[
        "Platter skirt that slopes 37.8 degrees from upright with 52 round-ended slots.",
        "45 adapter with three ramped spring arms and a collar with a set screw.",
        "BLEEP / REVERSE lever: a drum with a flat radial paddle.",
        "Silver tray: one long folded sheet with two 45 degree slopes at each side.",
        "T-shaped slot frame of the pitch slider with a branch for the 0 % lamp.",
        "Touch strip in a cream silver bezel whose four faces slope inward.",
    ],
)
P.play = [
    "PLAY / PAUSE, CUE, SYNC: big rubber keys at the front of each deck; the legend lights (play cool white, CUE and SYNC red).",
    "Platter: turns by motor while the deck plays; hold it, push it or scratch on the vinyl. MOTOR OFF stops the motor for use without it. MOTOR TORQUE on the front: low or high.",
    "START TIME and STOP TIME: how fast the platter runs up and slows down.",
    "BLEEP / REVERSE: push to the rear and hold for BLEEP (springs back), pull to the front for REVERSE (stays).",
    "PITCH slider: speed; the lamp at its middle lights at 0 %. RANGE picks 8, 16 or 50 percent. KEYLOCK keeps the key. TAP: tap the tempo. PITCH BEND minus and plus: slower or faster while held.",
    "Hot cues 1 to 5: set or jump (lit cool white when set); DELETE plus a number clears it.",
    "LOOP CONTROL: ON/OFF, MODE switches the lower row between manual (IN, OUT, SELECT, RELOOP) and AUTOLOOP (1, 2, 4, 8 beats); 1/2 X, 2 X and SHIFT change the running loop.",
    "STRIP SEARCH: touch to jump to that place in the track. TRACK: previous and next track.",
    "Mixer: GAIN, TREBLE, MID, BASS and a fader for each channel, crossfader, MASTER and BOOTH level.",
    "Headphones: the small slider mixes channel 1 and 2; HEADPHONE MODE picks channels or master; volume on the front.",
    "Scroll knob and BACK, FWD, CRATES, PREPARE, FILES walk through the library; LOAD A, LOAD B, LOAD PREPARE load the marked track.",
    "BPM meter: white middle lamp = same tempo, red lamps toward the faster deck. METER MODE picks what the two level meters show.",
    "Front: microphone and AUX switch, gain, bass and treble; FADER START A and B; XFADER CONTOUR and REVERSE.",
]
# PROOFS

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
