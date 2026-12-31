"""Bozak AR-6 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Needs the private raw folder /home/user/raw/bozak-ar-6/ (or RAW=...). MEASURE_KIT names the kit folder.

HOW THE UNIT STANDS IN THIS PACKET: UPRIGHT, as in a rack, control panel toward the player. All controls are on the FRONT wall (face front), all
sockets on the REAR wall, the top face is the plain top cover. x to the right, y from the rear panel toward the player, z up from the lower edge of the panel.
(The kit's other way, on its back with the panel up as in union-audio-orbit-6, is not possible: this case is 203 mm deep, the studio takes 185 mm of height at most.)
Frame of the readings below: the panel itself, x to the right, y down from its upper edge, z out of its face. at(), V() and YD() turn it into the packet's frame.
"""

import os, sys, math

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "bozak-ar-6"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# =================================================================================================================== 1. SOURCES
S = P.source
S(
    "SPEC",
    url="https://www.bozak.com/product/ar-6-mixer/",
    title="Maker's product page of the AR-6: 3U rack, 133 x 483 x 203 mm (H x W x D), 6 kg",
    kind="page",
)
S(
    "UKSPEC",
    url="https://bozak.co.uk/products/ar6.html",
    title="Maker's UK shop page: same size, sockets, crossover points, voltage",
    kind="page",
)
S(
    "SQPAGE",
    url="https://www.bozak.com/product/ar-6-squared/",
    title="Maker's product page of the sister AR-6 Squared",
    kind="page",
)
S(
    "IEC",
    "manual/IEC-60297-3-100-2008.pdf",
    page=8,
    title="IEC 60297-3-100: 19 inch panel 482.6 x 132.55 mm for 3U, slot places and size (sample pages)",
    kind="standard",
    tag="pub",
    tol=0.4,
)
S(
    "KNOBTE",
    "manual/Knobs_cat.pdf",
    page=17,
    title="TE Alcoswitch knob catalogue p.17, PKJ series: straight knurl, bar pointer with line, spun aluminium inlay (type of the knobs, not their exact sizes)",
    kind="part sheet",
)
S("FLAT", "photo/bozak_Bozak-AR-6-FRONT.jpg", title="Maker picture, AR-6, control panel straight, 1200 px", tag="photo", tol=0.3)
S("ANGLED", "photo/bozak_Bozak-AR-6-ANGLED.jpg", title="Maker picture, AR-6, three-quarter view, 1200 px", tag="photo", tol=0.4)
S("REAR", "photo/bozak_Bozak-AR-6-REAR.jpg", title="Maker picture, AR-6, rear panel straight, 1200 px", tag="photo", tol=0.3)
S(
    "SQF",
    "photo/bozak_Bozak-AR-6mk2-FRONT-scaled.jpg",
    title="Maker picture, sister AR-6 Squared, panel straight, 2560 px: same scales and knobs",
    tag="photo",
    tol=0.2,
)
S(
    "SQR",
    "photo/bozak_Bozak-AR-6mk2-REAR-scaled.jpg",
    title="Maker picture, sister AR-6 Squared, rear straight, 2560 px: same case and sockets",
    tag="photo",
    tol=0.3,
)
S(
    "SQA",
    "photo/bozak_Bozak-AR-62-ANGLED.jpg",
    title="Maker picture, sister AR-6 Squared, three-quarter view, 1886 px: same case and knobs",
    tag="photo",
    tol=0.4,
)
for k_, f_, t_ in (
    ("U_AR6", "ar6", "AR-6 three-quarter view"),
    ("U_SQ", "mk2", "AR-6 Squared three-quarter view"),
    ("U_FRONT", "front", "AR-6 panel straight"),
):
    S(
        k_,
        f"photo/undistorted_{f_}.jpg",
        title=f"Own copy of the maker picture ({t_}), bend of the lens taken out: the camera of this packet fits this copy",
        tag="photo",
        tol=0.3,
    )
S("INSIDE", "photo/bozak_Closeup-AR-6-internals-01.jpg", title="Maker close-up, AR-6 open: boards, toroid transformer")
S("CLOSE1", "photo/bozak_Closeup-EQ-6-01.jpg", title="Maker close-up of the sister EQ-6: knobs and scales")
S(
    "CLOSE2",
    "photo/bozak_Closeup-EQ-6-02.jpg",
    title="Maker close-up of the sister EQ-6: the small knob from the side, chrome washer under it, LED in its chrome bezel",
)
S(
    "CLOSE3",
    "photo/bozak_Closeup-EQ-6-03.jpg",
    title="Maker close-up of the sister EQ-6, rear corner: RCA, jack, mains inlet, screws",
)
S("USED_F", "photo/reverb_rvpblpnexswfqhcgtcyz.jpg", title="Used AR-6 of 2017: panel, with the owner's manual")
S("USED_F2", "photo/reverb_sobpuohfpi2ypyyugoqq.jpg", title="Used AR-6 of 2017: panel")
S(
    "USED_TOP",
    "photo/reverb_e7yvqnhnjiwsrhihvyjw.jpg",
    title="Used AR-6 of 2017 from above: top cover and its screws",
    tag="photo",
    tol=2,
)
S(
    "USED_BOT",
    "photo/reverb_f9cxdcsvzwhqfe6ipxjd.jpg",
    title="Used AR-6 of 2017 from below: bottom cover and its screws",
    tag="photo",
    tol=2,
)
S(
    "USED_L",
    "photo/reverb_p2lvkygov2akkvj4iuw2.jpg",
    title="Used AR-6 of 2017: plain left end, sockets from the side",
    tag="photo",
    tol=1.5,
)
S(
    "USED_R",
    "photo/reverb_zpyvbv984fbyk3irqejp.jpg",
    title="Used AR-6 of 2017: right end with six screws and the bracket",
    tag="photo",
    tol=1.5,
)
S(
    "USED_R1",
    "photo/reverb_b1pcnhbg8cjdevh8bihe.jpg",
    title="Used AR-6 of 2017: rear, line and phono inputs, send and return jacks",
)
S("USED_R2", "photo/reverb_bfqiuzjijacftru4uv7i.jpg", title="Used AR-6 of 2017: rear, booth and master sockets, voltage selector")
S("USED_R3", "photo/reverb_gxjbmhbls4jblpkq4mwf.jpg", title="Used AR-6 of 2017: rear")
S("USED_IEC", "photo/reverb_wviltdwgnsvhbupj9zrq.jpg", title="Used AR-6 of 2017: mains inlet and serial plate")
S(
    "BLOGF",
    "photo/tumblr_871cad863b241f147881775729237089c27f2de7.jpg",
    title="Maker's blog photo: EQ-6 above AR-6, both from the front",
)
S(
    "BLOGR",
    "photo/tumblr_aaa66e320c50a7877df7004734f756bcfab3324d.jpg",
    title="Maker's blog photo: rear of EQ-6 and AR-6 with cables plugged in",
)
S(
    "NEUTRIK",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/manual/114029_neurik_connectors_guide.pdf",
    page=20,
    title="Neutrik guide: XLR chassis sockets of the B series, round metal collar, screws 19.8 x 19.8 mm",
    kind="part sheet",
)
S(
    "HIDJAX",
    url="https://images.static-thomann.de/pics/atg/atgdata/document/specs/211750_datasheet.pdf",
    page=1,
    title="Switchcraft Hi-D Jax data sheet: 6.35 mm jack with threaded metal bush (type)",
    kind="page",
)
S(
    "RCAJ",
    url="https://www.sameskydevices.com/product/resource/rcj-04.pdf",
    title="Same Sky RCJ-04 phono socket data sheet (type)",
    kind="page",
)
S(
    "GNDSCREW",
    url="https://cdn.shopify.com/s/files/1/0585/4419/3741/files/DS_24790_0096__en.pdf",
    title="Knurled thumb screw DIN 464 (type of the ground posts)",
    kind="page",
)
S(
    "ISO14581",
    url="https://cdn.standards.iteh.ai/samples/56219/1ae60f07e2a24bb691e8e71ff0a064f4/ISO-14581-2013.pdf",
    title="ISO 14581 countersunk screw, table 1",
    kind="page",
)

# =============================================================================================================== 2. FRAME AND BODY
DEEP = pub(203, "SPEC", "face of the panel to the rear panel; the three-quarter pictures read 195.7 and 205.6", 1.0)
HP = 132.55  # height of the panel
W, D = pub(482.6, "IEC", "the maker rounds it to 483", 0.4), DEEP
H = photo(132.5, "SQA+SQR+REAR", "outer face of the top cover, level with the upper edge of the panel (132.55)", 0.7)
FOOT = photo(0.05, "SQA+SQR", "the bottom cover is level with the lower edge of the panel", 0.7)
V = lambda y: HP - y  # down the panel -> above the desk
YD = lambda z: 203.0 + z  # out of the panel -> from the rear panel toward the player
WX0, WX1 = 26.7, 455.9  # outer faces of the side walls
TW = 1.5
PANEL_H = pub(132.55, "IEC", "3U; the maker rounds it to 133", 0.4)
FR = "FLAT+SQF"
fl = lambda v, how=None, tol=0.2: photo(v, FR, how, tol)
rr_ = lambda v, how=None, tol=0.3: photo(v, "REAR", how, tol)
an = lambda v, how=None, tol=0.4: photo(v, "ANGLED+SQA", how, tol)

P.identity = dict(
    brand="Bozak",
    model="AR-6",
    maker="Analog Developments Ltd (Bozak), England",
    category="mixer",
    decks=0,
    mixer_channels=6,
    year_released=tp(2012, "SPEC", "year from the task's device list; the maker's pages give none", 2),
    status="current",
    colours=["black panel, silver-grey case"],
    naming="printed AR-6 on the panel; not the vintage CMA-10-2DL, not the AR-4, not the later AR-6 Squared (AR-6mk2)",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=est(0.4, "square panel corners, only the edge is broken", 0.3),
    published=dict(
        width_mm=pub(483, "SPEC"),
        depth_mm=pub(203, "SPEC", "without knobs in front and sockets behind"),
        height_mm=pub(133, "SPEC", "3U"),
        weight_kg=pub(6, "SPEC"),
    ),
    measured=dict(
        panel_height_mm=PANEL_H,
        overall_depth_mm=photo(242.0, "SQA+USED_BOT", "tips of the ground posts to the tops of the large knobs", 2.5),
        case_width_mm=photo(429.2, "SQR+SQA+REAR", "outer faces of the side walls behind the panel", 1.5),
        case_height_mm=photo(132.45, "SQR+SQA", "outer faces of both cover sheets", 0.6),
    ),
    feet=dict(
        count=0,
        note="a rack unit without feet: no foot on the photo from below. On a table it stands on the lower edge of its panel; FOOT 0.05 only says that both are level",
    ),
    engine=dict(
        body_color="#d9d6d2",
        face_color="#19191b",
        top_color="#dedbd7",
        legend_color="#e8e4dc",
        top_roughness=0.5,
        top_metalness=0.1,
    ),
)
P.materials = [
    dict(
        part="front panel",
        material="aluminium, about 3 mm",
        finish="black, brushed along its length, printed in warm white",
        color="#19191b",
        src="FLAT",
    ),
    dict(
        part="case, top and bottom cover",
        material="sheet steel (est), about 1.5 mm",
        finish="silver-grey powder paint, satin with a very fine grain",
        color="#d9d6d2",
        src="SQA",
    ),
    dict(part="bracket at the right end", material="zinc-plated steel", finish="bare grey metal", color="#9aa09c", src="ANGLED"),
    dict(
        part="knobs",
        material="black plastic, spun aluminium disc",
        finish="satin black knurl; bright disc with a sunburst of light",
        color="#131314",
        src="CLOSE2",
    ),
]
P.specs = dict(
    channels="6 programs, two of them with microphone inputs",
    crossover="400 Hz and 4 kHz, 6 dB per octave (UK page)",
    supply="100-125 / 200-250 V, selector at the rear",
    weight_kg=pub(6, "SPEC"),
    rack_units=3,
)
P.io = [
    dict(panel="rear", what="IEC C14 mains inlet with fuse drawer, voltage selector", count=1),
    dict(panel="rear", what="XLR male: booth L R, master L R", count=4),
    dict(panel="rear", what="XLR female: MIC 1, MIC 2", count=2),
    dict(panel="rear", what="RCA pairs: booth, master, tape, AUX A to E, inputs 1 to 6", count=14),
    dict(panel="rear", what="6.35 mm jacks: booth return and send, mono, two loops (8), program send and return (12)", count=23),
    dict(panel="rear", what="15-pin high-density D-sub MIXER", count=1),
    dict(panel="rear", what="ground posts PHONO", count=2),
    dict(panel="front", what="6.35 mm headphone socket", count=1),
]
P.check(
    "panel width between its edges on the straight picture of the AR-6 Squared (scale from the slots)", 481.2, 483, "SPEC", 0.5
)
P.check("panel height between its edges on the same picture", 132.7, 133, "SPEC", 0.5)
P.check("rack slots, distance up and down (scale from the round knob scales)", 56.95, 57.15, "IEC", 0.5)
P.check("depth of the case, mean of both three-quarter pictures (195.7 and 205.6)", 200.7, 203, "SPEC", 1.5)
P.check("distance of the two screws of an XLR socket, both ways, on the rear picture", 19.56, 19.8, "NEUTRIK", 1.5)

