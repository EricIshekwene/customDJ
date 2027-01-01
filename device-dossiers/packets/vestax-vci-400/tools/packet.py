"""Vestax VCI-400 packet (the first, black 2011 unit). Run from the packet folder:  python3 tools/packet.py
It needs the private raw folder $RAW_ROOT/vestax-vci-400/ (see sources.json).

Where the numbers come from: no drawing or manual could be opened. Eleven photos were solved together (bundle adjustment on about 80
printed marks of the flat faceplate, the jog rings and the red knob tops), with the lens data of the bonedo pictures as focal lengths and the
faceplate width of 456 mm as scale. Every picture was then laid flat on the plane where a piece lies. All places below are first
given in the frame of the faceplate (its rear left corner = 0, 0) and then moved by the 0.5 mm the corner guards stand out: X(), Y().
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-vci-400"
RAW = os.environ.get("RAW") or os.path.join(os.environ.get("RAW_ROOT", "raw"), ID)
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------
for key, f, title, tol in (
    ("TOP", "googleapis_teaser_Vestax_VCI_40028.jpg", "bonedo review: whole top from above, 4147 px", 0.3),
    ("TOPLIT", "sera_vestax-vci-400-top-down-flat-xl.jpg", "Serato hardware page: straight-on top, lights on, 1800 px", 0.3),
    ("TOPFAR", "pcdn_VCI-400_top_m.jpg", "maker picture (DJ TechTools): straight-on top from about 1.3 m, 800 px", 0.5),
    ("REARSTR", "sera_vestax-vci-400-reverse-xl.jpg", "Serato hardware page: straight-on rear, 1800 px", 0.3),
    ("REAR", "googleapis_Back_VCI_400.jpg", "bonedo review: rear wall and top from behind, 4174 px", 0.4),
    ("FRONT", "googleapis_Front_VCI_400.jpg", "bonedo review: front wall and top from the front, 4272 px", 0.4),
    ("LEFT", "googleapis_Seitenansicht_Vestax_VCI_40021.jpg", "bonedo review: left end wall and front left corner, 4272 px", 0.8),
    ("RIGHT", "djworx_vci400_44.jpg", "DJ WORX review: right end wall, front right corner, 2000 px", 1.0),
    (
        "ANGLE",
        "sera_vestax-vci-400-top-down-angle-xl.jpg",
        "Serato hardware page: top and front edge from the front, 1800 px",
        0.4,
    ),
    ("HERO", "djworx_VCI400_Hero_Final.jpg", "DJ WORX review: whole top from the front left, 2048 px", 0.3),
    (
        "USEDREAR",
        "marktplaats_8511519e-fb55-4fbe-b2bf-be75d7a6ad0a.jpg",
        "used unit: rear wall and top from behind and above, 1600 px",
        0.6,
    ),
    (
        "USEDFRONT",
        "marktplaats_ceda2ba4-bee2-4a30-a3d6-9d7bdbbd89f0.jpg",
        "used unit: front wall and top from the front and above, 1600 px",
        0.6,
    ),
    (
        "UNDER",
        "yimg_i-img1200x1097-17889487026804mm7lhb59655.jpg",
        "used VCI-400TR (same body): underside nearly straight from below, 1200 px",
        1.5,
    ),
    (
        "UNDER2",
        "djworx_mini-innofader_15.jpg",
        "DJ WORX fader article: underside of a VCI-400 with one corner guard and foot, 2048 px",
        1.5,
    ),
    (
        "HATCH",
        "googleapis_Modul1_Vestax_VCI_40024.jpg",
        "bonedo review: underside with service hatch and front wall, 4272 px",
        1.5,
    ),
    ("HATCHIN", "googleapis_Modul2_Vestax_VCI_40025.jpg", "bonedo review: hatch open, fader boards", 2.0),
    ("INSIDE", "djworx_mini-innofader_9.jpg", "DJ WORX fader article: faceplate taken off", 2.0),
    ("CAPS", "djworx_mini-innofader_38.jpg", "DJ WORX fader article: crossfader cap on its slot", 0.5),
    ("JOG", "googleapis_Jogwheel1_Vestax_VCI_40016.jpg", "bonedo review: jog wheel close, 3008 px", 0.5),
    (
        "FILTER",
        "googleapis_Filterpoti_Vestax_VCI_40015.jpg",
        "bonedo review: red filter knobs, browser knob and keys close, 2754 px",
        0.5,
    ),
    ("SHAFT", "googleapis_Filterstift_Vestax_VCI_40023.jpg", "bonedo review: filter knob taken off, its shaft", 1.0),
    ("MINI", "googleapis_Minifader_Vestax_VCI_40030.jpg", "bonedo review: small fader in the middle, tall knobs, 4272 px", 0.5),
    ("LIT", "googleapis_Colorfader.jpg", "bonedo review: lit fader slots and meter, 3008 px", 0.5),
    (
        "MIC",
        "googleapis_Mike_Vestax_VCI_400.jpg",
        "bonedo review: MIC inputs, LEVEL knobs, lock slot, corner guard, 4272 px",
        0.6,
    ),
    ("LINE", "djworx_vci400_41.jpg", "DJ WORX review: line inputs and tall knobs from behind, 2000 px", 0.6),
    ("MODE", "googleapis_Modeselect_VCI_400.jpg", "bonedo review: MODE slide switch in the front wall, 4272 px", 0.5),
    ("PITCH", "googleapis_Pitchfader_Vestax_VCI_40022.jpg", "bonedo review: tempo fader close, 4272 px", 0.5),
    ("KEYS", "googleapis_Tastenreihe_Vestax_VCI_40017.jpg", "bonedo review: transport keys close, 3008 px", 0.5),
    ("POT", "digitaldjtips_vestax-vci-400-review-knobs.jpg", "Digital DJ Tips review: tall knob taken off", 1.0),
):
    P.source(key, f, title=title, tag="photo", tol=tol)
P.source(
    "BONEDO",
    "page/bonedo_vestax-vci-400.html",
    title="bonedo.de review, 17 February 2012: size, weight, fader travel, jog size, sockets",
    kind="page",
)
P.source(
    "KORN",
    "page/musikhaus-korn_59349.html",
    title="Musikhaus Korn shop page of the VCI-400DJ (same body): size with knobs, weight, power",
    kind="page",
)
P.source(
    "DJWORX",
    "page/djworx_review-vestax-vci-400-controller-part-1.html",
    title="DJ WORX review, part 1: build, 3 mm upper chassis",
    kind="page",
)
P.source(
    "DJTT",
    "page/djtechtools_vestax-vci-400-exclusive-video-and-photos.html",
    title="DJ TechTools, 30 September 2011: first pictures and features",
    kind="page",
)

FIT = "TOP+HERO+FRONT+REAR"
ph = lambda v, what, tol=0.3, src=FIT: photo(v, src, what, tol)
OFF = 0.5  # the corner guards stand this far beyond the faceplate
X = lambda v, tol=0.3, src="TOP+TOPLIT", what="read on the picture laid flat on its plane": photo(
    round(v + OFF, 2), src, what, tol
)
Y = X
WHITE, GREY, RED = "#f1f2ee", "#707c80", "#c81a2b"
turned = lambda rz: [[round(r, 2), round(z, 2)] for r, z in rz]

# ---- 2. body ---------------------------------------------------------------------------------------------------------------
W = pub(457.0, "BONEDO", "457 x 328 x 61 mm, controls included; the shop page says the same")
D = ph(312.4, "corner guards front to rear; the faceplate is 311.4", 0.6, "TOPFAR+TOP")
H = ph(
    40.2,
    "desk to the top face: mirror image of the rear wall in the table (40.0) and foot line of the straight rear picture (40.1 to 40.8)",
    0.8,
    "REAR+REARSTR",
)
FOOT = est(1.3, "the rubber pads stand a little out of their metal ring; seen only as a dark line", 0.6)
WL, DL, Hf = float(W), float(D), float(H)
PW, PD, PT = 456.0, 311.4, 3.0  # faceplate
P.identity = dict(
    brand="Vestax",
    model="VCI-400",
    maker="Vestax Corporation",
    category="controller",
    decks=2,
    layers=4,
    mixer_channels=4,
    year_released=pub(2011, "DJTT", "first pictures 30 September 2011; the rear label says Made in Malaysia"),
    status="discontinued",
    naming='Show it as "in the style of a 4-channel DJ controller with eight pads on each deck"; never as the maker\'s product.',
    colours=["black faceplate, champagne corner guards, red filter knobs (this packet)"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=ph(8.5, "corner of the faceplate and of the guards seen from above", 0.5, "TOPFAR+TOP"),
    published=dict(
        width_mm=W,
        depth_mm=pub(328.0, "BONEDO", "controls included: from the tips of the rear LEVEL knobs to the tips of the front knobs"),
        height_mm=pub(61.0, "BONEDO", "controls included"),
        weight_kg=pub(4.5, "BONEDO"),
    ),
    measured=dict(
        faceplate_w_mm=ph(PW, "used as the scale of all pictures: the published width less the guards", 0.8, "TOPFAR"),
        faceplate_d_mm=ph(PD, "from the scale of the width", 0.6, "TOPFAR+TOPLIT"),
        rear_knob_tips_y_mm=ph(
            -13.0,
            "tips of the four rear LEVEL knobs, on three pictures laid flat at their height; the pointer rib 0.5 further",
            0.6,
            "TOP+TOPLIT+TOPFAR",
        ),
        front_knob_tips_y_mm=ph(318.2, "tip of a front knob when pulled out", 0.8, "TOPLIT"),
        tallest_knob_above_desk_mm=ph(59.3, "red filter knobs and light TRIM knobs", 1.0),
    ),
    feet=dict(count=4, shape="octagon", across_mm=24, centres_mm=[[32, 33], [425, 33], [32, 284], [425, 284]]),
    engine=dict(
        body_color="#2c2d30",
        face_color="#1c1c1e",
        top_color="#17171a",
        legend_color=WHITE,
        legend_dim_color="#c9cbc6",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="faceplate",
        material="aluminium, 3 mm (shop page: thick aluminium face panel; review: 3 mm)",
        finish="black, matt to satin, white, grey and red print",
        color="#17171a",
        src="KORN+DJWORX",
    ),
    dict(
        part="case",
        material="sheet metal with pressed fields (review: full metal chassis)",
        finish="black-grey, matt paint",
        color="#2c2d30",
        src="DJWORX",
    ),
    dict(
        part="corner guards",
        material="die-cast metal (shop page: die-cast corners)",
        finish="champagne, satin",
        color="#cbbfae",
        src="KORN+BONEDO",
    ),
    dict(part="filter knobs", material="aluminium (bonedo)", finish="red anodised, satin", color="#c0172a", src="BONEDO"),
    dict(
        part="pads and small keys",
        material="hard plastic, translucent",
        finish="milky white, matt",
        color="#e9ebec",
        src="DJWORX",
    ),
    dict(
        part="transport keys",
        material="soft rubber, translucent",
        finish="milky white, matt",
        color="#e9ebec",
        src="DJWORX+BONEDO",
    ),
    dict(part="jog ring", material="clear acrylic", finish="polished, bluish edge", color="#8d98ad", src="BONEDO"),
]
P.specs = dict(
    power="mains adaptor DC 7.5 V 1000 mA (printed on the rear) or USB",
    usb="USB type B",
    audio="24 bit / 48 kHz, four in, four out (bonedo)",
    weight_kg=pub(4.5, "BONEDO"),
    jog=pub(125, "BONEDO", "jog wheel diameter"),
    tempo_travel_mm=pub(60, "BONEDO"),
    channel_fader_travel_mm=pub(45, "BONEDO"),
    crossfader="sits in a service hatch on the underside and can be exchanged",
    overlays="printed foil sheets for the keys are in the box, the faceplate itself names few keys",
    works_without_computer="yes, as a mixer",
)
P.io = [
    dict(panel="rear", what="MIC 1 and MIC 2, XLR / 6.35 mm combination, each with LEVEL knob", count=2),
    dict(panel="rear", what="slide switches MIC ROUTING and INPUT ROUTING (DIRECT / DECK C/D)", count=2),
    dict(panel="rear", what="LINE 1 and LINE 2, RCA pairs, each with LEVEL knob", count=2),
    dict(panel="rear", what="MASTER OUT, 6.35 mm R and L", count=2),
    dict(panel="rear", what="MASTER OUT (BAL.), XLR male R and L", count=2),
    dict(panel="rear", what="DC in, power switch, USB type B, lock slot", count=1),
    dict(panel="front", what="phones 6.35 mm", count=1),
]
P.check("channel fader: outer lines of the printed scale against the published travel", 45.0, 45.0, "TOP against BONEDO", 1.5)
P.check("tempo fader: outer lines of the printed scale against the published travel", 60.1, 60.0, "TOP against BONEDO", 1.5)
P.check(
    "depth from the rear LEVEL knobs to a front knob that is popped out", 331.2, 328.0, "TOP+TOPLIT+TOPFAR against BONEDO", 1.5
)
P.check("jog wheel: clear ring against the published diameter", 126.0, 125.0, "HERO+FRONT+REAR against BONEDO", 1.5)
P.check("height with the knobs", 59.3, 61.0, "REAR+REARSTR against BONEDO", 4.0)

# ---- 3. case pieces --------------------------------------------------------------------------------------------------------
RW, FW = 3.3, 307.0  # y of the rear steel panel and of the front wall
ZB, ZR = 5.7, 1.9  # underside in front and behind, above the desk
mid = DL / 2
HOLES = [(127.3, -18.0, 11.0), (99.6, -18.0, 11.0)] + [
    (x, -24.4, 5.85) for x in (250.9, 236.2, 203.4, 188.6)
]  # balanced outputs and the round openings of the RCA sockets: x, z, r
UJ = [
    (68.5, 212.0, [(84.0, 167.5), (116.0, 206.0), (78.0, 256.0), (32.2, 218.0)]),
    (387.5, 212.5, [(397.0, 168.0), (344.0, 219.0), (395.0, 259.0), (432.3, 206.6)]),
]  # underside, plate frame: field under each jog wheel and its four holes
ux = lambda x: round(x + OFF - WL / 2, 2)
uy = lambda y: round(y + OFF - mid, 2)
circ = lambda x, y, r: [
    [round(ux(x) + r * math.cos(math.radians(6 * i)), 2), round(uy(y) + r * math.sin(math.radians(6 * i)), 2)] for i in range(60)
]
slotted = lambda x0, x1, y0, y1: [
    [
        round(ux(cx) + (y1 - y0) / 2 * math.cos(math.radians(a)), 2),
        round(uy((y0 + y1) / 2) + (y1 - y0) / 2 * math.sin(math.radians(a)), 2),
    ]
    for cx, s0 in ((x1 - (y1 - y0) / 2, -90), (x0 + (y1 - y0) / 2, 90))
    for a in range(s0, s0 + 181, 15)
]
PRESSED = [dict(xy=circ(x, y, 52.5), holes=[circ(x, y, 33.8)], h=2.0, at=[0, 0, ZB - 1.0], cut=True) for x, y, _ in UJ]
PRESSED += [
    dict(
        xy=[[ux(98), uy(154)], [ux(358), uy(154)], [ux(343), uy(172)], [ux(113), uy(172)]], h=2.0, at=[0, 0, ZB - 1.0], cut=True
    ),
    dict(xy=slotted(47.0, 415.0, 122.0, 141.0), h=2.0, at=[0, 0, ZB - 1.0], cut=True),
]
PRESSED += [dict(cyl=[7.0, 6.0], at=[ux(x), uy(y), ZB - 1.0], cut=True) for _, _, L in UJ for x, y in L]
PRESSED += [
    dict(cyl=[5.5, 1.0], at=[ux(x), uy(y), z - 0.4]) for x, y, z in ((307.0, 83.5, ZR), (148.0, 84.0, ZR), (87.0, 285.0, ZB))
]
SIDE = [(4.3, ZR), (99.7, ZR), (109.9, ZB), (302.0, ZB), (FW, 11.2), (FW, 31.7), (311.0, 37.2), (4.3, 37.2)]
PTS = [
    (18, ZR),
    (WL - 18, ZR),
    (WL - 14, ZB),
    (WL - 5, 11.2),
    (WL - 5, 31.7),
    (WL - 1.5, 37.2),
    (1.5, 37.2),
    (5, 31.7),
    (5, 11.2),
    (14, ZB),
]
hx = lambda p: [round(p[0] - WL / 2, 2), p[1]]
hy = lambda p: [round(p[0] - mid, 2), p[1]]
WIN = [
    (29.7, 0.0),
    (282.0, 0.0),
    (284.0, -2.0),
    (284.0, -17.0),
    (286.0, -19.0),
    (42.0, -19.0),
]  # recess in the end walls: y, z from its upper edge
win = [[round(y - mid, 2), round(30.2 + z, 2)] for y, z in WIN]
P.part(
    "case_shell",
    "Case, metal chassis",
    "chassis",
    dict(
        w=ph(454.0, "just under the faceplate; the guards hide its corners", 1.5, "FRONT+REAR"),
        d=ph(306.7, "rear steel panel to the upper edge of the front wall", 1.0, "REAR+FRONT"),
        h=ph(37.2, "desk to the lower face of the faceplate", 0.8),
    ),
    look=dict(type="chassis"),
    dims=dict(
        front_wall_behind_plate_edge=ph(4.9, "front wall, from two pictures of the same knob holes", 0.6, "FRONT+LEFT+USEDFRONT"),
        rear_wall_behind_plate_edge=ph(2.8, "rear steel panel", 1.4, "REAR+REARSTR"),
        end_wall_behind_plate_edge=est(4.5, "taken as at the front; the only end pictures look along the wall", 2.0),
        front_wall_z0=ph(11.2, "lower edge of the upright front wall", 0.5, "FRONT"),
        front_wall_z1=ph(31.7, "a bright slanted band runs above it, up to the faceplate", 0.5, "FRONT"),
        underside_front_z=ph(ZB, "underside in front of the step", 0.8, "FRONT"),
        underside_rear_z=ph(ZR, "lower edge of the rear frame", 0.8, "REAR+REARSTR"),
        step_y0=ph(99.7, "slanted step across the underside", 2.0, "UNDER"),
        step_y1=ph(109.9, "slanted step across the underside", 2.0, "UNDER"),
        end_recess_z0=ph(11.2, "long recess in each end wall", 1.5, "LEFT"),
        end_recess_z1=ph(30.2, "long recess in each end wall", 1.5, "LEFT"),
        end_recess_y0=ph(29.7, "rear upper corner of the recess; its rear edge is slanted", 3.0, "LEFT"),
        end_recess_y1=ph(286.0, "front end of the recess", 3.0, "LEFT"),
        field_outer_r=ph(52.5, "pressed field under each jog wheel, outer edge", 1.5, "UNDER+UNDER2+HATCH"),
        field_inner_r=ph(33.8, "its inner edge; the round middle lies level with the underside again", 1.5, "UNDER+UNDER2"),
        field_centres=ph(319.0, "from one field to the other, middles at x 69.0 and 388.0, y 212.7", 1.5, "UNDER+UNDER2+HATCH"),
        field_hole_dia=ph(7.0, "four holes in each field, about 45 from its middle", 1.0, "UNDER+UNDER2"),
        band_y0=ph(154.5, "a pressed band joins both fields", 2.0, "UNDER+UNDER2"),
        band_y1=ph(172.5, "a pressed band joins both fields", 2.0, "UNDER+UNDER2"),
        long_field_w=ph(368.0, "long pressed field with round ends, x 47.5 to 415.5", 2.0, "UNDER+UNDER2"),
        long_field_d=ph(19.0, "y 122.5 to 141.5", 1.5, "UNDER+UNDER2"),
        press_depth=est(1.0, "narrow bright and dark edges", 0.5),
        end_recess_depth=est(2.5, "dark band under a bright slanted edge", 1.0),
        wall_t=est(1.5, "usual sheet metal of a full metal chassis", 0.5),
        **{
            "pocket_w": est(446.0, "open inside under the faceplate", 4),
            "pocket_d": est(296.0, "open inside under the faceplate", 4),
            "pocket_depth": est(27.0, "room for the boards", 4),
        },
    ),
    profile=dict(
        kind="solids",
        base="the desk",
        c="photo",
        src="FRONT+REAR+LEFT+UNDER",
        tol=1.0,
        solids=[
            dict(pts=[hx(p) for p in PTS], d=400, within=dict(side=[hy(p) for p in SIDE], w=WL)),
            dict(side=win, w=5.0, at=[-WL / 2 + 5.0, 0, 0], cut=True),
            dict(side=win, w=5.0, at=[WL / 2 - 5.0, 0, 0], cut=True),
        ]
        + [
            dict(
                cyl=[2 * r, 20], at=[round(x + OFF - WL / 2, 2), round(22 - mid, 2), round(Hf + z, 2)], axis=[0, -1, 0], cut=True
            )
            for x, z, r in HOLES
        ]
        + PRESSED,
    ),
    material="sheet metal (review: full metal chassis)",
    colour="#2c2d30",
    finish="black-grey, matt paint, faint grain",
    detail=[
        "Front wall upright with a slanted band to the faceplate above and a slanted foot below.",
        "Each end wall has a long shallow recess with a slanted rear end.",
        "The rear third of the underside stands 3.8 mm lower than the rest; a slanted step leads up.",
        "Pressed fields on the underside: a ring under each jog wheel with four round holes, a band that joins the two rings in front of the step, and a long one with round ends.",
    ],
    refs=[
        ("LEFT", "left end wall"),
        ("RIGHT", "right end wall and front corner"),
        ("HATCH", "front wall and underside"),
        ("FRONT", "front wall"),
        ("UNDER", "whole underside"),
        ("INSIDE", "open case from above"),
    ],
    build=[
        "Body that the front and the end outline share.",
        "Cut the recess in both ends.",
        "Hollow it under the faceplate.",
        "Press the fields of the underside about 1 mm deep, with soft edges.",
    ],
    unknown=["wall thickness and ribs", "exact place of the end walls"],
)
P.part(
    "faceplate",
    "Faceplate (upper chassis)",
    "plate",
    dict(
        w=ph(PW, "edge to edge", 0.8, "TOPFAR"),
        d=ph(PD, "edge to edge", 0.6, "TOPFAR"),
        h=pub(PT, "DJWORX", "3 mm thick upper chassis; the straight rear picture gives 3.4"),
        corner_r=ph(8.5, "corner", 0.5, "TOPFAR"),
    ),
    look=dict(type="plate"),
    dims=dict(
        edge_bevel=ph(1.2, "bright bevel along the edge", 0.4, "TOP"),
        screw_count=photo(14, "TOPLIT", "4 at the corners, 10 black ones", 0),
    ),
    material="aluminium, 3 mm",
    colour="#17171a",
    finish="black, matt to satin, slightly reflecting at low angles; print in white, grey and red",
    detail=[
        "One flat plate over the whole top; it stands out over all four walls.",
        "Four bright socket head screws at the corners go through the plate into the corner guards.",
        "Ten black countersunk screws.",
    ],
    refs=[
        ("TOP", "outline, screws, printing"),
        ("TOPLIT", "the same, lit"),
        ("REARSTR", "its edge from behind"),
        ("INSIDE", "unit without it"),
    ],
    build=["Flat plate with corner radius and bevel.", "Openings for every control.", "Screen print."],
    unknown=["back side"],
)
xz = lambda L, cx, cz: [[round(cx - x, 2), round(cz - z, 2)] for x, z in L]  # seen from behind: x runs to the left, y down
RP = [(26.9, 36.8), (432.5, 36.8), (426.7, 5.4), (32.4, 5.4)]
RF = [(23.6, 37.2), (435.6, 37.2), (428.6, 1.9), (30.2, 1.9)]
RCX, RCZ = 229.6, 20.0
P.part(
    "rear_frame",
    "Frame round the rear panel",
    "panel",
    dict(
        w=ph(412.0, "upper edge, outside", 1.0, "REARSTR"),
        d=ph(35.3, "height", 0.8, "REARSTR+REAR"),
        h=est(1.6, "it stands a trace out over the panel", 0.6),
    ),
    look=dict(type="panel"),
    dims=dict(
        end_slant=ph(6.5, "both ends lean inward toward the desk by this much", 1.0, "REARSTR"),
        bar_h=ph(3.5, "bar under the panel", 0.5, "REARSTR"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=xz(RF, RCX, RCZ), holes=[xz(RP, RCX, RCZ)], h=1.6)],
        base="rear wall of the shell",
        c="photo",
        src="REARSTR",
        tol=0.6,
    ),
    material="part of the metal case",
    colour="#34353a",
    finish="black-grey, matt",
    refs=[("REARSTR", "frame and panel straight on"), ("MIC", "slanted end of the frame"), ("REAR", "frame from behind")],
    build=["Trapezoid ring, one piece with the shell."],
    unknown=["how far it stands out"],
)
P.part(
    "rear_panel",
    "Rear panel",
    "panel",
    dict(
        w=ph(405.6, "upper edge", 1.0, "REARSTR"),
        d=ph(31.4, "height, z 5.4 to 36.8", 0.6, "REARSTR"),
        h=est(1.0, "usual sheet", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(lower_edge_w=ph(394.3, "lower edge", 1.0, "REARSTR")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=xz(RP, RCX, RCZ),
                holes=[
                    [
                        [
                            round(RCX - x - OFF + r * math.cos(math.radians(a)), 2),
                            round(RCZ - Hf - z + r * math.sin(math.radians(a)), 2),
                        ]
                        for a in range(0, 360, 10)
                    ]
                    for x, z, r in HOLES
                ],
                h=1.0,
            )
        ],
        base="rear wall of the shell",
        c="photo",
        src="REARSTR",
        tol=0.6,
    ),
    material="metal sheet (est)",
    colour="#18181b",
    finish="black, satin, light grey print",
    detail=["Four screws along its upper edge; the sockets have their own."],
    refs=[("REARSTR", "straight on"), ("REAR", "all sockets"), ("MIC", "left part as seen from behind"), ("LINE", "middle")],
    build=["Trapezoid sheet inside the frame.", "Holes for every socket."],
    unknown=["thickness"],
)
# corner guard: rear left one; its middle lies 23.5 mm from both outer edges
q0 = 23.5
prism = lambda: dict(
    inset=[[11.0, 1.0], [0.6, 9.5], [0, 14], [0, 36.9]], w=WL, d=DL, r=9.0, at=[round(WL / 2 - q0, 2), round(DL / 2 - q0, 2), 0]
)
ARM = [(-1, 36.9), (10.0, 36.9), (16.0, 10.2), (22.5, 6.0), (22.5, 0), (-1, 0)]
octa = lambda a: [
    [round(a * u, 2), round(a * v, 2)]
    for u, v in ((-0.414, -1), (0.414, -1), (1, -0.414), (1, 0.414), (0.414, 1), (-0.414, 1), (-1, 0.414), (-1, -0.414))
]
fc = 32.0 - q0
P.part(
    "corner_guard",
    "Corner guard with foot ring",
    "panel",
    dict(
        w=ph(47.0, "outer edge to the far side of its foot ring", 2.0, "UNDER2"),
        d=ph(47.0, "the same along the other wall", 2.0, "UNDER2"),
        h=ph(36.9, "foot ring to the faceplate", 0.8, "FRONT+REAR"),
    ),
    look=dict(type="panel"),
    dims=dict(
        wide_top=ph(10.0, "width on the wall under the faceplate", 0.6, "FRONT+REAR"),
        wide_low=ph(16.0, "width on the wall 10 mm above the desk; the inner edge is slanted", 0.8, "FRONT+REAR"),
        outer_r=ph(9.0, "round upright corner", 1.0, "TOPFAR"),
        foot_chamfer=ph(11.0, "its lower end is cut away at an angle", 1.5, "FRONT+REAR"),
        ring_across=ph(30.0, "octagon ring, flat to flat", 1.0, "UNDER2+UNDER"),
        ring_hole=ph(24.0, "rubber pad inside it", 1.0, "UNDER2+UNDER"),
        ring_centre_from_edge=ph(32.0, "from both outer edges", 1.5, "UNDER2+UNDER"),
        screw_from_edge=ph(19.5, "one screw between corner and ring", 1.5, "UNDER2"),
    ),
    profile=dict(
        kind="solids",
        base="0.0 = the desk",
        c="photo",
        src="FRONT+REAR+UNDER2",
        tol=1.0,
        solids=[
            dict(prism(), within=dict(pts=[[round(a - q0, 2), z] for a, z in ARM], d=26, at=[0, -13 - q0 + 13, 0])),
            dict(prism(), within=dict(side=[[round(a - q0, 2), z] for a, z in ARM], w=26, at=[-q0, 0, 0])),
            dict(
                xy=[[round(a - q0, 2), round(b - q0, 2)] for a, b in ((8, 14), (14, 8), (27, 21), (21, 27))],
                h=2.6,
                at=[0, 0, 1.6],
            ),
            dict(xy=octa(15.0), holes=[octa(12.0)], h=2.9, at=[fc, fc, 1.3]),
        ],
    ),
    material="die-cast metal",
    colour="#cbbfae",
    finish="champagne, satin",
    detail=[
        "One piece: it wraps the upright corner, bends under the case and ends in an octagon ring that holds a rubber pad.",
        "The bright socket head screw of the faceplate goes into it from above, a Phillips screw from below.",
    ],
    refs=[
        ("UNDER2", "guard from below"),
        ("MIC", "guard beside the rear panel"),
        ("RIGHT", "guard at the front right"),
        ("FRONT", "both front guards"),
        ("USEDFRONT", "both front guards"),
    ],
    build=[
        "Rounded corner with the slanted inner edges.",
        "Cut the lower end away at an angle.",
        "Bent arm and octagon ring below.",
    ],
    unknown=["wall thickness (hidden behind the visible faces)"],
)
P.part(
    "foot",
    "Rubber foot, octagon",
    "foot",
    dict(
        w=ph(24.0, "flat to flat", 1.0, "UNDER2+UNDER"),
        d=ph(24.0, "flat to flat", 1.0, "UNDER2+UNDER"),
        h=est(4.0, "sits in the ring of the corner guard", 1.0),
    ),
    look=dict(type="foot"),
    profile=dict(kind="solids", solids=[dict(xy=octa(11.95), h=4.0)], base="the desk", c="photo", src="UNDER2+UNDER", tol=1.0),
    material="rubber",
    colour="#17171a",
    finish="matt, fine grain",
    refs=[("UNDER2", "front right foot from below"), ("UNDER", "two feet from below"), ("USEDFRONT", "stand on the table")],
    build=["Octagon pad inside the metal ring."],
    unknown=["its full thickness"],
)
HA = [
    (130.0, 185.5),
    (329.5, 185.5),
    (329.5, 292.5),
    (286.0, 292.5),
    (286.0, 301.8),
    (171.5, 301.8),
    (171.5, 292.5),
    (130.0, 292.5),
]
hc = (229.75, 243.65)
P.part(
    "service_hatch",
    "Service hatch",
    "panel",
    dict(
        w=ph(199.5, "x 130 to 329.5", 1.5, "UNDER+HATCH"),
        d=ph(116.3, "y 185.5 to the front foot of the case", 1.5, "UNDER+HATCH"),
        h=est(2.5, "its face lies level with the underside", 0.7),
    ),
    look=dict(type="panel"),
    dims=dict(
        tongue_w=ph(114.5, "the part that reaches the front wall", 1.0, "FRONT+HATCH"),
        front_lip_top_z=ph(11.2, "the lip on the front wall", 0.5, "FRONT"),
        corner_r=ph(10, "rear corners", 1.5, "UNDER"),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[round(x - hc[0], 2), round(y - hc[1], 2)] for x, y in HA], h=2.5)],
        base="0.3 mm under the underside",
        c="photo",
        src="UNDER+HATCH",
        tol=1.5,
    ),
    material="sheet metal",
    colour="#2e2f33",
    finish="as the case",
    detail=[
        "Five Phillips screws in countersunk rings.",
        "A small notch in the middle of its rear edge.",
        "It carries both channel fader boards; the crossfader sits in the bay behind its tongue.",
        "Its tongue bends up the slanted foot of the front wall.",
    ],
    refs=[("HATCH", "closed"), ("HATCHIN", "open"), ("UNDER", "from below"), ("FRONT", "its lip in the front wall")],
    build=["Flat cover with a tongue to the front.", "0.3 mm gap all round."],
    unknown=["thickness"],
)
P.part(
    "rating_label",
    "Rating label",
    "label",
    dict(w=ph(90.0, "x 181.5 to 271.5", 1.5, "UNDER"), d=ph(52.0, "y 47.5 to 99.5", 1.5, "UNDER"), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    material="film sticker",
    colour="#1b1b1d",
    finish="black with white print",
    detail=["Model name, licence marks and warnings. Leave the logos and the maker's name out."],
    refs=[("UNDER", "label"), ("UNDER2", "label")],
    build=["Thin black label with plain grey lines."],
)


# ---- screws ----------------------------------------------------------------------------------------------------------------
def pan(d, h, slot, w=0.9):
    r = d / 2
    return [
        dict(
            rz=[
                [0, 0],
                [r, 0],
                [r, round(h * 0.35, 2)],
                [round(r * 0.86, 2), round(h * 0.78, 2)],
                [round(r * 0.55, 2), h],
                [0, h],
            ]
        ),
        dict(box=[slot, w, h], r=0.2, at=[0, 0, round(h * 0.4, 2)], turn=45, cut=True),
        dict(box=[w, slot, h], r=0.2, at=[0, 0, round(h * 0.4, 2)], turn=45, cut=True),
    ]


def screw(id, name, d, h, slot, colour, finish, refs, detail, src, dims=None):
    P.part(
        id,
        name,
        "screw",
        dict(dia=d, h=h),
        look=dict(type="screw"),
        dims=dict(cross_w=ph(slot, "cross recess", 0.4, src), **(dims or {})),
        profile=dict(
            kind="solids", solids=pan(float(d), float(h), slot), base="the surface it stands on", c="photo", src=src, tol=0.4
        ),
        material="steel",
        colour=colour,
        finish=finish,
        detail=detail,
        refs=refs,
        build=["Head with a cross recess.", "Turn each one to another angle."],
        unknown=["thread, length"],
    )


hexa = lambda r: [
    [round(r * math.cos(math.radians(60 * i + 30)), 2), round(r * math.sin(math.radians(60 * i + 30)), 2)] for i in range(6)
]
P.part(
    "corner_screw",
    "Corner screw, socket head",
    "screw",
    dict(dia=ph(6.8, "head", 0.3, "TOP+LEFT"), h=ph(2.3, "head above the faceplate", 0.3, "TOP+LEFT+HERO")),
    look=dict(type="screw", style="hex_socket"),
    dims=dict(
        socket_af=ph(3.1, "hexagon socket", 0.4, "TOP"),
        seat_dia=ph(8.4, "dark round seat in the faceplate", 0.4, "TOP+TOPLIT"),
        opening_dia=ph(8.4, "seat", 0.4, "TOP+TOPLIT"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[0, 0], [3.4, 0], [3.4, 1.6], [3.0, 2.1], [2.5, 2.3], [0, 2.3]])),
            dict(xy=hexa(1.75), h=2, at=[0, 0, 0.8], cut=True),
        ],
        base="top face",
        c="photo",
        src="TOP+LEFT",
        tol=0.3,
    ),
    material="nickel-plated steel",
    colour="#b9b6b0",
    finish="bright, fine straight knurl round its side",
    detail=["Knurled cylinder head with a rounded edge, half sunk in a round seat."],
    refs=[("LEFT", "front left one from the side"), ("TOP", "all four"), ("RIGHT", "front right one")],
    build=["Cylinder head with knurl and hexagon socket."],
    unknown=["thread"],
)
screw(
    "panel_screw",
    "Faceplate screw",
    ph(5.6, "head in its seat", 0.3, "TOP+TOPLIT"),
    est(0.4, "sunk in a round seat, almost level", 0.4),
    3.2,
    "#2a2a2c",
    "black zinc, slightly glossy",
    [("TOPLIT", "ten screws"), ("MODE", "one close"), ("FILTER", "one close")],
    ["Black, Phillips, in a round seat 7 mm wide."],
    "TOP+TOPLIT",
)
screw(
    "rear_screw",
    "Rear panel screw",
    ph(5.6, "head", 0.3, "REARSTR"),
    est(1.8, "usual pan head", 0.5),
    3.2,
    "#3a3a3e",
    "dark zinc",
    [("REARSTR", "twelve screws"), ("MIC", "close")],
    ["Four hold the panel, eight the XLR sockets."],
    "REARSTR",
)
screw(
    "bottom_screw",
    "Underside screw",
    ph(6.5, "head", 0.8, "UNDER+HATCH"),
    est(0.6, "sunk in a countersunk ring", 0.5),
    3.6,
    "#38383a",
    "black zinc",
    [
        ("HATCH", "five in the hatch"),
        ("UNDER", "five in the hatch, three at the rear edge"),
        ("UNDER2", "one in the corner guard"),
    ],
    ["Phillips."],
    "UNDER+HATCH",
)


# ---- keys ------------------------------------------------------------------------------------------------------------------
def key(
    id,
    name,
    w,
    d,
    h,
    r,
    refs,
    kind="button",
    look=None,
    light="#f6f2ea",
    gap=0.5,
    detail=(),
    bev=0.5,
    tol=0.3,
    mat="hard translucent plastic, milky (DJ WORX review)",
):
    P.part(
        id,
        name,
        kind,
        dict(
            w=ph(w, "mean of all keys of this kind on two pictures", tol, "TOP+TOPLIT"),
            d=ph(d, "mean of all keys of this kind on two pictures", tol, "TOP+TOPLIT"),
            h=ph(h, "top above the faceplate, box laid over five pictures", 0.4),
            corner_r=ph(r, "corner", 0.4, "TOP"),
        ),
        look=dict(dict(type="button", style="rect lit_full"), **(look or {})),
        dims=dict(
            opening_w=ph(w + gap, "dark gap round the key", 0.3, "TOP+TOPLIT"),
            opening_d=ph(d + gap, "dark gap round the key", 0.3, "TOP+TOPLIT"),
            opening_corner_r=ph(r + 0.2, "follows the key", 0.4, "TOP"),
            top_edge_r=est(bev, "soft edge", 0.3),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    inset=[[0, 0], [0, round(h - bev, 2)], [round(bev * 0.35, 2), round(h - bev * 0.3, 2)], [bev, h]],
                    w=w,
                    d=d,
                    r=r,
                )
            ],
            base="top face",
            c="photo",
            src=FIT,
            tol=0.4,
        ),
        material=mat,
        colour="#e9ebec",
        finish="matt, milky white",
        light=dict(colour=light, where="whole key"),
        detail=list(detail),
        motion=dict(kind="press", axis="z", travel_mm=est(0.6, "key over a small switch", 0.4)),
        refs=refs,
        build=["Rounded box with a soft top edge.", "Opening 0.25 mm larger all round."],
    )


key(
    "key_small",
    "Small square key",
    8.5,
    8.4,
    0.9,
    1.0,
    [("TOP", "all of them"), ("FILTER", "close"), ("INSIDE", "white key bodies on the board")],
)
key(
    "key_wide",
    "Wide key (SYNC, PFL, MASTER CUE, lower pads)",
    15.3,
    8.2,
    1.0,
    1.0,
    [("TOP", "all of them"), ("FILTER", "SYNC and PFL close"), ("ANGLE", "lower pads")],
)
key(
    "pad",
    "Pad",
    18.2,
    16.0,
    1.2,
    0.9,
    [("TOP", "sixteen pads"), ("TOPLIT", "lit, right deck pink"), ("ANGLE", "from the front"), ("INSIDE", "pads on the board")],
    kind="pad",
    look=dict(type="performance_pad", style="pad_rgb", photo_color="#e9ebec"),
    light="#f9c9cf",
    detail=["Lights in several colours; pink and white on the maker's picture."],
)
key(
    "key_transport",
    "Transport key",
    18.6,
    16.0,
    1.6,
    2.8,
    [("KEYS", "six keys close"), ("TOP", "twelve keys"), ("MODE", "two keys close"), ("INSIDE", "keys on the board")],
    detail=["Larger corner radius than the pads, slightly domed.", "Soft rubber feel, a muted click."],
    bev=0.8,
    mat="soft translucent rubber, milky (DJ WORX review, bonedo)",
)

# ---- knobs ------------------------------------------------------------------------------------------------------------------
BODY = turned([[0, 2.4], [6.55, 2.4], [6.3, 3.4], [5.75, 6.5], [5.45, 11], [5.3, 16.0], [5.15, 17.4], [4.6, 18.2], [0, 18.3]])
DECA = lambda r, h: dict(
    xy=[[round(r * math.sin(math.radians(36 * i)), 3), round(-r * math.cos(math.radians(36 * i)), 3)] for i in range(10)], h=h
)


def tall(id, name, colour, refs, detail, plus=0.0):
    b = [[r, round(z + (plus if z > 3 else 0), 2)] for r, z in BODY]
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=ph(14.2, "white collar", 0.2),
            h=ph(18.3 + plus, "flat top above the faceplate", 0.5),
            top_dia=ph(10.3, "flat top with its rounded edge", 0.4),
        ),
        look=dict(type="knob", style="pointer ring faceted", cap_color=colour, body_color=colour, skirt_dia=14.2),
        dims=dict(
            ring_dia=ph(14.2, "white collar", 0.2),
            ring_h=ph(2.4, "white collar", 0.3),
            body_dia_low=ph(11.5, "body 6.5 mm above the faceplate", 0.4),
            body_dia_mid=ph(10.9, "body at 11 mm", 0.4),
            facet_count=photo(10, "MINI", "flat faces round the body, as on the VCI-380 knob", 0),
            pointer_w=ph(1.4, "white line on the top and down one side", 0.2, "TOP+TOPLIT"),
            pointer_len_top=ph(6.8, "on the top face", 0.5, "TOPLIT"),
            shaft_dia=est(6.0, "usual pot shaft with a flat, seen with the knob taken off", 0.3),
            opening_dia=ph(15.5, "round hole in the faceplate", 0.2, "TOP+TOPLIT"),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src=FIT,
            tol=0.4,
            solids=[
                dict(rz=turned([[0, 0], [7.1, 0], [7.1, 1.9], [6.9, 2.4], [0, 2.4]]), colour="#eceeec"),
                dict(rz=b, within=DECA(6.75, 6.2)),
                dict(rz=b, within=DECA(5.7, 21)),
                dict(
                    xy=[[-0.6, -5.1], [0.6, -5.1], [0.8, 1.6], [-0.8, 1.6]],
                    h=0.3,
                    at=[0, 0, round(18.2 + plus, 2)],
                    colour="#f4f4f2",
                ),
                dict(
                    pts=[
                        [-6.5, 2.9],
                        [-5.95, 6.0],
                        [-5.6, 11.0],
                        [-5.45, 16.0],
                        [-5.1, 17.8],
                        [-4.5, 18.5 + plus],
                        [-4.0, 18.5 + plus],
                        [-4.0, 2.9],
                    ],
                    d=1.3,
                    turn=90,
                    colour="#f4f4f2",
                ),
            ],
        ),
        material="plastic",
        colour=colour,
        finish="satin, white pointer line over the top and down one side",
        detail=detail,
        motion=dict(kind="rotate", axis="z", range_deg=est(300, "open ring and full disc printed at the usual end stops", 10)),
        refs=refs,
        build=[
            "White collar.",
            "Body that flares toward its foot, ten flat faces that fade out toward the top.",
            "White pointer line, a trace raised.",
        ],
        unknown=["shaft length"],
    )


tall(
    "knob_eq",
    "HI, MID, LOW, MASTER and effect knob",
    "#1f1f21",
    [("MINI", "several close"), ("LINE", "MASTER from behind"), ("TOP", "all"), ("REARSTR", "outline"), ("POT", "one taken off")],
    ["Black body on a white collar."],
)
tall(
    "knob_trim",
    "TRIM knob",
    "#bcbcb8",
    [("LINE", "four from behind"), ("TOP", "all four"), ("REARSTR", "outline")],
    ["The same shape as the black knobs, in light grey."],
    plus=0.4,
)
P.part(
    "knob_encoder",
    "Encoder knob, fine knurl",
    "encoder",
    dict(
        dia=ph(15.7, "foot", 0.3),
        h=ph(14.7, "edge of the top above the faceplate", 0.4),
        top_dia=ph(12.6, "dished top inside a bevel", 0.4),
    ),
    look=dict(type="encoder", style="encoder_large fluted", cap_color="#1d1d1f", body_color="#141416", ribs=60),
    dims=dict(
        flute_count=est(60, "counted on a part of the edge on the rear picture", 8),
        flute_depth=est(0.25, "fine knurl", 0.15),
        top_bevel=ph(1.3, "smooth bevel round the top", 0.4),
        dish_depth=est(0.5, "shallow dish", 0.3),
        opening_dia=ph(17.2, "round hole in the faceplate", 0.2, "TOP+TOPLIT"),
    ),
    profile=dict(
        kind="revolve",
        rz=turned([[0, 0], [7.85, 0], [7.4, 13.0], [6.95, 14.1], [6.3, 14.7], [5.9, 14.5], [0, 14.2]]),
        base="top face",
        c="photo",
        src=FIT,
        tol=0.4,
    ),
    material="plastic",
    colour="#161618",
    finish="matt black, fine straight knurl on the side, smooth bevel",
    detail=["No pointer line; turns without end and can be pressed."],
    motion=dict(kind="rotate and push", axis="z", range_deg=None, push_mm=est(0.5, "usual travel", 0.3)),
    refs=[("FILTER", "browser knob close"), ("REAR", "two from behind"), ("TOP", "all seven"), ("REARSTR", "outline")],
    build=["Revolve the outline.", "Cut the fine knurl up to the bevel.", "Dish the top."],
    unknown=["detents per turn"],
)
P.part(
    "knob_filter",
    "FILTER knob, red aluminium",
    "knob",
    dict(
        dia=ph(20.2, "lower half", 0.3),
        h=ph(18.8, "top above the faceplate", 0.4),
        top_dia=ph(18.2, "flat top inside its bright bevel", 0.3),
    ),
    look=dict(type="knob", style="pointer smooth step", cap_color="#d01a30", body_color="#b5152a"),
    dims=dict(
        upper_dia=ph(19.0, "upper half", 0.3),
        step_z=ph(9.2, "bright chamfered step round the middle", 0.4),
        notch_w=ph(1.6, "pointer groove at the edge of the top", 0.4, "TOP+FILTER"),
        notch_len=ph(6.0, "pointer groove on the top, it runs out toward the middle", 0.8, "TOP+FILTER"),
        opening_dia=ph(21.8, "round hole in the faceplate", 0.3, "TOP+TOPLIT"),
        shaft_dia=est(6.0, "usual shaft, seen with the knob taken off", 0.3),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src=FIT,
        tol=0.4,
        solids=[
            dict(rz=turned([[0, 0], [10.1, 0], [10.0, 9.2], [9.5, 10.0], [9.5, 18.1], [9.1, 18.8], [0, 18.8]])),
            dict(pts=[[-10.6, 0.8], [-9.0, 0.8], [-9.0, 17.2], [-3.4, 18.9], [-10.6, 19.4]], d=1.6, turn=90, cut=True),
        ],
    ),
    material="aluminium (bonedo)",
    colour="#c0172a",
    finish="red anodised, satin side, bright chamfers",
    detail=[
        "A groove runs up the whole side and over the edge of the top as pointer.",
        "Several narrow bright facets show on the side.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=est(300, "usual pot with a middle detent", 10)),
    refs=[("FILTER", "two close"), ("TOP", "all four"), ("FRONT", "groove down the side"), ("SHAFT", "knob taken off")],
    build=["Turned knob with a step in the middle.", "Mill the pointer groove."],
    unknown=["whether it has a middle detent"],
)

# ---- faders -------------------------------------------------------------------------------------------------------------------
P.part(
    "fader_cap",
    "Fader cap (channel faders and crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(19.7, "long side at its foot", 0.3),
            d=ph(9.5, "short side at its foot", 0.3),
            h=ph(13.2, "top above the faceplate: 13.5 and 12.6 on two caps", 0.5),
            color="#a7aaac",
            finish="metal",
            line=False,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        base_above_panel=ph(1.0, "gap under the cap", 0.5),
        top_w=ph(19.4, "long side at the top", 0.3),
        top_d=ph(8.0, "short side at the top", 0.3),
        groove_w=ph(0.9, "groove across the top and down both ends", 0.3, "CAPS+TOP"),
        groove_depth=est(0.8, "dark line", 0.4),
        stem_w=ph(1.2, "slim lever under the cap", 0.5, "ANGLE"),
    ),
    profile=dict(
        kind="two outlines",
        wide=[[-9.85, 1.0], [9.85, 1.0], [9.75, 12.4], [9.5, 13.2], [-9.5, 13.2], [-9.75, 12.4]],
        narrow=[
            [-4.75, 1.0],
            [4.75, 1.0],
            [4.2, 12.4],
            [3.85, 13.2],
            [0.45, 13.2],
            [0.45, 12.4],
            [-0.45, 12.4],
            [-0.45, 13.2],
            [-3.85, 13.2],
            [-4.2, 12.4],
        ],
        c="photo",
        src="TOP+ANGLE+FRONT+HERO",
        tol=0.4,
        base="top face",
    ),
    material="plastic with a metal-look coat (est)",
    colour="#a7aaac",
    finish="satin silver, bright bevelled edges",
    detail=[
        "A wedge; one groove splits the top into two bars and runs down both ends.",
        "The crossfader has the same cap turned by 90 degrees.",
    ],
    motion=dict(kind="slide", travel_mm=pub(45.0, "BONEDO")),
    refs=[
        ("CAPS", "crossfader cap close"),
        ("ANGLE", "caps from the front"),
        ("TOP", "five caps"),
        ("LIT", "four caps over lit slots"),
    ],
    build=["Body that both outlines share.", "Bevel the edges.", "Groove across the top."],
)
TS = [
    [-8.5, 1.6],
    [8.5, 1.6],
    [8.5, 2.9],
    [7.2, 4.5],
    [5.6, 7.3],
    [4.4, 10.2],
    [3.4, 11.5],
    [3.4, 12.1],
    [0.4, 12.1],
    [0.4, 11.3],
    [-0.4, 11.3],
    [-0.4, 12.1],
    [-3.4, 12.1],
    [-3.4, 11.5],
    [-4.4, 10.2],
    [-5.6, 7.3],
    [-7.2, 4.5],
    [-8.5, 2.9],
]
P.part(
    "tempo_cap",
    "Tempo fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(17.0, "width at its foot", 0.4),
            d=ph(17.0, "depth at its foot", 0.4),
            h=ph(12.1, "ridge above the faceplate", 0.5),
            color="#aeb1b2",
            finish="metal",
            line=False,
        )
    ),
    look=dict(type="pitch_fader"),
    dims=dict(
        base_above_panel=ph(1.6, "gap under the cap", 0.5),
        ridge_w=ph(16.5, "ridge from end to end", 0.3),
        ridge_d=ph(6.8, "ridge front to rear", 0.3),
        groove_w=ph(0.8, "dark groove along the ridge", 0.2, "TOP"),
        lip_h=ph(1.3, "upright front and rear lip", 0.4, "FRONT+REAR"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(pts=TS, d=17.0, turn=90, within=dict(inset=[[0, 0], [0, 1.6], [0.25, 12.1]], w=17.0, d=30, r=0.3), round=0.25)
        ],
        base="top face",
        c="photo",
        src="TOP+HERO+ANGLE+FRONT",
        tol=0.5,
    ),
    material="plastic with a metal-look coat (est)",
    colour="#aeb1b2",
    finish="satin silver",
    detail=["Saddle: a ridge with a groove, hollow ramps to the front and the rear."],
    motion=dict(kind="slide", axis="y", travel_mm=pub(60.0, "BONEDO"), detent="none (bonedo)"),
    refs=[("PITCH", "close"), ("TOP", "left one"), ("HERO", "left one at an angle"), ("FRONT", "ramp")],
    build=["Pull the saddle outline across the width.", "Groove.", "Round the edges."],
    unknown=["exact curve of the ramps"],
)
oval = lambda w, d, n=8: [
    [round(sx * (w / 2 - d / 2) + d / 2 * math.cos(a), 2), round(d / 2 * math.sin(a), 2)]
    for sx, a0 in ((1, -90), (-1, 90))
    for a in [math.radians(a0 + 180 * i / n) for i in range(n + 1)]
]
P.part(
    "mini_cap",
    "Small fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=ph(9.4, "width", 0.3, "TOP+TOPLIT"),
            d=ph(6.0, "depth at its foot", 0.5, "TOP+TOPLIT"),
            h=ph(9.8, "white line above the faceplate", 0.4),
            color="#141416",
            finish="plastic",
            line=True,
        )
    ),
    look=dict(type="channel_fader"),
    dims=dict(
        line_w=ph(0.8, "white line along its ridge", 0.2, "TOPLIT"),
        ridge_d=ph(2.2, "ridge", 0.5, "TOP"),
        base_above_panel=ph(1.0, "gap under the cap", 0.5, "ANGLE"),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="TOP+HERO+ANGLE",
        tol=0.5,
        solids=[
            dict(
                xy=oval(9.4, 6.0),
                h=8.8,
                at=[0, 0, 1.0],
                within=dict(
                    pts=[[-3.0, 1.0], [3.0, 1.0], [2.6, 5.5], [1.3, 9.4], [1.0, 9.7], [-1.0, 9.7], [-1.3, 9.4], [-2.6, 5.5]],
                    d=12,
                    turn=90,
                ),
            ),
            dict(box=[9.0, 0.8, 0.12], at=[0, 0, 9.68], colour="#f2f2ef"),
        ],
    ),
    material="plastic",
    colour="#141416",
    finish="satin black with a white line",
    detail=["Oval foot that narrows to a ridge."],
    motion=dict(kind="slide", axis="y", travel_mm=ph(15.0, "outer lines of its scale", 0.4, "TOPLIT")),
    refs=[("MINI", "close"), ("TOPLIT", "from above"), ("ANGLE", "from the front")],
    build=["Oval body, both long sides slanted.", "White line."],
    unknown=["exact curve"],
)
P.part(
    "fader_light",
    "Light strip in a channel fader slot",
    "led",
    dict(
        w=ph(2.5, "clear strip beside the lever", 0.3, "TOP"),
        d=ph(57.0, "as long as the slot", 0.5, "TOP"),
        h=est(1.0, "its face lies a little below the faceplate", 0.5),
    ),
    look=dict(type="led", style="strip"),
    dims=dict(led_count=ph(11, "bright steps on the lit picture", 2, "TOPLIT+LIT")),
    light=dict(colour="A and B amber #ff9a1e, C and D red #ff2a2a", where="lights up to the level of the channel"),
    material="clear plastic",
    colour="#4a4d50",
    finish="clear, dark when off",
    refs=[("LIT", "lit"), ("TOP", "off"), ("TOPLIT", "C lit red")],
    build=["Clear bar inside the slot, 0.8 mm under the top face."],
)
P.part(
    "meter_window",
    "Meter window with the glowing emblem",
    "lens",
    dict(
        w=ph(20.6, "x 218 to 238.6", 0.3, "TOP"),
        d=ph(112.0, "y 153.2 to 265.2", 0.4, "TOP"),
        h=est(0.3, "level with the faceplate, only a fine edge shows", 0.3),
        corner_r=ph(1.0, "corner", 0.4, "TOP"),
    ),
    look=dict(type="led_meter", style="gloss window"),
    dims=dict(
        led_w=ph(1.8, "bar", 0.2, "TOP"),
        led_d=ph(4.0, "bar", 0.2, "TOP"),
        led_pitch=ph(6.02, "ten steps", 0.05, "TOP"),
        column_gap=ph(9.9, "between the columns", 0.2, "TOP"),
        opening_w=est(21.0, "seat", 0.3),
        opening_d=est(112.4, "seat", 0.3),
    ),
    light=dict(colour="2 red, 1 orange, 8 green in each column; the emblem behind the window glows red", count=22),
    material="smoked acrylic",
    colour="#0e0e10",
    finish="gloss black",
    detail=["Leave the emblem zone blank."],
    refs=[("TOP", "off"), ("LIT", "on"), ("TOPLIT", "on")],
    build=["Slab level with the faceplate.", "Two columns of eleven bars behind it."],
)
P.part(
    "led_dot",
    "Round lamp",
    "led",
    dict(dia=ph(3.0, "dome", 0.3, "TOP"), h=ph(1.2, "dome above the faceplate", 0.5, "TOP+FRONT")),
    look=dict(type="led", style="dome"),
    profile=dict(
        rz=turned([[0, 0], [1.5, 0], [1.45, 0.5], [1.1, 0.95], [0.6, 1.15], [0, 1.2]]),
        base="top face",
        c="photo",
        src="TOP",
        tol=0.4,
    ),
    dims=dict(opening_dia=ph(3.2, "hole", 0.3, "TOP")),
    material="tinted clear plastic",
    colour="#8a1620",
    finish="glossy dome",
    light=dict(colour="red; PICK UP and USB green"),
    refs=[("TOP", "eleven lamps"), ("FILTER", "beside FILTER")],
    build=["Small dome."],
)

# ---- deck select switch ---------------------------------------------------------------------------------------------------------
P.part(
    "toggle_well",
    "Oval well of the DECK SELECT switch",
    "bezel",
    dict(
        w=ph(19.0, "x 11.5 to 30.5", 0.4, "TOP+TOPLIT"),
        d=ph(10.2, "y 142.5 to 152.7", 0.4, "TOP+TOPLIT"),
        h=est(0.1, "a hollow pressed into the faceplate", 0.1),
    ),
    look=dict(type="bezel"),
    dims=dict(
        depth=est(2.0, "soft hollow, deepest round the lever", 0.8),
        hole_w=ph(9.0, "dark opening round the lever", 1.0, "ANGLE"),
        hole_d=ph(4.5, "dark opening round the lever", 0.8, "ANGLE"),
        opening_w=ph(19.0, "well", 0.4, "TOP+TOPLIT"),
        opening_d=ph(10.2, "well", 0.4, "TOP+TOPLIT"),
        opening_corner_r=ph(5.05, "round ends", 0.4, "TOP+TOPLIT"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=oval(19.0, 10.2), holes=[oval(16.0, 7.4)], h=1.6, at=[0, 0, -1.5]),
            dict(xy=oval(19.0, 10.2), holes=[oval(9.5, 5.2)], h=0.6, at=[0, 0, -2.4]),
        ],
        base="top face",
        c="photo",
        src="TOP+TOPLIT+ANGLE",
        tol=0.6,
    ),
    material="part of the faceplate",
    colour="#1b1b1d",
    finish="black, matt",
    refs=[("TOP", "left one"), ("TOPLIT", "both"), ("ANGLE", "both with the dark opening")],
    build=["Oval hollow with soft edges.", "Opening for the lever."],
    unknown=["exact depth"],
)
P.part(
    "toggle_lever",
    "DECK SELECT lever",
    "lever",
    dict(
        dia=ph(5.3, "lever at its tip", 0.4, "TOP+TOPLIT"),
        h=ph(1.5, "middle of the tip above the faceplate", 0.6, "TOP+TOPLIT+ANGLE+HERO"),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9cbcc"),
    dims=dict(
        tip_shift=ph(2.1, "the tip stands this far to each side of the middle", 0.4),
        length_seen=est(5.5, "lever from the well to the tip", 1.5),
        lean_deg=est(20, "to either side", 6),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(rz=turned([[0, -4.0], [2.0, -4.0], [2.6, 0.8], [2.4, 1.4], [0, 1.6]]), axis=[-0.34, 0, 0.94])],
        base="top face",
        c="photo",
        src="TOP+TOPLIT+ANGLE",
        tol=0.7,
    ),
    material="nickel-plated metal",
    colour="#c9cbcc",
    finish="bright, flat bevelled tip",
    motion=dict(kind="tilt", axis="x", positions=2),
    refs=[("TOPLIT", "both from above"), ("ANGLE", "both from the front"), ("HERO", "left one")],
    build=["Short round lever, thicker at its flat tip.", "Lean it to C / A or B / D."],
    unknown=["pivot height"],
)

# ---- jog wheel ----------------------------------------------------------------------------------------------------------------
JX, JY = {"L": 67.9, "R": 388.4}, 213.2
P.part(
    "jog_ring",
    "Jog wheel, clear outer ring",
    "jog",
    dict(dia=pub(125.0, "BONEDO", "jog wheel diameter; the pictures give 126"), h=ph(7.0, "upper face above the faceplate", 0.4)),
    look=dict(type="jog_wheel", style="clear_ring", top_color="#19191b"),
    dims=dict(
        clear_width=pub(7.0, "BONEDO", "about 7 mm of clear plexiglass outside the metal plate; the pictures give 6.2"),
        underside_z=ph(2.5, "lower edge of the ring, a dark gap below it", 0.6, "LEFT+FRONT"),
        inner_dia=ph(107.0, "it reaches under the silver ring", 4, "HERO"),
    ),
    profile=dict(
        rz=turned([[50, 2.5], [62.0, 2.5], [62.5, 3.0], [62.5, 6.5], [62.0, 7.0], [50, 7.0], [50, 2.5]]),
        base="top face",
        c="photo",
        src="HERO+FRONT+REAR+LEFT",
        tol=0.5,
    ),
    material="clear acrylic (bonedo: plexiglass)",
    colour="#8d98ad",
    finish="polished, edge shines blue",
    detail=["Clear: you see the dark faceplate through it.", "Blue light in its edge on several pictures."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("LEFT", "edge from the side"),
        ("HERO", "at an angle"),
        ("TOP", "from above"),
        ("INSIDE", "clear drum without the plate"),
    ],
    build=["Clear ring with small bevels."],
    unknown=["how it is lit"],
)
P.part(
    "jog_rim",
    "Jog wheel, silver ring",
    "ring",
    dict(dia=ph(113.2, "outer edge", 0.4), h=ph(2.2, "own height; its inner upper edge lies 9.0 above the faceplate", 0.4)),
    look=dict(type="ring", color="#c6c8c8"),
    dims=dict(
        inner_dia=ph(107.2, "where the black plate begins", 0.4), outer_top_z=ph(8.2, "outer upper edge, a little lower", 0.4)
    ),
    profile=dict(
        rz=turned([[53.0, 0], [56.6, 0], [56.6, 1.2], [56.2, 1.5], [53.6, 2.2], [53.0, 2.2], [53.0, 0]]),
        base="6.8 mm above the top face",
        c="photo",
        src=FIT,
        tol=0.4,
    ),
    material="aluminium, part of the touch plate",
    colour="#c6c8c8",
    finish="bright turned bevel",
    refs=[("LEFT", "from the side"), ("JOG", "close"), ("TOP", "both")],
    build=["Bevelled ring."],
)
gr = []
for i in range(16):
    r = 29.7 + 1.43 * i
    gr += [[r, 2.2], [r + 0.2, 1.95], [r + 0.5, 1.95], [r + 0.7, 2.2]]
P.part(
    "jog_plate",
    "Jog wheel, black touch plate",
    "platter",
    dict(dia=ph(107.2, "inside the silver ring", 0.4), h=ph(2.2, "own height; its face lies 9.0 above the faceplate", 0.4)),
    look=dict(type="jog_plate", color="#19191b"),
    dims=dict(
        groove_count=photo(16, "TOP+HERO", "counted on five stretches of two wheels, unrolled round the axis", 1),
        groove_r0=ph(30.0, "innermost groove", 0.4, "TOP+HERO"),
        groove_r1=ph(51.4, "outermost groove", 0.4, "TOP+HERO"),
        groove_pitch=ph(1.43, "from groove to groove", 0.03, "TOP+HERO"),
        groove_depth=est(0.25, "fine turned grooves", 0.15),
        screw_circle_r=ph(22.9, "mean of twelve screws on two pictures", 0.6, "TOP+HERO"),
    ),
    profile=dict(
        rz=turned([[18.2, 0], [52.9, 0], [52.9, 2.2]] + gr[::-1] + [[18.2, 2.2], [18.2, 0]]),
        base="6.8 mm above the top face",
        c="photo",
        src="HERO+TOP+JOG",
        tol=0.5,
    ),
    material="aluminium, black anodised (est)",
    colour="#19191b",
    finish="black, satin, fine round grooves; dark letters round the middle knob, hardly visible",
    detail=[
        "Glossy black letters on the matt plate: LOOSEN and TIGHTEN with arrows near the middle knob; leave the maker's name out."
    ],
    refs=[("JOG", "close"), ("TOP", "both"), ("HERO", "left one")],
    build=["Flat disc with 16 fine grooves.", "Three screws, middle knob."],
)


def bow(ro, ri, half):
    """lens-shaped hollow: outer edge on a circle ro round the axis, inner edge bent toward the axis, nearest at ri; seen from above, at the top"""
    a = [math.radians(-half + 2 * half * i / 12) for i in range(13)]
    out = [[ro * math.sin(q), -ro * math.cos(q)] for q in a]
    ex, ey = out[-1]
    sag = -ey - ri  # the inner edge is an arc through both ends and (0, -ri)
    R_ = (ex * ex + sag * sag) / (2 * sag)
    t = math.asin(ex / R_)
    return [
        [round(x, 2), round(y, 2)]
        for x, y in out
        + [[R_ * math.sin(t - 2 * t * i / 12), -(ri + R_ - R_ * math.cos(t - 2 * t * i / 12))] for i in range(1, 12)]
    ]


rot = lambda L, a: [[round(x * math.cos(a) - y * math.sin(a), 2), round(x * math.sin(a) + y * math.cos(a), 2)] for x, y in L]
P.part(
    "jog_dial",
    "Jog wheel, middle knob (torque)",
    "dial",
    dict(dia=ph(36.2, "outer edge", 0.4), h=ph(3.0, "own height; its rim lies 9.8 above the faceplate", 0.4)),
    look=dict(type="dial", color="#17171a"),
    dims=dict(
        hollow_count=photo(3, "JOG", "bow-shaped hollows for the fingers", 0),
        hollow_depth=est(1.8, "flat floor, seen from its shaded side", 0.8),
        hollow_outer_r=ph(15.9, "outer edge of each hollow runs parallel to the rim", 0.4, "TOP+HERO"),
        hollow_inner_r=ph(8.3, "inner edge bows toward the axis, nearest point", 0.5, "TOP"),
        hollow_span_deg=ph(98, "from tip to tip", 4, "TOP"),
        hollow_slope_w=ph(2.8, "slanted inner wall", 0.5, "TOP"),
    ),
    profile=dict(
        kind="solids",
        base="6.8 mm above the top face",
        c="photo",
        src="JOG+HERO+TOP",
        tol=0.6,
        solids=[dict(rz=turned([[0, 0], [17.9, 0], [18.1, 2.4], [17.5, 3.0], [0, 3.0]]))]
        + [
            dict(
                xy=rot(bow(15.9 - 0.2 * k, 8.3 + 0.7 * k, 49 - 3 * k), math.radians(120 * i)),
                h=3,
                at=[0, 0, round(2.55 - 0.45 * k, 2)],
                cut=True,
            )
            for i in range(3)
            for k in range(4)
        ],
    ),
    material="plastic",
    colour="#17171a",
    finish="matt black",
    detail=["Turn it to LOOSEN or TIGHTEN the wheel.", "Three hollows leave a three-pointed web between them."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[("JOG", "close"), ("ANGLE", "both"), ("TOP", "both")],
    build=[
        "Low disc.",
        "Three lens-shaped hollows with a steep outer and a slanted inner wall (four steps in the profile stand for the slope).",
    ],
    unknown=["depth of the hollows"],
)
screw(
    "jog_screw",
    "Jog wheel screw",
    ph(7.0, "bright flat head", 0.3, "TOP+HERO"),
    ph(0.8, "head above the plate", 0.4, "FRONT+LEFT"),
    3.4,
    "#c3bfb6",
    "nickel, bright",
    [("JOG", "three close"), ("TOP", "three on each wheel"), ("LEFT", "from the side")],
    ["Phillips, bright."],
    "TOP+JOG",
)
P.part(
    "jog_base",
    "Dark gap under the jog wheel",
    "ring",
    dict(dia=est(118.0, "opening in the faceplate under the wheel, hidden", 6), h=est(2.5, "gap", 1.0)),
    look=dict(type="ring", color="#0b0b0c"),
    dims=dict(inner_dia=est(60.0, "hidden", 20)),
    material="shadow and drum below",
    colour="#0b0b0c",
    finish="dark",
    refs=[("LEFT", "dark gap under the ring"), ("INSIDE", "drum with screw lugs under the wheel")],
    build=["Dark disc, 2.5 mm high, narrower than the clear ring."],
    unknown=["size of the hidden opening"],
)

# ---- front wall ------------------------------------------------------------------------------------------------------------------
P.part(
    "push_knob",
    "Small push-in knob (TOUCH SENSOR, CF CURVE)",
    "knob",
    dict(
        dia=ph(7.6, "knob inside its round well", 0.4, "FRONT"),
        protrude=ph(4.2, "tip from the front wall when it is popped out; pushed in it lies level", 1.2, "UNDER"),
    ),
    look=dict(type="knob", style="pointer smooth", cap_color="#161618", body_color="#121214"),
    dims=dict(
        well_dia=ph(13.2, "round well in the front wall", 0.3, "FRONT+USEDFRONT"),
        well_step_dia=ph(9.6, "bright ring inside the well", 0.4, "FRONT"),
        well_depth=est(5, "dark well", 2),
        opening_dia=ph(13.2, "well", 0.3, "FRONT"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[4.8, 0.05], [6.6, 0.05], [6.6, 0.3], [4.8, 0.2], [4.8, 0.05]]), colour="#0b0b0c"),
            dict(rz=turned([[0, 0], [3.8, 0], [3.75, 3.6], [3.3, 4.2], [0, 4.2]])),
        ],
        base="front wall",
        c="photo",
        src="FRONT+UNDER",
        tol=1.0,
    ),
    material="plastic",
    colour="#151517",
    finish="satin black",
    motion=dict(kind="push to pop out, rotate", axis="y", range_deg=est(300, "usual pot", 20)),
    refs=[("FRONT", "three, pushed in"), ("HATCH", "two popped out"), ("USEDFRONT", "three")],
    build=["Round well with a step.", "Small knob in it."],
    unknown=["depth of the well"],
)
P.part(
    "phones_knob",
    "Headphone knob, push-in",
    "knob",
    dict(dia=ph(12.0, "knob", 0.4, "TOPLIT+FRONT"), protrude=ph(11.2, "tip from the front wall when popped out", 0.8, "TOPLIT")),
    look=dict(type="knob", style="pointer fluted", cap_color="#171719", body_color="#121214"),
    dims=dict(
        well_dia=ph(18.2, "round well in the front wall", 0.4, "FRONT"),
        pointer_w=ph(0.9, "light line down the side and on the tip", 0.3, "TOPLIT+RIGHT"),
        opening_dia=ph(18.2, "well", 0.4, "FRONT"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[6.4, 0.05], [9.1, 0.05], [9.1, 0.3], [6.4, 0.2], [6.4, 0.05]]), colour="#0b0b0c"),
            dict(rz=turned([[0, 0], [6.1, 0], [6.0, 10.4], [5.4, 11.2], [0, 11.2]])),
            dict(box=[0.9, 4.0, 0.1], at=[0, -3.4, 11.16], colour="#c9cbc8"),
        ],
        base="front wall",
        c="photo",
        src="FRONT+TOPLIT+RIGHT",
        tol=0.8,
    ),
    material="plastic",
    colour="#161618",
    finish="matt black, fine knurl",
    motion=dict(kind="push to pop out, rotate", axis="y", range_deg=est(300, "usual pot", 20)),
    refs=[("RIGHT", "both popped out"), ("FRONT", "both"), ("HATCH", "both from below")],
    build=["Round well.", "Knurled knob with a line."],
    unknown=["depth of the well"],
)
slide = lambda w, h, sw, sh, x: [
    dict(box=[w, h, 0.12], r=0.3, colour="#b9bbb8"),
    dict(box=[w - 0.9, h - 0.9, 0.2], r=0.2, colour="#0a0a0b"),
    dict(box=[sw, sh, 1.2], at=[x, 0, 0], r=0.2, colour="#1c1c1e"),
]
P.part(
    "mode_switch",
    "MODE slide switch in its window",
    "switch",
    dict(
        w=ph(20.5, "sunk window with slanted sides", 0.6, "FRONT+USEDFRONT"),
        d=ph(10.0, "height of the window, z 13.2 to 23.2", 0.6, "FRONT"),
        protrude=est(0.6, "the slider does not reach the wall face", 0.5),
    ),
    look=dict(type="switch", style="slide", positions=3),
    dims=dict(
        slot_w=ph(8.2, "dark opening", 0.4, "FRONT"),
        slot_h=ph(5.3, "dark opening", 0.4, "FRONT"),
        slider_w=ph(3.4, "slider", 0.5, "MODE"),
        window_depth=est(2.0, "sunk window", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=[[-10.25, -5], [10.25, -5], [9.0, 5], [-9.0, 5]], h=0.1, colour="#3a3b3f"),
            dict(box=[8.2, 5.3, 0.16], at=[0.3, 0.7, 0], colour="#0a0a0b"),
            dict(box=[3.4, 4.6, 0.6], at=[0.3, 0.7, 0], r=0.2, colour="#1c1c1e"),
        ],
        base="front wall",
        c="photo",
        src="FRONT+MODE",
        tol=0.6,
    ),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin",
    detail=["Three positions; three dots are printed on the faceplate above it."],
    motion=dict(kind="slide", axis="x", positions=3, travel_mm=est(4.0, "inside the 8.2 mm opening", 1.0)),
    refs=[("MODE", "left one close"), ("FRONT", "both"), ("HATCH", "both from below")],
    build=["Sunk window with slanted sides.", "Small ribbed slider."],
    unknown=["depth of the window"],
)
P.part(
    "phones_jack",
    "6.35 mm headphone jack",
    "socket",
    dict(dia=ph(9.3, "bright ring", 0.3, "FRONT"), protrude=ph(0.8, "ring stands a little out of the wall", 0.5, "RIGHT")),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(hole_dia=ph(6.6, "bore", 0.3, "FRONT")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[3.3, 0], [4.65, 0], [4.65, 0.5], [4.3, 0.8], [3.3, 0.8], [3.3, 0]])),
            dict(cyl=[6.6, 0.2], colour="#050505"),
        ],
        base="front wall",
        c="photo",
        src="FRONT",
        tol=0.4,
    ),
    material="nickel-plated metal",
    colour="#c4c6c6",
    finish="bright ring",
    standard="jack-6.35-panel",
    refs=[("FRONT", "straight on"), ("RIGHT", "at an angle"), ("HATCHIN", "from below")],
    build=["Bright ring with a dark bore."],
)

# ---- rear wall --------------------------------------------------------------------------------------------------------------------
P.part(
    "level_knob",
    "LEVEL knob on the rear",
    "knob",
    dict(
        dia=ph(9.0, "foot of the body", 0.4, "TOP+TOPFAR+REARSTR"),
        protrude=ph(16.6, "tip from the rear panel", 1.2, "TOP+TOPLIT+TOPFAR"),
        top_dia=ph(7.1, "tip, before its rounded edge", 0.4, "TOPLIT+TOPFAR"),
    ),
    look=dict(type="knob", style="pointer smooth", cap_color="#1b1b1d", body_color="#171719"),
    dims=dict(
        rib_w=ph(1.0, "raised pointer rib", 0.3, "TOPLIT"),
        out_of_case=ph(13.3, "tip beyond the edge of the faceplate", 0.5, "TOP+TOPLIT+TOPFAR"),
        body_from_panel=ph(4.8, "a gap with the threaded neck shows between nut and knob", 0.8, "TOP"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=turned([[0, 4.8], [4.5, 4.8], [4.4, 7.5], [4.1, 12.0], [3.7, 15.3], [3.1, 16.3], [0, 16.6]])),
            dict(cyl=[6.0, 5.0], colour="#b9b8b4", metal=True),
            dict(box=[1.0, 3.4, 0.9], at=[0, -2.0, 16.2], r=0.3),
            dict(box=[1.0, 0.8, 11.0], at=[0, -3.9, 5.2], r=0.2),
        ],
        base="rear panel",
        c="photo",
        src="TOPFAR+REARSTR+LINE",
        tol=0.6,
    ),
    material="soft plastic",
    colour="#1d1d1f",
    finish="matt black, black rib as pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "MIN and MAX printed at the usual end stops", 10)),
    refs=[("LINE", "two close"), ("MIC", "two close"), ("REARSTR", "from the tip"), ("TOPFAR", "outline beyond the case")],
    build=["Revolve the outline.", "Add the rib."],
    unknown=["shaft"],
)
P.part(
    "pot_nut",
    "Hexagon nut with washer",
    "screw",
    dict(dia=ph(14.5, "washer", 0.3, "REARSTR+REAR"), h=est(2.6, "washer 0.6 and nut 2.0", 0.7)),
    look=dict(type="screw", style="hex_nut"),
    dims=dict(
        nut_across_corners=ph(12.6, "corners of the nut", 0.5, "REARSTR"), thread_dia=ph(8.4, "threaded neck", 0.6, "LINE")
    ),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[14.5, 0.6], bevel=0.1), dict(xy=hexa(6.3), h=2.0, at=[0, 0, 0.6]), dict(cyl=[8.4, 3.4], at=[0, 0, 0])],
        base="rear panel",
        c="photo",
        src="REARSTR+LINE",
        tol=0.5,
    ),
    material="nickel-plated steel",
    colour="#c9c8c4",
    finish="bright",
    refs=[("LINE", "close"), ("MIC", "close"), ("REARSTR", "four nuts")],
    build=["Washer, hexagon nut, neck."],
)
XB = "#19191c"
xs = lambda src: dict(screw_offset=ph(10.0, "two screws, this far to the side and up or down of the middle", 0.4, src))
P.part(
    "combo_jack",
    "XLR / 6.35 mm combination socket",
    "socket",
    dict(dia=ph(22.6, "round collar", 0.4, "REARSTR+REAR"), protrude=ph(3.7, "front of the collar", 1.2, "TOP")),
    look=dict(type="socket", style="combo_xlr"),
    dims=dict(
        insert_dia=ph(15.4, "round insert", 0.5, "REARSTR"),
        jack_hole_dia=ph(6.6, "middle bore", 0.5, "REAR"),
        pin_hole_dia=ph(3.0, "three holes round the bore", 0.4, "REAR"),
        **xs("REARSTR+REAR"),
    ),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR+REARSTR",
        tol=0.6,
        solids=[
            dict(rz=turned([[8.4, 0], [11.3, 0], [11.3, 3.2], [10.8, 3.7], [9.0, 3.7], [8.4, 3.0], [8.4, 0]])),
            dict(cyl=[17.0, 0.4], colour="#0b0b0c"),
            dict(rz=turned([[3.3, 0], [7.7, 0], [7.7, 1.6], [7.3, 1.9], [3.3, 1.9], [3.3, 0]]), colour="#26262a"),
            dict(box=[4.2, 2.6, 2.6], at=[0, -9.6, 0], colour="#0a0a0b"),
        ]
        + [dict(cyl=[3.0, 3], at=[x, y, 0.5], cut=True) for x, y in ((-4.8, 0.2), (4.8, 0.2), (0, 4.8))],
    ),
    material="black plastic",
    colour=XB,
    finish="satin black (leave the socket maker's name out)",
    standard="combo-xlr-jack",
    refs=[("MIC", "both close"), ("REAR", "both"), ("REARSTR", "both straight on")],
    build=["Collar, insert with a clover-shaped opening, latch at the top."],
    unknown=["depth"],
)
P.part(
    "xlr_male",
    "XLR socket, male (MASTER OUT BAL.)",
    "socket",
    dict(dia=ph(22.5, "round collar", 0.4, "REARSTR+REAR"), protrude=est(2.7, "usual collar of this socket type", 0.6)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        bore_dia=ph(17.3, "open bore", 0.6, "REAR"),
        pin_dia=ph(2.3, "gold pin", 0.3, "REARSTR"),
        pin_spacing=ph(7.8, "between the two upper pins", 0.3, "REARSTR+REAR"),
        third_pin_below=ph(4.0, "lower pin", 0.3, "REARSTR"),
        **xs("REARSTR+REAR"),
    ),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR+REARSTR",
        tol=0.6,
        solids=[
            dict(rz=turned([[8.63, -12], [11.25, -12], [11.25, 2.1], [10.8, 2.7], [9.1, 2.7], [8.63, 2.2], [8.63, -12]])),
            dict(cyl=[17.3, 0.5], at=[0, 0, -12], colour="#141417"),
        ]
        + [
            dict(cyl=[2.3, 11.5], at=[x, y, -12], bevel=0.6, colour="#d9a94e", metal=True)
            for x, y in ((-3.9, 0.0), (3.9, 0.0), (0, 4.0))
        ],
    ),
    material="black plastic, gold-plated pins",
    colour=XB,
    finish="satin black, gold pins",
    standard="xlr_male_pcb_neutrik_a",
    refs=[("REAR", "both"), ("REARSTR", "both straight on")],
    build=["Collar with a deep bore.", "Three gold pins."],
    unknown=["depth of the bore"],
)


def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(11.7, "round opening in the panel", 0.4, "REARSTR"),
            protrude=ph(6.6, "end of the gold barrel; it stands 3.3 beyond the edge of the faceplate", 1.0, "TOP+TOPFAR"),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            barrel_length=est(
                15.6,
                "it stands on the board about 9 mm behind the panel: its foot is seen through the opening from behind and above",
                2,
            ),
            barrel_dia=ph(8.9, "gold barrel", 0.4, "REARSTR"),
            hole_dia=ph(3.4, "hole", 0.3, "REARSTR"),
            pitch=ph(14.7, "to the other socket of the pair", 0.2, "REARSTR"),
        ),
        profile=dict(
            kind="solids",
            base="rear panel",
            c="photo",
            src="REARSTR+LINE",
            tol=0.7,
            solids=[
                dict(rz=turned([[1.7, -9], [3.3, -9], [3.3, 6.4], [1.7, 6.4], [1.7, -9]]), colour=colour),
                dict(
                    rz=turned([[3.3, -9], [4.45, -9], [4.45, 6.1], [4.1, 6.6], [3.3, 6.6], [3.3, -9]]),
                    colour="#cda766",
                    metal=True,
                ),
                dict(cyl=[11.6, 0.6], at=[0, 0, -9.5], colour="#0a0a0b"),
                dict(cyl=[3.4, 0.4], at=[0, 0, -8.8], colour="#060606"),
            ],
        ),
        material="gold-plated barrel, plastic insert",
        colour=colour,
        finish="bright gold barrel",
        standard="rca-panel-jack",
        refs=[("LINE", "four close"), ("REARSTR", "four straight on")],
        build=[
            "Round opening in the panel, 1.4 mm of dark gap round the barrel.",
            "Gold barrel from the board outward, coloured insert.",
        ],
    )


rca("rca_red", "RCA socket, red (right channel)", "#a8242c")
rca("rca_white", "RCA socket, white (left channel)", "#dcdcd6")
P.part(
    "jack_635",
    "6.35 mm jack with nut",
    "socket",
    dict(dia=ph(13.8, "washer", 0.4, "REARSTR"), protrude=ph(4.5, "threaded neck", 1.0, "LINE")),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(hole_dia=ph(6.6, "bore", 0.4, "REARSTR"), neck_dia=ph(9.4, "threaded neck", 0.5, "REARSTR")),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[13.8, 0.6], bevel=0.1),
            dict(xy=hexa(6.4), h=2.2, at=[0, 0, 0.6]),
            dict(rz=turned([[3.3, 0], [4.7, 0], [4.7, 4.1], [4.3, 4.5], [3.3, 4.5], [3.3, 0]])),
            dict(cyl=[6.6, 8], at=[0, 0, 0.3], cut=True),
            dict(cyl=[6.5, 0.4], colour="#050505"),
        ],
        base="rear panel",
        c="photo",
        src="REARSTR+LINE",
        tol=0.7,
    ),
    material="nickel-plated metal",
    colour="#c4c4c0",
    finish="bright, dark bore",
    standard="jack-6.35-panel",
    refs=[("LINE", "both close"), ("REARSTR", "both straight on")],
    build=["Washer, nut, threaded neck with a bore."],
)
P.part(
    "dc_jack",
    "DC socket",
    "socket",
    dict(
        w=ph(9.4, "face", 0.4, "REARSTR"),
        hgt=ph(11.0, "face", 0.4, "REARSTR"),
        protrude=est(0.3, "almost level with the panel", 0.3),
    ),
    look=dict(type="socket", style="dc"),
    dims=dict(hole_dia=ph(6.0, "bore", 0.4, "REARSTR"), pin_dia=est(2.1, "usual pin", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.4, 11.0, 0.3], r=0.4),
            dict(cyl=[6.0, 0.36], at=[0, -1.0, 0], colour="#050506"),
            dict(cyl=[2.1, 0.5], at=[0, -1.0, 0], colour="#c9cbcd", metal=True),
        ],
        base="rear panel",
        c="photo",
        src="REARSTR",
        tol=0.5,
    ),
    material="black plastic, metal pin",
    colour="#1c1c20",
    finish="satin black",
    standard="dc_jack_pcb_5_5x2_1",
    refs=[("REARSTR", "socket"), ("REAR", "socket")],
    build=["Black block with bore and pin."],
)
P.part(
    "slide_switch",
    "Slide switch (POWER, MIC ROUTING, INPUT ROUTING)",
    "switch",
    dict(
        w=ph(8.1, "white printed frame", 0.4, "REARSTR"),
        d=ph(4.8, "white printed frame", 0.3, "REARSTR"),
        protrude=est(1.2, "small slider", 0.7),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(slider_w=ph(3.4, "slider", 0.5, "REARSTR")),
    profile=dict(kind="solids", solids=slide(8.1, 4.8, 3.4, 3.7, 1.5), base="rear panel", c="photo", src="REARSTR+LINE", tol=0.6),
    material="black plastic",
    colour="#1c1c1e",
    finish="satin",
    motion=dict(kind="slide", axis="x", positions=2, travel_mm=est(2.5, "usual small slide switch", 1.0)),
    refs=[("LINE", "INPUT ROUTING close"), ("REARSTR", "all three")],
    build=["Framed opening.", "Small ribbed slider."],
)
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=ph(12.0, "metal face", 0.3, "REARSTR+REAR"),
        hgt=ph(10.7, "metal face", 0.3, "REARSTR+REAR"),
        protrude=est(0.6, "a trace out of the panel", 0.6),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(hole_w=ph(8.5, "opening with two cut corners", 0.4, "REAR"), hole_h=ph(7.8, "opening", 0.4, "REAR")),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[12.0, 10.7, 0.6], r=0.4),
            dict(xy=[[-4.2, 3.9], [4.2, 3.9], [4.2, -2.2], [2.5, -3.9], [-2.5, -3.9], [-4.2, -2.2]], h=0.65, colour="#08080a"),
            dict(box=[5.6, 3.2, 0.7], at=[0, 0.2, 0], colour="#1a1a1c"),
        ],
        base="rear panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="steel shell, black tongue",
    colour="#c9c8c4",
    finish="bright metal",
    standard="usb-b-receptacle",
    refs=[("REAR", "socket"), ("REARSTR", "socket")],
    build=["Metal face with the usual opening."],
)
P.part(
    "lock_slot",
    "Security lock slot",
    "socket",
    dict(w=ph(3.2, "slot", 0.3, "REARSTR"), hgt=ph(7.2, "slot", 0.3, "REARSTR"), protrude=est(0.1, "an opening", 0.1)),
    look=dict(type="socket", style="kensington"),
    profile=dict(kind="solids", solids=[dict(box=[3.2, 7.2, 0.1], r=0.9)], base="rear panel", c="photo", src="REARSTR", tol=0.3),
    material="opening in the panel",
    colour="#050506",
    finish="dark",
    standard="kensington-slot",
    refs=[("MIC", "slot under the padlock sign"), ("REARSTR", "slot")],
    build=["Upright rounded slot."],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(w=ph(36.5, "white sticker", 0.6, "REAR"), hgt=ph(6.8, "white sticker", 0.4, "REAR"), protrude=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    profile=dict(kind="solids", solids=[dict(box=[36.5, 6.8, 0.1], r=0.3)], base="rear panel", c="photo", src="REAR", tol=0.4),
    material="sticker",
    colour="#dcdcdc",
    finish="matt white",
    detail=["Leave it blank or use an invented number."],
    refs=[("REAR", "sticker"), ("LINE", "sticker")],
    build=["Thin white label."],
)

# ---- 4. places: case ------------------------------------------------------------------------------------------------------------
P.place("case_shell", "case", WL / 2, mid, 0)
P.place("faceplate", "faceplate", WL / 2, mid, round(Hf - PT, 2), parent="case")
for i, p in enumerate(("rear_frame", "rear_panel")):
    P.place(
        p,
        p,
        RCX,
        ph(4.3, "back of the sheet", 1.4, "REAR+REARSTR"),
        RCZ if p == "rear_frame" else RCZ,
        face="rear",
        parent="case",
    )
for n, x, y, r in (
    ("rear_left", q0, q0, 0),
    ("rear_right", WL - q0, q0, 90),
    ("front_right", WL - q0, DL - q0, 180),
    ("front_left", q0, DL - q0, 270),
):
    P.place("corner_guard", f"guard_{n}", x, y, 0, rot=r, parent="case")
    fx, fy = (32.0 if "left" in n else WL - 32.0), (32.0 if "rear" in n else DL - 32.0)
    P.place(
        "foot",
        f"foot_{n}",
        ph(fx, "middle of the octagon", 1.5, "UNDER+UNDER2"),
        ph(fy, "middle of the octagon", 1.5, "UNDER+UNDER2"),
        0,
        parent=f"guard_{n}",
    )
    sx, sy = (19.5 if "left" in n else WL - 19.5), (17.5 if "rear" in n else DL - 17.5)
    P.place(
        "bottom_screw",
        f"guard_screw_{n}",
        ph(sx, "one read at the front right, the others mirrored", 1.5, "UNDER2"),
        ph(sy, "one read at the front right, the others mirrored", 1.5, "UNDER2"),
        1.7,
        face="bottom",
        parent=f"guard_{n}",
    )
P.place(
    "service_hatch",
    "service_hatch",
    X(hc[0] - 0.5, 1.5, "UNDER+HATCH"),
    Y(hc[1] - 0.5, 1.5, "UNDER+HATCH"),
    round(ZB - 0.3, 2),
    parent="case",
)
P.place(
    "rating_label", "rating_label", X(226, 1.5, "UNDER"), Y(73, 1.5, "UNDER"), round(ZR - 0.02, 2), face="bottom", parent="case"
)
for i, (x, y) in enumerate(((322, 201), (227, 200.5), (133.5, 200), (297, 288), (156, 286))):
    P.place(
        "bottom_screw",
        f"hatch_screw_{i + 1}",
        X(x, 1.5, "UNDER+HATCH"),
        Y(y, 1.5, "UNDER+HATCH"),
        round(ZB - 0.3, 2),
        face="bottom",
        parent="service_hatch",
        rot=(31 * i) % 90,
    )
for i, (x, y) in enumerate(((335, 9.5), (229, 9.5), (128, 9.5))):
    P.place(
        "bottom_screw",
        f"rear_edge_screw_{i + 1}",
        X(x, 2.0, "UNDER"),
        Y(y, 2.0, "UNDER"),
        ZR,
        face="bottom",
        parent="case",
        rot=(17 * i) % 90,
    )
for i, (x, y) in enumerate(((8.1, 7.8), (448.2, 7.8), (448.3, 303.9), (8.3, 303.9))):
    P.place("corner_screw", f"corner_screw_{i + 1}", X(x, 0.4), Y(y, 0.4), H, face="top", rot=13 * i, parent="faceplate")
for i, (x, y) in enumerate(
    (
        (141.8, 11.7),
        (314.3, 11.7),
        (132.9, 156.0),
        (323.3, 156.0),
        (19.8, 169.2),
        (436.3, 169.2),
        (128.0, 261.6),
        (328.2, 261.6),
        (177.2, 299.4),
        (279.2, 299.2),
    )
):
    P.place(
        "panel_screw",
        f"panel_screw_{i + 1}",
        X(x, 0.4),
        Y(y, 0.4),
        H,
        face="top",
        rot=(17 * i * i) % 90,
        parent="faceplate",
        note="how far each one is turned is free",
    )
Z = lambda z: ph(round(Hf + z, 2), "height on the rear or front wall, from the top face down", 0.5, "REARSTR+REAR+FRONT")
RX = lambda x: photo(round(x + OFF, 2), "REARSTR+REAR", "straight rear picture, scaled by the panel screws", 0.4)
RSC = [
    (416.4, -8.8),
    (288.5, -8.8),
    (169.0, -8.8),
    (48.7, -8.9),
    (386.9, -8.6),
    (367.0, -28.3),
    (336.9, -8.6),
    (317.0, -28.3),
    (137.4, -8.1),
    (117.9, -27.9),
    (109.8, -8.1),
    (90.1, -28.0),
]
for i, (x, z) in enumerate(RSC):
    P.place(
        "rear_screw",
        f"rear_screw_{i + 1}",
        RX(x),
        ph(RW, "rear panel", 1.4, "REAR+REARSTR"),
        Z(z),
        face="rear",
        rot=(23 * i * i) % 90,
        parent="rear_panel",
    )

# ---- places: decks -----------------------------------------------------------------------------------------------------------------
ROW = [46.9, 73.85, 100.8, 127.75]
for s, sec, dx in (("L", "deck_left", 0.0), ("R", "deck_right", 281.65)):
    left = s == "L"
    sel = 18.7 if left else 437.3
    a, b = ("C", "A") if left else ("B", "D")
    P.put("key_small", f"{sec}.fx_select_up", (X(sel), Y(25.0)), sec, "FX select, up")
    P.put("key_small", f"{sec}.fx_select_down", (X(sel), Y(39.0)), sec, "FX select, down")
    for i in range(3):
        P.put("knob_eq", f"{sec}.fx_knob_{i + 1}", (X(ROW[i] + 0.15 + dx), Y(35.8)), sec, f"Effect knob {i + 1}")
    P.put("knob_encoder", f"{sec}.fx_encoder", (X(128.0 + dx), Y(35.8)), sec, "Effect encoder: beats, press for tap")
    for i in range(4):
        P.put("key_small", f"{sec}.fx_key_{i + 1}", (X(ROW[i] + dx), Y(53.4)), sec, f"Effect key {i + 1}")
    P.put("knob_encoder", f"{sec}.encoder_1", (X(60.4 + dx), Y(74.3)), sec, "Encoder, left of SHIFT")
    P.put("knob_encoder", f"{sec}.encoder_2", (X(114.3 + dx), Y(74.3)), sec, "Encoder, right of SHIFT")
    P.put("key_small", f"{sec}.shift", (X(87.3 + dx), Y(73.4)), sec, "Shift", label="SHIFT")
    for i in range(8):
        P.put("pad", f"{sec}.pad_{i + 1}", (X(ROW[i % 4] + dx), Y(95.4 + 23.0 * (i // 4))), sec, f"Pad {i + 1}", light="#f9c9cf")
    for i in range(4):
        P.put("key_wide", f"{sec}.low_{i + 1}", (X(ROW[i] + dx), Y(138.5)), sec, f"Lower pad key {i + 1}")
    tx = 19.3 if left else 437.1
    P.put(
        "tempo_cap",
        f"{sec}.tempo",
        (X(tx), Y(94.4, 0.5, what="cap at the middle line; there is no detent")),
        sec,
        "Tempo fader",
        label="TEMPO",
        slot=dict(x=X(tx), y0=Y(58.8), y1=Y(130.6), w=ph(3.4, "slot", 0.3, "TOPLIT")),
    )
    lx = 30.9 if left else 425.0
    P.put("led_dot", f"{sec}.led_pickup", (X(lx), Y(64.5)), sec, "Lamp: tempo pick up", label="PICK UP", light="#7dff3c")
    P.put("led_dot", f"{sec}.led_zero", (X(lx), Y(94.4)), sec, "Lamp: tempo at zero", light="#ff2a2a")
    wx = 21.0 if left else 435.1
    P.place("toggle_well", f"{sec}.deck_select_well", X(wx), Y(147.6), H, parent="faceplate")
    P.put(
        "toggle_lever",
        f"{sec}.deck_select",
        (X(wx), Y(147.6)),
        sec,
        f"Deck select: {a} or {b}",
        label="DECK SELECT",
        sublabel=f"{a} {b}",
        stands_in="oval well",
    )
    P.put("key_small", f"{sec}.vinyl", (X(132.8 if left else 323.3), Y(171.5)), sec, "Vinyl mode", label="VINYL")
    jx, jy = X(JX[s], 0.4, FIT), Y(JY, 0.4, FIT)
    P.put("jog_ring", f"{sec}.jog", (jx, jy), sec, "Jog wheel, touch plate")
    P.place("jog_base", f"{sec}.jog_base", jx, jy, H, parent="faceplate")
    for q in ("jog_rim", "jog_plate", "jog_dial"):
        P.place(q, f"{sec}.{q}", jx, jy, ph(47.0, "6.8 mm above the top face", 0.5), parent=f"{sec}.jog")
    for i in range(3):
        t = math.radians(20 + 120 * i + (15 if left else 0))
        P.place(
            "jog_screw",
            f"{sec}.jog_screw_{i + 1}",
            round(float(jx) + 22.9 * math.cos(t), 2),
            round(float(jy) + 22.9 * math.sin(t), 2),
            round(Hf + 9.0, 2),
            face="top",
            parent=f"{sec}.jog_plate",
            rot=(37 * i) % 90,
            note="three on one circle; the wheel turns, so the angle is free",
        )
    for i in range(6):
        x = (26.4 if left else 315.6) + 22.83 * i
        nm = {4: ("Cue", "CUE"), 5: ("Play / pause", None)} if left else {0: ("Cue", "CUE"), 1: ("Play / pause", None)}
        n, w = nm.get(i, (f"Transport key {i + 1}", None))
        P.put("key_transport", f"{sec}.transport_{i + 1}", (X(x), Y(292.9)), sec, n, **(dict(label=w) if w else {}))

# ---- places: mixer -----------------------------------------------------------------------------------------------------------------
CH = [
    ("C", 159.9, 0.0, 160.2, 146.5),
    ("A", 195.9, 36.0, 197.3, 183.7),
    ("B", 260.05, 99.9, 259.0, 245.6),
    ("D", 296.1, 135.9, 295.9, 282.4),
]
SYNC, LOADX, FX1, PFLX, LEDX = (
    [152.5, 190.5, 250.7, 288.8],
    [171.2, 209.2, 269.5, 307.5],
    [152.9, 189.0, 253.1, 289.1],
    [160.2, 196.3, 260.4, 296.4],
    [149.6, 185.7, 270.1, 306.2],
)
for i, (c, kx, off, fx, _) in enumerate(CH):
    n = c.lower()
    P.put("knob_trim", f"mixer.trim_{n}", (X(kx), Y(22.4)), "mixer", f"Trim, channel {c}", label="TRIM")
    for w, y in (("HI", 49.3), ("MID", 76.35), ("LOW", 103.4)):
        P.put("knob_eq", f"mixer.{w.lower()}_{n}", (X(kx), Y(y)), "mixer", f"{w.title()}, channel {c}", label=w)
    P.put("key_wide", f"mixer.sync_{n}", (X(SYNC[i]), Y(122.3)), "mixer", f"Sync, channel {c}", label="SYNC")
    P.put("key_small", f"mixer.load_{n}", (X(LOADX[i]), Y(122.3)), "mixer", f"Load, channel {c}", label="LOAD")
    P.put("led_dot", f"mixer.led_filter_{n}", (X(LEDX[i]), Y(136.3)), "mixer", f"Lamp: filter {c}", light="#ff2a2a")
    P.put("knob_filter", f"mixer.filter_{n}", (X(kx), Y(151.3)), "mixer", f"Filter, channel {c}", label="FILTER")
    P.put("key_small", f"mixer.fx1_{n}", (X(FX1[i]), Y(171.4)), "mixer", f"FX 1 on channel {c}", label="1", group_label="FX")
    P.put(
        "key_small", f"mixer.fx2_{n}", (X(FX1[i] + 14.15), Y(171.4)), "mixer", f"FX 2 on channel {c}", label="2", group_label="FX"
    )
    P.put("key_wide", f"mixer.pfl_{n}", (X(PFLX[i]), Y(188.6)), "mixer", f"Headphone cue, channel {c}", label="PFL")
    P.put(
        "fader_cap",
        f"mixer.fader_{n}",
        (X(fx), Y(228.0, 0.5, what="cap on the second line of the scale")),
        "mixer",
        f"Channel fader {c}",
        slot=dict(x=X(fx - 1.3), y0=Y(208.2), y1=Y(265.2), w=ph(5.8, "slot with its light strip", 0.3, "TOP")),
    )
    P.place(
        "fader_light",
        f"mixer.fader_light_{n}",
        X(fx - 2.95),
        Y(236.7),
        round(Hf - 1.8, 2),
        parent="faceplate",
        note="A and B amber, C and D red",
    )
P.put("knob_eq", "mixer.master", (X(228.05), Y(22.4)), "mixer", "Master level", label="MASTER")
P.put("key_wide", "mixer.master_cue", (X(228.2), Y(41.4)), "mixer", "Master to headphones")
for i, (x, y) in enumerate(((221.1, 59.3), (235.1, 59.3), (221.1, 76.35), (235.1, 76.35))):
    P.put("key_small", f"mixer.key_{i + 1}", (X(x), Y(y)), "mixer", f"Mixer key {i + 1}")
P.put(
    "mini_cap",
    "mixer.small_fader",
    (X(228.2), Y(104.6, 0.4, what="cap on the middle line")),
    "mixer",
    "Small fader: balance of the sampler or the like",
    slot=dict(x=X(228.2), y0=Y(93.4), y1=Y(115.7), w=ph(3.1, "slot", 0.3, "TOPLIT")),
)
P.put("knob_encoder", "mixer.browser", (X(228.05), Y(139.8)), "mixer", "Browser: turn to browse, press", label="BROWSER")
P.put(
    "meter_window",
    "mixer.level_meter",
    (X(228.3), Y(209.2)),
    "mixer",
    "Master level meter, left and right",
    leds=dict(
        count=11,
        pitch=6.02,
        y0=196.3,
        columns=[223.4, 233.3],
        w=1.8,
        d=4.0,
        colors=["#ff3b30", "#ff3b30", "#ffa726"] + ["#3ddc6b"] * 8,
        shape="rect",
    ),
)
P.put(
    "fader_cap",
    "mixer.crossfader",
    (X(228.2), Y(292.6)),
    "mixer",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=Y(292.6), x0=X(200.0), x1=X(256.7), w=ph(3.1, "slot", 0.3, "TOP")),
)
for id, x, y, n, w, c in (
    ("led_usb", 71.0, 18.9, "Lamp: USB", "USB", "#d8ff5a"),
    ("led_adaptor", 80.9, 18.8, "Lamp: adaptor", "ADAPTOR", "#ff2a2a"),
    ("led_data", 357.0, 18.9, "Lamp: data send", "DATA SEND", "#ff2a2a"),
):
    P.put("led_dot", f"mixer.{id}", (X(x), Y(y)), "mixer", n, label=w, light=c)

# ---- places: front and rear wall ---------------------------------------------------------------------------------------------------------
F = lambda x: photo(round(x + OFF, 2), "FRONT+USEDFRONT", "front wall laid flat on two pictures", 0.4)
FY = dict(face="front", face_y=FW)
for id, x, n in (
    ("touch_left", 48.2, "Touch sensor, left jog"),
    ("touch_right", 73.3, "Touch sensor, right jog"),
    ("cf_curve", 98.4, "Crossfader curve"),
):
    P.put("push_knob", f"front.{id}", (F(x), Z(-19.4)), "front", n, named_on_top="TOUCH SENSOR / CF CURVE", **FY)
for id, x, n in (("mode_left", 155.2, "Mode, left deck"), ("mode_right", 301.8, "Mode, right deck")):
    P.put("mode_switch", f"front.{id}", (F(x), Z(-22.0)), "front", n, named_on_top="MODE", **FY)
P.put(
    "phones_knob",
    "front.cue_master",
    (F(344.6), Z(-19.0)),
    "front",
    "Headphones: cue or master",
    named_on_top="CUE / MASTER",
    **FY,
)
P.put("phones_knob", "front.phones_level", (F(376.6), Z(-19.0)), "front", "Headphones level", named_on_top="LEVEL", **FY)
P.put("phones_jack", "front.phones", (F(408.5), Z(-20.0)), "front", "Headphones, 6.35 mm", named_on_top="headphone sign", **FY)
RY = dict(face="rear", face_y=RW)
for i, (id, x, n) in enumerate(
    (
        ("mic1_level", 399.1, "MIC 1 level"),
        ("mic2_level", 348.7, "MIC 2 level"),
        ("line1_level", 265.9, "LINE 1 level"),
        ("line2_level", 218.6, "LINE 2 level"),
    )
):
    P.put("level_knob", f"rear.{id}", (RX(x), Z(-24.4)), "rear", n, label="LEVEL", **RY)
    P.place("pot_nut", f"rear.{id}_nut", RX(x), RW, Z(-24.4), face="rear", rot=(5, 33, 52, 20)[i], parent="rear_panel")
P.put("combo_jack", "rear.mic1", (RX(376.8), Z(-18.5)), "rear", "MIC 1", label="MIC 1", **RY)
P.put("combo_jack", "rear.mic2", (RX(326.9), Z(-18.5)), "rear", "MIC 2", label="MIC 2", **RY)
P.put("slide_switch", "rear.mic_routing", (RX(300.8), Z(-24.6)), "rear", "MIC routing", label="MIC ROUTING", **RY)
P.put("slide_switch", "rear.input_routing", (RX(283.4), Z(-24.6)), "rear", "Input routing", label="INPUT ROUTING", **RY)
for part, id, x, n, w, sub in (
    ("rca_red", "line1_r", 250.9, "Line 1, right", "LINE 1", "R"),
    ("rca_white", "line1_l", 236.2, "Line 1, left", "LINE 1", "L"),
    ("rca_red", "line2_r", 203.4, "Line 2, right", "LINE 2", "R"),
    ("rca_white", "line2_l", 188.6, "Line 2, left", "LINE 2", "L"),
):
    P.put(part, f"rear.{id}", (RX(x), Z(-24.4)), "rear", n, label=w, sublabel=sub, **RY)
P.put("jack_635", "rear.master_r", (RX(168.0), Z(-24.4)), "rear", "Master out, right", label="MASTER OUT", sublabel="R", **RY)
P.put("jack_635", "rear.master_l", (RX(151.4), Z(-24.4)), "rear", "Master out, left", label="MASTER OUT", sublabel="L", **RY)
P.put(
    "xlr_male", "rear.bal_r", (RX(127.3), Z(-18.0)), "rear", "Balanced out, right", label="MASTER OUT (BAL.)", sublabel="R", **RY
)
P.put("xlr_male", "rear.bal_l", (RX(99.6), Z(-18.0)), "rear", "Balanced out, left", label="MASTER OUT (BAL.)", sublabel="L", **RY)
P.put("dc_jack", "rear.dc", (RX(79.6), Z(-24.8)), "rear", "DC 7.5 V in", label="ADAPTOR", **RY)
P.put("slide_switch", "rear.power", (RX(65.4), Z(-24.6)), "rear", "Power switch", label="POWER", sublabel="OFF ON", **RY)
P.put("usb_b", "rear.usb", (RX(48.1), Z(-25.1)), "rear", "USB", label="USB", **RY)
P.put("lock_slot", "rear.lock", (RX(422.8), Z(-17.6)), "rear", "Security lock slot", **RY)
P.put("serial_label", "rear.serial", (RX(190.5), Z(-8.2)), "rear", "Serial number label", **RY)

# ---- 5. printing on the top: boxes in the frame of the faceplate, read on two pictures laid flat, +-0.25 mm -----------------------------------
B = lambda b: [round(v + OFF, 2) for v in b]


def say(text, b, color=WHITE, **k):
    P.text(text, B(b), "TOP+TOPLIT", color=color, **k)


def area(b, color=GREY, pts=None, **k):
    if pts:
        P.print("printed_icon", B(b), "TOP+TOPLIT", icon="coloured field", outline=[B(p) for p in pts], color=color, **k)
    else:
        P.print("printed_box", B(b), "TOP+TOPLIT", color=color, corner_r=k.pop("corner_r", 2.0), **k)


def bars(L, mm=0.6, color=WHITE):
    for x0, y0, x1, y1 in L:
        P.print(
            "printed_line",
            B(
                [
                    min(x0, x1) - (mm / 2 if x0 == x1 else 0),
                    min(y0, y1) - (mm / 2 if y0 == y1 else 0),
                    max(x0, x1) + (mm / 2 if x0 == x1 else 0),
                    max(y0, y1) + (mm / 2 if y0 == y1 else 0),
                ]
            ),
            "TOP+TOPLIT",
            points=[B([x0, y0]), B([x1, y1])],
            line_mm=mm,
            color=color,
        )


def path(L, mm=0.6, color=WHITE, close=False):
    q = [B(p) for p in L] + ([B(L[0])] if close else [])
    P.print(
        "printed_path",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        "TOP+TOPLIT",
        points=q,
        line_mm=mm,
        color=color,
    )


def ends(x, y, dy=8.6, dx=4.9):
    P.print(
        "printed_arc",
        B([x - dx - 1.2, y + dy - 1.2, x - dx + 1.2, y + dy + 1.2]),
        "TOP+TOPLIT",
        centre=B([x - dx, y + dy]),
        r_outer=1.2,
        w_centre=0.5,
        w_ends=0.5,
        arcs=[dict(a0=0, a1=360)],
        color=WHITE,
        note="open ring: lower end of the travel",
    )
    P.print(
        "printed_dots",
        B([x + dx - 1.15, y + dy - 1.15, x + dx + 1.15, y + dy + 1.15]),
        "TOP+TOPLIT",
        points=[B([x + dx, y + dy])],
        dot_mm=2.3,
        color=WHITE,
        note="full disc: upper end of the travel",
    )


def phones(x, y, r=2.8):
    P.print(
        "printed_icon",
        B([x - r, y - 2.8, x + r, y + 2.8]),
        "TOP+TOPLIT",
        icon="headphones",
        color=WHITE,
        line_mm=0.5,
        outlines=[
            [B([x + r * math.cos(math.radians(a)), y + 0.3 - r * math.sin(math.radians(a))]) for a in range(-20, 201, 20)],
            [B([x - 0.7, y - 0.4]), B([x - 0.7, y + 2.6]), B([x - 1.6, y + 2.6]), B([x - 1.6, y - 0.4]), B([x - 0.7, y - 0.4])],
            [B([x + 0.7, y - 0.4]), B([x + 0.7, y + 2.6]), B([x + 1.6, y + 2.6]), B([x + 1.6, y - 0.4]), B([x + 0.7, y - 0.4])],
        ],
    )


# grey fields
fxp = [
    (13.3, 18.0),
    (24.8, 18.0),
    (28.3, 19.2),
    (34.8, 24.2),
    (38.5, 25.4),
    (138.3, 25.4),
    (140.3, 27.4),
    (140.3, 58.8),
    (138.3, 60.8),
    (39.0, 60.8),
    (37.1, 59.0),
    (36.8, 55.2),
    (35.4, 52.4),
    (28.4, 46.7),
    (24.6, 45.2),
    (13.3, 45.2),
    (11.3, 43.2),
    (11.3, 20.0),
]
mir = lambda L: [(round(456.15 - x, 2), y) for x, y in L]
for q in (fxp, mir(fxp)):
    area([min(p[0] for p in q), 18.0, max(p[0] for p in q), 60.8], pts=q)
area([35.2, 84.0, 140.3, 146.1])
area([316.4, 84.0, 421.4, 146.0])
area([14.3, 280.1, 153.5, 304.4])
area([303.2, 279.9, 442.9, 303.7])
area([71.3, 70.8, 97.4, 76.6], corner_r=0.8)
area([353.0, 70.8, 378.5, 76.6], corner_r=0.8)
red = [
    (143.0, 116.1),
    (213.3, 116.1),
    (219.0, 123.4),
    (237.6, 123.4),
    (243.0, 116.1),
    (313.6, 116.1),
    (314.0, 116.5),
    (314.0, 132.6),
    (313.6, 133.0),
    (249.5, 133.0),
    (239.3, 152.6),
    (217.6, 152.6),
    (207.7, 133.0),
    (143.0, 133.0),
    (142.6, 132.6),
    (142.6, 116.5),
]
area([142.6, 116.1, 314.0, 152.6], RED, red)
area(
    [213.4, 50.2, 243.3, 123.4],
    pts=[
        (214.2, 50.2),
        (242.5, 50.2),
        (243.3, 51.0),
        (243.3, 116.0),
        (237.6, 123.4),
        (219.0, 123.4),
        (213.4, 116.0),
        (213.4, 51.0),
    ],
)
# title frames
for q in (
    [(144.3, 5.0), (172.8, 5.0), (174.4, 5.8), (178.0, 10.4), (148.2, 10.4), (147.2, 9.8)],
    [(177.3, 5.0), (210.8, 5.0), (211.8, 6.0), (211.8, 9.4), (210.8, 10.4), (181.6, 10.4), (180.6, 9.8)],
    [(246.0, 5.0), (279.6, 5.0), (276.6, 9.8), (275.6, 10.4), (246.0, 10.4), (245.2, 9.6), (245.2, 5.8)],
    [(284.0, 5.0), (312.6, 5.0), (309.6, 9.8), (308.6, 10.4), (279.0, 10.4), (282.4, 5.8)],
):
    path(q, 0.5, close=True)
path(
    [(214.6, 4.9), (242.6, 4.9), (243.6, 5.9), (243.6, 9.6), (242.6, 10.6), (214.6, 10.6), (213.6, 9.6), (213.6, 5.9)],
    0.5,
    "#e0303c",
    True,
)
path([(213.6, 12.0), (213.6, 47.4), (214.6, 48.4), (242.6, 48.4), (243.6, 47.4), (243.6, 12.0)], 0.5, "#e0303c")
bars([(179.4, 11.8, 179.4, 115.0), (277.3, 11.8, 277.3, 115.0), (179.4, 134.5, 179.4, 265.8), (277.3, 134.5, 277.3, 265.8)], 0.6)
for t, x0, x1 in (
    ("CH-C", 156.3, 166.6),
    ("CH-A", 190.8, 201.0),
    ("MASTER", 220.0, 236.7),
    ("CH-B", 256.0, 266.2),
    ("CH-D", 290.4, 300.8),
):
    say(t, [x0, 6.2, x1, 9.2])
for i, (c, kx, off, fx, lx) in enumerate(CH):
    right = c in "BD"
    k = kx - (260.05 if right else 159.9)
    for t, (a, b), (r0, r1), (y0, y1) in (
        ("TRIM", (146.9, 155.3), (265.2, 273.8), (12.4, 15.0)),
        ("HI", (149.5, 153.1), (267.5, 271.2), (38.7, 41.4)),
        ("MID", (148.0, 154.4), (266.3, 272.7), (66.4, 69.1)),
        ("LOW", (147.0, 155.1), (265.3, 273.5), (92.7, 95.4)),
    ):
        say(t, [(r0 if right else a) + k, y0, (r1 if right else b) + k, y1])
    for y in (22.4, 49.3, 76.35, 103.4):
        ends(kx + (0.2 if c in "CA" else -0.1), y)
    say("SYNC", [SYNC[i] - 4.7, 128.6, SYNC[i] + 5.0, 131.4])
    say("LOAD", [LOADX[i] - 4.8, 128.6, LOADX[i] + 4.9, 131.4])
    fl = [154.1, 190.1, 254.0, 290.0][i]
    say("FILTER", [fl, 135.2, fl + 12.2, 138.1])
    say("LP", [147.1 + off, 159.2, 150.9 + off, 161.6])
    say("HP", [168.8 + off, 159.2, 173.0 + off, 161.6])
    say("1", [152.2 + off, 163.7, 153.8 + off, 166.3])
    say("FX", [158.0 + off, 163.7, 162.4 + off, 166.3])
    say("2", [165.9 + off, 163.7, 168.0 + off, 166.3])
    say("PFL", [156.9 + off, 180.2, 163.5 + off, 182.9])
    phones(172.6 + off, 188.8)
    say(c, [157.8 + off, 198.2, 162.7 + off, 203.5], style="outlined")
    bars(
        [(lx + 1.1, y, lx + 8.5, y) for y in (214.4, 228.0, 259.4)]
        + [(lx + 15.7, y, lx + 26.1, y) for y in (214.4, 228.0, 259.4)],
        0.7,
    )
ends(228.4, 22.4)
phones(239.8, 41.4)
say("BROWSER", [218.9, 126.1, 237.2, 129.1])
P.print(
    "printed_icon",
    B([238.4, 131.2, 241.9, 135.3]),
    "TOP",
    icon="arrow down into a hand: press the knob",
    color=WHITE,
    outlines=[
        [
            B(p)
            for p in (
                (239.7, 131.2),
                (240.6, 131.2),
                (240.6, 132.1),
                (241.3, 132.1),
                (240.15, 133.3),
                (239.0, 132.1),
                (239.7, 132.1),
                (239.7, 131.2),
            )
        ]
    ],
    note="under the arrow a small bracket 3.5 mm wide",
)
path([(238.6, 135.3), (238.6, 134.2), (239.3, 133.7), (241.0, 133.7), (241.7, 134.2), (241.7, 135.3)], 0.5)
bars([(219.0, y, 226.2, y) for y in (97.0, 104.5, 112.0)] + [(230.2, y, 237.3, y) for y in (97.0, 104.5, 112.0)], 0.6)
bars([(x, y0, x, y1) for x in (205.6, 228.2, 250.6) for y0, y1 in ((280.3, 290.3), (294.9, 305.0))], 0.8)
P.brand(B([218.8, 163.6, 237.8, 175.8]), "TOP", "glowing emblem behind the meter window")
P.brand(B([21.6, 5.2, 69.6, 15.6]), "TOP", "red maker's logo")
P.brand(B([379.6, 9.0, 412.2, 15.4]), "TOPLIT", "outlined model name")
say("USB MIDI AND AUDIO CONTROLLER", [380.1, 5.0, 436.9, 7.7])
say("USB", [61.1, 17.5, 67.5, 20.1])
say("ADAPTOR", [85.1, 17.5, 100.0, 20.1])
say("DATA SEND", [335.8, 17.6, 353.3, 20.1])
for s, dx in (("L", 0.0), ("R", 281.65)):
    left = s == "L"
    for i in range(3):
        ends(ROW[i] + 0.3 + dx, 35.8, 8.2, 4.9)
    ends(128.2 + dx, 35.8, 8.9, 5.25)
    x0 = 0 if left else 418.1
    say("TEMPO", [12.8, 50.6, 25.4, 53.4] if left else [431.0, 50.8, 443.6, 53.6])
    say("PICK UP", [34.6, 63.1, 46.8, 65.8] if left else [409.1, 63.3, 421.2, 65.9])
    say("SHIFT", [72.3, 72.1, 81.6, 74.8] if left else [353.4, 72.4, 362.7, 75.0])
    for i in range(11):
        y, long = 64.3 + 6.01 * i, i in (0, 5, 10)
        if left:
            bars([(6.3 if long else 7.2, y, 16.6, y), (21.2, y, 31.5 if i == 10 else 28.8 if long else 30.6, y)], 0.7)
        else:
            bars([(439.7, y, 449.0 if long else 448.0, y), (425.8 if i == 10 else 427.5 if long else 426.8, y, 434.9, y)], 0.7)
    say("DECK SELECT", [8.6, 137.1, 33.4, 140.2] if left else [423.4, 137.3, 448.0, 140.1])
    for t, b in (
        (("C", [5.9, 145.2, 9.6, 149.4]), ("A", [31.6, 145.2, 35.5, 149.4]))
        if left
        else (("B", [421.2, 145.6, 424.6, 149.4]), ("D", [446.9, 145.6, 450.3, 149.4]))
    ):
        say(t, b)
    say("VINYL", [127.9, 163.4, 138.0, 166.2] if left else [318.0, 163.4, 328.2, 166.2])
    b0 = 112.1 if left else 310.0
    path([(b0, 282.0), (b0, 280.7), (b0 + 34.4, 280.7), (b0 + 34.4, 282.0)], 0.6)
    say("A" if left else "B", [b0 + 15.6, 277.0, b0 + 18.4, 279.6])
    say("CUE", [b0 + 2.4, 281.2, b0 + 8.9, 283.8])
    x1 = b0 + 25.4
    P.print(
        "printed_icon",
        B([x1, 281.3, x1 + 6.8, 283.7]),
        "TOP",
        icon="play / pause",
        color=WHITE,
        outlines=[
            [B(p) for p in ((x1, 281.3), (x1 + 2.1, 282.5), (x1, 283.7), (x1, 281.3))],
            [B(p) for p in ((x1 + 2.6, 283.7), (x1 + 3.6, 281.3), (x1 + 4.0, 281.3), (x1 + 3.0, 283.7), (x1 + 2.6, 283.7))],
            [B(p) for p in ((x1 + 4.6, 281.3), (x1 + 5.3, 281.3), (x1 + 5.3, 283.7), (x1 + 4.6, 283.7), (x1 + 4.6, 281.3))],
            [B(p) for p in ((x1 + 6.0, 281.3), (x1 + 6.7, 281.3), (x1 + 6.7, 283.7), (x1 + 6.0, 283.7), (x1 + 6.0, 281.3))],
        ],
    )
say("L", [45.1, 306.2, 46.9, 308.8])
say("TOUCH SENSOR", [48.2, 306.2, 72.5, 308.8])
say("R", [74.3, 306.2, 76.5, 308.8])
say("CF CURVE", [90.0, 306.2, 105.5, 308.8])
for xs_, m in (((149.7, 155.1, 160.5), (163.6, 172.9)), ((295.7, 301.1, 306.6), (283.5, 292.7))):
    P.print(
        "printed_dots",
        B([xs_[0] - 0.8, 306.6, xs_[2] + 0.8, 308.2]),
        "TOP",
        points=[B([x, 307.4]) for x in xs_],
        dot_mm=1.5,
        color=WHITE,
    )
    say("MODE", [m[0], 306.1, m[1], 308.8])
say("CUE / MASTER", [332.8, 306.2, 354.6, 308.8])
say("LEVEL", [371.0, 306.2, 381.0, 308.8])
bars([(355.8, 307.6, 370.0, 307.6), (382.0, 307.6, 398.6, 307.6)], 0.5)
phones(402.5, 306.8)
P.print(
    "printed_icon",
    B([407.1, 306.6, 409.6, 308.4]),
    "TOP",
    icon="arrow to the front edge",
    color=WHITE,
    outline=[B(p) for p in ((407.1, 306.6), (409.6, 306.6), (408.35, 308.4))],
)

# ---- printing on the rear panel: x as on the top, z from the top face down in the list, above the desk in the packet -------------------------------
LG = "#d4d6d2"


def back(text, x0, x1, z1, z0, **k):
    P.text(
        text,
        [round(x0 + OFF, 2), round(Hf + z0, 2), round(x1 + OFF, 2), round(Hf + z1, 2)],
        "REAR+REARSTR",
        face="rear",
        color=LG,
        face_y=RW,
        **k,
    )


def rline(x, z1, z0, w=0.5):
    P.print(
        "printed_line",
        [round(x + OFF - w / 2, 2), round(Hf + z0, 2), round(x + OFF + w / 2, 2), round(Hf + z1, 2)],
        "REAR",
        face="rear",
        points=[[round(x + OFF, 2), round(Hf + z0, 2)], [round(x + OFF, 2), round(Hf + z1, 2)]],
        line_mm=w,
        color=LG,
    )


for r in (
    ("LEVEL", 394.8, 404.0, -12.6, -14.9),
    ("MIN", 403.0, 407.7, -31.7, -33.9),
    ("MAX", 390.4, 396.0, -31.7, -33.9),
    ("MIC 1", 373.2, 381.0, -31.5, -33.9),
    ("LEVEL", 344.9, 354.0, -12.5, -14.8),
    ("MIN", 352.9, 357.5, -31.7, -33.8),
    ("MAX", 340.3, 345.8, -31.7, -33.8),
    ("MIC 2", 322.9, 330.8, -31.3, -33.8),
    ("MIC ROUTING", 295.2, 311.9, -13.9, -16.2),
    ("DIRECT", 302.4, 311.9, -17.0, -19.1),
    ("(MASTER)", 301.4, 311.9, -19.4, -21.4),
    ("DECK C/D", 293.8, 305.8, -28.0, -30.2),
    ("INPUT ROUTING", 272.5, 292.0, -13.9, -16.2),
    ("DIRECT", 282.6, 292.0, -17.0, -19.1),
    ("(MASTER)", 281.6, 292.0, -19.4, -21.4),
    ("DECK C/D", 275.4, 287.3, -28.0, -30.2),
    ("Made in Malaysia", 226.0, 243.7, -9.5, -11.7),
    ("SERIAL NO.", 209.2, 221.5, -9.5, -11.7),
    ("INPUT", 224.4, 234.1, -12.8, -15.5),
    ("LEVEL", 255.5, 263.5, -13.8, -16.0),
    ("LINE 1", 239.4, 248.0, -13.8, -16.0),
    ("MIN", 269.8, 274.3, -31.6, -33.6),
    ("MAX", 257.2, 262.8, -31.6, -33.6),
    ("R", 250.6, 252.2, -31.2, -33.2),
    ("L", 235.8, 237.0, -31.2, -33.2),
    ("LEVEL", 208.7, 216.7, -13.8, -16.0),
    ("LINE 2", 192.2, 201.2, -13.8, -16.0),
    ("MIN", 222.8, 227.4, -31.4, -33.5),
    ("MAX", 210.2, 215.9, -31.4, -33.5),
    ("R", 203.5, 205.2, -31.2, -33.2),
    ("L", 188.8, 190.0, -31.2, -33.2),
    ("MASTER OUT", 150.9, 169.7, -12.9, -15.3),
    ("R", 173.8, 175.4, -31.0, -33.1),
    ("L", 156.5, 157.8, -31.0, -33.1),
    ("R", 133.9, 135.6, -27.6, -29.7),
    ("L", 105.0, 106.4, -27.6, -29.7),
    ("MASTER OUT (BAL.)", 98.8, 126.9, -31.3, -33.9),
    ("USB MIDI AND AUDIO CONTROLLER", 41.8, 85.5, -12.0, -14.2),
    ("ADAPTOR", 73.2, 85.4, -16.3, -18.4),
    ("POWER", 60.4, 69.8, -16.3, -18.4),
    ("OFF", 65.9, 71.1, -19.5, -21.4),
    ("ON", 59.9, 63.6, -19.5, -21.4),
    ("DC 7.5V 1000mA", 63.9, 85.7, -31.4, -33.3),
    ("USB", 44.5, 49.8, -16.3, -18.4),
):
    back(*r)
rline(293.0, -14.2, -33.4)
rline(180.0, -12.8, -34.4)
rline(230.0, -17.5, -33.5, 0.35)
for b, w in (
    ([249.0, -12.0, 283.0, -4.4], "maker's logo"),
    ([210.0, -8.4, 243.8, -5.0], "maker's company name"),
    ([59.8, -11.0, 85.7, -6.0], "model name"),
    ([142.0, -11.5, 151.0, -5.0], "CE mark"),
):
    P.brand([round(b[0] + OFF, 2), round(Hf + b[1], 2), round(b[2] + OFF, 2), round(Hf + b[3], 2)], "REAR", w, face="rear")


def strokes(L, w, what):
    """several strokes on the rear panel; x as on the top, z from the top face down"""
    q = [[round(a + OFF, 2), round(Hf + b, 2), round(c + OFF, 2), round(Hf + d, 2)] for a, b, c, d in L]
    P.print(
        "printed_lines",
        [
            min(min(v[0], v[2]) for v in q),
            min(min(v[1], v[3]) for v in q),
            max(max(v[0], v[2]) for v in q),
            max(max(v[1], v[3]) for v in q),
        ],
        "REAR+REARSTR",
        face="rear",
        points=q,
        line_mm=w,
        color=LG,
        note=what,
    )


def ring(x, z, r, w, a0=0, a1=360, note=None):
    P.print(
        "printed_arc",
        [round(x + OFF - r, 2), round(Hf + z - r, 2), round(x + OFF + r, 2), round(Hf + z + r, 2)],
        "REAR+REARSTR",
        face="rear",
        centre=[round(x + OFF, 2), round(Hf + z, 2)],
        r_outer=r,
        w_centre=w,
        w_ends=w,
        arcs=[dict(a0=a0, a1=a1)],
        color=LG,
        note=note,
    )


P.print(
    "printed_box",
    [420.0, round(Hf - 12.4, 2), 425.6, round(Hf - 7.8, 2)],
    "REARSTR",
    face="rear",
    color=LG,
    corner_r=0.2,
    note="body of the padlock sign over the lock slot; a dark letter stands in it, leave it out",
)
strokes(
    [
        (420.4, -7.8, 420.4, -6.6),
        (420.4, -6.6, 421.2, -5.4),
        (421.2, -5.4, 422.3, -5.0),
        (422.3, -5.0, 423.4, -5.4),
        (423.4, -5.4, 424.2, -6.6),
        (424.2, -6.6, 424.2, -7.8),
    ],
    0.8,
    "shackle of the padlock sign",
)
strokes(
    [
        (415.3, -22.5, 422.2, -29.6),
        (415.3, -29.6, 422.2, -22.5),
        (416.6, -23.5, 421.0, -23.5),
        (417.0, -23.9, 417.6, -29.0),
        (420.6, -23.9, 420.0, -29.0),
        (417.6, -29.0, 420.0, -29.0),
    ],
    0.4,
    "crossed-out waste bin",
)
P.print(
    "printed_box",
    [416.2, round(Hf - 32.6, 2), 422.2, round(Hf - 31.0, 2)],
    "REARSTR",
    face="rear",
    color=LG,
    corner_r=0.1,
    note="bar under the waste bin",
)
ring(68.6, -29.2, 1.6, 0.5, note="polarity sign, ring")
ring(68.6, -29.2, 0.7, 0.7, note="polarity sign, dot")
strokes(
    [
        (73.4, -29.2, 72.2, -29.2),
        (72.8, -28.6, 72.8, -29.8),
        (71.5, -29.2, 69.3, -29.2),
        (67.0, -29.2, 65.2, -29.2),
        (64.6, -29.2, 63.2, -29.2),
    ],
    0.45,
    "polarity sign: plus inside, minus outside",
)
ring(36.3, -14.3, 3.9, 0.25, note="earth sign; on the bonedo unit, not on the maker's picture")
strokes(
    [(36.3, -11.3, 36.3, -15.0), (39.0, -15.0, 33.6, -15.0), (38.0, -15.7, 34.6, -15.7), (37.2, -16.4, 35.4, -16.4)],
    0.25,
    "earth sign; on the bonedo unit, not on the maker's picture",
)

# ---- 7. proof ------------------------------------------------------------------------------------------------------------------------------------
import json as _j

if os.path.exists(f"{RAW}/work/cam-points.json"):
    for k, c in _j.load(open(f"{RAW}/work/cam-points.json")).items():
        P.camera(
            k,
            {tuple(p[0]): tuple(p[1]) for p in c["points"]},
            test=[" ".join(f"{n}{float(v):g}" for n, v in zip("xyz", p)) for p in c["test"]],
            name=c["name"],
            note=c["note"],
        )
P.gaps = [
    "No owner's manual, quick start guide, service manual or drawing could be opened: the quick start guide at zzounds shows a bot check, the Serato guide answers 403, no other copy was found. They would name every key and give the exact sheet thickness.",
    "The names of most deck keys, effect knobs and encoders are not printed on the faceplate: the box has foil overlay sheets for them. Their names in this packet only say where they are.",
    "The end walls are seen only at a grazing angle (left end on LEFT, right end on RIGHT): how far they lie behind the edge of the faceplate, and the depth of their long recess, are estimates; the recess itself is measured to about 1.5 mm.",
    "The published depth of 328 mm with controls: the pictures give 331 with a front knob popped out and 325 from the rear knobs to the front edge of the faceplate; the page does not say how it was taken.",
    "The published height of 61 mm with controls is 1.7 mm more than the pictures give (40.2 mm to the top face and 19 mm for the tallest knobs); the height above the desk is good to about 0.8 mm.",
    "The rear panel stands 2.8 mm (+-1.4) behind the edge of the faceplate: seen from two directions that are close to each other.",
    "The underside was measured on a VCI-400TR (same body, rating label says VCI-400) and checked with two pictures of a black VCI-400: +-1.5 mm. Only the front right foot and the two rear feet are seen well; the front left one is mirrored.",
    "The openings under the jog wheels, the inside of the case and the wall thickness are not measured.",
    "The deck select levers stand to one side on every picture (C / A or B / D); this packet shows them toward C and B.",
    "Widths were scaled with 456 mm for the faceplate (published 457 mm for the whole unit): a common scale error of up to 0.4 % is possible.",
]
P.brief = dict(
    summary="A flat, heavy four-channel DJ controller: one black metal faceplate over a black case with champagne metal corner guards, two jog wheels with a clear rim, eight white pads and six transport keys on each deck, a four-channel mixer with red filter knobs in the middle.",
    start_from="vestax-vci-380 for the knobs, fader caps and small sockets (same maker, same family); the case, jog wheel, keys and guards are new.",
    new_shapes=[
        "Corner guard with bent foot arm and octagon ring",
        "Red stepped FILTER knob with a milled pointer groove",
        "Jog wheel: clear ring, silver bevel ring, grooved plate, middle knob with three hollows",
        "Channel fader slot with a clear light strip beside the lever",
        "Trapezoid rear panel in a moulded frame",
    ],
)
P.play = [
    "What a control does is only taken from its printed name, the overlay-free faceplate and the reviews.",
    "SHIFT gives a second function to the keys.",
    "DECK SELECT: the left side plays deck C or A, the right side B or D.",
    "TEMPO: no detent in the middle; the red lamp shows zero, the green one PICK UP.",
    "FILTER: low pass to the left (LP), high pass to the right (HP).",
    "FX 1 and 2 under each FILTER send the channel to an effect unit.",
    "Middle knob of the jog wheel: LOOSEN or TIGHTEN.",
    "MODE switches in the front: three positions for each side.",
    "MIC ROUTING and INPUT ROUTING: DIRECT to the master or to DECK C/D.",
    "It works as a mixer without a computer.",
]
P.extra["variants"] = [
    dict(
        name="VCI-400DJ (Serato DJ edition)",
        same_body=True,
        differences=["silver-white faceplate with its own printing"],
        pictures=["https://djworx.com/plugging-playing-mini-innofader/"],
    ),
    dict(
        name="VCI-400TR (Traktor edition)",
        same_body=True,
        differences=["black faceplate with other printing", "silver jog plates", "grey filter knobs", "amber keys"],
        pictures=["https://auctions.yahoo.co.jp/jp/auction/g1243942028"],
    ),
    dict(
        name="VCI-400SE Ean Golden Edition",
        same_body=True,
        differences=["faceplate with other printing, no red band"],
        pictures=["https://djtechtools.com/2011/09/30/vestax-vci-400-exclusive-video-and-photos/"],
    ),
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
