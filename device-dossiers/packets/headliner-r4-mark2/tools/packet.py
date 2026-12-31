"""Headliner R4 Mark2 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
The maker's R4 manual holds true line drawings of the top, front and rear. The Mark2 panel has the same places (225 printed dots of the
drawing lie on the Mark2 picture with 0.03 mm rms). What the Mark2 changed is read off its own pictures: wood cheeks, printing, rear
switches, ground posts, front microphone field, meters. x = 0 is the outer face of the left cheek, y = 0 the rear wall, z = 0 the desk.
"""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "headliner-r4-mark2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
P.source(
    "SPEC",
    url="https://headliner-la.com/products/r4-mark2/",
    title="Maker's product page of the R4 Mark2: size, weight, features",
    kind="page",
)
P.source(
    "SHOP",
    url="https://www.thedjhookup.com/products/headliner-hl90125",
    title="The DJ Hookup product page (HL90125)",
    kind="page",
)
P.source(
    "NEWS",
    url="https://www.bonedo.de/artikel/headliner-r4-mark2-und-r2-mark2-rotary-dj-mixer-update/",
    title="bonedo news: what changed in the Mark2",
    kind="page",
)
for key, page, title in (("TOP_D", 4, "top view"), ("FRONT_D", 5, "front view"), ("REAR_D", 6, "rear view")):
    P.source(
        key, "285697_m.pdf", page=page, title=f"Maker's R4 manual p.{page}: {title}, line drawing to scale", tag="drw", tol=0.1
    )
P.source("MANUAL", "285697_m.pdf", page=10, title="Maker's R4 manual p.10: specifications")
M = "headliner-la_Headliner-R4-Mark2-"
for key, name, title, tol in (
    ("ANGLE", M + "01.jpg", "from the front right", 0.2),
    ("TOP", M + "02.jpg", "straight from above", 0.15),
    ("LOW", M + "03.jpg", "low from the front right, right cheek", 0.4),
    ("REAR", M + "04.jpg", "straight rear", 0.2),
    ("FRONT", M + "05.jpg", "straight front", 0.2),
    ("L01", M + "Lifestyle-01.jpg", "real photo, whole unit between turntables", 0.5),
    ("L02", M + "Lifestyle-02.jpg", "real photo, whole unit in use", 0.5),
    ("L06", M + "Lifestyle-06.jpg", "real photo, input and gain section close up", 0.2),
    ("L09", M + "Lifestyle-09.jpg", "real photo from the front left, left cheek", 0.3),
    ("L10", M + "Lifestyle-10.jpg", "real photo from behind", 0.3),
    ("L12", M + "Lifestyle-12.jpg", "real photo, lower half close up", 0.2),
    ("L13", M + "Lifestyle-13.jpg", "real photo, middle section and meters close up", 0.2),
):
    P.source(key, name, title=f"Maker's picture of the R4 Mark2, {title}", tag="photo", tol=tol)
for key, name, title in (
    (
        "OLD_NEAR",
        "headliner-la_headliner-r4-pdp04.jpg",
        "Maker's real photo of the first R4: filter and channel knobs close up (same knobs)",
    ),
    ("OLD_SHOW", "pcdn_headliner-r4-namm2024.jpg", "DJ TechTools photo of the first R4 on a trade show stand"),
    ("OLD_TOP", "audiofanzine_headliner-la-r4-5961245.jpg", "First R4 straight from above, 2,169 px (same panel)"),
    (
        "R2_KNOBS",
        "bonedo_08_Headliner_R2_Rotary_DJ_Mixer_Test-104372.jpg",
        "bonedo test photo of the sister R2: knobs, LEDs, caps and unlit meters close up",
    ),
    (
        "R2_METER",
        "bonedo_11_Headliner_R2_Rotary_DJ_Mixer_Test-104375.jpg",
        "bonedo test photo of the sister R2: lit meters and caps",
    ),
    (
        "R2_HAND",
        "bonedo_07_Headliner_R2_Rotary_DJ_Mixer_Test-104399.jpg",
        "bonedo test photo of the sister R2: knobs with a hand for scale",
    ),
    ("R2_REAR", "bonedo_06_Headliner_R2_Rotary_DJ_Mixer_Test-104408.jpg", "bonedo test photo of the sister R2 from behind"),
    ("R2_LEFT", "bonedo_05_Headliner_R2_Rotary_DJ_Mixer_Test-104840.jpg", "bonedo test photo of the sister R2: left cheek"),
):
    P.source(key, name, title=title, tag="photo", tol=0.4)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
DX = -0.9  # drawing (first R4, cheeks 12 mm) to Mark2 (cheeks 11.1 mm)
W = photo(307.2, "TOP+FRONT+REAR", "over both cheeks: 307.3, 307.0 and 307.4; the maker rounds it to 310", 0.3)
D = drw(300, "TOP_D", "front wall to rear wall")
FOOT = drw(6.0, "FRONT_D", "case bottom to desk", 0.1)
H = drw(87.0, "FRONT_D+REAR_D", "feet 6.0 + case 81.0")
w, d, h, foot = map(float, (W, D, H, FOOT))
CW, CX0 = 285.0, 11.1  # metal case: width and left edge
P.identity = dict(
    brand="Headliner",
    model="R4 Mark2",
    maker="Headliner LA",
    category="mixer",
    decks=0,
    mixer_channels=4,
    year_released=tp(2026, "NEWS", "news article of 1 December 2026"),
    status="current",
    colours=["black with dark wood cheeks"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=drw(2, "FRONT_D", "lower corners of the case, seen from the front"),
    published=dict(
        width_mm=pub(310, "SPEC", "the page prints 320 x 310 x 106 mm: depth first"),
        depth_mm=pub(320, "SPEC", "with sockets and knobs"),
        height_mm=pub(106, "SPEC", "with feet and knobs"),
        weight_kg=pub(3.5, "SPEC"),
    ),
    measured=dict(
        case_width_mm=drw(285, "TOP_D", "metal case between the cheeks"),
        depth_with_parts_mm=drw(315, "TOP_D", "power button (7.2 behind the case) to the microphone knob (7.8 in front)"),
        height_with_knobs_mm=drw(104.8, "FRONT_D", "desk to the top of the knobs"),
    ),
    feet=dict(count=4, dia_mm=20, centres_mm=[[28.4, 18.7], [278.8, 18.7], [28.4, 281.3], [278.8, 281.3]]),
    engine=dict(
        body_color="#111113",
        face_color="#111113",
        top_color="#0d0d0f",
        legend_color="#eceef0",
        top_roughness=0.55,
        top_metalness=0.0,
    ),
)
P.materials = [
    dict(
        part="case",
        material="folded steel sheet",
        finish="black powder coat, very fine grain, half matt",
        color="#111113",
        src="L13",
    ),
    dict(
        part="cheeks",
        material="solid wood, stained dark reddish brown, end grain at the front and rear",
        finish="clear lacquer, half gloss",
        color="#8a4a22",
        src="LOW",
    ),
]
P.specs = dict(
    power="external supply, 3-pin locking DC socket", weight_kg=3.5, channels=4, eq="3 bands, off to +9 dB", gain="-12 to +12 dB"
)
P.io = [
    dict(panel="rear", what="RCA stereo inputs: 4 phono / line, 2 line", count=6),
    dict(panel="rear", what="phono / line switches", count=4),
    dict(panel="rear", what="RCA stereo outputs: master, record, booth", count=3),
    dict(panel="rear", what="XLR outputs: master L/R, booth L/R", count=4),
    dict(panel="rear", what="microphone 1, combo socket", count=1),
    dict(panel="rear", what="ground posts", count=2),
    dict(panel="rear", what="DC input and power button", count=2),
    dict(panel="front", what="microphone 2, combo socket with volume knob", count=1),
    dict(panel="front", what="headphones 6.3 mm and 3.5 mm", count=2),
]


# ---- helpers ---------------------------------------------------------------------------------------------------------------------
def polar(a, r):
    return [round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)]


def fluted(ridge, half, low, tip, tip_half, count=7):
    """a knob body from above: `count` ridges on the circle `ridge` (each +-half degrees), round flutes down to `low` between them; the
    ridge at 0 degrees carries the pointer and stands out to `tip` (+-tip_half)"""
    step, out = 360 / count, []
    for i in range(count):
        r0, h0 = (tip, tip_half) if i == 0 else (ridge, half)
        r1, h1 = (tip, tip_half) if i == count - 1 else (ridge, half)
        a = i * step
        out += [polar(a - h0 + 2 * h0 * k / 4, r0) for k in range(5)]
        b0, b1 = a + h0, a + step - h1
        for k in range(1, 14):
            u = k / 14
            edge = r0 + (r1 - r0) * u
            out.append(polar(b0 + (b1 - b0) * u, low + (edge - low) * abs(2 * u - 1) ** 2.3))
    return out


def cap_plan(r_out, r_in, n=40):
    return [polar(180 * k / n, r_out if k % 2 == 0 else r_in) for k in range(2 * n)]


ph = lambda v, src, how=None, tol=0.2: photo(v, src, how, tol)
dr = lambda v, src, how=None, tol=0.1: drw(v, src, how, tol)
X = lambda x: round(x + DX, 2)
top = lambda x, y: (dr(X(x), "TOP_D", "drawing x - 0.9"), dr(y, "TOP_D"))
rear = lambda x, z: (dr(X(x), "REAR_D", "drawing x - 0.9"), dr(z, "REAR_D", "above the desk"))
BLACK, INK, STEEL = "#0c0c0e", "#eceef0", "#cfcdc8"
CROSS = lambda s, dia, sink: [
    dict(box=[s, s * 0.24, 1.4], at=[0, 0, sink], cut=True),
    dict(box=[s * 0.24, s, 1.4], at=[0, 0, sink], cut=True),
]