# ================================================================================================================ 3. SHAPE HELPERS
r3 = lambda v: round(float(v), 3)
ring = lambda r0, r1, z0, z1: [[r0, z0], [r1, z0], [r1, z1], [r0, z1], [r0, z0]]


def hexagon(af, turn=0):
    q = af / math.sqrt(3)
    return [
        [r3(q * math.sin(math.radians(60 * i + 30 + turn))), r3(-q * math.cos(math.radians(60 * i + 30 + turn)))]
        for i in range(6)
    ]


def cross(top, wide, arm, depth):
    q = [[-wide / 2, top + 0.02], [wide / 2, top + 0.02], [0.45 * wide / 2, top - depth], [-0.45 * wide / 2, top - depth]]
    return [dict(pts=[[r3(a), r3(b)] for a, b in q], d=arm, turn=turn, cut=True) for turn in (0, 90)]


def knurl(r, n, depth):
    out = []
    for i in range(n):
        for f, d in ((0.0, 0), (0.45, 0), (0.72, depth)):
            a = 2 * math.pi * (i + f) / n
            out.append([r3((r - d) * math.sin(a)), r3(-(r - d) * math.cos(a))])
    return out


def oval(w, h, n=8):
    r = h / 2
    return [
        [r3(s * (w / 2 - r) + s * r * math.sin(a)), r3(-s * r * math.cos(a))]
        for s in (1, -1)
        for a in (math.pi * i / n for i in range(n + 1))
    ]


# ============================================================================================================= 4. CASE
CD = 129.1  # chassis between the covers
CH = float(DEEP) - 3.2
WC = WX1 - WX0
edge = [[2.6, 0], [0.8, 0.8], [0, 2.6], [0, r3(CH)]]
notch = [dict(box=[5.2, 5.2, 4.4], at=[sx * WC / 2, sy * CD / 2, -0.9], turn=45, cut=True) for sx in (-1, 1) for sy in (-1, 1)]
P.part(
    "case",
    "Chassis: rear panel and both side walls, one bent sheet",
    "chassis",
    dict(
        w=photo(r3(WC), "SQR+SQA", "outer faces of the side walls", 1.5),
        d=photo(CD, "SQR+REAR", "between the two cover sheets", 0.8),
        h=photo(r3(CH), "SQA", "rear panel to the back of the front panel", 1.5),
    ),
    dims=dict(
        sheet_t=est(TW, "edge of the covers reads 1.5 with paint, the same sheet", 0.3),
        bend_r=photo(2.6, "SQA+REAR", "rounded edges of the rear panel and the side walls", 0.6),
        corner_notch=photo(3.7, "USED_L+USED_R", "open dark triangle at each of the four rear corners", 0.8),
        window_right_depth=photo(
            54.0,
            "SQA+USED_R",
            "the right wall begins this far behind the face of the panel; in front of it the bracket shows",
            1.5,
        ),
        window_right_rim=photo(5.8, "SQA", "strip of the wall that runs on to the panel along both covers", 1.0),
        flange_w=est(12, "hidden flange under the covers that takes their screws", 5),
    ),
    profile=dict(
        kind="solids",
        base="face of the rear panel",
        c="photo",
        src="SQA+SQR+USED_R",
        tol=1.0,
        solids=[
            dict(inset=edge, w=r3(WC), d=CD, r=2.6),
            dict(box=[r3(WC - 2 * TW), r3(CD - 2 * TW), r3(CH)], at=[0, 0, TW], r=1.2, cut=True),
            dict(box=[r3(WC - 24), r3(CD + 4), r3(CH - 24)], at=[0, 0, 12], cut=True),
            dict(box=[12, r3(CD - 11.6), r3(54 - 3.2 + 1)], at=[r3(WC / 2), 0, r3(CH - 54 + 3.2)], cut=True),
            *notch,
        ],
    ),
    look=dict(type="chassis"),
    material="sheet steel (est)",
    colour="#d9d6d2",
    finish="silver-grey powder paint, satin, very fine grain",
    printed="rear print: see rear_panel.prints in dossier.json",
    detail=[
        "The rear panel and the walls have rounded bends and an open dark notch at each rear corner.",
        "Left wall plain, no screw; right wall with six screws and a window at its front end.",
        "The front end of the left wall is not seen on any picture; the photo of that end shows it plain to within about 55 mm of the panel.",
    ],
    refs=[
        ("SQA", "right wall and bends, large"),
        ("ANGLED", "the same on the AR-6"),
        ("USED_L", "left end"),
        ("USED_R", "right end"),
        ("REAR", "rear panel straight"),
    ],
    build=[
        "Rounded box, hollowed out, open at the panel, flanges under both covers.",
        "Cut the four corner notches and the window of the right wall.",
        "Holes for the sockets are hidden under their flanges.",
    ],
    unknown=["sheet thickness", "front end of the left wall", "holes behind the sockets"],
)
P.part(
    "front_panel",
    "Front panel, 3U rack",
    "panel",
    dict(w=W, hgt=PANEL_H, h=photo(3.2, "USED_TOP+USED_BOT", "dark edge between the covers and the knobs", 0.8)),
    dims=dict(
        corner_r=0.4,
        slot_x=pub(8.75, "IEC", "slot centre from each end: (482.6 - 465.1) / 2", 0.4),
        slot_y=pub(37.7, "IEC", "first slot from the upper edge; second 57.15 lower", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[[-241.3, -66.275], [241.3, -66.275], [241.3, 66.275], [-241.3, 66.275]],
                holes=[
                    [[r3(a + sx * 232.55), r3(b + sy * 28.575)] for a, b in oval(10.1, 6.8)] for sx in (-1, 1) for sy in (-1, 1)
                ],
                h=3.2,
            )
        ],
        base="back of the panel",
        c="pub",
        src="IEC+FLAT",
        tol=0.4,
    ),
    look=dict(type="panel"),
    material="aluminium",
    colour="#19191b",
    finish="black, brushed along x with fine even lines, satin; warm white print",
    printed="see front_panel.prints in dossier.json",
    detail=["Four open rack slots with bare bright walls.", "Four black countersunk screws hold it to the case."],
    refs=[("FLAT", "straight"), ("SQA", "large, from an angle"), ("IEC", "size and slots"), ("USED_F", "real unit")],
    build=["Flat plate with shaft holes and four slots.", "Brushing along x as bump and anisotropy.", "Print."],
    unknown=["exact thickness"],
)
P.part(
    "rack_slot",
    "Wall of a rack slot",
    "other",
    dict(
        w=photo(10.1, "FLAT+SQF", "the standard says 10.3", 0.2),
        d=pub(6.8, "IEC", None, 0.2),
        h=est(3.2, "through the panel", 0.8),
    ),
    dims=dict(end_r=3.4),
    profile=dict(
        kind="solids",
        solids=[dict(xy=oval(10.1, 6.8), holes=[oval(9.9, 6.6)], h=3.15)],
        base="back of the panel",
        c="photo",
        src="FLAT",
        tol=0.3,
    ),
    look=dict(type="ring"),
    material="aluminium",
    colour="#2a2a2c",
    finish="edge of the plate inside the slot, black like the panel",
    refs=[("FLAT", "all four"), ("SQA", "from an angle"), ("IEC", "size")],
    build=["Slot with round ends through the panel; this ring is only the wall of that opening."],
)
CX0, CX1, CZ0, CZ1 = 28.7, 453.9, -199.5, -3.3
NOTCH = dict(
    front_notch_w=photo(
        29.0, "SQA+ANGLED", "shallow notch in the middle of the front edge, a grey tab of the case shows in it", 1.5
    ),
    front_notch_deep=photo(2.5, "SQA+ANGLED", None, 0.8),
)
CW, CL = photo(r3(CX1 - CX0), "SQA+SQR", "about 2 mm inside the side walls on both sides", 1.5), photo(
    r3(CZ1 - CZ0), "SQA+USED_TOP", "from the panel to about 3.5 mm before the rear panel", 1.5
)
P.part(
    "top_cover",
    "Top cover sheet",
    "plate",
    dict(w=CW, d=CL, h=est(TW, "edge reads 1.5 with paint", 0.3)),
    dims=dict(corner_r=0.4, **NOTCH),
    look=dict(type="plate"),
    material="sheet steel (est)",
    colour="#dedbd7",
    finish="silver-grey powder paint, satin, very fine grain",
    printed="very large black maker logo (blank zone), one line of small print in a thin box",
    detail=[
        "Flat sheet with eight countersunk screws round its edge.",
        "The notch at the front edge is given in dims; the plate of the kit cannot show it.",
    ],
    refs=[("SQA", "large"), ("ANGLED", "on the AR-6"), ("USED_TOP", "real unit, straight from above")],
    build=["Flat sheet, notch in the middle of the front edge, countersunk screw holes."],
    unknown=["sheet thickness"],
)
P.part(
    "bottom_sheet",
    "Bottom cover sheet",
    "panel",
    dict(w=CW, d=CL, h=est(TW, "edge reads 1.5 with paint", 0.3)),
    dims=NOTCH,
    profile=dict(
        kind="solids",
        base="its lower face",
        c="photo",
        src="SQA+USED_BOT",
        tol=1.0,
        solids=[
            dict(box=[r3(CX1 - CX0), r3(CZ1 - CZ0), TW]),
            dict(box=[29.0, 5.0, 4], at=[0, r3((CZ1 - CZ0) / 2), -1], cut=True),
        ],
    ),
    look=dict(type="panel"),
    material="sheet steel (est)",
    colour="#dedbd7",
    finish="silver-grey powder paint, satin, very fine grain",
    detail=[
        "Flat, no print, no feet, no vents. Screws round its edge and eleven more spread over it, which hold the circuit boards."
    ],
    refs=[("USED_BOT", "real unit, straight from below"), ("SQR", "its rear edge"), ("USED_R", "its edge from the end")],
    build=["Flat sheet, notch at the front edge, countersunk screw holes."],
    unknown=["sheet thickness"],
)
P.part(
    "bracket",
    "Zinc-plated bracket behind the panel, right end",
    "panel",
    dict(
        w=est(1.5, "edge not seen", 0.5),
        d=photo(116.6, "SQA+USED_R", "fills the window of the right wall", 1.5),
        h=photo(50.8, "SQA+USED_R", "visible part, panel to wall", 1.5),
    ),
    profile=dict(
        kind="solids", solids=[dict(box=[1.5, 116.6, 50.8])], base="its rear edge", c="photo", src="SQA+USED_R", tol=1.5
    ),
    look=dict(type="panel"),
    material="steel, zinc plated",
    colour="#9aa09c",
    finish="bare grey metal, slightly cloudy",
    detail=["Set about 1.3 mm deeper than the side wall. Two screws near its rear edge."],
    refs=[("ANGLED", "AR-6"), ("SQA", "large"), ("USED_R", "real unit, end view")],
    build=["Flat strip in the window of the right wall."],
    unknown=["part of it that lies under the wall", "whether the left end has one"],
)
CSK = lambda r, h: [[r * 0.5, 0], [r - 0.08, h - 0.25], [r, h - 0.12], [r, h], [0, h], [0, 0]]
P.part(
    "panel_screw",
    "Panel screw, countersunk, black, cross recess",
    "screw",
    dict(dia=fl(5.4, "head", 0.3), h=est(1.7, "countersunk M3 head, ISO 14581 table", 0.3)),
    dims=dict(countersink_dia=fl(6.9, "dark ring in the panel", 0.3), recess_w=photo(3.0, "SQF", None, 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CSK(2.7, 1.7))] + cross(1.7, 3.0, 0.8, 1.1),
        base="lower end of the head",
        c="photo",
        src="FLAT+SQF",
        tol=0.3,
    ),
    look=dict(type="screw"),
    material="steel, black",
    colour="#2c2a28",
    finish="black oxide, satin",
    refs=[("FLAT", "all four"), ("SQF", "larger"), ("ISO14581", "head size of the type")],
    build=["Countersunk head with a cross recess, level with the panel, in a dark ring 6.9 mm wide."],
)
P.part(
    "panel_screw_seat",
    "Countersink of the panel screws",
    "ring",
    dict(dia=fl(6.9, "dark ring", 0.3), h=est(0.1, "only its colour matters", 0.05)),
    profile=dict(kind="revolve", rz=ring(2.75, 3.45, 0, 0.1), base="face of the panel", c="photo", src="FLAT+SQF", tol=0.3),
    look=dict(type="ring"),
    material="aluminium, black",
    colour="#0b0b0b",
    finish="matt black",
    refs=[("FLAT", "all four"), ("SQF", "larger")],
    build=["Cone cut into the panel; drawn here as a dark ring."],
)
P.part(
    "cover_screw",
    "Cover screw, countersunk, cross recess, painted",
    "screw",
    dict(dia=photo(5.8, "SQA+CLOSE3", "head", 0.5), h=est(1.7, "countersunk M3 head", 0.3)),
    dims=dict(recess_w=photo(3.0, "CLOSE3", None, 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CSK(2.9, 1.7))] + cross(1.7, 3.0, 0.8, 1.1),
        base="lower end of the head",
        c="photo",
        src="SQA+CLOSE3",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel",
    colour="#cfccc8",
    finish="bright metal, sits in a dimple of the sheet",
    refs=[
        ("CLOSE3", "two of them close (EQ-6, same cover)"),
        ("SQA", "top cover"),
        ("USED_TOP", "top cover, real unit"),
        ("USED_BOT", "bottom cover, real unit"),
    ],
    build=["Countersunk head level with the sheet."],
)
P.part(
    "side_screw",
    "Screw of the right wall, countersunk, Pozidriv",
    "screw",
    dict(dia=photo(6.0, "SQA+USED_R", "head", 0.5), h=est(1.9, "countersunk M3.5 or M4 head", 0.4)),
    dims=dict(recess_w=photo(3.4, "SQA", None, 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(rz=CSK(3.0, 1.9))] + cross(1.9, 3.4, 0.9, 1.2),
        base="lower end of the head",
        c="photo",
        src="SQA",
        tol=0.4,
    ),
    look=dict(type="screw"),
    material="steel, zinc plated",
    colour="#c9cbcb",
    finish="bright zinc; the two upper ones of the pair are blackened in the recess",
    refs=[("SQA", "large"), ("ANGLED", "AR-6"), ("USED_R", "real unit")],
    build=["Countersunk head level with the wall, cross recess."],
)

