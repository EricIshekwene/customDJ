"""Native Instruments Traktor Kontrol Z2 packet. Run it from the packet folder:
     /home/user/envs/measure/bin/python tools/packet.py
Unit frame: x right, y toward the player from the rear edge of the case, z above the desk; h counts from the plate a piece stands on.
Places come from 18 solved close-up photos (work/cams-hi1.json) and from the maker's straight render, both brought into this frame;
rear and front walls come from the manual's own pictures of them (3.4226 px per mm), checked on the solved photos of both walls.
"""

import os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "native-instruments-traktor-kontrol-z2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
B = "bonedo_Native_Instruments_Traktor_Kontrol_Z2_"
MAN = "manual/traktor_kontrol_z2_manual_english.pdf"
P.source(
    "SPEC",
    "page/long-mcquade_Traktor-Kontrol-Z2-DJ-Mixer-and-Controller.html",
    title="Long & McQuade shop page: size and weight (272 x 388 x 109 mm, 11.2 lbs)",
    kind="page",
)
P.source(
    "SPEC2",
    "page/co_native-instruments-traktor-kontrol-z2-dj-mixer-controller.html",
    title="The DJ Shop page: size and weight (the same numbers)",
    kind="page",
)
P.source("FRONT_D", MAN, page=37, title="Manual p.37: picture of the front panel", tag="drw", tol=0.3)
P.source("REAR_D", MAN, page=32, title="Manual p.32: picture of the rear panel", tag="drw", tol=0.3)
P.source("TOP_D", MAN, page=28, title="Manual p.28: picture of the top panel")
P.source("M_PLATE", MAN, page=9, title="Manual p.9: legend and first picture")
P.source("M38", MAN, page=38, title="Manual p.38: front switches, close")
P.source("M41", MAN, page=41, title="Manual p.41: loop display and knobs, close")
P.source("M52", MAN, page=52, title="Manual p.52: macro effect strip, close")
for key, name, title in (
    ("REN", "long-mcquade_xl_1600-TraktorKontZ2_detail2.webp", "Maker render, straight from above, 1318 px wide"),
    ("REN_BACK", "long-mcquade_xl_KONTROL_Z2_Back.webp", "Maker render, rear"),
    ("REN_FRONT", "virtualdj_front.png", "Maker render, front"),
    ("PACK", "digitaldjtips_NI-TRAKTOR-KONTROL-Z2_packshot_hardware-shadow.png", "Maker render, three-quarter view"),
    ("NI_BACK", "digitaldjtips_NI_TRAKTOR_KONTROL_Z2_back.jpg", "Maker photo: rear left corner, lit"),
    ("CDM_FRONT", "cdm_z2_front.jpg", "Maker photo: front, lit"),
    ("CDM_CUES", "cdm_z2_cuepoints.jpg", "Maker photo: cue keys, lit"),
    ("T1", B + "1_Teaser.jpg", "Bonedo: whole unit with the left end wall"),
    ("T2", B + "1_Teaser2-2048x1204.jpg", "Bonedo: whole unit with the right end wall"),
    ("TOP", B + "5_Persp-2048x1205.jpg", "Bonedo: whole unit from above"),
    ("FRONT", B + "3-Frontpanel-2048x1204.jpg", "Bonedo: front wall"),
    ("REAR", B + "4-Backpanel-2048x1205.jpg", "Bonedo: rear wall"),
    ("SIDEOFF", B + "2-SidePlates-2048x1205.jpg", "Bonedo: a side plate taken off"),
    ("SIDEPLATE", B + "2-Sideplate2-2048x1205.jpg", "Bonedo: the loose side plate"),
    ("EQ", B + "6-Equalizer_Cuemix-2048x1205.jpg", "Bonedo: equalizer and CUE MIX, close"),
    ("FILT", B + "7_Filter-2048x1205.jpg", "Bonedo: FILTER knob, close"),
    ("FAD", B + "8-Fader-Sektion-2048x1205.jpg", "Bonedo: faders and level meter, close"),
    ("FADOPEN", B + "8b-Fader-Sektion2-2048x1205.jpg", "Bonedo: fader modules, centre plate taken off"),
    ("PEG", B + "9-Pegelmeter_LED-2048x1205.jpg", "Bonedo: level meter and caps, close"),
    ("MIC", B + "10-Mikrofongruppe-2048x1205.jpg", "Bonedo: rear left corner of the top, close"),
    ("AUX", B + "13-AUX-Sub-1024x602.jpg", "Bonedo: DECK C knob, label window and LOOP knob, close"),
    ("NAV", B + "15-Navigation-2048x1205.jpg", "Bonedo: BROWSE knob and state window, close"),
    ("HEAD", B + "16_Mixerkopf-1024x602.jpg", "Bonedo: rear part of the mixer, close"),
    ("REL", B + "16b_Relint-2048x1204.jpg", "Bonedo: REL / INTL and SYNC keys, close"),
    ("DISP", B + "17_Display-2048x1204.jpg", "Bonedo: loop displays and SHIFT, close"),
    ("EFF", B + "18_Effektregler-2048x1205.jpg", "Bonedo: macro effect strip, close"),
    ("CUE", B + "_19_Cue_und_Samplebuttons-2048x1205.jpg", "Bonedo: cue keys, close"),
    ("FLUX", B + "20_Flux-1024x602.jpg", "Bonedo: FLUX key and key 4, close"),
    ("COL", B + "22_FArbenspierkl-2048x1205.jpg", "Bonedo: cue keys in their colours"),
    ("BAU", "bonedo_Bauhoehe-2048x1205.jpg", "Bonedo: height beside a Kontrol F1"),
    ("PLATES", "pcdn_kontrol-z2-removable-plates1.jpg", "DJ TechTools: removable plates"),
    ("DW", "djworx_DSC02408.jpg", "DJWORX: close-up of a real unit"),
    ("USED", "marktplaats_eeeed0a3-7117-4196-b590-22bd3bcb6e09.jpg", "Used unit from above"),
    ("USED_R", "marktplaats_46edcd79-5a42-4736-b888-d61264f15d40.jpg", "Used unit, rear"),
):
    P.source(key, name, title=title)

rnd = lambda v, n=2: round(float(v), n)
std = lambda v, id, how, tol=0.2: Num(v, "pub", "std:" + id, tol, how)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
W = tp(272.0, "SPEC", "stated by two shops; the case is exactly this wide on the straight render", 0.3)
D = photo(375.0, "REN+TOP", "case without the ground posts; the straight render and the photo from above agree", 0.6)
KNOB_TOP = photo(20.6, "EQ+EFF+FILT", "top of a small knob above its plate", 0.25)
SIDE_UP = photo(0.3, "EFF+COL+CUE", "the brushed side plates lie a little higher than the gloss centre plate", 0.1)
H = photo(
    88.1,
    "REN_BACK+REN_FRONT",
    "desk to the top of the centre plate: stated height 109 less the tallest knob (20.9); the feet in both maker views give 87.3 and 89.0",
    1.0,
)
CASE_LOW = photo(4.7, "T1+T2", "flat underside of the case above the desk: 83.4 below the plate on both end walls", 0.8)
FOOT = CASE_LOW
P.identity = dict(
    brand="Native Instruments",
    model="Traktor Kontrol Z2",
    maker="Native Instruments GmbH",
    category="mixer",
    decks=4,
    mixer_channels=2,
    note="2+2 channels: two full channels A and B, two simple ones C and D with one level knob each",
    year_released=Num(2012, "pub", "M_PLATE", 0, "manual (c) October 2012"),
    status="discontinued",
    colours=["black"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.4, "TOP+REN", "the corners look sharp from above", 0.3),
    published=dict(
        width_mm=W,
        depth_mm=tp(388, "SPEC", "with the ground posts at the rear and the curve knob at the front"),
        height_mm=tp(109, "SPEC", "desk to the top of the tallest knobs"),
        weight_kg=tp(5.1, "SPEC2"),
    ),
    measured=dict(
        side_plates_above_centre_plate_mm=SIDE_UP,
        overall_height_mm=H + SIDE_UP + KNOB_TOP,
        rear_and_front_wall_lower_edge_above_desk_mm=photo(12.6, "FRONT+REAR+REN_BACK", "75.5 below the plate", 0.8),
    ),
    feet=dict(
        count=4,
        w=55,
        d=None,
        note="four flat pads near the corners, seen only from the front and from behind; no picture of the underside was found",
    ),
    engine=dict(
        body_color="#1a1a1b",
        face_color="#1b1b1c",
        top_color="#1d1d1e",
        legend_color="#dfe3e2",
        legend_dim_color="#8ea3b2",
        top_roughness=0.4,
        top_metalness=0.6,
    ),
    modules=[
        dict(id="left", x=[0.3, 54.0], finish="removable side plate, brushed black aluminium"),
        dict(id="mixer", x=[54.3, 217.7], finish="removable centre plate, high-gloss black"),
        dict(id="right", x=[218.0, 271.7], finish="as left"),
    ],
)
P.materials = [
    dict(
        part="rear and front wall with their top strips",
        material="bent sheet aluminium (est)",
        finish="brushed from left to right, black",
        color="#1d1d1e",
        src="REAR",
    ),
    dict(
        part="side plates",
        material="aluminium plate, about 1.8 mm",
        finish="brushed from left to right, black, bevelled outer edge",
        color="#1d1d1e",
        src="SIDEPLATE",
    ),
    dict(
        part="centre plate",
        material="clear plastic, printed black from behind (est)",
        finish="high gloss, shows every reflection and fingerprint",
        color="#040405",
        src="NAV",
    ),
    dict(part="end walls", material="plastic", finish="fine matt texture", color="#19191a", src="T1"),
    dict(
        part="keys",
        material="frosted translucent plastic",
        finish="satin, milky white with the light off",
        color="#dde4e8",
        src="CUE",
    ),
]
P.specs = dict(
    weight_kg=tp(5.1, "SPEC2"),
    mains="115 to 230 V, 50/60 Hz, 0.5 to 0.75 A (printed on the rear)",
    usb="USB type B to the computer, hub with two type A sockets",
    software="Traktor Scratch Pro",
    audio="24 bit, 96 kHz (shop page)",
)
P.io = [
    dict(panel="rear", what="mains inlet IEC C14 with a separate rocker switch", count=1),
    dict(panel="rear", what="USB 2.0 type B", count=1),
    dict(panel="rear", what="USB HUB, type A", count=2),
    dict(panel="rear", what="MAIN OUT, XLR male, balanced", count=2),
    dict(panel="rear", what="MAIN OUT, RCA pair", count=1),
    dict(panel="rear", what="BOOTH, 6.35 mm TRS", count=2),
    dict(panel="rear", what="INPUT B and A, LINE and PHONO, RCA pairs", count=4),
    dict(panel="rear", what="GND post", count=2),
    dict(panel="rear", what="AUX, RCA pair", count=1),
    dict(panel="rear", what="MIC, 6.35 mm", count=1),
    dict(panel="rear", what="security slot", count=1),
    dict(panel="front", what="PHONES 3.5 mm", count=1),
    dict(panel="front", what="PHONES 6.35 mm", count=1),
]
P.check("width of the case on the straight render when its depth scale is used", 271.9, 272, "SPEC", 0.5)
P.check("depth: case 375.0 + ground posts 8.5 + curve knob 3.1", 386.6, 388, "SPEC", 1)
P.check("height: feet in the rear render solved with its own camera (87.3 to the plate) + 20.9", 108.2, 109, "SPEC", 1.5)
P.check("rear wall frame OUTPUT, width on the solved photo against the manual picture (85.0)", 85.1, 85.0, "REAR_D", 1)
P.check(
    "printed rings: distance of the outer columns on the photo against the straight render (218.0)", 218.05, 218.0, "REN", 0.3
)


# ---- 3. helpers ------------------------------------------------------------------------------------------------------------------
def turned_strip(line, w, lift=0.03, colour="#eceeed"):
    """a thin printed line w wide that runs over a turned body along [[radius, height], ...], at 12 o'clock"""
    out = []
    for (r0, z0), (r1, z1) in zip(line, line[1:]):
        n = math.hypot(r1 - r0, z1 - z0)
        nr, nz = (z1 - z0) / n, (r0 - r1) / n
        if nz < 0 or (abs(nz) < 1e-9 and nr < 0):
            nr, nz = -nr, -nz
        out.append(
            dict(
                box=[w, rnd(n + 0.02, 3), 0.06],
                at=[0, rnd(-((r0 + r1) / 2 + nr * (lift - 0.06)), 3), rnd((z0 + z1) / 2 + nz * (lift - 0.06), 3)],
                axis=[0, rnd(-nr, 5), rnd(nz, 5)],
                colour=colour,
            )
        )
    return out


def grooves(n, w, deep, foot, head):
    """n grooves cut into the side of a turned body whose side runs from foot (radius, height) to head (radius, height), open at the top"""
    (r0, z0), (r1, z1) = foot, head
    s, c = (r0 - r1), (z1 - z0)
    m = math.hypot(s, c)
    s, c = s / m, c / m
    out = []
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        r = r0 - deep + 1.5
        out.append(
            dict(
                box=[w, 3, rnd(m + 3, 2)],
                r=rnd(w / 2 - 0.06),
                at=[rnd(r * math.sin(a), 3), rnd(-r * math.cos(a), 3), rnd(z0 + 0.2)],
                axis=[rnd(-math.sin(a) * s, 5), rnd(math.cos(a) * s, 5), rnd(c, 5)],
                cut=True,
            )
        )
    return out


def cap_edge(h, r, n=4):
    return [[rnd(r * (1 - math.cos(math.pi / 2 * i / n))), rnd(h - r + r * math.sin(math.pi / 2 * i / n))] for i in range(n + 1)]


def rr(w, h, r, n=5, cx=0.0, cy=0.0):
    """outline of a rounded rectangle"""
    return [
        [
            rnd(cx + sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * i / n)), 3),
            rnd(cy + sy * (h / 2 - r) + r * math.sin(math.radians(a0 + 90 * i / n)), 3),
        ]
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