# ---- 3. pieces: case -------------------------------------------------------------------------------------------------------------
R_TOP, PL = 1.7, 1.7
hy, hc = d / 2, CW / 2
arc = lambda cx, cy, r, a0, a1, n=6: [
    [
        round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
        round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
    ]
    for i in range(n + 1)
]
FRONT_LINE = [*arc(-hc + 2, foot + 2, 2, 180, 270), *arc(hc - 2, foot + 2, 2, -90, 0), [hc, h], [-hc, h]]
SIDE_LINE = [[-hy, foot], [hy, foot], *arc(hy - R_TOP, h - R_TOP, R_TOP, 0, 90), *arc(-hy + R_TOP, h - R_TOP, R_TOP, 90, 180)]
XLR = dict(booth_r=94.5, booth_l=124.5, master_r=154.5, master_l=184.5)
RCAX = (59.5, 73.5, 87.5, 101.5, 125.5, 139.5, 153.5, 177.5, 191.5, 205.5)
SWX = (46.3, 112.4, 164.8, 216.4)
hole = lambda face, x, z, dia, deep: dict(
    cyl=[dia, deep + 1],
    at=[round(x - w / 2, 2), (-1 if face == "rear" else 1) * (hy + 1), z],
    axis=[0, 1 if face == "rear" else -1, 0],
    cut=True,
)
CASE = [
    dict(side=SIDE_LINE, w=CW),
    *[
        dict(
            pts=[
                [e * (hc + 1), foot - 1],
                [e * (hc - 2), foot - 1],
                *[[e * x, z] for x, z in arc(hc - 2, foot + 2, 2, -90, 0)],
                [e * (hc + 1), foot + 2],
            ],
            d=hy + 2,
            cut=True,
        )
        for e in (-1, 1)
    ],
    dict(box=[CW + 1, d - 2 * R_TOP, 5], at=[0, 0, h - PL], cut=True),
    *[dict(box=[4.2, 54.5, 6], at=[round(x - w / 2, 2), 68.7 - hy, h - 3.0], cut=True) for x in (123.8, 183.6)],
    *[hole("rear", X(x), 31.0, 17.0, 12) for x in XLR.values()],
    hole("rear", X(214.5), 31.0, 19.6, 10),
    hole("front", 31.49, 33.76, 19.6, 10),
    hole("rear", X(274.23), 26.0, 8.6, 8),
]
P.part(
    "case",
    "Metal case: rear, front, bottom",
    "chassis",
    dict(w=drw(CW, "TOP_D"), d=D, h=dr(round(h - foot, 2), "FRONT_D", "case bottom to top face")),
    look=dict(type="chassis"),
    dims=dict(
        bend_r_top=dr(
            R_TOP, "FRONT_D+REAR_D", "round bend between the top and the front and rear wall: a line 1.7 below the top face", 0.3
        ),
        corner_r_low=dr(2.0, "FRONT_D+REAR_D", "lower corners seen from the front"),
        pocket_w=CW,
        pocket_d=round(d - 2 * R_TOP, 2),
        pocket_depth=PL,
        sheet=est(1.2, "usual sheet for a case of this size; no open edge is visible", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        front_outline=[[round(x + w / 2, 3), z] for x, z in FRONT_LINE],
        end_outline=[[round(y + hy, 3), z] for y, z in SIDE_LINE],
        base="desk",
        c="drw",
        src="FRONT_D+REAR_D+TOP_D",
        tol=0.2,
    ),
    material="folded steel sheet",
    colour="#111113",
    finish="black powder coat, very fine grain, half matt",
    detail=[
        "Top, front and rear are one folded sheet: the bend is round (1.7 mm) and shows as a soft highlight. The packet splits off the flat top as top_cover so that its openings can be cut; there is no seam in the real unit.",
        "Three screws near the lower edge of the front and of the rear hold the bottom part.",
    ],
    refs=[
        ("REAR", "rear wall, lower corners"),
        ("FRONT", "front wall"),
        ("LOW", "front wall and bend"),
        ("L10", "rear wall and upper bend"),
        ("FRONT_D", "outline"),
    ],
    build=[
        "Extrude the end outline over 285 mm and round the lower corners seen from the front.",
        "Leave no seam between this piece and top_cover: join them and share one material.",
        "Sink the openings of the XLR, combo and DC sockets.",
        "Add a very fine grain as a bump map.",
    ],
    unknown=["underside: no picture found", "inside"],
)
P.part(
    "top_cover",
    "Top of the case (flat part of the folded sheet)",
    "plate",
    dict(
        w=drw(CW, "TOP_D"),
        d=dr(round(d - 2 * R_TOP, 2), "TOP_D", "between the two bends", 0.6),
        h=dr(PL, "FRONT_D", "depth of the bend", 0.3),
    ),
    look=dict(type="plate"),
    material="steel sheet",
    colour="#0d0d0f",
    finish="black, half matt with a very fine grain; white screen print",
    refs=[
        ("TOP_D", "every opening and screw"),
        ("TOP", "printing and colour"),
        ("L13", "grain and gloss close up"),
        ("OLD_TOP", "same panel, 2,169 px"),
    ],
    build=["Cut one opening for every shaft, cap, light and meter.", "Print the white artwork (about 0.02 mm high)."],
)
CT = 11.1
ch_ = 150.9
R_OUT = 2.5
CHEEK = [
    [CT / 2, -ch_],
    [-CT / 2 + R_OUT, -ch_],
    *[
        [-CT / 2 + R_OUT - R_OUT * math.sin(math.radians(a)), -ch_ + R_OUT - R_OUT * math.cos(math.radians(a))]
        for a in (22.5, 45, 67.5, 90)
    ],
    *[
        [-CT / 2 + R_OUT - R_OUT * math.cos(math.radians(a)), ch_ - R_OUT + R_OUT * math.sin(math.radians(a))]
        for a in (0, 22.5, 45, 67.5, 90)
    ],
    [CT / 2, ch_],
]
P.part(
    "cheek",
    "Wood cheek (left; the right one is its mirror image)",
    "panel",
    dict(
        w=ph(CT, "TOP+REAR+FRONT", "thickness", 0.2),
        d=ph(301.8, "TOP+LOW", "0.9 to 1.3 mm longer than the case at the rear, 0.6 at the front", 0.4),
        h=ph(79.7, "REAR+FRONT+LOW", "z 6.6 to 86.3", 0.3),
    ),
    look=dict(type="panel"),
    dims=dict(
        corner_r_outer=ph(R_OUT, "TOP+LOW", "vertical outer edges", 0.6),
        edge_r=ph(1.6, "TOP+REAR", "upper and lower outer edge", 0.5),
        name_depth=est(0.6, "the maker's name is sunk into the wood; its edges throw a thin shadow", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[dict(xy=[[round(a, 3), round(b, 3)] for a, b in CHEEK], h=79.7, round=1.1)],
        base="lower edge",
        c="photo",
        src="TOP+REAR+LOW",
        tol=0.4,
    ),
    material="solid wood, dark stain",
    colour="#8a4a22",
    finish="clear lacquer, half gloss; grain runs along the length, end grain at the front and rear",
    detail=[
        "Rows of darker and lighter grain, colour from #5a2c14 to #b8662c.",
        "The first R4 had light, unstained cheeks 12 mm thick with 3 mm edges.",
        "The maker's name is burnt or engraved into the outer face: leave that zone blank (see print, brand_mark).",
    ],
    refs=[
        ("LOW", "right cheek, grain, screws and edges"),
        ("L09", "left cheek"),
        ("ANGLE", "right cheek"),
        ("REAR", "end grain, thickness"),
        ("TOP", "outline from above"),
    ],
    build=[
        "Pull the outline up and round its edges.",
        "Give it a wood texture along the length and an end-grain texture at both ends.",
    ],
    unknown=["how it is fixed inside besides the four visible screws"],
)
P.part(
    "cheek_screw",
    "Screw of the wood cheek",
    "screw",
    dict(dia=ph(7.4, "LOW+ANGLE+L09", "head", 0.5), h=est(0.3, "countersunk head about level with the wood", 0.3)),
    look=dict(type="screw"),
    dims=dict(countersink_dia=ph(8.2, "LOW", "dark rim of the hole", 0.5), recess=ph(3.8, "LOW", "cross recess", 0.5)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[8.2, 0.05], colour="#050506"),
            dict(rz=[[0, 0], [3.7, 0], [3.7, 0.15], [3.2, 0.3], [0, 0.3]]),
            *CROSS(3.8, 7.4, 0.12),
        ],
        base="outer face of the cheek",
        c="photo",
        src="LOW",
        tol=0.5,
    ),
    material="steel",
    colour="#18181a",
    finish="black, half gloss, cross recess",
    refs=[("LOW", "four of them close up"), ("L09", "left cheek"), ("ANGLE", "right cheek")],
    build=["Flat head in a slightly larger dark hole."],
    standard="screw_countersunk_phillips_iso7046",
)
P.part(
    "foot",
    "Rubber foot",
    "foot",
    dict(dia=dr(20, "FRONT_D", "at the case", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(ground_dia=ph(18.6, "REAR+FRONT", "at the desk", 0.6), edge_r=dr(0.5, "FRONT_D", "lower edge")),
    profile=dict(
        kind="turned",
        rz=[[0, 0], [8.8, 0], [9.3, 0.5], [9.8, 5.6], [10, 6.0], [0, 6.0]],
        base="desk",
        c="photo",
        src="REAR+FRONT",
        tol=0.4,
    ),
    material="rubber",
    colour="#1a1a1b",
    finish="matt",
    refs=[
        ("REAR", "side outline"),
        ("FRONT", "side outline"),
        ("FRONT_D", "width and height"),
        ("LOW", "front left and rear right foot"),
    ],
    build=["Turn the outline."],
    unknown=["underside and its screw"],
)


# ---- knobs -----------------------------------------------------------------------------------------------------------------------
def knob(id, name, dia, skirt, foot_z, top_z, ridge, half, tip, tip_half, low, disc, line_low, use, tol_top=0.2):
    """skirt = outline of the flange; everything in mm above the panel; ridge/tip/low = (at the skirt, at the top)"""
    r = dia / 2
    m = lambda t: round((t[0] + t[1]) / 2, 3)
    line = [
        dict(
            box=[1.1, round(tip[1] - disc + 0.12, 2), 0.35],
            at=[0, round(-(disc + tip[1] + 0.12) / 2, 2), round(top_z - 0.3, 2)],
            colour=INK,
        ),
        dict(box=[1.1, 0.5, round(top_z - foot_z, 2)], at=[0, round(-(m(tip) - 0.17), 2), round(foot_z, 2)], colour=INK),
    ]
    if line_low:
        line.append(
            dict(
                box=[1.1, round(r - m(tip) + 0.4, 2), round(foot_z - skirt[0][1], 2)],
                at=[0, round(-(r + m(tip) - 0.25) / 2, 2), round(skirt[0][1] + 0.05, 2)],
                colour=INK,
            )
        )
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=dr(dia, "TOP_D+FRONT_D", "skirt"),
            h=drw(top_z, "FRONT_D", "above the panel", tol_top),
            top_dia=ph(2 * disc, "TOP+L13+TOP_D", "aluminium disc", 0.3),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#d3d2cf", body_color=BLACK, ribs=7),
        dims=dict(
            ridge_r_low=dr(ridge[0], "TOP_D"),
            ridge_r_top=dr(ridge[1], "TOP_D"),
            ridge_half_deg=dr(half, "TOP_D", None, 0.5),
            pointer_ridge_r_low=dr(tip[0], "TOP_D"),
            pointer_ridge_r_top=dr(tip[1], "TOP_D"),
            pointer_ridge_half_deg=dr(tip_half, "TOP_D", None, 0.5),
            flute_r_low=dr(low[0], "TOP_D", "axis to the bottom of a flute"),
            flute_r_top=dr(low[1], "TOP_D"),
            skirt_low=dr(skirt[0][1], "FRONT_D", "lower edge of the skirt above the panel", 0.2),
            body_foot=dr(foot_z, "FRONT_D", "where the fluted body meets the skirt", 0.2),
            pointer_w=ph(1.1, "TOP+L13", "white line", 0.15),
            opening_dia=est(7.2, "M7 bush of a usual pot, hidden by the nut", 0.6),
            disc_below_rim=ph(
                0.4,
                "L06+L12+L13",
                "heights of the disc from three solved close-ups: 17.4 large, 17.2 EQ, 16.45 medium, 16.9 GAIN",
                0.25,
            ),
            nut_dia=ph(12, "FRONT", "steel washer and nut seen under the skirt", 1.5),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[12, round(min(1.0, skirt[0][1]), 2)], colour="#8f9094", metal=True),
                dict(cyl=[9, round(skirt[0][1] + 0.3, 2)], colour="#0a0a0b"),
                dict(rz=[[0, skirt[0][1]], *skirt, [round(m(low) - 0.4, 2), foot_z], [0, foot_z]]),
                *[
                    dict(
                        ball=round(0.9 * r, 2),
                        at=[*polar(25.71 + 51.43 * k, 0.97 * r), round(foot_z + 0.45 * r - 1.25, 2)],
                        cut=True,
                    )
                    for k in range(7)
                ],
                dict(
                    xy=fluted(m(ridge), half, m(low), m(tip), tip_half),
                    h=round(top_z - skirt[0][1] - 0.6, 2),
                    at=[0, 0, round(skirt[0][1] + 0.6, 2)],
                    round=0.35,
                ),
                dict(cyl=[2 * disc + 0.4, 1.4], at=[0, 0, round(top_z - 0.6, 2)], cut=True),
                dict(cyl=[2 * disc, 0.4], at=[0, 0, round(top_z - 0.8, 2)], colour="#d3d2cf", metal=True),
                *line,
            ],
            base="top face of the case",
            c="drw",
            src="FRONT_D+TOP_D",
            tol=0.2,
        ),
        material="hard plastic with a turned aluminium disc",
        colour=BLACK,
        finish="body half gloss black; disc bright aluminium with fine turned rings that give an hourglass highlight",
        detail=[
            "7 ridges and 7 round flutes, 51.43 degrees apart; the ridge with the pointer is narrower and stands out further.",
            "Each flute ends in a shallow round scoop in the upper side of the skirt, about 1 mm deep, that reaches from ridge to ridge and shines brighter than the body.",
            "White line from the disc over the pointer ridge and down its side"
            + (" and over the skirt to its edge." if line_low else "."),
            "Rings on the disc about 0.3 mm apart, the disc lies about 0.4 mm below the black rim.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=dr(300, "TOP_D", "first to last printed dot", 3)),
        mount="pushed on the shaft of the pot; washer and nut on the panel show under the skirt",
        refs=[("TOP_D", "plan with ridges and flutes"), ("FRONT_D", "side outline"), *use],
        build=[
            "Turn the skirt.",
            "Pull the fluted outline up with a draft from the lower to the upper radii and round its upper edge.",
            "Sink the disc and give it a circular brushed normal map.",
            "Inlay the white line.",
        ],
        unknown=["shaft bore", "underside"],
    )