# ================================================================================================================ 5. KNOBS
KN = dict(
    small=dict(
        r=8.85,
        h=17.3,
        disc=7.28,
        z0=3.5,
        tip=11.9,
        n=72,
        word="Small knob",
        use="source select, balance / trim, headphone select, mix and level, treble, middle, bass",
    ),
    large=dict(r=11.95, h=19.0, disc=10.15, z0=3.8, tip=15.0, n=96, word="Large knob", use="PGM 1 to 6, booth gain, master gain"),
)
for t, k in KN.items():
    r, h, z0, tip = k["r"], k["h"], k["z0"], k["tip"]
    hh = r3(h - z0)
    nose = [
        [-0.46 * r, -0.86 * r],
        [-1.15, -(tip - 0.35)],
        [-0.7, -tip],
        [0.7, -tip],
        [1.15, -(tip - 0.35)],
        [0.46 * r, -0.86 * r],
        [0, 0],
    ]
    nose = [[r3(a), r3(b)] for a, b in nose]
    sol = [
        dict(xy=knurl(r, k["n"], 0.22), h=r3(hh - 0.75)),
        dict(rz=[[0, 0], [r - 0.45, 0], [r - 0.45, hh - 0.3], [r - 0.7, hh], [0, hh]]),
        dict(xy=nose, h=r3(hh - 0.5)),
        dict(cyl=[r3(2 * k["disc"]), 0.6], at=[0, 0, r3(hh - 0.42)], colour="#dcdcde", metal=True),
        dict(
            cyl=[3.5, 3.0],
            at=[r3(r + 0.6), 0, r3(0.32 * hh)] if t == "small" else [0, r3(r + 0.6), r3(0.32 * hh)],
            axis=[-1, 0, 0] if t == "small" else [0, -1, 0],
            cut=True,
        ),
        dict(box=[1.5, 0.12, r3(hh - 2.0)], at=[0, r3(-tip - 0.02), 1.5], colour="#f2efe6"),
        dict(box=[1.5, 2.3, 0.12], at=[0, r3(-tip + 1.13), r3(hh - 0.52)], colour="#f2efe6"),
    ]
    P.part(
        f"knob_{t}",
        f"{k['word']}: knurled, bar pointer with a white line, spun aluminium disc",
        "knob",
        dict(dia=an(2 * r, "knurled body", 0.4), h=an(hh, f"underside to the disc; the disc lies {h} above the panel", 0.5)),
        dims=dict(
            disc_dia=photo(r3(2 * k["disc"]), "FLAT+SQF", "bright disc, corrected for its height", 0.2),
            disc_above_panel=an(h, "from two solved three-quarter pictures; spread 0.5", 0.5),
            gap_under_knob=an(z0, "lower edge of the knurl above the panel", 0.6),
            pointer_tip_r=an(tip, "tip from the shaft", 0.5),
            pointer_w_tip=photo(2.2, "FLAT+SQA", None, 0.4),
            pointer_line_w=photo(1.5, "FLAT+SQA", "white, runs along the back of the pointer and 2.3 mm over its front", 0.3),
            knurl_count=est(k["n"], "from the pitch of about 0.8 mm on the visible part", 12),
            knurl_depth=est(0.22, "from the shading", 0.1),
            set_screw_hole_dia=photo(3.5, "SQA+CLOSE2", "threaded hole in the side, a third of the way up", 0.5),
            lip_h=photo(0.75, "SQA+CLOSE2", "smooth ring above the knurl", 0.3),
            shaft_hole_dia=est(6.35, "quarter-inch bore of the PKJ type; hidden", 0.4),
        ),
        profile=dict(kind="solids", solids=sol, base="underside of the knob", c="photo", src="SQA+ANGLED+CLOSE2", tol=0.5),
        look=dict(type="knob", style="pointer", cap_color="#dcdcde", body_color="#131314", line_color="#f2efe6"),
        material="black plastic (phenolic type), aluminium disc",
        colour="#131314",
        finish="satin black, straight fine knurl; disc spun, sunburst of light",
        detail=[
            f"Used for {k['use']}.",
            "The pointer is a straight fin over the whole height; its flanks run tangentially into the round body.",
            "The set-screw hole lies 90 degrees from the pointer on the small knob, opposite the pointer on the large one.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=fl(300, "scale from 7 to 5 o'clock", 5)),
        mount="on the shaft of the potentiometer or switch, one set screw",
        refs=[
            ("SQA", "from an angle, large"),
            ("ANGLED", "on the AR-6"),
            ("CLOSE2", "small knob from close"),
            ("FLAT", "straight"),
            ("KNOBTE", "type of knob: straight knurl, bar pointer, spun inlay"),
            ("USED_F", "real unit"),
        ],
        build=[
            "Extrude the knurled outline, add the smooth lip.",
            "Add the pointer fin with its white line.",
            "Inset the spun disc, anisotropic along the circle.",
            "Cut the set-screw hole.",
        ],
        unknown=["maker's part number", "exact count of the knurl"],
    )
P.part(
    "knob_washer",
    "Bright washer and nut under a knob",
    "ring",
    dict(dia=an(17.6, "ring seen under the source and headphone selectors", 0.8), h=an(2.3, "1.2 to 3.5 above the panel", 0.7)),
    profile=dict(
        kind="revolve",
        rz=[[3.6, 0], [7.0, 0], [7.0, 1.1], [8.8, 1.2], [8.8, 1.8], [7.4, 2.3], [3.6, 2.3], [3.6, 0]],
        base="face of the panel",
        c="photo",
        src="ANGLED+CLOSE2",
        tol=0.8,
    ),
    look=dict(type="ring"),
    material="steel, nickel plated",
    colour="#c3c4c6",
    finish="bright",
    detail=["Shows as a thin bright ring in the gap between knob and panel, clearest under the seven selector knobs."],
    refs=[("ANGLED", "under the source selectors"), ("CLOSE2", "under a small knob of the EQ-6"), ("SQA", "same place")],
    build=["Flat bright ring under the knob."],
    unknown=["whether it is a washer or the skirt of the nut", "form under the other knobs"],
)
P.part(
    "power_led",
    "Green power light",
    "led",
    dict(dia=fl(3.4, "green middle", 0.4), h=est(1.2, "lens level with the bezel", 0.5)),
    profile=dict(
        kind="revolve",
        rz=[[1.7, 0], [1.7, 0.6], [1.2, 1.0], [0, 1.2], [0, 0]],
        base="seat in the bezel",
        c="photo",
        src="FLAT",
        tol=0.4,
    ),
    look=dict(type="led", color="#35c26a"),
    material="diffused plastic",
    colour="#35c26a",
    finish="translucent",
    light=dict(colour="#4be07f", where="lens", off="pale green"),
    refs=[
        ("FLAT", "straight"),
        ("SQF", "same light, larger"),
        ("BLOGF", "real unit, lit"),
        ("CLOSE2", "the same bezel on the EQ-6"),
    ],
    build=["Low dome in the bezel."],
)
P.part(
    "led_bezel",
    "Chrome bezel of the power light",
    "bezel",
    dict(dia=fl(6.9, "outer edge", 0.3), h=photo(3.0, "SQA+CLOSE2", "conical ring on a dark neck", 0.8)),
    dims=dict(opening_dia=est(6.0, "hidden", 0.6)),
    profile=dict(
        kind="solids",
        base="face of the panel",
        c="photo",
        src="FLAT+CLOSE2",
        tol=0.6,
        solids=[
            dict(rz=ring(2.2, 3.3, 0, 1.0), colour="#101010"),
            dict(rz=[[2.6, 1.0], [3.45, 1.0], [3.45, 2.7], [3.2, 3.0], [1.8, 1.9], [1.8, 1.0], [2.6, 1.0]]),
        ],
    ),
    look=dict(type="ring"),
    material="chrome-plated metal",
    colour="#d5d6d8",
    finish="polished; the inside is a cone",
    refs=[("CLOSE2", "close, on the EQ-6"), ("FLAT", "straight"), ("SQF", "larger")],
    build=["Short dark neck, bright ring with a conical inside."],
)
JK = lambda out, flats: [
    dict(cyl=[14.2, 0.6]),
    dict(xy=hexagon(flats), h=2.3, at=[0, 0, 0.6]),
    dict(rz=ring(3.3, 4.7, 0, out)),
    dict(cyl=[6.6, out + 4], at=[0, 0, 0.3], cut=True),
    dict(cyl=[6.6, 0.2], at=[0, 0, 0.1], colour="#0a0a0a"),
]
for key, name, out, refs, det in (
    (
        "phones_jack",
        "Headphone socket, 6.35 mm, backlit",
        4.7,
        [("FLAT", "straight"), ("SQA", "from an angle"), ("USED_F", "real unit")],
        ["The maker's page calls it a backlit jack; no picture shows it lit."],
    ),
    (
        "jack",
        "6.35 mm jack socket of the rear panel",
        5.5,
        [("REAR", "straight"), ("SQR", "larger"), ("CLOSE3", "from an angle"), ("USED_R1", "real unit"), ("HIDJAX", "type")],
        [
            "Hexagon nut on a thin washer; the nuts are turned as the spanner left them.",
            "Green light of a circuit board shows through some of the holes.",
        ],
    ),
):
    P.part(
        key,
        name,
        "socket",
        dict(
            dia=photo(14.3, "FLAT+SQF" if key == "phones_jack" else "REAR+SQR", "over the corners of the nut and washer", 0.4),
            protrude=photo(out, "SQA" if key == "phones_jack" else "CLOSE3", "end of the bush in front of the panel", 1.0),
        ),
        dims=dict(
            nut_across_flats=(
                photo(12.5, "SQF+SQA", "12.5 straight, 12.6 on the three-quarter picture", 0.4)
                if key == "phones_jack"
                else photo(
                    12.6,
                    "SQR+REAR",
                    "hexagon fitted to 8 nuts of the larger picture: 12.4 to 12.7; the smaller one 12.7 to 12.9",
                    0.3,
                )
            ),
            nut_h=(
                photo(2.3, "SQA", "face of the nut in front of the washer, solved camera", 0.5)
                if key == "phones_jack"
                else est(2.3, "as the headphone nut; no picture of a rear nut is sharp enough", 0.6)
            ),
            bush_dia=photo(9.4, "REAR+SQR", None, 0.4),
            bore_dia=photo(6.6, "REAR", "6.35 mm plug", 0.3),
            washer_dia=photo(14.2, "SQR", None, 0.5),
        ),
        profile=dict(
            kind="solids",
            solids=JK(out, 12.5 if key == "phones_jack" else 12.6),
            base="panel",
            c="photo",
            src="REAR+CLOSE3",
            tol=0.6,
        ),
        look=dict(type="socket", style="jack_6_35_hex"),
        material="brass, nickel plated",
        colour="#c5c1b8",
        finish="bright nickel, slightly warm",
        detail=det,
        refs=refs,
        build=["Washer, chamfered hexagon nut, threaded bush, dark bore."],
    )

# ========================================================================================================== 6. REAR PIECES
for c, word, col in (("white", "left", "#e6e3da"), ("red", "right", "#8e1f22")):
    P.part(
        f"rca_{c}",
        f"RCA socket, gold, {c} insert ({word})",
        "socket",
        dict(
            dia=rr_(11.0, "outer ring on the panel", 0.3),
            protrude=photo(
                7.5, "CLOSE3+USED_L", "gold barrel in front of the panel: 6.8 on the close-up, 8 on the end photo", 1.0
            ),
        ),
        dims=dict(
            barrel_dia=photo(8.5, "REAR+CLOSE3", None, 0.4),
            insert_dia=rr_(6.2, None, 0.4),
            bore_dia=rr_(3.2, None, 0.4),
            base_ring_h=est(0.8, "thin ring with two notches", 0.3),
        ),
        profile=dict(
            kind="solids",
            base="rear panel",
            c="photo",
            src="REAR+CLOSE3",
            tol=0.6,
            solids=[
                dict(rz=[[1.6, 0.5], [3.1, 0.5], [3.1, 6.6], [1.6, 6.6], [1.6, 0.5]], colour=col, metal=False),
                dict(cyl=[11.0, 0.8], colour="#d9cfae", metal=True),
                dict(box=[11.4, 0.6, 0.5], at=[0, 0, 0.45], turn=-45, cut=True),
                dict(rz=[[3.3, 0.5], [4.25, 0.5], [4.25, 7.0], [3.95, 7.5], [3.5, 7.5], [3.1, 6.9], [3.1, 0.5], [3.3, 0.5]]),
                dict(cyl=[3.2, 0.3], at=[0, 0, 0.8], colour="#0b0b0b", metal=False),
            ],
        ),
        look=dict(type="socket", style=f"rca_{c}"),
        material="gold-plated brass, plastic insert",
        colour="#c9a24c",
        finish=f"polished gold, {c} insert",
        detail=["The base ring is bright with two small notches, from upper right to lower left on the left sockets."],
        standard="rca_jack_pcb_single",
        refs=[("REAR", "all 28"), ("SQR", "larger"), ("CLOSE3", "from an angle"), ("USED_R1", "real unit"), ("RCAJ", "type")],
        build=["Base ring, gold barrel with a rounded end, coloured insert, dark hole."],
    )
XM = [
    dict(rz=[[8.1, 0], [11.0, 0], [11.0, 1.6], [10.4, 2.2], [8.6, 2.2], [8.1, 1.6], [8.1, 0]]),
    dict(cyl=[16.2, 0.2], colour="#141414", metal=False),
    *[dict(cyl=[2.4, 1.6], at=[x, y, 0.1], colour="#c9a24c", metal=True) for x, y in ((-3.8, 0.2), (3.8, 0.2), (0, 4.0))],
]
P.part(
    "xlr_male",
    "XLR male socket, round metal collar",
    "socket",
    dict(dia=rr_(22.0, "collar", 0.3), protrude=est(2.2, "low collar, B series; from the shading", 0.8)),
    dims=dict(
        cavity_dia=rr_(16.2, "dark cavity", 0.4),
        pin_circle_r=rr_(3.9, None, 0.3),
        screw_offset=tp(9.9, "NEUTRIK", "to both sides; 9.8 on the picture", 0.2),
        cavity_depth=est(13, "usual XLR depth", 3),
        pin_dia=photo(2.4, "SQR", None, 0.3),
    ),
    profile=dict(kind="solids", solids=XM, base="rear panel", c="photo", src="REAR+SQR", tol=0.6),
    look=dict(type="socket", style="xlr_male", shape="round"),
    material="nickel-plated metal collar, black insert, gold pins",
    colour="#cfcac0",
    finish="satin nickel; black inside",
    standard="xlr_male_b_neutrik",
    detail=[
        "Three gold pins: left, right and below; key notch at the bottom.",
        "Two black screws, upper left and lower right seen from behind.",
    ],
    refs=[("REAR", "all four"), ("SQR", "larger"), ("USED_R2", "real unit"), ("NEUTRIK", "size of the type")],
    build=["Collar ring, dark cavity 13 mm deep, three gold pins.", "Two screws beside it."],
    unknown=["depth of the cavity"],
)
XF = [
    dict(rz=[[9.6, 0], [10.9, 0], [10.9, 1.6], [10.4, 2.2], [9.9, 2.2], [9.6, 1.6], [9.6, 0]]),
    dict(cyl=[19.2, 1.0], colour="#1a1a1a", metal=False),
    dict(rz=[[0, 0], [7.4, 0], [7.4, 1.9], [0, 1.9]], colour="#232323", metal=False),
    *[dict(cyl=[2.7, 2.4], at=[x, y, -0.1], cut=True) for x, y in ((-4.0, 0.4), (4.0, 0.4), (0, 4.3))],
    dict(box=[9.6, 6.0, 1.6], at=[0, -12.6, 0], r=1.6),
]
P.part(
    "xlr_female",
    "XLR female socket with PUSH tab",
    "socket",
    dict(dia=rr_(21.8, "collar", 0.3), protrude=est(2.2, "low collar", 0.8)),
    dims=dict(
        insert_dia=rr_(19.2, None, 0.4),
        tab_w=rr_(9.6, None, 0.3),
        tab_d=rr_(6.0, None, 0.3),
        tab_centre_above=rr_(12.6, None, 0.4),
        screw_offset=tp(9.9, "NEUTRIK", "9.65 on the picture", 0.3),
    ),
    profile=dict(kind="solids", solids=XF, base="rear panel", c="photo", src="REAR+SQR", tol=0.6),
    look=dict(type="socket", style="xlr_female", shape="round"),
    material="nickel-plated metal collar and tab, black insert",
    colour="#c9c4b9",
    finish="satin nickel; black inside",
    standard="xlr_female_b_neutrik",
    detail=["Raised word PUSH on the tab.", "Three holes: left, right and below."],
    refs=[("REAR", "both"), ("SQR", "larger"), ("USED_R3", "real unit"), ("CLOSE3", "tab from an angle")],
    build=["Collar ring, black insert with three holes, tab above it."],
)
for key, name, dia, ht, refs in (
    (
        "screw_black",
        "Black pan-head screw between the RCA sockets",
        5.2,
        2.0,
        [("REAR", "all"), ("CLOSE3", "from an angle"), ("USED_R1", "real unit")],
    ),
    (
        "screw_xlr",
        "Black pan-head screw of the XLR sockets",
        4.7,
        1.8,
        [("REAR", "all twelve"), ("SQR", "larger"), ("USED_R2", "real unit")],
    ),
    (
        "screw_selector",
        "Black pan-head screw of the voltage selector",
        5.6,
        2.2,
        [("REAR", "both"), ("CLOSE3", "from an angle"), ("USED_R2", "real unit")],
    ),
):
    P.part(
        key,
        name,
        "screw",
        dict(dia=rr_(dia, "head", 0.3), h=photo(ht, "CLOSE3", "rounded head", 0.6)),
        dims=dict(recess_w=photo(round(0.55 * dia, 1), "SQR", None, 0.4)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [0, 0],
                        [dia / 2 - 0.1, 0],
                        [dia / 2, 0.2],
                        [dia / 2, 0.45 * ht],
                        [dia / 2 - 0.45, 0.85 * ht],
                        [dia / 2 - 1.2, ht],
                        [0, ht],
                    ]
                )
            ]
            + cross(ht, 0.55 * dia, 0.7, 1.1),
            base="under the head",
            c="photo",
            src="REAR+CLOSE3",
            tol=0.5,
        ),
        look=dict(type="screw"),
        material="steel, black",
        colour="#1f1f22",
        finish="black oxide, satin",
        refs=refs,
        build=["Rounded head with a cross recess."],
    )
