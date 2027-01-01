"""Vestax PMC-05Pro III, 2 channel battle mixer (2003), the standard version with the contact crossfader (CF-PCV).
Run:  /home/user/envs/measure/bin/python tools/packet.py      (needs the private folder raw/vestax-pmc-05pro-iii)
Places on the top come from the maker's vector drawing (manual p.5: at 262 mm wide every line falls on a whole or half mm). Where the sold unit differs from the
drawing (rear and front lettering, socket places, panel screws, side slots) the photos of real units win. Depths and heights come from solved cameras of 27 photos.
Readings in height were made from the lower edge of the front and rear plates; LOW (9.5) is added here, so that every height of the packet counts from the desk.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "vestax-pmc-05pro-iii"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- sources ---------------------------------------------------------------------------------------------------------------
MAN = "manual/aad3fd60-d997-45fb-a911-fcf76d75445f.pdf"
P.source("TOP", MAN, page=5, title="Owner's manual PMC-05ProIII (August 2003) p.5: top view, vector drawing", tag="drw", tol=0.15)
P.source("REAR_D", MAN, page=7, title="Owner's manual p.7: rear view, vector drawing", tag="drw", tol=0.3)
P.source("FRONT_D", MAN, page=7, title="Owner's manual p.7: front view, vector drawing", tag="drw", tol=0.3)
for n, t in (
    (6, "fader unit, crossfader CF-PCV"),
    (8, "how the fader plate and the faders come off: screws"),
    (9, "input switch IS-05PZ"),
    (10, "connections"),
    (11, "specification: 262 (W) x 106 (H) x 370 (D)"),
):
    P.source(f"M{n}", MAN, page=n, title=f"Owner's manual p.{n}: {t}")
P.source(
    "SPEC_VCA",
    url="https://manualshive.com/en/manual/vestax/pmc-05pro3vca/1009107?page=11",
    title="Owner's manual PMC-05ProIII VCA (January 2005) p.11: 262 x 103 x 320 mm, 3.5 kg",
    kind="page",
)
P.source("SL_MAN", "manual/Vestax_PMC-05_Pro_SL_VCA_Owners_Manual.pdf", title="Owner's manual PMC-05ProSL VCA (July 2005)")
P.source("DX_REV", url="https://djworx.com/review-vestax-pmc-05proiiidx-mixer/", title="Review of the DX version", kind="page")
for k, f, t in (
    ("MAKER", "photo/audiofanzine_vestax-pmc-05-pro-iii-dx-32477.jpg", "Maker picture from straight above, standard version"),
    ("REAR", "cukymn36", "Standard unit G3C052049: rear, square on"),
    ("FRONT", "tfo0xm36", "Standard unit G3C052049: front, square on"),
    ("LEFT", "ugd7q7826", "Standard unit G3C052049: left end, square on"),
    ("RIGHT", "celzes36", "Standard unit G3C052049: right end, square on"),
    ("A_TOP", "w6sx10826", "Standard unit G3C052049: top"),
    ("A_ANG", "yvmoc2134623", "Standard unit G3C052049: from above the front right corner"),
    ("A_MID", "lupsjt32310", "Standard unit G3C052049: meter, switches, faders from above"),
    ("B_TOP", "39aiegqe24854", "Second standard unit: top"),
    ("B_KNOBS", "593xgdvrq24854", "Second standard unit: knobs and switches from above"),
    ("B_FRONT", "822g99gq024854", "Second standard unit: front and fader caps"),
    ("B_ANG", "320bhkalj24854", "Second standard unit: from above the right side"),
    ("C_TOP", "567jxzr584951", "Third standard unit G44365790: top"),
    ("C_MID", "700ddlvm384951", "Third standard unit: middle from above"),
    ("C_LEV", "957wotesz84951", "Third standard unit: levers from the front left"),
    ("C_MON", "012jsevv84951", "Third standard unit: monitor section, levers from the front right"),
    ("C_FRONT", "421xkjtwo84951", "Third standard unit: front at an angle"),
    ("C_REAR", "662u7yy9z84951", "Third standard unit: rear at an angle"),
    ("C_REAR1", "913cp348i84951", "Third standard unit: left half of the rear close up"),
    ("C_REAR2", "144hn6pb284951", "Third standard unit: right half of the rear close up"),
    ("C_ADAPT", "621bfxzo384951", "Adaptor of the third standard unit: DC 15 V 500 mA"),
    ("V_REAR", "lcx1sl36", "VCA unit: rear, square on"),
    ("V_LEFT", "11981cpyig5778", "VCA unit: left end"),
    ("V_RIGHT", "bmthql502", "VCA unit: right end"),
    ("V_BOTTOM", "47535xwf2o268", "VCA unit G59103117: underside"),
    ("V_FRONT", "659q1p3qk268", "VCA unit G59103117: front"),
    ("V_KEYS", "sehnny38", "VCA unit: effect knobs and keys close up"),
    ("V_SW", "vu1cf38", "VCA unit: switches, knobs and light close up"),
    ("V_BAG", "ykmnuo38", "VCA unit: loose lever sleeve and level knob"),
    ("V_LOGO", "108660a4ra35", "VCA unit: rear badge"),
    ("V_TOP", "q2axy838", "VCA unit G7A378979: top"),
    ("V_CAP", "2010ren8s268", "VCA unit G59103117: from behind over the knobs"),
    ("SL_TOP", "bdhhgf34", "PMC-05ProSL: top"),
    ("SL_FRONT", "slbd7e181622", "PMC-05ProSL: front"),
    ("II_TOP", "dhucx36", "PMC-05Pro II: top"),
    ("II_REAR", "s13pje34", "PMC-05Pro II: rear"),
    ("D_ANG", "bccpna188383", "PMC-05Pro D, Samurai edition"),
    ("O_TOP", "ch53o534", "Original PMC-05PRO: top"),
):
    P.source(k, f if f.endswith(".jpg") else f + ".jpg", title=t)
T = P.drawing("work/top.json", "TOP")
FE = json.load(open(f"{RAW}/work/top.json"))["features"]
top = lambda v, what="", tol=0.2: drw(v, "TOP", what, tol)
pic = lambda v, src, what="", tol=0.4: photo(v, src, what, tol)
rear = lambda v, what="", tol=0.3: photo(v, "REAR", what, tol)
front = lambda v, what="", tol=0.3: photo(v, "FRONT", what, tol)
R2 = lambda v: round(float(v), 3) + 0.0

# ---- body ------------------------------------------------------------------------------------------------------------------
W, D = pub(262.0, "M11", "262 (W); the VCA manual says the same"), drw(
    309.0, "TOP", "panel depth: the drawing at 262 wide; the free depth scale of 27 solved photos agrees to 0.1 %", 0.4
)
LOW = 9.5  # desk to the lower edge of the front and rear plates (their drawings start there)
FOOT = pic(
    8.3,
    "V_BOTTOM+LEFT+REAR",
    "desk to the steel bottom: with 8.5 the tips and the roots of all four feet meet in the photo from below; the ends give 9.8, the rear 8.1",
    0.8,
)
H = pic(85.6, "LEFT+RIGHT", "desk to the black panel: 76.1 over the plates' lower edge from 27 solved photos", 0.9)
UP = pic(2.1, "C_LEV+C_MON", "face of the fader plate over the black panel, from 27 solved photos", 0.3)
UPf = float(UP)
HF = float(H)
CX, CY = 131.0, 154.5
XL, XR, YR, YF = 10.8, 251.2, 7.4, 302.8
WR, WF = 10.3, 300.4  # case ends, case edges, faces of the rear and the front plate
Z = lambda v: v + LOW
P.identity = dict(
    brand="Vestax",
    model="PMC-05Pro III",
    maker="Vestax Corporation, Tokyo (made in China under licence, says the rear plate)",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2003, "M11", "date code 03.8.19 in the manual"),
    status="discontinued",
    naming='Show as "in the style of a 2-channel battle mixer"; never as the maker\'s product.',
    colours=["black panel with a silver fader plate"],
    editions=[
        'MEASURED HERE: PMC-05ProIII, the standard version of 2003 with the original contact crossfader CF-PCV and input faders IF-05PCV. No badge behind the model name; the rear says "DC 15V" over the power socket and the adaptor gives 15 V DC, 500 mA. Three real units, maker picture and manual.',
        'PMC-05ProIII VCA (manual January 2005): same case, same places, same knobs and caps, but a contactless VCA crossfader. A small VCA badge stands behind the model name on the top and the rear, the rear says POWER SUPPLY AC-14, LINEOUT in one word, "CAUTION: ONLY USE SPECIFIED ADAPTOR AC-14" and AC-14 over the socket (14 V AC). Later units carry a crossed bin mark. Its manual gives 262 x 103 x 320 mm and 3.5 kg.',
        "PMC-05ProIII DX (2009, review): small letters instead of capitals, a chequered pattern on the black field, black rubber knobs with a red pointer on a silver foot, EQ plus and minus 12 dB, AC-14 supply. Front: a blank plate for an optional USB card, effect sockets moved to the right, two DX switches (PGM 1 and OPTION IN / PGM 2) and eight RCA sockets for a digital vinyl system.",
        'PMC-05Pro (the original): the same two-colour layout with champagne knobs, black field with gold and beige bars, plain grey printing "PMC 05PRO", a black round INPUT SELECTOR knob per channel, no effect section and no C.F. REV lever; monitor slider at the lower right.',
        "PMC-05Pro II: champagne knobs, gold printing on the rear, no effect section; the front has only the phones socket with PHONES on its right; MONITOR LEVEL and C.F. MONITOR sliders at the right edge; a C.F. mode control.",
        "PMC-05ProSL and SL VCA (manual July 2005): a sampler takes the left field: DELAY / FINE / FEEDBACK knobs, REC, OVER DUB and LOOP keys, PGM effect keys with red lamps, a large round lit TAP / PLAY button, MIX LEVEL, a vertical level fader with a CURVE switch; red EFFECT bar. The front has a mic socket, effect switch and level knob instead of the four effect sockets.",
        'PMC-05Pro D "Samurai": dark red fader plate with a drawing, beige upper field, beige caps and knobs; front like the Pro II.',
    ],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=pic(1.0, "A_TOP+B_TOP", "corner of the black panel from above", 0.5),
    wall_y=dict(rear=WR, front=WF),
    published=dict(
        width_mm=W,
        depth_mm=pub(
            320, "SPEC_VCA", "over everything: panel 309 and the rear level knob; the first manual says 370, which no unit has"
        ),
        height_mm=pub(103, "SPEC_VCA", "over the knobs; the manual of 2003 says 106"),
        weight_kg=pub(3.5, "SPEC_VCA", "VCA version"),
    ),
    measured=dict(
        case_width_mm=pic(
            240.4,
            "REAR+FRONT+V_BOTTOM",
            "outside of the folded shell: 238 plate and two sheets of 1.2; the free fit gave 240.6",
            0.5,
        ),
        case_depth_mm=pic(295.4, "LEFT+RIGHT", "edges of the shell in both square end photos", 1.0),
        overall_height_mm=pic(103.8, "LEFT+RIGHT", "flat top of a knob over the desk", 1.3),
        overall_depth_mm=pic(319.7, "LEFT", "front edge of the panel to the end of the rear level knob", 1.5),
        overhang=dict(
            left=10.8,
            right=10.8,
            rear=7.4,
            front=6.2,
            note="the black panel stands over the steel case on all four sides; the unit hangs in a coffin by its four side slots",
        ),
        plates_behind_case_edge=dict(
            rear=pic(2.9, "C_REAR+LEFT", "the rear plate lies this far inside the shell", 0.7),
            front=pic(2.4, "C_FRONT+LEFT", "the front plate lies this far inside the shell", 0.8),
        ),
        panel_stack=dict(
            black_panel=pic(1.3, "REAR", "its edge", 0.2),
            gap=pic(0.7, "FRONT", "dark gap under the fader plate", 0.3),
            fader_plate=pic(1.4, "FRONT", "its edge", 0.3),
        ),
    ),
    feet=dict(count=4, dia_mm=16.6, centres_mm=[[25.5, 29.7], [236.5, 29.7], [25.5, 279.5], [236.5, 279.5]]),
    engine=dict(
        body_color="#1d1d20",
        face_color="#1d1d20",
        top_color="#2a292d",
        legend_color="#f0f0f0",
        legend_dim_color="#8f8f94",
        top_roughness=0.62,
        top_metalness=0.0,
    ),
    seams=[
        dict(
            y0=96.4,
            y1=97.0,
            what="rear edge of the raised fader plate; it stands 2.1 mm over the black panel up to the front edge",
        )
    ],
)
P.materials = [
    dict(
        part="black panel",
        material="steel, painted",
        finish="matt black with a fine even grain, white and grey screen printing",
        color="#2a292d",
        src="MAKER",
    ),
    dict(
        part="fader plate",
        material="aluminium",
        finish="clear satin, brushed from left to right, black and grey screen printing, red maker logo",
        color="#c3c3c7",
        src="MAKER",
    ),
    dict(
        part="shell, front and rear plate",
        material="steel, painted",
        finish="black fine texture paint, dull; white printing",
        color="#1d1d20",
        src="REAR",
    ),
]
P.specs = dict(
    power="adaptor DC 15 V, 500 mA (standard version); adaptor AC 14 V (VCA, DX)",
    weight_kg=3.5,
    faders="crossfader CF-PCV, input faders IF-05PCV, both exchangeable",
    in_the_box="adaptor, owner's manual",
)
P.io = [
    dict(panel="rear", what="LINE OUT 1 and 2, RCA pairs", count=4),
    dict(panel="rear", what="INPUT PGM 2: LINE 2 and PHONO 2, RCA pairs", count=4),
    dict(panel="rear", what="INPUT PGM 1: LINE 1 and PHONO 1, RCA pairs", count=4),
    dict(panel="rear", what="phono ground posts", count=2),
    dict(panel="rear", what="SUB MIC and MAIN MIC, 1/4 in", count=2),
    dict(panel="rear", what="DC 15 V socket", count=1),
    dict(panel="rear", what="power rocker switch", count=1),
    dict(panel="front", what="EFFECT SEND and RCV, RCA pairs", count=4),
    dict(panel="front", what="PHONES, 1/4 in", count=1),
]


# ---- shapes ----------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=8):
    return [
        [R2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), R2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def rrect(x0, y0, x1, y1, r, n=5):
    return (
        arc(x1 - r, y0 + r, r, -90, 0, n)
        + arc(x1 - r, y1 - r, r, 0, 90, n)
        + arc(x0 + r, y1 - r, r, 90, 180, n)
        + arc(x0 + r, y0 + r, r, 180, 270, n)
    )


def circle(cx, cy, dia, n=32):
    return arc(cx, cy, dia / 2, 0, 360 - 360 / n, n - 1)


rel = lambda pts, cx, cy: [[R2(x - cx), R2(y - cy)] for x, y in pts]
CROSS = lambda s, w, z, h: [dict(box=[s, w, h], at=[0, 0, z - h], cut=True), dict(box=[w, s, h], at=[0, 0, z - h], cut=True)]
hexagon = lambda af, a=0: [
    [R2(af / math.sqrt(3) * math.cos(math.radians(60 * i + a))), R2(af / math.sqrt(3) * math.sin(math.radians(60 * i + a)))]
    for i in range(6)
]
bar = lambda x0, y0, x1, y1: [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
KX = [44.0, 102.0, 160.0]
KY = [21.0, 39.0, 57.0, 75.0]
POTS = [(x, y) for x in KX for y in KY] + [(218.0, 31.0), (218.0, 66.0)]
FXK = [(31.0, 134.0), (31.0, 159.0)]
TOG = [(91.0, 134.0), (171.0, 134.0)]
SLOTS = [(6.0, 50.0), (256.0, 50.0), (6.0, 259.0), (256.0, 259.0)]
slot4 = lambda x, y: rrect(x - 4.35, y - 2.8, x + 4.35, y + 2.8, 2.4)
SCR = [(18.2, 114.1), (244.0, 114.1), (18.1, 284.0), (244.1, 284.0)]
SELY = 161.6
FSL = {
    "pgm1": (89.5, 188, 92.5, 240),
    "pgm2": (169.5, 188, 172.5, 240),
    "level": (236.5, 152.5, 239.5, 178.5),
    "cfmon": (215, 204.5, 241, 207.5),
    "cross": (105, 282.5, 157, 285.5),
}

# ---- case ------------------------------------------------------------------------------------------------------------------
SH = pic(1.2, "C_FRONT+REAR", "cut edge of the shell; 238 between and 240.4 outside", 0.25)
hw = 120.2
zt = 75.4
U = (
    arc(-hw + 2.6, 2.6, 2.6, 180, 270, 6)
    + arc(hw - 2.6, 2.6, 2.6, 270, 360, 6)
    + [[hw, zt], [hw - 12, zt], [hw - 12, zt - 1.2], [hw - 1.2, zt - 1.2]]
    + arc(hw - 2.6, 2.6, 1.4, 360, 270, 4)
    + arc(-hw + 2.6, 2.6, 1.4, 270, 180, 4)
    + [[-hw + 1.2, zt - 1.2], [-hw + 12, zt - 1.2], [-hw + 12, zt], [-hw, zt]]
)
P.part(
    "shell",
    "Case shell: bottom and both ends folded from one sheet",
    "chassis",
    dict(
        w=pic(240.4, "REAR+FRONT+V_BOTTOM", "outside", 0.5),
        d=pic(295.4, "LEFT+RIGHT", "edge to edge", 1.0),
        h=pic(75.4, "LEFT+RIGHT", "steel bottom to its upper edge, about 0.6 under the panel (light shines through there)", 0.6),
    ),
    dims=dict(
        sheet=SH,
        fold_r=pic(2.6, "C_FRONT+C_REAR", "round lower long edges, outside", 0.7),
        flange_w=est(12, "inward flange at the top of the ends that the four panel screws at x 18 and 244 need; it is hidden", 5),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_FRONT+REAR+LEFT",
        tol=0.7,
        base="steel bottom, 8.3 above the desk; x and y from its own middle",
        solids=[dict(pts=U, d=295.4)],
    ),
    material="steel 1.2 mm, painted",
    colour="#1d1d20",
    finish="black fine texture paint, dull",
    detail=[
        "A U of one sheet: bottom and both ends, with round lower long edges. No vents and no handles.",
        "It stands about 2.9 mm behind the rear plate and 2.4 mm in front of the front plate, so both plates lie in a frame with a dark shadow.",
        "One black screw near the top in the middle of each end; four feet and four screws below.",
        "The black panel stands over it on all four sides.",
    ],
    refs=[
        ("C_FRONT", "cut edge, round fold and the front plate inside it"),
        ("C_REAR", "the same at the rear"),
        ("LEFT", "left end square on"),
        ("RIGHT", "right end square on"),
        ("V_BOTTOM", "bottom of the VCA version, same case"),
        ("V_LEFT", "left end of the VCA version"),
    ],
    build=[
        "Pull the U outline along the depth of 295.4.",
        "Add the flanges at the top (hidden).",
        "Front and rear stay open for the two plates.",
    ],
    unknown=["shape of the flanges and how the panel is held", "inside"],
)
P.place(
    "shell",
    "shell",
    CX,
    pic(155.1, "LEFT+RIGHT", "middle between both edges", 0.6),
    FOOT,
    note="x and y are the middle of the shell; z is the steel bottom",
)
PH, PZ = 74.6, 9.5 + 37.3  # height of both plates, height of their middle over the desk
own_r = lambda x, z: (R2(131 - x), R2(PZ - z))
own_f = lambda x, z: (R2(x - 131), R2(PZ - z))
Yt = lambda y: R2(83.5 - y)  # a height read down from the top of the flat picture, turned into a height over the desk
RCAR = [
    (224.5, Yt(45.5)),
    (210.4, Yt(45.5)),
    (224.4, Yt(60.5)),
    (210.4, Yt(60.5)),
    (166.4, Yt(45.5)),
    (152.5, Yt(45.5)),
    (166.4, Yt(60.5)),
    (152.5, Yt(60.5)),
    (108.5, Yt(45.6)),
    (94.6, Yt(45.6)),
    (108.5, Yt(60.6)),
    (94.6, Yt(60.6)),
]
RCAF = [(41.1, Yt(30.1)), (55.1, Yt(30.1)), (41.1, Yt(45.1)), (55.1, Yt(45.1))]
MIC = [(50.2, Yt(40.0)), (50.2, Yt(60.2))]
LVL = (44.2, Yt(19.95))
PWR = (197.6, Yt(15.2))
DCJ = (190.3, Yt(69.6))
PHN = (226.4, Yt(20.0))
GND = [(131.6, Yt(68.2)), (73.4, Yt(68.2))]
RH = (
    [circle(*own_r(*q), 11.4) for q in RCAR]
    + [circle(*own_r(*q), 11.0) for q in MIC]
    + [circle(*own_r(*LVL), 7), circle(*own_r(205.3 and 44.7, Yt(12.4)), 2.2, 16)]
    + [circle(*own_r(*q), 5, 16) for q in GND]
    + [rrect(own_r(*PWR)[0] - 3.6, own_r(*PWR)[1] - 6.0, own_r(*PWR)[0] + 3.6, own_r(*PWR)[1] + 6.0, 0.3, 2)]
)
P.part(
    "rear_plate",
    "Rear plate with all sockets",
    "plate",
    dict(
        w=drw(238.0, "REAR_D", "rear drawing", 0.3),
        hgt=pic(PH, "REAR", "drawing 74.0; on the photos it goes on up to the panel", 0.7),
        protrude=est(1.2, "taken like the shell", 0.3),
    ),
    dims=dict(
        rca_hole_dia=rear(11.4, "dark ring round each RCA socket"),
        rocker_opening_w=rear(7.2, "opening of the power switch"),
        rocker_opening_h=rear(12.0, "opening of the power switch"),
        pot_mark_hole_dia=rear(2.2, "small hole over the level knob"),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="REAR",
        tol=0.3,
        base="back of the plate; x right and y down as you look at the rear",
        xy=bar(-119, -PH / 2, 119, PH / 2),
        holes=RH,
    ),
    material="steel, painted",
    colour="#1d1d20",
    finish="black fine texture paint, white printing",
    detail=[
        "It lies 2.9 mm inside the edge of the shell.",
        "The drawing in the manual shows a first state: OUTPUT with LINE 1 / LINE 2 instead of LINE OUT with 1 / 2, RCA rows 14.0 apart instead of 15.0, a panel screw 10 mm further out. Use the photo.",
    ],
    refs=[
        ("REAR", "square on, standard version"),
        ("C_REAR1", "left half close up"),
        ("C_REAR2", "right half close up"),
        ("REAR_D", "vector drawing"),
        ("V_REAR", "VCA version, other words"),
    ],
    build=["Flat plate, cut the holes, print the words."],
)
P.place("rear_plate", "rear_plate", CX, WR + 1.2, PZ, face="rear", note="x, y, z = middle of its back")
P.part(
    "front_plate",
    "Front plate",
    "plate",
    dict(
        w=drw(238.0, "FRONT_D", "front drawing", 0.3),
        hgt=pic(PH, "FRONT", "drawing 74.0; on the photos it goes on up to the panel", 0.7),
        protrude=est(1.2, "taken like the shell", 0.3),
    ),
    dims=dict(rca_hole_dia=front(11.4, "dark ring round each RCA socket"), phones_hole_dia=est(9.5, "hidden by the washer", 1)),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="photo",
        src="FRONT",
        tol=0.3,
        base="back of the plate; x right and y down as you look at the front",
        xy=bar(-119, -PH / 2, 119, PH / 2),
        holes=[circle(*own_f(*q), 11.4) for q in RCAF] + [circle(*own_f(*PHN), 9.5)],
    ),
    material="steel, painted",
    colour="#1d1d20",
    finish="black fine texture paint, white printing",
    detail=["It lies 2.4 mm inside the edge of the shell."],
    refs=[
        ("FRONT", "square on, standard version"),
        ("C_FRONT", "at an angle, with its shadow frame"),
        ("A_ANG", "sockets"),
        ("FRONT_D", "vector drawing"),
    ],
    build=["Flat plate, cut five holes, print six words."],
)
P.place("front_plate", "front_plate", CX, WF - 1.2, PZ, face="front", note="x, y, z = middle of its back")

# ---- black panel, fader plate, meter window ----------------------------------------------------------------------------------
UNDER = [
    rrect(83, 180, 99, 248, 1, 2),
    rrect(163, 180, 179, 248, 1, 2),
    rrect(97, 276, 165, 292, 1, 2),
    rrect(230, 146, 246, 185, 1, 2),
    rrect(208, 198, 248, 214, 1, 2),
    rrect(108, 171, 154, 239, 1, 2),
    rrect(23, 178, 39, 208, 1, 2),
    rrect(209.5, 155, 216.5, 168, 1, 2),
]
P.part(
    "top_panel",
    "Top panel, black (carries the knobs and the fader plate)",
    "plate",
    dict(w=W, d=D, h=pic(1.3, "REAR", "its rear edge: 5.0 to 5.5 pixels at 4.26 per mm", 0.2)),
    dims=dict(
        corner_r=pic(1.0, "A_TOP+B_TOP", "corner from above", 0.5),
        side_slot_w=pic(8.7, "MAKER+A_TOP+B_TOP", "four hanging slots; the drawing has 7.0 x 5.0", 0.4),
        side_slot_d=pic(5.6, "MAKER+A_TOP+B_TOP", "", 0.3),
        slot_x_from_edge=pic(6.0, "MAKER+A_TOP+B_TOP", "middle", 0.5),
        slot_1_y=top(50.0, "middle"),
        slot_2_y=top(259.0, "middle"),
        rev_slot_w=T["F490"].w,
        rev_slot_d=T["F490"].h,
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.3,
        base="underside, 84.3 above the desk; x and y from the middle of the panel",
        xy=rel(rrect(0, 0, 262, 309, 1.0, 3), CX, CY),
        holes=[
            rel(q, CX, CY)
            for q in [slot4(*q) for q in SLOTS]
            + [circle(x, y, 9) for x, y in POTS + FXK]
            + [circle(x, y + 7.5, 3.0, 20) for x, y in POTS]
            + [circle(x, y, 6.2) for x, y in TOG]
            + [circle(229, 16, 3.2, 20), rrect(127.75, 82.75, 134.25, 92.75, 3.2)]
            + UNDER
            + [circle(x, y, 3.0, 20) for x, y in SCR]
        ],
    ),
    material="steel 1.3 mm, painted",
    colour="#2a292d",
    finish="matt black, fine even grain; white and grey screen printing",
    detail=[
        "The front two thirds lie under the fader plate; there only the rim of about 1 mm, the ground of the wide side notches and of the two switch holes are seen.",
        "Four slots with round ends, open right through: the panel stands over the case there.",
        "Under every pot knob a small hole of 3 mm at 7.5 mm toward the player shows the bright tab of the pot.",
        "On the used units the paint is worn off along the edge.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("MAKER", "colour, printing, slots"),
        ("A_TOP", "real unit"),
        ("C_REAR1", "grain and edge close up"),
        ("REAR", "its rear edge"),
    ],
    build=[
        "Plate with four slots and the openings of the controls.",
        "Openings under the fader plate are wider than the slots above them (hidden, estimate).",
    ],
    unknown=["openings under the fader plate: their size is an estimate (hidden)", "hole under each knob"],
)
P.place("top_panel", "top_panel", CX, CY, H - 1.3)


def plate_out():
    """fader plate 1 to 261, 97 to 308, corners 2, two notches of 10 with a round end at x 12 and 250, small outside rounding"""
    R = [[261, 254.0 - 1.0], [260.3, 254.0]] + arc(255.0, 259.0, 5.0, 270, 90, 14) + [[260.3, 264.0], [261, 265.0]]
    L = [[1, 265.0], [1.7, 264.0]] + arc(7.0, 259.0, 5.0, 90, -90, 14) + [[1.7, 254.0], [1, 253.0]]
    return (
        arc(259, 99, 2, -90, 0, 4) + R + arc(259, 306, 2, 0, 90, 4) + arc(3, 306, 2, 90, 180, 4) + L + arc(3, 99, 2, 180, 270, 4)
    )


LC = (131.0, 202.5)
P.part(
    "fader_plate",
    "Fader plate, brushed aluminium (raised)",
    "plate",
    dict(w=T["F10"].w, d=T["F10"].h, h=pic(1.4, "FRONT", "its front edge", 0.3)),
    dims=dict(
        corner_r=pic(2.0, "A_TOP+B_TOP", "corners", 0.6),
        notch_w=pic(10.0, "MAKER+B_TOP", "wide notch round each front hanging slot", 0.3),
        notch_end_x=top(12.0, "round end, from the left edge of the panel", 0.3),
        knob_hole_dia=T["F19"].w,
        switch_hole_dia=T["F11"].w,
        fader_slot_w=top(3.0, "all five fader slots, round ends"),
        gap_below=pic(0.7, "FRONT", "dark gap to the black panel", 0.3),
        screw_hole_dia=pic(5.2, "MAKER+B_TOP", "black heads fill the holes", 0.3),
    ),
    look=dict(type="plate"),
    profile=dict(
        kind="outline_xy",
        c="drw",
        src="TOP",
        tol=0.3,
        base="underside, 0.7 over the black panel; x and y from its own middle",
        xy=rel(plate_out(), *LC),
        holes=[
            rel(q, *LC)
            for q in [circle(x, y, 5.3, 32) for x, y in SCR]
            + [circle(x, y, 15.0, 40) for x, y in FXK]
            + [circle(x, y, 12.5, 40) for x, y in TOG]
            + [rrect(*v, 1.49) for v in FSL.values()]
            + [
                bar(105.6, 168.6, 156.4, 241.4),
                rrect(24.5, 180.25, 37.5, 187.75, 0.3, 2),
                rrect(24.5, 198.25, 37.5, 205.75, 0.3, 2),
                rrect(209.75, SELY - 5, 216.25, SELY + 5, 3.2),
            ]
        ],
    ),
    material="aluminium, clear satin finish",
    colour="#c3c3c7",
    finish="brushed from left to right; black and grey screen printing, red maker logo (left blank here)",
    detail=[
        "It covers the front two thirds and leaves a rim of about 1 mm of the black panel free.",
        "Four black screws hold it; the maker's manual takes it off to change faders and switches.",
        "RCV and SEND knobs stand on the black panel in holes of 15 mm.",
    ],
    refs=[
        ("TOP", "outline and openings"),
        ("MAKER", "finish, printing, notches"),
        ("B_TOP", "real unit"),
        ("A_MID", "brush lines and slots close up"),
        ("FRONT", "front edge with the gap"),
        ("M8", "how it comes off"),
    ],
    build=[
        "Plate with rounded corners and two wide notches.",
        "Cut every opening; the slots show a dark ground.",
        "Leave 0.7 mm of air under it.",
    ],
)
P.place("fader_plate", "fader_plate", *LC, H + UP - 1.4)
P.part(
    "meter_window",
    "Meter window, black",
    "plate",
    dict(w=T["F16"].w, d=T["F16"].h, h=est(1.4, "fills the opening of the fader plate", 0.5)),
    dims=dict(bevel_w=pic(1.2, "MAKER", "narrow lighter rim all round", 0.3)),
    look=dict(type="plate"),
    profile=dict(
        kind="solids",
        c="drw",
        src="TOP",
        tol=0.2,
        base="its underside",
        solids=[dict(inset=[[0, 0], [0, 0.9], [1.1, 1.35], [1.3, 1.35]], w=50.6, d=72.6, r=0.3)],
    ),
    material="smoked acrylic (est)",
    colour="#19191b",
    finish="semi-gloss black with a narrow bevelled rim, white printing; fourteen darker grey windows",
    detail=["The lamps are seen as faint grey bars when they are off.", "About level with the fader plate."],
    refs=[
        ("MAKER", "rim, printing, windows"),
        ("A_MID", "printing close up"),
        ("C_MID", "printing close up"),
        ("TOP", "outline"),
    ],
    build=["Thin block with a bevelled rim, print on its face."],
    unknown=["whether it is one block or a film on a carrier"],
)
P.place("meter_window", "meter_window", T["F16"].x, T["F16"].y, H + UP - 1.4)

# ---- feet and screws ---------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Rubber foot, round and tapered, with a screw",
    "foot",
    dict(dia=pic(16.6, "V_BOTTOM", "root at the case", 0.6), h=FOOT),
    dims=dict(
        tip_dia=pic(12.0, "V_BOTTOM+LEFT", "face on the desk", 0.8),
        bore_dia=pic(5.8, "V_BOTTOM", "hole with the screw head in it", 0.6),
        bore_depth=est(5, "the head is seen deep in the hole", 2),
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        c="photo",
        src="V_BOTTOM+LEFT+REAR",
        tol=0.6,
        base="the desk",
        solids=[
            dict(rz=[[2.9, 0], [5.6, 0], [6.0, 0.4], [8.3, 8.3], [0, 8.3], [0, 5.0], [2.9, 5.0], [2.9, 0]]),
            dict(rz=[[0, 4.0], [2.6, 4.0], [2.6, 5.2], [0, 5.2]], colour="#2b2b2e", metal=True),
        ],
    ),
    material="rubber, black",
    colour="#151517",
    finish="matt black",
    detail=["A black screw with a cross holds it through its middle."],
    refs=[("V_BOTTOM", "all four from below"), ("LEFT", "outline from the side"), ("REAR", "outline from behind")],
    build=["Turn the cone with its bore, screw head inside."],
)
for i, (x, y) in enumerate(((25.5, 29.7), (236.5, 29.7), (25.5, 279.5), (236.5, 279.5)), 1):
    P.place("foot", f"foot_{i}", pic(x, "V_BOTTOM", "middle", 0.8), pic(y, "V_BOTTOM", "middle", 1.0), 0)


def screw(id, name, src, dia, col, fin, refs, cone=False, n=4.0):
    r = dia / 2
    solids = [
        dict(
            rz=[
                [0, 0],
                [1.1, 0],
                [1.45, 0.5],
                [1.45, n],
                [r * 0.97, n],
                [r, n + 0.5],
                [r * 0.8, n + 1.3],
                [r * 0.4, n + 1.75],
                [0, n + 1.85],
            ]
        )
    ] + CROSS(R2(dia * 0.55), 0.9, n + 1.9, 1.2)
    P.part(
        id,
        name,
        "screw",
        dict(dia=pic(dia, src, "head", 0.4), h=est(n + 1.85, "head 1.85, the thread is hidden", 2)),
        dims=dict(
            cross_w=pic(R2(dia * 0.55), src, "cross from tip to tip", 0.5), head_h=est(1.85, "usual pan head of this size", 0.5)
        ),
        look=dict(type="screw"),
        profile=dict(kind="solids", c="photo", src=src, tol=0.5, base="tip of the thread, 4 mm behind the face", solids=solids),
        material="steel",
        colour=col,
        finish=fin,
        refs=refs,
        build=["Turn the head, cut the cross."],
        unknown=["length of the thread"],
    )


screw(
    "case_screw",
    "Black pan head screw of the case",
    "V_BOTTOM",
    5.8,
    "#222225",
    "black zinc, slightly glossy; bare brown metal at worn edges",
    [("V_BOTTOM", "four in the bottom"), ("REAR", "two in the rear plate"), ("C_REAR1", "close up"), ("LEFT", "one in the end")],
)
screw(
    "socket_screw",
    "Screw in the middle of each RCA block",
    "REAR",
    5.5,
    "#4a463c",
    "dark brass-coloured zinc, dull",
    [("REAR", "three at the rear"), ("C_REAR1", "close up"), ("FRONT", "one at the front")],
)
screw(
    "rocker_screw",
    "Screw of the power switch",
    "REAR",
    5.2,
    "#3a3833",
    "dark zinc, dull",
    [("REAR", "above and below the switch"), ("C_REAR1", "close up")],
)
for i, (x, y) in enumerate(((50.5, 12.9), (211.9, 12.9), (50.5, 296.4), (211.9, 296.4)), 1):
    P.place(
        "case_screw",
        f"bottom_screw_{i}",
        pic(x, "V_BOTTOM", "middle", 0.8),
        pic(y, "V_BOTTOM", "middle", 1.0),
        FOOT + 4.0,
        face="bottom",
        rot=(23 * i) % 90,
    )
for i, X in enumerate((42.3, 183.6), 1):
    P.place(
        "case_screw",
        f"rear_screw_{i}",
        rear(250 - X, "middle", 0.4),
        WR + 4.0,
        rear(Yt(5.4), "middle", 0.4),
        face="rear",
        rot=20 * i,
    )
P.place(
    "case_screw",
    "end_screw_left",
    XL + 4.0,
    pic(155.3, "LEFT", "middle", 0.8),
    Z(pic(69.1, "LEFT", "middle over the plates' lower edge", 0.8)),
    face="left",
    rot=30,
)
P.place(
    "case_screw",
    "end_screw_right",
    XR - 4.0,
    pic(155.1, "RIGHT", "middle", 0.8),
    Z(pic(69.4, "RIGHT", "middle over the plates' lower edge", 0.8)),
    face="right",
    rot=60,
)
for i, X in enumerate((32.5, 90.4, 148.4), 1):
    P.place(
        "socket_screw",
        f"socket_screw_{i}",
        rear(250 - X, "middle", 0.4),
        WR + 4.0,
        rear(Yt(53.0), "middle", 0.4),
        face="rear",
        rot=(35 * i) % 90,
    )
P.place(
    "socket_screw",
    "socket_screw_front",
    front(47.9, "middle", 0.4),
    WF - 4.0,
    front(Yt(37.5), "middle", 0.4),
    face="front",
    rot=15,
)
for i, (X, y) in enumerate(((53.0, 5.3), (52.5, 25.3)), 1):
    P.place(
        "rocker_screw",
        f"rocker_screw_{i}",
        rear(250 - X, "middle", 0.4),
        WR + 4.0,
        rear(Yt(y), "middle", 0.4),
        face="rear",
        rot=40 * i,
    )
P.part(
    "plate_screw",
    "Black screw of the fader plate",
    "screw",
    dict(dia=pic(5.2, "MAKER+B_TOP", "head from above", 0.3), h=est(7.0, "the thread is hidden", 2)),
    dims=dict(cross_w=pic(2.8, "A_TOP", "cross", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        c="photo",
        src="MAKER+B_TOP",
        tol=0.5,
        base="tip of the thread",
        solids=[dict(rz=[[0, 0], [1.2, 0], [1.45, 0.4], [1.45, 5.5], [2.6, 5.7], [2.6, 6.5], [2.0, 6.9], [0, 7.0]])]
        + CROSS(2.8, 0.8, 7.0, 1.1),
    ),
    material="steel, black",
    colour="#17171a",
    finish="satin black, cross recess",
    detail=["The head stands almost level in the plate."],
    refs=[
        ("MAKER", "four heads"),
        ("B_TOP", "the same on a real unit"),
        ("A_TOP", "bare metal in the cross of a used one"),
        ("M8", "the screws to take out"),
    ],
    build=["Turn the head, cut the cross."],
    unknown=["length"],
)
for i, (x, y) in enumerate(SCR, 1):
    P.place(
        "plate_screw",
        f"plate_screw_{i}",
        pic(x, "MAKER+A_TOP+B_TOP", "middle, three pictures", 0.5),
        pic(y, "MAKER+A_TOP+B_TOP", "middle; the drawing has the rear pair 2 mm further forward", 0.8),
        H + UP - 6.6,
        face="top",
        rot=[12, 40, 63, 25][i - 1],
    )
P.part(
    "qc_sticker",
    "Round white sticker QC ACC",
    "label",
    dict(dia=pic(18.5, "V_BOTTOM", "from below", 0.5), h=est(0.1, "paper", 0.05)),
    look=dict(type="label"),
    profile=dict(kind="solids", c="photo", src="V_BOTTOM", tol=0.5, base="the steel bottom", solids=[dict(cyl=[18.5, 0.1])]),
    material="paper",
    colour="#eeeeec",
    finish="white paper with two short words and a thin black line figure",
    detail=["Seen on the VCA unit; whether the standard unit had it is not known."],
    refs=[("V_BOTTOM", "the only picture from below")],
    build=["Thin disc."],
)
P.place(
    "qc_sticker", "qc_sticker", pic(42.3, "V_BOTTOM", "middle", 0.8), pic(54.2, "V_BOTTOM", "middle", 0.8), FOOT, face="bottom"
)

# ---- knobs -------------------------------------------------------------------------------------------------------------------
SIL, BLK = "#c9cacd", "#1a1a1c"
KH = 18.2
CUTS = [
    dict(
        cyl=[1.9, 9.0],
        at=[R2(5.55 * math.sin(math.radians(a))), R2(-5.55 * math.cos(math.radians(a))), 9.7],
        cut=True,
        colour=SIL,
    )
    for a in range(15, 360, 30)
]
KNOB = (
    [
        dict(
            rz=[[0, 6.8], [6.05, 6.8], [6.05, 7.5], [5.4, 9.4], [5.15, 11.0], [4.95, 17.0], [4.75, 17.7], [4.2, KH], [0, KH]],
            colour=SIL,
            metal=True,
        )
    ]
    + CUTS
    + [
        dict(xy=[[-1.7, -4.0], [1.7, -4.0], [0.25, -5.75], [-0.25, -5.75]], h=2.6, at=[0, 0, 15.4], colour=SIL, metal=True),
        dict(box=[0.32, 2.7, 0.12], at=[0, -2.3, KH - 0.06], colour="#55555a"),
        dict(rz=[[0, 0], [5.6, 0], [5.6, 2.6], [6.9, 2.8], [7.0, 3.1], [7.0, 5.2], [6.3, 6.8], [0, 6.8]], colour=BLK),
    ]
)
P.part(
    "knob",
    "Pot knob: silver fluted cap on a black two-step collar",
    "knob",
    dict(
        dia=T["F890"].w,
        h=pic(
            KH,
            "LEFT+RIGHT+REAR+C_REAR1",
            "flat top over the black panel: 17.0 to 19.3 on twelve knobs of three units, they are pushed on by hand",
            1.2,
        ),
        top_dia=pic(9.7, "LEFT+C_REAR1", "over the ridges at the top", 0.4),
    ),
    dims=dict(
        opening_dia=est(9.0, "hole in the black panel, hidden under the knob", 2),
        cap_h=pic(11.4, "LEFT+C_REAR1", "silver cap: 11.3, 11.4 and 11.7 on three photos", 0.5),
        flare_dia=pic(12.1, "C_REAR1+V_SW", "foot of the silver cap", 0.5),
        collar_h=pic(6.8, "LEFT+REAR+C_REAR1", "black collar", 0.6),
        collar_dia=T["F890"].w,
        neck_dia=pic(11.2, "C_REAR1+REAR", "lower step of the collar", 0.5),
        neck_h=pic(2.7, "C_REAR1+REAR", "lower step", 0.5),
        flutes=pic(12, "V_KEYS+B_KNOBS", "counted over half the round", 2),
        nose_out=pic(0.8, "B_KNOBS+MAKER", "pointed nose at the top edge", 0.3),
        line_l=pic(2.7, "V_KEYS+MAKER", "fine engraved line", 0.5),
    ),
    look=dict(type="knob", style="pointer", cap_color=SIL, body_color=BLK, line_color="#55555a"),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_REAR1+LEFT+REAR",
        tol=0.6,
        base="face of the black panel; the nose points to the rear at rotation 0",
        solids=KNOB,
    ),
    material="cap: plastic with a silver metal-look coat; collar: black rubber",
    colour=SIL,
    finish="satin silver, bright edges; collar matt black",
    detail=[
        "Twelve flutes with round lower ends run up the wall and give the top a wavy edge.",
        "One ridge ends in a small pointed nose at the top: the pointer. A fine dark line is engraved on the flat top toward it.",
        "Below the flutes the cap flares to a smooth foot.",
        "Black collar: short slope, a band of 14 mm, then a narrower neck down to the panel.",
        "RCV and SEND have the same knob; it stands on the black panel in a hole of 15 mm in the fader plate.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=top(300, "marks from 210 to 150 degrees", 6)),
    mount="push fit on the shaft of the pot",
    refs=[
        ("C_REAR1", "side outline close up"),
        ("V_KEYS", "top, flutes and engraved line close up"),
        ("V_SW", "flutes and flare"),
        ("LEFT", "height from the side"),
        ("MAKER", "from above"),
        ("TOP", "base ring of 14 mm"),
        ("V_BAG", "a loose knob from below"),
    ],
    build=["Turn the cap and the collar.", "Cut twelve round flutes, add the nose and the line.", "Turn the whole knob about z."],
    unknown=["shaft bore"],
)
P.part(
    "pot_tab",
    "Bright tab of the pot in its small hole",
    "other",
    dict(
        w=pic(2.4, "MAKER", "half-moon seen in the hole", 0.4),
        d=pic(1.3, "MAKER", "", 0.3),
        h=est(0.8, "only its face is seen", 0.5),
    ),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="MAKER",
        tol=0.4,
        base="1.4 under the face of the black panel",
        solids=[dict(xy=[[-1.2, 0], [1.2, 0]] + arc(0, 0, 1.2, 15, 165, 8), h=0.8)],
    ),
    material="zinc-plated steel",
    colour="#b9babd",
    finish="dull zinc",
    detail=["Shows as a bright half-moon under every knob of the black panel."],
    refs=[("MAKER", "under all fourteen knobs"), ("TOP", "the small circles"), ("V_TOP", "the same on a real unit")],
    build=["Small half-moon in the 3 mm hole."],
)
MM, EQ = dict(ends=["MIN", "MAX"], ticks=11, r_mm=8.5), lambda lo: dict(ends=[lo, "+12dB"], ticks=11, centre_mark=True, r_mm=8.5)
LR = dict(ends=["L", "R"], ticks=11, centre_mark=True, r_mm=8.5)


def knob(id, x, y, sec, nm, lab, sc, det=False, ref="p.5"):
    P.put(
        "knob",
        id,
        (top(x, "middle of the base ring", 0.15), top(y, "middle of the base ring", 0.15)),
        sec,
        nm,
        label=lab,
        scale=sc,
        detent=det,
        manual_ref=ref,
    )
    if (x, y) in POTS:
        P.place("pot_tab", id + ".tab", top(x), top(y + 7.6), H - 1.4)


for x, s, sec, lo in ((44.0, "mic", "main mic", "-12dB"), (102.0, "pgm1", "pgm 1", "-24dB"), (160.0, "pgm2", "pgm 2", "-24dB")):
    n = dict(mic="Main mic", pgm1="PGM 1", pgm2="PGM 2")[s]
    knob(
        s + (".level" if s == "mic" else ".trim"),
        x,
        21.0,
        sec,
        n + (" level" if s == "mic" else " trim"),
        "LEVEL" if s == "mic" else "TRIM",
        MM,
    )
    knob(s + ".hi", x, 39.0, sec, n + " EQ high", "HI", EQ("-12dB"), True)
    knob(s + ".low", x, 57.0, sec, n + " EQ low", "LOW", EQ(lo), True)
    knob(
        s + (".pan" if s == "mic" else ".bal"),
        x,
        75.0,
        sec,
        n + (" pan" if s == "mic" else " balance"),
        "PAN" if s == "mic" else "BAL",
        LR,
        True,
    )
knob("master.level", 218.0, 31.0, "master", "Master level", "LEVEL", MM)
knob(
    "master.cf_curve",
    218.0,
    66.0,
    "master",
    "Crossfader curve",
    "C.F. CURVE",
    dict(ticks=3, r_mm=8.5, note="marks at 210, 0 and 150 degrees only"),
)
knob("effect.rcv", 31.0, 134.0, "effect", "Effect return level", "RCV", dict(ends=["MIN", "MAX"], ticks=11, r_mm=9.5))
knob("effect.send", 31.0, 159.0, "effect", "Effect send level", "SEND", dict(ends=["MIN", "MAX"], ticks=11, r_mm=9.5))

# ---- levers, keys, light ------------------------------------------------------------------------------------------------------
LV = "#d2d3d5"


def lean(deg, ax="x"):
    s_, c_ = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    return [R2(s_), 0, R2(c_)] if ax == "x" else [0, R2(s_), R2(c_)]


P.part(
    "input_lever",
    "Input switch lever: long metal sleeve on a toggle switch",
    "switch",
    dict(
        dia=pic(4.3, "C_LEV+C_MON", "sleeve: 19 pixels at 4.4 per mm", 0.3),
        h=pic(19.2, "C_LEV+C_MON+C_FRONT", "top over the black panel: 17.0 over the fader plate by three photos", 0.9),
    ),
    dims=dict(
        opening_dia=T["F11"].w,
        sleeve_from=pic(2.6, "B_KNOBS+V_SW", "lower end of the sleeve over the black panel", 0.8),
        nut_af=pic(7.0, "V_SW+C_LEV", "nut across the flats", 0.5),
        bush_dia=pic(4.9, "V_SW+B_KNOBS", "threaded bush", 0.5),
        lean_deg=pic(4.5, "C_LEV+C_MON", "to its side; the tip stands 1.2 to 1.4 beside the middle", 3),
    ),
    look=dict(type="switch", style="toggle", cap_color=LV),
    profile=dict(
        kind="solids",
        c="photo",
        src="V_SW+C_LEV+C_MON",
        tol=0.6,
        base="face of the black panel in the hole of the fader plate; the lever leans to the left (PHONO of PGM 1)",
        solids=[
            dict(xy=hexagon(7.0, 30), holes=[circle(0, 0, 4.7, 24)], h=1.7, colour="#cdbf9c", metal=True),
            dict(rz=[[1.7, -2], [2.45, -2], [2.45, 2.3], [2.1, 2.5], [1.7, 2.5], [1.7, -2]], colour="#cdbf9c", metal=True),
            dict(rz=[[0, -1.5], [1.3, -1.5], [1.35, 3.0], [0, 3.0]], colour="#26262a"),
            dict(
                rz=[[0, 2.9], [1.85, 2.9], [2.05, 3.6], [2.15, 18.8], [1.95, 19.2], [0, 19.2]],
                at=[0, 0, 0],
                axis=lean(-4.5),
                colour=LV,
                metal=True,
            ),
        ],
    ),
    material="sleeve: turned aluminium or plated metal; nut: nickel-plated brass",
    colour=LV,
    finish="satin silver sleeve with a flat top, pale gold-tinted nut",
    detail=[
        "The sleeve is pushed on a thin toggle and falls off easily: on three of the used units one is missing and the thin stub shows.",
        "The nut and the bush sit in a black hole of 12.5 mm in the fader plate, on the black panel.",
        "On unit G3C052049 the sleeves carry black shrink tube (an owner's change).",
    ],
    motion=dict(kind="tilt", positions=2, axis="left and right", max_deg=pic(4.5, "C_LEV+C_MON", "to each side", 3)),
    refs=[
        ("C_LEV", "both levers from the front left"),
        ("C_MON", "both levers from the front right"),
        ("V_SW", "sleeve, nut and hole close up"),
        ("V_BAG", "a loose sleeve"),
        ("M9", "the switch IS-05PZ and how it is changed"),
        ("MAKER", "from above"),
    ],
    build=["Nut and bush in the hole, thin stub.", "Lean the sleeve by 4.5 degrees.", "Flips left and right."],
)
P.put(
    "input_lever",
    "pgm1.input",
    T["F11"],
    "pgm 1",
    "PGM 1 input: phono 1 / line 1",
    type="switch",
    label="PHONO 1",
    sublabel="LINE 1",
    positions=["PHONO 1", "LINE 1"],
    manual_ref="p.5, p.9",
)
P.put(
    "input_lever",
    "pgm2.input",
    T["F12"],
    "pgm 2",
    "PGM 2 input: line 2 / phono 2",
    type="switch",
    label="LINE 2",
    sublabel="PHONO 2",
    positions=["LINE 2", "PHONO 2"],
    manual_ref="p.5, p.9",
)
P.part(
    "rev_lever",
    "Crossfader reverse lever",
    "switch",
    dict(
        dia=pic(4.7, "C_LEV+C_MON", "18 pixels at 3.85 per mm; the drawing has 5.5", 0.4),
        h=pic(15.0, "C_LEV+C_MON+B_KNOBS+V_SW", "top over the black panel: 13.3 to 17.6 on five photos", 1.6),
    ),
    dims=dict(opening_w=T["F490"].w, opening_d=T["F490"].h, lean_deg=pic(7, "C_LEV+C_MON", "to the rear at NORMAL", 4)),
    look=dict(type="switch", style="toggle", cap_color=LV),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_LEV+C_MON",
        tol=0.8,
        base="face of the black panel; the lever leans to the rear (NORMAL)",
        solids=[
            dict(
                rz=[[0, -3], [2.3, -3], [2.35, 14.5], [2.15, 15.0], [0, 15.1]],
                at=[0, -0.6, 0],
                axis=[0, -0.122, 0.9925],
                colour=LV,
                metal=True,
            ),
            dict(box=[6.2, 9.7, 0.3], at=[0, 0, -3.2], r=3.0, colour="#0a0a0b"),
        ],
    ),
    material="turned metal",
    colour=LV,
    finish="bright satin, flat end",
    detail=["Plain round rod out of a dark slot, no nut in sight."],
    motion=dict(kind="tilt", positions=2, axis="front and rear", max_deg=pic(7, "C_LEV", "to each side", 4)),
    refs=[
        ("C_LEV", "from the front left"),
        ("C_MON", "from the front right"),
        ("B_KNOBS", "close up from behind"),
        ("MAKER", "from above"),
        ("TOP", "slot"),
    ],
    build=["Rod leaning to the rear, dark ground 3 mm below."],
)
P.put(
    "rev_lever",
    "mixer.cf_reverse",
    T["F490"],
    "crossfader",
    "Crossfader reverse: normal / reverse",
    type="switch",
    label="C.F. REV",
    positions=["NORMAL", "REVERSE"],
    manual_ref="p.5",
)
P.part(
    "select_lever",
    "Monitor select lever, short",
    "switch",
    dict(
        dia=pic(5.0, "C_MON", "23 pixels at 4.64 per mm; the drawing has 5.5", 0.4),
        h=pic(7.4, "C_FRONT+C_MON", "top over the black panel: 5.3 over the fader plate by two photos", 0.8),
    ),
    dims=dict(opening_w=T["F200"].w, opening_d=T["F200"].h, lean_deg=est(7, "the tip stands over the MASTER end of the slot", 5)),
    look=dict(type="switch", style="toggle", cap_color="#dddee0"),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_MON+C_FRONT",
        tol=0.8,
        base="face of the black panel; the lever leans to the rear (MASTER)",
        solids=[
            dict(
                rz=[[0, -1.5], [2.45, -1.5], [2.5, 7.0], [2.3, 7.35], [0, 7.4]],
                at=[0, -0.9, 0],
                axis=[0, -0.122, 0.9925],
                colour="#dddee0",
                metal=True,
            ),
            dict(box=[6.2, 9.7, 0.3], at=[0, 0, -1.8], r=3.0, colour="#0a0a0b"),
        ],
    ),
    material="metal or clear-coated plastic (not decided)",
    colour="#dddee0",
    finish="bright satin, on some units milky",
    detail=["Same slot as C.F. REV, but the lever stands out only 5 mm."],
    motion=dict(kind="tilt", positions=2, axis="front and rear", max_deg=est(7, "like the reverse lever", 5)),
    refs=[
        ("C_MON", "from the front right"),
        ("A_MID", "close up from above"),
        ("B_ANG", "from the right"),
        ("MAKER", "from above"),
        ("TOP", "slot; the real one lies 2 mm further forward"),
    ],
    build=["Short rod in the dark slot."],
)
P.put(
    "select_lever",
    "monitor.select",
    (T["F200"].x, pic(SELY, "MAKER", "middle of the slot, on the picture 156.7 to 166.6", 0.4)),
    "monitor",
    "Monitor select: master / cue",
    type="switch",
    label="SELECT",
    positions=["MASTER", "CUE"],
    plate_rise=UPf,
    manual_ref="p.5",
)
P.part(
    "send_key",
    "Latching key of the effect send",
    "button",
    dict(
        w=T["F68"].w,
        d=T["F68"].h,
        h=pic(5.7, "LEFT", "top over the black panel when it is out (OFF): 3.6 over the fader plate", 0.6),
    ),
    dims=dict(
        opening_w=T["F21"].w,
        opening_d=T["F21"].h,
        top_w=pic(11.2, "V_KEYS+C_LEV", "flat top", 0.4),
        top_d=pic(6.0, "V_KEYS+C_LEV", "flat top", 0.4),
    ),
    look=dict(type="button", style="latching", cap_color="#161618"),
    profile=dict(
        kind="solids",
        c="photo",
        src="V_KEYS+C_LEV+LEFT",
        tol=0.4,
        base="face of the black panel",
        solids=[dict(inset=[[0, -2], [0, 4.7], [0.35, 5.5], [0.7, 5.7]], w=12.0, d=7.0, r=0.4)],
    ),
    material="ABS",
    colour="#161618",
    finish="satin black, a bright line at the bevel",
    detail=["Bevelled edge all round, plain top.", "Down = ON, up = OFF, as the two small signs beside them show."],
    motion=dict(
        kind="press",
        axis="z",
        latching=True,
        travel_mm=est(2.5, "the two heights in the effect signs; one key down on photo V_FRONT", 1.0),
    ),
    refs=[
        ("V_KEYS", "close up"),
        ("C_LEV", "both keys"),
        ("LEFT", "height from the side"),
        ("TOP", "key and opening"),
        ("MAKER", "from above"),
    ],
    build=["Rounded block with a small bevel."],
)
P.put(
    "send_key",
    "effect.send_pgm1",
    T["F21"],
    "effect",
    "Effect send for PGM 1, on / off",
    label="SEND PGM 1",
    plate_rise=UPf,
    manual_ref="p.5",
)
P.put(
    "send_key",
    "effect.send_pgm2",
    T["F22"],
    "effect",
    "Effect send for PGM 2, on / off",
    label="SEND PGM 2",
    plate_rise=UPf,
    manual_ref="p.5",
)
P.part(
    "power_led",
    "Red power light, 3 mm",
    "led",
    dict(dia=top(3.0, "circle", 0.15), h=pic(1.4, "V_REAR+V_SW", "low dome", 0.4)),
    look=dict(type="lamp"),
    profile=dict(
        kind="revolve",
        c="photo",
        src="V_REAR+V_SW",
        tol=0.4,
        base="face of the black panel",
        rz=[[0, 0], [1.5, 0], [1.48, 0.35], [1.2, 0.95], [0.65, 1.3], [0, 1.4]],
    ),
    light=dict(colour="#ff2a1a", where="whole dome"),
    material="red clear epoxy",
    colour="#a3201f",
    finish="glossy, dark red when off",
    refs=[("V_SW", "close up"), ("V_REAR", "dome from behind"), ("MAKER", "from above"), ("TOP", "place")],
    build=["Small dome."],
)
P.put(
    "power_led",
    "master.power_light",
    (top(229.0, "middle", 0.15), top(16.0, "middle", 0.15)),
    "master",
    "Power light",
    label="POWER",
    light="#ff2a1a",
    manual_ref="p.5",
)

# ---- meter --------------------------------------------------------------------------------------------------------------------
MY = [R2(195.35 + 6.35 * i) for i in range(7)]
ML = ["+6", "+3", "0", "-3", "-6", "-10", "-20"]
P.part(
    "meter_led",
    "Lamp of the meter behind the black window",
    "led",
    dict(
        w=pic(1.65, "MAKER", "grey bar", 0.2),
        d=pic(3.6, "MAKER", "grey bar", 0.3),
        h=est(0.05, "only its light window is seen, level with the face", 0.05),
    ),
    look=dict(type="led", style="bar"),
    profile=dict(
        kind="solids",
        c="photo",
        src="MAKER",
        tol=0.3,
        base="face of the meter window",
        solids=[dict(box=[1.65, 3.6, 0.05], colour="#3f3f43")],
    ),
    light=dict(
        colour="#ff3b22",
        where="whole bar",
        note="colour of the lit lamps is not known: no picture shows the meter lit; red is an estimate",
    ),
    material="clear window in the black print",
    colour="#3f3f43",
    finish="dark grey when off",
    detail=["Two columns of seven, one per channel."],
    refs=[("MAKER", "all fourteen when off"), ("A_MID", "close up"), ("C_MID", "close up")],
    build=["Flat bar on the window."],
    unknown=["colour of the light"],
)
for s, x, nm in (("pgm1", 117.95, "Input meter PGM 1"), ("pgm2", 143.85, "Input meter PGM 2")):
    made = []
    for i, y in enumerate(MY):
        P.place(
            "meter_led",
            f"meter.{s}_light_{i + 1}",
            pic(x, "MAKER", "column", 0.2),
            pic(y, "MAKER", "light 1 is the rear one", 0.2),
            H + UP - 0.05,
            face="top",
        )
        made.append(f"meter.{s}_light_{i + 1}")
    P.control_of(
        made,
        f"meter.{s}",
        (pic(x, "MAKER", "", 0.2), pic(MY[3], "MAKER", "", 0.2)),
        "meter",
        nm,
        "led_meter",
        w=1.65,
        d=41.7,
        h=0.05,
        inside=True,
        z_base=plain(H + UP),
        base_z=UPf,
        leds=dict(
            count=7,
            pitch=6.35,
            y0=MY[0],
            columns=[x],
            colors=["#ff3b22"] * 7,
            shape="bar",
            labels=ML,
            note="colour of the lit lamps not known, red is an estimate",
        ),
        manual_ref="p.5",
    )

# ---- faders --------------------------------------------------------------------------------------------------------------------
CAPC, LINE = "#19191b", "#f2f2f0"
B0 = R2(UPf + 0.9)
up = lambda pts, h: [[R2(a), R2(b + h)] for a, b in pts]
NARROW = lambda o: up(
    [
        [-5.0 - o, 0],
        [5.0 + o, 0],
        [3.9 + o, 9.8],
        [3.4 + o, 11.0],
        [2.6 + o, 11.8 + o],
        [-2.6 - o, 11.8 + o],
        [-3.4 - o, 11.0],
        [-3.9 - o, 9.8],
    ],
    B0,
)
WIDE = lambda o: up(
    [[-10.0 - o, 0], [10.0 + o, 0], [9.5 + o, 11.2], [9.1 + o, 11.8 + o], [-9.1 - o, 11.8 + o], [-9.5 - o, 11.2]], B0
)
P.part(
    "fader_cap",
    "Fader cap (two input faders and the crossfader)",
    "fader_cap",
    dict(
        cap=dict(
            w=top(20.0, "long side", 0.2),
            d=top(10.0, "along the travel", 0.2),
            h=pic(14.8, "LEFT+RIGHT+FRONT", "top over the black panel: 91.0 less 76.1; 12.7 over the fader plate", 0.9),
            color=CAPC,
            finish="satin",
            line=True,
            line_color=LINE,
        )
    ),
    dims=dict(
        cap_height=pic(11.8, "LEFT+FRONT", "the cap itself", 0.7),
        foot_over_plate=pic(0.9, "LEFT+FRONT", "air under the cap", 0.3),
        top_d=pic(6.8, "FRONT", "top along the travel", 0.4),
        line_w=pic(0.9, "MAKER+C_MON", "white line", 0.15),
        lever_w=pic(7.6, "FRONT", "black lever under the cap, along the slot", 0.5),
        lever_t=est(1.4, "fits the 3 mm slot", 0.5),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT+LEFT+B_FRONT",
        tol=0.4,
        base="face of the black panel; long side along x, the slot runs along y",
        solids=[
            dict(pts=WIDE(0), d=12, within=[dict(pts=NARROW(0), d=26, turn=90)], round=0.35),
            dict(
                pts=up([[-0.45, 0.2], [0.45, 0.2], [0.45, 12.2], [-0.45, 12.2]], B0),
                d=26,
                turn=90,
                colour=LINE,
                within=[dict(pts=WIDE(0.06), d=14, within=[dict(pts=NARROW(0.06), d=26, turn=90)])],
            ),
            dict(box=[1.4, 7.6, R2(B0 + 2.5)], at=[0, 0, -1.5], colour="#0e0e0f"),
        ],
    ),
    material="ABS",
    colour=CAPC,
    finish="satin black, fine grain; white line",
    detail=[
        "Saddle with sloping long sides, rounded long top edges and nearly straight ends.",
        "One white line runs over the top and down both ends.",
        "The crossfader has the same cap, turned by 90 degrees. The brown cap with a yellow line on unit G3C052049 is a later replacement.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=top(45, "first to last scale line", 1.0)),
    mount="pushed on the black lever of the fader",
    refs=[
        ("MAKER", "all three from above"),
        ("B_FRONT", "channel caps from the front"),
        ("C_FRONT", "all caps from the front"),
        ("LEFT", "height from the side"),
        ("FRONT", "end outline (replaced cap of the same shape)"),
        ("TOP", "20 x 10"),
        ("M6", "the fader unit"),
    ],
    build=[
        "Take the body that both outlines share.",
        "Run the white line over the top and down both ends.",
        "Turn it by 90 degrees for the crossfader.",
    ],
    unknown=["inside of the cap"],
)
SC = dict(ticks=11, line_mm=0.3, color="#1c1c1e")
for s, x, a, b in (("pgm1", 91.0, 67.5, 103.4), ("pgm2", 171.0, 158.3, 194.3)):
    P.put(
        "fader_cap",
        f"{s}.fader",
        (top(x, "slot"), pic(208.0, "MAKER", "as on the maker picture, any place in the slot is right", 1)),
        "faders",
        f"PGM {s[-1]} level fader",
        label="LEVEL",
        slot=dict(x=x, y0=188.0, y1=240.0, w=3.0, r=1.5),
        scale=dict(x0=a, x1=b, y0=191.5, y1=236.5, numbers=[str(v) for v in range(10, -1, -1)], **SC),
        plate_rise=UPf,
        manual_ref="p.5",
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (top(131.0, "middle of the slot"), top(284.0, "slot")),
    "crossfader",
    "Crossfader",
    type="crossfader",
    orientation="horizontal",
    slot=dict(y=284.0, x0=105.0, x1=157.0, w=3.0, r=1.5),
    scale=dict(x0=108.5, x1=153.5, y0=271.4, y1=296.2, **SC),
    plate_rise=UPf,
    manual_ref="p.5, p.6",
)
MB = R2(UPf + 0.7)
SIDEM = lambda o: up(
    [
        [-6.6 - o, 0],
        [6.6 + o, 0],
        [6.5 + o, 0.8],
        [5.2 + o, 3.4],
        [4.35 + o, 11.6],
        [3.9 + o, 12.3 + o],
        [-3.9 - o, 12.3 + o],
        [-4.35 - o, 11.6],
        [-5.2 - o, 3.4],
        [-6.5 - o, 0.8],
    ],
    MB,
)
LONGM = lambda o: up(
    [
        [-8.0 - o, 0],
        [8.0 + o, 0],
        [7.9 + o, 2.0],
        [7.6 + o, 11.8],
        [7.2 + o, 12.3 + o],
        [-7.2 - o, 12.3 + o],
        [-7.6 - o, 11.8],
        [-7.9 - o, 2.0],
    ],
    MB,
)
P.part(
    "monitor_cap",
    "Slider cap of the monitor section, with a flared foot",
    "fader_cap",
    dict(
        cap=dict(
            w=top(16.0, "long side", 0.2),
            d=top(12.5, "along the travel, at the foot; 13.3 on the photo of the right end", 0.5),
            h=pic(15.1, "RIGHT", "top over the black panel: 92.0 and 91.0 less 76.1; 13 over the fader plate", 0.9),
            color=CAPC,
            finish="satin",
            line=True,
            line_color=LINE,
        )
    ),
    dims=dict(
        cap_height=pic(12.3, "RIGHT", "the cap itself", 0.7),
        foot_over_plate=pic(0.7, "RIGHT", "air under the cap", 0.4),
        top_d=pic(8.6, "RIGHT", "top along the travel", 0.4),
        flare_h=pic(3.4, "RIGHT+V_FRONT", "height of the flared foot", 0.5),
        line_w=pic(0.8, "MAKER+C_MON", "white line", 0.15),
    ),
    look=dict(type="channel_fader"),
    profile=dict(
        kind="solids",
        c="photo",
        src="RIGHT+C_MON+A_ANG",
        tol=0.5,
        base="face of the black panel; long side along x, the slot runs along y",
        solids=[
            dict(pts=LONGM(0), d=15, within=[dict(pts=SIDEM(0), d=22, turn=90)], round=0.3),
            dict(
                pts=up([[-0.4, 0.2], [0.4, 0.2], [0.4, 12.6], [-0.4, 12.6]], MB),
                d=22,
                turn=90,
                colour=LINE,
                within=[dict(pts=LONGM(0.06), d=16, within=[dict(pts=SIDEM(0.06), d=22, turn=90)])],
            ),
            dict(box=[1.4, 5.0, R2(MB + 2.5)], at=[0, 0, -1.5], colour="#0e0e0f"),
        ],
    ),
    material="ABS",
    colour=CAPC,
    finish="satin black, fine grain; white line",
    detail=[
        "Straight upper part with a foot that flares out at the front and the rear.",
        "White line over the top and down both ends.",
    ],
    motion=dict(kind="slide", axis="along the slot", travel_mm=top(20, "first to last scale line", 1.0)),
    mount="pushed on the lever of the slide pot",
    refs=[
        ("C_MON", "LEVEL cap close up"),
        ("A_ANG", "C.F. MONITOR cap close up"),
        ("RIGHT", "outline from the side"),
        ("V_FRONT", "both caps from the front"),
        ("MAKER", "both from above"),
        ("TOP", "16 x 12.5"),
    ],
    build=["Take the body that both outlines share, add the line.", "Turn it by 90 degrees for C.F. MONITOR."],
)
P.put(
    "monitor_cap",
    "monitor.level",
    (top(238.0, "slot"), pic(167.0, "MAKER", "as on the maker picture", 1)),
    "monitor",
    "Monitor level",
    label="LEVEL",
    slot=dict(x=238.0, y0=152.5, y1=178.5, w=3.0, r=1.5),
    scale=dict(x0=226.3, x1=249.4, y0=155.5, y1=175.5, ticks=9, line_mm=0.3, color="#1c1c1e", ends=["MAX", "MIN"]),
    plate_rise=UPf,
    manual_ref="p.5",
)
P.put(
    "monitor_cap",
    "monitor.cf_monitor",
    (pic(228.7, "MAKER", "as on the maker picture", 1), top(206.0, "slot")),
    "monitor",
    "Monitor crossfader PGM 1 / PGM 2",
    type="channel_fader",
    orientation="horizontal",
    label="C.F. MONITOR",
    slot=dict(y=206.0, x0=215.0, x1=241.0, w=3.0, r=1.5),
    scale=dict(x0=218.0, x1=238.0, y0=194.6, y1=217.4, ticks=9, line_mm=0.3, color="#1c1c1e", ends=["PGM 1", "PGM 2"]),
    plate_rise=UPf,
    manual_ref="p.5",
)

# ---- sockets (own x to the right as one looks at the wall, own y down) ------------------------------------------------------------
GOLD = "#cda04a"
P.part(
    "rca",
    "RCA socket, gold barrel, black insert",
    "socket",
    dict(
        dia=pic(8.3, "FRONT+REAR", "barrel: 7.8 to 8.7, nearer than the wall", 0.4),
        protrude=pic(9.5, "V_BOTTOM+V_REAR+C_REAR1", "end of the barrel over the plate: 10.9, 9.3 and 7.6 on three photos", 1.5),
    ),
    dims=dict(
        hole_dia=rear(11.4, "dark ring round it in the plate"),
        collar_dia=pic(9.6, "C_REAR1+C_REAR", "thicker root of the barrel", 0.4),
        pin_hole_dia=pic(3.3, "C_REAR1", "hole", 0.4),
        insert_dia=pic(5.6, "C_REAR1", "black insert", 0.4),
    ),
    look=dict(type="socket", style="rca", insert_color="#101011"),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_REAR1+V_BOTTOM",
        tol=0.5,
        base="face of the plate",
        solids=[
            dict(cyl=[11.4, 1.0], at=[0, 0, -1.4], colour="#0d0d0e"),
            dict(
                rz=[
                    [2.8, -0.4],
                    [4.8, -0.4],
                    [4.8, 1.3],
                    [4.15, 1.6],
                    [4.15, 9.0],
                    [3.75, 9.5],
                    [3.1, 9.5],
                    [2.8, 9.1],
                    [2.8, -0.4],
                ],
                colour=GOLD,
                metal=True,
            ),
            dict(rz=[[1.65, 0], [2.8, 0], [2.8, 8.7], [2.3, 8.7], [1.65, 7.9], [1.65, 0]], colour="#101011"),
            dict(cyl=[3.3, 0.3], at=[0, 0, 3], colour="#030303"),
        ],
    ),
    material="gold-plated brass, black plastic",
    colour=GOLD,
    finish="bright gold rim, brown-gold barrel",
    detail=[
        "Four sockets are one block, held by one screw in the middle.",
        "Every insert is black: left and right are not colour-coded.",
    ],
    refs=[
        ("C_REAR1", "close up from above"),
        ("C_REAR", "barrels from the side"),
        ("REAR", "all twelve"),
        ("A_ANG", "four at the front"),
        ("V_BOTTOM", "how far they stand out"),
    ],
    build=["Black disc in the hole, turned barrel, black insert."],
    standard="IEC 60603-14 (RCA / phono)",
)
for (x, z), id, nm, sec, lab, sub in zip(
    RCAR,
    (
        "out.1_right",
        "out.1_left",
        "out.2_right",
        "out.2_left",
        "in.line2_right",
        "in.line2_left",
        "in.phono2_right",
        "in.phono2_left",
        "in.line1_right",
        "in.line1_left",
        "in.phono1_right",
        "in.phono1_left",
    ),
    (
        "Line out 1, right",
        "Line out 1, left",
        "Line out 2, right",
        "Line out 2, left",
        "Line 2, right",
        "Line 2, left",
        "Phono 2, right",
        "Phono 2, left",
        "Line 1, right",
        "Line 1, left",
        "Phono 1, right",
        "Phono 1, left",
    ),
    ["line out"] * 4 + ["input pgm 2"] * 4 + ["input pgm 1"] * 4,
    ["R", "L"] * 6,
    ("1", "1", "2", "2", "LINE 2", "LINE 2", "PHONO 2", "PHONO 2", "LINE 1", "LINE 1", "PHONO 1", "PHONO 1"),
):
    P.put(
        "rca",
        id,
        (rear(x, "middle of its hole"), rear(z, "middle of its hole")),
        sec,
        nm,
        face="rear",
        face_y=WR,
        label=lab,
        sublabel=sub,
        manual_ref="p.7, p.10",
    )
for (x, z), id, nm, lab, sub in zip(
    RCAF,
    ("effect.send_left", "effect.send_right", "effect.rcv_left", "effect.rcv_right"),
    ("Effect send, left", "Effect send, right", "Effect return, left", "Effect return, right"),
    "LRLR",
    ("SEND", "SEND", "RCV", "RCV"),
):
    P.put(
        "rca",
        id,
        (front(x, "middle of its hole"), front(z, "middle of its hole")),
        "effect sockets",
        nm,
        face="front",
        face_y=WF,
        label=lab,
        sublabel=sub,
        manual_ref="p.7",
    )
P.part(
    "mic_jack",
    "1/4 in mic socket: black threaded nose with a bright mouth",
    "socket",
    dict(
        dia=pic(11.4, "REAR+C_REAR2", "black threaded nose", 0.5),
        protrude=pic(
            6.5,
            "V_REAR+C_REAR+V_BOTTOM",
            "mouth over the plate: 5.8 to 8.1 on two photos, less than 6 by the photo from below",
            1.3,
        ),
    ),
    dims=dict(mouth_dia=rear(9.1, "bright ring"), hole_dia=rear(6.8, "hole")),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_REAR2+REAR",
        tol=0.5,
        base="face of the plate",
        solids=[
            dict(rz=[[3.4, -1], [5.7, -1], [5.7, 4.6], [5.2, 5.2], [3.4, 5.2], [3.4, -1]], colour="#19191b"),
            dict(
                rz=[[3.4, 0], [4.55, 0], [4.55, 6.1], [4.2, 6.5], [3.6, 6.5], [3.4, 6.2], [3.4, 0]], colour="#d6d2c6", metal=True
            ),
            dict(cyl=[6.9, 0.3], at=[0, 0, 1.0], colour="#030303"),
        ],
    ),
    material="black plastic, nickel-plated mouth",
    colour="#19191b",
    finish="black turned thread, bright nickel ring",
    refs=[
        ("C_REAR2", "both close up"),
        ("C_REAR", "both from the side"),
        ("REAR", "square on"),
        ("V_REAR", "the same on a VCA unit"),
    ],
    build=["Black nose, bright ring, black inside."],
    standard="1/4 in (6.35 mm) jack",
)
P.part(
    "mic_nut",
    "Bright hexagon nut of the mic sockets",
    "other",
    dict(
        w=rear(16.5, "across the corners", 0.4), hgt=rear(14.3, "across the flats"), protrude=pic(1.8, "C_REAR2", "its edge", 0.5)
    ),
    dims=dict(bore=11.4),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+C_REAR2",
        tol=0.4,
        base="face of the plate; two corners left and right at rotation 0",
        solids=[dict(xy=hexagon(14.3), holes=[circle(0, 0, 11.45, 30)], h=1.8)],
    ),
    material="nickel-plated brass",
    colour="#d3cfc0",
    finish="bright nickel, thin bevel",
    detail=["Each nut stands at its own angle."],
    refs=[("REAR", "both nuts"), ("C_REAR2", "close up"), ("REAR_D", "drawn with 14 across the flats")],
    build=["Hexagon with a round hole."],
)
for (x, z), id, nm, lab, a in zip(
    MIC, ("mic.sub", "mic.main"), ("Sub mic input", "Main mic input"), ("SUB MIC", "MAIN MIC"), (14, 0)
):
    P.put("mic_jack", id, (rear(x, "middle"), rear(z, "middle")), "mic", nm, face="rear", face_y=WR, label=lab, manual_ref="p.7")
    P.place("mic_nut", id + ".nut", rear(x), WR, rear(z), face="rear", rot=a)
P.part(
    "phones_jack",
    "1/4 in phones socket, nickel",
    "socket",
    dict(dia=front(8.6, "nose", 0.4), protrude=pic(5.2, "A_ANG", "mouth over the plate", 1.0)),
    dims=dict(hole_dia=front(6.4, "hole")),
    look=dict(type="socket", style="jack_6.35"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT+A_ANG",
        tol=0.5,
        base="face of the plate",
        solids=[
            dict(
                rz=[[3.2, -1], [4.3, -1], [4.3, 4.7], [3.95, 5.2], [3.5, 5.2], [3.2, 4.8], [3.2, -1]],
                colour="#cfccc0",
                metal=True,
            ),
            dict(cyl=[6.5, 0.3], at=[0, 0, 0.5], colour="#030303"),
        ],
    ),
    material="nickel-plated brass",
    colour="#cfccc0",
    finish="bright nickel, threaded",
    refs=[("FRONT", "square on"), ("A_ANG", "at an angle"), ("FRONT_D", "place")],
    build=["Turned nose, black inside."],
    standard="1/4 in (6.35 mm) jack",
)
P.part(
    "phones_nut",
    "Washer and nut of the phones socket",
    "other",
    dict(dia=front(14.8, "washer", 0.3), protrude=pic(2.6, "A_ANG", "washer and nut together", 0.6)),
    dims=dict(washer_t=est(0.8, "thin edge on the photo at an angle", 0.3), nut_af=front(12.3, "across the flats", 0.5)),
    look=dict(type="nut"),
    profile=dict(
        kind="solids",
        c="photo",
        src="FRONT+A_ANG",
        tol=0.5,
        base="face of the plate",
        solids=[
            dict(xy=circle(0, 0, 14.8, 40), holes=[circle(0, 0, 8.7, 30)], h=0.8, metal=True),
            dict(xy=hexagon(12.3, 30), holes=[circle(0, 0, 8.7, 30)], h=1.8, at=[0, 0, 0.8], metal=True),
        ],
    ),
    material="nickel-plated brass",
    colour="#c9c6ba",
    finish="bright nickel",
    refs=[("FRONT", "square on"), ("A_ANG", "at an angle"), ("C_FRONT", "third unit")],
    build=["Round washer, hexagon nut on it."],
)
P.put(
    "phones_jack",
    "phones.output",
    (front(PHN[0], "middle"), front(PHN[1], "middle")),
    "phones",
    "Phones output",
    face="front",
    face_y=WF,
    label="PHONES",
    manual_ref="p.7",
)
P.place("phones_nut", "phones.nut", front(PHN[0]), WF, front(PHN[1]), face="front", rot=0)
RIDGE = [
    dict(cyl=[0.7, 13.6], at=[R2(4.72 * math.cos(math.radians(a))), R2(4.72 * math.sin(math.radians(a))), 0.9], cut=True)
    for a in range(0, 360, 12)
]
P.part(
    "ground_post",
    "Phono ground post, hollow, with long ridges",
    "terminal",
    dict(
        dia=rear(9.0, "from behind"),
        protrude=pic(
            15.5, "V_BOTTOM+V_REAR+C_REAR", "end over the plate: 16.7, 15.0 and 13.0 on three photos; it turns on a thread", 2.0
        ),
    ),
    dims=dict(
        ridges=pic(30, "C_REAR+C_REAR2", "about, counted over a third of the round", 5),
        tube_dia=pic(4.9, "C_REAR2", "inner tube in the end", 0.4),
        tube_hole_dia=pic(3.7, "C_REAR2", "its hole", 0.4),
        groove_dia=pic(7.0, "C_REAR2", "dark groove round it", 0.4),
    ),
    look=dict(type="terminal", style="knurled"),
    profile=dict(
        kind="solids",
        c="photo",
        src="C_REAR2+C_REAR+V_BOTTOM",
        tol=0.8,
        base="face of the plate",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [4.1, 0],
                    [4.5, 0.8],
                    [4.5, 14.8],
                    [4.0, 15.5],
                    [3.5, 15.5],
                    [3.5, 13.0],
                    [2.45, 13.0],
                    [2.45, 15.0],
                    [1.85, 15.0],
                    [1.85, 11.0],
                    [0, 11.0],
                ],
                colour="#a9a493",
                metal=True,
            )
        ]
        + RIDGE
        + [dict(cyl=[3.6, 0.2], at=[0, 0, 11.0], colour="#5d4a22")],
    ),
    material="nickel-plated brass",
    colour="#a9a493",
    finish="dull nickel with fine long ridges; bright turned end",
    detail=[
        "Long ridges along the whole cylinder.",
        "The end is hollow: outer ring, dark groove, thin inner tube with a brown brass ground.",
    ],
    refs=[
        ("C_REAR2", "end close up"),
        ("C_REAR", "ridges from the side"),
        ("REAR", "both"),
        ("V_BOTTOM", "how far they stand out"),
    ],
    build=["Turn the outline, cut thin ridges."],
)
for i, (x, z) in ((2, GND[0]), (1, GND[1])):
    P.put(
        "ground_post",
        f"ground.{i}",
        (rear(x, "middle", 0.4), rear(z, "middle", 0.4)),
        f"input pgm {i}",
        f"Phono ground {i}",
        face="rear",
        face_y=WR,
        label=f"GND {i}",
        manual_ref="p.7",
    )
P.part(
    "dc_socket",
    "DC power socket, black block",
    "socket",
    dict(
        w=rear(11.2, "block"),
        hgt=rear(9.0, "block"),
        protrude=pic(5.6, "V_BOTTOM", "over the plate: the photo from below shows it 2.7 behind the shell edge", 1.2),
    ),
    dims=dict(hole_dia=rear(6.2, "round hole"), pin_dia=rear(1.9, "bright pin", 0.4)),
    look=dict(type="socket", style="dc"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+V_REAR",
        tol=0.5,
        base="face of the plate",
        solids=[
            dict(box=[11.2, 9.0, 5.6], bevel=0.2, colour="#151517"),
            dict(cyl=[6.2, 5], at=[0.9, -0.1, 1.0], cut=True, colour="#050505"),
            dict(cyl=[1.9, 3.8], at=[0.9, -0.1, 1.0], colour="#d8d8d4", metal=True),
        ],
    ),
    material="black plastic",
    colour="#151517",
    finish="satin black, bright pin",
    refs=[
        ("REAR", "square on"),
        ("V_REAR", "the same on a VCA unit"),
        ("V_BOTTOM", "from below"),
        ("C_ADAPT", "the adaptor for it"),
    ],
    build=["Block with a round hole and a pin."],
)
P.put(
    "dc_socket",
    "power.dc",
    (rear(DCJ[0], "middle of the block"), rear(DCJ[1], "middle of the block")),
    "power",
    "DC 15 V input",
    face="rear",
    face_y=WR,
    label="DC 15V",
    manual_ref="p.7",
)
P.part(
    "power_rocker",
    "Power rocker switch, black",
    "switch",
    dict(
        w=rear(7.2, "opening"),
        hgt=rear(12.0, "opening"),
        protrude=est(2.0, "its upper edge catches light over the plate; no side view", 1.2),
    ),
    look=dict(type="switch", style="rocker", cap_color="#1b1b1e"),
    profile=dict(
        kind="solids",
        c="photo",
        src="REAR+C_REAR1",
        tol=0.6,
        base="face of the plate",
        solids=[
            dict(box=[7.0, 11.8, 2.5], at=[0, 0, -3.0], colour="#09090a"),
            dict(side=[[-5.6, -1], [5.6, -1], [5.6, 0.5], [0.6, 0.8], [-5.2, 2.0], [-5.6, 1.7]], w=6.6, colour="#1b1b1e"),
        ],
    ),
    material="black plastic",
    colour="#1b1b1e",
    finish="satin black, bright line on its upper edge",
    detail=["Plain rocker without signs, held by two screws above and below."],
    motion=dict(kind="rock", positions=2, axis="up and down"),
    refs=[("C_REAR1", "close up"), ("REAR", "square on"), ("V_REAR", "the same on a VCA unit")],
    build=["Tilted rocker in a black well."],
    unknown=["which side is on"],
)
P.put(
    "power_rocker",
    "power.switch",
    (rear(PWR[0], "middle"), rear(PWR[1], "middle")),
    "power",
    "Power switch",
    face="rear",
    face_y=WR,
    label="POWER",
    manual_ref="p.7",
)
MR = [
    dict(cyl=[1.5, 17], at=[R2(6.75 * math.cos(math.radians(a))), R2(6.75 * math.sin(math.radians(a))), 2.0], cut=True)
    for a in range(0, 360, 20)
]
P.part(
    "mic_knob",
    "Level knob of the sub mic at the rear: black, red pointer",
    "knob",
    dict(
        dia=pic(12.7, "LEFT+V_BOTTOM+REAR", "12.3, 12.8 and 13.2; the drawing has 14.0", 0.6),
        protrude=pic(
            21.3, "LEFT+V_BOTTOM", "end over the rear plate: 21.8 and 19.4; 320 overall depth in the manual gives 21.3", 1.5
        ),
    ),
    dims=dict(
        top_dia=pic(9.5, "V_REAR+C_REAR2", "flat end", 0.6),
        pointer_w=pic(1.1, "REAR+V_REAR", "red inlay", 0.2),
        pointer_l=pic(4.0, "REAR", "red inlay", 0.5),
    ),
    look=dict(type="knob", style="pointer", cap_color="#1c1c1e", body_color="#1c1c1e", line_color="#d9543f"),
    profile=dict(
        kind="solids",
        c="photo",
        src="LEFT+V_REAR+C_REAR2",
        tol=0.7,
        base="face of the rear plate",
        solids=[
            dict(
                rz=[[0, 0.8], [6.35, 0.8], [6.35, 1.8], [6.1, 17.5], [5.6, 19.6], [4.7, 21.0], [4.4, 21.3], [0, 21.3]],
                colour="#1c1c1e",
            )
        ]
        + MR
        + [dict(box=[1.1, 4.0, 0.25], at=[0, -2.6, 21.2], colour="#d9543f")],
    ),
    material="ABS",
    colour="#1c1c1e",
    finish="satin black, ribbed; red pointer",
    detail=[
        "Long ribs along the wall, rounded end, smooth flat face with a red bar that reaches the edge.",
        "A small round hole in the plate over it holds the tab of the pot.",
    ],
    motion=dict(kind="rotate", axis="out of the wall", range_deg=est(300, "usual pot", 20)),
    refs=[
        ("REAR", "square on"),
        ("C_REAR2", "close up"),
        ("V_REAR", "ribs and pointer"),
        ("LEFT", "outline from the side"),
        ("V_BOTTOM", "from below"),
    ],
    build=["Turn the body, cut the ribs, add the red bar."],
    unknown=["number of ribs (about 18)"],
)
P.put(
    "mic_knob",
    "mic.sub_level",
    (rear(LVL[0], "middle; hidden behind the knob, from the drawing", 0.5), rear(LVL[1], "middle", 0.5)),
    "mic",
    "Sub mic level",
    face="rear",
    face_y=WR,
    label="LEVEL",
    scale=dict(ends=["MIN", "MAX"]),
    manual_ref="p.7",
)

# ---- printing on the top ----------------------------------------------------------------------------------------------------------
WH, GR, BK, PG, DG = "#f0f0f0", "#77767c", "#1c1c1e", "#9b9ba0", "#6b6a70"
LETTERS = [q for q in FE if q["w"] < 6 and q["h"] < 4.2 and q["w"] > 0.1 and (q["fill"] or q["kind"] in ("shape", "rect"))]


def word(t, x0, y0, x1, y1, col=WH, low=False, src="TOP", **kw):
    """a word: box read on the maker picture; letters of the drawing in that box give the exact place when they agree within 0.9 mm"""
    if not low:
        x0, x1 = 131 + (x0 - 131) * 1.0066, 131 + (x1 - 131) * 1.0066
        y0, y1 = y0 + 0.4, y1 + 0.4  # the black panel lies lower than the plate: small shift of the flat picture
    q = [f for f in LETTERS if f["x0"] > x0 - 0.9 and f["x1"] < x1 + 0.9 and f["y0"] > y0 - 0.9 and f["y1"] < y1 + 0.9]
    b = [min(f["x0"] for f in q), min(f["y0"] for f in q), max(f["x1"] for f in q), max(f["y1"] for f in q)] if q else None
    ok = b and src == "TOP" and max(abs(p - r) for p, r in zip(b, (x0, y0, x1, y1))) < 0.9
    r = [R2(v) for v in (b if ok else (x0, y0, x1, y1))]
    STAT.append((t, bool(ok)))
    P.text(
        t,
        r,
        "TOP" if ok else "MAKER",
        color=col,
        font="bold sans (Helvetica Bold kind)",
        **(dict(level=UPf, plate="fader_plate") if low else dict(level=0.02, plate="top_panel")),
        **kw,
    )


STAT = []
LOWK = dict(level=UPf, plate="fader_plate")
UPK = dict(level=0.02, plate="top_panel")
for k in ("F48", "F47", "F49", "F50"):
    P.print("printed_fill", T[k].rect, "TOP", color=DG, what="grey bar behind the title", **UPK)
for k in ("F23", "F41", "F51", "F30"):
    P.print("printed_fill", T[k].rect, "TOP", color=PG, what="grey bar behind the title", **LOWK)
for k in ("F9", "F7", "F8", "F5", "F6"):
    P.print("printed_line", T[k].rect, "TOP", points=[[T[k].x, T[k].y0], [T[k].x, T[k].y1]], line_mm=0.4, color=GR, **UPK)
for x, y1 in ((58, 305), (131, 146), (204, 305)):
    P.print("printed_line", [x, 107, x, y1], "MAKER", points=[[x, 107], [x, y1]], line_mm=0.25, color="#6a6a6e", **LOWK)
P.print("printed_line", [60, 260, 202, 260], "TOP", points=[[60, 260], [202, 260]], line_mm=0.25, color="#8a8a8e", **LOWK)
for t, a, b in (("MAIN MIC", 35.0, 54.3), ("PGM 1", 94.9, 109.5), ("PGM 2", 152.6, 167.6), ("MASTER", 209.1, 226.4)):
    word(t, a, 5.3, b, 7.8)
for i, dx in enumerate((0, 57.7, 115.6)):
    word("LEVEL" if i == 0 else "TRIM", 18.8 + dx, 12.1, (29.9 if i == 0 else 27.1) + dx, 14.6)
    word("MIN", 33.5 + dx, 27.7, 38.9 + dx, 29.9)
    word("MAX", 50.4 + dx, 27.7, 56.9 + dx, 29.9)
    word("EQ", 18.8 + dx, 32.4, 23.7 + dx, 34.9)
    word("HI", 26.4 + dx, 35.7, 29.6 + dx, 37.9)
    word("LOW", 26.4 + dx, 57.9, 33.1 + dx, 60.1)
    word("-12dB", 30.1 + dx, 45.8, 38.8 + dx, 48.0)
    word("+12dB", 50.4 + dx, 45.8, 59.3 + dx, 48.0)
    word("-12dB" if i == 0 else "-24dB", 30.1 + dx, 63.9, 38.8 + dx, 66.1)
    word("+12dB", 50.4 + dx, 63.9, 59.3 + dx, 66.1)
    word("PAN" if i == 0 else "BAL", 18.8 + dx, 68.6, (26.0 if i == 0 else 25.6) + dx, 70.9)
    word("L", 37.1 + dx, 82.0, 38.8 + dx, 84.1)
    word("R", 50.4 + dx, 82.0, 52.4 + dx, 84.1)
    x = KX[i]
    P.print(
        "printed_path",
        [x - 18.0, 39, x - 12.2, 57],
        "TOP",
        points=[[x - 12.2, 39], [x - 18.0, 39], [x - 18.0, 57], [x - 12.2, 57]],
        line_mm=0.3,
        color=WH,
        what="bracket from HI to LOW",
        **UPK,
    )
word("C.F. REV", 123.8, 76.6, 138.4, 79.1)
word("NORMAL", 136.4, 82.5, 149.3, 84.7)
word("REVERSE", 136.4, 91.1, 150.4, 93.2)
word("POWER", 231.9, 14.3, 244.9, 16.6)
word("LEVEL", 191.9, 22.2, 203.1, 24.6)
word("MIN", 206.6, 37.6, 212.0, 39.8)
word("MAX", 223.6, 37.6, 230.1, 39.8)
word("C.F.", 191.9, 53.6, 198.4, 56.0)
word("CURVE", 191.9, 57.5, 203.9, 59.9)
AN = [210, 240, 270, 300, 330, 0, 30, 60, 90, 120, 150]
for x, y in POTS:
    P.print(
        "printed_ticks",
        [x - 8.5, y - 8.5, x + 8.5, y + 8.5],
        "TOP",
        centre=[x, y],
        r0=7.05,
        r1=8.5,
        marks=[
            [a, 0.55 if a == 0 and y in KY[1:] and x < 200 else 0.3] for a in (AN if (x, y) != (218.0, 66.0) else [210, 0, 150])
        ],
        color=WH,
        **UPK,
    )
for x, y in FXK:
    P.print(
        "printed_ticks",
        [x - 9.5, y - 9.5, x + 9.5, y + 9.5],
        "TOP",
        centre=[x, y],
        r0=7.6,
        r1=9.5,
        marks=[[a, 0.3] for a in AN],
        color=BK,
        **LOWK,
    )
curve = lambda pts, what: P.print(
    "printed_lines",
    [
        min(min(q[0], q[2]) for q in pts),
        min(min(q[1], q[3]) for q in pts),
        max(max(q[0], q[2]) for q in pts),
        max(max(q[1], q[3]) for q in pts),
    ],
    "MAKER",
    points=pts,
    line_mm=0.35,
    color=WH,
    what=what,
    **UPK,
)
curve([[213, 54.0, 223.2, 54.0], [213, 56.7, 216.6, 54.1], [219.6, 54.1, 223.2, 56.7]], "sign: middle curve")
curve(
    [[203.7, 76.3, 206.1, 76.3], [206.1, 76.3, 213.6, 79.1], [203.7, 79.1, 211.2, 76.3], [211.2, 76.3, 213.6, 76.3]],
    "sign: slow curve",
)
curve([[223.4, 76.3, 233.4, 76.3], [223.5, 79.1, 225.1, 76.3], [231.7, 76.3, 233.3, 79.1]], "sign: sharp curve")
for s in (-1, 1):
    a = arc(218, 66, 11.8, *((-128, -188) if s < 0 else (-52, 8)), 8)[:-1]
    tip = [R2(218 + s * 11.4), 68.4]
    P.print(
        "printed_path",
        [min(q[0] for q in a), min(q[1] for q in a), max(q[0] for q in a), max(q[1] for q in a)],
        "MAKER",
        points=a,
        line_mm=0.35,
        color=WH,
        what="curved arrow beside C.F. CURVE",
        **UPK,
    )
    P.print(
        "printed_icon",
        [tip[0] - 0.9, 65.4, tip[0] + 0.9, 68.4],
        "MAKER",
        icon="arrow head",
        outline=[[tip[0] - 0.9, 65.4], [tip[0] + 0.9, 65.4], tip],
        color=WH,
        **UPK,
    )
L = lambda t, *b, **k: word(t, *b, col=k.pop("col", BK), low=True, **k)
L("EFFECT", 22.2, 107.6, 39.6, 110.3)
L("PGM 1", 83.3, 107.6, 97.8, 110.3)
L("PGM 2", 163.1, 107.5, 178.0, 110.2)
L("MONITOR", 220.0, 127.4, 241.2, 130.1)
L("RCV", 9.0, 125.6, 16.1, 127.9)
L("SEND", 8.9, 150.5, 18.5, 152.9)
for d in (0, 24.9):
    L("MIN", 19.5, 141.5 + d, 24.9, 143.6 + d)
    L("MAX", 37.0, 141.5 + d, 43.3, 143.6 + d)
for d, n in ((0, 1), (18, 2)):
    L("SEND", 12.0, 181.6 + d, 20.2, 183.7 + d)
    L(f"PGM {n}", 12.0, 184.6 + d, 21.1, 186.7 + d)
P.print(
    "printed_path",
    [38.5, 184, 40.5, 202],
    "MAKER",
    points=[[38.5, 184], [40.5, 184], [40.5, 202], [38.5, 202]],
    line_mm=0.25,
    color=BK,
    what="bracket beside both send keys",
    **LOWK,
)
L("ON", 46.9, 190.0, 51.3, 192.0)
L("OFF", 46.9, 194.0, 52.9, 196.0)
P.print(
    "printed_icon",
    [42.6, 190.7, 45.8, 191.4],
    "MAKER",
    icon="key down",
    outline=[
        [42.6, 191.4],
        [42.6, 191.15],
        [43.4, 191.15],
        [43.7, 190.7],
        [44.7, 190.7],
        [45.0, 191.15],
        [45.8, 191.15],
        [45.8, 191.4],
    ],
    color=BK,
    **LOWK,
)
P.print(
    "printed_icon",
    [42.6, 194.2, 45.8, 195.9],
    "MAKER",
    icon="key up",
    outline=[
        [42.6, 195.9],
        [42.6, 195.65],
        [43.4, 195.65],
        [43.4, 194.2],
        [45.0, 194.2],
        [45.0, 195.65],
        [45.8, 195.65],
        [45.8, 195.9],
    ],
    color=BK,
    **LOWK,
)
L("PHONO 1", 67.3, 129.9, 80.4, 131.9)
L("LINE 1", 105.1, 136.4, 113.9, 138.4)
L("LINE 2", 147.3, 136.4, 156.4, 138.4)
L("PHONO 2", 180.6, 129.8, 194.0, 131.9)


def ring(cx, s):
    """s = 1: line from the left goes over the top; s = -1: mirror image"""
    m = lambda pts: [[R2(cx + s * (x - 91)), y] for x, y in pts]
    for q in (
        m([[67.3, 133.9], [82.75, 133.9]] + arc(91, 134, 8.25, 180, 343, 16)),
        m(arc(91, 134, 8.25, 164, 0, 16) + [[99.25, 133.9], [114.0, 133.9]]),
    ):
        P.print(
            "printed_path",
            [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
            "MAKER",
            points=q,
            line_mm=0.3,
            color=BK,
            what="line and half ring round the input switch",
            **LOWK,
        )


ring(91.0, 1)
ring(171.0, -1)
L("LEVEL", 84.8, 180.4, 96.8, 182.9)
L("LEVEL", 164.8, 180.4, 176.7, 182.9)
for i in range(11):
    y = 191.5 + 4.5 * i
    t = str(10 - i)
    w = 3.0 if i == 0 else 1.5
    L(t, 68.3 - (0.8 if i == 0 else 0), y - 2.8, 68.3 - (0.8 if i == 0 else 0) + w, y - 0.7)
    L(t, 191.9 - (0.8 if i == 0 else 0), y - 2.8, 191.9 - (0.8 if i == 0 else 0) + w, y - 0.7)
P.print(
    "printed_lines",
    [67.4, 191.4, 103.4, 236.6],
    "TOP",
    points=[q for i in range(11) for y in [191.5 + 4.5 * i] for q in ([67.4, y, 88.4, y], [93.4, y, 103.4, y])],
    line_mm=0.3,
    color=BK,
    what="scale of PGM 1",
    **LOWK,
)
P.print(
    "printed_lines",
    [158.4, 191.4, 194.4, 236.6],
    "TOP",
    points=[q for i in range(11) for y in [191.5 + 4.5 * i] for q in ([158.4, y, 168.4, y], [173.4, y, 194.4, y])],
    line_mm=0.3,
    color=BK,
    what="scale of PGM 2",
    **LOWK,
)
L("SELECT", 205.9, 144.8, 219.4, 147.3)
L("LEVEL", 232.1, 144.8, 243.2, 147.3)
L("MASTER", 206.6, 152.2, 219.0, 154.3)
L("CUE", 209.8, 169.1, 215.8, 171.2)
L("MAX", 251.4, 154.3, 257.9, 156.4)
L("MIN", 251.6, 174.4, 256.9, 176.4)
L("C.F. MONITOR", 215.9, 189.1, 239.9, 191.5)
L("PGM 1", 213.5, 219.5, 222.4, 221.5)
L("PGM 2", 233.6, 219.5, 242.6, 221.5)
P.print(
    "printed_lines",
    [226.3, 155.4, 249.5, 175.6],
    "TOP",
    points=[q for i in range(9) for y in [155.5 + 2.5 * i] for q in ([226.4, y, 235.3, y], [240.5, y, 249.5, y])],
    line_mm=0.25,
    color=BK,
    what="scale of the monitor level",
    **LOWK,
)
for pick, lw in (((0, 4, 8), 0.5), ((1, 2, 3, 5, 6, 7), 0.25)):
    P.print(
        "printed_lines",
        [217.9, 194.6, 238.1, 217.4],
        "MAKER",
        points=[q for i in pick for x in [218.0 + 2.5 * i] for q in ([x, 194.6, x, 203.4], [x, 208.6, x, 217.4])],
        line_mm=lw,
        color=BK,
        what="scale of C.F. MONITOR",
        **LOWK,
    )
for pick, lw in (((0, 5, 10), 0.5), ((1, 2, 3, 4, 6, 7, 8, 9), 0.3)):
    P.print(
        "printed_lines",
        [108.3, 271.4, 153.7, 296.2],
        "MAKER",
        points=[q for i in pick for x in [108.5 + 4.5 * i] for q in ([x, 271.4, x, 281.2], [x, 286.4, x, 296.2])],
        line_mm=lw,
        color=BK,
        what="scale of the crossfader",
        **LOWK,
    )
P.print(
    "printed_icon",
    [80.9, 281.0, 92.8, 287.0],
    "TOP",
    icon="arrow to PGM 1",
    outline=[[80.9, 284.0], [92.8, 281.0], [92.8, 287.0]],
    color=BK,
    **LOWK,
)
P.print(
    "printed_icon",
    [169.2, 281.0, 181.1, 287.0],
    "TOP",
    icon="arrow to PGM 2",
    outline=[[181.1, 284.0], [169.2, 281.0], [169.2, 287.0]],
    color=BK,
    **LOWK,
)
L("1", 89.6, 282.4, 91.6, 285.4, col="#d0d0d3", src="MAKER")
L("2", 170.0, 282.4, 172.4, 285.5, col="#d0d0d3", src="MAKER")
P.brand([63.0, 148.8, 127.6, 163.2], "MAKER", "maker logo, red", level=UPf)
P.brand([133.3, 152.4, 196.0, 163.0], "MAKER", "slogan and model name in outline letters", level=UPf)
M = lambda t, *b: P.text(t, [R2(v) for v in b], "MAKER", color=WH, font="bold sans", level=UPf, plate="meter_window")
M("INPUT LEVEL", 117.3, 171.8, 144.0, 174.9)
M("PGM-1", 113.6, 182.7, 122.2, 184.7)
M("PGM-2", 139.2, 182.7, 148.3, 184.7)
M("dB", 129.2, 236.6, 132.5, 238.7)
P.print(
    "printed_line",
    [130.8, 175.6, 130.8, 193.4],
    "MAKER",
    points=[[130.8, 175.6], [130.8, 193.4]],
    line_mm=0.4,
    color=WH,
    level=UPf,
    plate="meter_window",
)
for t, y, a, b in zip(
    ML, MY, (128.8, 128.8, 130.0, 128.8, 128.8, 128.3, 128.0), (132.8, 132.8, 131.8, 132.8, 132.8, 133.4, 133.8)
):
    M(t, a, y - 1.0, b, y + 1.0)
P.print(
    "printed_lines",
    [112.9, 195.1, 148.9, 233.7],
    "MAKER",
    points=[q for y in MY for q in ([112.9, y, 115.0, y], [120.9, y, 126.0, y], [135.8, y, 140.9, y], [146.8, y, 148.9, y])],
    line_mm=0.4,
    color=WH,
    level=UPf,
    plate="meter_window",
    what="lines between numbers and lamps",
)

# ---- printing on the rear and the front (X from the left as one looks at the wall, Y down from the top of the plate) ----------------
RW = "#e4e4e4"
_print, _brand = P.print, P.brand
SUNK = dict(rear=-WR, front=R2(WF - D))  # the printing lies on the recessed plates, not at the edge of the panel
P.print = lambda *a, **k: _print(*a, **dict(dict(level=SUNK[k["face"]]) if k.get("face") in SUNK else {}, **k))
P.brand = lambda *a, **k: _brand(*a, **dict(dict(level=SUNK[k["face"]]) if k.get("face") in SUNK else {}, **k))


def wall(face, t, X0, Y0, X1, Y1, **kw):
    r = [R2(250 - X1), Yt(Y1), R2(250 - X0), Yt(Y0)] if face == "rear" else [R2(12 + X0), Yt(Y1), R2(12 + X1), Yt(Y0)]
    P.print(
        "printed_text",
        r,
        dict(rear="REAR", front="FRONT")[face],
        face=face,
        text=t,
        size_mm=R2(Y1 - Y0),
        text_size=R2((Y1 - Y0) / 0.716),
        color=kw.pop("col", RW),
        font="bold sans",
        **kw,
    )


def rpath(pts, lw=0.35, closed=False, **kw):
    q = [[R2(250 - x), Yt(y)] for x, y in pts]
    q += q[:1] if closed else []
    P.print(
        "printed_path",
        [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)],
        "REAR",
        face="rear",
        points=q,
        line_mm=lw,
        color=RW,
        **kw,
    )


rbox = lambda X0, Y0, X1, Y1: [R2(250 - X1), Yt(Y1), R2(250 - X0), Yt(Y0)]
P.print("printed_frame", rbox(2.9, 10.0, 47.8, 18.0), "REAR", face="rear", line_mm=0.35, corner_r=1.5, color=RW)
wall("rear", "WARNING ; SHOCK HAZARD - DO NOT OPEN.", 4.5, 11.9, 46.3, 13.5)
wall("rear", "AVIS , RISQUE DE CHOC ELELCTRIQUE - NE PAS OUVRIR.", 4.5, 14.8, 46.3, 16.4)
P.print("printed_frame", rbox(2.9, 20.9, 47.8, 29.0), "REAR", face="rear", line_mm=0.35, corner_r=0, color=RW)
P.print("printed_fill", rbox(14.7, 21.0, 36.1, 24.6), "REAR", face="rear", color=RW, what="white field behind CAUTION")
for x in (14.7, 36.1):
    rpath([[x, 20.9], [x, 29.0]])
wall("rear", "CAUTION", 16.3, 21.7, 34.7, 24.0, col="#1d1d20")
wall("rear", "RISK OF ELECTRIC", 17.7, 25.3, 33.0, 26.5)
wall("rear", "SHOCK. DO NOT OPEN", 16.2, 27.1, 34.5, 28.3)
tri = lambda cx, inner: [[[R2(250 - x), Yt(y)] for x, y in q] for q in ([[cx, 21.4], [cx - 3.6, 28.3], [cx + 3.6, 28.3]], inner)]
for nm, cx, inner in (
    (
        "warning triangle with a lightning sign",
        8.7,
        [[8.4, 23.4], [9.4, 23.4], [8.9, 25.0], [9.6, 25.0], [8.2, 27.5], [8.4, 25.6], [7.7, 25.6]],
    ),
    ("warning triangle with an exclamation mark", 41.8, [[41.4, 23.3], [42.2, 23.3], [42.0, 26.0], [41.6, 26.0]]),
):
    P.print(
        "printed_icon",
        rbox(cx - 3.6, 21.4, cx + 3.6, 28.3),
        "REAR",
        face="rear",
        icon=nm,
        outlines=tri(cx, inner)[:1],
        cut_out=tri(cx, inner)[1],
        color=RW,
    )
for nm, r, o in (
    (
        "lightning sign, dark, on the white triangle",
        (7.7, 23.4, 9.6, 27.5),
        [[[8.4, 23.4], [9.4, 23.4], [8.9, 25.0], [9.6, 25.0], [8.2, 27.5], [8.4, 25.6], [7.7, 25.6]]],
    ),
    (
        "exclamation mark, dark, on the white triangle",
        (41.4, 23.3, 42.2, 27.4),
        [[[41.4, 23.3], [42.2, 23.3], [42.0, 26.0], [41.6, 26.0]], [[41.5, 26.7], [42.1, 26.7], [42.1, 27.4], [41.5, 27.4]]],
    ),
):
    P.print(
        "printed_icon",
        rbox(*r),
        "REAR",
        face="rear",
        icon=nm,
        outlines=[[[R2(250 - x), Yt(y)] for x, y in q] for q in o],
        color="#1d1d20",
    )
for t, a, b in (("LINE OUT", 24.7, 41.3), ("POWER", 53.7, 67.0), ("INPUT - PGM 2", 78.0, 103.3), ("INPUT - PGM 1", 136.1, 161.1)):
    wall("rear", t, a, 33.0, b, 35.5)
for q in (
    [[48.3, 36.9], [3.2, 36.9], [3.2, 71.9]],
    [[126.3, 36.9], [73.3, 36.9], [73.3, 71.9]],
    [[182.3, 36.9], [131.4, 36.9], [131.4, 71.9]],
    [[227.2, 10.0], [187.4, 10.0], [187.4, 71.9]],
    [[58.2, 15.0], [60.4, 15.0], [60.4, 30.9]],
    [[189.3, 49.9], [225.3, 49.9]],
):
    rpath(q)
wall("rear", "1", 16.5, 44.8, 17.5, 46.9)
wall("rear", "2", 16.3, 58.8, 17.7, 60.9)
for r_, l_ in ((24.9, 39.1), (82.8, 97.0), (140.8, 155.0)):
    wall("rear", "R", r_, 68.3, r_ + 1.9, 70.5)
    wall("rear", "L", l_, 68.3, l_ + 1.5, 70.5)
wall("rear", "DC 15V", 55.0, 53.9, 65.8, 56.1)
rpath([[53.0, 60.0], [55.2, 60.0]])
rpath([[55.9, 60.0], [60.2, 60.0]])
rpath([[62.4, 60.0], [65.7, 60.0]])
rpath([[66.5, 60.0], [68.7, 60.0]])
rpath([[67.6, 58.9], [67.6, 61.1]])
rpath(arc(60.4, 60.0, 2.1, -145, 145, 16), 0.35, what="ring of the plug sign, open to the left")
P.print(
    "printed_dots",
    rbox(59.4, 59.0, 61.4, 61.0),
    "REAR",
    face="rear",
    points=[[R2(250 - 60.4), Yt(60.0)]],
    dot_mm=2.0,
    color=RW,
    what="pin of the plug sign",
)
wall("rear", "LINE 2", 105.9, 44.3, 115.3, 46.5)
wall("rear", "PHONO 2", 105.9, 59.3, 119.5, 61.5)
wall("rear", "GND 2", 103.5, 69.8, 112.7, 72.0)
wall("rear", "LINE 1", 163.8, 44.3, 173.2, 46.5)
wall("rear", "PHONO 1", 163.8, 59.3, 177.3, 61.5)
wall("rear", "GND 1", 161.5, 69.8, 170.4, 72.0)
P.brand(rbox(65.5, 6.7, 127.4, 29.4), "REAR", "maker logo, slogan and model name", face="rear")
P.print("printed_frame", rbox(131.3, 10.0, 182.3, 29.0), "REAR", face="rear", line_mm=0.35, corner_r=0, color=RW)
P.brand(rbox(133.3, 11.5, 164.3, 14.4), "REAR", "maker name", face="rear")
rpath([[133.3, 16.0], [180.2, 16.0]])
wall("rear", "MADE IN CHINA UNDER LICENCE OF", 133.3, 17.5, 176.9, 19.3)
wall("rear", "VESTAX TOKYO, JAPAN", 133.3, 20.0, 162.0, 21.8, what="maker name; leave it out or use a neutral name")
wall("rear", "SERIAL NO.", 133.3, 25.1, 147.0, 26.9)
P.print(
    "printed_fill",
    rbox(148.1, 22.0, 182.0, 28.9),
    "REAR",
    face="rear",
    color="#e9e8e4",
    what="white serial number sticker: leave the number out",
)
wall("rear", "LEVEL", 189.3, 11.6, 200.4, 14.0)
wall("rear", "MIN", 194.7, 26.9, 199.9, 29.1)
wall("rear", "MAX", 211.6, 26.9, 218.0, 29.1)
wall("rear", "SUB MIC", 209.9, 38.8, 222.8, 41.1)
wall("rear", "MAIN MIC", 209.9, 58.7, 224.2, 61.0)
P.brand(rbox(223.3, 64.3, 232.8, 71.8), "REAR", "CE mark: leave blank", face="rear")
for t, *b in (
    ("EFFECT", 29.0, 18.6, 42.9, 21.0),
    ("SEND", 12.5, 28.8, 21.0, 31.0),
    ("RCV", 14.6, 43.7, 20.9, 45.9),
    ("L", 28.2, 52.5, 29.7, 54.6),
    ("R", 41.8, 52.5, 43.7, 54.6),
    ("PHONES", 187.8, 18.4, 202.9, 21.1),
):
    wall("front", t, *b)

# ---- checks, gaps, words -------------------------------------------------------------------------------------------------------------
P.check(
    "panel width in the drawing against the published width (scale taken from it; circles are round to 0.01 %)",
    T["F0"].w,
    262.0,
    "M11",
    0.5,
)
P.check("overall height: knob top over the desk against 103 of the VCA manual", 103.8, 103.0, "SPEC_VCA", 1.5)
P.check("the same against 106 of the manual of 2003", 103.8, 106.0, "M11", 2.5)
P.check(
    "overall depth: front edge of the panel to the end of the rear knob, photo of the left end, against 320 of the VCA manual",
    320.5,
    320.0,
    "SPEC_VCA",
    0.5,
)
P.check("case width: free fit over 27 photos against the drawn plate of 238 and two sheets of 1.2", 240.57, 240.4, "REAR_D", 0.5)
P.check(
    "height of the panel over the plates' lower edge: 27 photos of five units against the drawn plate of 74 with two sheets",
    76.06,
    76.6,
    "REAR_D",
    1.0,
)
P.gaps = [
    "The QC sticker (qc_sticker) has one reference only: a single picture of an underside was found online, of a VCA unit. Its place and even its presence may differ from unit to unit.",
    "Size: the listed 254 x 335 x 105 mm is wrong. The manual of 2003 says 262 x 106 x 370; the 370 fits no picture (panel 309, 320 over the rear knob) and is most likely a slip for 320, which the VCA manual gives.",
    "Bottom: the only picture from below shows a VCA unit (same case). Feet, screws and the sticker are taken from it.",
    "Inside: not measured. The service manuals of the VCA and DX versions and the service notes of the first model lie on a site that turns our tool away; the links are kept.",
    "Meter: no picture shows the lamps lit, their colour is not known (red is an estimate).",
    "Depth of the shell edge: the square end photos and the photos at an angle differ by up to 2 mm at the front edge; 302.8 is used (plus or minus 1).",
    "Knobs, lever sleeves and ground posts are pushed or screwed on by hand: heights differ by up to 2 mm between units and within one unit.",
    "How far the RCA and mic sockets stand out is known to 1.3 to 1.5 mm; the power rocker is an estimate.",
    "Openings of the black panel under the fader plate and the upper flanges of the shell are hidden: estimates.",
    "The manual draws an early state of the rear plate (other words, sockets up to 2 mm away, one screw 10 mm away), the monitor select slot 2 mm and the rear plate screws 2 mm away from the sold unit; the photos are used there.",
    "Unit G3C052049 (the square photos) has a bent front left corner, one broken socket, a brown crossfader cap and black sleeves on the input levers; these are not in the packet.",
    "Single spares: no shop with pictures of the knobs, caps or faders for this model was found.",
    "The model name, slogan and logos are blank zones.",
]
P.brief = dict(
    summary="Two-channel battle mixer of 2003: a black steel panel, 262 x 309 mm, that stands over a black steel case on all four sides and hangs in a coffin by four side slots; a raised brushed aluminium fader plate over its front two thirds; 16 silver fluted knobs on black collars, two long bright input levers, five black slider caps with white lines, a black meter window with two columns of seven lamps.",
    start_from="RANE TTM 57SL packet: same kind of case, overhang and raised lower plate.",
    new_shapes=[
        "Rear and front printing lies on the recessed plates: rear plate face at y 10.3, front plate face at y 300.4 (rear edge of the panel is y 0, front edge y 309). It does not lie at the panel edge.",
        "Silver fluted knob with a pointed nose and flared foot on a black two-step collar.",
        "Long metal sleeve on a toggle switch, with its nut in a black round hole.",
        "Slider cap with a flared foot.",
        "Hollow ground post with long ridges.",
        "Shell of one folded sheet whose edge stands in front of the front and rear plates like a frame.",
        "Brushed plate with two wide side notches over the hanging slots.",
    ],
)
P.play = [
    "INPUT levers: PHONO or LINE for each channel.",
    "TRIM, EQ HI, LOW and BAL per channel; the mic has LEVEL, HI, LOW and PAN; SUB MIC has its level knob at the rear.",
    "LEVEL faders and crossfader mix both channels; C.F. REV swaps the sides of the crossfader; C.F. CURVE sets it from slow to sharp.",
    "SEND PGM 1 / 2 latch a channel to the effect sockets at the front; SEND and RCV set their levels.",
    "MONITOR SELECT: MASTER or CUE; C.F. MONITOR fades the cue between PGM 1 and PGM 2; LEVEL sets the phones.",
    "The two rows of lamps show the input level of each channel.",
]
if os.path.exists(f"{RAW}/work/flat.json"):
    P.flat_file("MAKER", "work/flat.json", note="maker picture from straight above, standard version")
for k, f in (
    ("C_FRONT", "c-front"),
    ("C_REAR", "c-rear"),
    ("A_ANG", "a-ang"),
    ("B_KNOBS", "b-knobs"),
    ("C_LEV", "c-lev"),
    ("B_TOP", "b-top"),
    ("A_TOP", "a-top"),
):
    if os.path.exists(f"{RAW}/work/cam-{f}.json"):
        P.camera_file(k, f"work/cam-{f}.json")
if __name__ == "__main__":
    print("words placed by the drawing:", sum(v for _, v in STAT), "by the maker picture:", [t for t, v in STAT if not v])
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