MILK, WHITE, DIM, FIELD, BLACK, NICKEL, HOLE = "#dde4e8", "#dfe3e2", "#8ea3b2", "#3b4d60", "#141415", "#c9cacc", "#050506"
CX, CY = 136.0, 187.5

# ---- 4. case ---------------------------------------------------------------------------------------------------------------------
zt = rnd(H + SIDE_UP)  # top of the strips and of the side plates
SEAM_R, SEAM_F = photo(13.5, "REN+MIC", "dark line behind the plates, y 13.5 to 14.4", 0.3), photo(
    361.6, "REN+TOP", "dark line in front of the plates, y 360.6 to 362.2", 0.6
)
bend = [[0, zt - 2], [0.15, zt - 1.23], [0.59, zt - 0.59], [1.23, zt - 0.15], [2, zt]]
low = [[2, 12.6], [1.23, 12.75], [0.59, 13.2], [0.15, 13.8], [0, 14.6]]
flip = lambda pts: [[rnd(375 - y), z] for y, z in pts][::-1]
floor_z = rnd(H - 8)
SIDE = (
    low[::1]
    + bend
    + [[13.5, zt], [13.5, floor_z], [361.6, floor_z], [361.6, zt]]
    + flip(bend)
    + flip(low)
    + [[345.5, 4.7], [30.5, 4.7]]
)
SHEET = (
    low + bend + [[13.5, zt], [13.5, rnd(zt - 1.6)], [1.6, rnd(zt - 1.6)], [1.6, 13.4]]
)  # the bent sheet of a wall reaches from end to end
mid = lambda pts: [[rnd(y - CY), z] for y, z in pts]
bore = lambda x, z, dia, rear=True, deep=6: dict(
    cyl=[dia, deep + 2],
    at=[rnd(x - CX), rnd((-CY + deep) if rear else (CY - deep)), rnd(z)],
    axis=[0, -1 if rear else 1, 0],
    cut=True,
)


def slot(x, z, w, h, r, rear=True, deep=6):
    return dict(
        box=[w, h, deep + 2],
        r=r,
        at=[rnd(x - CX), rnd((-CY + deep) if rear else (CY - deep)), rnd(z)],
        axis=[0, -1 if rear else 1, 0],
        cut=True,
    )


zr = lambda z: rnd(H + z)  # level below the plate -> above the desk
RCA = dict(
    main_l=(136.0, 42.5),
    main_r=(136.0, 28.5),
    b_line_l=(98.5, 42.5),
    b_line_r=(98.5, 28.5),
    b_phono_l=(83.25, 42.5),
    b_phono_r=(83.25, 28.5),
    a_line_l=(66.9, 42.5),
    a_line_r=(66.9, 28.5),
    a_phono_l=(51.95, 42.5),
    a_phono_r=(51.95, 28.5),
    aux_l=(32.45, 42.5),
    aux_r=(32.45, 28.5),
)
XLR, TRS = dict(xlr_r=(181.45, 34.3), xlr_l=(156.25, 34.3)), dict(
    booth_l=(118.15, 47.8), booth_r=(118.15, 28.6), mic=(15.3, 28.5)
)
HOLES = (
    [bore(x, z, 12.4) for x, z in RCA.values()]
    + [bore(x, z, 22.2, deep=12) for x, z in XLR.values()]
    + [bore(x, z, 9.6, deep=12) for x, z in TRS.values()]
)
HOLES += [
    slot(252.85, 56.8, 19.0, 13.0, 1, deep=8),
    slot(252.85, 33.3, 21.0, 26.0, 1.5, deep=16),
    slot(226.2, 27.8, 14.0, 12.0, 1.0, deep=10),
    slot(206.1, 35.4, 12.9, 5.6, 0.5, deep=12),
    slot(206.1, 25.8, 12.9, 5.6, 0.5, deep=12),
    slot(26.3, 75.2, 6.9, 2.9, 0.9, deep=8),
]
HOLES += [
    slot(171.7, 28.6, 9.6, 5.2, 2.5, False),
    bore(199.7, 28.6, 12.9, False),
    bore(225.8, 28.6, 7.0, False, 10),
    bore(244.9, 28.6, 9.0, False, 12),
]
P.part(
    "case_shell",
    "Case: rear and front wall with their top strips, underside",
    "chassis",
    dict(w=W, d=D, h=rnd(zt - 4.7) * photo(1, "T1+REN_BACK", "underside to the top strips", 1.0)),
    look=dict(type="chassis"),
    dims=dict(
        rear_strip_d=SEAM_R,
        front_strip_d=photo(13.3, "REN+TOP", "front strip, 12.8 to 13.9", 0.5),
        bend_r=photo(2.0, "REN_BACK+REN_FRONT", "round edge between wall and strip, above and below", 0.4),
        wall_lower_edge=photo(12.6, "FRONT+REAR", "lower edge of both walls above the desk", 0.8),
        slope_d=photo(30.5, "T1+T2", "slanted part of the underside at the front and at the rear", 2),
        slope_rise=photo(9.0, "T1+T2", "the underside rises toward both walls", 1),
        plate_recess=photo(1.75, "SIDEOFF+AUX", "the plates lie on the inner chassis, 1.45 below the gloss surface", 0.3),
    ),
    profile=dict(
        kind="solids",
        what="cross section [y from the middle, z above the desk] pulled along the width, then the openings of both walls",
        solids=[dict(side=mid(SIDE), w=268.8), dict(side=mid(SHEET), w=272.0), dict(side=mid(flip(SHEET)), w=272.0)] + HOLES,
        c="photo",
        src="T1+T2+REN_BACK",
        tol=1.0,
        base="the desk",
    ),
    material="sheet aluminium, bent (est)",
    colour="#1d1d1e",
    finish="brushed from left to right, black, half gloss",
    detail=[
        "The rear strip (13.5 mm) is one piece with the rear wall, the front strip (13.3 mm) with the front wall; both have a round 2 mm bend.",
        "Between the strips lie the three removable plates on an inner chassis (brown anodised where it shows with a side plate off).",
        "The underside is flat in the middle and rises at 17 degrees to the lower edges of both walls.",
        "The ends are closed by separate matt end walls.",
    ],
    refs=[
        ("T1", "front wall, left end and underside line"),
        ("REAR", "rear wall with every opening"),
        ("FRONT", "front wall"),
        ("REN_BACK", "round edges and lower outline"),
        ("SIDEOFF", "chassis under a side plate"),
    ],
    build=[
        "Pull the cross section along the width.",
        "Cut the openings of the sockets.",
        "Brushed black metal, grain from left to right.",
    ],
    unknown=["ribs, screws and vents of the underside", "sheet thickness"],
)
END = [(1.65, 13.9), (1.65, rnd(zt - 1.8)), (373.35, rnd(zt - 1.8)), (373.35, 13.9), (345.5, 4.7), (30.5, 4.7)]
INNER = [(3.0, 15.2), (3.0, 84.2), (372.6, 84.2), (372.6, 15.2), (345.2, 8.8), (28.4, 8.8)]


def end_xy(pts):
    return [[rnd(y - CY), rnd(46.55 - z)] for y, z in pts]  # seen from the end: right, down; 0 = middle of the wall


P.part(
    "end_frame",
    "Frame round the end wall",
    "panel",
    dict(
        w=D,
        d=rnd(zt - 4.7) * photo(1, "T1+T2", "whole end", 1.0),
        h=est(1.6, "the joint shows on the photos, the thickness does not", 0.8),
    ),
    look=dict(type="panel"),
    dims=dict(
        rim_top=photo(4.0, "T1", "upper rim", 0.4),
        rim_low=photo(4.1, "T1+T2", "lower rim", 0.5),
        rim_ends=photo(2.7, "T1+T2", "front and rear rim", 0.5),
    ),
    profile=dict(
        kind="plan",
        solids=[dict(xy=end_xy(END), holes=[end_xy(INNER)], h=1.6)]
        + [
            dict(xy=end_xy([(y0, 4.8), (y1, 4.8), (y1 - 2.2, 2.9), (y0 + 2.2, 2.9)]), h=1.6)
            for y0, y1 in ((24.0, 34.0), (70.5, 78.0), (295.0, 304.5), (343.5, 355.0))
        ],
        c="photo",
        src="T1+T2",
        tol=0.8,
        base="inner side of the frame; x right, y down as you look at the end",
    ),
    material="plastic or sheet metal (est)",
    colour="#19191a",
    finish="fine matt",
    detail=[
        "A dark groove about 0.6 mm wide runs between the rim and the textured panel.",
        "Four small ridges stand 2 mm out of the lower edge, in front of and behind each foot (y 24 to 34, 70 to 78, 295 to 304, 343 to 355).",
    ],
    refs=[("T1", "left end"), ("T2", "right end"), ("DW", "real unit"), ("NI_BACK", "rear corner")],
    build=["Flat outline with one large opening.", "Four small ridges on the lower edge."],
    unknown=["thickness", "how it joins the case"],
)
P.part(
    "end_panel",
    "Textured panel of the end wall",
    "panel",
    dict(
        w=photo(368.4, "T1+T2", "inside the rim, less the groove", 1),
        d=photo(74.2, "T1+T2", "inside the rim, less the groove", 0.8),
        h=est(1.2, "lies a little deeper than the rim", 0.6),
    ),
    look=dict(type="panel"),
    dims=dict(
        groove_w=photo(0.6, "T1", "dark line round the panel", 0.2),
        logo_w=photo(76.5, "T1+T2", "sunk maker logo, blank zone", 1),
        logo_h=photo(54.5, "T1+T2", "sunk maker logo, blank zone", 1),
    ),
    profile=dict(
        kind="plan",
        xy=end_xy([(3.6, 15.7), (3.6, 83.6), (372.0, 83.6), (372.0, 15.7), (345.0, 9.4), (28.6, 9.4)]),
        c="photo",
        src="T1+T2",
        tol=0.8,
        base="inner side of the panel",
    ),
    material="plastic",
    colour="#18181a",
    finish="fine matt texture",
    detail=[
        "Both lower corners are cut off along the slanted underside.",
        "A large maker logo is sunk into the middle by about half a millimetre: leave that zone plain.",
    ],
    refs=[("T1", "left panel"), ("T2", "right panel"), ("NI_BACK", "rear edge")],
    build=["Flat outline, set 0.4 mm behind the rim."],
    unknown=["thickness", "how it is fixed"],
)
P.part(
    "foot",
    "Foot",
    "foot",
    dict(
        w=photo(55.0, "REN_BACK+REN_FRONT", "x 8.4 to 63.4 with the camera of both maker views", 2),
        d=est(37, "it stands between the two ridges of the end wall, which are 37 to 41 mm apart; not seen from below", 6),
        h=photo(3.3, "REN_BACK+REN_FRONT", "below the ridges", 1.0),
    ),
    look=dict(type="foot"),
    dims=dict(inner_bevel=photo(1.0, "REN_FRONT", "slanted inner end", 0.5)),
    profile=dict(
        kind="solids",
        solids=[dict(pts=[[-26.5, 0], [27.5, 0], [27.5, 5.0], [-27.5, 5.0], [-27.5, 1.0]], d=37)],
        c="photo",
        src="REN_BACK+REN_FRONT",
        tol=1.5,
        base="the desk",
    ),
    material="rubber (est)",
    colour="#2a2a2c",
    finish="matt dark grey",
    detail=["Flat pad; the end toward the middle of the unit is slanted."],
    refs=[
        ("REN_BACK", "two feet from behind"),
        ("REN_FRONT", "two feet from the front"),
        ("T1", "ridges in front of and behind the feet"),
    ],
    build=["Flat block with one slanted end."],
    unknown=["shape seen from below", "material"],
)

# ---- 5. plates -------------------------------------------------------------------------------------------------------------------
P.part(
    "side_plate",
    "Removable side plate",
    "plate",
    dict(
        w=photo(53.75, "REN+SIDEOFF", "x 0.3 to 54.05", 0.3),
        d=photo(346.4, "REN+TOP", "y 14.4 to 360.8", 0.6),
        h=photo(1.75, "SIDEOFF+SIDEPLATE", "thickness", 0.3),
    ),
    look=dict(type="plate"),
    dims=dict(
        seam=photo(0.35, "REN+EFF", "dark line toward the centre plate", 0.15),
        outer_bevel=photo(0.8, "SIDEPLATE", "bevelled long edge at the end of the unit", 0.4),
    ),
    material="aluminium",
    colour="#1d1d1e",
    finish="brushed from left to right, black, half gloss",
    detail=[
        "It can be taken off by hand and swapped for another colour.",
        "Every control of the strip comes through its own opening; the DECK C / DECK D label stands on the chassis and shows through a window.",
    ],
    refs=[("SIDEPLATE", "the loose plate"), ("SIDEOFF", "strip with the plate off"), ("REN", "plan"), ("PLATES", "loose plates")],
    build=["Flat plate with one opening for every control (assembly.json).", "Print fields, rings and words."],
    unknown=["magnets or clips"],
)
P.part(
    "centre_plate",
    "Removable centre plate",
    "plate",
    dict(
        w=photo(163.5, "REN+EFF", "x 54.25 to 217.75", 0.3),
        d=photo(346.4, "REN+TOP", "y 14.4 to 360.8", 0.6),
        h=photo(1.45, "FADOPEN+DISP", "thickness", 0.3),
    ),
    look=dict(type="plate"),
    material="clear plastic, printed black from behind (est)",
    colour="#040405",
    finish="high gloss black",
    detail=[
        "One gloss plate over the whole mixer; the faders, knobs and keys come through it.",
        "Under it: brown anodised chassis with three fader modules, each with a black plate and screws.",
    ],
    refs=[("FADOPEN", "plate taken off"), ("REN", "plan"), ("NAV", "gloss"), ("PLATES", "loose plates")],
    build=["Flat gloss plate with one opening for every control (assembly.json).", "Print fields, rings and words."],
    unknown=["magnets or clips"],
)