IH = [
    [-14.0, -16.0],
    [14.0, -16.0],
    [16.6, -13.6],
    [22.1, -2.6],
    [22.1, 2.6],
    [16.6, 13.6],
    [14.0, 16.0],
    [-14.0, 16.0],
    [-16.6, 13.6],
    [-22.1, 2.6],
    [-22.1, -2.6],
    [-16.6, -13.6],
]
P.part(
    "mains_inlet",
    "IEC C14 mains inlet with fuse drawer",
    "socket",
    dict(
        w=rr_(44.3, "six-sided flange", 0.6),
        hgt=rr_(32.1, None, 0.5),
        protrude=photo(8.0, "USED_R+CLOSE3", "raised block in front of the rear panel", 1.5),
    ),
    dims=dict(
        screw_pitch=rr_(36.1, "two countersunk screws, left and right", 0.3),
        flange_h=est(3.0, "lower outer part, from the close-up", 1.0),
        block_w=rr_(28.0, "raised middle block", 0.8),
        opening_w=rr_(24.1, "socket opening", 0.4),
        opening_h=rr_(16.4, None, 0.4),
        drawer_w=rr_(24.1, None, 0.4),
        drawer_h=rr_(8.4, None, 0.4),
        pin_w=est(2.0, "C14 blade, about 2 x 4 mm; reads the same", 0.3),
        opening_depth=est(16, "C14 socket", 3),
    ),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR+CLOSE3",
        tol=1.0,
        solids=[
            dict(xy=IH, h=3.0),
            dict(box=[28.0, 31.6, 8.0], r=2.0, bevel=0.6),
            dict(
                xy=[[-12.05, 3.0], [-12.05, -8.6], [-7.2, -13.4], [7.2, -13.4], [12.05, -8.6], [12.05, 3.0]],
                h=9,
                at=[0, 0, 0.8],
                cut=True,
            ),
            *[
                dict(box=[2.0, 4.0, 5.0], at=[x, y, 0.8], colour="#d8d8d8", metal=True)
                for x, y in ((-7.0, -2.2), (0.0, -6.2), (7.0, -2.2))
            ],
            dict(box=[24.1, 8.4, 0.5], at=[0, 9.3, 7.7], cut=True),
            dict(box=[23.7, 8.0, 0.4], at=[0, 9.3, 7.6], r=0.5),
            *[
                q
                for x in (-18.05, 18.05)
                for q in (
                    dict(cyl=[6.4, 0.3], at=[x, 0, 2.9], colour="#3a3a3a", metal=True),
                    dict(box=[3.2, 0.7, 0.5], at=[x, 0, 2.95], cut=True),
                    dict(box=[0.7, 3.2, 0.5], at=[x, 0, 2.95], cut=True),
                )
            ],
        ],
    ),
    look=dict(type="socket", style="iec_c14"),
    material="black plastic, bright blades",
    colour="#17171a",
    finish="satin black, fine grain",
    standard="iec_c14_fused",
    detail=["Fuse drawer below the socket with a small finger notch and raised small letters."],
    refs=[("REAR", "straight"), ("SQR", "larger"), ("CLOSE3", "from an angle"), ("USED_IEC", "real unit")],
    build=["Six-sided flange, raised block, socket opening with three blades, fuse drawer.", "Two black countersunk screws."],
    unknown=["part number", "how far each step stands out"],
)
P.part(
    "voltage_selector",
    "Voltage selector, red slide, set to 230",
    "switch",
    dict(
        w=rr_(6.4, None, 0.3),
        hgt=rr_(12.9, None, 0.4),
        protrude=est(0.4, "about level with the panel; sunk a little on the close-up", 0.6),
    ),
    dims=dict(slide_step_from_top=rr_(5.3, "line between the plain and the numbered half", 0.4)),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR",
        tol=0.6,
        solids=[
            dict(box=[6.4, 12.9, 0.2], colour="#3d0a0c"),
            dict(box=[6.0, 7.3, 0.2], at=[0, 2.6, 0.2]),
            dict(box=[6.0, 5.0, 0.12], at=[0, -3.8, 0.2], colour="#a81a20"),
        ],
    ),
    look=dict(type="switch", style="slide", position="230"),
    material="red plastic",
    colour="#c4222a",
    finish="satin, 230 in white",
    printed="230",
    motion=dict(kind="slide", travel_mm=est(6, "two places, 115 and 230", 2)),
    refs=[("REAR", "straight"), ("SQR", "larger"), ("USED_R2", "real unit"), ("CLOSE3", "from an angle")],
    build=["Red slide in a slot, number 230 in white on its lower half."],
    unknown=["depth of the slot"],
)
P.part(
    "dome_screw",
    "Large domed bolt head (holds the transformer)",
    "screw",
    dict(dia=rr_(12.4, None, 0.3), h=est(4.0, "from the shading and the close-up", 1.0)),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [6.0, 0], [6.2, 0.4], [6.0, 1.3], [5.0, 2.5], [3.3, 3.5], [1.6, 3.9], [0, 4.0]],
        base="rear panel",
        c="photo",
        src="REAR+CLOSE3",
        tol=0.8,
    ),
    look=dict(type="screw"),
    material="steel, chrome or zinc plated",
    colour="#c6c8c6",
    finish="mirror bright",
    detail=["Smooth dome, no recess."],
    refs=[
        ("REAR", "straight"),
        ("SQR", "larger"),
        ("CLOSE3", "from an angle, on the EQ-6"),
        ("INSIDE", "the ring transformer inside, with its bolt"),
    ],
    build=["Revolve the dome."],
)
P.part(
    "pale_plug",
    "Small pale round plug below the selector",
    "other",
    dict(dia=rr_(4.7, None, 0.3), h=est(0.4, "flat; it hardly throws a shadow", 0.4)),
    look=dict(type="disc"),
    profile=dict(
        kind="revolve",
        rz=[[0, 0], [2.35, 0], [2.35, 0.25], [2.1, 0.4], [0, 0.4]],
        base="rear panel",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="plastic (est)",
    colour="#dfe6e0",
    finish="pale, slightly translucent",
    refs=[("REAR", "straight"), ("SQR", "larger"), ("CLOSE3", "same place on the EQ-6")],
    build=["Flat disc."],
    unknown=["what it is: a plug, a rivet or a light"],
)
P.part(
    "dsub_15",
    "15-pin high-density D-sub socket (MIXER)",
    "socket",
    dict(
        w=rr_(31.0, "with both screw posts", 0.8),
        hgt=rr_(11.6, "metal flange", 0.4),
        protrude=est(5.8, "usual D-sub shell with its posts", 1.0),
    ),
    dims=dict(
        flange_w=rr_(20.2, "part between the posts", 0.5),
        shell_w=rr_(16.5, None, 0.4),
        shell_h=rr_(8.3, None, 0.4),
        post_pitch=rr_(24.6, "25.0 is usual", 0.5),
        post_dia=rr_(6.0, None, 0.5),
        holes=15,
    ),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR+SQR",
        tol=0.8,
        solids=[
            dict(box=[20.2, 11.6, 0.8], r=2.5),
            dict(xy=[[-8.25, -4.15], [8.25, -4.15], [6.9, 4.15], [-6.9, 4.15]], h=5.8),
            dict(xy=[[-7.6, -3.5], [7.6, -3.5], [6.3, 3.5], [-6.3, 3.5]], h=0.5, at=[0, 0, 5.35], colour="#2a2a2c", metal=False),
            *[
                dict(cyl=[1.0, 0.6], at=[r3(x + dx), y, 5.5], cut=True)
                for y, dx in ((-2.3, -0.4), (0, 0.4), (2.3, -0.4))
                for x in (-4.6, -2.3, 0, 2.3, 4.6)
            ],
            *[dict(xy=[[a + x, b] for a, b in hexagon(5.0)], h=5.0) for x in (-12.3, 12.3)],
            *[dict(cyl=[2.6, 3], at=[x, 0, 3.5], cut=True) for x in (-12.3, 12.3)],
        ],
    ),
    look=dict(type="socket", style="dsub", contacts=15),
    material="tin-plated steel shell, black insert",
    colour="#c9c6bf",
    finish="satin tin",
    standard="dsub_hd15_female",
    refs=[("REAR", "straight"), ("SQR", "larger, same socket"), ("USED_R3", "real unit"), ("BLOGR", "real unit")],
    build=["Flange, D-shaped shell, black insert with three rows of five holes, two hexagon posts."],
)
P.part(
    "ground_post",
    "Ground post with knurled nut",
    "terminal",
    dict(dia=rr_(11.9, "knurled nut", 0.3), protrude=photo(20.0, "USED_BOT+USED_L", "tip of the stud", 2.0)),
    dims=dict(
        stud_dia=rr_(3.8, "M4", 0.3),
        nut_h=photo(9.0, "USED_BOT+USED_L", "knurled part", 3.0),
        nut_top=photo(13.0, "USED_BOT", "the nut can be turned along the stud; it stands at another height on each post", 4.0),
        neck_dia=photo(7.5, "SQR", "lighter raised ring in the face of the nut", 0.6),
    ),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR+USED_BOT",
        tol=2.0,
        solids=[
            dict(cyl=[8.5, 4.0]),
            dict(xy=knurl(5.95, 60, 0.25), h=8.0, at=[0, 0, 4.0]),
            dict(cyl=[7.5, 1.0], at=[0, 0, 12.0]),
            dict(cyl=[3.8, 20.0]),
        ],
    ),
    look=dict(type="terminal", style="ground"),
    material="brass, nickel plated",
    colour="#cbc7bd",
    finish="bright nickel, straight knurl, turned face",
    motion=dict(kind="unscrew", axis="z"),
    standard="ground_terminal_knurled",
    refs=[
        ("REAR", "both, straight"),
        ("USED_BOT", "their length, from below"),
        ("USED_L", "from the end"),
        ("GNDSCREW", "type"),
        ("USED_R3", "real unit"),
    ],
    build=["Stud M4, knurled nut with a turned face."],
    unknown=["exact length and form behind the nut"],
)
P.part(
    "serial_plate",
    "Serial number field",
    "label",
    dict(w=rr_(45.4, None, 0.4), hgt=rr_(8.2, None, 0.3), h=est(0.1, "print and a stuck-on label", 0.1)),
    dims=dict(
        black_w=rr_(17.6, "black part with SERIAL", 0.3), sticker_w=rr_(25.1, "grey sticker", 0.4), sticker_h=rr_(6.5, None, 0.3)
    ),
    profile=dict(
        kind="solids",
        base="rear panel",
        c="photo",
        src="REAR",
        tol=0.4,
        solids=[
            dict(box=[45.4, 8.2, 0.05], colour="#2b2a38"),
            dict(box=[27.0, 7.4, 0.03], at=[8.7, 0, 0.05], colour="#f4f2ee"),
            dict(box=[25.1, 6.5, 0.05], at=[8.9, -0.3, 0.05], colour="#bdb6b4"),
        ],
    ),
    look=dict(type="label"),
    material="ink; sticker of silvered film",
    colour="#2b2a38",
    finish="matt",
    printed="SERIAL, white on black; number on the sticker (left blank)",
    refs=[("REAR", "straight"), ("SQR", "larger, empty field"), ("USED_IEC", "real unit")],
    build=["Printed frame with a black field and a grey sticker."],
)

