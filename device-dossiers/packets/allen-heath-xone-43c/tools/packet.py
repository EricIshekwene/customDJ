"""Allen & Heath Xone:43C packet. Run from the packet folder:
     MEASURE_KIT=<kit folder> /home/user/envs/measure/bin/python tools/packet.py
Places come from the maker's panel drawing (5.07 px per mm) and rear drawing (5.9 px per mm) and were laid on thirteen photos of the 43C with
solved cameras. What only the 43C has (USB, X:LINK, USB buttons, CAUTION sign, orange sign) is measured on photos. The family pieces (knobs,
caps, keys, screws, sockets) are taken over from the packet of the Xone:23 (sources S_...), after a check on the 43C's own pictures.
x right, y toward the player, z up from the desk, h up from the top face."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
from kit import Shape

ID = "allen-heath-xone-43c"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. SOURCES -----------------------------------------------------------------------------------------------------------
UG, QS, XL, BRO = (
    "manual/XONE-43_me.pdf",
    "manual/download_291586.pdf",
    "manual/download_291587.pdf",
    "manual/Xone43-43C-Brochure-AP10079-Web.pdf",
)
P.source(
    "M15",
    UG,
    page=15,
    title="Xone:43 user guide AP9968, p.15: drawing of the panel, 5.07 px per mm; 99 words of it lie on the maker photo of the 43C within 0.07 mm",
    tag="drw",
    tol=0.15,
)
P.source(
    "M15R",
    UG,
    page=15,
    title="Xone:43 user guide AP9968, p.15: drawing of the rear, 5.9 px per mm; its words lie on four photos of the 43C within 0.1 mm",
    tag="drw",
    tol=0.15,
)
P.source("M16", UG, page=16, title="Xone:43 user guide AP9968, p.16: specifications, 320 x 110 x 370 mm, 5.1 kg", tag="pub")
P.source(
    "M21",
    UG,
    page=21,
    title="Xone:43 user guide AP9968, p.21: crossfader exchange, photos of a 43C: screws of the rear, the ends and the underside",
    tag="photo",
    tol=2.0,
)
P.source("M22", UG, page=22, title="Xone:43 user guide AP9968, p.22: photos of the open unit", tag="photo", tol=2.0)
P.source("M23", UG, page=23, title="Xone:43 user guide AP9968, p.23: photos of crossfader and bracket", tag="photo", tol=2.0)
P.source(
    "C1",
    XL,
    page=1,
    title="Xone:43C sheet AP9969, p.1: rear drawing of the 43C with the USB switches, X:LINK and USB sockets",
    tag="drw",
    tol=0.15,
)
P.source(
    "C2",
    XL,
    page=2,
    title="Xone:43C sheet AP9969, p.2: what the USB switches and the middle place of the input switch do",
    tag="tp",
)
P.source("Q3", QS, page=3, title="Xone:43C quick start guide, p.3: list of the rear sockets", tag="tp")
P.source("Q4", QS, page=4, title="Xone:43C quick start guide, p.4: list of the controls", tag="tp")
P.source("BR", BRO, page=2, title="Brochure Xone:43 and 43C AP10079")
ph = "photo/"
bo = ph + "bonedo_Allen_u_Heath_Xone43C_"
go = ph + "googleapis_Allen_u_Heath_Xone43C_"
dj = ph + "djworx_IMG_"
for k, f, t, tol in (
    ("FRONT", ph + "digitaldjtips_front.png", "Maker photo of the 43C straight from above, 3098 px", 0.15),
    ("SREAR", ph + "sera_allen-_-heath-xone-43c-reverse-xl.jpg", "Maker photo of the rear of the 43C with both rear feet", 0.2),
    (
        "SANGLE",
        ph + "sera_allen-_-heath-xone-43c-top-down-angle-xl.jpg",
        "Maker photo of the 43C from the front right, right end",
        0.3,
    ),
    ("MFRONT", ph + "long-mcquade_xl_1292a0672581ada7d9f5b8db19a7f395.webp", "Maker photo of the front wall of the 43C", 0.4),
    ("DJ46", dj + "4746.jpg", "Review photo, front wall straight on", 0.4),
    ("DJ49", dj + "4749.jpg", "Review photo, whole rear", 0.2),
    ("DJ52", dj + "4752-2.jpg", "Review photo from the front left", 0.3),
    ("DJ53", dj + "4753.jpg", "Review close-up of the crossfader", 0.3),
    ("DJ56", dj + "4756.jpg", "Review close-up of the front edge", 0.3),
    ("DJ72", dj + "4772.jpg", "Review close-up of the filter section with lit keys", 0.3),
    ("DJ76", dj + "4776.jpg", "Review close-up of the headphone section with a lit meter", 0.3),
    ("DJ79", dj + "4779.jpg", "Review close-up of the dry/wet knob and the XFADE switch", 0.3),
    ("DJ83", dj + "4783.jpg", "Review close-up of the microphone and AUX sockets", 0.3),
    ("DJ84", dj + "4784.jpg", "Review close-up of TRIM and the input switch", 0.3),
    ("DJ86", dj + "4786.jpg", "Review close-up of the curve switch, 56 px per mm", 0.15),
    ("DJ87", dj + "4787.jpg", "Review close-up of the Serato sticker", 0.3),
    ("DJ88", dj + "4788.jpg", "Review close-up of the innoFADER sticker", 0.3),
    ("DJ89", dj + "4789.jpg", "Review close-up of the orange USB and X:LINK sign", 0.3),
    ("DJ91", dj + "4791.jpg", "Review close-up of the lit main meter", 0.3),
    ("DJ09", dj + "4809.jpg", "Review photo of the lit keys in the dark", 0.5),
    ("DJ97", dj + "4797.jpg", "Review photo of the front wall at an angle", 0.4),
    ("DJ14", dj + "4814.jpg", "Review photo, right half of the rear", 0.15),
    ("DJ15", dj + "4815.jpg", "Review photo, left half of the rear", 0.15),
    ("BREAR", bo + "Backpanel_Total.jpg", "Test photo of the whole rear, 3825 px", 0.15),
    ("BUSB", bo + "USB-In-Quelle.jpg", "Test close-up of the USB switches and RCA sockets", 0.5),
    ("BXL", bo + "XLink_Detail.jpg", "Test close-up of USB, X:LINK and XLR", 0.3),
    ("BIN", bo + "Eingangssektion-USB.jpg", "Test close-up of the input section and the rear edge of the plate", 0.4),
    ("BPH", bo + "Headphone-section.jpg", "Test close-up of the headphone section and the front left corner", 0.4),
    ("BCORN", bo + "Xone-Emblem.jpg", "Test close-up of the front left corner", 0.4),
    (
        "BKNOB",
        bo + "Ersatzpotikappen_u_Blindstecker.jpg",
        "Test photo of the spare knobs, the spare cap and the four RCA plugs from the box",
        0.6,
    ),
    ("BBOX", bo + "Lieferumfang.jpg", "Test photo of everything in the box", 2.0),
    ("BRES", bo + "From_mild_to_wild.jpg", "Test close-up of RESONANCE", 0.3),
    ("BFRQ", bo + "Hertzschmerz.jpg", "Test close-up of FREQ and the curve switch", 0.3),
    ("BEQ6", bo + "TotalKillbutboost6.jpg", "Test close-up of the EQ knobs", 0.3),
    ("TEASER", bo + "Teaser.jpg", "Test photo from the front left", 0.25),
    ("EQTOP", go + "EQs_total_oben.jpg", "Test photo of the upper left part from above, 6048 px", 0.15),
    ("INTRO", go + "Intro.jpg", "Test photo from the front", 0.2),
    ("LAST", go + "Letztes.jpg", "Test photo of the unit standing on its front", 0.3),
    ("AF", ph + "audiofanzine_allen-heath-xone-43c-236450.jpg", "Maker photo from the front, high", 0.2),
    (
        "USED",
        ph + "long-mcquade_lg_59_294ad2c4ee9f5be645f29c60d41b2f7e_AllenHeath_Xone43C_Back.webp",
        "Used shop unit from behind",
        1.0,
    ),
    ("FOOTP", ph + "bopdj__allen_heath_ak8830_replacement_foot_for_xone-43_43c_db2.jpg", "Spare foot AK8830 from below", 1.0),
    ("XFP", ph + "bopdj_allen_heath_ai11470_crossfader_for_xone_96.jpg", "Spare crossfader AI11470", 1.0),
):
    P.source(k, f, title=t, tag="photo", tol=tol)
X23 = "https://www.allen-heath.com/content/uploads/2023/06/"
OLD = "https://www.adorama.com/col/productManuals/AHXONE23.pdf"
fam = "Family piece, read on the Xone:23 or 23C: "
for k, u, pg, t, tag in (
    ("S_A7", OLD, 7, "Xone:23 guide AP9250 issue 3, p.7: panel drawing, 25.8 px per mm", "drw"),
    ("S_A14", OLD, 14, "Xone:23 guide AP9250 issue 3, p.14: exploded view", "drw"),
    ("S_A17", OLD, 17, "Xone:23 guide AP9250 issue 3, p.17: dimension drawing", "drw"),
    ("S_G7", X23 + "AP9250_4_X23_UG.pdf", 7, "Xone:23 guide issue 4, p.7: input channel", None),
    ("S_G8", X23 + "AP9250_4_X23_UG.pdf", 8, "Xone:23 guide issue 4, p.8: master controls", None),
    ("S_G9", X23 + "AP9250_4_X23_UG.pdf", 9, "Xone:23 guide issue 4, p.9: microphone and filter", None),
    ("S_G10", X23 + "AP9250_4_X23_UG.pdf", 10, "Xone:23 guide issue 4, p.10: rear drawing", "drw"),
    ("S_G14", X23 + "AP9250_4_X23_UG.pdf", 14, "Xone:23 guide issue 4, p.14: crossfader exchange", None),
    ("S_G15", X23 + "AP9250_4_X23_UG.pdf", 15, "Xone:23 guide issue 4, p.15: spare parts with part numbers", "pub"),
    ("S_C10", X23 + "AP9433_5_X23C_UG.pdf", 10, "Xone:23C guide AP9433 issue 5, p.10: rear drawing", "drw"),
    ("S_TOP", X23 + "Xone_23C_Front-2800-scaled.jpg", None, "Xone:23C from above", "photo"),
    ("S_HERO", X23 + "Xone_23C_3Quarters_Front-2800-scaled.jpg", None, "Xone:23C from the front", "photo"),
    ("S_HERO2", X23 + "Xone_23C_3Quarters_Right-2800-scaled.jpg", None, "Xone:23C from the front right", "photo"),
    ("S_REAR", X23 + "Xone_23C_Back-2800-1-scaled.jpg", None, "Xone:23C from behind", "photo"),
    ("S_RIGHT", X23 + "Xone_23C_Right_Side-2800-scaled.jpg", None, "Xone:23C, right end", "photo"),
    ("S_LEFT", X23 + "Xone_23C_Left_Side-2800-scaled.jpg", None, "Xone:23C, left end", "photo"),
    ("S_P1", X23 + "AP9250_4_X23_UG.pdf", 1, "Xone:23 from the front left", "photo"),
    ("S_CLOSE", X23 + "Xone23-23C-Brochure-Final-Web.pdf", 2, "close-up of the Xone:23 panel", "photo"),
    ("S_BOARD", X23 + "AP9250_4_X23_UG.pdf", 14, "phono board of the Xone:23", "photo"),
):
    P.source(k, url=u, page=pg, title=fam + t, tag=tag)

T = P.drawing("work/top.json", "M15")  # every place of the panel drawing; proof: its words on the 43C's photos, 0.07 mm
RW = P.drawing("work/rear.json", "M15R")  # words of the rear; y = height above the desk

# ---- helpers --------------------------------------------------------------------------------------------------------------
INK = "#e9ecec"  # white print
ORANGE = "#ff8c1c"  # orange print, #ff8f14 to #ff8c3e in three test photos


def ring(x, y, r, n=40):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def box(x, y, w, d, r=0.0, n=6):
    """rounded rectangle as an outline"""
    if r <= 0:
        return [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
    out = []
    for cx, cy, a0 in (
        (x + w / 2 - r, y - d / 2 + r, -90),
        (x + w / 2 - r, y + d / 2 - r, 0),
        (x - w / 2 + r, y + d / 2 - r, 90),
        (x - w / 2 + r, y - d / 2 + r, 180),
    ):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([round(cx + r * math.cos(a), 3), round(cy + r * math.sin(a), 3)])
    return out


def inward(L, d):
    """a closed outline moved inward by d (clockwise or anticlockwise, found from its area)"""
    A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(L, L[1:] + L[:1]))
    s = 1 if A > 0 else -1
    out = []
    for i, q in enumerate(L):
        a, b = L[i - 1], L[(i + 1) % len(L)]
        n = []
        for u, v in ((a, q), (q, b)):
            k = math.hypot(v[0] - u[0], v[1] - u[1])
            if k > 1e-6:
                n.append((-(v[1] - u[1]) / k * s, (v[0] - u[0]) / k * s))
        nx, ny = sum(p[0] for p in n), sum(p[1] for p in n)
        k = (nx * nx + ny * ny) / len(n)
        out.append([round(q[0] + d * nx / k, 3), round(q[1] + d * ny / k, 3)])
    return out


def fillet(L, R, n=6):
    """corners [x, y] with a radius each -> smooth outline"""
    out = []
    for i, (x, y) in enumerate(L):
        r = R[i] if isinstance(R, (list, tuple)) else R
        ax, ay = L[i - 1]
        bx, by = L[(i + 1) % len(L)]
        ux, uy = ax - x, ay - y
        vx, vy = bx - x, by - y
        lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
        ux, uy, vx, vy = ux / lu, uy / lu, vx / lv, vy / lv
        ang = math.acos(max(-1, min(1, ux * vx + uy * vy)))
        if r <= 0 or ang > 3.1:
            out.append([x, y])
            continue
        t = r / math.tan(ang / 2)
        cx, cy = x + (ux + vx) / math.hypot(ux + vx, uy + vy) * r / math.sin(ang / 2), y + (uy + vy) / math.hypot(
            ux + vx, uy + vy
        ) * r / math.sin(ang / 2)
        a0 = math.atan2(y + uy * t - cy, x + ux * t - cx)
        a1 = math.atan2(y + vy * t - cy, x + vx * t - cx)
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        for k in range(n + 1):
            a = a0 + d * k / n
            out.append([round(cx + r * math.cos(a), 3), round(cy + r * math.sin(a), 3)])
    return out


def between(A, B, t):
    """an outline part of the way from A to B (same number of points)"""
    return [[round(a[0] + (b[0] - a[0]) * t, 3), round(a[1] + (b[1] - a[1]) * t, 3)] for a, b in zip(A, B)]


def polar(cx, cy, r, deg):
    """degrees from the rear edge, clockwise seen from above"""
    a = math.radians(deg)
    return [round(float(cx) + r * math.sin(a), 3), round(float(cy) - r * math.cos(a), 3)]


CX, CY = 160.0, 178.85
# ---- 2. BODY --------------------------------------------------------------------------------------------------------------
W, D = pub(320, "M16"), drw(
    357.7, "M15", "plate and case, front edge to rear edge; 370 published counts the earth post and the sockets", 0.5
)
FOOT = drw(
    4.2, "M15R", "drawn; the published 110 mm needs it. The real rubber foot looks 6 to 9 mm high in two photos (see gaps)", 2.5
)
H = drw(92.2, "M15R", "4.2 mm feet + 88.0 mm to the top face", 0.3)
HF = float(H)
P.identity = dict(
    brand="Allen & Heath",
    model="Xone:43C",
    maker="Allen & Heath",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2015, "C1", "the sheet of the 43C is dated 2015"),
    status="discontinued",
    colours=["black"],
    naming="4+1 channel analogue mixer with a voltage controlled filter and an effect loop; the Xone:43 is the same mixer without USB sound card and X:LINK",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(10, "M15", "outer corner of the case", 0.3),
    published=dict(width_mm=pub(320, "M16"), depth_mm=pub(370, "M16"), height_mm=pub(110, "M16"), weight_kg=pub(5.1, "M16")),
    measured=dict(
        case_height_mm=drw(88.0, "M15R", "bottom plate to top face", 0.2),
        plate_thickness_mm=drw(2.03, "M15R", tol=0.15),
        bottom_plate_mm=drw(2.03, "M15R", tol=0.15),
        rear_projection_mm=drw(9.6, "S_A17", "earth post, the same piece as on the Xone:23", 0.4),
        knob_top_above_face_mm=drw(17.9, "M15R", "small knob", 0.2),
    ),
    feet=dict(
        count=4,
        diameter_mm=40.0,
        floor_diameter_mm=32.0,
        centres_mm=[dict(x=38, y=41), dict(x=282, y=41), dict(x=38, y=321), dict(x=282, y=321)],
    ),
    engine=dict(
        body_color="#232427", face_color="#232427", top_color="#212124", legend_color=INK, top_roughness=0.62, top_metalness=0.0
    ),
)
P.materials = [
    dict(
        part="case and top plate",
        material="steel sheet 2 mm, powder coated",
        finish="black, fine orange-peel texture, satin",
        color="#212124",
        src="DJ89",
    ),
    dict(
        part="printed fields",
        material="black ink on the coat",
        finish="smoother and a little glossier than the coat",
        color="#18181a",
        src="BPH",
    ),
    dict(
        part="knobs and fader caps", material="black plastic with a soft satin face", finish="satin", color="#17171a", src="DJ79"
    ),
]
P.specs = dict(
    weight_kg=5.1,
    power="mains 100 to 240 V, 50/60 Hz, 30 W, built-in power supply",
    faders="45 mm stereo VCA channel faders, replaceable 45 mm stereo VCA crossfader with three curves",
    filter="analogue stereo VCF",
    meters="nine lights per channel and two times nine for the mix: +10 +6 +3 0 -3 -6 -10 -15 -20",
    usb="built-in 16 channel USB sound card, Serato DJ support, X:LINK for the Xone:K controllers",
    eq="three bands, total kill to +6 dB in the specification; the end mark is printed +8 on early units and +6 on later ones",
)
P.io = [
    dict(panel="rear", what="RCA phono input, stereo pair", count=4),
    dict(panel="rear", what="RCA line input, stereo pair", count=4),
    dict(panel="rear", what="RCA effect send, effect return, record and booth output, stereo pairs", count=4),
    dict(panel="rear", what="XLR male, balanced master output", count=2),
    dict(panel="rear", what="USB type B", count=1),
    dict(panel="rear", what="RJ45 X:LINK", count=1),
    dict(panel="rear", what="IEC C14 mains inlet", count=1),
    dict(panel="rear", what="earth post", count=1),
    dict(panel="top", what="XLR female microphone input", count=1),
    dict(panel="top", what="RCA AUX input, stereo pair", count=1),
    dict(panel="top", what="headphone jack 6.35 mm", count=1),
    dict(panel="top", what="headphone jack 3.5 mm", count=1),
]
P.check("front to rear with the earth post", 357.7 + 9.6, 370, "M16", 1.0)
P.check("overall height, small knob on the drawing", 92.2 + 17.9, 110, "M16", 1.0)
P.check("overall height, small knob of the family", 92.2 + 18.3, 110, "M16", 1.0)
P.check("RCA shell, 40 readings on five photos of the 43C, against the drawing of the family", 8.17, 8.24, "S_C10", 1.5)
P.check("channel pitch, maker photo against the drawing", 54.98, 54.98, "M15", 0.3)
P.check("plate width in the photo from above", 320.1, 320, "M16", 0.3)

# ---- 3. PIECES ------------------------------------------------------------------------------------------------------------
# 3.1 case. Own x = x - 160, own y = y - 178.85, own z counted from the level named in base
dd = float(D)
U = lambda px: 320 - px / 5.90625  # column of the rear drawing -> x as on the top
Z = lambda row: 92.2 - (row - 106.5) / 5.90625
RCA_COL = [(417 + 345.4 * i, 500 + 345.4 * i) for i in range(4)]
RCA_XZ = [(round(U(a), 2), round(Z(r), 2)) for i in range(4) for a in RCA_COL[i] for r in (210.5, 293.5)]
RCA_XZ += [(round(U(a), 2), round(Z(r), 2)) for a in (1277.5, 1360, 1454.5, 1537.5) for r in (449, 532)]
XLR_XZ = [(165.24, 26.25), (129.85, 26.25)]
PUSH_XZ = [(217.4, 74.35), (208.45, 74.35), (100.45, 74.35), (91.45, 74.35)]


def corner(cx, cy, r, a0, a1, n=8):
    """points on an arc; degrees from the rear edge, clockwise seen from above"""
    return [polar(cx, cy, r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]


def own(L):
    return [[round(x - CX, 3), round(y - CY, 3)] for x, y in L]


WT = 4.5  # thickness in the model; the sheet itself is thinner (hidden)
FRONTWALL = own(
    [[0, 14.35]]
    + corner(10, dd - 10, 10, 270, 180)
    + corner(310, dd - 10, 10, 180, 90)
    + [[320, 14.35], [320 - WT, 14.35]]
    + corner(310, dd - 10, 10 - WT, 90, 180)
    + corner(10, dd - 10, 10 - WT, 180, 270)
    + [[WT, 14.35]]
)
REARWALL = own(
    [[0, 14.0]]
    + corner(10, 10, 10, 270, 360)
    + corner(310, 10, 10, 0, 90)
    + [[320, 14.0], [320 - WT, 14.0]]
    + corner(310, 10, 10 - WT, 90, 0)
    + corner(10, 10, 10 - WT, 360, 270)
    + [[WT, 14.0]]
)
COLUMN = lambda cx, cy, a: own(corner(cx, cy, 10, a, a + 90) + corner(cx, cy, 7.85, a + 90, a))
lip = [
    (-0.6, 0),
    (0, 0),
    (0.15, 0.9),
    (0.6, 1.8),
    (1.4, 2.6),
    (2.6, 3.1),
    (-0.6, 3.1),
]  # what the bend leaves open under the plate: inward, up


def groove(face, a, b, top=True, base=0.0):
    """the dark gap where a wall is bent inward: along the top (z 87.1 to 90.2) or the bottom (z 9.3 to 6.2), with a deeper notch at both ends"""
    L = [(i, 87.1 + u if top else 9.3 - u) for i, u in lip]
    m = (a + b) / 2
    z0 = 87.1 if top else 6.15
    out = []
    if face in ("front", "rear"):
        e, s = (dd / 2, -1) if face == "front" else (-dd / 2, 1)
        out.append(dict(side=[[round(e + s * i, 3), round(z - base, 3)] for i, z in L], w=b - a, at=[m - CX, 0, 0], cut=True))
        out += [dict(box=[1.9, 6, 3.1], at=[x - CX, e, z0 - base], cut=True) for x in (a + 0.95, b - 0.95)]
    else:
        e, s = (-160, 1) if face == "left" else (160, -1)
        out.append(dict(pts=[[round(e + s * i, 3), round(z - base, 3)] for i, z in L], d=b - a, at=[0, m - CY, 0], cut=True))
        out += [dict(box=[6, 1.9, 3.1], at=[e, y - CY, z0 - base], cut=True) for y in (a + 0.95, b - 0.95)]
    return out


def dip(y0):
    """the upper edge of the end panels goes round the three holes"""
    return [[round(y0 + 9.0 * k / 6, 2), round(89.4 - math.sqrt(19.6**2 - (9.0 * k / 6) ** 2) + 0.0, 2)] for k in range(-6, 7)]


FO = fillet([[21, 72], [300, 72], [300, 30], [220, 30], [200, 20], [21, 20]], [10, 10, 10, 6, 6, 10], 6)
EO = fillet([[35, 72], [338, 72], [338, 20], [150, 20], [133, 30], [35, 30]], [10, 10, 10, 6, 6, 10], 6)
i0 = next(i for i in range(len(EO)) if EO[i][0] > 40 and EO[i][1] > 71.99 and EO[i + 1][0] > 300)
EO = EO[: i0 + 1] + [[a, min(72.0, b)] for y0 in (60, 179, 297) for a, b in dip(y0)] + EO[i0 + 1 :]
FI, EI = inward(FO, 2.6), inward(EO, 2.6)
STEPS, DEPTH = 5, 0.8
panels = []
BZ = 6.2
for i in range(STEPS):
    q, deep = (i + 0.5) / STEPS, DEPTH * (i + 1) / STEPS
    panels.append(
        dict(pts=[[round(a - CX, 3), round(b - BZ, 3)] for a, b in between(FO, FI, q)], d=2 * deep, at=[0, dd / 2, 0], cut=True)
    )
    for sx in (-160, 160):
        panels.append(
            dict(
                pts=[[round(a - CY, 3), round(b - BZ, 3)] for a, b in between(EO, EI, q)],
                d=2 * deep,
                turn=90,
                at=[sx, 0, 0],
                cut=True,
            )
        )


def slot_bar(u0, z0, u1, z1, w=1.6):
    """a slanted vent slot with round ends"""
    a = math.atan2(z1 - z0, u1 - u0)
    r = w / 2
    L = [
        [u1 - r * math.cos(a) + r * math.cos(a + math.radians(t)), z1 - r * math.sin(a) + r * math.sin(a + math.radians(t))]
        for t in range(-90, 91, 45)
    ]
    return L + [
        [u0 + r * math.cos(a) + r * math.cos(a + math.radians(t)), z0 + r * math.sin(a) + r * math.sin(a + math.radians(t))]
        for t in range(90, 271, 45)
    ]


vents = [
    dict(
        pts=[[round(a - CX, 3), round(b - BZ, 3)] for a, b in slot_bar(28.7 + 10 * k, 24.6, 38.6 + 10 * k, 30.2)],
        d=16,
        at=[0, dd / 2, 0],
        cut=True,
    )
    for k in range(18)
]
for sx in (-160, 160):
    vents += [
        dict(
            pts=[[round(a - CY, 3), round(b - BZ, 3)] for a, b in slot_bar(145.0 + 10 * k, 31.0, 154.6 + 10 * k, 25.0)],
            d=16,
            turn=90,
            at=[sx, 0, 0],
            cut=True,
        )
        for k in range(18)
    ]
holes3 = [
    dict(cyl=[4.0, 16], at=[sx - 8, y - CY, 75 - BZ], axis=[1, 0, 0], cut=True) for sx in (-160, 160) for y in (60, 179, 297)
]
SINK = [[0, -9], [1.75, -9], [1.75, -1.6], [3.05, -0.25], [3.05, 1], [0, 1]]
SIDE_SCREWS = [(20.0, 79.5), (20.0, 19.0)]
FRONT_SCREWS = [(78.5, 84.0), (240.5, 84.0)]
sinks = [dict(rz=SINK, at=[x - CX, dd / 2, z - BZ], axis=[0, 1, 0], cut=True) for x, z in FRONT_SCREWS]
sinks += [
    dict(rz=SINK, at=[sx, y - CY, z - BZ], axis=[1 if sx > 0 else -1, 0, 0], cut=True)
    for sx in (-160, 160)
    for y, z in SIDE_SCREWS
]
CASEREFS = [
    ("M21", "screws at the rear, the ends and the underside; it is a 43C"),
    ("M22", "open unit"),
    ("DJ52", "front wall and left end"),
    ("TEASER", "front wall and left end"),
    ("SANGLE", "right end"),
    ("INTRO", "front wall"),
    ("LAST", "left end and rear corner"),
    ("BPH", "corner column beside the plate"),
]
P.part(
    "case",
    "Case shell: front wall and both ends",
    "chassis",
    dict(
        w=W,
        d=drw(343.35, "M15", "from the seam at y 14.35 to the front", 0.5),
        h=drw(86.0, "M15R", "bottom plate to the top of the corner columns", 0.3),
    ),
    look=dict(type="chassis"),
    dims=dict(
        corner_r=drw(10, "M15", tol=0.3),
        wall_model=est(4.5, "hidden; the walls are drawn thicker than the sheet so that bends and vents have depth", 3),
        groove_h=drw(3.1, "M15R", "dark gap under the plate and above the bottom plate, seen on every photo", 0.3),
        notch_w=drw(1.9, "M15R", "notch at each end of a gap", 0.2),
        panel_depth=est(0.8, "same pressing as on the Xone:23, there 0.8; here only its bevel is visible", 0.3),
        panel_bevel_w=photo(2.6, "DJ52", "slope round the sunk panels", 0.6),
        vent_len=photo(11.4, "INTRO", "slanted slots, 18 on each of the three walls", 0.4),
        vent_w=photo(1.6, "INTRO", tol=0.3),
        vent_pitch=photo(10.0, "INTRO", tol=0.05),
        end_hole_dia=photo(4.0, "TEASER", "three plain holes in each end, y 60, 179, 297, z 75", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="INTRO",
        tol=0.4,
        base="top of the bottom plate, 6.2 mm above the desk; x and y from the middle",
        solids=[
            dict(xy=FRONTWALL, h=84.0),
            dict(xy=COLUMN(10, dd - 10, 180), h=2.0, at=[0, 0, 84.0]),
            dict(xy=COLUMN(310, dd - 10, 90), h=2.0, at=[0, 0, 84.0]),
        ]
        + groove("left", 30, 340, True, BZ)
        + groove("right", 30, 340, True, BZ)
        + groove("left", 30, 340, False, BZ)
        + groove("right", 30, 340, False, BZ)
        + groove("front", 17, 303, False, BZ)
        + panels
        + vents
        + holes3
        + sinks,
    ),
    material="steel sheet, powder coated",
    colour="#232427",
    finish="black, fine orange-peel texture, satin",
    detail=[
        "The corners are columns with r 10: at the top they rise to the level of the plate and hold its smaller r 7.9 corner, a double arc with a gap.",
        "Front wall: sunk panel x 21 to 300, z 20 to 72, its lower edge steps up to z 30 right of x 220; 18 slanted slots rise to the right.",
        "Both ends: sunk panel y 35 to 338, lower edge z 30 near the rear and z 20 toward the player; the slots fall toward the player.",
        "Three plain holes above each end panel; its upper edge dips round them.",
        "The end walls are bent inward under the plate and above the bottom plate: a dark gap with a small notch at each end.",
    ],
    refs=CASEREFS,
    build=[
        "Extrude the wall outline 84 mm, add the two front columns.",
        "Cut the bends, the notches, the sunk panels in five small steps, the 54 vent slots, the six holes and the six screw holes.",
        "Black texture coat; print the brand zones last.",
    ],
    unknown=["sheet thickness of the walls", "how the shell is joined to the inner frame"],
)
rear_cuts = [dict(cyl=[11.0, 12], at=[x - CX, -dd / 2 - 3, z - 4.2], axis=[0, 1, 0], cut=True) for x, z in RCA_XZ]
rear_cuts += [dict(cyl=[20.9, 12], at=[x - CX, -dd / 2 - 3, z - 4.2], axis=[0, 1, 0], cut=True) for x, z in XLR_XZ]
rear_cuts += [dict(box=[6.3, 12, 6.3], at=[x - CX, -dd / 2, z - 4.2 - 3.15], cut=True) for x, z in PUSH_XZ]
rear_cuts += [
    dict(box=[13.0, 12, 19.6], at=[297.4 - CX, -dd / 2, 65.75 - 4.2 - 9.8], cut=True),
    dict(box=[25.6, 12, 17.6], at=[269.9 - CX, -dd / 2, 29.5 - 4.2 - 8.8], cut=True),
    dict(box=[11.0, 12, 10.6], at=[225.9 - CX, -dd / 2, 19.5 - 4.2 - 5.3], cut=True),
    dict(box=[15.6, 12, 12.6], at=[198.4 - CX, -dd / 2, 19.4 - 4.2 - 6.3], cut=True),
    dict(box=[5.2, 12, 3.05], at=[274.0 - CX, -dd / 2, 65.6 - 4.2 - 1.52], cut=True),
    dict(box=[6.94, 12, 1.3], at=[274.0 - CX, -dd / 2, 65.6 - 4.2 - 0.65], cut=True),
    dict(cyl=[1.75, 12], at=[274.0 - 2.6 - CX, -dd / 2 - 3, 65.6 - 4.2 - 0.65], axis=[0, 1, 0], cut=True),
    dict(cyl=[1.75, 12], at=[274.0 - 2.6 - CX, -dd / 2 - 3, 65.6 - 4.2 + 0.65], axis=[0, 1, 0], cut=True),
    dict(cyl=[1.75, 12], at=[274.0 + 2.6 - CX, -dd / 2 - 3, 65.6 - 4.2 - 0.65], axis=[0, 1, 0], cut=True),
    dict(cyl=[1.75, 12], at=[274.0 + 2.6 - CX, -dd / 2 - 3, 65.6 - 4.2 + 0.65], axis=[0, 1, 0], cut=True),
]
BOTTOM = own(
    corner(10, 10, 10, 270, 360)
    + corner(310, 10, 10, 0, 90)
    + corner(310, dd - 10, 10, 90, 180)
    + corner(10, dd - 10, 10, 180, 270)
)
UNDER = [(6.6, 81), (313.4, 81), (6.6, 288), (313.4, 288), (70, 351.9), (250, 351.9), (46.5, 8), (273.5, 8)]
P.part(
    "tray",
    "Rear tray: bottom plate and rear wall",
    "chassis",
    dict(w=W, d=D, h=drw(88.0, "M15R", "underside to the top of the rear corner columns", 0.2)),
    look=dict(type="chassis"),
    dims=dict(
        bottom_t=drw(2.03, "M15R", tol=0.15),
        return_len=photo(14.0, "LAST", "the rear wall goes round both corners and ends in a seam, also on DJ52", 0.4),
        rca_hole_dia=drw(11.0, "M15R", "round hole for each RCA socket", 0.3),
        push_hole_w=photo(6.3, "DJ15", "square hole round each USB switch, 5.9 on the drawing", 0.3),
        lock_slot_w=drw(6.94, "C1", tol=0.2),
        lock_slot_h=drw(3.05, "C1", tol=0.2),
        groove_h=drw(3.1, "M15R", "dark gap above and below, x 18 to 302", 0.3),
        wall_model=est(4.5, "hidden; see the shell", 3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15R",
        tol=0.3,
        base="underside of the bottom plate, 4.2 mm above the desk; x and y from the middle",
        solids=[
            dict(xy=BOTTOM, h=2.0),
            dict(xy=REARWALL, h=84.0, at=[0, 0, 2.0]),
            dict(xy=COLUMN(10, 10, 270), h=2.0, at=[0, 0, 86.0]),
            dict(xy=COLUMN(310, 10, 0), h=2.0, at=[0, 0, 86.0]),
        ]
        + groove("rear", 18, 302, True, 4.2)
        + groove("rear", 18, 302, False, 4.2)
        + rear_cuts
        + [
            dict(rz=[[0, 9], [1.75, 9], [1.75, 1.6], [3.05, 0.25], [3.05, -1], [0, -1]], at=[x - CX, y - CY, 0], cut=True)
            for x, y in UNDER
        ],
    ),
    material="steel sheet 2 mm, powder coated",
    colour="#232427",
    finish="black, fine orange-peel texture, satin",
    detail=[
        "The bottom plate is plain: no vents and no label in the only photo of the underside. Eight screws near its edge and four round feet.",
        "The rear wall wraps the r 10 corners and ends in an upright seam 14 mm from the rear face on both ends.",
        "Kensington slot 6.9 x 3.1 mm under a lock sign.",
    ],
    refs=[
        ("M21", "underside of a 43C with its screws and feet, and rear screws"),
        ("M15R", "rear drawing"),
        ("C1", "rear drawing of the 43C"),
        ("DJ49", "whole rear"),
        ("DJ15", "left half"),
        ("DJ14", "right half"),
        ("BREAR", "whole rear, 3825 px"),
        ("SREAR", "whole rear with feet"),
        ("M22", "the tray opened"),
    ],
    build=[
        "Bottom plate 320 x 357.7 mm with r 10, 2 mm.",
        "Rear wall 84 mm high round both corners, seam at y 14.",
        "Cut the bends, notches, sockets, lock slot and the eight screw holes.",
        "Print words and signs last.",
    ],
    unknown=["a small dot near x 158, y 322 on the underside: hole or dirt"],
)

# 3.2 the top plate
OUT = own(
    [[10, 0], [310, 0], [310, 2.15]]
    + corner(310, 10, 7.85, 0, 90)[1:-1]
    + [[317.85, 10], [320, 10], [320, dd - 10], [317.85, dd - 10]]
    + corner(310, dd - 10, 7.85, 90, 180)[1:-1]
    + [[310, dd - 2.15], [310, dd], [10, dd], [10, dd - 2.15]]
    + corner(10, dd - 10, 7.85, 180, 270)[1:-1]
    + [[2.15, dd - 10], [0, dd - 10], [0, 10], [2.15, 10]]
    + corner(10, 10, 7.85, 270, 360)[1:-1]
    + [[10, 2.15]]
)
SMALLS = ["TRIM1", "TRIM2", "TRIM3", "TRIM4", "GAIN", "MHF", "MLF", "CUEMIX", "PHONES", "MASTER", "BOOTH"]
CXS = [(367 + 278.83 * i - 813) / 5.0725 + 160 for i in range(4)]
yy = lambda py: (py - 1) / 5.0725
LARGES = {f"{b}{i + 1}": (CXS[i], yy(r)) for i in range(4) for b, r in (("HF", 354), ("MF", 506), ("LF", 658.5))}
LARGES["RES"], LARGES["FREQ"] = ((1434 - 813) / 5.0725 + 160, yy(911)), ((1434 - 813) / 5.0725 + 160, yy(1523.5))
FXK = {f"FX{i + 1}": (CXS[i], yy(811)) for i in range(4)}
KEYS = [f"FILTER{i}" for i in range(1, 5)] + [f"CUE{i}" for i in range(1, 5)] + ["CUEM", "CHON", "XFX", "HPF", "BPF", "LPF"]
SWS = [f"IN{i}" for i in range(1, 5)] + [f"XF{i}" for i in range(1, 5)] + ["MIC", "SPLIT", "CURVE"]
MICX, MICY = (144.5 - 813) / 5.0725 + 160, yy(129)
AUXL, AUXR = ((108.5 - 813) / 5.0725 + 160, yy(264.5)), ((180 - 813) / 5.0725 + 160, yy(264.5))
JX, JY, JX2, JY2 = (144.7 - 813) / 5.0725 + 160, yy(1566.5), (116.4 - 813) / 5.0725 + 160, yy(1668)
FX = [(424 + 278.83 * i - 813) / 5.0725 + 160 for i in range(4)]
PS = [(n, *map(float, (T["SCR_" + n].x, T["SCR_" + n].y))) for n in ("T1", "T2", "L1", "L2", "R1", "R2", "X1", "X2")]
c0 = lambda x, y: (float(x) - CX, float(y) - CY)
q0 = lambda s: c0(s.x, s.y)
SLY0, SLY1 = yy(1224), yy(1488)
HOLES = [ring(*q0(T["K_" + k]), 3.6, 28) for k in SMALLS]
HOLES += [ring(*c0(*q), 3.6, 28) for q in [*LARGES.values(), *FXK.values()]]
HOLES += [
    ring(*c0(MICX, MICY), 10.0, 48),
    ring(*c0(*AUXL), 5.5, 36),
    ring(*c0(*AUXR), 5.5, 36),
    ring(*c0(JX, JY), 4.6, 32),
    ring(*c0(JX2, JY2), 3.25, 28),
]
HOLES += [box(*q0(T["KEY_" + k]), 16.4, 9.4, 0.9) for k in KEYS]
HOLES += [box(*q0(T["S_" + k]), 11.1, 4.65, 0.2, 2) for k in SWS]
HOLES += [box(*q0(T[f"LED{i}_{j}"]), 2.87, 5.39, 0.8, 5) for i in range(1, 5) for j in range(9)]
HOLES += [box(*q0(T[f"LED{s}_{j}"]), 2.87, 5.39, 0.8, 5) for s in "LR" for j in range(9)]
HOLES += [box(*c0(x, (SLY0 + SLY1) / 2), 2.95, SLY1 - SLY0, 0.3, 2) for x in FX]
XFY = float(T["SLOT_XF"].y)
XF0, XF1 = float(T["SLOT_XF"].x0), float(T["SLOTB_XF"].x1)
HOLES += [box(*c0((XF0 + XF1) / 2, XFY), XF1 - XF0, 3.2, 0.3, 2)]
HOLES += [ring(*c0(x, y), 1.75, 24) for _, x, y in PS]
FSC = [(f"{i + 1}{s}", FX[i], yy(r)) for i in range(4) for s, r in (("a", 1213.5), ("b", 1499.5))]
SOCK_TOP = [
    ("mic1", *map(float, (T["SCR_XLR1"].x, T["SCR_XLR1"].y))),
    ("mic2", *map(float, (T["SCR_XLR2"].x, T["SCR_XLR2"].y))),
    ("aux", *map(float, (T["SCR_AUX"].x, T["SCR_AUX"].y))),
]
HOLES += [ring(*c0(x, y), 1.2, 20) for _, x, y in SOCK_TOP]
sink = [[0, 0.32], [1.6, 0.36], [3.19, 1.96], [3.19, 2.4], [0, 2.4]]
fsink = [[0, 0.6], [2.2, 0.6], [2.2, 2.4], [0, 2.4]]
P.part(
    "top_cover",
    "Top plate (top cover)",
    "plate",
    dict(w=W, d=D, h=drw(2.0, "M15R", "line to line 2.03", 0.15)),
    look=dict(type="plate"),
    dims=dict(
        corner_r=drw(7.85, "M15", "inner arc at each corner, inside the r 10 column", 0.3),
        corner_step=drw(2.15, "M15", "the plate stands back between x or y 0 and 10 at each corner", 0.2),
        countersink_dia=photo(6.4, "FRONT", "eight countersunk screws; drawing 6.4", 0.3),
        edge_round=photo(0.35, "BIN", "rounded upper edge", 0.15),
        key_hole_w=drw(16.4, "M15", tol=0.15),
        switch_hole_w=photo(11.1, "DJ86", "scaled on the word XFADER; drawing 11.17", 0.15),
        switch_hole_d=photo(4.65, "DJ86", "drawing 4.67", 0.15),
        led_window_w=drw(2.87, "M15", tol=0.1),
        led_window_d=drw(5.39, "M15", tol=0.1),
        fader_slot_w=drw(2.95, "M15", tol=0.15),
        crossfader_slot_w=drw(3.2, "M15", tol=0.15),
        crossfader_slot_len=drw(52.05, "M15", tol=0.3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15",
        tol=0.2,
        base="underside of the plate, 90.2 mm above the desk; x and y from the middle",
        solids=[
            dict(xy=OUT, holes=HOLES, h=1.7),
            dict(xy=inward(OUT, 0.1), holes=HOLES, h=0.15, at=[0, 0, 1.7]),
            dict(xy=inward(OUT, 0.3), holes=HOLES, h=0.15, at=[0, 0, 1.85]),
        ]
        + [dict(rz=sink, at=[*c0(x, y), 0], cut=True) for _, x, y in PS]
        + [dict(rz=fsink, at=[*c0(x, y), 0], cut=True) for _, x, y in FSC],
    ),
    material="steel sheet 2 mm, powder coated",
    colour="#212124",
    finish="black, fine orange-peel texture, satin",
    printed="white and orange print; the EQ, headphone, meter and filter fields are printed in a smoother, glossier black first",
    detail=[
        "Lies on the front wall and the ends; its edge stays visible as a 2 mm line between the corner columns.",
        "Six countersunk Torx screws hold it, two more hold the crossfader.",
    ],
    refs=[
        ("M15", "outline, openings and every word"),
        ("FRONT", "real plate from above"),
        ("EQTOP", "print and grain"),
        ("DJ86", "opening of a switch, grain"),
        ("DJ89", "grain and print close up"),
        ("BPH", "corner and printed fields"),
        ("BIN", "rear edge"),
    ],
    build=[
        "Cut the outline with its stepped corners from a 2 mm sheet, round the upper edge 0.35 mm.",
        "Cut every opening of the list, sink the screw holes.",
        "Texture coat, black fields, then white and orange print.",
    ],
    unknown=["size of the hidden shaft holes under the knobs (7.2 mm assumed)"],
)

# 3.3 foot: the ring outline of the spare foot AK8830, scaled on the 40 mm seen on the unit
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(
        dia=photo(
            40.0,
            "SREAR",
            "39 to 41 on both rear feet, 38 to 39 on the photo of the underside; the rear drawing shows a small stand-in of 20.6",
            1.0,
        ),
        h=FOOT,
    ),
    look=dict(type="foot"),
    dims=dict(
        floor_ring_dia=photo(32.0, "FOOTP", "0.80 of the outside", 1.5),
        inner_ring_dia=photo(26.0, "FOOTP", "0.65 of the outside", 1.5),
        middle_dia=photo(9.9, "FOOTP", "raised middle", 1.0),
        hole_dia=photo(3.8, "FOOTP", "screw hole", 0.6),
        dish_depth=est(2.8, "the spare is a dished ring; its depth is not visible", 1.5),
        edge_round=photo(3.4, "SREAR", "large round at the lower edge", 0.8),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="SREAR",
        tol=1.0,
        base="desk",
        solids=[
            dict(
                rz=[
                    [0, 4.2],
                    [20.0, 4.2],
                    [20.0, 3.4],
                    [19.5, 2.0],
                    [18.4, 0.8],
                    [17.0, 0.15],
                    [16.2, 0.0],
                    [16.0, 0.1],
                    [15.2, 1.8],
                    [14.6, 2.0],
                    [13.6, 1.2],
                    [13.0, 1.1],
                    [12.3, 1.6],
                    [10.8, 2.8],
                    [5.0, 2.9],
                    [4.9, 2.5],
                    [1.9, 2.5],
                    [1.9, 3.4],
                    [0, 3.4],
                ]
            ),
            dict(rz=[[0, 2.9], [1.8, 2.9], [1.8, 3.4], [0, 3.4]], metal=True, colour="#8f9294"),
        ],
    ),
    material="black rubber",
    colour="#131314",
    finish="matt",
    maker_part="AK8830",
    refs=[
        ("FOOTP", "the foot alone from below: rings, middle and hole"),
        ("M21", "all four feet on a 43C"),
        ("SREAR", "side outline of both rear feet"),
        ("BREAR", "side outline"),
    ],
    build=[
        "Turn the outline: round outer edge, floor ring, groove, dished middle with a hole for the screw.",
        "Fix one at each centre: x 38 and 282, y 41 and 321.",
    ],
    unknown=["true height: 4.2 mm drawn, 6 to 9 mm read from two photos", "depth of the dish"],
)

# 3.4 knobs
SMALL = [
    [0, 2.09],
    [6.02, 2.09],
    [6.22, 2.26],
    [6.26, 2.43],
    [6.25, 2.6],
    [6.11, 2.94],
    [5.89, 3.28],
    [5.62, 3.62],
    [5.47, 3.95],
    [5.4, 4.46],
    [5.37, 5.14],
    [5.32, 6.84],
    [5.29, 8.54],
    [5.24, 10.24],
    [5.2, 11.94],
    [5.16, 13.64],
    [5.13, 15.34],
    [5.08, 16.35],
    [4.95, 17.03],
    [4.76, 17.37],
    [4.34, 17.71],
    [3.92, 17.88],
    [3.25, 18.05],
    [2.1, 18.22],
    [0, 18.3],
]
LARGE = [
    [0, 0.95],
    [7.7, 0.95],
    [7.82, 1.1],
    [7.84, 1.65],
    [7.81, 2.34],
    [7.77, 3.02],
    [7.73, 3.37],
    [7.62, 3.71],
    [7.4, 4.06],
    [7.26, 4.23],
    [7.05, 4.4],
    [6.86, 4.57],
    [6.63, 4.74],
    [6.38, 4.92],
    [6.23, 5.09],
    [6.18, 5.26],
    [6.14, 5.78],
    [6.04, 7.15],
    [5.94, 8.87],
    [5.84, 10.59],
    [5.74, 12.31],
    [5.7, 13.0],
    [5.57, 13.68],
    [5.39, 14.03],
    [5.26, 14.2],
    [5.09, 14.37],
    [4.68, 14.54],
    [4.24, 14.72],
    [3.1, 14.83],
    [2.0, 14.95],
    [0, 15.05],
]


def knob_solids(L, low, pointer_low, pointer_w, r_low, r_top, top, flute=1.3, deep=0.5):
    """the turned body, five flutes 60 degrees apart, the white pointer in the sixth place (toward the rear)"""
    S = [dict(rz=L)]
    lean = (r_low - r_top) / (top - low)
    for k in range(1, 6):
        a = math.radians(60 * k)
        ux, uy = math.sin(a), -math.cos(a)
        r0 = r_low + flute / 2 - deep
        S.append(dict(ball=flute, at=[r0 * ux, r0 * uy, low + flute / 2], cut=True))
        S.append(
            dict(cyl=[flute, top - low + 3], at=[r0 * ux, r0 * uy, low + flute / 2], axis=[-lean * ux, -lean * uy, 1], cut=True)
        )
    fat = [[r + (0.1 if r else 0), z + (0.1 if z > top - 1.5 else 0)] for r, z in L]
    S.append(dict(rz=fat, within=dict(box=[pointer_w, 9.0, top + 2 - pointer_low], at=[0, -4.6, pointer_low]), colour=INK))
    return S


P.part(
    "knob_small",
    "Small knob",
    "knob",
    dict(
        dia=photo(12.52, "S_RIGHT", "skirt; drawing 12.48", 0.1),
        h=photo(18.3, "S_RIGHT", "above the plate; drawing 17.93", 0.15),
        top_dia=photo(9.5, "S_RIGHT", "where the top starts to round", 0.3),
    ),
    look=dict(type="knob", style="pointer", cap_color="#17171a", body_color="#17171a", pointer_color=INK),
    dims=dict(
        body_dia_low=photo(10.8, "S_RIGHT", "4.5 mm above the plate", 0.1),
        body_dia_high=photo(10.16, "S_RIGHT", "16.4 mm above the plate", 0.1),
        skirt_gap=photo(2.09, "S_RIGHT", "underside of the skirt above the plate; the nut shows here", 0.15),
        pointer_w=photo(1.33, "S_TOP", "white line", 0.1),
        pointer_low=photo(3.5, "S_HERO", "the line ends at the top of the skirt", 0.3),
        flute_w=photo(1.3, "S_RIGHT", "five round-ended grooves", 0.2),
        flute_low=photo(6.2, "S_RIGHT", "lower end above the plate", 0.2),
        flute_deep=est(0.5, "read from the notch in the outline of the top, 0.3 to 0.7", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=SMALL,
        solids=knob_solids(SMALL, 6.2, 3.5, 1.33, 5.33, 5.08, 18.3),
        base="top face of the plate",
        c="photo",
        src="S_RIGHT",
        tol=0.1,
    ),
    material="black plastic",
    colour="#17171a",
    finish="satin, white pointer line let in flush",
    detail=[
        "Five grooves 60 degrees apart, the white pointer takes the sixth place (the drawing shows them 72 degrees apart, the photos do not).",
        "The pointer runs from near the centre over the edge down to the skirt.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "S_A7", "end marks at 150 degrees left and right", 3)),
    mount="push fit on the shaft of a potentiometer (shaft not seen)",
    maker_part="AJ7304",
    refs=[
        ("M15R", "side outline on the 43: skirt 12.56, 17.9 high"),
        ("BKNOB", "spare knob of the 43C"),
        ("FRONT", "eleven places on the 43C"),
        ("S_A17", "side outline"),
        ("S_A7", "from above"),
        ("S_G15", "part AJ7304, 11 places"),
        ("S_RIGHT", "real side outline, grooves and nut"),
        ("S_REAR", "from behind"),
        ("S_TOP", "from above"),
    ],
    build=[
        "Turn the outline.",
        "Cut five 1.3 mm grooves with round lower ends, 0.5 mm deep.",
        "Inlay the white line 1.33 mm wide.",
    ],
    unknown=["shape of the shaft hole"],
)
P.part(
    "knob_large",
    "Large knob",
    "knob",
    dict(
        dia=photo(15.68, "S_HERO", "skirt; drawing 15.84", 0.15),
        h=photo(15.05, "S_HERO", "above the plate; drawing 14.2 to 15.3", 0.3),
        top_dia=photo(10.8, "S_HERO", "where the top starts to round", 0.3),
    ),
    look=dict(type="knob", style="pointer", cap_color="#17171a", body_color="#17171a", pointer_color=INK),
    dims=dict(
        body_dia_low=photo(12.28, "S_HERO", "5.8 mm above the plate", 0.15),
        body_dia_high=photo(11.4, "S_HERO", "13 mm above the plate", 0.15),
        skirt_gap=photo(0.95, "S_HERO", "underside of the skirt above the plate", 0.2),
        pointer_w=photo(1.33, "S_TOP", "white line", 0.1),
        pointer_low=photo(4.5, "S_HERO", "the line ends on the shoulder of the skirt", 0.3),
        flute_w=photo(1.3, "S_HERO", "five round-ended grooves", 0.2),
        flute_low=photo(7.8, "S_HERO", "lower end above the plate", 0.3),
        flute_deep=est(0.5, "same as on the small knob", 0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=LARGE,
        solids=knob_solids(LARGE, 7.8, 4.5, 1.33, 6.0, 5.7, 15.05),
        base="top face of the plate",
        c="photo",
        src="S_HERO",
        tol=0.15,
    ),
    material="black plastic",
    colour="#17171a",
    finish="satin, white pointer line let in flush",
    detail=["Same family as the small knob, wide round shoulder, same grooves and pointer."],
    motion=dict(kind="rotate", axis="z", range_deg=drw(300, "S_A7", "end marks at 150 degrees left and right", 3)),
    mount="push fit on the shaft of a potentiometer (shaft not seen)",
    maker_part="AJ7305",
    refs=[
        ("BRES", "on the 43C"),
        ("BKNOB", "spare knob of the 43C"),
        ("BEQ6", "EQ knobs of the 43C"),
        ("S_A17", "side outline"),
        ("S_G15", "part AJ7305"),
        ("S_HERO", "real outline"),
        ("S_HERO2", "real outline"),
        ("S_CLOSE", "close-up"),
    ],
    build=[
        "Turn the outline.",
        "Cut five 1.3 mm grooves with round lower ends, 0.5 mm deep.",
        "Inlay the white line 1.33 mm wide.",
    ],
    unknown=["shape of the shaft hole"],
)
hexa = lambda af, turn=0: [
    [
        round(af / math.sqrt(3) * math.cos(math.radians(60 * k + turn)), 3),
        round(af / math.sqrt(3) * math.sin(math.radians(60 * k + turn)), 3),
    ]
    for k in range(6)
]
P.part(
    "pot_nut",
    "Potentiometer nut",
    "screw",
    dict(
        dia=photo(12.7, "S_RIGHT", "across the corners", 0.3),
        h=photo(1.9, "S_RIGHT", "above the plate, just under the skirt of the small knob", 0.2),
    ),
    look=dict(type="screw", style="hex_nut"),
    dims=dict(
        across_flats=photo(11.0, "S_RIGHT", "two faces seen from the side; drawing 11.1", 0.3),
        hole_dia=est(7.0, "usual thread M7 of a 9 mm potentiometer; hidden under the knob", 0.6),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_RIGHT",
        tol=0.3,
        base="top face of the plate",
        solids=[
            dict(
                xy=hexa(11.0),
                holes=[ring(0, 0, 3.5, 32)],
                h=1.9,
                within=dict(rz=[[0, 0], [6.6, 0], [6.6, 1.35], [5.5, 1.9], [0, 1.9]]),
                metal=True,
                colour="#2f3032",
            )
        ],
    ),
    material="steel, blackened",
    colour="#2f3032",
    finish="blackened metal, bright on the edges (the parts list calls it BK, black)",
    detail=["Shows as a dark ring under the small knobs, hidden under the large ones."],
    maker_part="AB8172",
    refs=[
        ("M15R", "nuts under the small knobs"),
        ("BUSB", "nut under a TRIM knob of the 43C"),
        ("S_G15", "part AB8172 pot nut BK"),
        ("S_A17", "nuts in the rear view"),
        ("S_RIGHT", "nut under the small knob"),
        ("S_REAR", "nuts under the rear row of knobs"),
    ],
    build=["Hexagon 11 mm across flats, 1.9 mm high, upper corners chamfered."],
)

# 3.5 fader cap, levers, crossfader
WIDE = [
    [-10.05, 0],
    [-9.75, 5.75],
    [-9.45, 11.5],
    [-9.38, 13.0],
    [-9.2, 13.8],
    [-8.85, 14.4],
    [-8.3, 14.8],
    [-7.5, 15.0],
    [-5.0, 14.82],
    [-2.5, 14.63],
    [0, 14.55],
    [2.5, 14.63],
    [5.0, 14.82],
    [7.5, 15.0],
    [8.3, 14.8],
    [8.85, 14.4],
    [9.2, 13.8],
    [9.38, 13.0],
    [9.45, 11.5],
    [9.75, 5.75],
    [10.05, 0],
]
half = [
    [4.8, 0],
    [4.77, 0.2],
    [4.67, 0.7],
    [4.57, 1.2],
    [4.41, 2.1],
    [4.13, 3.8],
    [3.89, 5.5],
    [3.7, 7.2],
    [3.55, 8.9],
    [3.42, 10.6],
    [3.34, 11.5],
    [3.27, 12.3],
    [3.2, 12.9],
    [3.06, 13.4],
    [2.9, 13.7],
    [2.6, 14.05],
    [2.4, 14.25],
    [2.0, 14.6],
    [1.6, 14.75],
    [0.9, 15.0],
]
NARROW = [[-a, z] for a, z in half] + [[a, z] for a, z in half[::-1]]
shrink = lambda L, dx, dz: [
    [round(x - math.copysign(min(abs(x), dx), x), 3), round(max(0, z - (dz if z > 1 else 0)), 3)] for x, z in L
]
P.part(
    "fader_cap",
    "Fader cap",
    "fader_cap",
    dict(
        cap=dict(
            w=photo(20.1, "S_HERO", "along the line; drawing 20.2", 0.15),
            d=photo(9.6, "S_RIGHT", "at the base; drawing 9.8 to 9.9", 0.2),
            h=photo(15.0, "S_RIGHT", "the cap itself; the drawing agrees", 0.2),
            color="#17171a",
            line=True,
            line_color=ORANGE,
        )
    ),
    look=dict(type="channel_fader", style="orange_line"),
    dims=dict(
        top_w=photo(18.9, "S_HERO", "11.5 mm above its base", 0.2),
        top_sag=photo(0.45, "S_HERO", "the top is hollow along the line; drawing 0.5", 0.15),
        line_w=photo(1.4, "S_HERO", "orange line over the top and down both ends", 0.2),
        groove_deep=est(0.3, "the line lies a little lower than the two halves in the exploded view", 0.2),
        end_corner_r=photo(1.8, "S_HERO", "upper corners seen from the front", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_HERO",
        tol=0.2,
        base="lower edge of the cap",
        wide=WIDE,
        narrow=NARROW,
        solids=[
            dict(pts=WIDE, d=14, within=dict(pts=NARROW, d=24, turn=90)),
            dict(box=[24, 1.5, 20], at=[0, 0, -2], cut=True),
            dict(pts=shrink(WIDE, 0.3, 0.3), d=1.4, colour=ORANGE),
            dict(pts=shrink(WIDE, 0.9, 0.9), d=1.6, colour="#17171a"),
        ],
    ),
    material="black plastic, two halves with a orange line between them",
    colour="#17171a",
    finish="satin black",
    detail=[
        "Two black halves with a orange line let in between them: over the top and down both ends (white on the Xone:23).",
        "The long sides are slightly hollow (0.27 mm on the drawing) and lean inward; the shoulder under the top edge is round.",
        "One face carries a embossed maker star 9 mm wide: leave it blank. It looks toward the player on the channel faders and to the left on the crossfader.",
    ],
    motion=dict(kind="slide", travel_mm=pub(45, "M16")),
    mount="push fit on a flat metal lever",
    maker_part="AJ5320",
    refs=[
        ("M15", "from above, 20.3 x 10 mm"),
        ("M15R", "both outlines"),
        ("BKNOB", "spare cap of the 43C with its orange line"),
        ("DJ53", "crossfader cap of the 43C"),
        ("S_A17", "front view with both outlines"),
        ("S_A7", "from above, 20.2 x 9.8 mm, hollow sides"),
        ("S_A14", "in the exploded view: two halves and the groove"),
        ("S_G15", "part AJ5320"),
        ("S_HERO", "face with the star"),
        ("S_P1", "orange line on the Xone:23"),
    ],
    build=[
        "Pull the front outline along the depth and keep what it shares with the side outline.",
        "Cut the 1.5 mm groove, set the orange line 0.3 mm lower.",
        "Round the four upright edges by about 1 mm.",
    ],
)
P.part(
    "fader_lever",
    "Lever of a channel fader",
    "other",
    dict(
        w=photo(1.5, "S_HERO", "seen from the front between cap and plate", 0.3),
        d=est(5.0, "a flat lever, seen only from the front", 1.5),
        h=est(22, "from inside the fader up into the cap", 4),
    ),
    look=dict(type="lever"),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_HERO",
        tol=0.4,
        base="10 mm below the top face",
        solids=[dict(box=[1.5, 5.0, 22], bevel=0.2, metal=True, colour="#b9bcbe")],
    ),
    material="steel (est)",
    colour="#b9bcbe",
    finish="bright metal",
    refs=[
        ("BPH", "lever under two caps of the 43C"),
        ("DJ76", "lever and slot of the 43C"),
        ("S_HERO", "bright lever under both caps"),
        ("S_P1", "lever under the left cap"),
        ("S_HERO2", "lever from the right"),
    ],
    build=["Flat bar 1.5 mm wide, standing in the middle of the slot."],
    unknown=["depth and lower end"],
)
s_ = 9.595  # px per mm on every axis of the isometric drawing: the two screw holes are 100 mm apart
P.part(
    "crossfader_unit",
    "Crossfader on its circuit board",
    "other",
    dict(
        w=drw(130.8, "S_A14", "circuit board; the two screw holes 100 mm apart give the scale", 0.6),
        d=drw(29.2, "S_A14", "circuit board", 0.4),
        h=drw(18.0, "S_A14", "board, rim and body", 0.6),
    ),
    look=dict(type="fader_body"),
    dims=dict(
        body_w=drw(110.7, "S_A14", tol=0.5),
        body_d=drw(24.5, "S_A14", tol=0.4),
        body_h=drw(13.0, "S_A14", tol=0.4),
        board_h=drw(2.5, "S_A14", tol=0.4),
        lever_w=drw(6.0, "S_A14", "4.5 at the tip, 7.6 at the foot", 0.4),
        lever_t=photo(1.0, "S_HERO", "seen from the front right; drawing 1.7", 0.2),
        hole_pitch=drw(100, "S_A7", "100 mm apart on the Xone:23; 102 mm on the 43C plate", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="S_A14",
        tol=0.6,
        base="underside of its circuit board, 18 mm below the plate",
        solids=[
            dict(box=[130.8, 29.2, 2.5], at=[-7.5, 0, 0], colour="#1d4a30"),
            dict(box=[112.4, 26.0, 2.5], at=[0, 0, 2.5], colour="#2a2a2c"),
            dict(box=[110.7, 24.5, 13.0], at=[0, 0, 5.0], colour="#2a2a2c"),
            dict(box=[60, 3.8, 9], at=[0, 0, 10.5], cut=True),
            dict(cyl=[3.0, 20], at=[-50, 0, 0], cut=True),
            dict(cyl=[3.0, 20], at=[50, 0, 0], cut=True),
            dict(box=[22, 24, 12], at=[-68, 0, 2.5], bevel=0.6, colour="#d9d6cc"),
            dict(box=[12, 1.8, 6], at=[0, 0, 12.2], colour="#2f3032"),
            dict(pts=[[-3.0, 12], [3.0, 12], [2.4, 34], [-2.4, 34]], d=1.0, metal=True, colour="#b9bcbe"),
        ],
    ),
    material="metal body on a circuit board, metal lever",
    colour="#2a2a2c",
    finish="black body, bright lever",
    detail=[
        "Hangs on two countersunk screws under the plate; a four-pole lead goes to the main board.",
        "Only the slot, its dark slider and the bright lever can be seen from outside.",
    ],
    maker_part="004-632JIT",
    refs=[
        ("M23", "crossfader and bracket of the 43C, part 004-632JIT"),
        ("XFP", "spare crossfader AI11470 for the 43C"),
        ("S_A14", "the crossfader of the Xone:23 on its own"),
        ("S_G14", "how it is changed"),
        ("S_A7", "slot and slider from above"),
        ("S_HERO", "bright lever under the cap"),
    ],
    build=[
        "Body with a long slot on a wider circuit board, plug at the left end.",
        "Bright flat lever, 1 mm thick, up into the cap.",
    ],
    unknown=["the mounting plate between fader and top plate is only mentioned in the text", "colours of the hidden parts"],
)

# 3.6 screws
TORX = lambda r, z, deep: dict(
    xy=[
        [
            round((r if k % 2 == 0 else r * 0.72) * math.cos(math.radians(30 * k)), 3),
            round((r if k % 2 == 0 else r * 0.72) * math.sin(math.radians(30 * k)), 3),
        ]
        for k in range(12)
    ],
    h=deep + 1,
    at=[0, 0, z - deep],
    cut=True,
)
SILVER = "#c3c5c6"
P.part(
    "screw_plate",
    "Countersunk Torx screw of the plate",
    "screw",
    dict(
        dia=photo(5.6, "S_TOP", "bright head in the 6.4 mm countersink", 0.2),
        h=est(8.5, "M3 x 8.5 in the parts list (printed M3 x 85)", 0.5),
    ),
    look=dict(type="screw", style="countersunk_torx"),
    dims=dict(
        opening_dia=photo(6.4, "FRONT", "edge of the countersink in the plate; drawing 6.4", 0.3),
        thread=pub(3.0, "S_G15", "M3"),
        socket_dia=drw(2.98, "S_A7", "inner circle; Torx T8", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_TOP",
        tol=0.2,
        base="tip of the screw; the head is flush with the top face",
        solids=[
            dict(
                rz=[[0, 0], [1.2, 0], [1.5, 0.4], [1.5, 6.9], [2.8, 8.2], [2.8, 8.4], [2.7, 8.5], [0, 8.5]],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(1.2, 8.5, 1.1)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    detail=["Torx T8: six hold the plate, two the crossfader, two the front wall, four the ends, eight the underside."],
    standard="screw_countersunk_torx_iso14581",
    maker_part="AB9037",
    refs=[
        ("FRONT", "eight heads on the plate"),
        ("M21", "T8 screws of the case"),
        ("DJ72", "plate screw of the 43C close up"),
        ("S_G15", "part AB9037"),
        ("S_TOP", "all ten heads"),
        ("S_A14", "drawn beside their holes"),
        ("S_CLOSE", "head in the plate"),
    ],
    build=["Turn head and shank, cut a six-lobed socket."],
)
P.part(
    "screw_fader",
    "Screw of a channel fader",
    "screw",
    dict(
        dia=photo(4.0, "S_TOP", "bright head at both ends of the slot; drawing 3.0 in a 4.5 mm hole", 0.4),
        h=est(5, "short screw into the fader under the plate", 1.5),
    ),
    look=dict(type="screw", style="pan"),
    dims=dict(
        opening_dia=photo(
            4.1, "S_TOP", "open width round the head; the hole of the drawing is 4.49 and just meets the slot", 0.4
        ),
        hole_dia=drw(4.49, "S_A7", "round hole at the end of the slot", 0.1),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_TOP",
        tol=0.4,
        base="tip of the screw, head just below the top face",
        solids=[
            dict(
                rz=[[0, 0], [1.0, 0], [1.25, 0.4], [1.25, 3.6], [2.0, 3.6], [2.0, 4.6], [1.6, 4.95], [0, 5.0]],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(0.95, 5.0, 0.8)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    refs=[
        ("M15", "both ends of each slot, 56.4 mm apart"),
        ("BPH", "real heads on the 43C"),
        ("S_A7", "the same screw on the Xone:23"),
        ("S_TOP", "heads"),
    ],
    build=["Small pan head, 4 mm, sunk in the 4.5 mm hole."],
    unknown=["thread and driver"],
)
P.part(
    "screw_socket",
    "Torx screw of the sockets",
    "screw",
    dict(dia=photo(5.44, "S_REAR", "head", 0.15), h=pub(11.0, "S_G15", "2.5 x 9 mm screw with a 2 mm head", 0.4)),
    look=dict(type="screw", style="button_torx"),
    dims=dict(head_h=photo(2.0, "S_HERO", "1.8 to 2.0 above the plate", 0.2), thread=pub(2.5, "S_G15"), length=pub(9, "S_G15")),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_REAR",
        tol=0.2,
        base="tip of the screw; the head stands 2.0 mm out",
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [0.8, 0.6],
                    [1.25, 1.2],
                    [1.25, 9.0],
                    [2.72, 9.0],
                    [2.72, 9.9],
                    [2.55, 10.5],
                    [2.1, 10.85],
                    [1.4, 11.0],
                    [0, 11.0],
                ],
                metal=True,
                colour=SILVER,
            ),
            dict(TORX(1.35, 11.0, 1.2)),
        ],
    ),
    material="steel, zinc plated",
    colour=SILVER,
    finish="bright zinc",
    detail=[
        "Self-tapping, Torx T10: two at the microphone socket, one between the AUX sockets, four at the master outputs, one in the middle of each RCA block, one above the USB socket."
    ],
    standard="screw_pan_torx_iso14583",
    maker_part="AB9256",
    refs=[
        ("DJ14", "heads at the rear of the 43C"),
        ("DJ83", "heads at the AUX and microphone sockets of the 43C"),
        ("BUSB", "close up"),
        ("S_G15", "part AB9256 2.5 x 9 TORX"),
        ("S_TOP", "two at the microphone socket"),
        ("S_A17", "round heads in the front and rear view"),
    ],
    build=["Low round head 5.44 mm with a six-lobed socket."],
)
# 3.7 keys: one cap shape, 16 x 9 mm
KEYOUT = [[0.0, 0], [0.0, 2.95], [0.12, 3.3], [0.4, 3.62], [0.85, 3.8]]


def key(id, name, places, off, lit, light, words):
    P.part(
        id,
        name,
        "button",
        dict(
            w=drw(16.0, "S_A7", "photo 16.0", 0.12),
            d=drw(8.95, "S_A7", "photo 8.9", 0.12),
            h=photo(1.35, "S_HERO", "top of the key above the plate, 1.2 to 1.5", 0.2),
        ),
        look=dict(type="button", style="lit_full", light=light, cap_color=off),
        dims=dict(
            opening_w=est(16.4, "the cap has a 0.2 mm gap all round in the close-up", 0.15),
            opening_d=est(9.4, "the cap has a 0.2 mm gap all round in the close-up", 0.15),
            corner_r=drw(0.8, "S_A7", tol=0.2),
            edge_round=photo(0.85, "S_CLOSE", "bevelled upper edge", 0.2),
        ),
        profile=dict(
            kind="solids",
            c="photo",
            src="S_CLOSE",
            tol=0.2,
            base="2.45 mm below the top face",
            inset=None,
            solids=[dict(inset=KEYOUT, w=16.0, d=8.95, r=0.8)],
        ),
        material="translucent plastic cap",
        colour=off,
        finish=f"satin; pale blue-grey white when off, evenly lit when on (looks {lit} in the photos)",
        light=dict(colour=light, where="the whole cap"),
        printed=words,
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "short stroke of a small key switch", 0.3)),
        refs=[
            ("M15", "outline and word"),
            ("DJ72" if id in ("key_hpf", "key_bpf", "key_lpf", "key_xfx") else "DJ79", "real key of the 43C, lit"),
            ("DJ09", "lit in the dark"),
            ("BPH" if id == "key_chon" else "BRES" if id == "key_xfx" else "TEASER", "off"),
            ("S_CLOSE", "the same key on the Xone:23, close up"),
        ],
        build=["Rounded box 16 x 8.95 mm, upper edge bevelled 0.85 mm.", "Print the black lettering on top."],
    )


OFF = "#c6d2dc"
key("key_filter", "FILTER key", 4, OFF, "#8f9dff", "#3a4dff", "black FILTER")
key("key_cue", "CUE key", 5, OFF, "#ff8f9b", "#ff2f45", "black CUE")
key("key_chon", "CH ON key", 1, OFF, "#dff0a0", "#a6f000", "black CH ON")
key("key_xfx", "X:FX key", 1, OFF, "#ff7f86", "#ff2f3c", "black X:FX")
key("key_hpf", "HPF key", 1, OFF, "#ffd76a", "#ffc21a", "black HPF over a high-pass curve")
key("key_bpf", "BPF key", 1, OFF, "#f2f5fa", "#eef3ff", "black BPF over a band-pass curve")
key("key_lpf", "LPF key", 1, OFF, "#dbe34a", "#ffc21a", "black LPF over a low-pass curve")
for q in P.parts.values():
    if q["kind"] == "button":
        q["profile"].pop("inset", None)

# 3.8 meter lights
for id, name, light, count in (
    ("led_red", "Meter window, +10", "#ff2a2a", 6),
    ("led_amber", "Meter window, +6 to 0", "#ffb000", 18),
    ("led_green", "Meter window, -3 to -20", "#9be800", 30),
):
    P.part(
        id,
        name,
        "led",
        dict(
            w=drw(2.87, "M15", "opening, outside of the line", 0.1),
            d=drw(5.4, "M15", "opening, outside of the line", 0.1),
            h=photo(
                1.4,
                "BPH",
                "its face lies about 0.6 mm below the top of the 2 mm plate: from the shift against a flush model in INTRO and EQTOP, dark rim in the close-up",
                0.3,
            ),
        ),
        look=dict(type="led", light=light),
        dims=dict(
            opening_w=drw(2.87, "M15", tol=0.1),
            opening_d=drw(5.39, "M15", tol=0.1),
            opening_corner_r=photo(0.8, "DJ91", "corners of the window", 0.2),
            corner_r=photo(0.8, "DJ91", "corners of the window", 0.2),
            pitch=drw(7.49, "M15", "nine in a row", 0.05),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M15",
            tol=0.15,
            base="underside of the plate",
            solids=[dict(inset=[[0.02, 0], [0.02, 1.4]], w=2.87, d=5.39, r=0.8)],
        ),
        material="translucent grey-blue plastic",
        colour="#8fa0b1",
        finish="smooth, face about 0.6 mm below the plate; blue-grey when off",
        light=dict(colour=light, where="the whole window"),
        refs=[
            ("M15", "4 x 9 and 2 x 9 windows"),
            ("DJ91", "main meter fully lit"),
            ("DJ76", "channel meter fully lit"),
            ("BPH", "windows off"),
        ],
        build=["Rounded window 2.87 x 5.39 mm, its face 0.6 mm below the plate."],
    )

# 3.10 microphone socket in the plate (XLR female, turned so that its latch points to the rear)
P.part(
    "mic_xlr",
    "Microphone socket, XLR female",
    "socket",
    dict(dia=drw(22.5, "S_A7", "collar, line centre; photo 22.4", 0.15), h=photo(0.9, "S_HERO", "rim above the plate", 0.3)),
    look=dict(type="socket", style="xlr_female"),
    dims=dict(
        opening_dia=est(20.0, "hidden below the collar", 1.0),
        inner_rim_dia=photo(21.4, "S_TOP", "highest ring", 0.2),
        ring_gap_outer_dia=photo(20.8, "S_TOP", "outer edge of the dark gap for the plug", 0.3),
        insert_dia=photo(15.0, "S_TOP", "insert with the three contacts; drawing 15.7", 0.3),
        contact_hole_dia=drw(2.54, "S_A7", tol=0.2),
        contact_radius=drw(4.0, "S_A7", "contacts from the middle", 0.15),
        depth=est(12, "the gap goes deep and looks black", 4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_TOP",
        tol=0.4,
        base="top face of the plate",
        solids=[
            dict(
                rz=[
                    [9.0, -12],
                    [9.95, -12],
                    [9.95, 0],
                    [11.2, 0],
                    [11.2, 0.35],
                    [10.75, 0.8],
                    [10.55, 0.9],
                    [10.4, 0.8],
                    [10.4, -11],
                    [9.0, -11],
                ],
                colour="#1b1b1d",
            ),
            dict(cyl=[19.5, 1], at=[0, 0, -12], colour="#0b0b0c"),
            dict(rz=[[0, -11], [7.5, -11], [7.5, -0.6], [7.2, -0.2], [0, -0.2]], colour="#3a3b3d"),
            dict(cyl=[2.5, 14], at=[-4.0, 0, -9], cut=True),
            dict(cyl=[2.5, 14], at=[4.0, 0, -9], cut=True),
            dict(cyl=[2.5, 14], at=[0, 4.1, -9], cut=True),
            dict(box=[3.2, 2.6, 10.6], at=[0, -8.7, -11], colour="#2a2a2c"),
        ],
    ),
    material="black plastic",
    colour="#1b1b1d",
    finish="satin black, dark grey insert",
    detail=[
        "The maker's name of the socket is moulded into the insert: leave it blank.",
        "Two bright round-head screws at 45 degrees hold it.",
    ],
    standard="xlr_female_pcb_neutrik_a",
    refs=[
        ("M15", "from above with latch and contacts"),
        ("DJ83", "real socket of the 43C"),
        ("FRONT", "from above"),
        ("S_A7", "the same socket at 25.8 px per mm"),
        ("S_TOP", "real socket"),
        ("S_HERO", "rim height"),
        ("S_CLOSE", "close-up"),
    ],
    build=["Collar 22.4 mm, dark ring gap, insert 15 mm with three 2.5 mm holes, latch toward the rear."],
)

# 3.11 rear sockets. Own x to the right and own y down as seen from behind, own z out of the wall
GOLD = "#c9a552"
P.part(
    "rca_socket",
    "RCA socket",
    "socket",
    dict(dia=photo(8.25, "S_REAR", "gold shell; drawing 8.24", 0.2), protrude=drw(7.1, "S_A7", "in front of the rear wall", 0.2)),
    look=dict(type="socket", style="rca_black"),
    dims=dict(
        recess_dia=drw(11.0, "S_C10", "hole in the wall", 0.2),
        bush_dia=drw(10.0, "S_C10", "black bush in the hole", 0.2),
        shell_inner_dia=photo(6.2, "S_REAR", "dark inside of the shell", 0.3),
        contact_hole_dia=drw(3.3, "S_C10", tol=0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_REAR",
        tol=0.3,
        base="outer face of the rear wall",
        rz=[[0, 0], [4.12, 0], [4.12, 6.8], [3.95, 7.1], [3.3, 7.1], [3.1, 6.8], [3.1, 5.0], [0, 5.0]],
        solids=[
            dict(rz=[[0, -3], [5.0, -3], [5.0, -0.25], [0, -0.25]], colour="#161618"),
            dict(
                rz=[[3.1, -0.3], [4.12, -0.3], [4.12, 6.8], [3.95, 7.1], [3.3, 7.1], [3.1, 6.8], [3.1, -0.3]],
                metal=True,
                colour=GOLD,
            ),
            dict(rz=[[1.65, -0.3], [3.12, -0.3], [3.12, 5.4], [1.65, 5.4], [1.65, -0.3]], colour="#1a1a1c"),
        ],
    ),
    material="gold plated shell, black plastic",
    colour=GOLD,
    finish="bright gold, black bush and insulator",
    detail=[
        "All twenty-four look the same: no red and white rings.",
        "Four sockets form one block with a Torx screw in the middle.",
    ],
    standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    refs=[
        ("BUSB", "shells of the 43C from the side"),
        ("DJ15", "gold shell 8.25 mm on the 43C, black bush"),
        ("M15R", "rings of every socket"),
        ("S_C10", "rings of the socket on the Xone:23C"),
        ("S_A7", "shells from above, 7.1 mm long"),
        ("S_REAR", "real sockets"),
        ("S_LEFT", "shells from the side"),
        ("S_BOARD", "the block from inside"),
        ("S_G10", "which socket is which"),
    ],
    build=["11 mm hole with a bare metal edge, 10 mm black bush, gold shell 8.25 mm outside and 6.2 mm inside, 7.1 mm long."],
    unknown=["depth of the insulator in the shell"],
)
P.part(
    "xlr_male",
    "Main output socket, XLR male",
    "socket",
    dict(dia=drw(22.4, "S_C10", "flange", 0.2), protrude=drw(1.85, "S_A7", "1.75 to 1.9 in front of the wall", 0.2)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        pin_tip_depth=photo(3.1, "DJ15", "tips behind the wall face, from the shift against a model with 0.6", 1.0),
        ring_inner_dia=drw(16.7, "S_C10", "opening for the plug", 0.3),
        pin_dia=photo(2.5, "S_REAR", "three gold pins", 0.2),
        pin_radius=drw(4.03, "S_C10", "left, right and below the middle", 0.15),
        depth=est(13, "the pins stand in a deep dark cup", 3),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="S_C10",
        tol=0.4,
        base="outer face of the rear wall",
        solids=[
            dict(
                rz=[
                    [8.35, -13],
                    [9.6, -13],
                    [9.6, 0],
                    [11.2, 0],
                    [11.2, 1.3],
                    [10.7, 1.85],
                    [8.75, 1.85],
                    [8.35, 1.4],
                    [8.35, -13],
                ],
                colour="#2c2d2f",
            ),
            dict(cyl=[17.5, 1], at=[0, 0, -13.5], colour="#0e0e0f"),
        ]
        + [
            dict(rz=[[0, 0], [1.25, 0], [1.25, 8.3], [0.9, 9.1], [0, 9.4]], at=[x, y, -12.5], metal=True, colour=GOLD)
            for x, y in ((-4.03, 0), (4.03, 0), (0, 4.03))
        ]
        + [dict(box=[1.8, 0.8, 10], at=[-0.75, 7.4, -12.5], metal=True, colour="#dcdcd6")],
    ),
    material="dark grey plastic ring, gold plated pins",
    colour="#2c2d2f",
    finish="satin plastic, gold pins",
    detail=[
        "A maker's word is moulded into the bottom of the cup: leave it blank.",
        "Two Torx screws at 45 degrees: upper left and lower right as seen from behind.",
    ],
    standard="xlr_male_pcb_neutrik_a",
    refs=[
        ("BXL", "real sockets of the 43C"),
        ("DJ14", "right output"),
        ("M15R", "rings and pins"),
        ("S_C10", "rings, pins and screws on the Xone:23C"),
        ("S_A17", "the same in the dimension drawing"),
        ("S_REAR", "real sockets"),
        ("S_G10", "MASTER L and R"),
    ],
    build=["Flange 22.4 mm, 1.85 mm out, cup 16.7 mm, three gold pins 2.5 mm."],
)
P.part(
    "rocker_switch",
    "Power switch",
    "switch",
    dict(
        w=drw(15.15, "S_C10", "frame", 0.2),
        hgt=drw(21.0, "S_C10", "frame", 0.2),
        protrude=photo(7.35, "S_LEFT", "raised end of the rocker; frame 1.9", 0.4),
    ),
    look=dict(type="switch", style="rocker"),
    dims=dict(
        frame_out=drw(1.9, "S_A7", "frame in front of the wall", 0.2),
        key_w=photo(9.6, "S_REAR", "rocker", 0.2),
        key_hgt=photo(16.0, "S_REAR", "rocker", 0.2),
        opening_hgt=drw(17.55, "S_C10", "hole in the frame", 0.2),
        opening_w_frame=drw(11.1, "S_C10", "hole in the frame", 0.2),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="S_REAR",
        tol=0.5,
        base="outer face of the rear wall",
        solids=[
            dict(inset=[[0.15, 0], [0, 0.2], [0, 1.4], [0.5, 1.9]], w=15.15, d=21.0, r=0.6),
            dict(box=[11.1, 17.55, 12], at=[0, -0.4, 0.4], cut=True),
            dict(
                pts=[[-8.0, 0.4], [-8.0, 1.7], [-7.4, 2.0], [3.75, 7.35], [4.6, 7.0], [7.4, 2.4], [8.0, 0.4]],
                d=9.6,
                turn=90,
                at=[0, -0.4, 0],
                round=0.3,
            ),
        ],
    ),
    material="black plastic",
    colour="#19191b",
    finish="satin black",
    detail=["Drawn in the OFF position: the lower end stands out.", "The sides of the rocker are slightly rounded outward."],
    motion=dict(kind="rock", axis="x", travel_deg=est(20, "two positions, seen only in one", 6)),
    standard="rocker_13x19",
    refs=[
        ("M15R", "frame 15.1 x 21.0 mm"),
        ("DJ15", "real switch of the 43C, OFF"),
        ("SREAR", "real switch"),
        ("S_C10", "frame and rocker on the Xone:23C"),
        ("S_REAR", "real switch, OFF"),
        ("S_A7", "from above: frame and raised end"),
        ("S_G10", "power switch"),
        ("S_LEFT", "from the side"),
    ],
    build=["Frame 15.15 x 21 mm, 1.9 mm out.", "Rocker 9.6 x 16 mm, ridge near its lower end."],
)
P.part(
    "ground_post",
    "Earth post",
    "terminal",
    dict(dia=drw(16.0, "S_A17", "knurled disc", 0.15), protrude=pub(9.6, "S_A17")),
    look=dict(type="terminal", style="ground"),
    dims=dict(neck_dia=drw(7.8, "S_A7", "between wall and disc", 0.2), disc_t=drw(2.9, "S_A7", tol=0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="S_A7",
        tol=0.25,
        base="outer face of the rear wall",
        rz=[[0, 0], [3.9, 0], [3.9, 6.6], [7.6, 6.6], [8.0, 7.0], [8.0, 9.1], [7.5, 9.6], [0, 9.6]],
        solids=[
            dict(
                rz=[
                    [0, 0],
                    [3.9, 0],
                    [3.9, 6.6],
                    [7.6, 6.6],
                    [8.0, 7.0],
                    [8.0, 9.1],
                    [7.5, 9.6],
                    [6.6, 9.6],
                    [6.4, 9.45],
                    [0, 9.45],
                ],
                metal=True,
                colour="#c2c3c2",
            )
        ],
    ),
    material="nickel plated brass",
    colour="#c2c3c2",
    finish="bright metal, fine knurl on the rim, turned face",
    standard="ground_terminal_knurled_din464_m4",
    refs=[
        ("DJ14", "real post of the 43C"),
        ("M15R", "16.4 mm wide on the drawing"),
        ("BREAR", "from behind"),
        ("S_A17", "9.6 mm out, 16 mm round"),
        ("S_A7", "side view of neck and disc at the rear edge"),
        ("S_LEFT", "real post from the side"),
        ("S_REAR", "from behind"),
        ("S_G10", "grounding post"),
    ],
    build=["Turn neck and disc, knurl the rim finely (about 60 ridges)."],
    unknown=["number of ridges"],
)
# 3.12 front sockets
P.part(
    "jack_6_35",
    "Headphone socket 6.35 mm",
    "socket",
    dict(dia=drw(15.6, "S_A7", "washer", 0.15), h=pub(4.6, "S_A17")),
    look=dict(type="socket", style="jack_6_35_hex"),
    dims=dict(
        opening_dia=est(9.2, "hidden below the washer", 1.0),
        washer_t=drw(1.28, "S_A7", tol=0.1),
        cone_top_dia=drw(13.2, "S_A7", tol=0.15),
        nut_across_flats=drw(11.2, "S_A17", "guide: 11 mm socket", 0.15),
        hole_dia=drw(6.4, "S_A17", tol=0.2),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="S_A7",
        tol=0.15,
        base="top face of the plate",
        solids=[
            dict(
                rz=[[3.2, -4], [4.5, -4], [4.5, 0], [7.8, 0], [7.8, 1.28], [6.6, 2.5], [3.2, 2.5], [3.2, -4]],
                metal=True,
                colour="#b4b6b8",
            ),
            dict(
                xy=hexa(11.2),
                holes=[ring(0, 0, 3.2, 40)],
                h=2.15,
                at=[0, 0, 2.5],
                within=dict(rz=[[0, 2], [6.5, 2], [6.5, 3.35], [5.9, 3.75], [3.1, 4.65], [0, 4.65]]),
                metal=True,
                colour="#b4b6b8",
            ),
            dict(cyl=[8.8, 0.8], at=[0, 0, -4.4], colour="#0b0b0c"),
        ],
    ),
    material="nickel plated metal",
    colour="#b4b6b8",
    finish="bright metal, dark hole",
    detail=["Washer, cone and hexagon in one turned nut (the guide calls it the headphone bezel, 11 mm across flats)."],
    standard="jack_6_35_nut_neutrik_nmj2hc_s",
    refs=[
        ("BPH", "on the 43C"),
        ("DJ76", "on the 43C"),
        ("M15", "from above: 15.8 mm washer, hexagon, 6.4 mm hole"),
        ("S_A17", "from the front, 4.6 mm out"),
        ("S_G14", "bezel, 11 mm socket"),
        ("S_HERO", "real nut"),
        ("S_P1", "on the Xone:23"),
    ],
    build=["Washer 15.6 mm, cone, hexagon 11.2 mm with a chamfered front, 6.4 mm hole."],
)
P.part(
    "jack_3_5",
    "Headphone socket 3.5 mm",
    "socket",
    dict(dia=photo(6.3, "S_HERO", "ring; drawing 6.0 to 6.3", 0.2), h=drw(1.15, "S_A7", tol=0.1)),
    look=dict(type="socket", style="jack_3_5"),
    dims=dict(opening_dia=est(6.5, "just round the ring", 0.2), hole_dia=drw(3.5, "S_A17", tol=0.2)),
    profile=dict(
        kind="solids",
        c="drw",
        src="S_A7",
        tol=0.2,
        base="top face of the plate",
        solids=[
            dict(
                rz=[[1.75, -6], [3.15, -6], [3.15, 0.85], [2.9, 1.15], [1.95, 1.15], [1.75, 0.95], [1.75, -6]],
                metal=True,
                colour="#b4b6b8",
            ),
            dict(cyl=[5, 0.8], at=[0, 0, -6.5], colour="#0b0b0c"),
        ],
    ),
    material="nickel plated metal ring",
    colour="#b4b6b8",
    finish="bright metal, dark hole",
    standard="jack_3_5_plain_samesky_sj1_353",
    refs=[
        ("BPH", "on the 43C"),
        ("DJ76", "on the 43C"),
        ("M15", "from above, ring 6.4 mm"),
        ("S_A7", "side view, 1.15 mm out"),
        ("S_G8", "headphone socket for both plugs"),
        ("S_HERO", "real ring"),
        ("S_P1", "on the Xone:23"),
    ],
    build=["Plain ring 6.3 mm, 1.15 mm out, 3.5 mm hole."],
)


# 3.14 the dry/wet knob of the effect loop, a third knob type that the Xone:23 does not have
FXP = [
    [0, 0.87],
    [10.4, 0.87],
    [10.46, 1.1],
    [10.25, 2.83],
    [9.95, 3.4],
    [9.3, 4.2],
    [8.65, 4.93],
    [8.42, 5.25],
    [8.33, 8.0],
    [8.2, 11.4],
    [8.07, 14.7],
    [7.9, 15.4],
    [7.5, 15.85],
    [6.9, 16.15],
    [5.7, 16.42],
    [4.6, 16.58],
    [2.5, 16.75],
    [0, 16.8],
]


def flutes(L, n, low, r_low, r_top, top, flute, deep, pointer_low, pointer_w, reach):
    """turned body with n-1 grooves; the pointer takes the place toward the rear and runs from the middle over the edge down to the shoulder"""
    S = [dict(rz=L)]
    lean = (r_low - r_top) / (top - low)
    for k in range(1, n):
        a = 2 * math.pi * k / n
        ux, uy = math.sin(a), -math.cos(a)
        r0 = r_low + flute / 2 - deep
        S.append(dict(ball=flute, at=[r0 * ux, r0 * uy, low + flute / 2], cut=True))
        S.append(
            dict(cyl=[flute, top - low + 3], at=[r0 * ux, r0 * uy, low + flute / 2], axis=[-lean * ux, -lean * uy, 1], cut=True)
        )
    fat = [[r + (0.1 if r else 0), z + (0.1 if z > top - 1.8 else 0)] for r, z in L]
    S.append(
        dict(rz=fat, within=dict(box=[pointer_w, reach, top + 2 - pointer_low], at=[0, -reach / 2, pointer_low]), colour=INK)
    )
    return S


P.part(
    "knob_fx",
    "Dry/wet knob",
    "knob",
    dict(
        dia=drw(20.9, "M15R", "skirt; 21.0 on the panel drawing", 0.25),
        h=drw(16.8, "M15R", "its middle is hidden behind a small knob in the drawing; the crown is read to r 4.6", 0.4),
        top_dia=drw(13.8, "M15", "edge of the crown", 0.4),
    ),
    look=dict(type="knob", style="pointer", cap_color="#17171a", body_color="#17171a", pointer_color=INK),
    dims=dict(
        body_dia_low=drw(16.85, "M15R", "5.3 mm above the plate; 17.3 on the panel drawing", 0.3),
        body_dia_high=drw(16.15, "M15R", "14.7 mm above the plate", 0.3),
        skirt_gap=drw(0.87, "M15R", "underside above the plate", 0.2),
        shoulder_h=drw(4.93, "M15R", "the skirt ends here", 0.2),
        pointer_w=drw(1.2, "M15", "white line with a round end in the middle", 0.15),
        pointer_low=photo(5.0, "DJ79", "ends on the shoulder of the skirt", 0.4),
        flute_count=drw(9, "M15", "36 degrees apart, the pointer takes the tenth place", 0),
        flute_w=drw(1.3, "M15", tol=0.2),
        flute_low=drw(9.1, "M15R", "lower round end above the plate", 0.3),
        flute_deep=drw(0.5, "M15", tol=0.2),
    ),
    profile=dict(
        kind="revolve",
        rz=FXP,
        solids=flutes(FXP, 10, 9.1, 8.3, 8.07, 16.8, 1.3, 0.5, 5.0, 1.2, 11.5),
        base="top face of the plate",
        c="drw",
        src="M15R",
        tol=0.3,
    ),
    material="black plastic",
    colour="#17171a",
    finish="soft satin, white pointer line let in flush",
    detail=[
        "Same family as the two smaller knobs: wide skirt with a hollow shoulder, short grooves, flat crown.",
        "One spare lies in the box.",
    ],
    motion=dict(
        kind="rotate", axis="z", range_deg=est(300, "same potentiometer family as the other knobs; arrows at DRY and WET", 10)
    ),
    mount="push fit on the shaft of a potentiometer",
    refs=[
        ("M15R", "side outline behind the small knobs"),
        ("M15", "from above with its nine grooves"),
        ("DJ79", "real knob close up"),
        ("BKNOB", "the spare knob beside the two smaller types"),
        ("EQTOP", "from above"),
    ],
    build=["Turn the outline.", "Cut nine 1.3 mm grooves from h 9.1 to the crown.", "Inlay the white line 1.2 mm wide."],
    unknown=["shape of the shaft hole"],
)

# 3.15 slide switches: a black ribbed slider over an orange plate
P.part(
    "switch_slider",
    "Slider of a small slide switch",
    "switch",
    dict(
        w=photo(5.1, "DJ86", "ribbed top", 0.15),
        d=photo(3.6, "DJ86", "3.4 to 4.0", 0.4),
        h=est(0.8, "the top stands a little above the plate in the slanting close-ups", 0.6),
    ),
    look=dict(type="switch", style="slide", cap_color="#121214"),
    dims=dict(
        rib_count=photo(10, "DJ86", "ribs across", 1),
        rib_pitch=photo(0.5, "DJ86", tol=0.08),
        travel=photo(5.4, "DJ86", "from the right stop, 2.7 mm off the middle", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="DJ86",
        tol=0.4,
        base="top of the orange plate, 2.0 mm below the top face",
        solids=[dict(box=[5.1, 3.6, 2.55], bevel=0.1)]
        + [dict(box=[0.3, 3.6, 0.3], at=[-2.3 + 0.511 * k, 0, 2.5], bevel=0.1) for k in range(10)],
    ),
    material="black plastic",
    colour="#121214",
    finish="satin with ten fine ribs",
    motion=dict(kind="slide", axis="x", travel_mm=photo(5.4, "DJ86", tol=0.4)),
    refs=[
        ("DJ86", "curve switch from above, very close"),
        ("DJ84", "input switch"),
        ("DJ79", "XFADE switch"),
        ("BIN", "input switches at an angle"),
        ("M15", "all eleven switches"),
    ],
    build=["Block 5.1 x 3.6 mm with ten ribs."],
    unknown=["exact height"],
)
P.part(
    "switch_ground",
    "Orange plate under a slide switch",
    "panel",
    dict(
        w=est(13.0, "wider than the 11.1 mm opening", 1.5),
        d=photo(4.65, "DJ86", "fills the opening from edge to edge", 0.3),
        h=est(0.5, "thin plate", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(
        opening_w=photo(11.1, "DJ86", "scaled on the word XFADER; drawing 11.17", 0.15),
        opening_d=photo(4.65, "DJ86", "drawing 4.67", 0.15),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="DJ86",
        tol=0.5,
        base="2.5 mm below the top face",
        solids=[dict(box=[13.0, 6.0, 0.5], colour="#e8842a")],
    ),
    material="brushed plate, printed orange",
    colour="#e8842a",
    finish="semi-gloss with fine brush lines",
    refs=[("DJ86", "brushed orange plate beside the slider"), ("BIN", "input switches"), ("BFRQ", "curve switch")],
    build=["Thin orange plate under each of the eleven openings."],
    unknown=["whether it is one long strip under several switches"],
)

# 3.16 AUX sockets in the plate
for id, name, col in (
    ("rca_aux_white", "AUX socket L, RCA with a white ring", "#e9e6df"),
    ("rca_aux_red", "AUX socket R, RCA with a red ring", "#c8362c"),
):
    P.part(
        id,
        name,
        "socket",
        dict(dia=drw(8.28, "M15R", "gold shell", 0.2), h=drw(5.2, "M15R", "above the plate", 0.25)),
        look=dict(type="socket", style="rca"),
        dims=dict(
            opening_dia=est(11.0, "drawing 10.3 to 11.0, dark ring round the shell", 0.4),
            recess_dia=drw(10.3, "M15", "dark ring round the shell", 0.4),
            insulator_dia=photo(6.3, "FRONT", "coloured insert", 0.4),
            contact_hole_dia=photo(3.0, "FRONT", tol=0.4),
        ),
        profile=dict(
            kind="solids",
            c="drw",
            src="M15R",
            tol=0.3,
            base="top face of the plate",
            solids=[
                dict(rz=[[0, -3], [5.1, -3], [5.1, -0.2], [0, -0.2]], colour="#141416"),
                dict(
                    rz=[[3.15, -0.3], [4.14, -0.3], [4.14, 4.9], [3.95, 5.2], [3.35, 5.2], [3.15, 4.9], [3.15, -0.3]],
                    metal=True,
                    colour=GOLD,
                ),
                dict(rz=[[1.5, -0.3], [3.17, -0.3], [3.17, 4.4], [1.5, 4.4], [1.5, -0.3]], colour=col),
            ],
        ),
        material="gold plated shell, plastic insert",
        colour=GOLD,
        finish="bright gold",
        detail=["Both sit in one block with a Torx screw between them; bare metal shows between the two holes."],
        standard="rca_jack_pcb",
        refs=[
            ("DJ83", "both sockets close up"),
            ("FRONT", "from above"),
            ("M15R", "side view above the plate"),
            ("M15", "from above"),
            ("EQTOP", "from above"),
        ],
        build=["Shell 8.3 mm, 5.2 mm high, coloured insert with a 3 mm hole."],
    )

# 3.17 USB select switches of the rear
P.part(
    "push_usb",
    "USB line/phono push switch",
    "button",
    dict(
        w=photo(5.3, "DJ15", "white cap; 5.0 to 5.5", 0.3),
        hgt=photo(5.3, "DJ15", "white cap", 0.3),
        protrude=photo(
            4.2,
            "BUSB",
            "not pressed (LN), scaled on the 7.1 mm shells beside it; 4.5 drawn for the same switch of the Xone:24C",
            0.7,
        ),
    ),
    look=dict(type="switch", style="push square", cap_color="#efece6"),
    dims=dict(opening_mm=photo(6.3, "DJ15", "dark gap round the cap", 0.3), edge_round=photo(0.4, "BUSB", tol=0.2)),
    profile=dict(
        kind="solids",
        c="photo",
        src="DJ15",
        tol=0.4,
        base="outer face of the rear wall",
        solids=[
            dict(inset=[[0.0, -4], [0.0, 3.8], [0.12, 4.08], [0.4, 4.2]], w=5.3, d=5.3, r=0.5),
            dict(box=[6.2, 6.2, 0.5], at=[0, 0, -4], colour="#0b0b0c"),
        ],
    ),
    material="white plastic",
    colour="#efece6",
    finish="satin white",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "latching push switch: out is LN, in is PH", 1.0)),
    refs=[
        ("BUSB", "two switches from the side"),
        ("DJ15", "from behind"),
        ("DJ14", "from behind"),
        ("C1", "drawing with LN / PH signs"),
        ("C2", "what they do"),
    ],
    build=["White block 5.3 mm square, 4.2 mm out, edges rounded 0.4 mm."],
    unknown=["how far it goes in"],
)

# 3.18 USB, X:LINK, mains
STEEL = "#b8babb"
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(
        w=photo(11.5, "DJ15", "metal frame, 11.1 to 12.0 on three photos", 0.3),
        hgt=photo(11.0, "DJ15", "z 14.0 to 25.0", 0.4),
        protrude=est(0.6, "frame just in front of the wall", 0.4),
    ),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=pub(8.45, "std:usb-b-receptacle", tol=0.1),
        opening_h=pub(7.78, "std:usb-b-receptacle", tol=0.1),
        tab_dia=photo(5.6, "BXL", "round ear with a screw above the frame", 0.3),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="BXL",
        tol=0.4,
        base="outer face of the rear wall",
        solids=[
            dict(box=[11.5, 11.0, 0.9], at=[0, 0, -0.3], bevel=0.15, metal=True, colour=STEEL),
            dict(
                xy=[[-4.25, 3.9], [4.25, 3.9], [4.25, -1.6], [2.0, -3.9], [-2.0, -3.9], [-4.25, -1.6]],
                h=6,
                at=[0, 0, -3.5],
                cut=True,
            ),
            dict(box=[10.5, 10.0, 0.6], at=[0, 0, -9], colour="#101011"),
            dict(
                rz=[[4.0, -9], [5.6, -9], [5.6, -0.4], [4.0, -0.4], [4.0, -9]],
                within=dict(box=[10.4, 10.0, 12], at=[0, 0, -10]),
                colour="#1a1a1c",
            ),
            dict(box=[5.6, 3.2, 8.2], at=[0, 0.1, -8.8], colour="#e8e6e0"),
            dict(box=[11.6, 0.6, 1.0], at=[0, 5.4, -0.3], metal=True, colour=STEEL),
        ],
    ),
    material="nickel plated steel, light plastic tongue",
    colour=STEEL,
    finish="bright metal",
    detail=["A round ear above the frame carries a Torx screw (screw_usb).", "A thin lip shows along the lower edge."],
    standard="usb-b-receptacle",
    refs=[
        ("BXL", "real socket close up"),
        ("DJ15", "from behind"),
        ("SREAR", "from behind"),
        ("BREAR", "from behind"),
        ("C1", "place"),
        ("Q3", "item 12"),
    ],
    build=["Frame 11.5 x 11 mm with the usual opening, slanted upper corners, light tongue in the middle."],
    unknown=["how far the frame stands out"],
)
P.part(
    "rj45",
    "X:LINK socket, RJ45",
    "socket",
    dict(
        w=photo(16.0, "DJ15", "metal frame, 15.8 to 16.3 on three photos", 0.3),
        hgt=photo(12.9, "DJ15", "z 13.0 to 25.9", 0.4),
        protrude=est(0.7, "frame just in front of the wall", 0.4),
    ),
    look=dict(type="socket", style="rj45"),
    dims=dict(
        opening_w=photo(11.8, "DJ15", "dark opening", 0.4),
        opening_h=photo(8.6, "DJ15", "without the notch of the latch below", 0.5),
        latch_w=photo(6.8, "DJ15", "lower notch between the two bright shield springs", 0.5),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="DJ15",
        tol=0.5,
        base="outer face of the rear wall",
        solids=[
            dict(box=[16.0, 12.9, 1.0], at=[0, 0, -0.3], bevel=0.15, metal=True, colour=STEEL),
            dict(
                xy=[[-5.9, -4.4], [5.9, -4.4], [5.9, 2.6], [3.4, 2.6], [3.4, 5.6], [-3.4, 5.6], [-3.4, 2.6], [-5.9, 2.6]],
                h=6,
                at=[0, 0, -3.5],
                cut=True,
            ),
            dict(box=[14.6, 11.6, 0.6], at=[0, 0, -11], colour="#0c0c0d"),
        ]
        + [dict(box=[0.4, 5.0, 0.4], at=[-3.57 + 1.02 * k, -1.8, -6.0], metal=True, colour=GOLD) for k in range(8)]
        + [dict(box=[2.2, 0.5, 5], at=[s * 4.6, 2.9, -4.5], metal=True, colour="#d9dbdc") for s in (-1, 1)],
    ),
    material="nickel plated steel shield",
    colour=STEEL,
    finish="bright metal",
    detail=["Latch notch at the lower side. No lights."],
    standard="rj45",
    refs=[
        ("BXL", "real socket close up"),
        ("DJ15", "from behind"),
        ("SREAR", "from behind"),
        ("BREAR", "from behind with its contacts"),
        ("C1", "place"),
        ("Q3", "item 11"),
    ],
    build=["Frame 16 x 12.9 mm, opening with the latch notch below, eight gold contacts at the upper side."],
    unknown=["how far the frame stands out"],
)
P.part(
    "iec_inlet",
    "Mains inlet, IEC C14",
    "socket",
    dict(
        w=drw(28.1, "M15R", "flange", 0.2),
        hgt=drw(19.3, "M15R", "flange", 0.2),
        protrude=est(1.2, "thin flange of a snap-in inlet", 0.6),
    ),
    look=dict(type="socket", style="iec_c14"),
    dims=dict(
        opening_w=photo(23.6, "DJ15", "cavity", 0.5),
        opening_h=photo(16.0, "DJ15", "cavity", 0.5),
        pin_w=drw(1.9, "M15R", "seen from the front", 0.3),
        pin_h=drw(4.2, "M15R", tol=0.3),
        pin_dx=drw(7.0, "M15R", "line and neutral left and right of the middle", 0.15),
        earth_above=photo(4.2, "DJ15+BREAR+SREAR", "middle of the earth pin above the other two", 0.4),
        pin_tip_depth=photo(
            8.0, "DJ15+BREAR+SREAR", "tips of line and neutral behind the wall face; the earth pin comes 3 mm further out", 1.0
        ),
        opening_dx=photo(1.0, "DJ15+BREAR", "the cavity sits right of the middle of the flange as seen from behind", 0.4),
        opening_dy=photo(-0.9, "BREAR", "and above it", 0.4),
    ),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15R",
        tol=0.5,
        base="outer face of the rear wall",
        solids=[
            dict(inset=[[0, 0], [0, 0.8], [0.4, 1.2]], w=28.1, d=19.3, r=1.2),
            dict(
                xy=[[-11.8, 8.0], [11.8, 8.0], [11.8, -3.0], [7.0, -8.0], [-7.0, -8.0], [-11.8, -3.0]],
                h=6,
                at=[1.0, -0.9, -3.5],
                cut=True,
            ),
            dict(box=[25.5, 17.5, 0.8], at=[0, 0, -16], colour="#0b0b0c"),
        ]
        + [
            dict(box=[1.9, 4.0, 15.5 - deep], at=[x, y, -15.5], bevel=0.3, metal=True, colour="#c9cbcc")
            for x, y, deep in ((-6.35, 2.2, 8.0), (7.65, 2.2, 8.0), (0.65, -2.0, 5.0))
        ],
    ),
    material="black plastic, nickel plated pins",
    colour="#141416",
    finish="satin black",
    detail=[
        "Upper corners of the cavity are slanted, the earth pin sits above the other two.",
        "Drawn: 28.1 x 19.3 mm with r 1.2.",
    ],
    standard="iec-c14",
    refs=[
        ("M15R", "flange, cavity and pins"),
        ("DJ15", "real inlet"),
        ("SREAR", "real inlet"),
        ("BREAR", "real inlet"),
        ("Q3", "item 13"),
    ],
    build=["Flange 28.1 x 19.3 mm, cavity 23.6 x 16 mm with slanted upper corners, three pins."],
    unknown=["exact height of the flange"],
)
P.part(
    "serial_label",
    "Serial number label",
    "label",
    dict(
        w=drw(34.73, "M15R", "field; label on the photo 34.6", 0.3),
        hgt=drw(6.4, "M15R", "photo 6.6", 0.3),
        protrude=est(0.1, "a paper or foil label", 0.05),
    ),
    look=dict(type="label"),
    dims=dict(inner_w=photo(32.0, "DJ14", "white sticker with round corners on the printed white field", 0.6)),
    profile=dict(
        kind="solids",
        c="drw",
        src="M15R",
        tol=0.3,
        base="outer face of the rear wall",
        solids=[
            dict(box=[34.73, 6.4, 0.05], colour="#dfe3e4"),
            dict(box=[32.0, 5.6, 0.12], r=0.8, at=[-0.5, -0.2, 0], colour="#f1f1ee"),
        ],
    ),
    material="white label",
    colour="#f1f1ee",
    finish="matt; the number itself is not copied",
    refs=[("M15R", "field"), ("DJ14", "real label"), ("SREAR", "real label"), ("BREAR", "real label")],
    build=["Thin white rectangle without a number."],
)
for id, name, w, h, r, k, t in (
    (
        "sticker_serato",
        "Partner sticker 1 on the front",
        25.0,
        16.2,
        0.6,
        "DJ87",
        "black and white print, reads as a partner's sign: leave blank",
    ),
    (
        "sticker_inno",
        "Partner sticker 2 on the front",
        26.3,
        18.6,
        1.4,
        "DJ88",
        "grey and black print with a white edge, a partner's sign: leave blank",
    ),
):
    P.part(
        id,
        name,
        "label",
        dict(
            w=photo(w, "INTRO", "read on the flattened front wall", 0.6),
            hgt=photo(h, "INTRO", tol=0.6),
            protrude=est(0.1, "film sticker", 0.05),
        ),
        look=dict(type="label"),
        dims=dict(corner_r=photo(r, k, tol=0.4)),
        profile=dict(
            kind="solids", c="photo", src="INTRO", tol=0.6, base="floor of the sunk panel", solids=[dict(box=[w, h, 0.1], r=r)]
        ),
        material="printed film",
        colour="#b9babb" if id == "sticker_inno" else "#d8d8d6",
        finish="glossy, " + t,
        refs=[
            (k, "close up"),
            ("INTRO", "place on the front"),
            ("DJ97", "both stickers"),
            ("SANGLE", "both stickers, about 5 mm higher on this unit"),
        ],
        build=["Thin blank rectangle."],
    )

# 3.19 loose pieces of the box
P.part(
    "rca_plug_cap",
    "Blind plug for an RCA socket",
    "other",
    dict(
        dia=photo(11.0, "BKNOB", "head, scaled on the 20.1 mm spare cap in the same photo", 1.0),
        h=photo(24.0, "BKNOB", "from the head to the tip of the pin; seen at an angle", 2.5),
    ),
    look=dict(type="plug"),
    dims=dict(
        shell_dia=photo(8.7, "BKNOB", "gold shell with four slits", 0.8),
        pin_dia=photo(2.9, "BKNOB", tol=0.4),
        pin_out=photo(6.5, "BKNOB", "pin in front of the shell", 1.0),
    ),
    profile=dict(
        kind="solids",
        c="photo",
        src="BKNOB",
        tol=1.5,
        base="tip of the pin, plug standing on it",
        solids=[
            dict(rz=[[0, 0], [0.9, 0.2], [1.45, 0.9], [1.45, 13], [0, 13]], metal=True, colour=GOLD),
            dict(rz=[[3.95, 6.5], [4.35, 6.5], [4.35, 13], [3.95, 13], [3.95, 6.5]], metal=True, colour=GOLD),
            dict(box=[9.5, 1.0, 5], at=[0, 0, 6], cut=True),
            dict(
                rz=[
                    [0, 13],
                    [4.9, 13],
                    [5.1, 13.4],
                    [5.1, 15.5],
                    [4.0, 16.4],
                    [3.7, 18.5],
                    [4.6, 19.6],
                    [5.5, 20.8],
                    [5.5, 22.2],
                    [4.6, 23.5],
                    [2.8, 23.9],
                    [0, 24.0],
                ]
            ),
        ],
    ),
    material="black plastic handle, gold plated contact",
    colour="#161618",
    finish="satin black",
    detail=["Four of them lie in the box."],
    refs=[("BKNOB", "all four"), ("BBOX", "with the other parts of the box")],
    build=["Turn handle, shell and pin.", "Supplied with the unit, left off in the normal view."],
    unknown=["lengths are only good to about 2 mm: the plugs lie at an angle"],
)

# ---- 4. PLACES --------------------------------------------------------------------------------------------------------------
cx, cy = drw(160, "M15", tol=0.1), drw(178.85, "M15", tol=0.3)
P.place("tray", "tray", cx, cy, FOOT)
P.place("case", "case", cx, cy, drw(6.2, "M15R", tol=0.2), parent="tray")
P.place("top_cover", "top_cover", cx, cy, drw(90.2, "M15R", tol=0.2), parent="case")
for i, (x, y) in enumerate(((38, 41), (282, 41), (38, 321), (282, 321)), 1):
    P.place(
        "foot",
        f"foot_{i}",
        photo(x, "SREAR+M21", "37.1 to 41 on both photos", 1.5),
        photo(y, "M21", "flattened photo of the underside", 2.5),
        0,
        parent="tray",
    )
for n, x, y in PS:
    q = T["SCR_" + n]
    P.place(
        "screw_plate",
        "screw_" + n.lower(),
        q.x,
        q.y,
        drw(83.7, "M15", "head flush with the top face", 0.3),
        parent="top_cover",
        face="top",
    )
for i, (x, z) in enumerate(FRONT_SCREWS, 1):
    P.place(
        "screw_plate",
        f"screw_front_{i}",
        photo(x, "INTRO", tol=0.3),
        dd - 8.6,
        photo(z, "INTRO", tol=0.3),
        parent="case",
        face="front",
    )
for s, X in (("left", 8.6), ("right", 320 - 8.6)):
    for i, (y, z) in enumerate(SIDE_SCREWS, 1):
        P.place(
            "screw_plate",
            f"screw_{s}_{i}",
            X,
            photo(y, "DJ52+LAST", tol=0.8),
            photo(z, "DJ52+LAST", tol=0.8),
            parent="case",
            face=s,
        )
for i, (x, y) in enumerate(UNDER, 1):
    P.place(
        "screw_plate",
        f"screw_under_{i}",
        photo(x, "M21", "flattened photo of the underside, 251 px", 2.0),
        photo(y, "M21", tol=2.5),
        12.75,
        parent="tray",
        axis=(0, 0, -1),
    )
for n, x, y in FSC:
    P.place(
        "screw_fader",
        "screw_fader_" + n,
        drw(x, "M15", tol=0.1),
        drw(y, "M15", "56.4 mm apart", 0.15),
        est(87.0, "head just below the top face in the hole", 0.3),
        parent="top_cover",
        face="top",
    )
for n, x, y in SOCK_TOP:
    P.place(
        "screw_socket",
        "screw_" + n,
        drw(x, "M15", tol=0.15),
        drw(y, "M15", tol=0.15),
        drw(83.2, "M15R", "head stands 2.0 above the plate", 0.3),
        parent="top_cover",
        face="top",
    )
rs = [(f"rca_ch{i + 1}", U(459 + 345.4 * i), Z(252)) for i in range(4)] + [
    ("rca_fx", U(1319), Z(490)),
    ("rca_out", U(1495.5), Z(490)),
]
rs += [("xlr_l1", U(857), Z(437)), ("xlr_l2", U(973), Z(554)), ("xlr_r1", U(1064), Z(437)), ("xlr_r2", U(1180), Z(554))]
for n, x, z in rs:
    P.place(
        "screw_socket",
        "screw_" + n,
        drw(x, "M15R", tol=0.2),
        9.0 if n.startswith("rca") else 7.4,
        drw(z, "M15R", tol=0.2),
        parent="tray",
        face="rear",
    )
P.place("screw_socket", "screw_usb", photo(226.1, "DJ15", tol=0.3), 8.6, photo(27.4, "DJ15", tol=0.3), parent="tray", face="rear")
P.place("serial_label", "label_serial", RW["SERLABEL"].x, 0, RW["SERLABEL"].y, parent="tray", face="rear")
P.place(
    "sticker_serato",
    "sticker_1",
    photo(39.5, "INTRO", tol=0.5),
    dd - 0.8,
    photo(56.0, "INTRO", "5 mm higher on the maker's unit", 1.0),
    parent="case",
    face="front",
)
P.place(
    "sticker_inno",
    "sticker_2",
    photo(38.9, "INTRO", tol=0.5),
    dd - 0.8,
    photo(37.6, "INTRO", "4.5 mm higher on the maker's unit", 1.0),
    parent="case",
    face="front",
)
P.place(
    "crossfader_unit",
    "crossfader_unit",
    drw(154.6, "M15", "middle of the slot", 0.3),
    drw(XFY, "M15", tol=0.1),
    est(72.2, "its body touches the underside of the plate", 1.0),
    parent="top_cover",
)
for i in range(4):
    P.place(
        "fader_lever",
        f"lever_ch{i + 1}",
        drw(FX[i], "M15", tol=0.1),
        drw(yy(1356), "M15", "middle of the slot", 0.2),
        est(82.2, "hidden below the plate", 3),
        parent="top_cover",
    )
for k in SWS:
    q = T["S_" + k]
    P.place("switch_ground", "ground_" + k.lower(), q.x, q.y, est(89.7, "just under the plate", 0.5), parent="top_cover")
P.place("rca_plug_cap", "rca_plug_1", 345, 150, 0, shown=False)

A_ = "mixer"
small = dict(
    {f"TRIM{i}": (f"mixer.ch{i}_trim", f"Channel {i} trim", "TRIM", dict(ticks=9, range_deg=300, r_mm=8.0)) for i in range(1, 5)},
    GAIN=("mic.level", "Mic/AUX gain", "GAIN", dict(numbers="0 to 10", range_deg=300, r_mm=8.3)),
    MHF=("mic.high", "Mic/AUX HF", "HF", dict(ticks=9, range_deg=300, r_mm=8.0)),
    MLF=("mic.low", "Mic/AUX LF", "LF", dict(ticks=9, range_deg=300, r_mm=8.0)),
    CUEMIX=("mixer.cue_mix", "Headphone cue/mix", "CUE MIX", dict(ticks=11, range_deg=300, r_mm=8.0)),
    PHONES=("mixer.cue_level", "Headphone level", "PHONES", dict(numbers="0 to 11", range_deg=300, r_mm=8.3)),
    MASTER=("mixer.main_level", "Master level", "MASTER", dict(numbers="0 to 10", range_deg=300, r_mm=8.3)),
    BOOTH=("mixer.booth", "Booth level", "BOOTH", dict(numbers="0 to 10", range_deg=300, r_mm=8.3)),
)
KC = {}
for k, (id, name, label, scale) in small.items():
    q = T["K_" + k]
    # the drawing's circles are cut by numbers and ticks: the middle comes from the row and the column
    x = q.x if not k.startswith("TRIM") else drw(CXS[int(k[4]) - 1], "M15", tol=0.1)
    KC[k] = (float(x), float(q.y))
    P.put("knob_small", id, (x, q.y), "mic" if id.startswith("mic") else A_, name, label=label, scale=scale)
    P.place("pot_nut", "nut_" + k.lower(), x, q.y, H, parent=id, face="top")
for k, (x, y) in LARGES.items():
    KC[k] = (x, y)
    if k in ("RES", "FREQ"):
        id, name, sec, lab = (
            ("fx.resonance", "Filter resonance", "fx", "RESONANCE")
            if k == "RES"
            else ("fx.frequency", "Filter frequency", "fx", "FREQ")
        )
    else:
        id, name, sec, lab = f"mixer.ch{k[2]}_{dict(HF='high', MF='mid', LF='low')[k[:2]]}", f"Channel {k[2]} {k[:2]}", A_, k[:2]
    P.put(
        "knob_large",
        id,
        (drw(x, "M15", tol=0.1), drw(y, "M15", tol=0.1)),
        sec,
        name,
        label=lab,
        scale=dict(dots=7, range_deg=300, r_mm=11) if k == "FREQ" else dict(ring="growing orange ring", range_deg=300, r_mm=9.5),
    )
    P.place("pot_nut", "nut_" + k.lower(), drw(x, "M15", tol=0.1), drw(y, "M15", tol=0.1), H, parent=id, face="top")
for k, (x, y) in FXK.items():
    KC[k] = (x, y)
    i = k[2]
    P.put(
        "knob_fx",
        f"mixer.ch{i}_fx",
        (drw(x, "M15", tol=0.1), drw(y, "M15", tol=0.1)),
        "fx",
        f"Channel {i} effect dry/wet",
        label="DRY WET",
        scale=dict(ring="white crescent with arrows", range_deg=300, r_mm=13.5),
    )
    P.place(
        "pot_nut", "nut_" + k.lower(), drw(x, "M15", tol=0.1), drw(y, "M15", tol=0.1), H, parent=f"mixer.ch{i}_fx", face="top"
    )
KEY = {f"FILTER{i}": ("key_filter", f"mixer.ch{i}_filter", f"Channel {i} filter on", "FILTER") for i in range(1, 5)}
KEY |= {f"CUE{i}": ("key_cue", f"mixer.cue_ch{i}", f"Channel {i} headphone cue", "CUE") for i in range(1, 5)}
KEY |= dict(
    CUEM=("key_cue", "mic.cue", "Mic/AUX headphone cue", "CUE"),
    CHON=("key_chon", "mic.on", "Mic/AUX channel on", "CH ON"),
    XFX=("key_xfx", "fx.external", "External effect loop on", "X:FX"),
    HPF=("key_hpf", "fx.hpf", "High-pass filter", "HPF"),
    BPF=("key_bpf", "fx.bpf", "Band-pass filter", "BPF"),
    LPF=("key_lpf", "fx.lpf", "Low-pass filter", "LPF"),
)
for k, (part, id, name, wd) in KEY.items():
    P.put(part, id, T["KEY_" + k], id.split(".")[0], name, cap_text=wd, z_base=HF - 2.45)
for i in range(4):
    c = i + 1
    P.put(
        "fader_cap",
        f"mixer.fader_ch{c}",
        (drw(FX[i], "M15", tol=0.1), drw(yy(1356), "M15", "drawn in the middle", 0.3)),
        A_,
        f"Channel {c} fader",
        slot=dict(x=round(FX[i], 2), y0=round(SLY0, 2), y1=round(SLY1, 2), w=2.95),
        scale=dict(
            x0=round(float(T[f"TICKS_F{c}"].x0), 2), x1=round(float(T[f"TICKS_F{c}"].x1), 2), y0=245.05, y1=288.85, ticks=11
        ),
        orientation="vertical",
        h=15.0,
        z_base=HF + 2.5,
    )
P.put(
    "fader_cap",
    "mixer.crossfader",
    (drw(154.6, "M15", "drawn in the middle", 0.2), drw(XFY, "M15", tol=0.1)),
    A_,
    "Crossfader",
    slot=dict(y=round(XFY, 2), x0=round(XF0, 2), x1=round(XF1, 2), w=3.2),
    rot_deg=90,
    type="crossfader",
    travel_mm=pub(45, "M16"),
    z_base=HF + 2.5,
)
SWN = {f"IN{i}": (f"mixer.ch{i}_source", f"Channel {i} input: phono, USB or line", "PHONO LINE", 0.0, A_) for i in range(1, 5)}
SWN |= {f"XF{i}": (f"mixer.ch{i}_assign", f"Channel {i} crossfader assign X, off, Y", "XFADE", 0.0, A_) for i in range(1, 5)}
SWN |= dict(
    MIC=("mic.source", "Mic or AUX input", "MIC AUX", -2.6, "mic"),
    SPLIT=("mixer.split_cue", "Headphone split", "SPLIT", -2.6, A_),
    CURVE=("mixer.xf_curve", "Crossfader curve", "XFADER", 0.0, A_),
)
for k, (id, name, lab, dx, sec) in SWN.items():
    q = T["S_" + k]
    P.put(
        "switch_slider",
        id,
        (drw(float(q.x) + dx, "M15", "slider as drawn", 0.3), q.y),
        sec,
        name,
        label=lab,
        z_base=HF - 2.0,
        positions=2 if k in ("MIC", "SPLIT") else 3,
    )
P.put("mic_xlr", "mic.socket", (drw(MICX, "M15", tol=0.15), drw(MICY, "M15", tol=0.15)), "mic", "Microphone input", label="MIC")
P.put(
    "rca_aux_white",
    "mic.aux_l",
    (drw(AUXL[0], "M15", tol=0.15), drw(AUXL[1], "M15", tol=0.15)),
    "mic",
    "AUX input L",
    label="AUX",
)
P.put(
    "rca_aux_red", "mic.aux_r", (drw(AUXR[0], "M15", tol=0.15), drw(AUXR[1], "M15", tol=0.15)), "mic", "AUX input R", label="AUX"
)
P.put(
    "jack_6_35",
    "mixer.phones_6_35",
    (drw(JX, "M15", tol=0.15), drw(JY, "M15", tol=0.15)),
    A_,
    "Headphones 6.35 mm",
    label="PHONES",
)
P.put(
    "jack_3_5",
    "mixer.phones_3_5",
    (drw(JX2, "M15", tol=0.15), drw(JY2, "M15", tol=0.15)),
    A_,
    "Headphones 3.5 mm",
    label="PHONES",
)
COL9 = ["#ff2a2a"] + ["#ffb000"] * 3 + ["#9be800"] * 5
ledp = lambda j: "led_red" if j == 0 else "led_amber" if j < 4 else "led_green"
for s, side in (("L", "l"), ("R", "r")):
    row = []
    for j in range(9):
        q = T[f"LED{s}_{j}"]
        P.place(ledp(j), f"led_{side}{j}", q.x, q.y, drw(90.2, "M15R", tol=0.2), parent="top_cover")
        row.append(f"led_{side}{j}")
    x = float(T[f"LED{s}_4"].x)
    P.control_of(
        row,
        f"mixer.main_meter_{side}",
        (x, float(T[f"LED{s}_4"].y)),
        A_,
        f"Mix {s}",
        "led_meter",
        src="M15",
        tol=0.1,
        w=2.87,
        d=65.4,
        h=0.0,
        style="led_9",
        label=s,
        leds=dict(count=9, w=2.87, d=5.39, pitch=7.49, y0=round(float(T[f"LED{s}_0"].y), 2), columns=[round(x, 2)], colors=COL9),
    )
for i in range(1, 5):
    row = []
    for j in range(9):
        q = T[f"LED{i}_{j}"]
        P.place(ledp(j), f"led_ch{i}_{j}", q.x, q.y, drw(90.2, "M15R", tol=0.2), parent="top_cover")
        row.append(f"led_ch{i}_{j}")
    x = float(T[f"LED{i}_4"].x)
    P.control_of(
        row,
        f"mixer.ch{i}_meter",
        (x, float(T[f"LED{i}_4"].y)),
        A_,
        f"Channel {i} meter",
        "led_meter",
        src="M15",
        tol=0.1,
        w=2.87,
        d=65.4,
        h=0.0,
        style="led_9",
        leds=dict(count=9, w=2.87, d=5.39, pitch=7.49, y0=round(float(T[f"LED{i}_0"].y), 2), columns=[round(x, 2)], colors=COL9),
    )

R_ = "rear"
for i in range(4):
    c = i + 1
    for a, s in zip(RCA_COL[i], "lr"):
        for r, w in ((210.5, "phono"), (293.5, "line")):
            P.put(
                "rca_socket",
                f"rear.ch{c}_{w}_{s}",
                (drw(U(a), "M15R", tol=0.15), drw(Z(r), "M15R", tol=0.15)),
                R_,
                f"Input {c} {w} {s.upper()}",
                face="rear",
                label=s.upper(),
                group_label=w.upper(),
            )
for a, id, w in (
    (1277.5, "rtn", "Effect return"),
    (1360, "snd", "Effect send"),
    (1454.5, "record", "Record"),
    (1537.5, "booth", "Booth"),
):
    for r, s in ((449, "l"), (532, "r")):
        P.put(
            "rca_socket",
            f"rear.{id}_{s}",
            (drw(U(a), "M15R", tol=0.15), drw(Z(r), "M15R", tol=0.15)),
            R_,
            f"{w} {s.upper()}",
            face="rear",
            label=s.upper(),
            group_label=dict(rtn="RTN", snd="SND", record="RECORD", booth="BOOTH")[id],
        )
for (x, z), s in zip(XLR_XZ, "lr"):
    P.put(
        "xlr_male",
        f"rear.master_{s}",
        (drw(x, "M15R", tol=0.15), drw(z, "M15R", tol=0.15)),
        R_,
        f"Master output {s.upper()}",
        face="rear",
        label=s.upper(),
        group_label="MASTER",
    )
for i, (x, z) in enumerate(PUSH_XZ, 1):
    P.put(
        "push_usb",
        f"rear.usb_mode_{i}",
        (drw(x, "C1", tol=0.2), drw(z, "C1", tol=0.2)),
        R_,
        f"USB input of channel {i}: line or phono",
        face="rear",
        label="LN / PH",
        group_label="USB",
    )
P.put(
    "rocker_switch",
    "rear.power",
    (drw(297.4, "M15R", tol=0.2), drw(65.75, "M15R", tol=0.2)),
    R_,
    "Power switch",
    face="rear",
    label="OFF ON",
)
P.put(
    "iec_inlet",
    "rear.mains",
    (drw(269.9, "M15R", tol=0.2), drw(29.5, "M15R", tol=0.2)),
    R_,
    "Mains inlet",
    face="rear",
    label="AC MAINS IN",
)
P.put(
    "usb_b",
    "rear.usb",
    (photo(225.9, "DJ15+SREAR+BREAR", tol=0.3), photo(19.5, "DJ15+SREAR+BREAR", tol=0.4)),
    R_,
    "USB to the computer",
    face="rear",
    label="USB",
)
P.put(
    "rj45",
    "rear.xlink",
    (photo(198.4, "DJ15+SREAR+BREAR", tol=0.3), photo(19.4, "DJ15+SREAR+BREAR", tol=0.4)),
    R_,
    "X:LINK to a Xone:K controller",
    face="rear",
)
P.put(
    "ground_post", "rear.ground", (drw(U(1730), "M15R", tol=0.2), drw(Z(284.5), "M15R", tol=0.2)), R_, "Earth post", face="rear"
)

# ---- 5. PRINTING -------------------------------------------------------------------------------------------------------------
BLACK = "#17181a"
FIELD = "#17171a"


def word(id, text, **kw):
    P.text(text, T[id], color=kw.pop("color", INK), **kw)


def rect_of(L, w=0):
    return [
        min(q[0] for q in L) - w / 2,
        min(q[1] for q in L) - w / 2,
        max(q[0] for q in L) + w / 2,
        max(q[1] for q in L) + w / 2,
    ]


def line(L, src="M15", mm=0.4, face="top", color=INK, **kw):
    P.print(
        "printed_line",
        rect_of(L, mm),
        src,
        face=face,
        points=[[round(a, 2), round(b, 2)] for a, b in L],
        line_mm=mm,
        color=color,
        **kw,
    )


def strokes(L, src="M15", mm=0.4, face="top", color=INK, **kw):
    for a, b, c, d in L:
        line([[a, b], [c, d]], src, mm, face, color, **kw)


def fill(L, src, face="top", color=INK, **kw):
    P.print(
        "printed_icon",
        rect_of(L),
        src,
        face=face,
        icon=kw.pop("icon", "filled shape"),
        outline=[[round(a, 2), round(b, 2)] for a, b in L],
        color=color,
        **kw,
    )


px = lambda x, y: [round((x - 813) / 5.0725 + 160, 2), round((y - 1) / 5.0725, 2)]


def tick_ring(k, angles, r0, r1, mm=0.38):
    x, y = KC[k]
    strokes([polar(x, y, r0 + mm / 2, a) + polar(x, y, r1 - mm / 2, a) for a in angles], mm=mm)


# 5.1 fields in smoother black, their white lines
rim = fillet([[4.3, 4.3], [315.7, 4.3], [315.7, 353.4], [4.3, 353.4]], [7, 7, 7, 7], 6)
line(
    rim + rim[:1],
    "FRONT",
    1.5,
    color=FIELD,
    gloss=0.35,
    note="dark line in the same smooth black ink all round the plate, middle 4.3 mm inside the edge, 1.5 mm wide; faint, seen on seven photos (3.8 to 4.9 mm), corner radius from BPH",
)
eq = fillet(
    [px(286, 267), px(1304.5, 267), px(1304.5, 729), px(254, 729), px(254, 590), px(286, 540)], [2.6, 2.6, 2.6, 2.6, 0.6, 0.6], 6
)
mix = fillet(
    [
        px(1381.5, 124.5),
        px(1486.5, 124.5),
        px(1486.5, 304),
        px(1495.5, 331),
        px(1495.5, 523),
        px(1373.5, 523),
        px(1373.5, 331),
        px(1381.5, 304),
    ],
    [2.6, 2.6, 0.8, 0.8, 2.6, 2.6, 0.8, 0.8],
    6,
)
for L in (eq, mix):
    fill(L, "BIN", color=FIELD, gloss=0.35, icon="printed field", note="smoother black ink on the texture coat")
    line(L + L[:1])
for a, r in ((T["FRAME_PH"], 2.8), (T["FRAME_FLT"], 2.8), *((T[f"FRAME_M{i}"], 2.4) for i in range(1, 5))):
    P.print("printed_fill", a.rect, "BPH", corner_r=r, color=FIELD, gloss=0.35, note="smoother black ink on the texture coat")
    P.print("printed_frame", a.rect, "M15", line_mm=0.4, corner_r=r, color=INK)
for k in ("LINE_EQ", "LINE_CH", "LINE_CHB"):
    for i in (1, 2, 3):
        q = T[f"{k}{i}"]
        if k == "LINE_CH":  # the drawing breaks the line at a circle that is not on the real plate
            line([[float(q.x), float(q.y0)], [float(q.x), float(T[f"LINE_CHB{i}"].y1)]], mm=0.46)
        elif k == "LINE_EQ":
            line([[float(q.x), float(q.y0)], [float(q.x), float(q.y1)]], mm=0.46)
for k in ("LINE_MIC1", "LINE_MIC2"):
    q = T[k]
    line([[float(q.x), float(q.y0)], [float(q.x), float(q.y1)]], mm=0.46)

# 5.2 scales
for k in ("TRIM1", "TRIM2", "TRIM3", "TRIM4", "MHF", "MLF"):
    tick_ring(k, [a for a in range(-120, 121, 30) if a], 6.3, 8.0)
    x, y = KC[k]
    line([[x, y - 6.35], [x, y - 7.4]])
    for s in (-1, 1):
        line([[x + s * 3.15, y + 5.45], [x + s * 4.1, y + 7.0], [x + s * 5.8, y + 7.0]])
tick_ring("CUEMIX", range(-150, 151, 30), 6.3, 8.0)


RING_R = [
    [-168, 7.35, 7.65],
    [-152, 7.2, 8.0],
    [-140, 7.12, 8.2],
    [-128, 7.12, 8.35],
    [-116, 7.1, 8.58],
    [-104, 7.07, 8.77],
    [-92, 7.02, 8.92],
    [-80, 6.97, 8.97],
    [-68, 6.94, 9.0],
    [-56, 6.92, 9.06],
    [-44, 6.87, 9.08],
    [-32, 6.87, 9.08],
    [-20, 6.82, 9.17],
    [-8, 6.82, 9.27],
    [4, 6.82, 9.33],
    [16, 6.82, 9.46],
    [28, 6.82, 9.58],
    [40, 6.87, 9.71],
    [52, 6.87, 9.82],
    [64, 6.9, 9.92],
    [76, 6.97, 10.0],
    [88, 6.97, 10.06],
    [100, 7.02, 10.11],
    [112, 7.05, 10.14],
    [130.4, 7.1, 10.12],
]


def at_deg(a, n):
    """inner (1) or outer (2) radius of the orange ring at an angle"""
    for p, q in zip(RING_R, RING_R[1:]):
        if p[0] <= a <= q[0]:
            return p[n] + (q[n] - p[n]) * (a - p[0]) / (q[0] - p[0])


for k in [q for q in LARGES if q != "FREQ"]:
    x, y = KC[k]
    for a0, a1 in ((-168, -109.2), (-106.5, -68.6), (-65.9, -31.7), (-29.0, 10.4), (13.1, 68.6), (71.3, 130.4)):
        A = [a0 + (a1 - a0) * n / 10 for n in range(11)]
        fill(
            [polar(x, y, at_deg(a, 2), a) for a in A] + [polar(x, y, at_deg(a, 1), a) for a in A[::-1]],
            "EQTOP",
            color=ORANGE,
            icon="part of the growing ring",
            note="orange ring, grows clockwise from 0.3 to 3.1 mm wide, black gaps of 0.4 mm; outer edge is the mean of drawing and photo, inner edge (partly under the knob) from the drawing",
        )
for i in range(1, 5):
    for b in ("HF", "MF", "LF"):
        q = T[f"TRI_{b}{i}"]
        P.print("printed_icon", q.rect, "M15", icon="triangle_down", outline=[[q.x0, q.y0], [q.x1, q.y0], [q.x, q.y1]], color=INK)
CRESCENT = [
    [8, 12.2, 12.26],
    [20, 12.22, 12.55],
    [30, 12.25, 12.85],
    [45, 12.3, 13.28],
    [60, 12.33, 13.5],
    [75, 12.37, 13.6],
    [90, 12.4, 13.65],
    [110, 12.42, 13.68],
    [128.6, 12.45, 13.68],
]
for k in FXK:
    x, y = KC[k]
    for s in (-1, 1):
        fill(
            [polar(x, y, r, s * a) for a, _, r in CRESCENT]
            + [polar(x, y, 12.6, s * 133.4), polar(x, y, 11.45, s * 128.6)]
            + [polar(x, y, r, s * a) for a, r, _ in CRESCENT[::-1]],
            "EQTOP",
            icon="crescent with an arrow head",
            note="white crescent, starts as a point near the top and ends as an arrow head at DRY and WET; drawing and photo agree within 0.1 mm",
        )
for j in range(7):
    q = T[f"DOT{j}"]
    P.print("printed_dots", q.rect, "M15", points=[[q.x, q.y]], dot_mm=(q.w + q.h) / 2, color=ORANGE)
for i in range(1, 5):
    x0, x1 = float(T[f"TICKS_F{i}"].x0), float(T[f"TICKS_F{i}"].x1)
    for j in range(11):
        yj = 245.15 + 4.36 * j
        strokes([[x0, yj, x1, yj]], mm=0.75 if j in (0, 10) else 0.4)
for i in (1, 2, 3):
    x, y = float(T[f"XFX{i}"].x), 0
    X = lambda q: x + (q - 506.5) / 5.0725
    for L in (
        [[453.5, 790], [559.5, 790], [557, 812.5], [456, 812.5]],
        [[456.5, 819.5], [556.5, 819.5], [556, 826], [457, 826]],
        [[457, 829.5], [556, 829.5], [555.8, 832.5], [457.2, 832.5]],
    ):
        fill([[X(a), yy(b)] for a, b in L], "M15", color=ORANGE, note="X:FX sign between the dry/wet knobs")
    P.text("X:FX", [X(485), yy(793.5), X(527), yy(808.5)], "M15", color=BLACK)

# 5.3 words
for i in range(1, 5):
    for id, w in dict(
        T_TRIM="TRIM", T_PHONO="PHONO", T_LINE="LINE", T_DRY="DRY", T_WET="WET", T_OFF="OFF", T_X="X", T_Y="Y", T_XFADE="XFADE"
    ).items():
        word(f"{id}{i}", w)
    word(f"T_T{i}_0", "0")
    word(f"T_T{i}_MIN", "-10")
    word(f"T_T{i}_MAX", "+10")
    for b in ("HF", "MF", "LF"):
        word(f"T_{b}{i}", b)
        word(f"T_{b}{i}_MIN", "∞")
        word(f"T_{b}{i}_MAX", "+8")
    for j, (t, w) in enumerate(
        zip(("p10", "p6", "p3", "0", "m3", "m6", "m10", "m15", "m20"), ("+10", "+6", "+3", "0", "-3", "-6", "-10", "-15", "-20"))
    ):
        word(f"T_M{i}_{j}", w)
        if i == 1:
            word(f"T_MM_{j}", w)
    P.text(
        f"USB {2 * i - 1}-{2 * i}",
        [CXS[i - 1] - 5.45, 36.2, CXS[i - 1] + 5.45, 38.35],
        "FRONT",
        color=INK,
        note="only on the 43C",
    )
    for a, left in ((f"A_PH{i}", 1), (f"A_LN{i}", 0), (f"A_X{i}", 1), (f"A_Y{i}", 0)):
        q = T[a]
        P.print(
            "printed_icon",
            q.rect,
            "M15",
            icon="triangle_left" if left else "triangle_right",
            outline=[[q.x1, q.y0], [q.x1, q.y1], [q.x0, q.y]] if left else [[q.x0, q.y0], [q.x1, q.y], [q.x0, q.y1]],
            color=INK,
        )
for a, left in (("A_MIC", 1), ("A_AUX", 0), ("A_ON", 1), ("A_SOFF", 0)):
    q = T[a]
    P.print(
        "printed_icon",
        q.rect,
        "M15",
        icon="triangle_left" if left else "triangle_right",
        outline=[[q.x1, q.y0], [q.x1, q.y1], [q.x0, q.y]] if left else [[q.x0, q.y0], [q.x1, q.y], [q.x0, q.y1]],
        color=INK,
    )
for id, w in dict(
    T_MIC="MIC",
    T_AUX="AUX",
    T_L="L",
    T_R="R",
    T_MICSEL="MIC",
    T_AUXSEL="AUX",
    T_GAIN="GAIN",
    T_MHF="HF",
    T_MLF="LF",
    T_MHF_0="0",
    T_MLF_0="0",
    T_MHF_MIN="-15",
    T_MHF_MAX="+15",
    T_MLF_MIN="-15",
    T_MLF_MAX="+15",
    T_SPLIT="SPLIT",
    T_ON="ON",
    T_SOFF="OFF",
    T_CUEK="CUE",
    T_MIXK="MIX",
    T_PHONES="PHONES",
    T_PHONES2="PHONES",
    T_MIXL="L",
    T_MIX="MIX",
    T_MIXR="R",
    T_MCUE="CUE",
    T_MSPLIT="SPLIT",
    T_MPRG="PRG",
    T_MASTER="MASTER",
    T_BOOTH="BOOTH",
    T_RES="RESONANCE",
    T_MILD="MILD",
    T_WILD="WILD",
    T_FREQ="FREQ",
    T_20HZ="20Hz",
    T_20KHZ="20kHz",
    T_XFADER="XFADER",
    T_XFX="X",
    T_XFY="Y",
).items():
    word(id, w)
for id in ("D1", "D2", "D3", "D4"):
    q = T[id]
    line([[float(q.x0), float(q.y)], [float(q.x1), float(q.y)]], mm=0.35)
for k, n in (("GAIN", 11), ("MASTER", 11), ("BOOTH", 11), ("PHONES", 12)):
    x, y = KC[k]
    for j in range(n):
        a = -150 + 300 * j / (n - 1)
        r = 8.35 if a in (-150, 150) else 8.15
        c = polar(x, y, r, a)
        w = 0.95 * len(str(j)) + (0.1 if j > 9 else 0)
        P.text(
            str(j), [round(c[0] - w / 2, 2), round(c[1] - 0.8, 2), round(c[0] + w / 2, 2), round(c[1] + 0.8, 2)], "M15", color=INK
        )
q = T["T_KILL"]
P.text("Total Kill EQ", Shape(dict(q.d, h=2.4), "M15", "drw", 0.15, "T_KILL"), rot=-90, small_caps=True, color=ORANGE)
P.prints["top"][-1]["rect"] = plain(q.rect)
for k, (part, id, name, w) in KEY.items():
    word("T_K_" + k, w, color=BLACK, on=id)
line(
    [px(1422.6, 1152.3), px(1429.5, 1139.2), px(1431.9, 1140.0), px(1434.2, 1142.1), px(1446.9, 1142.1)],
    color=BLACK,
    on="fx.hpf",
    mm=0.35,
)
line(
    [
        px(1415, 1265),
        px(1429.5, 1265),
        px(1432.4, 1254.4),
        px(1435.6, 1250.6),
        px(1439, 1254.4),
        px(1442, 1265),
        px(1453.6, 1265),
    ],
    color=BLACK,
    on="fx.bpf",
    mm=0.35,
)
line(
    [px(1421.7, 1364.8), px(1435.6, 1364.8), px(1439, 1361.9), px(1441.1, 1364), px(1446.4, 1375.9)],
    color=BLACK,
    on="fx.lpf",
    mm=0.35,
)
strokes(
    [
        px(1385.6, 1626.7) + px(1408.8, 1633.3),
        px(1385.6, 1633.3) + px(1408.8, 1626.7),
        px(1422.3, 1624.4) + px(1446, 1624.4),
        px(1428.6, 1624.4) + px(1422.8, 1636.3),
        px(1440.4, 1624.4) + px(1446, 1636.3),
        px(1397.2, 1637.9) + px(1413.7, 1649.5),
        px(1433.9, 1637.9) + px(1433.9, 1649.5),
        px(1471.1, 1637.9) + px(1453, 1649.5),
    ],
    mm=0.42,
)
line([px(1458.8, 1636.3), px(1458.8, 1624.4), px(1482.3, 1624.4), px(1482.3, 1636.3)], mm=0.42)
hx, hy = px(116.4, 1658)
P.print(
    "printed_arc",
    [hx - 5.3, hy - 5.3, hx + 5.3, hy],
    "M15",
    centre=[hx, hy],
    r_outer=5.27,
    arcs=[dict(a0=-90, a1=90, w0=0.8, w1=0.8)],
    color=INK,
    note="headphone sign: band",
)
for a, b, c, d, r in (
    (84.4, 1657.5, 93.2, 1677.3, 0.9),
    (95.3, 1657.5, 99, 1677.3, 0.2),
    (133.9, 1657.5, 137.4, 1677.3, 0.2),
    (139.5, 1657.5, 148.6, 1677.3, 0.9),
):
    P.print("printed_fill", px(a, b) + px(c, d), "M15", corner_r=r, color=INK, note="headphone sign: cushion")
line([px(175.1, 1604), px(175.1, 1688), px(141.4, 1688), px(141.4, 1677.5)], "BPH", 0.3)
P.print(
    "printed_fill",
    [26.0, 49.9, 30.7, 54.0],
    "FRONT",
    corner_r=0.5,
    color="#b9bab8",
    metal=True,
    note="bare metal between the two AUX sockets",
)

# 5.4 brand zones of the top and what only the 43C prints there
P.brand(T["BRAND_AH"].rect, "M15", "maker's name")
P.brand([113.0, 313.4, 195.4, 323.4], "FRONT", "star and model logo Xone:43C, white, the C orange")
P.brand([218.0, 328.8, 260.4, 339.2], "FRONT", "partner's name, white")
P.brand([57.6, 323.8, 73.2, 338.6], "FRONT", "orange star sign of the maker")
P.brand([75.0, 336.0, 88.7, 338.8], "FRONT", "X:LINK sign, orange")
P.print(
    "printed_frame",
    [54.1, 330.2, 90.5, 340.2],
    "FRONT",
    line_mm=0.5,
    corner_r=1.6,
    color=ORANGE,
    note="only on the 43C; its upper line stops at the star sign (x 57.6 to 73.2)",
)
P.text("USB", [78.2, 332.3, 85.0, 335.2], "FRONT", color=ORANGE, note="only on the 43C")

# 5.5 front and ends: x (or y) as on the top, z above the desk
P.brand([65.0, 39.5, 254.0, 63.0], "INTRO", "star and model logo Xone:43C, white, the C orange", face="front")
P.brand([95.0, 38.8, 262.0, 61.5], "TEASER", "maker's name", face="left")
P.brand([95.0, 38.8, 262.0, 61.5], "SANGLE", "maker's name", face="right")


# 5.6 rear
def rword(id, text, src="M15R", **kw):
    q = RW[id]
    P.text(
        text,
        Shape(
            dict(x0=q.x0, y0=q.y0, x1=q.x1, y1=q.y1, x=q.x, y=q.y, w=q.w, h=q.h),
            src,
            "photo" if src != "M15R" else "drw",
            0.15,
            id,
        ),
        face="rear",
        color=kw.pop("color", INK),
        **kw,
    )


for i in range(1, 5):
    rword(f"PHONO{i}", "PHONO")
    rword(f"LINE{i}", "LINE")
    for r in "AB":
        rword(f"L{i}{r}", "L")
        rword(f"R{i}{r}", "R")
    rword(f"USB{i}", "USB")
    rword(f"LNPH{i}", "LN / PH")
    a, b = RW[f"IL{i}"].rect, RW[f"IP{i}"].rect
    for (x0, z0, x1, z1), h in ((a, 1.45), (b, 0.8)):
        x = (x0 + x1) / 2
        P.print(
            "printed_icon",
            [x0, z0, x1, z1],
            "C1",
            face="rear",
            icon="switch out" if h > 1 else "switch in",
            outline=[
                [x0, z0],
                [x1, z0],
                [x1, z0 + 0.3],
                [x + 0.65, z0 + 0.3],
                [x + 0.65, z0 + h],
                [x - 0.65, z0 + h],
                [x - 0.65, z0 + 0.3],
                [x0, z0 + 0.3],
            ],
            color=INK,
        )
for id, w in dict(
    OFF="OFF",
    ZERO="0",
    ON="ON",
    ONE="I",
    RTN1="X:FX",
    RTN2="RTN",
    SND1="X:FX",
    SND2="SND",
    RECORD="RECORD",
    BOOTH="BOOTH",
    MASTER="MASTER",
    ML="L",
    MR="R",
    OL="L",
    OR="R",
    ENG="ENGINEERED IN THE UK BY ALLEN & HEATH LIMITED",
    CHINA="MADE IN CHINA",
    SERIAL="SERIAL No:",
    ACMAINS="AC MAINS IN ~",
).items():
    rword(id, w)
for f in json.load(open(f"{P.raw}/work/rear.json"))["features"]:
    if f.get("text"):
        rword(f["id"], f["text"])
P.print("printed_frame", RW["ACBOX"].rect, "M15R", face="rear", line_mm=0.3, corner_r=0, color=INK)
rword("VOLT", "100 - 240V~", "DJ15")
rword("HZ", "50/60Hz ~ 30W", "DJ15")
rword("USBWORD", "USB", "DJ15")
rword("AVIS", "AVIS: RISQUE DE CHOC ELECTRIQUE NE PAS OUVRIR.", "DJ15")
P.print(
    "printed_frame",
    RW["CAUTBOX"].rect,
    "DJ15",
    face="rear",
    line_mm=0.2,
    corner_r=0,
    color=INK,
    note="CAUTION sign, only seen on the 43C",
)
q = RW["CAUTINNER"]
P.print("printed_frame", q.rect, "DJ15", face="rear", line_mm=0.2, corner_r=0, color=INK)
P.print(
    "printed_fill", RW["CAUTWHITE"].rect, "DJ15", face="rear", corner_r=0, color=INK, note="white lower field of the CAUTION sign"
)
rword("CAUTION", "CAUTION", "DJ15")
for t, z in (("RISK OF ELECTRIC SHOCK", 47.4), ("DO NOT OPEN", 45.9)):
    w = 14.3 if "RISK" in t else 7.6
    P.text(t, [270 - w / 2, z - 0.55, 270 + w / 2, z + 0.55], "DJ15", face="rear", color=BLACK, narrow=True)
for id, sign in (("BOLT", "bolt"), ("EXCL", "exclamation mark")):
    q = RW[id]
    P.print(
        "printed_icon",
        q.rect,
        "DJ15",
        face="rear",
        icon=f"warning triangle with a black {sign}",
        outline=[[q.x0, q.y0], [q.x1, q.y0], [q.x, q.y1]],
        color=INK,
    )
q = RW["BOLT"]
line(
    [[float(q.x) - 0.25, 50.0], [float(q.x) + 0.35, 47.9], [float(q.x) - 0.35, 47.6], [float(q.x) + 0.2, 45.3]],
    "DJ15",
    0.35,
    "rear",
    BLACK,
)
q = RW["EXCL"]
line([[float(q.x), 49.6], [float(q.x), 46.6]], "DJ15", 0.5, "rear", BLACK)
P.print(
    "printed_dots",
    [float(q.x) - 0.3, 45.2, float(q.x) + 0.3, 45.8],
    "DJ15",
    face="rear",
    points=[[q.x, 45.5]],
    dot_mm=0.6,
    color=BLACK,
)
SIGNS = {
    "ALT": [
        [
            [41.92, 68.93],
            [42.23, 68.91],
            [42.3, 68.87],
            [42.34, 68.72],
            [42.34, 68.04],
            [42.28, 67.94],
            [42.08, 67.87],
            [41.85, 67.94],
            [41.83, 68.23],
            [41.87, 68.3],
            [42.02, 68.06],
            [42.13, 68.06],
            [42.19, 68.17],
            [42.21, 68.59],
            [42.17, 68.72],
            [42.06, 68.8],
            [41.92, 68.66],
            [41.89, 68.42],
            [41.81, 68.42],
            [41.83, 68.85],
        ],
        [
            [42.93, 68.93],
            [43.02, 68.82],
            [42.97, 68.7],
            [42.91, 68.68],
            [42.78, 68.8],
            [42.72, 68.8],
            [42.63, 68.61],
            [42.68, 68.49],
            [43.02, 68.15],
            [43.06, 67.98],
            [42.93, 67.87],
            [42.61, 67.87],
            [42.53, 68.0],
            [42.72, 68.06],
            [42.76, 68.17],
            [42.49, 68.44],
            [42.51, 68.82],
            [42.63, 68.93],
            [42.74, 68.89],
        ],
        [
            [43.21, 71.0],
            [43.48, 70.48],
            [43.69, 69.9],
            [43.82, 69.73],
            [44.03, 69.23],
            [44.01, 69.14],
            [43.93, 69.08],
            [43.44, 69.12],
            [42.85, 69.06],
            [42.21, 69.1],
            [42.08, 69.04],
            [41.87, 69.1],
            [41.47, 69.08],
            [41.34, 68.97],
            [41.62, 68.87],
            [41.7, 68.51],
            [41.64, 68.04],
            [41.6, 67.96],
            [41.47, 67.89],
            [41.28, 67.87],
            [41.17, 67.94],
            [41.17, 68.23],
            [41.11, 68.3],
            [41.01, 68.23],
            [40.96, 68.04],
            [40.86, 67.91],
            [40.6, 67.87],
            [40.48, 68.0],
            [40.52, 68.21],
            [40.52, 68.23],
            [40.69, 68.04],
            [40.77, 68.06],
            [40.84, 68.19],
            [40.84, 68.63],
            [40.75, 68.8],
            [40.69, 68.8],
            [40.54, 68.63],
            [40.52, 68.23],
            [40.52, 68.21],
            [40.48, 68.32],
            [40.48, 68.87],
            [40.56, 68.95],
            [40.9, 68.89],
            [41.01, 68.59],
            [41.09, 68.51],
            [41.2, 68.61],
            [41.22, 68.63],
            [41.22, 68.23],
            [41.41, 68.04],
            [41.51, 68.17],
            [41.51, 68.66],
            [41.39, 68.82],
            [41.22, 68.63],
            [41.2, 68.61],
            [41.15, 68.85],
            [41.34, 68.99],
            [41.15, 69.1],
            [40.84, 69.1],
            [40.6, 69.04],
            [40.48, 69.1],
            [39.25, 69.1],
            [39.19, 69.14],
            [40.01, 70.86],
            [40.16, 71.03],
            [40.26, 70.98],
            [40.65, 70.03],
            [40.75, 69.97],
            [40.9, 70.09],
            [41.32, 71.19],
            [41.45, 71.41],
            [41.53, 71.72],
            [41.66, 71.7],
            [41.77, 71.58],
            [41.83, 71.32],
            [41.96, 71.15],
            [42.17, 70.6],
            [42.55, 69.9],
            [42.66, 69.97],
            [43.06, 70.98],
        ],
        [
            [42.19, 72.36],
            [42.55, 72.27],
            [43.08, 72.04],
            [43.67, 71.6],
            [44.07, 71.15],
            [44.5, 70.33],
            [44.67, 69.52],
            [44.6, 68.91],
            [44.31, 68.89],
            [44.35, 69.18],
            [44.33, 69.84],
            [44.18, 70.33],
            [43.84, 70.94],
            [43.54, 71.3],
            [42.91, 71.79],
            [42.53, 71.96],
            [41.92, 72.1],
            [41.51, 72.13],
            [40.77, 71.98],
            [40.05, 71.62],
            [39.65, 71.28],
            [39.29, 70.83],
            [38.93, 69.95],
            [38.89, 69.14],
            [38.95, 68.68],
            [39.1, 68.27],
            [39.23, 68.13],
            [39.35, 68.13],
            [39.4, 68.06],
            [39.44, 68.1],
            [39.4, 68.44],
            [39.52, 68.7],
            [39.74, 68.63],
            [39.88, 68.72],
            [40.24, 68.72],
            [40.35, 68.61],
            [40.39, 68.34],
            [40.24, 67.89],
            [40.14, 67.94],
            [40.14, 68.42],
            [40.01, 68.55],
            [39.93, 68.4],
            [39.9, 67.96],
            [39.84, 67.94],
            [39.78, 68.0],
            [39.8, 68.32],
            [39.71, 68.42],
            [39.63, 68.42],
            [39.5, 68.3],
            [39.54, 68.02],
            [39.4, 67.94],
            [39.44, 67.72],
            [39.84, 67.3],
            [40.46, 66.9],
            [41.01, 66.71],
            [41.58, 66.67],
            [42.23, 66.71],
            [42.72, 66.88],
            [42.91, 67.03],
            [43.06, 67.07],
            [43.67, 67.62],
            [44.01, 68.06],
            [44.01, 68.19],
            [43.9, 68.23],
            [43.8, 68.1],
            [43.23, 67.85],
            [43.14, 67.96],
            [43.19, 68.19],
            [43.52, 68.42],
            [43.57, 68.51],
            [43.25, 68.72],
            [43.19, 68.87],
            [43.29, 68.91],
            [43.9, 68.57],
            [44.12, 68.32],
            [44.18, 68.38],
            [44.2, 68.66],
            [44.31, 68.89],
            [44.6, 68.91],
            [44.5, 68.38],
            [44.33, 68.0],
            [43.84, 67.32],
            [43.42, 66.92],
            [42.85, 66.6],
            [42.23, 66.39],
            [41.68, 66.35],
            [41.01, 66.39],
            [40.41, 66.58],
            [39.82, 66.92],
            [39.08, 67.68],
            [38.89, 68.02],
            [38.76, 68.44],
            [38.63, 68.68],
            [38.57, 69.31],
            [38.61, 69.9],
            [38.8, 70.56],
            [38.95, 70.86],
            [39.42, 71.49],
            [39.88, 71.89],
            [40.73, 72.3],
            [41.24, 72.38],
        ],
    ],
    "WET": [
        [
            [40.58, 64.36],
            [40.81, 64.1],
            [40.9, 63.89],
            [40.9, 63.7],
            [40.79, 63.34],
            [40.31, 62.75],
            [40.26, 62.5],
            [40.31, 62.18],
            [40.52, 61.92],
            [40.52, 61.86],
            [40.39, 61.8],
            [40.29, 61.86],
            [40.12, 62.16],
            [40.12, 62.75],
            [40.31, 63.07],
            [40.6, 63.41],
            [40.75, 63.74],
            [40.71, 63.91],
            [40.43, 64.25],
            [40.48, 64.34],
        ],
        [
            [42.11, 65.21],
            [42.89, 64.99],
            [43.42, 64.68],
            [43.8, 64.34],
            [44.14, 63.89],
            [44.5, 63.22],
            [44.6, 62.73],
            [44.31, 62.73],
            [44.22, 62.88],
            [44.18, 63.17],
            [44.01, 63.53],
            [43.69, 63.96],
            [43.57, 63.98],
            [43.06, 63.47],
            [42.49, 62.69],
            [42.47, 62.39],
            [42.51, 62.2],
            [42.7, 61.97],
            [42.72, 61.86],
            [42.61, 61.8],
            [42.55, 61.82],
            [42.34, 62.09],
            [42.34, 62.48],
            [42.23, 62.62],
            [41.64, 62.05],
            [41.64, 61.86],
            [41.75, 61.69],
            [41.92, 61.69],
            [42.36, 61.44],
            [42.68, 61.37],
            [42.91, 61.44],
            [43.1, 61.61],
            [43.46, 61.76],
            [43.67, 61.76],
            [44.01, 61.63],
            [44.18, 61.63],
            [44.31, 61.73],
            [44.35, 62.16],
            [44.31, 62.73],
            [44.6, 62.73],
            [44.65, 62.09],
            [44.52, 61.33],
            [44.33, 60.85],
            [43.97, 60.32],
            [43.63, 59.96],
            [42.91, 59.47],
            [42.36, 59.28],
            [41.79, 59.19],
            [40.86, 59.28],
            [40.26, 59.51],
            [39.65, 59.89],
            [39.31, 60.21],
            [38.97, 60.72],
            [38.8, 61.06],
            [38.63, 61.61],
            [38.63, 62.86],
            [38.76, 63.11],
            [38.8, 63.39],
            [39.21, 64.06],
            [39.84, 64.68],
            [40.43, 65.01],
            [40.86, 65.16],
            [41.47, 65.23],
            [41.45, 64.95],
            [40.84, 64.85],
            [40.1, 64.49],
            [39.46, 63.89],
            [39.12, 63.32],
            [38.93, 62.79],
            [38.89, 62.14],
            [38.95, 61.73],
            [39.1, 61.67],
            [39.57, 61.76],
            [39.69, 61.69],
            [39.88, 61.69],
            [40.35, 61.44],
            [40.58, 61.44],
            [41.2, 62.05],
            [41.17, 62.71],
            [41.81, 63.64],
            [41.81, 63.91],
            [41.51, 64.3],
            [41.56, 64.34],
            [41.72, 64.32],
            [41.94, 64.06],
            [42.0, 63.89],
            [41.96, 63.47],
            [41.32, 62.6],
            [41.32, 62.39],
            [41.39, 62.33],
            [41.53, 62.39],
            [42.87, 63.72],
            [42.91, 63.91],
            [42.66, 64.21],
            [42.66, 64.32],
            [42.7, 64.36],
            [42.83, 64.34],
            [43.06, 64.02],
            [43.25, 64.08],
            [43.33, 64.17],
            [43.35, 64.3],
            [42.8, 64.68],
            [42.36, 64.85],
            [41.77, 64.95],
            [41.45, 64.95],
            [41.47, 65.23],
        ],
    ],
    "BIN": [
        [
            [44.37, 50.33],
            [44.37, 49.08],
            [44.26, 48.97],
            [39.06, 48.97],
            [38.93, 49.01],
            [38.87, 49.1],
            [38.87, 50.31],
            [38.93, 50.39],
            [39.08, 50.43],
            [44.26, 50.43],
        ],
        [
            [42.78, 52.23],
            [42.87, 52.08],
            [42.85, 51.98],
            [42.74, 51.81],
            [42.55, 51.74],
            [42.7, 51.64],
            [42.7, 51.55],
            [42.57, 51.49],
            [42.34, 51.51],
            [42.3, 51.62],
            [42.44, 51.74],
            [42.11, 51.91],
            [42.3, 52.02],
            [42.59, 52.0],
        ],
        [
            [45.11, 57.86],
            [45.13, 57.8],
            [45.03, 57.65],
            [43.19, 55.83],
            [43.14, 55.72],
            [43.16, 54.98],
            [43.08, 54.62],
            [43.12, 54.28],
            [42.97, 54.16],
            [42.95, 54.45],
            [43.06, 54.6],
            [42.99, 54.73],
            [43.04, 54.96],
            [43.02, 55.47],
            [42.95, 55.55],
            [42.89, 55.55],
            [41.81, 54.48],
            [41.75, 54.58],
            [42.08, 54.96],
            [41.98, 55.05],
            [41.37, 55.05],
            [41.24, 54.98],
            [41.22, 54.92],
            [41.56, 54.62],
            [41.75, 54.58],
            [41.81, 54.48],
            [41.81, 54.39],
            [42.72, 53.46],
            [42.87, 53.61],
            [42.87, 53.97],
            [42.91, 54.07],
            [42.97, 54.07],
            [43.02, 53.92],
            [42.97, 53.67],
            [42.99, 53.23],
            [43.9, 52.25],
            [45.01, 51.22],
            [45.09, 51.03],
            [44.96, 51.03],
            [43.12, 52.89],
            [43.02, 52.89],
            [42.93, 52.8],
            [42.93, 52.57],
            [42.76, 52.32],
            [42.74, 52.44],
            [42.87, 52.68],
            [42.85, 53.12],
            [41.85, 54.12],
            [41.81, 54.22],
            [41.7, 54.26],
            [41.53, 54.2],
            [40.65, 53.31],
            [40.43, 52.95],
            [41.01, 52.78],
            [41.28, 52.53],
            [41.49, 52.0],
            [41.6, 51.94],
            [41.87, 51.96],
            [41.92, 51.91],
            [41.47, 51.89],
            [41.13, 51.53],
            [40.88, 51.36],
            [40.56, 51.34],
            [40.22, 51.47],
            [39.97, 51.72],
            [39.88, 52.1],
            [39.97, 52.44],
            [39.86, 52.51],
            [38.36, 50.98],
            [38.25, 51.03],
            [38.28, 51.13],
            [39.44, 52.32],
            [40.14, 52.95],
            [40.33, 53.23],
            [40.29, 54.62],
            [40.2, 54.77],
            [40.22, 54.88],
            [40.35, 54.79],
            [40.41, 54.54],
            [40.43, 53.57],
            [40.54, 53.4],
            [41.45, 54.28],
            [41.51, 54.48],
            [40.41, 55.6],
            [40.35, 55.6],
            [40.26, 55.49],
            [40.29, 55.15],
            [40.18, 55.17],
            [40.12, 55.53],
            [39.82, 55.58],
            [39.74, 55.66],
            [39.78, 56.06],
            [39.65, 56.34],
            [38.28, 57.69],
            [38.23, 57.82],
            [38.3, 57.86],
            [38.4, 57.82],
            [38.49, 57.67],
            [39.5, 56.72],
            [39.59, 56.76],
            [39.65, 56.95],
            [39.74, 57.04],
            [40.07, 57.06],
            [40.26, 56.91],
            [40.46, 56.91],
            [40.6, 57.06],
            [40.9, 57.06],
            [41.22, 57.35],
            [41.37, 57.31],
            [41.3, 57.14],
            [41.45, 57.06],
            [41.96, 57.1],
            [42.0, 57.21],
            [41.94, 57.31],
            [42.08, 57.35],
            [42.25, 57.21],
            [42.61, 57.35],
            [42.74, 57.31],
            [42.74, 57.27],
            [42.57, 57.21],
            [42.44, 56.85],
            [42.25, 56.97],
            [42.06, 56.91],
            [41.24, 56.91],
            [41.05, 56.97],
            [40.67, 56.89],
            [40.52, 56.91],
            [40.33, 56.68],
            [40.33, 56.61],
            [40.39, 56.55],
            [42.25, 56.57],
            [42.47, 56.76],
            [42.57, 56.59],
            [42.76, 56.57],
            [42.85, 56.66],
            [42.85, 57.08],
            [42.74, 57.27],
            [42.74, 57.31],
            [42.91, 57.35],
            [42.97, 57.29],
            [42.99, 56.97],
            [43.08, 56.89],
            [43.29, 56.87],
            [43.38, 56.61],
            [43.54, 56.44],
            [43.48, 56.34],
            [43.33, 56.4],
            [43.08, 56.3],
            [42.91, 56.42],
            [40.37, 56.42],
            [40.26, 56.3],
            [40.14, 56.34],
            [39.99, 56.4],
            [39.9, 56.34],
            [39.9, 56.27],
            [39.97, 56.21],
            [40.1, 56.21],
            [40.14, 56.34],
            [40.26, 56.3],
            [40.29, 55.94],
            [40.88, 55.32],
            [41.03, 55.24],
            [41.24, 55.39],
            [41.41, 55.28],
            [41.85, 55.28],
            [42.21, 55.34],
            [42.42, 55.26],
            [42.97, 55.83],
            [43.1, 56.19],
            [43.25, 56.13],
            [43.42, 56.23],
            [43.48, 56.34],
            [43.54, 56.44],
            [43.63, 56.44],
            [44.88, 57.76],
        ],
    ],
    "CE": [
        [
            [39.16, 47.89],
            [40.01, 47.68],
            [40.39, 47.43],
            [40.75, 47.07],
            [40.94, 46.81],
            [40.96, 46.67],
            [41.11, 46.45],
            [41.22, 45.63],
            [41.13, 45.1],
            [40.94, 44.66],
            [40.43, 44.06],
            [40.18, 43.87],
            [39.86, 43.72],
            [39.48, 43.62],
            [38.89, 43.6],
            [38.78, 43.72],
            [38.78, 44.08],
            [38.85, 44.17],
            [39.5, 44.19],
            [39.86, 44.36],
            [40.31, 44.76],
            [40.58, 45.25],
            [40.58, 45.33],
            [40.41, 45.44],
            [39.61, 45.42],
            [39.4, 45.44],
            [39.33, 45.5],
            [39.31, 45.8],
            [39.33, 45.95],
            [39.4, 46.01],
            [40.43, 46.01],
            [40.56, 46.09],
            [40.58, 46.18],
            [40.46, 46.5],
            [40.26, 46.75],
            [39.84, 47.11],
            [39.52, 47.26],
            [38.87, 47.28],
            [38.8, 47.34],
            [38.78, 47.7],
            [38.83, 47.85],
            [38.89, 47.89],
        ],
        [
            [42.78, 47.89],
            [43.14, 47.87],
            [43.67, 47.74],
            [44.1, 47.53],
            [44.67, 46.98],
            [44.86, 46.64],
            [45.03, 46.14],
            [45.01, 45.18],
            [44.65, 44.44],
            [44.35, 44.13],
            [44.03, 43.89],
            [43.71, 43.72],
            [43.1, 43.6],
            [42.78, 43.6],
            [42.68, 43.68],
            [42.63, 44.1],
            [42.74, 44.19],
            [43.35, 44.21],
            [43.9, 44.51],
            [44.33, 44.99],
            [44.52, 45.59],
            [44.52, 45.84],
            [44.33, 46.45],
            [44.2, 46.64],
            [43.76, 47.07],
            [43.38, 47.24],
            [43.08, 47.3],
            [42.74, 47.28],
            [42.66, 47.34],
            [42.66, 47.77],
        ],
    ],
    "EARTH": [
        [[27.76, 48.82], [27.65, 48.66], [26.55, 48.63], [26.4, 48.78], [26.51, 48.93], [27.67, 48.93]],
        [
            [29.01, 50.31],
            [29.01, 50.22],
            [28.9, 50.14],
            [25.3, 50.14],
            [25.22, 50.2],
            [25.24, 50.35],
            [25.34, 50.43],
            [28.88, 50.43],
        ],
        [
            [30.63, 51.87],
            [30.63, 51.72],
            [30.55, 51.66],
            [23.5, 51.66],
            [23.42, 51.72],
            [23.46, 51.83],
            [23.65, 51.96],
            [26.85, 51.96],
            [26.93, 52.06],
            [26.91, 53.59],
            [27.02, 53.76],
            [27.1, 53.73],
            [27.23, 53.59],
            [27.21, 52.08],
            [27.31, 51.96],
            [30.57, 51.96],
        ],
    ],
    "LOCK": [
        [
            [274.51, 74.67],
            [274.87, 74.35],
            [275.04, 74.01],
            [275.08, 73.21],
            [275.21, 73.08],
            [274.8, 72.46],
            [274.55, 72.68],
            [274.47, 73.12],
            [274.57, 73.23],
            [274.57, 73.69],
            [274.44, 74.01],
            [274.23, 74.2],
            [274.02, 74.28],
            [273.6, 74.2],
            [273.28, 73.84],
            [273.24, 73.59],
            [273.28, 73.14],
            [273.37, 73.08],
            [273.13, 72.68],
            [272.92, 72.61],
            [272.88, 72.38],
            [272.92, 72.25],
            [273.39, 71.72],
            [273.41, 71.6],
            [272.92, 71.03],
            [272.86, 70.69],
            [273.01, 70.58],
            [273.32, 70.69],
            [274.0, 71.58],
            [273.96, 71.79],
            [273.37, 72.53],
            [273.13, 72.68],
            [273.37, 73.08],
            [274.34, 73.08],
            [274.47, 73.12],
            [274.55, 72.68],
            [274.3, 72.42],
            [274.3, 70.83],
            [274.51, 70.58],
            [274.63, 70.62],
            [274.8, 70.81],
            [274.83, 71.55],
            [274.8, 72.46],
            [275.21, 73.08],
            [275.44, 73.08],
            [275.52, 72.99],
            [275.52, 70.24],
            [275.38, 70.16],
            [272.37, 70.18],
            [272.31, 70.28],
            [272.33, 73.04],
            [272.62, 73.1],
            [272.75, 73.21],
            [272.79, 74.01],
            [273.01, 74.37],
            [273.24, 74.6],
            [273.68, 74.79],
            [274.21, 74.77],
            [274.4, 74.67],
        ]
    ],
}
for id, icon in dict(
    LOCK="kensington_lock", ALT="mountain_2000m", WET="no_tropics", BIN="weee_bin", CE="ce", EARTH="ground"
).items():
    P.print(
        "printed_icon",
        RW[id].rect,
        "M15R",
        face="rear",
        icon=icon,
        outlines=SIGNS[id],
        color=INK,
        note="filled outlines traced from the drawing; a hole is joined to its outline by a cut",
    )
P.brand(RW["BRAND_AH"].rect, "M15R", "maker's name", face="rear")
P.brand(RW["BRAND_X"].rect, "M15R", "star and model logo Xone:43C; 0.4 mm wider than on the Xone:43", face="rear")
P.brand(RW["SERATO"].rect, "C1", "partner's name", face="rear")
P.brand(RW["XLINK"].rect, "DJ15", "X:LINK sign", face="rear")
q = RW["TEN"]
P.print(
    "printed_dots",
    q.rect,
    "DJ14",
    face="rear",
    points=[[q.x, q.y]],
    dot_mm=10.2,
    color="#ececec",
    note="round sticker, only on the review unit",
)
P.print(
    "printed_arc",
    [float(q.x) - 4.1, float(q.y) - 4.1, float(q.x) + 4.1, float(q.y) + 4.1],
    "DJ14",
    face="rear",
    centre=[q.x, q.y],
    r_outer=4.1,
    arcs=[dict(a0=10, a1=170, w0=0.7, w1=0.7), dict(a0=190, a1=350, w0=0.7, w1=0.7)],
    color="#e39a1f",
    note="two arrows round the number: 10 year sign for electronics sold in China",
)
P.text("10", [float(q.x) - 1.9, float(q.y) - 1.4, float(q.x) + 1.9, float(q.y) + 1.4], "DJ14", face="rear", color="#e39a1f")
for i in (1, 2, 3):
    q = RW[f"VLINE{i}"]
    line([[float(q.x), float(q.y0)], [float(q.x), float(q.y1)]], "M15R", 0.46, "rear")
RL = lambda L: [[round(U(a), 2), round(Z(b), 2)] for a, b in L]
line(
    RL([(821, 564), (821, 391), (823, 387.5), (827, 386), (1212, 386), (1216, 387.5), (1218, 391), (1218, 564)]),
    "M15R",
    0.46,
    "rear",
)
line(RL([(1570, 411), (1583, 411), (1583, 569), (1570, 569)]), "M15R", 0.46, "rear")
for i in range(4):
    a = 459 + 345.4 * i
    for r in (210.5, 293.5):
        P.print(
            "printed_fill",
            [round(U(a) - 2.3, 2), round(Z(r) - 2.0, 2), round(U(a) + 2.3, 2), round(Z(r) + 2.0, 2)],
            "DJ15",
            face="rear",
            color="#cfd0cd",
            corner_r=0.3,
            note="bright bare metal between L and R, hollow toward both sockets",
        )
for a in (1277.5, 1360, 1454.5, 1537.5):
    P.print(
        "printed_fill",
        [round(U(a) - 2.3, 2), round(Z(490.5) - 1.8, 2), round(U(a) + 2.3, 2), round(Z(490.5) + 1.8, 2)],
        "DJ14",
        face="rear",
        color="#cfd0cd",
        corner_r=0.3,
        note="bright bare metal between the upper and the lower socket",
    )

# ---- 6. PROOF AND WORDS --------------------------------------------------------------------------------------------------------
for key_, f, name in (
    ("FRONT", "front", "maker photo from above"),
    ("EQTOP", "eq", "photo of the upper left part from above"),
    ("INTRO", "intro", "photo from the front"),
    ("TEASER", "teaser", "photo from the front left"),
    ("LAST", "letztes", "photo of the left end and the rear edge"),
    ("DJ52", "dj52", "review photo from the front left"),
    ("SANGLE", "sera", "maker photo from the front right"),
    ("AF", "af", "maker photo from the front, high"),
    ("SREAR", "serar", "maker photo of the rear"),
    ("BREAR", "bonr", "test photo of the rear"),
    ("DJ49", "dj49", "review photo of the rear"),
    ("DJ15", "dj15", "review photo, left half of the rear"),
    ("DJ14", "dj14", "review photo, right half of the rear"),
):
    P.camera_file(key_, f"work/c-{f}.json", name=name)
P.gaps = [
    "The listed height of 106 mm is the published 110 mm without the 4.2 mm feet; the listed depth of 370 mm counts the earth post and sockets at the rear, the case itself is 357.7 mm.",
    "Foot height: the rear drawing shows 4.2 mm and the published 110 mm needs it, but the real foot (AK8830, 40 mm wide) looks 6.4 mm high in the test photo and about 9 mm high in the maker's rear photo. The packet keeps 4.2 mm; the real unit may stand 2 to 5 mm higher.",
    "Bottom view: only one small photo (251 px, user guide page 21). Screws and feet are read from it to about 2 mm; no vents and no label are visible. Looked for pictures on second-hand shops, test sites, dealers and the maker's page.",
    "Right end: only one maker photo at an angle. It is taken as the mirror image of the left end; the photo agrees within about 2 mm.",
    "The maximum of the EQ knobs is printed +8 on the maker's photos, the drawing and the review unit X43C-001009, and +6 on the later test unit; +8 is used here.",
    "Height of the slide switch sliders, of the USB, X:LINK and mains frames and the depth of the dished foot are estimates.",
    "Wall thickness inside the case, boards and power supply were not measured: only small photos of the open unit exist (user guide page 22).",
    "Front wall: on five solved photos (INTRO, TEASER, DJ52, SANGLE, AF) its lower edge stands 1.2 to 2.3 mm further out than the packet, at z 28 it is 1.0 to 1.8 mm, near the top edge 0 to 0.7 mm. The wall seems to lean out by about 1 degree, which would also bring the depth with the earth post closer to the published 370 mm. No side view proves it, so it is drawn upright; lean it 1.2 degrees about its upper edge to match the photos.",
    "Cameras: in all twelve whole views the print in every corner of the top or rear lies within 0.5 mm; only DJ52 is 1.0 mm off at the front right, and its left wall drifts by several millimetres near the rear edge. Do not measure there with DJ52.",
    "The end stops of the faders are not visible; the travel of 45 mm is published.",
    "The two stickers on the front sit 4 to 5 mm higher on the maker's unit than on the test unit; the test unit is used.",
    "Mains lead, USB cable and manual lie in the box; they were not measured.",
]
P.brief = dict(
    summary="Four-channel club mixer in a black steel case with r 10 corner columns: a 2 mm top plate between the columns, sunk panels with slanted vents on three walls, tall black knobs in three sizes, orange rings, black fader caps with an orange line, fourteen lit keys, 54 meter lights and a full rear wall with RCA, XLR, USB and X:LINK.",
    start_from="The packet of the Xone:23 has the same small and large knob, fader cap, keys, screws, RCA, XLR and headphone sockets. New here: the case, the dry/wet knob, the slide switches over an orange plate, AUX sockets, mains, USB, X:LINK and the USB push switches.",
    new_shapes=[
        "Case of three parts: shell (front and ends), rear tray (bottom and rear wall round the corners), top plate with stepped corners.",
        "Dark gaps with notches where the walls are bent inward under the plate and above the bottom.",
        "Sunk panels with a stepped lower edge and 18 slanted slots each; on the ends the upper edge dips round three holes.",
        "Dry/wet knob 20.9 mm wide with nine grooves.",
        "Orange rings that grow clockwise and white crescents with arrow heads.",
        "Foot 40 mm wide, dished like a ring.",
    ],
)
P.play = [
    "Input switch: PHONO, USB (middle) or LINE for each channel. TRIM: input level.",
    "HF, MF, LF: total kill EQ. DRY/WET: how much of the external effect is mixed into the channel.",
    "XFADE: gives the channel to side X or Y of the crossfader, or takes it off.",
    "FILTER: sends the channel through the filter, lights blue. CUE: headphones, lights red.",
    "Channel faders and crossfader are VCA faders; the curve switch has three curves.",
    "Mic/AUX channel: MIC or AUX switch, GAIN, HF, LF, CUE and CH ON (green).",
    "X:FX: external effect loop on, red. HPF and LPF light amber, BPF white. RESONANCE: MILD to WILD. FREQ: 20 Hz to 20 kHz.",
    "MASTER and BOOTH: output levels. SPLIT: cue left, mix right in the headphones. CUE/MIX and PHONES: headphone balance and level.",
    "USB switches at the rear: LN or PH for the signal that goes to the computer. X:LINK: power and data for a Xone:K controller.",
    "Meters: +10 red, +6 to 0 amber, -3 to -20 green.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