P.part(
    "inner_chassis",
    "Inner chassis under the plates",
    "plate",
    dict(
        w=photo(268.6, "SIDEOFF+FADOPEN", "fills the case between the end walls", 1),
        d=photo(347.0, "SIDEOFF+FADOPEN", "between the two strips", 1),
        h=est(1.2, "sheet, its edge cannot be seen", 0.5),
    ),
    look=dict(type="plate"),
    material="sheet metal, brown anodised or lacquered",
    colour="#4b3f35",
    finish="satin, dark brown",
    detail=[
        "Seen only with a plate taken off.",
        "Three fader modules with black plates and bright screws sit in its middle part.",
        "It carries the white names DECK C and DECK D that show through the side plates.",
    ],
    refs=[("SIDEOFF", "left strip with the plate off"), ("FADOPEN", "fader modules"), ("PLATES", "strip with the plate off")],
    build=["Flat sheet with the same openings as the plates."],
    unknown=["what lies under it"],
)


# ---- 6. knobs --------------------------------------------------------------------------------------------------------------------
def knob(id, name, rz, n, deep, pointer, src, refs, detail, hole, kind="knob", press=False, dish=None, **k):
    base, foot_, head = max(r for r, z in rz), rz[4], rz[-3]
    body = [[0, rz[0][1]]] + rz + (dish or []) + [[0, (dish or rz)[-1][1]]]
    h = rz[-1][1]
    line = [q for q in rz if q[1] >= foot_[1]] + [[pointer[1], h]] if pointer else []
    turn = dict(
        kind="rotate",
        axis="z",
        range_deg=photo(318, src, "the printed ring is open for 42 degrees at the bottom", 12) if pointer else None,
    )
    if press:
        turn["press_mm"] = est(0.5, "push encoder", 0.3)
    P.part(
        id,
        name,
        kind,
        dict(
            dia=photo(2 * base, src, "collar", 0.3),
            h=photo(h, src, "top above its plate", 0.25),
            top_dia=photo(2 * rz[-1][0], src, "flat top inside the round edge", 0.4),
        ),
        look=dict(
            type=kind,
            style="pointer" if pointer else "endless",
            cap_color="#1c1c1d",
            body_color="#1c1c1d",
            **(dict(pointer_color="#eceeed") if pointer else {}),
        ),
        dims=dict(
            opening_dia=photo(hole, src, "opening in the plate, seen beside the shaft", 0.5),
            grip_dia_low=photo(2 * foot_[0], src, "grip just above the collar", 0.3),
            grip_dia_high=photo(2 * head[0], src, "grip just under the top edge", 0.3),
            flutes=photo(n, src, "grooves, counted on the visible half", 1),
            flute_depth=photo(deep, src, "depth of a groove", 0.15),
            **(
                dict(
                    pointer_w=photo(pointer[0], src, "white line", 0.15),
                    pointer_start=photo(pointer[1], src, "distance of its inner end from the middle", 0.3),
                )
                if pointer
                else {}
            ),
        ),
        profile=dict(
            kind="revolve",
            rz=body,
            solids=[dict(cyl=[6, rz[0][1] + 1], at=[0, 0, -0.6], colour="#0a0a0b"), dict(rz=body, colour="#1c1c1d")]
            + grooves(n, 0.9 if n < 14 else 1.0, deep, foot_, head)
            + (turned_strip(line, pointer[0]) if pointer else []),
            c="photo",
            src=src,
            tol=0.25,
            base="face of the plate the knob stands on",
        ),
        material="plastic with a soft matt skin (est)",
        colour="#1c1c1d",
        finish="matt black" + (", white pointer" if pointer else ""),
        detail=detail,
        motion=turn,
        refs=refs,
        build=["Turn the outline.", f"Cut {n} grooves into the side, open at the top."]
        + (["Lay the white line over the top, the edge and down the side to the collar."] if pointer else []),
        unknown=["shaft"],
        **k,
    )


SMALL = [[7.3, 1.0], [7.55, 1.25], [7.55, 3.0], [7.3, 3.45], [5.95, 5.6], [5.5, 18.8], [5.35, 19.6], [4.7, 20.25], [4.35, 20.6]]
LARGE = [[9.6, 1.0], [9.85, 1.3], [9.85, 3.2], [9.4, 3.8], [8.1, 5.3], [7.7, 14.0], [7.55, 14.6], [6.9, 15.3], [6.5, 15.5]]
knob(
    "knob_small",
    "Small rotary knob with a white pointer",
    SMALL,
    12,
    0.35,
    (1.24, 2.8),
    "EQ+EFF+FILT",
    [
        ("EQ", "CUE MIX and HP VOLUME, close"),
        ("EFF", "macro effect knobs, close"),
        ("MIC", "VOLUME knob from above"),
        ("REN", "plan"),
    ],
    [
        "A thin collar floats 1 mm above the plate; the grip above it tapers a little and has 12 grooves.",
        "The top is flat with a slanted, lighter edge 0.9 mm wide.",
        "The white pointer starts 2.8 mm from the middle and runs over the edge down to the collar.",
    ],
    7.6,
)
knob(
    "knob_filter",
    "FILTER knob",
    LARGE,
    16,
    0.4,
    (1.42, 3.3),
    "FILT+EFF",
    [("FILT", "FILTER knob, close"), ("EFF", "left FILTER knob"), ("REN", "plan")],
    ["Lower and wider than the other knobs, 16 grooves, flat top.", "White pointer from 3.3 mm beside the middle."],
    7.8,
)
knob(
    "encoder",
    "Push encoder knob with a dished top (BROWSE, LOOP)",
    LARGE,
    16,
    0.4,
    None,
    "NAV+AUX",
    [("NAV", "BROWSE knob from above, close"), ("AUX", "LOOP knob"), ("REN", "plan")],
    [
        "The body of the FILTER knob without a pointer.",
        "The top is dished: a slanted ring runs down to a flat floor of 7.4 mm diameter.",
    ],
    7.8,
    kind="encoder",
    press=True,
    dish=[[6.0, 15.45], [3.7, 14.7]],
    same_as="knob_filter",
)


# ---- 7. keys ---------------------------------------------------------------------------------------------------------------------
def round_key(h):
    return [[0, -1.2], [4.4, -1.2], [4.4, 0.1], [4.3, 0.55], [4.0, 0.95], [3.6, h - 0.12], [3.2, h], [0, h]]


P.part(
    "key_round",
    "Round key with a light window",
    "button",
    dict(dia=photo(8.8, "HEAD+EQ+NAV", "black collar", 0.3), h=photo(1.35, "HEAD+EQ+REL", "top above the gloss plate", 0.2)),
    look=dict(type="button", style="round", cap_color="#161617", light="#f59a1e"),
    dims=dict(
        opening_dia=photo(9.3, "HEAD+NAV", "dark opening round the key", 0.25),
        window_dia=photo(6.3, "HEAD+EQ+NAV", "milky window", 0.15),
    ),
    profile=dict(
        kind="turned",
        solids=[dict(rz=round_key(1.35), colour="#161617"), dict(cyl=[6.3, 0.06], at=[0, 0, 1.31], colour=MILK)],
        c="photo",
        src="HEAD+EQ+NAV",
        tol=0.2,
        base="face of the gloss plate",
    ),
    material="black plastic with a frosted translucent window",
    colour="#161617",
    finish="satin black collar, milky window",
    light=dict(
        where="the round window glows, the sign on it stays dark",
        lit="S and Q blue, Traktor, gear, LOAD, CUE, REL / INTL, SYNC and FX keys orange or blue (REN, CDM_FRONT)",
    ),
    motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short stroke of a switch under the key", 0.3)),
    detail=[
        "The collar has a round shoulder; the window is flush with its top.",
        "On the side plates the same key stands about 1.7 mm above the plate.",
    ],
    refs=[
        ("NAV", "S, gear and Q keys, close"),
        ("EQ", "LOAD and CUE keys"),
        ("REL", "REL / INTL and SYNC keys"),
        ("REN", "plan and colours"),
    ],
    build=["Turned button with a round shoulder.", "Thin milky disc on top, dark sign on it."],
)


def key(
    id,
    name,
    w,
    d,
    h,
    r,
    src,
    refs,
    light,
    black=None,
    fillet=0.45,
    kind="button",
    type="button",
    detail=(),
    where="the whole key glows, the sign stays dark",
    inset=0.35,
    **k,
):
    solids = [
        dict(
            inset=[[0, -1.2], [0, 0]]
            + [[rnd(inset * (z / (h - fillet)) if z < h - fillet else inset + i), z] for i, z in cap_edge(h, fillet)],
            w=w,
            d=d,
            r=r,
        )
    ]
    if black:
        solids.append(dict(box=[black[0], black[1], 0.05], r=0.6, at=[0, 0, rnd(h - 0.02)], colour="#26282a"))
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, src, "at the plate", 0.3),
            d=photo(d, src, "at the plate", 0.3),
            h=photo(h, src, "top above its plate", 0.3),
            corner_r=photo(r, src, "corner seen from above", 0.3),
        ),
        look=dict(type=type, style="rect", light=light),
        dims=dict(
            opening_w=photo(w + 0.6, src, "key and gap", 0.3),
            opening_d=photo(d + 0.6, src, "key and gap", 0.3),
            top_edge_round=photo(fillet, src, "round top edge", 0.2),
            side_lean=photo(inset, src, "the sides lean in by this much", 0.2),
            **(
                dict(
                    black_w=photo(black[0], src, "dark field on the top", 0.2),
                    black_d=photo(black[1], src, "dark field on the top", 0.2),
                )
                if black
                else {}
            ),
        ),
        profile=dict(kind="rounded box", solids=solids, c="photo", src=src, tol=0.3, base="face of the plate"),
        material="frosted translucent plastic",
        colour=MILK,
        finish="satin, milky white with the light off",
        light=dict(lit=light, where=where),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short stroke of a switch under the key", 0.3)),
        detail=list(detail),
        refs=refs,
        build=["Rounded box with slightly leaning sides and a round top edge."]
        + (["Dark field on the top, light rim round it."] if black else []),
        **k,
    )


key(
    "pad",
    "Cue key 1 to 4",
    19.3,
    15.2,
    1.8,
    1.5,
    "CUE+COL",
    [
        ("CUE", "keys 1 to 4, close"),
        ("COL", "the keys in their colours"),
        ("CDM_CUES", "lit"),
        ("FLUX", "key 4, close"),
        ("REN", "plan and colours"),
    ],
    "any colour; #ff5a5a, #f2ee3c, #35eef0, #e04cf5 in the maker render",
    kind="pad",
    type="performance_pad",
    detail=["The digit is printed dark and stays dark when the key is lit."],
)
key(
    "key_flux",
    "FLUX key",
    19.2,
    10.35,
    1.8,
    1.4,
    "FLUX+CUE",
    [("FLUX", "very close"), ("CUE", "at an angle"), ("REN", "plan (its lettering differs)")],
    "#f59a1e or white",
    detail=["The maker render of 2012 shows an early lettering (JUMPB); every real unit says FLUX with TAP below."],
)
key(
    "key_on",
    "Macro effect ON key",
    18.3,
    11.5,
    1.9,
    1.4,
    "EFF",
    [("EFF", "close"), ("T1", "at an angle"), ("REN", "plan and colour")],
    "#f59a1e or #ffffff",
    same_as="key_flux",
)
key(
    "key_shift",
    "SHIFT key",
    18.8,
    10.1,
    2.5,
    1.2,
    "DISP+PEG+REL",
    [("DISP", "close, from the right"), ("PEG", "close, from the left"), ("REL", "close"), ("REN", "lit rim")],
    "#ffffff",
    black=(15.3, 8.5),
    where="the rim and the letters glow",
    inset=0.45,
    detail=["A dark grey field fills the top; the milky rim and the letters let the light through."],
)
P.part(
    "toggle",
    "PH / LN toggle switch",
    "switch",
    dict(
        w=photo(13.2, "HEAD+TOP", "from tip to tip", 0.8),
        d=photo(5.1, "HEAD", "bat", 0.3),
        h=photo(8.0, "HEAD", "tip above the plate", 1),
    ),
    look=dict(type="switch", style="toggle", cap_color="#c9cacc"),
    dims=dict(
        bat_dia=photo(5.1, "HEAD+TOP", "round bat", 0.3),
        bat_len=photo(13.2, "HEAD+TOP+T1", "from its pivot to the tip", 0.8),
        pivot_below_plate=photo(4.05, "HEAD+TOP", "turning point", 0.8),
        lean_deg=photo(30, "HEAD+TOP", "to either side", 4),
        opening_w=photo(13.0, "HEAD+TOP", "slot x 76.9 to 89.9", 0.5),
        opening_d=photo(5.9, "HEAD+TOP", "slot", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.1, 13.2], bevel=0.5, at=[0, 0, -4.05], axis=[-0.5, 0, 0.866], colour="#c9cacc", metal=True),
            dict(box=[12.4, 5.4, 0.3], r=2.6, at=[0, 0, -3.6], colour="#0a0a0b"),
        ],
        c="photo",
        src="HEAD+TOP",
        tol=0.8,
        base="face of the gloss plate; drawn leaning to PH",
    ),
    material="metal, bright",
    colour="#c9cacc",
    finish="satin metal, flat end with a small bevel",
    motion=dict(kind="tilt", axis="y", positions=2, range_deg=photo(60, "HEAD+TOP", "30 degrees to each side", 8)),
    refs=[("HEAD", "left toggle, close"), ("TOP", "both toggles"), ("NI_BACK", "both toggles from behind"), ("REN", "slot")],
    build=["Round metal bat leaning 30 degrees in a slot with round ends."],
    unknown=["switch under the plate"],
)