# =================================================================================================================== 7. PLACES
cx = float(W) / 2


def at(part, id, x, y, z, parent=None):
    """a piece that points out of the panel: x, y on the panel, z = its base, counted from the face of the panel"""
    P.place(part, id, x, YD(z), V(y), parent=parent, face="front")


at("case", "case", (WX0 + WX1) / 2, photo(66.27, "SQR", None, 0.5), -203.0)
at("front_panel", "front_panel", cx, HP / 2, -3.2, "case")
P.place("top_cover", "top_cover", (CX0 + CX1) / 2, YD((CZ0 + CZ1) / 2), float(H) - TW, parent="case")
P.place("bottom_sheet", "bottom_sheet", (CX0 + CX1) / 2, YD((CZ0 + CZ1) / 2), float(FOOT), parent="case")
at("bracket", "bracket_right", photo(453.8, "SQA+ANGLED", None, 1.0), 66.27, -54, "case")
SLOTS = [(8.75, 37.7), (8.75, 94.85), (473.85, 37.7), (473.85, 94.85)]
for i, (x, y) in enumerate(SLOTS):
    at("rack_slot", f"slot_{i + 1}", pub(x, "IEC", None, 0.4), pub(y, "IEC", None, 0.4), -3.17, "front_panel")
for i, (x, y) in enumerate(((32.3, 31.2), (32.3, 101.1), (449.8, 31.2), (449.8, 101.0))):
    at("panel_screw", f"panel_screw_{i + 1}", fl(x), fl(y), -1.55, "front_panel")
    at("panel_screw_seat", f"panel_screw_seat_{i + 1}", fl(x), fl(y), 0.02, "front_panel")
SB = lambda v, tol: photo(v, "SQA+USED_TOP", None, tol)
TOPS = [
    (33.2, -40.5, 1.0),
    (449.6, -40.0, 1.0),
    (33.3, -160, 1.0),
    (449.4, -158.5, 1.0),
    (241.8, -11.2, 0.8),
    (107.0, -194.0, 1.0),
    (241.8, -194.2, 0.8),
    (376.0, -193.9, 0.8),
]
for i, (x, z, t) in enumerate(TOPS):
    P.place(
        "cover_screw",
        f"top_cover_screw_{i + 1}",
        SB(x, t),
        photo(YD(z), "SQA+USED_TOP", None, 1.5),
        float(H) - 1.65,
        parent="top_cover",
        axis=(0, 0, 1),
    )