knob(
    "knob_large",
    "Large knob (CHANNEL volume, FILTER FREQUENCY)",
    32,
    [[16, 2.0], [15.93, 4.77], [15.68, 5.19]],
    6.22,
    17.73,
    (13.88, 13.6),
    12.1,
    (15.5, 15.04),
    6.3,
    (12.52, 12.05),
    11.1,
    True,
    [("L12", "close up"), ("TOP", "from above"), ("OLD_NEAR", "close up from the front"), ("LOW", "side")],
)
knob(
    "knob_eq",
    "EQ knob (HIGH, MID, LOW)",
    25,
    [[12.5, 2.0], [12.43, 4.77], [12.18, 5.19]],
    5.7,
    17.83,
    (11.41, 11.1),
    9.1,
    (11.99, 11.52),
    9.1,
    (10.01, 9.53),
    8.8,
    False,
    [("L13", "close up"), ("L12", "close up"), ("TOP", "from above"), ("R2_KNOBS", "close up")],
)
knob(
    "knob_medium",
    "Medium knob (MASTER, BOOTH, CUE MIX, CUE LEVEL, RESONANCE)",
    20,
    [[10, 1.0], [9.92, 3.77], [9.67, 4.19]],
    4.8,
    16.85,
    (8.9, 8.64),
    9.0,
    (9.35, 9.1),
    9.0,
    (7.8, 7.55),
    6.45,
    False,
    [("L13", "close up"), ("L06", "close up"), ("TOP", "from above"), ("R2_KNOBS", "close up")],
    0.3,
)
knob(
    "knob_gain",
    "GAIN knob",
    15.84,
    [[7.92, 1.5], [7.85, 4.02], [7.6, 4.44]],
    4.9,
    17.4,
    (6.83, 6.51),
    7.8,
    (7.19, 7.14),
    7.8,
    (5.68, 5.5),
    4.05,
    False,
    [("L06", "close up"), ("TOP", "from above"), ("R2_METER", "close up")],
)

P.part(
    "push_cap",
    "Push cap (input, CUE, SPLIT, FILTER)",
    "button",
    dict(
        dia=dr(7.0, "TOP_D", "body"),
        h=ph(
            4.5,
            "L12+L09",
            "above the panel, not pressed: height sweep on two solved photos; the R4 front drawing shows 3.8, the R2 drawing of the same spare cap 4.67",
            0.3,
        ),
    ),
    look=dict(type="button", style="round cap", cap_color="#111113"),
    dims=dict(
        top_dia=dr(6.15, "TOP_D", "flat end"),
        opening_dia=dr(7.5, "TOP_D"),
        h_pressed=ph(2.1, "L12+L06", "caps whose light is on", 0.4),
    ),
    profile=dict(
        kind="turned",
        rz=[[0, -1.5], [3.5, -1.5], [3.5, 3.8], [3.4, 4.2], [3.08, 4.5], [0, 4.5]],
        base="top face of the case",
        c="photo",
        src="TOP_D+L12",
        tol=0.3,
    ),
    material="plastic",
    colour="#111113",
    finish="half gloss, flat end with a rounded edge",
    motion=dict(kind="press", axis="z", travel_mm=ph(2.4, "L12+L06", "locks in the lower position", 0.5)),
    refs=[
        ("TOP_D", "body, flat end and hole"),
        ("L12", "in place"),
        ("L06", "in place"),
        ("R2_KNOBS", "SPLIT cap close up"),
        ("R2_METER", "input cap close up"),
    ],
    build=["Turn the outline."],
    unknown=[],
)


def led(id, name, off, light, use):
    P.part(
        id,
        name,
        "led",
        dict(dia=dr(3.0, "TOP_D"), h=dr(3.0, "FRONT_D", "top of the dome above the panel", 0.4)),
        look=dict(type="led", light=light),
        dims=dict(opening_dia=dr(3.2, "TOP_D")),
        profile=dict(
            kind="turned",
            rz=[[0, -2.0], [1.5, -2.0], [1.5, 1.5], [1.41, 2.0], [1.15, 2.47], [0.75, 2.8], [0.3, 2.97], [0, 3.0]],
            base="top face of the case",
            c="drw",
            src="FRONT_D+TOP_D",
            tol=0.4,
        ),
        material="clear tinted epoxy",
        colour=off,
        finish="clear gloss dome",
        light=dict(colour=light, where="whole dome, brightest at its foot, faint glow on the panel", off=f"tinted {off}"),
        standard="led_3mm",
        refs=[("TOP_D", "place and size"), *use],
        build=["Cylinder with a half ball on top."],
    )