# ---- 8. faders -------------------------------------------------------------------------------------------------------------------
def cap(id, name, w, d, foot_w, foot_d, lowz, top, src, travel, refs, cross=False, **k):
    a = (w, foot_w, d, foot_d) if not cross else (d, foot_d, w, foot_w)  # length across the slot first
    L, Lf, T, Tf = a
    r = 1.2
    t, b = T / 2, Tf / 2
    arc = [
        [rnd(t - r + r * math.cos(math.radians(q))), rnd(top - r + r * math.sin(math.radians(q)))] for q in (0, 22, 45, 68, 90)
    ]
    pts = [[-b, lowz], [b, lowz]] + arc + [[-x, z] for x, z in arc[::-1]]
    wide = [[-Lf / 2, lowz], [Lf / 2, lowz], [L / 2, top], [-L / 2, top]]
    turn = {} if cross else dict(turn=90)
    solids = [
        dict(box=[1.4, 5.5, rnd(lowz + 5)] if cross else [1.4, 6.0, rnd(lowz + 5)], at=[0, 0, -4], colour="#8b8d90", metal=True),
        dict(pts=pts, d=rnd((L + Lf) / 2), round=0.4, **turn),
        dict(box=[1.6, L - 0.3, 0.05] if cross else [L - 0.3, 1.4, 0.05], at=[0, 0, rnd(top - 0.02)], colour="#eceeed"),
    ]
    e = (L + Lf) / 4 - 0.02
    solids += [
        dict(
            box=[1.5, rnd(top - lowz - 1.2), 0.05],
            at=([0, rnd(q * e), rnd((top + lowz) / 2)] if cross else [rnd(q * e), 0, rnd((top + lowz) / 2)]),
            axis=([0, q, 0] if cross else [q, 0, 0]),
            colour="#eceeed",
        )
        for q in (-1, 1)
    ]
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=photo(foot_w, src, "at the foot", 0.4),
                d=photo(foot_d, src, "at the foot", 0.4),
                h=photo(top, src, "top above the plate", 0.4),
                color="#1b1b1c",
                line=True,
                line_color="#eceeed",
            )
        ),
        look=dict(type="crossfader" if cross else "channel_fader"),
        dims=dict(
            top_w=photo(w, src, "flat top", 0.4),
            top_d=photo(d, src, "flat top", 0.4),
            underside=photo(lowz, src, "gap between cap and plate", 0.4),
            line_width=photo(1.5, src, "white line over the top and down both ends", 0.2),
            top_edge_round=photo(1.2, src, "long edges of the top", 0.4),
        ),
        profile=dict(kind="tapered bar", solids=solids, c="photo", src=src, tol=0.4, base="face of the gloss plate"),
        material="plastic",
        colour="#1b1b1c",
        finish="matt black, white line",
        detail=[
            "A shallow hollow runs along both long sides under the top edge.",
            "The white line runs over the top and down both ends.",
        ],
        motion=dict(kind="slide", axis="x" if cross else "y", travel_mm=travel),
        refs=refs,
        build=[
            "Pull the tapered section along the length and round the edges.",
            "White line over the top and down both ends.",
            "Metal stem into the slot.",
        ],
        unknown=["stem under the cap"],
        **k,
    )


cap(
    "fader_cap",
    "Channel fader cap",
    19.2,
    8.4,
    19.9,
    11.0,
    1.3,
    15.2,
    "PEG+FAD+T1",
    photo(41.6, "PEG", "first to last line of the scale", 0.3),
    [("PEG", "both caps, close"), ("FAD", "both caps, close"), ("REN", "plan"), ("FADOPEN", "slot and stem")],
)
cap(
    "cross_cap",
    "Crossfader cap",
    8.2,
    19.3,
    11.0,
    20.1,
    0.9,
    15.3,
    "PEG+FAD+T1",
    photo(41.7, "PEG", "from the left to the right end line of the scale", 0.3),
    [("PEG", "close"), ("FAD", "close"), ("REN", "plan")],
    True,
    same_as="fader_cap",
)

# ---- 9. windows ------------------------------------------------------------------------------------------------------------------
SMOKE = "#0b0b0d"


def window(id, name, w, d, r, src, refs, detail, film=2.3, kind="lens", type="label", **k):
    own = dict(
        opening_w=photo(w, src, "opening in the plate", 0.2),
        opening_d=photo(d, src, "opening in the plate", 0.2),
        opening_corner_r=photo(r, src, "corner", 0.3),
        **k.pop("dims", {}),
    )
    P.part(
        id,
        name,
        kind,
        dict(
            w=photo(w, src, "edge line in the plate", 0.2),
            d=photo(d, src, "edge line in the plate", 0.2),
            h=est(0.05, "flush with the gloss plate", 0.1),
            corner_r=photo(r, src, "corner", 0.3),
        ),
        look=dict(type=type, color=SMOKE),
        dims=own,
        profile=dict(
            kind="rounded box",
            solids=[
                dict(box=[w, d, 0.05], r=r, colour=SMOKE, alpha=0.55),
                dict(box=[w, d, 0.1], r=r, at=[0, 0, rnd(-film - 0.1)], colour="#0a0a0c"),
            ],
            c="photo",
            src=src,
            tol=0.2,
            base="face of the gloss plate; the black film lies under it",
        ),
        material="smoked clear plastic",
        colour=SMOKE,
        finish="high gloss, flush with the plate, a fine line shows its edge",
        detail=detail,
        refs=refs,
        build=["Flat smoked pane, flush with the plate."],
        **k,
    )


window(
    "window_state",
    "State window",
    47.66,
    22.23,
    0.8,
    "NAV+HEAD+REN",
    [("NAV", "close"), ("HEAD", "whole window"), ("REN", "plan")],
    [
        "Three red signs lie about 2.2 mm under the surface: warning triangle, USB fork and record ring.",
        "The keys S, gear and Q come through it.",
    ],
    film=2.25,
    dims=dict(signs_below_surface=photo(2.2, "HEAD+NAV", "shift between two photos", 0.4)),
)
window(
    "window_meter",
    "Level meter window",
    35.66,
    62.26,
    0.8,
    "PEG+DISP+REN",
    [("PEG", "close, unlit"), ("DISP", "from the right"), ("REN", "lit")],
    ["Four columns of seven bars and the words lie on a film 2.3 mm under the surface."],
    film=2.35,
    dims=dict(film_below_surface=photo(2.3, "PEG+DISP+TOP", "shift between three photos", 0.3)),
)
P.part(
    "meter_bars",
    "Bars of the level meter",
    "display",
    dict(
        w=photo(28.6, "PEG+DISP", "x 121.6 to 150.2", 0.2),
        d=photo(45.95, "PEG+DISP", "y 254.65 to 300.6", 0.3),
        h=est(0.05, "printed film", 0.1),
    ),
    look=dict(type="led_meter", segments=7, cols=4, colors=["#f5b81e"] * 3 + ["#2f8fe6"] * 4),
    dims=dict(
        bar_w=photo(1.5, "PEG+DISP", "each bar", 0.1),
        bar_h=photo(5.15, "PEG+DISP", "each bar", 0.1),
        pitch=photo(6.8, "PEG+DISP", "from bar to bar", 0.03),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                box=[1.5, 5.15, 0.05],
                at=[rnd(x - 135.9), rnd(-20.4 + 6.8 * i), 0],
                colour="#f5b81e" if i < 3 else "#2f8fe6",
                glow=0.6,
            )
            for x in (122.35, 134.35, 137.35, 149.45)
            for i in range(7)
        ],
        c="photo",
        src="PEG+DISP",
        tol=0.2,
        base="2.3 mm under the gloss plate",
    ),
    material="diffuser film over lights",
    colour="#c9ced1",
    finish="light grey when unlit",
    light=dict(lit="three upper bars orange (REN) or white, four lower bars blue", where="each bar"),
    detail=["Columns: A, C beside MST left, MST right beside D, B; the two middle columns stand close together."],
    refs=[("PEG", "unlit, close"), ("DISP", "unlit"), ("REN", "lit"), ("M41", "meter")],
    build=["28 small bars under a smoked window."],
)
SEG = lambda x: [
    dict(box=[3.0, 0.7, 0.05], at=[rnd(x + dx), y, 0], colour="#3a1210") for dx, y in ((0.45, -4.3), (0, 0), (-0.45, 4.3))
] + [
    dict(box=[0.7, 3.5, 0.05], at=[rnd(x + sx * 1.95 + (0.23 if y < 0 else -0.23)), y, 0], colour="#3a1210")
    for sx in (-1, 1)
    for y in (-2.15, 2.15)
]
P.part(
    "display_loop",
    "Loop display, three digits",
    "display",
    dict(
        w=photo(30.3, "DISP+PEG+REN", "window", 0.2),
        d=photo(16.5, "DISP+PEG+REN", "window", 0.2),
        h=est(0.05, "flush window", 0.1),
        corner_r=photo(0.7, "DISP", "corner", 0.3),
    ),
    look=dict(type="display", bg="#0a0a0c", color="#ff3a22"),
    dims=dict(
        opening_w=photo(30.3, "DISP+PEG+REN", "opening in the plate", 0.2),
        opening_d=photo(16.5, "DISP+PEG+REN", "opening in the plate", 0.2),
        opening_corner_r=photo(0.7, "DISP", "corner", 0.3),
        digit_h=photo(9.4, "REN+DISP", "seven-segment digit", 0.4),
        digit_pitch=photo(7.5, "REN", "from digit to digit", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[30.3, 16.5, 0.05], r=0.7, at=[0, 0, 2.0], colour=SMOKE, alpha=0.55),
            dict(box=[23.0, 12.5, 0.3], at=[0, 0, -0.35], colour="#101012"),
            dict(box=[30.3, 16.5, 0.1], r=0.7, at=[0, 0, -0.5], colour="#0a0a0c"),
        ]
        + [q for x in (-7.5, 0, 7.5) for q in SEG(x)],
        c="photo",
        src="DISP+PEG+REN",
        tol=0.4,
        base="2 mm under the gloss plate",
    ),
    material="smoked window over a seven-segment block",
    colour=SMOKE,
    finish="high gloss",
    light=dict(lit="#ff3a22 red on real units, orange in the maker render", where="segments"),
    refs=[("DISP", "lit, close"), ("PEG", "unlit"), ("REN", "plan"), ("M41", "drawing")],
    build=["Smoked window flush with the plate, three slanted red digits under it."],
    unknown=["depth of the digits"],
)
P.part(
    "deck_label",
    "DECK C / DECK D label",
    "label",
    dict(
        w=photo(19.0, "AUX+REN", "window x 17.2 to 36.2", 0.2),
        d=photo(4.6, "AUX+REN", "window y 205.8 to 210.4", 0.2),
        h=est(0.1, "printed on the chassis", 0.1),
    ),
    look=dict(type="label"),
    dims=dict(
        opening_w=photo(19.0, "AUX+REN", "window in the side plate", 0.2),
        opening_d=photo(4.6, "AUX+REN", "window in the side plate", 0.2),
        below_plate=photo(1.75, "AUX", "the label lies on the chassis", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(box=[19.0, 4.6, 0.1], colour="#0a0a0b")],
        c="photo",
        src="AUX",
        tol=0.2,
        base="chassis under the side plate",
    ),
    material="printed chassis",
    colour="#0a0a0b",
    finish="matt black",
    detail=["The plate has a window here, so that the name of the deck stays visible with any plate."],
    refs=[("AUX", "close"), ("REN", "plan")],
    build=["Window in the plate, black floor 1.75 mm lower with white letters."],
)

# ---- 10. sockets and small pieces of the walls -----------------------------------------------------------------------------------
KY, NC3, USBB, USBA, IEC, MINI, KEN = (
    "rca_jack_pcb_single_kycon_klpx",
    "xlr_male_pcb_neutrik_a",
    "usb_b_receptacle",
    "usb_a_stacked",
    "iec_c14_snap_in",
    "jack_3_5_plain_samesky_sj1_353",
    "kensington_slot",
)
for id, name, c in (("rca_red", "RCA socket, red (right)", "#c4202a"), ("rca_white", "RCA socket, white (left)", "#e9e9e6")):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=std(8.3, KY, "barrel; 8.4 on the photo", 0.15),
            protrude=photo(4.1, "REAR", "front rim in front of the wall: six sockets 3.8 to 4.4", 0.5),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            recess_dia=photo(12.3, "REAR", "dark opening in the wall", 0.3),
            insert_dia=std(6.6, KY, "coloured plastic", 0.3),
            hole_dia=std(3.3, KY, "hole for the pin", 0.2),
        ),
        profile=dict(
            kind="turned",
            solids=[
                dict(rz=[[1.65, -2.4], [3.3, -2.4], [3.3, 3.7], [1.65, 3.7], [1.65, -2.4]], colour=c),
                dict(
                    rz=[[3.3, -4], [4.15, -4], [4.15, 3.1], [4.0, 3.8], [3.7, 4.1], [3.3, 4.1], [3.3, -4]],
                    colour=NICKEL,
                    metal=True,
                ),
                dict(cyl=[3.3, 1], at=[0, 0, -3.4], colour=HOLE),
                dict(cyl=[12.3, 0.5], at=[0, 0, -4.4], colour="#0d0d0e"),
            ],
            c="photo",
            src="REAR",
            tol=0.5,
            base="face of the rear wall",
        ),
        material="nickel-plated barrel, coloured plastic insert",
        colour=c,
        finish="bright nickel",
        detail=["It stands in a round opening of the wall; the black block behind it can be seen round the barrel."],
        refs=[("REAR", "twelve sockets, close"), ("REAR_D", "places"), ("NI_BACK", "at an angle"), ("REN_BACK", "rear")],
        build=["Black floor inside the opening, metal barrel, coloured insert with a hole."],
        standard=KY,
        **(dict(same_as="rca_red") if id == "rca_white" else {}),
    )