BOTS = TOPS + [
    (round(240.5 + (u - 204.7) / 1.04, 1), round(-12.6 - (v - 113) / 1.0, 1), 2.0)
    for u, v in (
        (26.5, 145),
        (126, 155),
        (279.5, 145.5),
        (330, 159.5),
        (90, 201.5),
        (211, 201.5),
        (293, 201.5),
        (20, 254),
        (151.5, 253.5),
        (283, 253.5),
        (334.5, 254),
    )
]
for i, (x, z, t) in enumerate(BOTS):
    a = (
        photo(x, "USED_BOT", "edge screws: as on the top cover" if i < 8 else None, max(t, 2.0))
        if i >= 4
        else est(x, "side screws as on the top cover; only one is seen at the edge of the photo from below", 4)
    )
    P.place(
        "cover_screw",
        f"bottom_cover_screw_{i + 1}",
        a,
        photo(YD(z), "USED_BOT", None, 2.0),
        float(FOOT) + 1.65,
        parent="bottom_sheet",
        axis=(0, 0, -1),
    )
for i, (y, z) in enumerate(((16.4, -86.0), (116.6, -86.0), (28.3, -68.0), (52.4, -68.0), (16.5, -151.0), (117.0, -150.5))):
    P.place(
        "side_screw",
        f"side_screw_{i + 1}",
        WX1 - 1.85,
        photo(YD(z), "SQA+ANGLED+USED_R", None, 1.5),
        photo(V(y), "SQA+USED_R", None, 0.8),
        parent="case",
        axis=(1, 0, 0),
    )
for i, (y, z) in enumerate(((23.6, -48.0), (114.0, -48.0))):
    P.place(
        "side_screw",
        f"bracket_screw_{i + 1}",
        454.6 - 1.85,
        photo(YD(z), "SQA+ANGLED+USED_R", None, 1.5),
        photo(V(y), "SQA+USED_R", None, 1.0),
        parent="bracket_right",
        axis=(1, 0, 0),
    )

PX = [round(59.23 + 45.442 * i, 2) for i in range(6)]
ZK = {"small": YD(3.5), "large": YD(3.8)}  # underside of the knob


def knob(kind, id, x, y, sec, name, rot=0, washer=False, **kw):
    if washer:
        at("knob_washer", id.replace(".", "_") + "_washer", x, y, 1.0, "front_panel")
    P.put(
        f"knob_{kind}",
        id,
        (fl(x, "centre of its printed scale", 0.3), V(fl(y, "centre of its printed scale", 0.4))),
        sec,
        name,
        face="front",
        face_y=ZK[kind],
        rot_deg=rot,
        **kw,
    )


for i, x in enumerate(PX):
    n, w = i + 1, "PREAMP" if i < 4 else "MIC/LINE"
    s = f"program_{n}"
    knob(
        "small",
        f"{s}.source",
        x,
        26.4,
        s,
        f"Source select, program {n}: {w}, AUX A, B, C, D, E",
        washer=True,
        positions=[w, "A", "B", "C", "D", "E"],
        steps_deg=[0, -30, -60, -90, -120, -150],
        label=w,
    )
    knob("small", f"{s}.balance", x, 60.4, s, f"Balance / trim, program {n}")
    knob(
        "large",
        f"{s}.level",
        x,
        105.6,
        s,
        f"Level, program {n}",
        rot=(-142, -145, -138, -143, -147, -148)[i],
        label=f"PGM {n}" if i < 4 else f"PGM {n} / MIC {n - 4}",
    )
knob(
    "small",
    "headphone.select",
    337.8,
    28.9,
    "headphone",
    "Headphone select, PGM 1 to 6",
    washer=True,
    positions=[f"PGM {i}" for i in range(1, 7)],
    steps_deg=[0, -30, -60, -90, -120, -150],
)
knob("small", "headphone.mix", 337.9, 65.8, "headphone", "Headphone mix, CUE to PGM", side_labels=["CUE", "PGM"])
knob("small", "headphone.level", 337.88, 102.5, "headphone", "Headphone level", rot=-150, label="LEVEL")
knob("large", "output.booth", 386.83, 28.8, "output", "Booth gain", rot=-118, label="BOOTH GAIN")
knob("large", "output.master", 386.83, 102.5, "output", "Master gain", rot=-150, label="MASTER GAIN")
for y, n, rot in ((22.8, "TREBLE", -38), (56.6, "MIDDLE", 0), (90.3, "BASS", 0)):
    knob("small", f"eq.{n.lower()}", 430.9, y, "eq", f"Master EQ, {n.lower()}", rot=rot, label=n)
at("led_bezel", "power_bezel", fl(387.2), fl(66.0), 0.0, "front_panel")
P.put("power_led", "output.power", (fl(387.2), V(fl(66.0))), "output", "Power light, green", face="front", face_y=YD(1.2))
P.put(
    "phones_jack",
    "headphone.socket",
    (fl(431.0, None, 0.3), V(fl(117.3, None, 0.3))),
    "headphone",
    "Headphone socket, 6.35 mm",
    face="front",
    label="HEADPHONE",
)

# ---- rear panel: read on the straight rear picture, 2.67 px per mm: 2.67 from the height and the width of the case, 2.64 to 2.65 from the pitch of the XLR screws, the RCA pairs and the D-sub posts
SR = 2.67
RX = lambda u: round(241.3 - (u - 600) / SR, 2)
RY = lambda v: round(66.275 + (v - 328.5) / SR, 2)


def back(part, id, u, v, name, label=None, tol=0.3):
    x, z = rr_(RX(u), None, tol), V(rr_(RY(v), None, tol))
    if P.parts[part]["kind"] in ("socket", "terminal", "switch"):
        P.put(part, id, (x, z), "rear", name, face="rear", **(dict(label=label) if label else {}))
    else:
        P.place(part, id, x, 0.0, z, parent="case", face="rear", note=name)


A5 = (872.2, 931.3, 990.2, 1049.4, 1109.5)
C6 = (813.6, 871.9, 930.7, 989.4, 1048.7, 1108.3)
back("mains_inlet", "rear.mains", 112.9, 434.8, "Mains inlet with fuse")
back("voltage_selector", "rear.voltage", 219.4, 434.4, "Voltage selector")
back("dome_screw", "rear.dome", 148.8, 279.8, "Domed bolt")
back("pale_plug", "rear.plug", 187.5, 478.0, "Pale plug")
back("serial_plate", "rear.serial", 109.7, 187.3, "Serial field", "SERIAL")
for u, v, i in ((218.2, 388.8, 1), (218.0, 478.8, 2)):
    back("screw_selector", f"rear.selector_screw_{i}", u, v, "Screw of the voltage selector")
for sec, v, rv in (("booth", 216.6, ((366.5, 197.3), (366.0, 234.5))), ("master", 363.4, ((366.2, 344.8), (366.2, 381.8)))):
    for u, c in ((300.5, "l"), (431.9, "r")):
        back("xlr_male", f"rear.{sec}_xlr_{c}", u, v, f"{sec.capitalize()} output, XLR {c.upper()}", c.upper())
        for k, (a, b) in enumerate(((-26.3, -26), (26.3, 26))):
            back("screw_xlr", f"rear.{sec}_xlr_{c}_screw_{k + 1}", u + a, v + b, "XLR screw")
    for (u, vv), c in zip(rv, ("l", "r")):
        back(
            "rca_white" if c == "l" else "rca_red",
            f"rear.{sec}_rca_{c}",
            u,
            vv,
            f"{sec.capitalize()} output, RCA {c.upper()}",
            c.upper(),
        )
    back("screw_black", f"rear.{sec}_screw", 389.7, v - 0.1, "Screw of the RCA pair")
back("jack", "rear.booth_return", 300.5, 287.6, "Booth EQ return", "RETURN")
back("jack", "rear.booth_send", 431.0, 287.5, "Booth EQ send", "SEND")
back("rca_white", "rear.tape_l", 311.0, 433.8, "Tape output L", "L")
back("rca_red", "rear.tape_r", 348.0, 434.0, "Tape output R", "R")
back("screw_black", "rear.tape_screw", 329.8, 410.8, "Screw of the RCA pair")
back("jack", "rear.mono", 415.0, 434.0, "Mono output", "MONO")
for i, (a, b) in enumerate(((528.6, 597.2), (671.0, 740.5))):
    for u, c in ((a, "l"), (b, "r")):
        back("jack", f"rear.loop{i + 1}_out_{c}", u, 199.5, f"Loop {i + 1} out {c.upper()}", "OUT")
        back("jack", f"rear.loop{i + 1}_in_{c}", u, 247.3, f"Loop {i + 1} in {c.upper()}", "IN")
back("dsub_15", "rear.mixer_link", 563.1, 337.8, "Link to a second mixer, 15 pins", "MIXER")
for u, n in ((671.5, 2), (739.8, 1)):
    back("xlr_female", f"rear.mic_{n}", u, 363.6, f"Microphone {n}", f"MIC {n}")
    for k, (a, b) in enumerate(((-26, -25.7), (26, 26.5))):
        back("screw_xlr", f"rear.mic_{n}_screw_{k + 1}", u + a, 363.6 + b, "XLR screw")
    back(
        "ground_post",
        f"rear.ground_{'left' if n == 2 else 'right'}",
        672.0 if n == 2 else 741.0,
        436.5,
        "Phono ground post",
        "PHONO",
        tol=0.5,
    )
for u, n in zip(A5, "EDCBA"):
    back("rca_white", f"rear.aux_{n.lower()}_l", u, 197.2, f"AUX {n} L", n)
    back("rca_red", f"rear.aux_{n.lower()}_r", u - 0.2, 234.3, f"AUX {n} R", n)
    back("screw_black", f"rear.aux_{n.lower()}_screw", u + 24.4, 216.3, "Screw of the RCA pair")
for u, n in zip(C6, (6, 5, 4, 3, 2, 1)):
    kind = "Line" if n > 4 else "Phono / line"
    back("rca_white", f"rear.in_{n}_l", u + 0.2, 297.7, f"{kind} input {n} L", str(n))
    back("rca_red", f"rear.in_{n}_r", u - 0.2, 334.7, f"{kind} input {n} R", str(n))
    back("screw_black", f"rear.in_{n}_screw", u + 24.4, 317.0, "Screw of the RCA pair")
    back("jack", f"rear.send_{n}", u + 0.5, 388.2, f"Program {n} send", str(n))
    back("jack", f"rear.return_{n}", u + 0.4, 435.9, f"Program {n} return", str(n))

# ================================================================================================================ 8. PRINT, PANEL
WHITE = "#e8e4dc"
v2 = lambda y: round(HP - y, 2)
up = lambda pts: [[p[0], v2(p[1])] for p in pts]
box4 = lambda x0, y0, x1, y1: [
    round(x0, 2),
    v2(y1),
    round(x1, 2),
    v2(y0),
]  # on a wall: x, z of the lower left and the upper right corner
T = lambda s, x0, y0, x1, y1, **kw: P.text(s, box4(x0, y0, x1, y1), "FLAT", face="front", color=WHITE, **kw)
bb = lambda pts: [
    round(min(p[0] for p in pts), 2),
    round(min(p[1] for p in pts), 2),
    round(max(p[0] for p in pts), 2),
    round(max(p[1] for p in pts), 2),
]


def line(pts, w=0.5):
    b = bb(pts)
    P.print(
        "printed_line" if len(pts) == 2 else "printed_path",
        box4(b[0] - w / 2, b[1] - w / 2, b[2] + w / 2, b[3] + w / 2),
        "FLAT",
        face="front",
        points=up(pts),
        line_mm=w,
        color=WHITE,
    )