led(
    "led_blue",
    "Blue LED, 3 mm",
    "#2c86b8",
    "#2a3cff",
    [("L12", "lit, close up"), ("LOW", "side outline"), ("REAR", "unlit, side outline")],
)
led(
    "led_yellow",
    "Amber LED, 3 mm",
    "#a8b02a",
    "#ffb400",
    [("L13", "SPLIT light, lit"), ("L12", "CUE lights"), ("R2_KNOBS", "unlit dome close up")],
)
led(
    "led_red",
    "Red LED, 3 mm",
    "#9c1418",
    "#ff2418",
    [("LOW", "PEAK light"), ("R2_KNOBS", "PEAK close up"), ("L06", "PEAK in place")],
)
led(
    "led_green",
    "Power LED, yellow-green, 3 mm",
    "#5f9a52",
    "#c8f000",
    [("TOP", "lit"), ("L13", "lit"), ("R2_KNOBS", "unlit dome close up")],
)
MW, MD, SINK = 4.2, 54.5, 2.0  # meter slot: width, length, how deep the bars lie
P.part(
    "meter_window",
    "Meter slot with its dark walls",
    "display",
    dict(
        w=ph(MW, "L13+TOP", "4.2 in the close-up, 4.5 from above", 0.3),
        d=ph(MD, "TOP+L13", None, 0.4),
        h=est(0.02, "level with the panel", 0.1),
    ),
    look=dict(type="display"),
    dims=dict(
        opening_w=ph(MW, "L13+TOP", None, 0.3),
        opening_d=ph(MD, "TOP", None, 0.4),
        bars_below_face=ph(SINK, "L13+TOP", "the bars shift 1 mm sideways between the two pictures", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[MW - 0.04, MD - 0.04, 2.9], at=[0, 0, -2.88]),
            dict(box=[MW - 0.5, MD - 0.5, 4], at=[0, 0, -SINK - 0.12], cut=True),
        ],
        base="top face of the case",
        c="photo",
        src="TOP+L13",
        tol=0.4,
    ),
    material="dark plastic holder of the light bars",
    colour="#17191a",
    finish="dark, half gloss: its walls and the floor beside the bars pick up a dim glow in the colour of the lit bars, brightest as a thin line at the upper edges",
    refs=[("L13", "lit, close up"), ("TOP", "outline"), ("R2_KNOBS", "unlit bars close up"), ("R2_METER", "lit, close up")],
    build=["Slot in the panel with dark walls; the 12 bars lie on its floor, 2 mm below the panel."],
    unknown=["whether a clear cover lies over the bars"],
)
for id, name, off, light in (
    ("bar_red", "Meter bar, red", "#4b4b4e", "#ff3a28"),
    ("bar_amber", "Meter bar, amber", "#4b4b4e", "#ffb020"),
    ("bar_green", "Meter bar, yellow-green", "#4b4b4e", "#e2f53a"),
):
    P.part(
        id,
        name,
        "led",
        dict(
            w=ph(1.72, "L13", None, 0.12),
            d=ph(4.15, "L13", "pitch 4.3 with a dark gap of 0.15", 0.1),
            h=est(0.12, "flat light field", 0.1),
        ),
        look=dict(type="led", light=light),
        profile=dict(
            kind="solids",
            solids=[dict(box=[1.72, 4.15, 0.12], at=[0, 0, -SINK - 0.12], glow=1.0, colour=light)],
            base="top face of the case; the bar lies on the floor of the meter slot, its light face 2 mm below the top face",
            c="photo",
            src="TOP+L13",
            tol=0.2,
        ),
        material="light bar",
        colour=light,
        finish="even glow, thin dark gap between two bars",
        light=dict(colour=light, where="whole bar", off=off),
        refs=[("L13", "close up"), ("TOP", "all twelve"), ("R2_METER", "lit"), ("R2_KNOBS", "unlit: mid grey")],
        build=["Flat glowing bar."],
    )
P.part(
    "gain_stop",
    "Small tab in front of each GAIN knob",
    "other",
    dict(
        w=ph(2.6, "TOP+L06", None, 0.4),
        d=ph(1.0, "TOP+L06", None, 0.3),
        h=est(1.0, "seen low between the scale and the word GAIN", 0.6),
    ),
    look=dict(type="other"),
    profile=dict(
        kind="solids",
        solids=[dict(box=[2.6, 1.0, 1.0], bevel=0.2)],
        base="top face of the case",
        c="photo",
        src="TOP+L06",
        tol=0.4,
    ),
    material="metal tab of the pot (est)",
    colour="#5a5b5e",
    finish="half gloss grey",
    refs=[("TOP", "from above"), ("L06", "close up")],
    build=["Small block half under the skirt."],
    unknown=["what it is"],
)


# ---- screws ----------------------------------------------------------------------------------------------------------------------
def screw(id, name, dia, high, src, how, refs, flat, std):
    r = dia / 2
    rz = (
        [[0, 0], [r, 0], [r, high * 0.5], [r - 0.3, high], [0, high]]
        if flat
        else [[0, 0], [r, 0], [r, high * 0.45], [r * 0.8, high * 0.82], [r * 0.45, high], [0, high]]
    )
    P.part(
        id,
        name,
        "screw",
        dict(dia=dr(dia, src), h=est(high, how, 0.4)),
        look=dict(type="screw"),
        dims=dict(recess=ph(2.9, "L10+REAR", "cross recess", 0.4)),
        profile=dict(
            kind="solids",
            solids=[dict(rz=rz), *CROSS(2.9, dia, high * 0.35)],
            base="face it is screwed to",
            c="drw",
            src=src,
            tol=0.3,
        ),
        material="steel",
        colour="#18181a",
        finish="black zinc, half gloss, cross recess",
        refs=refs,
        build=["Turn the head and cut the cross recess."],
        standard=std,
    )


screw(
    "panel_screw",
    "Screw of the top",
    5.7,
    0.2,
    "TOP_D",
    "countersunk, about level",
    [("TOP_D", "all six"), ("TOP", "all six"), ("L06", "close up"), ("ANGLE", "in place")],
    True,
    "screw_countersunk_phillips_iso7046",
)
screw(
    "wall_screw",
    "Screw near the lower edge of the front and rear wall",
    5.9,
    0.3,
    "FRONT_D+REAR_D",
    "countersunk, about level",
    [("L10", "middle of the rear, close up"), ("REAR", "three"), ("FRONT", "three"), ("LOW", "front right")],
    True,
    "screw_countersunk_phillips_iso7046",
)
screw(
    "socket_screw",
    "Screw beside a socket",
    4.96,
    1.7,
    "REAR_D",
    "pan head",
    [("L10", "close up"), ("REAR", "all"), ("R2_REAR", "in place")],
    False,
    "screw_pan_phillips_iso7045",
)

# ---- sockets ---------------------------------------------------------------------------------------------------------------------
P.part(
    "xlr_male",
    "XLR output socket, male",
    "socket",
    dict(dia=dr(22.5, "REAR_D"), protrude=est(0.8, "ring a little in front of the wall", 0.4)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        ring_dia=dr(21.8, "REAR_D"),
        mouth_dia=dr(17.0, "REAR_D"),
        pin_dia=dr(2.0, "REAR_D"),
        pins_from_centre=dr(3.85, "REAR_D", "two beside the middle, the third 3.8 below it"),
        depth=est(12, "usual depth of a male XLR", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.5, -1], [11.25, -1], [11.25, 0.4], [10.9, 0.8], [8.9, 0.8], [8.5, 0.5], [8.5, -1]]),
            dict(cyl=[17.0, 0.3], at=[0, 0, -12], colour="#050506"),
            dict(box=[5.2, 0.5, 0.3], at=[0, -8.6, 0.55], colour="#b9b4a4", metal=True),
            *[
                dict(cyl=[2.0, 9.5], at=[x, y, -11.8], colour="#dcc890", metal=True, bevel=0.6)
                for x, y in ((-3.85, 0), (3.85, 0), (0, 3.8))
            ],
        ],
        base="rear wall",
        c="drw",
        src="REAR_D",
        tol=0.3,
    ),
    material="black plastic, gold-coloured pins",
    colour="#1a1a1d",
    finish="fine grain, half matt",
    detail=[
        "The ring bulges slightly toward its two screws, upper left and lower right.",
        "A notch in the mouth at the upper right, a thin metal latch edge at the top, a small raised mark at the bottom.",
    ],
    refs=[
        ("REAR_D", "rings, pins and notch"),
        ("REAR", "four sockets straight on"),
        ("L10", "close up from the side"),
        ("R2_REAR", "in place"),
    ],
    build=["Turn the ring.", "Sink the mouth and stand three pins in it.", "Cut the notch at the upper right."],
    standard="xlr_male_pcb_neutrik_b",
)
COMBO = [
    [-5.4, -0.9],
    [-5.0, -1.3],
    [-3.2, -1.3],
    [-2.4, -2.6],
    [-1.0, -3.2],
    [1.0, -3.2],
    [2.4, -2.6],
    [3.2, -1.3],
    [5.0, -1.3],
    [5.4, -0.9],
    [5.4, 0.7],
    [5.0, 1.2],
    [3.6, 1.3],
    [1.6, 3.2],
    [1.3, 4.9],
    [0.7, 5.6],
    [-0.7, 5.6],
    [-1.3, 4.9],
    [-1.6, 3.2],
    [-3.6, 1.3],
    [-5.0, 1.2],
    [-5.4, 0.7],
]
P.part(
    "combo",
    "Combo socket (XLR and 6.3 mm)",
    "socket",
    dict(
        dia=ph(21.6, "REAR+FRONT", "outer ring", 0.3),
        protrude=est(0.8, "ring a little in front of the wall", 0.4),
        h=est(0.8, "ring a little in front of the wall", 0.4),
    ),
    look=dict(type="socket", style="combo"),
    dims=dict(
        gap_dia=ph(19.6, "FRONT+REAR", "inner edge of the outer ring", 0.3),
        insert_dia=ph(15.6, "FRONT+REAR", None, 0.3),
        jack_dia=ph(6.4, "FRONT", "middle opening", 0.4),
        depth=est(10, "usual depth of the ring gap", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[9.8, -1], [10.8, -1], [10.8, 0.5], [10.5, 0.8], [10.1, 0.8], [9.8, 0.5], [9.8, -1]]),
            dict(cyl=[19.6, 0.3], at=[0, 0, -10], colour="#040405"),
            dict(cyl=[15.6, 10.2], at=[0, 0, -9.8], bevel=0.3, colour="#26272b"),
            dict(xy=COMBO, h=9, at=[0, 0, -7.5], cut=True),
            dict(xy=COMBO, h=0.3, at=[0, 0, -7.5], colour="#030304"),
            dict(box=[10, 2.6, 1.4], at=[0, -9.0, -0.6], colour="#0a0a0b"),
        ],
        base="wall",
        c="photo",
        src="FRONT+REAR",
        tol=0.4,
    ),
    material="black plastic",
    colour="#1a1a1d",
    finish="fine grain, half matt",
    detail=[
        "Black release tab across the ring at the top.",
        "The opening is a 6.3 mm hole with three slots for the XLR pins: left, right and below.",
    ],
    refs=[("FRONT", "straight on"), ("REAR", "straight on"), ("L10", "from the side"), ("LOW", "from the side")],
    build=["Ring, sunk gap, insert, then cut the opening with its three slots."],
    standard="xlr_combo_neutrik_ncj",
)