P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(
        dia=photo(22.0, "REAR", "black ring", 0.3), protrude=photo(0.6, "NI_BACK+REAR", "ring a little in front of the wall", 0.5)
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        well_dia=photo(16.6, "REAR", "dark well", 0.4),
        pin_dia=std(2.4, NC3, "three pins", 0.3),
        pin_spacing=photo(8.0, "REAR", "the two upper pins", 0.4),
    ),
    profile=dict(
        kind="turned",
        solids=[
            dict(rz=[[8.3, -10], [11.0, -10], [11.0, 0], [10.4, 0.6], [8.7, 0.6], [8.3, 0.2], [8.3, -10]], colour="#161617"),
            dict(cyl=[16.8, 0.6], at=[0, 0, -10.4], colour="#0c0c0d"),
        ]
        + [
            dict(cyl=[2.4, 9.0], bevel=0.6, at=[x, y, -10], colour="#cfa850", metal=True)
            for x, y in ((-4, -1.2), (4, -1.2), (0, 2.8))
        ],
        c="photo",
        src="REAR+NI_BACK",
        tol=0.4,
        base="face of the rear wall; y down",
    ),
    material="black plastic, gold pins",
    colour="#161617",
    finish="satin black",
    detail=["Two black cross-head screws hold it, above left and below right."],
    refs=[("REAR", "both sockets, close"), ("NI_BACK", "at an angle, gold pins"), ("REAR_D", "places")],
    build=["Black ring with a deep well and three gold pins."],
    standard=NC3,
)
P.part(
    "jack_trs",
    "6.35 mm jack socket",
    "socket",
    dict(
        dia=photo(9.3, "REAR+FRONT", "black nose in its opening", 0.3), protrude=photo(0.2, "FRONT", "flush with the wall", 0.3)
    ),
    look=dict(type="socket", style="jack_6_35"),
    dims=dict(hole_dia=std(6.35, "jack_6_35_thread_rean_nrj6hf", "plug 6.35 mm", 0.2)),
    profile=dict(
        kind="turned",
        solids=[
            dict(rz=[[3.35, -8], [4.6, -8], [4.6, 0.0], [4.4, 0.2], [3.6, 0.2], [3.35, 0], [3.35, -8]], colour="#1a1a1b"),
            dict(cyl=[6.8, 0.5], at=[0, 0, -8.2], colour=HOLE),
        ],
        c="photo",
        src="REAR+FRONT",
        tol=0.3,
        base="face of the wall",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black",
    refs=[("FRONT", "PHONES socket, close"), ("REAR", "BOOTH and MIC sockets"), ("REAR_D", "places")],
    build=["Black ring with a dark hole, flush with the wall."],
    standard="jack_6_35_thread_rean_nrj6hf",
)
P.part(
    "jack_mini",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=photo(6.8, "FRONT", "black nose in its opening", 0.3), protrude=photo(0.2, "FRONT", "flush with the wall", 0.3)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(hole_dia=std(3.6, MINI, "plug 3.5 mm", 0.15)),
    profile=dict(
        kind="turned",
        solids=[
            dict(rz=[[1.85, -6], [3.35, -6], [3.35, 0], [3.2, 0.2], [2.1, 0.2], [1.85, 0], [1.85, -6]], colour="#1a1a1b"),
            dict(cyl=[3.8, 0.5], at=[0, 0, -6.2], colour=HOLE),
        ],
        c="photo",
        src="FRONT",
        tol=0.3,
        base="face of the wall",
    ),
    material="black plastic",
    colour="#1a1a1b",
    finish="satin black",
    refs=[("FRONT", "socket, close"), ("FRONT_D", "place"), ("REN_FRONT", "front")],
    build=["Black ring with a dark hole, flush with the wall."],
    standard=MINI,
)
P.part(
    "usb_b",
    "USB socket, type B",
    "socket",
    dict(
        w=photo(12.0, "REAR", "metal shell", 0.3),
        hgt=photo(11.0, "REAR", "metal shell", 0.4),
        protrude=photo(0.2, "REAR", "nearly flush", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        recess_w=photo(14.0, "REAR", "dark opening", 0.4),
        recess_h=photo(12.6, "REAR", "dark opening", 0.4),
        hole_w=std(8.45, USBB, "USB 2.0 standard", 0.1),
        hole_h=std(7.78, USBB, "USB 2.0 standard", 0.1),
    ),
    profile=dict(
        kind="shell with a D-shaped hole",
        solids=[
            dict(
                xy=[[-6, -5.5], [6, -5.5], [6, 5.5], [-6, 5.5]],
                holes=[[[-4.22, 3.9], [-4.22, -2.26], [-2.6, -3.88], [2.6, -3.88], [4.22, -2.26], [4.22, 3.9]]],
                h=9.2,
                at=[0, 0, -9],
                colour="#d5d6d8",
                metal=True,
            ),
            dict(box=[11.6, 10.6, 0.4], at=[0, 0, -9.2], colour="#d0581a"),
            dict(box=[5.6, 3.18, 8.4], at=[0, -0.8, -8.9], colour="#f06a22"),
        ],
        c="pub",
        src="std:" + USBB,
        tol=0.3,
        base="face of the rear wall; y down",
    ),
    material="steel shell, orange plastic inside",
    colour="#d5d6d8",
    finish="plated",
    detail=["The plastic inside is bright orange."],
    refs=[("REAR", "close"), ("REAR_D", "place"), ("NI_BACK", "at an angle")],
    build=["Metal shell flush with the wall, D-shaped hole, orange tongue."],
    standard=USBB,
)
P.part(
    "usb_a",
    "USB socket, type A",
    "socket",
    dict(
        w=photo(12.6, "REAR", "opening", 0.3),
        hgt=photo(5.3, "REAR", "opening", 0.3),
        protrude=photo(0.1, "REAR", "behind the wall", 0.3),
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(hole_w=std(12.5, USBA, "USB 2.0 standard", 0.1), hole_h=std(5.12, USBA, "USB 2.0 standard", 0.1)),
    profile=dict(
        kind="shell",
        solids=[
            dict(xy=rr(12.9, 5.5, 0.4), holes=[rr(12.1, 4.7, 0.3)], h=8.5, at=[0, 0, -9], colour="#a9abad", metal=True),
            dict(box=[12.4, 5.0, 0.4], at=[0, 0, -9.2], colour=HOLE),
            dict(box=[10.4, 1.8, 8.0], at=[0, -1.0, -8.9], colour="#1a1a1b"),
        ],
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear wall; y down",
    ),
    material="steel shell, black tongue",
    colour="#a9abad",
    finish="plated, dark inside",
    refs=[("REAR", "two sockets, close"), ("REAR_D", "places"), ("REN_BACK", "rear")],
    build=["Flat metal shell behind the wall with a black tongue."],
    standard=USBA,
)
P.part(
    "iec_inlet",
    "Mains inlet, IEC C14",
    "socket",
    dict(
        w=photo(23.7, "REAR+REAR_D", "black frame", 0.4),
        hgt=photo(28.6, "REAR+REAR_D", "black frame", 0.5),
        protrude=photo(2.0, "REAR+NI_BACK", "frame in front of the wall", 0.7),
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        mouth_w=photo(16.5, "REAR", "opening, standing upright", 0.4),
        mouth_h=photo(23.6, "REAR", "opening", 0.5),
        pin_w=std(2.0, IEC, "three flat pins", 0.1),
        pin_h=std(4.0, IEC, "three flat pins", 0.1),
    ),
    profile=dict(
        kind="frame",
        solids=[
            dict(
                xy=rr(23.7, 28.6, 0.8),
                holes=[[[-8.2, -11.8], [4.6, -11.8], [8.2, -8.2], [8.2, 8.2], [4.6, 11.8], [-8.2, 11.8]]],
                h=14,
                at=[0, 0, -12],
                colour="#19191a",
            ),
            dict(box=[17, 24, 0.5], at=[0, 0, -12.4], colour="#0b0b0c"),
        ]
        + [
            dict(box=[4.0, 2.0, 11], at=[x, y, -12], colour="#d2d3d5", metal=True)
            for x, y in ((-2.0, -7.0), (2.0, 0), (-2.0, 7.0))
        ],
        c="photo",
        src="REAR+REAR_D",
        tol=0.5,
        base="face of the rear wall; y down",
    ),
    material="black plastic, plated pins",
    colour="#19191a",
    finish="satin black",
    detail=["The inlet stands on end: the two cut corners point to the right as you look at the rear."],
    refs=[("REAR", "close"), ("REAR_D", "place"), ("NI_BACK", "how far it stands out")],
    build=["Frame with a deep opening and three flat pins."],
    standard=IEC,
)
P.part(
    "power_switch",
    "Mains rocker switch",
    "switch",
    dict(
        w=photo(20.3, "REAR", "black frame", 0.4),
        hgt=photo(14.8, "REAR", "black frame", 0.5),
        protrude=photo(3.6, "REAR+NI_BACK", "raised half of the rocker", 1),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(rocker_w=photo(16.0, "REAR", "rocker", 0.4), rocker_h=photo(11.3, "REAR", "rocker", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=rr(20.3, 14.8, 0.8), holes=[rr(16.2, 11.5, 0.4)], h=3.5, at=[0, 0, -2], colour="#19191a"),
            dict(box=[16.2, 11.5, 0.5], at=[0, 0, -2.5], colour="#0b0b0c"),
            dict(pts=[[-8.0, 3.6], [-8.0, -2], [8.0, -2], [8.0, 0.6], [0, 1.2]], d=11.2, axis=[0, 0, 1], colour="#141415"),
        ],
        c="photo",
        src="REAR+NI_BACK",
        tol=0.6,
        base="face of the rear wall; y down",
    ),
    material="black plastic",
    colour="#19191a",
    finish="satin black",
    detail=[
        "White signs on the rocker: a bar on the left half, a ring on the right half (seen from behind).",
        "Below it stands the mains inlet; the two frames nearly touch.",
    ],
    motion=dict(kind="rock", axis="z", positions=2),
    refs=[("REAR", "close"), ("REAR_D", "place"), ("NI_BACK", "at an angle")],
    build=["Frame with a rocker, one half raised."],
    standard="rocker_13x19",
)


def knurl(n, r, z0, z1):
    return [
        dict(
            box=[0.4, 0.5, rnd(z1 - z0)],
            at=[rnd(r * math.sin(2 * math.pi * i / n)), rnd(-r * math.cos(2 * math.pi * i / n)), z0],
            turn=rnd(360 * i / n, 1),
            colour="#aeb0b2",
            metal=True,
        )
        for i in range(n)
    ]


P.part(
    "gnd_post",
    "Ground post",
    "terminal",
    dict(
        dia=photo(11.4, "REAR+REAR_D", "knurled head", 0.3),
        protrude=photo(8.5, "REAR", "flat end in front of the wall, two posts 8.3 and 8.7", 0.7),
    ),
    look=dict(type="terminal", style="gnd"),
    dims=dict(front_dia=photo(10.9, "REAR", "flat end inside the bevel", 0.3), knurls=est(40, "fine knurl, not counted", 10)),
    profile=dict(
        kind="turned with a knurl",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [5.0, 0],
                    [5.0, 1.2],
                    [3.0, 1.2],
                    [3.0, 2.2],
                    [5.4, 2.2],
                    [5.6, 2.5],
                    [5.6, 7.8],
                    [5.3, 8.5],
                    [0, 8.5],
                ],
                colour="#c3c4c6",
                metal=True,
            )
        ]
        + knurl(40, 5.55, 2.6, 7.4),
        c="photo",
        src="REAR+NI_BACK",
        tol=0.7,
        base="face of the rear wall",
    ),
    material="metal, nickel plated",
    colour="#c3c4c6",
    finish="bright, knurled edge, flat polished end",
    refs=[("REAR", "both posts, close"), ("NI_BACK", "at an angle"), ("REAR_D", "places")],
    build=["Turned head with a fine knurl over a thin neck."],
    unknown=["neck under the head"],
)
P.part(
    "kensington",
    "Security slot",
    "socket",
    dict(w=photo(6.8, "REAR", "slot", 0.3), hgt=photo(2.8, "REAR", "slot", 0.3), protrude=est(0.05, "opening in the wall", 0.1)),
    look=dict(type="socket", style="kensington"),
    dims=dict(slot_w=std(7.0, KEN, "standard opening", 0.3), slot_h=std(3.0, KEN, "standard opening", 0.3)),
    profile=dict(
        kind="dark opening",
        solids=[dict(box=[6.8, 2.8, 0.3], r=0.9, at=[0, 0, -2.5], colour=HOLE)],
        c="photo",
        src="REAR",
        tol=0.3,
        base="face of the rear wall",
    ),
    material="opening in the wall",
    colour=HOLE,
    finish="dark",
    refs=[("REAR", "slot and lock sign, close"), ("REAR_D", "place"), ("NI_BACK", "at an angle")],
    build=["Cut the slot with round corners."],
    standard=KEN,
)
P.part(
    "xf_switch",
    "XF REVERSE slide switch",
    "switch",
    dict(
        w=photo(9.4, "FRONT", "opening", 0.4),
        hgt=photo(5.0, "FRONT", "opening", 0.3),
        protrude=photo(4.0, "FRONT", "round slider before the wall", 1),
    ),
    look=dict(type="switch", style="slide"),
    dims=dict(slider_dia=photo(5.0, "FRONT", "round slider", 0.3), step=photo(4.2, "FRONT_D", "from OFF to ON", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[9.3, 4.9, 0.4], r=2.4, at=[0, 0, -3], colour="#060607"),
            dict(rz=[[0, -2.8], [2.45, -2.8], [2.45, 3.6], [2.1, 4.0], [0, 4.0]], at=[2.0, 0, 0], colour="#e3e3e0"),
        ],
        c="photo",
        src="FRONT",
        tol=0.6,
        base="face of the front wall; drawn on ON",
    ),
    material="white plastic slider",
    colour="#e3e3e0",
    finish="satin white",
    motion=dict(kind="slide", axis="x", positions=2, travel_mm=photo(4.2, "FRONT_D", "two places", 0.5)),
    refs=[("FRONT", "close"), ("FRONT_D", "place"), ("M38", "drawing"), ("REN_FRONT", "front")],
    build=["Slot with round ends and a round white pin."],
)
P.part(
    "curve_knob",
    "XF CURVE knob",
    "knob",
    dict(
        dia=photo(12.0, "FRONT", "knob; its opening is 12.9", 0.4),
        protrude=photo(3.1, "FRONT", "flat front before the wall", 1),
        top_dia=photo(11.0, "FRONT", "flat front", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#2a2a2c"),
    dims=dict(
        recess_dia=photo(12.9, "FRONT", "opening in the wall", 0.3),
        pointer_w=photo(1.2, "FRONT", "white line", 0.2),
        pointer_len=photo(5.0, "FRONT", "white line on the front, it goes on over the edge", 0.5),
    ),
    profile=dict(
        kind="turned",
        solids=[dict(rz=[[0, -5], [6.0, -5], [6.0, 1.9], [5.5, 3.1], [0, 3.1]], colour="#2a2a2c")]
        + turned_strip([[6.0, 0.3], [6.0, 1.9], [5.5, 3.1], [0.4, 3.1]], 1.2),
        c="photo",
        src="FRONT",
        tol=0.6,
        base="face of the front wall",
    ),
    material="plastic",
    colour="#2a2a2c",
    finish="matt dark grey, white pointer",
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual range", 20)),
    refs=[("FRONT", "close"), ("FRONT_D", "place"), ("M38", "drawing")],
    build=["Low turned knob in a round opening, white line on its front."],
    unknown=["part inside the wall"],
)


def crosshead(dia, proud):
    r = dia / 2
    return [
        dict(rz=[[0, 0], [r, 0], [r, proud * 0.35], [r * 0.75, proud * 0.85], [r * 0.4, proud], [0, proud]], colour="#161617")
    ] + [dict(box=[a, b, 1], at=[0, 0, proud - 0.45], colour="#060607", cut=True) for a, b in ((0.8, 2.6), (2.6, 0.8))]


P.part(
    "screw_wall",
    "Cross-head screw of the rear wall",
    "screw",
    dict(dia=photo(5.0, "REAR", "eight screws", 0.3), h=photo(1.2, "REAR+NI_BACK", "low round head", 0.5)),
    look=dict(type="screw"),
    profile=dict(
        kind="turned head with a cross", solids=crosshead(5.0, 1.2), c="photo", src="REAR", tol=0.4, base="face of the rear wall"
    ),
    material="steel, black",
    colour="#161617",
    finish="satin black",
    refs=[("REAR", "eight screws, close"), ("NI_BACK", "beside the XLR sockets"), ("REN_BACK", "rear")],
    build=["Low round head with a cross."],
    unknown=["thread"],
)

# ---- 11. places: case ------------------------------------------------------------------------------------------------------------
P.place("case_shell", "case", CX, CY, 0, note="heights in its outline count from the desk")
P.place(
    "inner_chassis", "inner_chassis", CX, photo(187.6, "REN", "middle between the two strips", 0.3), H - 1.45 - 1.2, parent="case"
)
P.place("centre_plate", "centre_plate", CX, photo(187.6, "REN", "y 14.4 to 360.8", 0.3), H - 1.45, parent="case")
for n, x in (("left", 27.18), ("right", 244.82)):
    P.place(
        "side_plate",
        f"side_plate_{n}",
        photo(x, "REN", "middle of the plate", 0.2),
        photo(187.6, "REN", "y 14.4 to 360.8", 0.3),
        H + SIDE_UP - 1.75,
        parent="case",
        mirror=True if n == "right" else None,
    )
for n, x in (("left", 1.6), ("right", 270.4)):
    P.place("end_frame", f"end_frame_{n}", x, CY, 46.55, face=n, parent="case", mirror=True if n == "right" else None)
    P.place("end_panel", f"end_panel_{n}", x, CY, 46.55, face=n, parent="case", mirror=True if n == "right" else None)
for i, (x, y) in enumerate(((35.9, 52.3), (236.1, 52.3), (35.9, 324.0), (236.1, 324.0))):
    P.place(
        "foot",
        f"foot_{i + 1}",
        photo(x, "REN_BACK+REN_FRONT", "x 8.4 to 63.4 and its mirror image", 2),
        est(y, "middle between the two ridges on the end wall", 4),
        0,
        parent="case",
        mirror=True if x < 100 else None,
    )

# ---- 12. places: top -------------------------------------------------------------------------------------------------------------
at = lambda x, y, src="REN+TOP", tol=0.2, how="ring or key, photo and render agree": (
    photo(x, src, how, tol),
    photo(y, src, how, tol),
)
SIDEZ, SIDEKEY = dict(z_base=H + SIDE_UP), dict(z_base=H + 0.65)  # side plates; round keys there reach 2.0 above the gloss plate
XL, XR, XA, XB, XM = 27.0, 245.0, 83.4, 188.6, 136.0
for s, x, names in (
    ("strip_left", XL, ("volume", "VOLUME", "AUX / MIC level", "tone", "TONE", "MIC tone")),
    ("strip_right", XR, ("master", "MASTER", "MASTER level", "booth", "BOOTH", "BOOTH level")),
):
    k1, l1, n1, k2, l2, n2 = names
    d = "C" if x == XL else "D"
    ch = "A" if x == XL else "B"
    f = f"fx_{ch.lower()}"
    P.put("knob_small", f"{s}.{k1}", at(x, 33.2), s, n1, label=l1, **SIDEZ)
    P.put("knob_small", f"{s}.{k2}", at(x, 63.2), s, n2, label=l2, **SIDEZ)
    P.put("knob_small", f"{f}.dw", at(x, 108.2), f, f"Macro FX dry / wet, channel {ch}", label="D/W", **SIDEZ)
    P.put("knob_small", f"{f}.fx", at(x, 138.2), f, f"Macro FX, channel {ch}", label="FX", **SIDEZ)
    P.put(
        "key_on",
        f"{f}.on",
        at(XM + (x - XM) * 1.0025, 160.05, "EFF+REN", 0.3),
        f,
        f"Macro FX on, channel {ch}",
        cap_text="ON",
        label="PRE / POST",
        light="#f59a1e",
        **SIDEZ,
    )
    P.put("knob_small", f"{s}.deck_{d.lower()}", at(x, 194.4), s, f"DECK {d} level", label=f"DECK {d}", **SIDEZ)
    P.put(
        "deck_label",
        f"{s}.deck_{d.lower()}_label",
        at(26.7 if x == XL else 245.05, 208.1, "AUX+REN"),
        s,
        f"Label DECK {d}",
        z_base=H - 1.45,
    )
    P.put(
        "encoder",
        f"loop_{ch.lower()}.loop",
        at(x, 228.3),
        f"loop_{ch.lower()}",
        f"Loop size and move, deck {ch}",
        label="LOOP",
        **SIDEZ,
    )
    c = f"cue_{ch.lower()}"
    k = lambda dx: x + dx
    left, right = ("C", "A") if x == XL else ("B", "D")
    for n, dx in ((left, -6.8), (right, 6.8)):
        P.put(
            "key_round",
            f"{c}.deck_{n.lower()}",
            at(k(dx) + (-0.2 if x == XL else 0.3), 254.6, "CUE+COL+REN"),
            c,
            f"Cue keys work on deck {n}",
            cap_text=n,
            **SIDEKEY,
        )
    for i, y in enumerate((272.6, 291.4, 310.4, 329.0)):
        P.put(
            "pad",
            f"{c}.key_{i + 1}",
            at(26.85 if x == XL else 244.95, y, "CUE+COL+REN", 0.3),
            c,
            f"Cue key {i + 1}",
            cap_text=str(i + 1),
            light=("#ff5a5a", "#f2ee3c", "#35eef0", "#e04cf5")[i],
            **SIDEZ,
        )
    P.put(
        "key_flux",
        f"{c}.flux",
        at(26.85 if x == XL else 244.95, 348.75, "FLUX+CUE+REN", 0.3),
        c,
        f"FLUX, with SHIFT: TAP, deck {ch}",
        cap_text="FLUX",
        label="TAP",
        light="#f59a1e",
        **SIDEZ,
    )
P.put(
    "key_round",
    "strip_left.mic",
    at(40.5, 44.05, "MIC+REN", 0.4),
    "strip_left",
    "Microphone on",
    cap_icon="microphone",
    **SIDEKEY,
)
for ch, x in (("a", XA), ("b", XB)):
    m, C = f"ch_{ch}", ch.upper()
    s = 1 if ch == "a" else -1
    P.put("toggle", f"{m}.phono_line", at(x, 25.6, "HEAD+TOP", 0.4), m, f"PH / LN, channel {C}", label="PH", sublabel="LN")
    P.put(
        "key_round",
        f"{m}.traktor",
        at(x + s * 21.05, 25.6, "HEAD+REN", 0.25),
        m,
        f"Channel {C} plays from the computer",
        cap_icon="ring with a cross (maker sign, leave blank)",
    )
    for k, y, n in (("gain", 48.2, "GAIN"), ("hi", 78.2, "HI"), ("mid", 108.2, "MID"), ("low", 138.2, "LOW")):
        P.put("knob_small", f"{m}.{k}", at(x, y), m, f"{n}, channel {C}", label=n)
    P.put("knob_filter", f"{m}.filter", at(x, 168.2), m, f"FILTER, channel {C}", label="FILTER")
    for i, dx in ((1, -13.5), (2, 13.5)):
        P.put(
            "key_round",
            f"{m}.fx_{i}",
            at(x + dx, 194.45),
            m,
            f"Effect unit {i} to channel {C}",
            cap_text=str(i),
            group_label="FX" if i == 1 else None,
        )
    P.put(
        "display_loop",
        f"loop_{ch}.display",
        at(90.3 if ch == "a" else 181.7, 225.65, "DISP+PEG+REN"),
        f"loop_{ch}",
        f"Loop size, deck {C}",
        z_base=H - 2.0,
    )
    fx = 90.35 if ch == "a" else 181.65
    P.put(
        "fader_cap",
        f"{m}.fader",
        (photo(fx, "PEG", "middle of the slot", 0.15), photo(277.5, "PEG", "middle of the scale; it moves", 0.3)),
        m,
        f"Channel fader {C}",
        slot=dict(x=fx, y0=250.5, y1=303.9, w=2.4),
        scale=dict(x0=rnd(fx - 11.8), x1=rnd(fx + 11.8), y0=256.7, y1=298.3, ticks=8),
    )
P.put(
    "window_state",
    "centre.window",
    at(XM, 30.86, "NAV+HEAD+REN"),
    "centre",
    "State window: warning, USB, record",
    z_base=H - 0.05,
)
for k, x, t, n in (("snap", 122.45, "S", "Snap"), ("settings", XM, None, "Settings"), ("quantize", 149.5, "Q", "Quantize")):
    P.put(
        "key_round",
        f"centre.{k}",
        at(x, 34.2, "NAV+HEAD+REN"),
        "centre",
        n,
        **(dict(cap_text=t) if t else dict(cap_icon="gear wheel")),
    )
P.put("encoder", "browse.browse", at(XM, 63.2), "browse", "BROWSE: turn and push", label="BROWSE")
for k, x in (("a", 122.5), ("b", 149.5)):
    P.put(
        "key_round",
        f"browse.load_{k}",
        at(x, 82.1, "EQ+NAV+REN"),
        "browse",
        f"LOAD to deck {k.upper()}, with SHIFT: DUPLICATE",
        cap_text=k.upper(),
        **(dict(group_label="LOAD") if k == "a" else {}),
    )
    P.put(
        "key_round",
        f"phones.cue_{k}",
        at(x, 160.9, "EQ+REL+REN"),
        "phones",
        f"Headphone cue, channel {k.upper()}, with SHIFT: deck {'C' if k == 'a' else 'D'}",
        cap_text=k.upper(),
    )
    P.put(
        "key_round",
        f"centre.rel_{k}",
        at(x, 183.45, "REL+REN"),
        "centre",
        f"REL / INTL, deck {k.upper()}",
        cap_text=k.upper(),
        **(dict(group_label="REL / INTL") if k == "a" else {}),
    )
    P.put(
        "key_round",
        f"centre.sync_{k}",
        at(x - 0.1, 205.95, "REL+REN"),
        "centre",
        f"SYNC, deck {k.upper()}",
        cap_text=k.upper(),
        **(dict(group_label="SYNC") if k == "a" else {}),
    )
P.put("knob_small", "phones.volume", at(XM, 108.2), "phones", "Headphone volume", label="HP VOLUME")
P.put("knob_small", "phones.cue_mix", at(XM, 138.2), "phones", "Headphone mix: cue or master", label="CUE MIX")
P.put("key_shift", "centre.shift", at(135.95, 225.7, "DISP+PEG+REN", 0.25), "centre", "SHIFT", cap_text="SHIFT")
P.put("window_meter", "centre.meter_window", at(XM, 277.4, "PEG+DISP+REN"), "centre", "Level meter window", z_base=H - 0.05)
P.put(
    "meter_bars",
    "centre.meter",
    at(135.9, 277.63, "PEG+DISP"),
    "centre",
    "Level: A, C, master left and right, D, B",
    z_base=H - 2.35,
    leds=dict(
        count=7,
        pitch=6.8,
        y0=257.2,
        columns=[122.35, 134.35, 137.35, 149.45],
        w=1.5,
        d=5.15,
        colors=["#f5b81e"] * 3 + ["#2f8fe6"] * 4,
    ),
)
P.put(
    "cross_cap",
    "centre.crossfader",
    (photo(XM, "PEG", "middle of the scale; it moves", 0.2), photo(334.85, "PEG", "middle of the slot", 0.2)),
    "centre",
    "Crossfader",
    slot=dict(y=334.85, x0=109.3, x1=162.6, w=2.6),
)

# ---- 13. places: rear and front --------------------------------------------------------------------------------------------------
wall = lambda x, z, src="REAR_D+REAR", tol=0.4: (
    drw(x, src, "manual picture, checked on the solved photo", tol),
    drw(z, src, "manual picture, checked on the solved photo; above the desk", tol + 0.1),
)
for k, (x, z) in RCA.items():
    n = dict(
        main="MAIN OUT",
        b_line="Channel B, LINE",
        b_phono="Channel B, PHONO",
        a_line="Channel A, LINE",
        a_phono="Channel A, PHONO",
        aux="AUX",
    )[k[:-2]]
    red = k.endswith("r")
    P.put(
        "rca_red" if red else "rca_white",
        f"rear.{k}",
        wall(x, z),
        "rear",
        f"{n}, {'right' if red else 'left'}, RCA",
        face="rear",
        label="R" if red else "L",
    )
for k, n in (("xlr_r", "right"), ("xlr_l", "left")):
    P.put(
        "xlr_male",
        f"rear.{k}",
        wall(*XLR[k]),
        "rear",
        f"MAIN OUT {n}, XLR",
        face="rear",
        label="R" if n == "right" else "L",
        **(dict(group_label="MAIN OUT") if n == "right" else {}),
    )
for k, n, l in (("booth_l", "BOOTH left", "BOOTH"), ("booth_r", "BOOTH right", None), ("mic", "MIC", "MIC")):
    P.put("jack_trs", f"rear.{k}", wall(*TRS[k], tol=0.6), "rear", n + ", 6.35 mm", face="rear", **(dict(label=l) if l else {}))
P.put("power_switch", "rear.power", wall(252.85, 56.8), "rear", "ON / OFF", face="rear", label="ON / OFF")
P.put("iec_inlet", "rear.mains", wall(252.85, 33.3), "rear", "Mains inlet", face="rear", label="115 - 230 V~")
P.put("usb_b", "rear.usb", wall(226.2, 27.8), "rear", "USB to the computer", face="rear", label="USB")
for i, z in ((1, 35.4), (2, 25.8)):
    P.put(
        "usb_a",
        f"rear.usb_hub_{i}",
        wall(206.1, z, tol=0.6),
        "rear",
        f"USB HUB, socket {i}",
        face="rear",
        **(dict(label="USB HUB") if i == 1 else {}),
    )
for k, x in (("b", 91.35), ("a", 59.35)):
    P.put(
        "gnd_post",
        f"rear.gnd_{k}",
        wall(x, 75.2),
        "rear",
        f"GND, channel {k.upper()}",
        face="rear",
        **(dict(label="GND") if k == "b" else {}),
    )
P.put("kensington", "rear.lock", wall(26.3, 75.2), "rear", "Security slot", face="rear")
for i, (x, z) in enumerate(
    ((191.9, 44.3), (172.4, 24.8), (167.0, 44.4), (147.5, 24.6), (130.4, 35.8), (92.0, 35.8), (60.5, 35.8), (27.0, 35.9))
):
    P.place(
        "screw_wall",
        f"rear_screw_{i + 1}",
        photo(x, "REAR", "middle of the head on the flattened wall", 0.4),
        0,
        photo(z, "REAR", "middle of the head on the flattened wall", 0.5),
        face="rear",
        parent="case",
    )
fw = lambda x, z=27.9, tol=0.3: (
    drw(x, "FRONT_D+FRONT", "manual picture, checked on the solved photo", tol),
    photo(
        z,
        "FRONT+T1+REN_FRONT",
        "above the desk; words stand 0.7 lower than in the manual picture in the solved photo and in the maker view",
        0.5,
    ),
)
P.put("xf_switch", "front.xf_reverse", fw(171.7), "front", "XF REVERSE, OFF / ON", face="front", label="XF REVERSE")
P.put("curve_knob", "front.xf_curve", fw(199.7), "front", "XF CURVE", face="front", label="XF CURVE")
P.put("jack_mini", "front.phones_mini", fw(225.8), "front", "PHONES, 3.5 mm", face="front", label="PHONES")
P.put("jack_trs", "front.phones", fw(244.9), "front", "PHONES, 6.35 mm", face="front")


# ---- 14. printing on the top -----------------------------------------------------------------------------------------------------
def say(t, r, src="REN+TOP", color=WHITE, **k):
    P.text(t, [rnd(v) for v in r], src, color=color, **k)


SL = dict(level=0.3)


def ring(x, y, r, src="REN+TOP", split=True, full=False, **k):
    g = 3.4 if split else 0
    a = [dict(a0=0, a1=360)] if full else [dict(a0=g, a1=159), dict(a0=-159, a1=-g)] if split else [dict(a0=-159, a1=159)]
    ro = r + 0.41
    P.print(
        "printed_arc",
        [rnd(x - ro), rnd(y - ro), rnd(x + ro), rnd(y + ro)],
        src,
        centre=[x, y],
        r_outer=rnd(ro),
        w_centre=0.82,
        w_ends=0.82,
        color=WHITE,
        arcs=a,
        note="ring round the knob; degrees from the rear edge, clockwise",
        **k,
    )


def field(x0, y0, x1, y1, title, src="REN+TOP+EFF", **k):
    P.print(
        "printed_box",
        [x0, y0, x1, y1],
        src,
        color=FIELD,
        fill=FIELD,
        corner_r=1.0,
        title=title,
        note="filled field, blue grey",
        **k,
    )


for x, t in ((XL, "left"), (XR, "right")):
    field(rnd(x - 13.47), 96.77, rnd(x + 13.47), 173.31, f"macro effect field, {t}", **SL)
    field(rnd(x - 13.67), 246.31, rnd(x + 13.67), 339.86, f"cue key field, {t}", src="REN+CUE", **SL)
field(112.05, 42.90, 159.95, 91.07, "browse field")
field(112.05, 92.97, 159.95, 170.85, "headphone field")
for x in (XL, XR):
    for y, split in ((33.2, False), (63.2, x == XL), (108.2, True), (138.2, True), (194.4, False)):
        ring(x, y, 8.51, split=split, **SL)
    ring(x, 228.3, 10.56, full=True, **SL)
for x in (XA, XB):
    for y in (48.2, 78.2, 108.2, 138.2):
        ring(x, y, 8.51)
    ring(x, 168.2, 10.56)
ring(XM, 63.2, 10.56, full=True)
ring(XM, 108.2, 8.51, split=False)
ring(XM, 138.2, 8.51)
for t, r, c in (
    ("AUX/MIC", (20.7, 18.1, 33.7, 20.85), DIM),
    ("VOLUME", (21.5, 44.5, 32.65, 47.35), WHITE),
    ("TONE", (23.5, 74.7, 30.5, 77.5), WHITE),
    ("MACRO FX", (20.0, 92.15, 34.3, 94.9), DIM),
    ("D/W", (23.7, 119.55, 30.2, 122.3), WHITE),
    ("FX", (25.4, 149.6, 28.5, 152.3), WHITE),
    ("PRE / POST", (19.4, 168.15, 34.65, 170.95), DIM),
    ("LOOP", (41.05, 217.95, 46.05, 220.15), WHITE),
    ("SIZE", (41.75, 221.0, 45.9, 223.25), WHITE),
    ("ACT", (42.4, 233.85, 45.9, 236.05), DIM),
    ("MOVE", (40.7, 236.85, 45.85, 239.1), DIM),
    ("TAP", (24.7, 356.1, 29.55, 358.85), DIM),
    ("OUTPUT", (239.7, 18.2, 250.25, 21.0), DIM),
    ("MASTER", (239.8, 44.65, 250.55, 47.4), WHITE),
    ("BOOTH", (240.7, 74.6, 249.65, 77.3), WHITE),
    ("MACRO FX", (238.0, 92.35, 252.1, 95.1), DIM),
    ("D/W", (241.8, 119.55, 248.3, 122.3), WHITE),
    ("FX", (243.4, 149.65, 246.65, 152.45), WHITE),
    ("PRE / POST", (237.2, 168.5, 252.5, 171.35), DIM),
    ("LOOP", (225.35, 217.95, 230.35, 220.15), WHITE),
    ("SIZE", (225.4, 221.0, 229.55, 223.25), WHITE),
    ("ACT", (225.5, 233.85, 229.0, 236.05), DIM),
    ("MOVE", (225.6, 236.95, 230.8, 239.15), DIM),
    ("TAP", (242.25, 356.2, 247.15, 359.0), DIM),
):
    say(t, r, color=c, **SL)
for t, r, c in (
    ("A", (62.0, 24.35, 65.1, 29.65), DIM),
    ("PH", (71.85, 24.4, 75.2, 27.2), WHITE),
    ("LN", (91.1, 24.45, 94.35, 27.1), WHITE),
    ("GAIN", (79.9, 59.4, 86.55, 62.2), WHITE),
    ("HI", (81.7, 89.4, 84.9, 92.2), WHITE),
    ("MID", (80.6, 119.55, 86.05, 122.35), WHITE),
    ("LOW", (80.25, 149.5, 86.3, 152.3), WHITE),
    ("FILTER", (78.6, 181.95, 88.0, 184.8), WHITE),
    ("FX", (81.7, 193.3, 84.9, 196.0), WHITE),
    ("B", (207.0, 24.35, 209.95, 29.65), DIM),
    ("PH", (177.7, 24.4, 181.05, 27.2), WHITE),
    ("LN", (196.7, 24.4, 199.85, 27.1), WHITE),
    ("GAIN", (185.2, 59.4, 191.75, 62.2), WHITE),
    ("HI", (187.3, 89.45, 190.0, 92.2), WHITE),
    ("MID", (186.05, 119.55, 191.2, 122.35), WHITE),
    ("LOW", (185.65, 149.6, 191.35, 152.3), WHITE),
    ("FILTER", (183.9, 182.0, 193.25, 184.8), WHITE),
    ("FX", (186.95, 193.3, 190.1, 196.0), WHITE),
    ("BROWSE", (130.15, 45.45, 141.8, 48.2), WHITE),
    ("LOAD", (132.55, 80.65, 139.4, 83.4), WHITE),
    ("DUPLICATE", (128.55, 85.8, 143.3, 88.45), DIM),
    ("HP VOLUME", (128.1, 119.5, 143.8, 122.25), WHITE),
    ("CUE MIX", (130.1, 149.5, 141.6, 152.25), WHITE),
    ("C / D", (132.8, 165.0, 139.2, 167.7), DIM),
    ("REL / INTL", (128.95, 181.95, 142.87, 184.7), WHITE),
    ("SYNC", (132.45, 204.45, 139.55, 207.2), WHITE),
):
    say(t, r, color=c)


def icon(what, x0, y0, x1, y1, src, color=WHITE, **k):
    P.print("printed_icon", [x0, y0, x1, y1], src, icon=what, color=color, **k)


def bullet(x, y, dot, color, **k):
    P.print(
        "printed_arc",
        [rnd(x - 1.05), rnd(y - 1.05), rnd(x + 1.05), rnd(y + 1.05)],
        "REN+AUX",
        centre=[x, y],
        r_outer=1.05,
        w_centre=0.32,
        w_ends=0.32,
        color=color,
        arcs=[dict(a0=0, a1=360)],
        note="small ring" + (" with a dot: push" if dot else ": turn"),
        **k,
    )
    if dot:
        P.print(
            "printed_dots",
            [rnd(x - 0.4), rnd(y - 0.4), rnd(x + 0.4), rnd(y + 0.4)],
            "REN+AUX",
            points=[[x, y]],
            dot_mm=0.75,
            color=color,
            **k,
        )


for x, y, dot, c in (
    (39.0, 219.1, 1, WHITE),
    (39.7, 222.1, 0, WHITE),
    (40.5, 235.0, 1, DIM),
    (38.8, 238.0, 0, DIM),
    (232.3, 219.15, 1, WHITE),
    (231.6, 222.35, 0, WHITE),
    (230.9, 235.1, 1, DIM),
    (232.75, 238.05, 0, DIM),
):
    bullet(x, y, dot, c, **SL)
icon("headphones", 153.65, 95.4, 156.9, 98.3, "REN+EQ")
icon("headphones between two lines", 134.2, 158.9, 137.6, 162.45, "REN+EQ+REL")
for a, b in ((128.9, 132.9), (138.8, 142.8)):
    P.print("printed_line", [a, 160.45, b, 160.95], "EQ+REL", points=[[a, 160.7], [b, 160.7]], line_mm=0.5, color=WHITE)
for x, s in ((XA, 1), (XB, -1)):
    P.print(
        "printed_path",
        [min(x, x + s * 21.05), 19.2, max(x, x + s * 21.05), 21.0],
        "HEAD+REN",
        points=[[rnd(x - s * 0.1), 20.95], [rnd(x - s * 0.1), 19.45], [rnd(x + s * 21.05), 19.45], [rnd(x + s * 21.05), 20.95]],
        line_mm=0.5,
        color=DIM,
        note="bracket from the toggle switch to the round key",
    )
for fx in (90.35, 181.65):  # scale of the channel faders
    for q in (-1, 1):
        P.print(
            "printed_lines",
            [rnd(min(fx + q * 2.24, fx + q * 11.8)), 256.35, rnd(max(fx + q * 2.24, fx + q * 11.8)), 298.65],
            "PEG",
            points=[[rnd(fx + q * 11.8), y, rnd(fx + q * 2.0), y] for y in (256.68, 298.29)]
            + [[rnd(fx + q * 2.24), 256.68, rnd(fx + q * 2.24), 298.29]],
            line_mm=0.75,
            color=WHITE,
            note="end lines and the line beside the slot",
        )
        P.print(
            "printed_lines",
            [rnd(min(fx + q * 8.1, fx + q * 11.8)), 262.3, rnd(max(fx + q * 8.1, fx + q * 11.8)), 292.7],
            "PEG",
            points=[
                [rnd(fx + q * 8.1), rnd(256.68 + 5.944 * i), rnd(fx + q * 11.8), rnd(256.68 + 5.944 * i)] for i in range(1, 7)
            ],
            line_mm=0.6,
            color=WHITE,
            note="marks of the scale",
        )
for q in (-1, 1):  # scale of the crossfader
    y = rnd(334.85 + q * 2.35)
    far = rnd(334.85 + q * 11.75)
    tip = rnd(334.85 + q * 5.6)
    P.print(
        "printed_lines",
        [114.7, min(y, far), 157.3, max(y, far)],
        "PEG",
        points=[[115.13, y, 156.87, y], [115.13, y, 115.13, far], [156.87, y, 156.87, far]],
        line_mm=0.75,
        color=WHITE,
        note="line beside the slot with its two end lines",
    )
    P.print(
        "printed_lines",
        [120.2, min(y, tip), 151.8, max(y, tip)],
        "PEG",
        points=[[x, y, x, tip] for x in (120.5, 125.75, 131.0, 141.0, 146.25, 151.5)],
        line_mm=0.6,
        color=WHITE,
        note="marks of the scale",
    )
F = dict(level=-2.3)  # film under the meter window
for t, r, c in (
    ("A", (121.4, 248.95, 123.15, 251.75), WHITE),
    ("C", (129.45, 248.95, 131.1, 251.75), WHITE),
    ("MST", (132.95, 248.95, 138.6, 251.75), WHITE),
    ("D", (140.5, 248.95, 142.2, 251.75), WHITE),
    ("B", (148.45, 248.95, 150.2, 251.75), WHITE),
    ("XF REVERSE", (128.1, 303.3, 143.8, 306.0), WHITE),
):
    say(t, r, "PEG+DISP", c, **F)
for i, t in enumerate(("CLIP", "+6", "+3", "0", "-3", "-6", "-15")):
    y = 257.25 + 6.8 * i
    w = (4.45, 3.0, 3.0, 1.15, 2.6, 2.6, 3.1)[i]
    for x in (128.45, 143.45):
        say(t, (x - w / 2, y - (0.95 if i == 0 else 1.03), x + w / 2, y + (0.95 if i == 0 else 1.03)), "PEG+DISP", DIM, **F)
S = dict(level=-2.2)
icon("warning triangle", 120.5, 23.5, 124.4, 27.1, "HEAD+NAV", "#ff3b30", note="red when lit", **S)
icon("USB fork", 133.7, 23.5, 138.1, 27.1, "HEAD+NAV", "#ff3b30", note="red when lit", **S)
P.print(
    "printed_arc",
    [147.5, 23.35, 151.4, 27.25],
    "HEAD+NAV",
    centre=[149.45, 25.3],
    r_outer=1.95,
    w_centre=1.5,
    w_ends=1.5,
    color="#ff3b30",
    arcs=[dict(a0=0, a1=360)],
    note="record sign: disc with a small hole, red when lit",
    **S,
)
for s, x, d in (("strip_left", 26.7, "C"), ("strip_right", 245.05, "D")):
    say(f"DECK {d}", (x - 4.65, 206.75, x + 4.65, 209.4), "AUX+REN", WHITE, level=-1.35)
INK = "#1b1c1e"
LEVEL = dict(key=2.1, flux=2.1, on=2.2, deck=2.0)  # keys on the raised side plates: their tops above the gloss plate


def on_key(t, id, x, y, w, h, src, color=INK):
    top = next((v for k, v in LEVEL.items() if id.split(".")[1].startswith(k) and id[:3] in ("cue", "fx_")), None)
    say(t, (x - w / 2, y - h / 2, x + w / 2, y + h / 2), src, color, on=id, **(dict(level=top) if top else {}))


for ch, x, s in (("a", 26.85, "strip_left"), ("b", 244.95, "strip_right")):
    for i, y in enumerate((272.6, 291.4, 310.4, 329.0)):
        on_key(str(i + 1), f"cue_{ch}.key_{i + 1}", x, y, 1.3 if i == 0 else 1.75, 3.6, "CUE+REN")
    on_key("FLUX", f"cue_{ch}.flux", x, 348.75, 8.6, 3.0, "FLUX+CUE")
    on_key("ON", f"fx_{ch}.on", XM + ((XL if ch == "a" else XR) - XM) * 1.0025, 160.05, 4.0, 3.6, "EFF+REN")
on_key("SHIFT", "centre.shift", 135.85, 225.7, 9.4, 3.5, "DISP+PEG+REN", "#dfe6ea")
ROUND = [
    ("cue_a.deck_c", "C", 20.0, 254.6),
    ("cue_a.deck_a", "A", 33.6, 254.6),
    ("cue_b.deck_b", "B", 238.5, 254.6),
    ("cue_b.deck_d", "D", 252.1, 254.6),
    ("ch_a.fx_1", "1", 69.9, 194.45),
    ("ch_a.fx_2", "2", 96.9, 194.45),
    ("ch_b.fx_1", "1", 175.1, 194.45),
    ("ch_b.fx_2", "2", 202.1, 194.45),
    ("centre.snap", "S", 122.45, 34.2),
    ("centre.quantize", "Q", 149.5, 34.2),
]
ROUND += [
    (f"{g}_{k}", k.upper(), x + dx, y)
    for k, x in (("a", 122.5), ("b", 149.5))
    for g, y, dx in (("browse.load", 82.1, 0), ("phones.cue", 160.9, 0), ("centre.rel", 183.45, 0), ("centre.sync", 205.95, -0.1))
]
for id, t, x, y in ROUND:
    on_key(t, id, x, y, 1.0 if t == "1" else 1.85, 3.1, "HEAD+EQ+REL+COL")
P.print("printed_icon", [38.9, 42.4, 42.1, 45.7], "MIC+REN", icon="microphone", color=INK, on="strip_left.mic", level=2.0)
P.print(
    "printed_icon", [133.9, 32.1, 138.1, 36.3], "NAV+HEAD", icon="gear wheel with eight teeth", color=INK, on="centre.settings"
)
for k, x in (("a", 104.45), ("b", 167.55)):
    P.brand(
        [rnd(x - 2.5), 23.1, rnd(x + 2.5), 28.1],
        "HEAD+REN",
        "software sign on the round key: draw a plain ring",
        on=f"ch_{k}.traktor",
    )
P.brand([6.7, 2.9, 110.5, 11.4], "REN+TOP", "software and model lettering on the rear strip", level=0.3)
P.brand([253.9, 2.3, 266.2, 11.7], "REN+TOP", "maker logo on the rear strip", level=0.3)

# ---- 15. printing on the walls (x as on the top, z above the desk) ------------------------------------------------------------------
R_ = dict(face="rear")


def rsay(t, x0, z0, x1, z1, **k):
    P.text(t, [x0, z0, x1, z1], "REAR_D+REAR", face="rear", color=WHITE, **k)


for t, *r in (
    ("ON / OFF", 220.25, 57.7, 232.05, 60.4),
    ("115 - 230 V~", 220.55, 52.2, 231.7, 54.0),
    ("50/60 Hz", 222.4, 49.2, 229.85, 51.1),
    ("0.5 - 0.75 A", 221.15, 46.15, 231.25, 48.1),
    ("USB HUB", 200.25, 42.75, 212.25, 45.45),
    ("USB", 223.5, 36.75, 228.8, 39.45),
    ("OUTPUT", 145.7, 63.5, 157.5, 66.25),
    ("MAIN OUT", 154.15, 57.7, 167.3, 60.4),
    ("BOOTH", 113.6, 57.7, 122.55, 60.4),
    ("R", 180.55, 49.55, 182.4, 52.6),
    ("L", 155.45, 49.55, 157.0, 52.6),
    ("L", 127.55, 41.4, 128.45, 43.25),
    ("R", 127.35, 27.4, 128.45, 29.25),
    ("L", 111.5, 46.4, 112.35, 48.2),
    ("R", 111.3, 27.25, 112.35, 29.15),
    ("GND", 72.7, 73.9, 78.05, 76.55),
    ("INPUT", 71.2, 63.5, 80.65, 66.2),
    ("LINE", 95.55, 57.65, 101.5, 60.25),
    ("PHONO", 78.75, 57.6, 88.1, 60.3),
    ("LINE", 63.9, 57.65, 69.85, 60.25),
    ("PHONO", 47.1, 57.6, 56.45, 60.3),
    ("B", 90.0, 49.55, 92.0, 52.6),
    ("A", 58.2, 49.55, 60.4, 52.6),
    ("L", 90.55, 41.4, 91.5, 43.2),
    ("R", 90.45, 27.25, 91.55, 29.2),
    ("L", 58.85, 41.4, 59.85, 43.2),
    ("R", 58.75, 27.25, 59.9, 29.2),
    ("AUX / MIC", 16.45, 63.45, 31.35, 66.2),
    ("AUX", 29.85, 57.6, 35.05, 60.25),
    ("MIC", 12.85, 57.6, 17.9, 60.3),
    ("L", 24.0, 41.4, 24.9, 43.2),
    ("R", 23.75, 27.25, 24.9, 29.2),
):
    rsay(t, *r)
for x0, x1 in ((220.25, 232.0), (129.25, 192.1), (112.25, 123.95), (77.75, 104.7), (45.8, 72.9), (26.7, 38.15), (10.4, 20.25)):
    P.print(
        "printed_line",
        [x0, 55.7, x1, 56.1],
        "REAR_D+REAR",
        face="rear",
        points=[[x0, 55.9], [x1, 55.9]],
        line_mm=0.4,
        color=WHITE,
    )
for t, x0, x1, gap in (
    ("OUTPUT", 109.4, 194.75, (144.7, 158.5)),
    ("INPUT", 43.05, 107.5, (70.2, 81.65)),
    ("AUX / MIC", 7.6, 41.1, (15.45, 32.35)),
):
    P.print(
        "printed_frame",
        [x0, 19.6, x1, 66.1],
        "REAR_D+REAR",
        face="rear",
        title=t,
        line_mm=0.5,
        corner_r=1.3,
        color=WHITE,
        gap=list(gap),
        note="the upper line is open where the word stands",
    )
P.print("printed_icon", [18.0, 73.65, 20.2, 76.8], "REAR_D+REAR", face="rear", icon="padlock (draw a plain one)", color=WHITE)
P.brand([170.95, 69.45, 264.05, 83.3], "REAR_D+REAR", "maker logo and maker name", face="rear")
for t, *r in (
    ("XF REVERSE", 162.95, 40.75, 179.5, 43.4),
    ("XF CURVE", 192.95, 40.75, 206.4, 43.4),
    ("PHONES", 230.5, 40.75, 241.5, 43.4),
    ("OFF", 162.05, 27.0, 165.35, 28.85),
    ("ON", 178.2, 27.0, 180.4, 28.85),
):
    P.text(t, r, "FRONT_D+FRONT", face="front", color=WHITE)
for x0, x1 in ((161.35, 181.1), (186.55, 212.2), (221.9, 250.05)):
    P.print(
        "printed_line",
        [x0, 38.8, x1, 39.2],
        "FRONT_D+FRONT",
        face="front",
        points=[[x0, 39.0], [x1, 39.0]],
        line_mm=0.4,
        color=WHITE,
    )
P.print(
    "printed_lines",
    [187.05, 26.95, 191.1, 28.95],
    "FRONT_D+FRONT",
    face="front",
    points=[
        [187.05, 28.7, 188.2, 28.65],
        [188.2, 28.65, 191.1, 27.1],
        [191.1, 28.7, 189.95, 28.65],
        [189.95, 28.65, 187.05, 27.1],
    ],
    line_mm=0.45,
    color=WHITE,
    note="sign for a soft curve: two crossing lines",
)
P.print(
    "printed_path",
    [208.15, 27.0, 211.65, 29.1],
    "FRONT_D+FRONT",
    face="front",
    points=[[208.35, 27.0], [208.35, 28.9], [211.45, 28.9], [211.45, 27.0]],
    line_mm=0.45,
    color=WHITE,
    note="sign for a sharp curve",
)
P.brand([2.6, 62.2, 131.9, 82.0], "FRONT+T1", "software logo and name", face="front")

# ---- 16. proof and words ---------------------------------------------------------------------------------------------------------
for src, name, what in (
    ("TOP", "top", "Photo of the whole top"),
    ("T1", "T1", "Photo from the front left"),
    ("EFF", "eff", "Photo of the left effect group"),
    ("HEAD", "head", "Photo of the head of the mixer"),
    ("MIC", "mic", "Photo of the microphone group"),
    ("PEG", "peg", "Photo of faders and meter"),
    ("COL", "col", "Photo of the lit keys"),
    ("REL", "rel", "Photo of REL / INTL and SYNC"),
    ("REAR", "back", "Photo of the rear wall"),
):
    if os.path.exists(f"{P.raw}/work/cam-{name}.json"):
        P.camera_file(src, f"work/cam-{name}.json", name=what)
if os.path.exists(f"{P.raw}/work/flat.json"):
    P.flat_file("REN", "work/flat.json", note="")
P.gaps = [
    "Underside: no picture was found. Shape of the feet from below, screws, vents and the rating label are open.",
    "Height: the two shops state 109 mm; the case and the knobs were measured on photos, the distance from the desk to the case only through the feet in two maker views (87.3 and 89.0 for the gloss plate). The plate is set to 88.1 so that the tallest knob ends at 109.",
    "Size and weight come from shop pages; neither the manual nor the setup guide states them and the maker's own product page is gone.",
    "The maker renders of 2012 show an early lettering (JUMPB for FLUX, SELECT for PRE / POST, headphones for the record sign); places were taken from them, words from photos of real units.",
    "Inside the unit only what shows with a plate taken off is known.",
]
P.brief = dict(
    summary="A 2+2 channel club mixer and Traktor controller of 2012: a black metal desk mixer with two brushed side plates, a high-gloss centre plate, tall black knobs, milky keys that glow in colour, two loop displays and matt end walls.",
    start_from="Traktor Kontrol S8: its knobs, fader caps, phono sockets and XLR sockets have nearly the same shapes. The case is its own.",
    new_shapes=[
        "Case with 2 mm bends above and below and an underside that rises toward both walls.",
        "End wall: rim, groove and textured panel with cut lower corners and small ridges beside the feet.",
        "Round key: black shouldered collar with a flush milky window.",
        "SHIFT key: milky rim round a dark field.",
        "Toggle switch: plain round metal bat leaning 30 degrees in a slot.",
    ],
)
P.play = [
    "PH / LN: chooses the phono or the line input of the channel; the round key beside it switches the channel to the computer.",
    "GAIN, HI, MID, LOW: level and equalizer of a channel.",
    "FILTER: low pass to the left, high pass to the right.",
    "FX 1, FX 2: send the channel to an effect unit.",
    "MACRO FX D/W, FX, ON: the built-in effect of a channel, with SHIFT before or behind the fader (PRE / POST).",
    "DECK C, DECK D: level of the two extra decks.",
    "LOOP: push sets a loop, turning changes its size; with SHIFT it moves the loop.",
    "C / A, B / D: choose the deck the four cue keys work on.",
    "Keys 1 to 4: cue points or samples. FLUX: flux mode, with SHIFT it taps the tempo.",
    "BROWSE: turn and push to choose tracks; LOAD A / B loads them, with SHIFT it duplicates the deck.",
    "CUE A / B: headphone cue, with SHIFT decks C / D. HP VOLUME and CUE MIX: headphone level and mix.",
    "S: snap, Q: quantize, gear wheel: settings.",
    "REL / INTL and SYNC: tempo source and sync of each deck.",
    "XF REVERSE: swaps the sides of the crossfader; XF CURVE: its curve.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