def bend(p, q, s, r=1.5, n=5):
    """corner q between p and s, rounded"""
    u = [(p[k] - q[k]) / math.dist(p, q) for k in (0, 1)]
    v = [(s[k] - q[k]) / math.dist(s, q) for k in (0, 1)]
    c = [q[k] + r * (u[k] + v[k]) for k in (0, 1)]
    return [
        [round(c[k] - r * (v[k] * math.cos(t) + u[k] * math.sin(t)), 2) for k in (0, 1)]
        for t in (math.pi / 2 * i / n for i in range(n + 1))
    ]


def poly(pts, w=0.5, r=1.5):
    out = [list(pts[0])]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        out += bend(a, b, c, r)
    line(out + [list(pts[-1])], w)


def rings(x, y, R, only=None):
    for i in range(11):
        a = math.radians(-150 + 30 * i)
        u, v = x + R * math.sin(a), y - R * math.cos(a)
        P.print(
            "printed_icon",
            box4(u - 2.3, v - 2.3, u + 2.3, v + 2.3),
            "FLAT",
            face="front",
            icon="circle",
            outline=up(
                [[round(u + 2.05 * math.sin(t), 2), v - 2.05 * math.cos(t)] for t in (math.pi * j / 12 for j in range(25))]
            ),
            line_mm=0.5,
            color=WHITE,
        )
        if 0 < i < 10:
            T(
                str(i),
                round(u - (0.45 if i == 1 else 0.8), 2),
                round(v - 1.15, 2),
                round(u + (0.45 if i == 1 else 0.8), 2),
                round(v + 1.15, 2),
            )


def arc(x, y, r, gap=0.0):
    sp = (
        [dict(a0=-83, a1=-gap, w0=0.5, w1=0.5), dict(a0=gap, a1=83, w0=0.5, w1=0.5)]
        if gap
        else [dict(a0=-83, a1=83, w0=0.5, w1=0.5)]
    )
    P.print(
        "printed_arc",
        box4(x - r - 0.25, y - r - 0.25, x + r + 0.25, y - 1.0),
        "FLAT",
        face="front",
        centre=[x, v2(y)],
        r_outer=r + 0.25,
        arcs=sp,
        color=WHITE,
    )
    for s in (-1, 1):
        u = x + s * r
        o = [
            [[round(u + a, 2), v2(y + b)] for a, b in q]
            for q in (
                ((-1.5, -0.3), (1.5, -0.3), (0, 1.7)),
                ((-1.6, 1.75), (1.6, 1.75), (1.6, 2.25), (-1.6, 2.25)),
                ((-0.25, -1.5), (0.25, -1.5), (0.25, 0), (-0.25, 0)),
            )
        ]
        P.print(
            "printed_icon",
            box4(u - 1.6, y - 1.5, u + 1.6, y + 2.25),
            "FLAT",
            face="front",
            icon="arrow down on a bar",
            outlines=o,
            color=WHITE,
        )


P.brand(box4(2.5, 56.0, 45.8, 76.5), "FLAT", "maker logo, handwritten word with a line, white", face="front")
poly([[30.3, 13.8], [30.3, 5.4], [156.0, 5.4]], 1.0)
poly([[189.5, 5.4], [296.7, 5.4], [296.7, 13.8]], 1.0)
T("SOURCE SELECT", 157.8, 4.0, 187.8, 6.8)
poly([[48.2, 51.2], [48.2, 45.6], [157.0, 45.6]], 1.0)
poly([[187.5, 45.6], [296.7, 45.6], [296.7, 51.2]], 1.0)
T("BALANCE/TRIM", 158.8, 44.2, 185.6, 47.0)
for i, x in enumerate(PX):
    d = x - PX[0]
    X = lambda v: round(v + d, 2)
    if i < 4:
        T("PREAMP", X(33.5), 10.2, X(45.5), 12.5)
    else:
        T("MIC/LINE", X(33.0), 10.2, X(45.6), 12.5)
    line([[X(46.2), 11.2], [X(59.5), 11.2], [X(59.5), 15.5]])
    for s, y, pts in (
        ("A", 15.6, [[46, 15.6], [53.2, 15.6], [55, 18.8]]),
        ("B", 20.2, [[46, 20.2], [48.5, 20.2], [51.2, 21.8]]),
        ("C", 26.4, [[46, 26.4], [49.2, 26.4]]),
        ("D", 32.6, [[46, 32.6], [48.5, 32.6], [50.0, 31.7]]),
        ("E", 37.2, [[46, 37.2], [53, 37.2], [53.8, 35.8]]),
    ):
        T(s, X(43.1), y - 1.15, X(45.0), y + 1.15)
        line([[X(a), b] for a, b in pts])
    T("AUX", X(35.4), 25.3, X(40.4), 27.5)
    poly([[X(37.8), 24.2], [X(37.8), 15.7], [X(41.8), 15.7]], 0.6, 1.0)
    poly([[X(37.8), 28.9], [X(37.8), 37.3], [X(41.8), 37.3]], 0.6, 1.0)
    arc(x, 60.5, 11.6)
    if i < 4:
        T(f"PGM {i + 1}", X(53.3), 83.5, X(65.3), 86.4)
    else:
        T(f"PGM {i + 1} / MIC {i - 3}", round(x - 13.1, 2), 83.5, round(x + 13.1, 2), 86.4)
    rings(x, 105.5, 15.26)
# headphone, booth and master, EQ frames share their upright lines
poly([[323.0, 5.4], [309.7, 5.4], [309.7, 127.2], [362.1, 127.2], [372.7, 127.2]], 0.8)
poly([[349.5, 5.4], [362.1, 5.4], [372.7, 5.4]], 0.8, 0.1)
line([[362.1, 5.4], [362.1, 127.2]], 0.8)
line([[401.3, 5.4], [425.5, 5.4]], 0.8)
line([[415.8, 5.4], [415.8, 107.0]], 0.8)
poly([[401.5, 127.2], [415.8, 127.2], [415.8, 107.0]], 0.8)
poly([[435.8, 5.4], [445.5, 5.4], [445.5, 107.0], [415.8, 107.0]], 0.8)
T("HEADPHONE", 325.5, 4.0, 348.0, 6.8)
T("BOOTH GAIN", 376.0, 4.0, 398.7, 6.8)
T("MASTER GAIN", 375.0, 125.7, 399.5, 128.5)
T("EQ", 428.7, 4.0, 433.7, 6.8)
for n, (y, pts) in enumerate(
    (
        (13.8, [[324.7, 13.6], [338, 13.6], [338, 18]]),
        (18.3, [[324.7, 18], [331.8, 18], [333.8, 21.3]]),
        (22.8, [[324.7, 22.6], [327.3, 22.6], [330.8, 24.8]]),
        (29.0, [[324.7, 28.9], [329.5, 28.9]]),
        (35.2, [[324.7, 35.1], [327.3, 35.1], [330.5, 33.3]]),
        (39.7, [[324.7, 39.7], [331.8, 39.7], [333.5, 37]]),
    )
):
    T(f"PGM {n + 1}", 313.3, y - 1.15, 322.3, y + 1.15)
    line(pts)
arc(337.9, 66.0, 11.4, 12)
T("0", 337.0, 52.6, 338.6, 55.0)
T("CUE", 323.3, 73.5, 330.2, 75.8)
T("PGM", 345.2, 73.5, 352.5, 75.8)
rings(337.88, 102.45, 12.11)
T("LEVEL", 332.7, 118.1, 344.0, 120.7)
rings(386.83, 28.74, 15.26)
rings(386.83, 102.42, 15.26)
for y0, n, x0, x1, yl in (
    (22.8, "TREBLE", 424.0, 438.0, 35.6),
    (56.6, "MIDDLE", 424.2, 438.0, 69.4),
    (90.3, "BASS", 426.3, 436.0, 102.9),
):
    arc(430.9, y0, 11.5, 12)
    T("0", 430.1, round(y0 - 12.9, 2), 431.7, round(y0 - 10.5, 2))
    line([[423.3, yl - 2.6], [425.3, yl - 2.6]])
    P.print(
        "printed_icon",
        box4(436.5, yl - 3.7, 438.7, yl - 1.5),
        "FLAT",
        face="front",
        icon="plus",
        outlines=[
            up(q)
            for q in [
                [[436.5, yl - 2.85], [438.7, yl - 2.85], [438.7, yl - 2.35], [436.5, yl - 2.35]],
                [[437.35, yl - 3.7], [437.85, yl - 3.7], [437.85, yl - 1.5], [437.35, yl - 1.5]],
            ]
        ],
        color=WHITE,
    )
    T(n, x0, yl, x1, yl + 2.6)
T("HEADPHONE", 420.0, 125.7, 442.3, 128.4)
T("AR-6", 451.8, 63.2, 468.3, 69.2, font="square, narrow strokes")
# top cover
P.brand(
    [73.8, YD(-174.5), 404.6, YD(-21.4)],
    "USED_TOP",
    "very large maker logo in black on the top cover, reads from behind the unit",
)
P.print(
    "printed_frame",
    [42.6, YD(-185.8), 132.5, YD(-179.4)],
    "USED_TOP",
    line_mm=0.4,
    corner_r=0,
    color="#3a3836",
    note="holds one line of small print that no picture resolves: left empty",
)

# ============================================================================================================ 9. PRINT, REAR PANEL
INK = "#2b2a30"


def B(text, u0, v0, u1, v1, col=INK):
    P.text(text, box4(RX(u1), RY(v0), RX(u0), RY(v1)), "REAR", face="rear", color=col)


def L(pts, w=0.5):
    q = [[RX(u), RY(v)] for u, v in pts]
    P.print(
        "printed_line" if len(q) == 2 else "printed_path", box4(*bb(q)), "REAR", face="rear", points=up(q), line_mm=w, color=INK
    )


def FRM(u0, v0, u1, v1, gap=None, w=0.6):
    """frame; gap = (side, from, to): the opening round its title"""
    if not gap:
        return P.print(
            "printed_frame", box4(RX(u1), RY(v0), RX(u0), RY(v1)), "REAR", face="rear", corner_r=1.5, line_mm=w, color=INK
        )
    top_, low = (v0, v1) if gap[0] == "upper" else (v1, v0)
    q = [[gap[1], top_], [u0, top_], [u0, low], [u1, low], [u1, top_], [gap[2], top_]]
    pts = [q[0]]
    for m, n, o in zip(q, q[1:], q[2:]):
        pts += bend(m, n, o, 1.5 * SR)
    L(pts + [q[-1]], w)