def rca(id, name, ring):
    P.part(
        id,
        name,
        "socket",
        dict(dia=dr(11.0, "REAR_D", "black foot on the wall", 0.2), protrude=dr(6.6, "TOP_D", "end behind the wall", 0.4)),
        look=dict(type="socket", style=id),
        dims=dict(
            shoulder_dia=dr(9.8, "REAR_D"), barrel_dia=dr(8.3, "REAR_D"), insert_dia=dr(5.6, "REAR_D"), hole_dia=dr(3.6, "REAR_D")
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[11.0, 0.8], colour="#0b0b0d", bevel=0.2),
                dict(cyl=[9.8, 3.2], colour="#0b0b0d", bevel=0.4),
                dict(cyl=[8.3, 6.6], colour=STEEL, metal=True, bevel=0.6),
                dict(cyl=[6.3, 1.0], at=[0, 0, 6.0], cut=True),
                dict(cyl=[6.3, 0.5], at=[0, 0, 5.9], colour=ring),
                dict(cyl=[3.6, 3.0], at=[0, 0, 3.6], cut=True),
                dict(cyl=[3.6, 0.2], at=[0, 0, 3.6], colour="#6b6a64", metal=True),
            ],
            base="rear wall",
            c="drw",
            src="REAR_D+TOP_D",
            tol=0.3,
        ),
        material="nickel-plated barrel, plastic insert, black plastic foot",
        colour="#0b0b0d",
        finish=f"foot black, barrel bright nickel, insert half gloss {ring}",
        refs=[("REAR_D", "rings"), ("REAR", "straight on"), ("L10", "from the side"), ("R2_REAR", "in place")],
        build=["Turn foot, shoulder and barrel.", "Set the coloured insert a little below the lip and bore the hole."],
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    )


rca("rca_red", "RCA socket, red (right)", "#d8301c")
rca("rca_white", "RCA socket, white (left)", "#f0efec")
P.part(
    "line_switch",
    "Phono / line switch",
    "button",
    dict(
        w=ph(6.35, "REAR", None, 0.2),
        hgt=ph(6.4, "REAR", None, 0.2),
        protrude=ph(3.2, "L10", "face in front of the wall", 1.0),
        h=ph(3.2, "L10", "face in front of the wall", 1.0),
    ),
    look=dict(type="switch", style="push"),
    dims=dict(gap=ph(0.4, "REAR", "dark gap round the cap", 0.2)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.15, 7.2, 0.05], colour="#040405", r=0.3), dict(box=[6.35, 6.4, 3.2], r=0.4, bevel=0.3)],
        base="rear wall",
        c="photo",
        src="REAR+L10",
        tol=0.4,
    ),
    material="plastic",
    colour="#7c8683",
    finish="half matt grey; looks light grey in the bright studio picture and dark grey-green in the dark one",
    motion=dict(kind="press", axis="y", travel_mm=est(1.5, "usual locking push switch", 0.8)),
    refs=[("REAR", "straight on"), ("L10", "from the side, close up")],
    build=["Square cap in a slightly larger hole."],
    unknown=["true shade of grey", "travel"],
)
P.part(
    "ground_post",
    "Ground post",
    "terminal",
    dict(dia=ph(8.0, "REAR", "knurled head", 0.2), protrude=dr(6.8, "TOP_D", "end behind the wall", 0.6)),
    look=dict(type="terminal", style="ground"),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[4.0, 2.0], colour="#a8873f", metal=True),
            dict(xy=cap_plan(4.0, 3.75, 32), h=5.3, at=[0, 0, 1.5], round=0.2),
        ],
        base="rear wall",
        c="photo",
        src="REAR+L10",
        tol=0.5,
    ),
    material="brass",
    colour="#c39a4e",
    finish="bright turned face, straight knurl on the side",
    detail=["The first R4 had both posts 0.4 to 7 mm further out: this place is the Mark2's."],
    refs=[("REAR", "straight on"), ("L10", "knurl from the side"), ("R2_REAR", "in place")],
    build=["Turn the head and give it about 32 fine teeth."],
    unknown=["number of teeth"],
)
P.part(
    "power_button",
    "Power button",
    "button",
    dict(dia=dr(23, "REAR_D", "frame"), protrude=dr(7.2, "TOP_D", "end behind the wall", 0.3), h=dr(7.2, "TOP_D", None, 0.3)),
    look=dict(type="button", style="round cap", cap_color="#0c0c0e"),
    dims=dict(frame_inner_dia=dr(20, "REAR_D"), cap_dia=dr(17.2, "REAR_D")),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [11.5, 0], [11.5, 0.5], [10.0, 2.0], [0, 2.0]]),
            dict(cyl=[17.6, 3], at=[0, 0, 0.8], cut=True),
            dict(cyl=[17.2, 6.4], at=[0, 0, 0.8], bevel=0.8),
        ],
        base="rear wall",
        c="drw",
        src="REAR_D+TOP_D",
        tol=0.3,
    ),
    material="black plastic",
    colour="#0d0d0f",
    finish="frame half matt, cap gloss",
    motion=dict(kind="press", axis="y", travel_mm=est(3, "usual locking power switch", 1.5)),
    refs=[("REAR_D", "rings"), ("TOP_D", "side outline"), ("REAR", "straight on"), ("R2_REAR", "in place")],
    build=["Frame with a sloping edge, the round cap stands in it."],
)
P.part(
    "dc_in",
    "DC input: 3-pin locking socket",
    "socket",
    dict(dia=dr(12, "REAR_D", "nut"), protrude=ph(2.5, "L10+R2_REAR", None, 1.0)),
    look=dict(type="socket", style="mini_xlr"),
    dims=dict(
        shell_dia=dr(10, "REAR_D"),
        mouth_dia=ph(8.6, "REAR", None, 0.3),
        pin_dia=ph(1.1, "REAR", None, 0.2),
        pins_from_centre=ph(2.2, "REAR", None, 0.3),
        depth=est(8, "usual depth", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[4.3, 0], [6, 0], [6, 1.2], [5.7, 1.5], [5.0, 1.5], [5.0, 2.3], [4.8, 2.5], [4.3, 2.5], [4.3, 0]]),
            dict(cyl=[8.6, 0.3], at=[0, 0, -6], colour="#1a1814"),
            *[
                dict(cyl=[1.1, 5], at=[x, y, -5.8], colour="#d9b469", metal=True)
                for x, y in ((-2.0, -1.0), (2.0, -1.0), (0.3, 2.0))
            ],
        ],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.4,
    ),
    material="nickel-plated metal, gold-coloured pins",
    colour="#d6d3cc",
    finish="bright",
    refs=[("REAR", "straight on"), ("REAR_D", "rings"), ("R2_REAR", "in place"), ("SPEC", "product page with the picture")],
    build=["Turn nut and shell.", "Sink the mouth and stand three pins in it."],
)
P.part(
    "mic_knob",
    "Microphone volume knob (front)",
    "knob",
    dict(
        dia=ph(9.8, "FRONT", "ribbed foot", 0.4),
        protrude=dr(7.8, "TOP_D", "in front of the wall", 0.3),
        h=dr(7.8, "TOP_D", "in front of the wall", 0.3),
    ),
    look=dict(type="knob", style="pointer ribbed", cap_color="#1a1b1e", body_color="#0e0e10"),
    dims=dict(
        end_dia=ph(7.6, "FRONT+LOW", None, 0.5), pointer_w=ph(1.3, "FRONT", None, 0.2), pointer_l=ph(5.0, "FRONT", None, 0.4)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=cap_plan(4.9, 4.65, 18), h=6.6),
            dict(rz=[[0, 6.4], [4.6, 6.4], [4.2, 7.4], [3.8, 7.8], [0, 7.8]]),
            dict(box=[1.3, 4.6, 0.12], at=[0, -2.4, 7.75], colour=INK),
        ],
        base="front wall",
        c="photo",
        src="FRONT+LOW",
        tol=0.4,
    ),
    material="plastic",
    colour="#0e0e10",
    finish="half matt black, white line on the end",
    detail=["About 18 fine ribs round the side."],
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual pot", 15)),
    refs=[("FRONT", "straight on"), ("LOW", "from the side"), ("TOP", "stands out at the front"), ("TOP_D", "length")],
    build=["Ribbed cylinder with a bevelled end, white line from the edge to the middle."],
    unknown=["number of ribs"],
)