B("SERIAL", 53.8, 183.3, 91.8, 191.8, "#f4f2ee")
for s, *q in (
    ("CAUTION TO REDUCE RISK OF FIRE ONLY", 45.8, 203.3, 174.3, 208),
    ("REPLACE  WITH SAME TYPE & RATING OF FUSE", 36.5, 210.5, 183.3, 216),
    ("120 - 240 V", 73.3, 220, 105.8, 224.8),
    ("50 - 60 Hz", 118.3, 220, 147.8, 224.8),
    ("THIS EQUIPMENT MUST BE EARTHED", 52.8, 230, 168, 234.8),
    ("BOOTH", 347.3, 171, 380.3, 177.5),
    ("L", 340.8, 196.5, 345, 202.8),
    ("R", 340.8, 233, 345.8, 239),
    ("L", 296.8, 254, 302, 262),
    ("R", 428, 253.5, 434, 261.5),
    ("RETURN", 283.8, 312.3, 317, 318.3),
    ("SEND", 421, 311.8, 443, 317.8),
    ("MASTER", 347.8, 469.5, 385.8, 475.8),
    ("L", 342.3, 343.5, 346.5, 350),
    ("R", 342, 380.5, 347.3, 386.8),
    ("L", 298.8, 401.5, 303.5, 409),
    ("R", 429.3, 401, 435.5, 408.5),
    ("L", 287.8, 434, 292.3, 440),
    ("R", 368, 433.5, 373, 439.8),
    ("TAPE", 318.8, 456, 339.5, 462),
    ("MONO", 441, 432.8, 466.8, 438.8),
    ("PN 1 - GND", 278.8, 484, 323.3, 490.8),
    ("PN 2 - HOT", 345.3, 484, 388.5, 490.8),
    ("PN 3 - COLD", 407.8, 483.8, 457.3, 490.5),
    ("L", 525, 169.8, 530, 176.5),
    ("R", 593, 169.3, 598.5, 176),
    ("L", 668, 169, 672.5, 175.8),
    ("R", 736, 168.8, 741.8, 175.5),
    ("OUT", 552.8, 194.8, 571.5, 201.3),
    ("OUT", 695.8, 194.3, 714.5, 200.8),
    ("IN", 558.3, 242.3, 567, 249),
    ("IN", 700.8, 242, 709.5, 248.3),
    ("LOOP 1", 548, 273.8, 577, 280),
    ("LOOP 2", 690.8, 273, 720.3, 279.8),
    ("MIXER", 550.8, 360.5, 573.5, 365.8),
    ("CAUTION", 529.8, 393, 593, 400.3),
    ("DO NOT EXPOSE TO RAIN OR MOISTURE", 511.8, 459.8, 611.3, 464.3),
    ("MIC 2", 659.8, 403.8, 684.5, 410.5),
    ("MIC 1", 728, 403.8, 752.8, 410.5),
    ("PHONO", 694.8, 433.5, 717.5, 438.3),
    ("analog developments - Bozak AR-6 -www.bozak.com", 494.8, 479, 787.5, 489),
    ("E", 869.5, 171, 875, 178.8),
    ("D", 928, 171, 934.3, 178.5),
    ("C", 986.5, 170.5, 993.3, 178),
    ("B", 1046.5, 170, 1052.5, 177.5),
    ("A", 1106.3, 169.8, 1112.5, 177),
    ("L", 1138.8, 193.3, 1143, 199.3),
    ("R", 1138.3, 230.3, 1143.5, 236.5),
    ("L", 1138.8, 294.5, 1143, 300.8),
    ("R", 1138.3, 331.5, 1143.5, 337.8),
    ("AUX", 981.5, 255.8, 997.8, 261.8),
    ("LINE", 835, 271, 853.5, 277),
    ("PHONO/LINE", 993.5, 270, 1047, 276.3),
    ("SEND", 948.3, 358, 971, 364.3),
    ("RETURN", 943.3, 460.3, 977, 466.3),
    ("6", 812.5, 475, 818.3, 482),
    ("5", 870.8, 475, 876.5, 482),
    ("4", 929.3, 475, 935.3, 482),
    ("3", 988.5, 475, 994.3, 482),
    ("2", 1047.8, 475, 1053, 482),
    ("1", 1108, 475, 1111.3, 482),
):
    B(s, *q)
B("RISK OF ELECTRIC SHOCK", 520, 407.8, 601.8, 412, "#f4f2ee")
B("DO NOT OPEN", 538.3, 412.5, 582.8, 416.8, "#f4f2ee")
FRM(259.3, 173.8, 470, 321.5, gap=("upper", 343.3, 383))
FRM(261.3, 326.3, 471.3, 472.3, gap=("lower", 344, 389))
FRM(510.8, 314.3, 612.5, 363.3, gap=("lower", 539, 581.8))
FRM(504, 382.3, 619.8, 471.5)
FRM(514.5, 389, 607.8, 421.5)
P.print("printed_fill", box4(RX(607.8), RY(404.3), RX(514.5), RY(421.5)), "REAR", face="rear", color=INK, corner_r=0.1)
for pts in (
    ((294.3, 445.8), (294.3, 458.8), (315, 458.8)),
    ((343.3, 458.8), (366, 458.8), (366, 445.8)),
    ((508, 264.3), (508, 276.8), (544.5, 276.8)),
    ((579.3, 276.8), (617, 276.8), (617, 263.3)),
    ((650.8, 263.3), (650.8, 276.3), (687.3, 276.3)),
    ((722, 276.3), (759.5, 276.3), (759.5, 262.8)),
    ((857, 245.8), (857, 259), (976.3, 259)),
    ((1001.8, 258.8), (1126.3, 258.3), (1126.3, 244.5)),
    ((798.8, 287.5), (798.8, 274.3), (830.5, 274.3)),
    ((857.5, 273.8), (888.5, 273.8), (888.5, 286.8)),
    ((915.3, 286.5), (915.3, 273.5), (988.8, 273.3)),
    ((1051.8, 273), (1126.3, 272.8), (1126.3, 286.5)),
    ((798.5, 372), (798.5, 361.3), (935.5, 361.3)),
    ((982, 361), (1126.5, 361), (1126.5, 371.8)),
    ((798.8, 452.3), (798.8, 462.5), (936.3, 462.5)),
    ((982.3, 462.5), (1126.8, 462.5), (1126.8, 452.8)),
    ((689.5, 436), (693.3, 436)),
    ((718.8, 436), (722.5, 436)),
):
    L(pts)
for v, us in ((197.0, A5), (234.2, A5), (297.6, C6), (334.8, C6)):
    for a, b in zip(us, us[1:]):
        L([(a + 17.2, v), (b - 17.0, v)], 0.35)
    L([(us[-1] + 16, v), (1135.5, v)], 0.35)
for g in (671.8, 740.5):
    for q in (
        ((g, 455), (g, 465)),
        ((g - 10.1, 465), (g + 10.1, 465)),
        ((g - 6.4, 468.5), (g + 6.4, 468.5)),
        ((g - 3.4, 471.8), (g + 3.4, 471.8)),
    ):
        L(q, 0.6)
TRI = lambda x0, y0, x1, y1: [[x0, y1], [x1, y1], [(x0 + x1) / 2, y0]]
P.print(
    "printed_icon",
    box4(RX(531.3), RY(435), RX(512.8), RY(448)),
    "REAR",
    face="rear",
    icon="CE mark (standard sign, not a maker logo)",
    outlines=[
        up(
            [[RX(cu + 6.2 * math.cos(t)), RY(441.5 + 6.2 * math.sin(t))] for t in (math.radians(a) for a in range(60, 301, 20))]
            + [
                [RX(cu + 4.4 * math.cos(t)), RY(441.5 + 4.4 * math.sin(t))]
                for t in (math.radians(a) for a in range(300, 59, -20))
            ]
        )
        for cu in (519, 531.3)
    ]
    + [up([[RX(525.5), RY(440.6)], [RX(530.5), RY(440.6)], [RX(530.5), RY(442.4)], [RX(525.5), RY(442.4)]])],
    color=INK,
)
for u0, u1, what, sign in (
    (
        551.3,
        572,
        "black triangle with a white lightning bolt",
        ((562.8, 437.5), (558.8, 442.6), (561.4, 442.6), (560.4, 446.8), (564.8, 440.9), (562.2, 440.9)),
    ),
    (
        590.8,
        611.8,
        "black triangle with a white exclamation mark",
        ((600.4, 437.6), (602.2, 437.6), (601.8, 446.6), (600.8, 446.6)),
    ),
):
    P.print(
        "printed_icon",
        box4(RX(u1), RY(432), RX(u0), RY(449.3)),
        "REAR",
        face="rear",
        icon=what,
        outline=up([[RX(a), RY(b)] for a, b in TRI(u0, 432, u1, 449.3)]),
        color=INK,
    )
    P.print(
        "printed_icon",
        box4(RX(max(a for a, _ in sign)), RY(sign[0][1]), RX(min(a for a, _ in sign)), RY(446.8)),
        "REAR",
        face="rear",
        icon="white sign in the triangle",
        outline=up([[RX(a), RY(b)] for a, b in sign]),
        color="#f4f2ee",
    )
P.brand(box4(RX(245), RY(282), RX(39.5), RY(376.3)), "REAR", "maker logo on the rear panel", face="rear")
P.extra = dict(
    orientation=dict(
        stands="upright, as in a rack: control panel = front wall, sockets = rear wall, top face = plain top cover",
        why="203 mm deep case; the studio takes no more than 185 mm of height, so it cannot lie on its back as union-audio-orbit-6 does",
        readings="taken on the panel (y down from its upper edge, z out of its face) and turned into this frame by tools/packet.py",
    )
)

# ================================================================================================================ 10. PROOF AND WORDS
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file(
        "FLAT", "work/flat.json", note="picture laid flat with its slots and scales; the maker cut its edges in by up to 2 mm"
    )
for k, f in (("U_AR6", "cam-ar6.json"), ("U_SQ", "cam-mk2.json"), ("U_FRONT", "cam-front.json")):
    if os.path.exists(f"{P.raw}/work/{f}"):
        P.camera_file(k, f"work/{f}")
P.gaps = [
    "ORIENTATION: the unit stands upright, control panel = front wall, sockets = rear wall. Lying on its back (as union-audio-orbit-6) was tried: the studio refuses more than 185 mm of height and this case is 203 mm deep. The top face therefore carries no control.",
    "No foot piece: a rack unit without feet (photo from below).",
    "The listed size 483 mm is right (483 x 133 x 203, maker); depth and height were missing in the list.",
    "Year: the maker's pages give none. 2012 comes from the device list; an interview shows prototypes in 2008. Not proven.",
    "Case: sheet thickness, hidden flanges and the front end of the left wall are not seen; the thickness of the front panel is read from a dark line on two small photos (3.2 +- 0.8).",
    "Places on the top cover and the right wall come from both three-quarter pictures (AR-6 and AR-6 Squared, same case), whose depth reading was set to the published 203 mm: 1 to 1.5 mm. Bottom cover from a 400 px photo: 2 mm. The outside of the case is 1 percent uncertain: standard pitches at the rear would make it 435 x 134 mm, the pictures from the front 425 to 429 x 132. The side screws of the bottom cover are an estimate.",
    "How far the rear sockets stand out (RCA 7.5, jack 5.5, mains inlet 8, ground post 20 mm) is read from small photos: 1 to 2 mm. XLR collars, D-sub, dome bolt and selector: estimate.",
    "Small print in the box on the top cover: no picture resolves it, left empty.",
    "Under the pointers of the BALANCE/TRIM knobs the print is hidden; whether a 0 stands there is not known. The arc is drawn through.",
    "Knurl: count and depth are an estimate (pitch about 0.8 mm). Knob type is close to TE Alcoswitch PKJ, but its sizes do not match; no part number.",
    "Backlit headphone socket (maker's text): no picture shows the light or its colour.",
    "Inside: one maker close-up only; boards and transformer are not modelled.",
    "The owner's manual exists as a booklet (used listing) but no pdf was found. Used listings on eBay and Reverb turn the tool away; their links are kept.",
    "looked for pictures on bozak.com, bozak.co.uk, the maker's blog, Reverb, eBay, musictech.com copies, futuremusic, and with the kit's search over 17 shops and magazines",
]
P.brief = dict(
    summary="Six-channel rotary mixer for a 19 inch rack: black brushed front panel with 26 knurled knobs with bright spun discs, silver-grey sheet case, all sockets at the rear. In this packet it stands upright, panel toward the player.",
    start_from="Front-panel units of this kit; the socket types are close to varia-instruments-rdm40 and mastersounds-two-valve-mk2. The sister AR-6 Squared shares case, knobs and scales.",
    new_shapes=[
        "Knurled knob with a bar pointer that runs tangentially into the body, white line folded over its front edge, spun disc.",
        "Case with rounded bends, open corner notches and a window with a zinc-plated bracket at the right end.",
        "Rings with figures as knob scales (7 to 5 o'clock, 30 degrees apart).",
    ],
)
P.play = [
    "SOURCE SELECT: chooses PREAMP (or MIC/LINE) or AUX A to E for each program.",
    "PGM 1 to 6: level of each program.",
    "HEADPHONE: selector for PGM 1 to 6, mix between CUE and PGM, level.",
    "EQ: treble, middle, bass of the master.",
    "BOOTH GAIN and MASTER GAIN: output levels.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