def jack(id, name, nut, bore, std):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(nut, "FRONT+LOW", "metal ring", 0.3),
            protrude=ph(1.2, "LOW", "ring in front of the wall", 0.4),
            h=ph(1.2, "LOW", "ring in front of the wall", 0.4),
        ),
        look=dict(type="socket", style=id),
        dims=dict(hole_dia=ph(bore, "FRONT+LOW", None, 0.2), depth=est(14, "a plug goes in 14 mm or more", 2)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [bore / 2, 0],
                        [nut / 2, 0],
                        [nut / 2, 0.8],
                        [nut / 2 - 0.4, 1.2],
                        [bore / 2 + 0.2, 1.2],
                        [bore / 2, 1.0],
                        [bore / 2, 0],
                    ]
                ),
                dict(cyl=[bore, 0.1], colour="#030304"),
            ],
            base="front wall",
            c="photo",
            src="FRONT+LOW",
            tol=0.3,
        ),
        material="nickel-plated metal",
        colour="#d2cfc6",
        finish="bright",
        refs=[("FRONT", "straight on"), ("LOW", "from the side, close up"), ("FRONT_D", "in place")],
        build=["Turn the ring and leave the hole dark."],
        standard=std,
    )


jack("jack_63", "Headphone socket 6.3 mm", 9.2, 6.4, "jack_6_35_thread_neutrik_nmj6hfd2")
jack("jack_35", "Headphone socket 3.5 mm", 6.5, 3.6, "jack_3_5_thread_lumberg_1503_09")

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "body", w / 2, d / 2, 0)
P.place("top_cover", "cover", w / 2, d / 2, h - PL, parent="body")
cy = 149.7
P.place(
    "cheek",
    "cheek_left",
    ph(CT / 2, "TOP", None, 0.2),
    ph(cy, "TOP+LOW", None, 0.4),
    ph(6.6, "REAR+LOW", None, 0.3),
    parent="body",
)
P.place(
    "cheek",
    "cheek_right",
    ph(w - CT / 2, "TOP", None, 0.2),
    ph(cy, "TOP+LOW", None, 0.4),
    ph(6.6, "REAR+LOW", None, 0.3),
    parent="body",
    mirror=True,
)
CS = [(y, z) for y in (14.7, 284.8) for z in (21.7, 70.2)]
for side, x in (("left", 0.0), ("right", w)):
    for n, (y, z) in enumerate(CS, 1):
        P.place(
            "cheek_screw",
            f"cheek_screw_{side}_{n}",
            x,
            ph(y, "LOW+ANGLE+L09", None, 0.5),
            ph(z, "LOW+ANGLE+L09", None, 0.6),
            parent=f"cheek_{side}",
            face=side,
        )
for n, (x, y) in dict(
    rear_left=(28.4, 18.7), rear_right=(278.8, 18.7), front_left=(28.4, 281.3), front_right=(278.8, 281.3)
).items():
    P.place(
        "foot",
        f"foot_{n}",
        ph(x, "REAR+FRONT", "seen from the front and rear", 1.0),
        ph(y, "LOW+L10", "two feet seen in the low picture, both rear feet from behind; the front pair is the mirror image", 2.5),
        0,
        parent="body",
    )

DOT = [
    (round(c["x"] + DX, 2), round(c["y"], 2))
    for c in json.load(open(os.path.join(P.raw, "work/top.json")))["features"]
    if c["kind"] == "circle" and 1.4 < c["dia"] < 1.5
]
DOT = sorted(set(DOT))
RINGS = {}


def turn(part, id, x, y, section, name, label, **kw):
    a = top(x, y)
    reach = dict(knob_large=22, knob_eq=17, knob_medium=14, knob_gain=12)[part]
    pts = [p for p in DOT if math.hypot(p[0] - float(a[0]), p[1] - y) < reach]
    RINGS[id] = (float(a[0]), y, pts)
    scale = (
        dict(
            dots=len(pts),
            centre_mark=False,
            r_mm=round(sum(math.hypot(p[0] - float(a[0]), p[1] - y) for p in pts) / len(pts), 2),
            dot_mm=1.45,
        )
        if pts
        else None
    )
    P.put(part, id, a, section, name, label=label, **({"scale": scale} if scale else {}), **kw)


CH = (42.0, 94.5, 214.5, 267.0)
for i, x in enumerate(CH, 1):
    c, s = f"channel_{i}", f"channel {i}"
    P.put("led_blue", f"{c}.input_led", top(x + 7.5, 41), c, f"Input light, {s}")
    P.put("push_cap", f"{c}.input", top(x + 7, 51), c, f"Input switch, {s}", label="PHONO / LINE")
    turn("knob_gain", f"{c}.gain", x, 73, c, f"GAIN, {s}", "GAIN")
    P.put("led_red", f"{c}.peak_led", top(x + 7.5, 92), c, f"PEAK light, {s}", label="PEAK")
    for k, y in (("high", 112), ("mid", 148), ("low", 184)):
        turn("knob_eq", f"{c}.{k}", x, y, c, f"{k.upper()}, {s}", k.upper())
    P.put("led_yellow", f"{c}.cue_led", top(x + 7.5, 206), c, f"CUE light, {s}")
    P.put("push_cap", f"{c}.cue", top(x + 7, 216), c, f"CUE, {s}", label="CUE")
    turn("knob_large", f"{c}.volume", x, 245, c, f"Volume, {s}", f"CHANNEL {i}")
    P.put("led_blue", f"{c}.filter_led", top(x + 7.5, 270), c, f"FILTER light, {s}")
    P.put("push_cap", f"{c}.filter", top(x + 7, 280), c, f"FILTER, {s}", label="FILTER")
    P.place("gain_stop", f"gain_stop_{i}", ph(X(x) - 0.0 + 0.1, "TOP", None, 0.3), ph(80.75, "TOP", None, 0.3), h, parent="cover")
turn("knob_medium", "master.level", 154.5, 44, "master", "MASTER level", "MASTER")
turn("knob_medium", "master.booth", 154.5, 80, "master", "BOOTH level", "BOOTH")
P.put("led_green", "power_led", top(162, 64), "master", "Power light")
P.put("led_yellow", "cue.split_led", top(162, 100.5), "cue", "SPLIT light")
P.put("push_cap", "cue.split", top(161.2, 110.47), "cue", "SPLIT", label="SPLIT")
turn("knob_medium", "cue.mix", 154.5, 131.5, "cue", "CUE MIX", "CUE MIX")
turn("knob_medium", "cue.level", 154.5, 167.5, "cue", "CUE LEVEL (headphones)", "CUE LEVEL")
turn("knob_medium", "filter.resonance", 154.5, 205, "filter", "RESONANCE", "RESONANCE")
turn("knob_large", "filter.frequency", 154.5, 245, "filter", "Filter frequency, low pass to high pass", None)
P.put("led_blue", "filter.low_led", top(162, 270), "filter", "LOW PASS light", label="LOW PASS")
P.put("push_cap", "filter.mode", top(161.5, 280), "filter", "FILTER MODE", label="FILTER MODE")
P.put("led_blue", "filter.high_led", top(162, 290), "filter", "HIGH PASS light", label="HIGH PASS")
METER = ["+18", "+12", "+9", "+6", "+3", "0", "-3", "-6", "-11", "-16", "-21", "-25"]
for side, x, x_w in (("left", 123.9, 123.8), ("right", 183.6, 183.6)):
    P.place("meter_window", f"meter_window_{side}", ph(x_w, "TOP", None, 0.2), ph(68.7, "TOP", None, 0.2), h, parent="cover")
    for k, text in enumerate(METER):
        P.put(
            "bar_red" if k < 2 else "bar_amber" if k < 5 else "bar_green",
            f"meter_{side}.{k + 1:02d}",
            (ph(x, "TOP", None, 0.15), ph(round(44.5 + 4.3 * k, 2), "TOP", None, 0.15)),
            f"meter_{side}",
            f"Meter {side}, {text}",
            label=text,
        )
for n, (x, y) in enumerate([(x, y) for x in (17, 292) for y in (10.7, 150, 289.3)], 1):
    P.place("panel_screw", f"panel_screw_{n}", *top(x, y), h, parent="cover", face="top")

FR = lambda x, z, tol=0.2: (ph(x, "FRONT", None, tol), ph(z, "FRONT", "above the desk", tol))
P.put("combo", "front.mic_2", FR(31.49, 33.76), "front", "Microphone 2, combo socket", face="front", label="MIC 2")
P.put("mic_knob", "front.mic_2_volume", FR(55.2, 27.5, 0.3), "front", "Microphone 2 volume", face="front", label="VOLUME")
P.put("jack_63", "front.phones_63", FR(255.5, 29.3), "front", "Headphones 6.3 mm", face="front", label="PHONES")
P.put("jack_35", "front.phones_35", FR(272.45, 29.4), "front", "Headphones 3.5 mm", face="front", label="PHONES")
wall = lambda part, id, x, z, face: P.place(part, id, x, d if face == "front" else 0, z, parent="body", face=face)
for n, (x, z) in enumerate(((21.56, 43.73), (41.54, 23.84)), 1):
    wall("socket_screw", f"front_mic_screw_{n}", *FR(x, z), "front")
for n, (x, z) in enumerate(((67.62, 25.65), (241.5, 29.35), (283.75, 29.3)), 1):
    wall("wall_screw", f"front_board_screw_{n}", *FR(x, z), "front")
for face, src in (("front", "FRONT_D"), ("rear", "REAR_D")):
    for n, x in enumerate((20, 154.5, 289), 1):
        wall("wall_screw", f"{face}_low_screw_{n}", dr(X(x), src), dr(12, src), face)

RR = lambda x, z, tol=0.2: (ph(x, "REAR", None, tol), ph(z, "REAR", "above the desk", tol))
P.put("power_button", "rear.power", rear(274, 49), "rear", "Power button", face="rear")
P.put("dc_in", "rear.dc_in", rear(274.23, 26), "rear", "DC IN", face="rear", label="DC IN")
P.put("combo", "rear.mic_1", rear(214.5, 31), "rear", "Microphone 1, combo socket", face="rear", label="MIC 1")
for n, x in XLR.items():
    out, s = n.split("_")
    P.put(
        "xlr_male",
        f"rear.{n}_xlr",
        rear(x, 31),
        "rear",
        f"{out.upper()} {s.upper()}, XLR",
        face="rear",
        label=f"BALANCED {out.upper()} OUTPUTS",
    )
for n, x in {**XLR, "mic_1": 214.5}.items():
    # upper left and lower right as you look at the rear wall
    wall("socket_screw", f"rear_{n}_screw_1", *RR(round(X(x) + 10.0, 2), 41.2), "rear")
    wall("socket_screw", f"rear_{n}_screw_2", *RR(round(X(x) - 10.2, 2), 21.4), "rear")
for x, id, label in (
    (59.5, "ch1_phono", "PHONO/LINE"),
    (73.5, "ch1_line", "LINE"),
    (87.5, "ch2_line", "LINE"),
    (101.5, "ch2_phono", "PHONO/LINE"),
    (125.5, "booth", "BOOTH"),
    (139.5, "rec", "REC"),
    (153.5, "master", "MASTER"),
    (177.5, "ch3_phono", "PHONO/LINE"),
    (191.5, "ch3_line", "LINE"),
    (205.5, "ch4_phono", "PHONO/LINE"),
):
    P.put("rca_red", f"rear.{id}_r", rear(x, 54), "rear", f"{id.replace('_', ' ')} right, RCA", face="rear", label=label)
    P.put("rca_white", f"rear.{id}_l", rear(x, 68), "rear", f"{id.replace('_', ' ')} left, RCA", face="rear", label=label)
for n, x in enumerate((65.8, 93.7, 131.7, 145.3, 183.6, 197.4), 1):
    wall("socket_screw", f"rear_rca_screw_{n}", *RR(x, 61.2), "rear")
for ch, x in zip((1, 2, 3, 4), SWX):
    P.put(
        "line_switch",
        f"rear.phono_line_{ch}",
        RR(x, 61.2),
        "rear",
        f"Phono / line switch, channel {ch}",
        face="rear",
        label="LINE",
    )
for id, x, z in (("a", 33.5, 48.65), ("b", 230.15, 48.8)):
    P.put("ground_post", f"rear.ground_{id}", RR(x, z), "rear", "Ground post", face="rear", label="GND")


# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
def words(face, src, rows, **kw):
    for text, x0, x1, y0, y1 in rows:
        P.text(text, [x0, y0, x1, y1], src, face=face, color=INK, **kw)


def lines(face, src, width, *runs):
    for run in runs:
        a, b = [p[0] for p in run], [p[1] for p in run]
        P.print(
            "printed_line",
            [min(a), min(b), max(a), max(b)],
            src,
            face=face,
            points=[[round(x, 2), round(y, 2)] for x, y in run],
            line_mm=width,
            color=INK,
        )


for id, (x, y, pts) in RINGS.items():
    if pts:
        P.print(
            "printed_dots",
            [
                round(min(p[0] for p in pts) - 0.73, 2),
                round(min(p[1] for p in pts) - 0.73, 2),
                round(max(p[0] for p in pts) + 0.73, 2),
                round(max(p[1] for p in pts) + 0.73, 2),
            ],
            "TOP_D+TOP",
            points=[list(p) for p in pts],
            dot_mm=1.45,
            color=INK,
            of=id,
        )
T = "TOP"
for i, x in enumerate(CH, 1):
    o = x - 42.0
    q = lambda *row: (row[0], *[round(v + o, 2) for v in row[1:3]], *row[3:])
    words("top", T, [q("PHONO / LINE", 22.9, 38.6, 48.3, 50.4)])
    P.print(
        "printed_dots",
        [round(21.4 + o, 2), 48.9, round(22.4 + o, 2), 49.9],
        T,
        points=[[round(21.9 + o, 2), 49.4]],
        dot_mm=0.95,
        color=INK,
    )
    words("top", T, [q("LINE", 22.9, 27.8, 52.5, 54.6) if i < 4 else ("MIC 1", 247.6, 253.1, 52.5, 54.6)])
    c = [(21.4, 51.5), (39.3, 51.5), (40.0, 51.2), (40.3, 50.5), (40.3, 42.0), (40.6, 41.3), (41.3, 41.0), (45.0, 41.0)]
    lines("top", T, 0.7, [(a + o, b) for a, b in c])
    words(
        "top",
        T,
        [
            q("0", 40.5, 42.1, 62.0, 64.1),
            q("-12", 34.1, 37.0, 80.1, 82.1),
            q("+12", 45.5, 48.7, 80.1, 82.1),
            q("GAIN", 37.75, 45.0, 83.3, 85.9),
            q("PEAK", 53.2, 60.1, 90.8, 93.1),
        ],
    )
    for name, a, b, y in (("HIGH", 37.9, 44.75, 95.4), ("MID", 38.6, 44.1, 131.4), ("LOW", 38.2, 44.5, 167.3)):
        words(
            "top",
            T,
            [
                q("0", 40.5, 42.2, y, round(y + 2.1, 2)),
                q("-∞", 30.9, 34.5, round(y + 28.7, 2), round(y + 30.7, 2)),
                q("+9", 48.4, 51.25, round(y + 28.7, 2), round(y + 30.7, 2)),
                q(name, a, b, round(y + 31.7, 2), round(y + 34.2, 2)),
            ],
        )
    words("top", T, [q("CUE", 35.9, 41.5, 214.5, 217.1), q("FILTER", 31.9, 41.4, 278.4, 281.0)])
    words("top", T, [(f"CHANNEL {i}", *((33.6, 49.1), (86.0, 102.5), (205.9, 222.4), (258.3, 275.0))[i - 1], 263.0, 265.5)])
lines(
    "top",
    T,
    0.7,
    [(67.55, 37.6), (67.55, 283.3)],
    [(239.86, 37.6), (239.86, 283.3)],
    [(120.0, 31.0), (120.0, 291.9)],
    [(187.4, 31.0), (187.4, 291.9)],
    [(121.5, 97.1), (185.9, 97.1)],
    [(121.5, 186.55), (185.9, 186.55)],
)
words(
    "top",
    T,
    [
        ("MASTER", 147.5, 160.0, 56.9, 59.5),
        ("BOOTH", 148.7, 158.6, 92.6, 95.1),
        ("SPLIT", 147.4, 153.5, 109.0, 111.1),
        ("CUE", 143.9, 148.2, 140.9, 143.0),
        ("MSTR", 159.1, 165.5, 140.9, 143.0),
        ("CUE MIX", 147.7, 159.5, 143.8, 146.4),
        ("CUE LEVEL", 145.7, 161.6, 179.8, 182.5),
        ("RESONANCE", 145.0, 162.4, 217.8, 220.3),
        ("LP", 146.7, 149.6, 262.5, 264.5),
        ("HP", 157.6, 160.8, 262.4, 264.4),
        ("LOW PASS", 166.1, 180.9, 268.3, 270.8),
        ("FILTER MODE", 134.9, 153.2, 278.3, 280.9),
        ("HIGH PASS", 165.7, 181.4, 288.0, 290.6),
    ],
)
for k, text in enumerate(METER):
    y0 = round(43.6 + 4.31 * k, 2)
    half = 1.62 if len(text) == 3 and k != 8 else 1.3 if len(text) > 1 else 0.85
    words(
        "top",
        T,
        [
            (text, round(130.6 - half, 2), round(130.6 + half, 2), y0, round(y0 + 2.05, 2)),
            (text, round(176.75 - half, 2), round(176.75 + half, 2), y0, round(y0 + 2.05, 2)),
        ],
    )
lines(
    "top",
    T,
    0.7,
    [(145.35, 275.5), (145.35, 270.6), (145.65, 269.9), (146.35, 269.6), (153.9, 269.6)],
    [(145.35, 283.6), (145.35, 288.5), (145.65, 289.2), (146.35, 289.5), (153.7, 289.5)],
)


def power_sign(face, src, x, y, s, up):
    """ring with a gap at the top and a short bar; up = +1 where the second number counts upward (walls), -1 on the top face"""
    ring = [
        [round(x + s * math.sin(math.radians(a)), 2), round(y + up * s * math.cos(math.radians(a)), 2)]
        for a in range(28, 333, 16)
    ]
    P.print("printed_path", [x - s, y - s, x + s, y + s], src, face=face, points=ring, line_mm=round(0.3 * s, 2), color=INK)
    lines(face, src, round(0.3 * s, 2), [(x, round(y + up * 0.25 * s, 2)), (x, round(y + up * 1.3 * s, 2))])


power_sign("top", T, 168.25, 63.9, 1.85, -1)
# filter scale: a white band that gets thinner from the left (2.8 mm) to the right, and a thin line round it that closes at HP
fx, fy = 153.6, 245.0
at = lambda a, r: [round(fx + r * math.sin(math.radians(a)), 2), round(fy - r * math.cos(math.radians(a)), 2)]
thick = lambda a: 2.8 if a < -75 else 2.8 - (a + 75) / 165 * 2.35 if a < 90 else 0.45
RIN = 19.3
END_L = [at(-150 - 3.9 * math.sin(math.radians(t)), RIN + 1.4 - 1.4 * math.cos(math.radians(t))) for t in range(0, 181, 30)]
band = [at(a, RIN) for a in range(150, -151, -6)] + END_L[1:-1] + [at(a, RIN + thick(a)) for a in range(-150, 151, 6)]
P.print(
    "printed_icon",
    [131.4, 223.8, 173.6, 264.6],
    T,
    icon="filter scale: white band, 2.8 mm wide at LP, thinning to a 0.45 mm line at HP",
    outline=band,
    color=INK,
)
END_R = [
    at(150 + 3.9 * math.sin(math.radians(t)), RIN + 0.2 + 1.45 + 1.45 * math.cos(math.radians(t))) for t in range(0, 181, 20)
]
P.print(
    "printed_path",
    [131.3, 222.4, 176.2, 264.4],
    T,
    points=[at(a, 22.4) for a in range(-80, 150, 6)] + END_R,
    line_mm=0.45,
    color=INK,
)
# model sign: outline letters; the words are type, not a logo
SIGN = json.load(open(os.path.join(P.raw, "work/sign.json")))[
    "rear"
]  # centre lines of the strokes, traced on the straight rear picture
sx0, sx1 = min(p[0] for q in SIGN for p in q), max(p[0] for q in SIGN for p in q)
sz0, sz1 = min(p[1] for q in SIGN for p in q), max(p[1] for q in SIGN for p in q)
R4_TOP = [
    [[round(249.55 + (sx1 - x) / (sx1 - sx0) * 11.8, 2), round(295.15 - (z - sz0) / (sz1 - sz0) * 7.0, 2)] for x, z in q]
    for q in SIGN
]
P.print(
    "printed_icon",
    [249.3, 287.9, 261.6, 295.4],
    T,
    icon="model sign R4 in outline letters",
    outlines=[q + q[:1] for q in R4_TOP],
    line_mm=0.45,
    color=INK,
    words="R4",
)
P.text("MARK2", [262.9, 291.3, 282.4, 294.4], T, color=INK, style="wide thin letters")
lines("top", T, 0.45, [(263.0, 290.35), (282.1, 290.35)], [(263.2, 295.1), (282.1, 295.1)])
P.brand([127, 7.0, 180.6, 22.6], T, "maker's name")

Z = "REAR"
words(
    "rear",
    Z,
    [
        ("CHANNEL 4 INPUTS", 199.3, 224.0, 82.1, 84.5),
        ("CHANNEL 3 INPUTS", 164.9, 189.5, 82.1, 84.5),
        ("UNBALANCED OUTPUTS", 122.9, 153.4, 82.1, 84.5),
        ("CHANNEL 2 INPUTS", 86.3, 110.9, 82.1, 84.5),
        ("CHANNEL 1 INPUTS", 48.7, 72.4, 82.1, 84.5),
        ("PHONO/LINE", 198.1, 212.7, 76.1, 78.4),
        ("LINE", 187.8, 192.8, 76.1, 78.4),
        ("PHONO/LINE", 168.9, 183.7, 76.1, 78.4),
        ("MASTER", 147.4, 157.4, 76.1, 78.4),
        ("REC", 136.2, 140.7, 76.1, 78.4),
        ("BOOTH", 120.3, 128.5, 76.1, 78.4),
        ("PHONO/LINE", 93.1, 107.9, 76.1, 78.4),
        ("LINE", 84.0, 89.1, 76.1, 78.3),
        ("LINE", 70.0, 75.1, 76.1, 78.3),
        ("PHONO/LINE", 51.2, 65.9, 76.1, 78.3),
        ("LINE", 213.6, 218.6, 66.0, 68.3),
        ("LINE", 161.8, 166.8, 66.0, 68.3),
        ("LINE", 109.9, 114.9, 66.0, 68.3),
        ("LINE", 44.1, 49.2, 66.0, 68.2),
        ("GND", 225.7, 231.9, 62.2, 64.9),
        ("GND", 30.4, 36.6, 62.2, 64.8),
        ("RED = RIGHT", 27.1, 39.4, 77.8, 79.7),
        ("WHITE = LEFT", 26.0, 39.4, 75.3, 77.2),
        ("L", 172.3, 174.2, 41.4, 44.2),
        ("R", 142.0, 144.5, 41.4, 44.2),
        ("L", 112.4, 114.4, 41.4, 44.2),
        ("R", 82.2, 84.6, 41.4, 44.2),
        ("DC IN", 267.6, 276.7, 15.2, 18.5),
        ("MIC 1", 209.9, 215.6, 13.0, 15.4),
        ("BALANCED MASTER OUTPUTS", 160.2, 195.0, 13.0, 15.4),
        ("BALANCED BOOTH OUTPUTS", 81.4, 114.4, 12.9, 15.3),
    ],
)
P.print(
    "printed_icon",
    [54.0, 20.9, 75.9, 33.7],
    Z,
    face="rear",
    icon="model sign R4 in outline letters",
    outlines=[q + q[:1] for q in SIGN],
    line_mm=0.55,
    color=INK,
    words="R4",
)
P.text("MARK2", [17.0, 22.4, 51.6, 27.8], Z, face="rear", color=INK, style="wide thin letters")
lines("rear", Z, 0.6, [(17.0, 29.45), (52.0, 29.45)], [(17.0, 21.0), (52.0, 21.0)])
lines(
    "rear",
    Z,
    0.65,
    *[[(a, 80.85), (b, 80.85)] for a, b in ((198.4, 225.0), (160.6, 195.6), (118.8, 157.9), (81.1, 115.9), (42.6, 78.3))],
)
lines(
    "rear",
    Z,
    0.6,
    [(196.8, 80.8), (196.8, 11.2)],
    [(159.2, 80.8), (159.2, 47.7)],
    [(117.3, 80.8), (117.3, 47.6)],
    [(79.7, 80.8), (79.7, 47.6)],
    [(41.2, 80.8), (41.2, 47.5)],
    [(138.65, 44.2), (138.65, 11.2)],
    [(79.6, 44.2), (79.6, 11.2)],
    [(41.0, 46.3), (195.4, 46.3)],
)
for a, b in ((213.7, 216.4), (166.8, 164.1), (109.4, 112.1), (49.1, 46.4)):
    s = 1 if b > a else -1
    lines("rear", Z, 0.6, [(a, 77.3), (b - s * 0.7, 77.3), (b - s * 0.2, 77.1), (b, 76.6), (b, 68.9)])
for x in (33.5, 228.8):
    lines(
        "rear",
        Z,
        0.55,
        [(x, 60.3), (x, 57.2)],
        [(x - 2.8, 57.0), (x + 2.8, 57.0)],
        [(x - 2.0, 55.95), (x + 2.0, 55.95)],
        [(x - 1.2, 54.95), (x + 1.2, 54.95)],
    )
power_sign("rear", Z, 250.6, 50.6, 2.6, 1)
P.brand([234.0, 68.4, 287.2, 84.0], Z, "maker's name", face="rear")

F_ = "FRONT"
P.print("printed_frame", [15.3, 17.51, 75.54, 55.27], F_, face="front", line_mm=0.65, corner_r=1.2, color=INK)
P.print(
    "printed_icon",
    [15.3, 49.8, 75.54, 55.27],
    F_,
    face="front",
    icon="filled title bar of the frame",
    outline=[[15.3, 49.8], [75.54, 49.8], [75.54, 54.2], [75.2, 55.0], [74.4, 55.27], [16.4, 55.27], [15.6, 55.0], [15.3, 54.2]],
    color=INK,
)
P.text("MIC 2", [40.0, 50.9, 50.6, 53.9], F_, face="front", color="#1a1a1e")
words("front", F_, [("VOLUME", 49.3, 61.8, 37.6, 40.4), ("PHONES", 259.3, 271.5, 37.8, 40.6)])
P.brand([85.5, 27.5, 212.5, 63.8], "LOW+L09", "maker's name, engraved", face="right")
P.brand([85.5, 27.5, 212.5, 63.8], "L09", "maker's name, engraved", face="left")

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.check("width over the cheeks", w, 310, "SPEC", 1.0)
P.check("depth with power button and microphone knob", 315.0, 320, "SPEC", 1.8)
P.check("height with feet and knobs", 104.8, 106, "SPEC", 1.3)
P.check("large knob, drawing against the straight picture", 32.0, 32.0, "TOP", 1.0)
if os.path.exists(os.path.join(P.raw, "work/flat.json")):
    P.flat_file("TOP", "work/flat.json", note="the maker's straight picture from above")
for key, k in (("ANGLE", "01"), ("LOW", "03"), ("L09", "L09"), ("L10", "L10"), ("L12", "L12"), ("L13", "L13"), ("L06", "L06")):
    P.camera_file(key, f"work/cam-{k}.json")
P.gaps = [
    "Underside: no picture of the bottom of an R4 or an R2 was found (maker, 20 shops, used listings, tests, WebSearch, Yahoo, Reverb and eBay links). The bottom is flat in the packet; its screws, vents and label are unknown.",
    "Inside: no teardown or repair photo found.",
    "The Mark2 owner's manual sits behind a download link with a personal code on the maker's page (https://headliner-la.com/products/r4-mark2/start/); it was not opened. All drawing numbers come from the first R4's manual, checked on the Mark2's own pictures.",
    "Size: the maker prints 320 x 310 x 106 mm. The unit measures 307 wide over the cheeks, 300 deep (315 with button and knob) and 104.8 high with knobs, so the maker's numbers are rounded up and depth comes first.",
    "Feet: the depth places (18.7 and 281.3) come from two pictures that show only parts of them, +-2.5 mm.",
    "Medium knob: the front drawing hides its upper end, so its height (16.85 +-0.3) comes from the close-up pictures.",
    "Stroke of the rear switches and the power button, depth of all sockets, sheet thickness and the hole under each knob are estimates.",
    "The small grey tab in front of each GAIN knob is seen in two pictures; what it is could not be found out.",
    "Not the same mixer as the Omnitronic TRM-402: other case, knobs, layout, printing, power supply and rear; nothing was taken from that packet but the code.",
    "Side openings: the DC, XLR and combo sockets are drawn with an estimated depth.",
]
P.brief = dict(
    summary="Black four-channel rotary mixer with dark wood cheeks: 23 fluted black knobs with bright aluminium discs, blue, amber and red lights, two 12-step meters, everything printed in white.",
    start_from="No earlier packet has the same shapes; the sister R2 Mark2 shares knobs, caps, lights, sockets and cheeks.",
    new_shapes=[
        "fluted knob with a protruding pointer ridge in four sizes",
        "stained wood cheek with four black screws",
        "round power button in a wide frame",
    ],
)
P.play = [
    "GAIN, HIGH, MID, LOW and the large channel knob turn 300 degrees between the first and the last dot.",
    "Input, CUE, SPLIT and FILTER caps lock when pressed; the light above each shows the state.",
    "FILTER MODE switches between LOW PASS and HIGH PASS; the large middle knob sets the frequency.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
