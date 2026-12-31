"""Headliner R2 Mark2 packet. Run from the packet folder: /home/user/envs/measure/bin/python tools/packet.py
Places come from the vector drawings of the maker's manual (p.4 top, p.5 front, p.6 rear), which are true to scale. They show the metal case only
(190 x 300); the wooden sides (11.4 each) come from the maker's straight photos. The rear wall of the real unit differs from its drawing (all sockets
and words sit 2.2 mm higher, more printed frames): there the straight rear photo is used. Frame: x from the outer face of the left wooden side, y from
the rear end of the wooden sides, z from the desk. In the helpers below x counts from the left edge of the METAL case and z from its bottom.
"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "headliner-r2-mark2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---- 1. sources ------------------------------------------------------------------------------------------------------------------
MANUAL = "headliner_r2_mark2_user_manual.pdf"
MAN_PAGE = "https://www.recordcase.de/en/headliner-r2-mark2"
P.source(
    "D_TOP", MANUAL, page=4, title="User manual p.4: drawing of the top with all printing, true to scale", tag="drw", tol=0.15
)
P.source("D_FRONT", MANUAL, page=5, title="User manual p.5: drawing of the front", tag="drw", tol=0.2)
P.source("D_REAR", MANUAL, page=6, title="User manual p.6: drawing of the rear", tag="drw", tol=0.2)
P.source("MAN_SPEC", MANUAL, page=9, title="User manual p.9: specifications")
P.source("PAGE", "headliner-la_r2-mark2.html", title="Maker's product page: size, weight, sockets, power supply", kind="page")
A = "photo/headliner-la_Headliner-R2-Mark2-"
for key, name, title in (
    ("HERO", "01.jpg", "from the front right and above"),
    ("TOP", "02.jpg", "straight from above"),
    ("LOW", "03.jpg", "low from the front right, right side"),
    ("REAR", "04.jpg", "straight rear"),
    ("FRONT", "05.jpg", "straight front"),
    ("L_FILTER", "Lifestyle-09B.jpg", "close-up of the filter section and both channel knobs"),
    ("L_CH1", "Lifestyle-10B.jpg", "close-up from the left: channel 1, meters, left side"),
    ("L_MID", "Lifestyle-11B.jpg", "close-up of the middle"),
    ("L_REAR", "Lifestyle-08B.jpg", "rear from above"),
    ("L_LEFT", "Lifestyle-06B.jpg", "from the front left"),
    ("L_SCENE", "Lifestyle-02C.jpg", "in a studio"),
):
    P.source(key, A + name, title=f"Maker photo, {title}", tag="photo", tol=0.2)
for key, name, title in (
    ("S_GAIN", "headliner-la_P-HL9M20-6022-0077-00-A.jpg", "Maker's spare: gain knob"),
    ("S_GAIN_B", "headliner-la_P-HL9M20-6022-0077-00-B.jpg", "Maker's spare: gain knob from below"),
    ("S_KNOB", "headliner-la_P-HL9M20-6022-0077-01-A.jpg", "Maker's spare: master / booth / cue knob"),
    ("S_KNOB_B", "headliner-la_P-HL9M20-6022-0077-01-B.jpg", "Maker's spare: master / booth / cue knob from below"),
    ("S_VOL", "headliner-la_P-HL9M20-6022-0077-03-A.jpg", "Maker's spare: volume and filter knob"),
    ("S_VOL_B", "headliner-la_P-HL9M20-6022-0077-03-B.jpg", "Maker's spare: volume and filter knob from below"),
    ("S_MICKNOB", "headliner-la_P-HL9M20-6002-2087-00.jpg", "Maker's spare: microphone volume knob"),
    ("S_CAP", "headliner-la_P-HL9M21-6750-2007-00.jpg", "Maker's spare: push button cap"),
    ("S_WOOD", "headliner-la_P-HL9M11-5002-200B-00.jpg", "Maker's spare: wooden sides (light beech of the first R2 and R4)"),
    ("S_PSU", "headliner-la_P-HL9S90-0022-A102-00.jpg", "Maker's spare: power supply with its locking plug"),
    (
        "M1_SIDE",
        "bopdj_2400x2400_0037_ds-pc-hr2_side-min.jpg",
        "First R2 (same case and boards, but two screws a side), straight side view under a dust cover",
    ),
    ("M1_REAL", "bonedo_05_Headliner_R2_Rotary_DJ_Mixer_Test-104840.jpg", "First R2, real photo of a test, 5,184 px"),
):
    P.source(key, name, title=title, tag="photo", tol=0.4)

# ---- 2. body ---------------------------------------------------------------------------------------------------------------------
WOOD_T = photo(11.4, "TOP+FRONT+REAR", "thickness of a wooden side: 11.3 to 11.5 on six edges of three straight photos", 0.2)
MW, MD = drw(190, "D_TOP", "metal case", 0.3), drw(300, "D_TOP", "metal case", 0.3)
W = photo(212.8, "TOP+FRONT+REAR", "over both wooden sides: 212.6 to 212.8 on three straight photos", 0.4)
D = photo(302.6, "TOP", "length of the wooden sides; the metal case is 300", 0.5)
CASE_H = photo(
    80.7, "FRONT+REAR", "case bottom to top face: 80.85 on the front photo, 80.4 on the rear photo, 81.0 in the drawing", 0.4
)
FOOT = drw(6.0, "D_REAR", "case bottom to desk; the front photo gives 5.6 to 5.9", 0.3)
H = photo(86.7, "FRONT+REAR", "feet 6.0 + case 80.7", 0.5)
w, d, h, foot, case_h, wt, mw, md = (float(v) for v in (W, D, H, FOOT, CASE_H, WOOD_T, MW, MD))
OY = 1.5  # the wood stands 1.5 behind the rear wall and 1.1 before the front wall
WOOD_H, WOOD_Z = 80.1, 0.35
SPARES = "https://parts.headliner-la.com/product/"
SPIC = "https://parts.headliner-la.com/wp-content/uploads/2025/04/"

P.identity = dict(
    brand="Headliner",
    model="R2 Mark2",
    maker="Headliner LA",
    category="mixer",
    decks=0,
    mixer_channels=2,
    year_released=pub(2026, "MAN_SPEC", "date of the manual"),
    status="current",
    colours=["black with dark red-brown wooden sides"],
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(2.5, "TOP", "upright outer edges of the wooden sides; single corners 1.6 to 3.2", 0.7),
    published=dict(
        width_mm=pub(219, "PAGE", "not confirmed: three straight photos give 212.8"),
        depth_mm=pub(320, "PAGE", "with sockets and the front knob"),
        height_mm=pub(106, "PAGE", "with feet and knobs"),
        weight_kg=pub(2.8, "PAGE"),
    ),
    measured=dict(
        metal_case_width_mm=MW,
        metal_case_depth_mm=MD,
        case_height_mm=CASE_H,
        height_with_knobs_mm=photo(104.5, "FRONT+REAR", "desk to the top of the channel knobs", 0.6),
        depth_with_sockets_mm=photo(
            315.6, "TOP+L_REAR+HERO+LOW", "end of the ground terminals to the end of the microphone volume knob", 1.5
        ),
    ),
    feet=dict(count=4, dia_mm=20, centres_mm=[[31.4, 21.5], [181.4, 21.5], [31.4, 281.5], [181.4, 281.5]]),
    engine=dict(
        body_color="#101012",
        face_color="#101012",
        top_color="#0f0f11",
        legend_color="#e6e9ee",
        top_roughness=0.55,
        top_metalness=0.0,
        cheeks=dict(thickness_mm=11.4, color="#83380f", overlap_mm=0),
    ),
)
P.materials = [
    dict(
        part="case and top",
        material="folded steel sheet (est)",
        finish="black powder coat, very fine grain, half matt; white screen print",
        color="#0f0f11",
        src="TOP",
    ),
    dict(
        part="wooden sides",
        material="beech, stained dark red-brown",
        finish="clear lacquer, gloss; grain along the length, end grain at front and rear",
        color="#83380f",
        src="HERO",
    ),
]
P.specs = dict(
    power="external supply, 100-240 V AC, +/-15 V DC 500 mA, locking three-pin plug",
    weight_kg=2.8,
    eq="3 bands, off to +9 dB",
    filter="low pass / high pass with resonance",
)
P.io = [
    dict(panel="front", what="combo microphone input", count=1),
    dict(panel="front", what="headphones 6.3 mm", count=1),
    dict(panel="front", what="headphones 3.5 mm", count=1),
    dict(panel="rear", what="RCA stereo inputs: 2 line, 2 phono / line", count=4),
    dict(panel="rear", what="RCA stereo outputs: master, record, booth", count=3),
    dict(panel="rear", what="XLR outputs: master L/R, booth L/R", count=4),
    dict(panel="rear", what="ground terminals", count=2),
    dict(panel="rear", what="DC input, mini XLR, three pins", count=1),
]


# ---- helpers ---------------------------------------------------------------------------------------------------------------------
def circle(r, n=48, x=0.0, y=0.0):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def arc(cx, cy, r, a0, a1, n=5):
    return [
        [
            round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def fluted(ridge, low, rho, count=7, fine=6):
    """outline of a knob body from above: ridges on the circle `ridge`, round flutes of radius rho that reach down to `low`; a ridge at 0
    degrees (toward the pointer = the rear edge)"""
    c = low + rho
    half = math.degrees(math.acos((ridge**2 + c**2 - rho**2) / (2 * ridge * c)))
    step, out = 360 / count, []
    for i in range(count):
        a0, a1 = i * step - step / 2 + half, i * step + step / 2 - half
        out += [(a0 + (a1 - a0) * k / fine, ridge) for k in range(fine + 1)]
        mid = i * step + step / 2
        for k in range(1, 2 * fine):
            b = mid - half + half * k / fine
            u = math.radians(b - mid)
            out.append((b, c * math.cos(u) - math.sqrt(rho**2 - (c * math.sin(u)) ** 2)))
    return [[round(r * math.sin(math.radians(a)), 3), round(-r * math.cos(math.radians(a)), 3)] for a, r in out]


def teeth(r_out, r_in, count):
    return [
        [round(r * math.sin(math.pi * k / count), 3), round(-r * math.cos(math.pi * k / count), 3)]
        for k in range(2 * count)
        for r in [r_out if k % 2 == 0 else r_in]
    ]


ph = lambda v, src, how=None, tol=0.2: photo(v, src, how, tol)
xy = lambda x, y, tol=0.15: (
    drw(round(x + wt, 2), "D_TOP", f"{x:g} from the left edge of the metal case + 11.4", tol + 0.1),
    drw(round(y + OY, 2), "D_TOP", f"{y:g} from the rear wall + 1.5", tol + 0.1),
)
fz = lambda x, z, tol=0.2: (
    drw(round(x + wt, 2), "D_FRONT", None, tol),
    drw(round(foot + z, 2), "D_FRONT", f"feet + {z:g} above the bottom of the case; the front photo agrees", tol + 0.1),
)
rz = lambda x, z, tol=0.25: (
    ph(round(x + wt, 2), "REAR+D_REAR", None, tol),
    ph(round(foot + z, 2), "REAR", f"feet + {z:g} above the bottom of the case", tol + 0.1),
)
BLACK, WHITE, NICKEL, SCREW, HOLE = "#0c0c0e", "#eceded", "#c4c5c4", "#151517", "#040405"
CROSS = lambda size, width, depth, top: [
    dict(box=[size, width, depth + 1], at=[0, 0, round(top - depth, 2)], cut=True),
    dict(box=[width, size, depth + 1], at=[0, 0, round(top - depth, 2)], cut=True),
]

# ---- 3. places on the walls (x from the left edge of the metal case, z above its bottom) --------------------------------------------
RCA_X = dict(
    ch1_phono=(38.24, "PHONO/LINE"),
    ch1_line=(52.24, "LINE"),
    booth=(66.24, "BOOTH"),
    rec=(80.24, "REC"),
    master=(94.24, "MASTER"),
    ch2_line=(108.24, "LINE"),
    ch2_phono=(122.24, "PHONO/LINE"),
)
WHITE_Z, RED_Z, RCA_SCREW_Z = 61.85, 47.8, 54.85
XLR_X, XLR_Z = dict(booth_r=35.31, booth_l=65.24, master_r=95.24, master_l=125.17), 24.8
DC_AT, POWER_AT = (167.3, 20.0), (167.24, 43.0)
POST_AT = ((14.24, 42.7), (146.3, 42.7))
LINE_AT = ((25.0, 54.9), (135.0, 54.9))
COMBO_AT, MICKNOB_AT, JACK63_AT, JACK35_AT = (25.0, 27.5), (49.0, 21.6), (145.0, 23.0), (161.62, 23.0)
REAR_SCREWS = ((8, 5.8), (95, 5.8), (182, 5.8))
FRONT_SCREWS = ((8, 6.0), (95, 6.0), (182, 6.0), (61.5, 19.3), (131, 23.0), (173, 23.0))
SHEET, BEND, LOW_R = 1.2, 1.7, 2.0
hx, hy = mw / 2, md / 2
top = foot + case_h


def wall(face):
    s = 1 if face == "front" else -1
    up, dn = top - BEND, foot
    outline = [[-hx, up], *arc(-hx + LOW_R, dn + LOW_R, LOW_R, 180, 270), *arc(hx - LOW_R, dn + LOW_R, LOW_R, 270, 360), [hx, up]]
    bend = arc(hy - BEND, up, BEND, 0, 90, 8) + arc(hy - BEND, up, BEND - SHEET, 90, 0, 8)
    if s < 0:
        bend = [[-a, b] for a, b in bend][::-1]
    return [dict(pts=outline, d=SHEET, at=[0, s * (hy - SHEET / 2), 0]), dict(pts=bend, d=mw, turn=90)]


def cut_wall(face, x, z, size, r=0.0):
    s = 1 if face == "front" else -1
    shape = dict(cyl=[size, 4]) if isinstance(size, (int, float)) else dict(box=[size[0], size[1], 4], r=r)
    return dict(**shape, at=[round(x - hx, 2), s * (hy + 1), round(foot + z, 2)], axis=[0, -s, 0], cut=True)


CASE = [
    *wall("rear"),
    *[cut_wall("rear", x, z, 8.8) for x, _ in RCA_X.values() for z in (WHITE_Z, RED_Z)],
    *[cut_wall("rear", x, XLR_Z, 21.5) for x in XLR_X.values()],
    *[cut_wall("rear", x, z, (7.3, 7.1), 0.5) for x, z in LINE_AT],
    cut_wall("rear", *DC_AT, 10.0),
    cut_wall("rear", *POWER_AT, 19.0),
    *wall("front"),
    cut_wall("front", *COMBO_AT, 21.0),
    cut_wall("front", *MICKNOB_AT, 10.7),
    cut_wall("front", *JACK63_AT, 9.6),
    cut_wall("front", *JACK35_AT, 6.6),
]
P.part(
    "case",
    "Case shell: front wall, rear wall and the two long bends",
    "chassis",
    dict(w=MW, d=MD, h=CASE_H),
    look=dict(type="chassis"),
    dims=dict(
        sheet=est(SHEET, "usual steel sheet of this size of case, no edge is seen", 0.4),
        bend_r=drw(BEND, "D_REAR", "line of the bend below the top face, front and rear", 0.3),
        lower_corner_r=drw(LOW_R, "D_REAR", "lower corners of the front and rear wall", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=CASE,
        front_outline=[
            [wt, top],
            *[
                [round(a + hx + wt, 3), b]
                for a, b in arc(-hx + LOW_R, foot + LOW_R, LOW_R, 180, 270) + arc(hx - LOW_R, foot + LOW_R, LOW_R, 270, 360)
            ],
            [wt + mw, top],
        ],
        base="desk",
        c="drw",
        src="D_REAR+FRONT+REAR",
        tol=0.3,
    ),
    material="steel sheet (est)",
    colour="#101012",
    finish="black powder coat, very fine grain, half matt; the two long bends carry a thin light line",
    detail=[
        "Front wall, top and rear wall are one folded sheet: both long upper edges are round bends (r 1.7), there is no seam at the front or the rear. In this packet the flat top is the piece top_cover; weld it to the bends.",
        "The lower corners of both walls are rounded with r 2.0.",
        "The sheet is held by the six screws in the top and three screws along the lower edge of each wall.",
    ],
    refs=[
        ("REAR", "rear wall straight on"),
        ("FRONT", "front wall straight on"),
        ("LOW", "front wall and lower edge"),
        ("L_FILTER", "bend at the front edge"),
        ("D_REAR", "outline as a drawing"),
    ],
    build=[
        "Fold front, top and rear out of one sheet with r 1.7.",
        "Round the four lower corners.",
        "Cut the openings of the walls.",
        "Print the white artwork.",
    ],
    unknown=["thickness of the sheet", "inside of the case"],
)
P.part(
    "top_cover",
    "Top: flat field of the folded sheet with its printing",
    "plate",
    dict(
        w=MW, d=drw(round(md - 2 * BEND, 2), "D_TOP", "between the two bends", 0.4), h=est(SHEET, "same sheet as the walls", 0.4)
    ),
    look=dict(type="plate"),
    dims=dict(corner_r=est(0.2, "the plate ends at the bends; the outer corners of the case are drawn with r 2.1", 0.2)),
    material="steel sheet (est)",
    colour="#0f0f11",
    finish="black powder coat, very fine grain, half matt; white screen print",
    refs=[
        ("TOP", "outline and printing"),
        ("D_TOP", "outline and printing as a drawing"),
        ("HERO", "bends and wood"),
        ("L_FILTER", "surface close up"),
        ("L_CH1", "surface close up"),
    ],
    build=[
        "Cut one opening for every control, light, meter and screw.",
        "Print the white artwork.",
        "Weld it to the bends of the case shell.",
    ],
)
P.part(
    "bottom_tray",
    "Bottom tray: bottom and both side walls behind the wood",
    "panel",
    dict(
        w=est(187.4, "fits between the walls of the shell", 1),
        d=est(297.4, "fits between the walls of the shell", 1),
        h=est(78.0, "side walls end below the top sheet", 2),
    ),
    look=dict(type="panel"),
    dims=dict(sheet=est(SHEET, "as the shell", 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[187.4, 297.4, SHEET]),
            dict(box=[SHEET, 297.4, 78.0], at=[-93.1, 0, 0]),
            dict(box=[SHEET, 297.4, 78.0], at=[93.1, 0, 0]),
        ],
        base="underside of the case",
        c="est",
        src="LOW",
        tol=2,
    ),
    material="steel sheet (est)",
    colour="#101012",
    finish="black powder coat",
    detail=[
        "No picture shows the underside. The three screws along the lower edge of the front and the rear, and the six in the top, say that the shell sits on a tray of its own."
    ],
    refs=[
        ("LOW", "lower edge of the case above the feet"),
        ("L_REAR", "lower edge at the rear"),
        ("FRONT", "screws along the lower edge"),
    ],
    build=["Fold the bottom and two side walls.", "Hang the shell over it."],
    unknown=["underside: vents, screws and label are not shown anywhere"],
)
P.part(
    "foot",
    "Round foot",
    "foot",
    dict(dia=drw(20.0, "D_REAR", "at the case; the photos give 19.4 to 19.9", 0.4), h=FOOT),
    look=dict(type="foot"),
    dims=dict(ground_dia=drw(19.0, "D_REAR", "bevel at the desk", 0.4)),
    profile=dict(
        kind="turned", rz=[[0, 0], [9.5, 0], [10.0, 0.5], [10.0, foot], [0, foot]], base="desk", c="drw", src="D_REAR", tol=0.3
    ),
    material="rubber or plastic (est)",
    colour="#121214",
    finish="satin black",
    refs=[
        ("REAR", "side outline of both rear feet"),
        ("FRONT", "side outline of both front feet"),
        ("LOW", "in place"),
        ("D_REAR", "side outline as a drawing"),
    ],
    build=["Turn the cylinder with a 0.5 mm bevel at the desk."],
    unknown=["underside of the foot and how it is held"],
)
WS = [
    (16.0, 64.6),
    (16.0, 15.9),
    (286.5, 64.6),
    (286.5, 15.9),
]  # wooden side screws: y from the rear end of the wood, z above its lower edge
P.part(
    "wood_side",
    "Wooden side",
    "panel",
    dict(w=ph(302.6, "TOP", "length", 0.5), hgt=ph(WOOD_H, "FRONT+REAR", "height: 79.7 front, 80.1 rear", 0.5), h=WOOD_T),
    look=dict(type="panel", style="wood"),
    dims=dict(
        edge_r=ph(
            2.5,
            "FRONT+REAR+TOP",
            "round of the long outer edges and of the outer upright edges, read as steps of the outline on three straight photos (single corners 1.6 to 3.2)",
            0.6,
        ),
        screw_hole_dia=ph(8.4, "HERO+LOW", "counterbore of the four screws, read on the side laid flat with two cameras", 0.4),
        screw_hole_depth=est(3.0, "the head lies below the face; a wall of wood shows in it on the photo from the right", 1.0),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                inset=[[0, 0], [0, 8.9], [0.12, 9.67], [0.48, 10.37], [1.03, 10.92], [1.73, 11.28], [2.5, 11.4]],
                w=302.6,
                d=WOOD_H,
                r=1.2,
            ),
            *[dict(cyl=[8.4, 4.0], at=[round(y - 151.3, 2), round(WOOD_H / 2 - z, 2), 8.4], cut=True) for y, z in WS],
        ],
        base="side wall of the metal case",
        c="photo",
        src="FRONT+REAR+TOP+LOW",
        tol=0.5,
    ),
    material="beech, stained",
    colour="#83380f",
    finish="dark red-brown stain under clear gloss lacquer; the rounded edges are darker; grain and short flecks along the length, year rings across the front and rear ends",
    detail=[
        "The maker's word mark is engraved about 1 mm deep into the middle of the outer face, dark and rough at the bottom (zone left blank here).",
        "The wood stands 1.5 mm behind the rear wall and 1.1 mm before the front wall (single corners of the top photo: 1.2 and 1.4 behind, 1.0 and 1.4 before), 0.35 mm above the lower edge of the metal and about 0.3 mm below the top face.",
        "Right and left side are mirror images.",
    ],
    refs=[
        ("LOW", "right side with its screws"),
        ("HERO", "right side, upper edge and front end"),
        ("L_CH1", "left side, gloss and engraving"),
        ("L_LEFT", "left side"),
        ("S_WOOD", "both boards on their own, light beech"),
        ("M1_SIDE", "straight side view of the first R2"),
    ],
    build=[
        "Board with r 2.5 on the four outer edges, about 0.5 on the inner ones.",
        "Four counterbores with a through hole.",
        "Stained beech shader: flecks along y, end grain on the two short faces.",
        "Leave the engraving out (brand zone).",
    ],
    unknown=["inner face"],
)
P.spare(
    "wood_side",
    "P-HL9M11-5002-200B-00",
    SPIC + "P-HL9M11-5002-200B-00.jpg",
    SPARES + "wood-panel-for-r2-and-r4/",
    "both wooden sides on their own (light beech of the first R2 and R4)",
    of="R2 and R4 (first version)",
)


def knob(id, name, number, dia, skirt, foot_z, high, ridge, low, rho, disc, sunk, src, slug, shows, over_skirt=False):
    """skirt = [lower edge, upper edge, bevel end] of the flange, foot_z = where the fluted body starts, high = upper face; all above the plate"""
    r = dia / 2
    slope_ = ridge[1] - ridge[0]
    solids = [
        dict(
            rz=[
                [0, skirt[0]],
                [r - 0.1, skirt[0]],
                [r, skirt[0] + 0.1],
                [r - 0.07, skirt[1]],
                [r - 0.45, skirt[2]],
                [ridge[1] - 0.3, foot_z],
                [0, foot_z],
            ]
        ),
        dict(xy=fluted(ridge[1], low + 0.1, rho), h=round((high - foot_z) / 2 + 0.6, 2), at=[0, 0, round(foot_z - 0.6, 2)]),
        dict(
            xy=fluted(round(ridge[1] - slope_ * 0.6, 3), low, rho),
            h=round((high - foot_z) / 2, 2),
            at=[0, 0, round((high + foot_z) / 2, 2)],
            round=0.5,
        ),
        dict(cyl=[2 * disc + 0.4, sunk + 1], at=[0, 0, round(high - sunk, 2)], cut=True),
        dict(cyl=[2 * disc, 0.4], at=[0, 0, round(high - sunk - 0.4 + 0.03, 2)], colour="#c9c7c4", metal=True),
        dict(
            box=[1.0, round(ridge[1] - disc - 0.1, 2), 0.3],
            at=[0, round(-(disc + ridge[1] + 0.1) / 2, 2), round(high - 0.27, 2)],
            colour=WHITE,
        ),
        dict(box=[1.0, 0.6, round(high - foot_z - 0.2, 2)], at=[0, round(-(ridge[1] - 0.24), 2), round(foot_z, 2)], colour=WHITE),
        dict(cyl=[6.0, round(skirt[0] + 1.0, 2)], at=[0, 0, 0], colour="#8d9094", metal=True),
    ]
    if over_skirt:
        solids.append(dict(box=[1.0, 0.6, round(skirt[1] - skirt[0], 2)], at=[0, round(-(r - 0.27), 2), skirt[0]], colour=WHITE))
    P.part(
        id,
        name,
        "knob",
        dict(
            dia=drw(dia, "D_TOP", "skirt", 0.15),
            h=drw(
                high,
                "D_FRONT+D_REAR",
                "upper face above the plate; on the photos the pushed-on knobs stand between 0.3 lower and 1.0 lower than drawn",
                0.7,
            ),
            top_dia=drw(2 * disc, "D_TOP", "aluminium disc", 0.2),
        ),
        look=dict(type="knob", style="knob_pointer fluted", cap_color="#c9c7c4", body_color=BLACK, ribs=7),
        dims=dict(
            body_dia=drw(2 * ridge[1], "D_TOP", "over the ridges, at the foot", 0.2),
            body_dia_top=drw(2 * ridge[0], "D_TOP", "over the ridges, below the rounded upper edge", 0.2),
            flute_bottom_r=drw(low, "D_TOP", "from the axis to the bottom of a flute, at the top", 0.2),
            flute_r=drw(rho, "D_TOP", "round of a flute, fitted on the drawn outline", 0.4),
            skirt_low=drw(skirt[0], "D_FRONT+D_REAR", "lower edge of the skirt above the plate", 0.2),
            skirt_up=drw(skirt[1], "D_FRONT+D_REAR", "end of the straight side of the skirt", 0.2),
            skirt_bevel=drw(skirt[2], "D_FRONT+D_REAR", "end of the bevel of the skirt", 0.2),
            disc_below_rim=ph(sunk, "L_FILTER+L_CH1", "the disc lies a little lower than the black rim", 0.2),
            pointer_w=drw(1.0, "D_TOP", "white line", 0.15),
            opening_dia=est(8.0, "hole for the shaft and its nut, hidden under the skirt", 2),
        ),
        profile=dict(kind="solids", solids=solids, base="face of the top plate", c="drw", src="D_TOP+D_FRONT+D_REAR", tol=0.25),
        material="hard plastic with a spun aluminium disc",
        colour=BLACK,
        finish="black, half gloss with a very fine grain on the sides (the large knob is high gloss); disc bright aluminium with fine turned rings",
        detail=[
            "7 ridges and 7 round flutes, 51.4 degrees apart; the flutes end in small round pockets on the skirt.",
            "A white line runs from the disc over one ridge and down its side"
            + (" and over the skirt." if over_skirt else "; it stops at the skirt."),
            "No set screw: the knob is pushed on a knurled 6 mm shaft.",
        ],
        motion=dict(kind="rotate", axis="z", range_deg=drw(300, "D_TOP", "from the first to the last printed mark", 3)),
        mount="pushed on a knurled 6 mm shaft (18 teeth)",
        refs=[
            (src, "the piece on its own"),
            ("D_TOP", "outline from above"),
            ("L_FILTER", "in place, close up"),
            ("L_CH1", "in place, close up"),
            ("TOP", "from above"),
            ("FRONT", "side outline"),
        ],
        build=[
            "Turn the skirt.",
            "Pull the fluted outline up, a little narrower at the top, and round its upper edges by 0.5 mm.",
            "Sink the disc into the top and give it a circular brushed normal map.",
            "Lay the white line into the ridge and over the rim.",
        ],
    )
    if number:
        P.spare(id, number, SPIC + number + "-A.jpg", SPARES + slug + "/", shows)


SK = (2.0, 4.77, 5.19)
knob(
    "knob_large",
    "Large knob (CHANNEL volume, FILTER frequency)",
    "P-HL9M20-6022-0077-03",
    32.0,
    SK,
    5.7,
    17.84,
    (13.68, 13.97),
    12.1,
    5.8,
    11.2,
    0.35,
    "S_VOL",
    "volume-and-filter-frequency-knob-for-r2-and-r4",
    "volume and filter frequency knob",
    True,
)
knob("knob_eq", "EQ knob (HIGH, MID, LOW)", None, 25.0, SK, 5.7, 17.83, (11.18, 11.49), 9.6, 3.8, 8.7, 0.35, "S_KNOB", "", "")
P.spare(
    "knob_eq",
    "P-HL9M20-6022-0077-02",
    SPIC + "P-HL9M20-6022-0077-01-A.jpg",
    SPARES + "eq-knob-for-r2-and-r4/",
    "EQ knob; the shop shows the picture of the sister knob -01",
)
knob(
    "knob_medium",
    "Medium knob (MASTER, BOOTH, CUE MIX, CUE LEVEL, RESONANCE)",
    "P-HL9M20-6022-0077-01",
    20.0,
    SK,
    5.7,
    17.83,
    (8.68, 8.98),
    7.1,
    4.7,
    6.45,
    0.35,
    "S_KNOB",
    "master-channel-knob-for-r2-and-r4",
    "master, booth and cue knob",
)
knob(
    "knob_gain",
    "Small knob (GAIN)",
    "P-HL9M20-6022-0077-00",
    15.84,
    (0.3, 2.82, 3.24),
    3.7,
    15.95,
    (6.6, 6.91),
    5.53,
    3.4,
    4.4,
    0.35,
    "S_GAIN",
    "gain-knob-for-r2-and-r4",
    "gain knob",
)

P.part(
    "mic_knob",
    "Microphone VOLUME knob",
    "knob",
    dict(
        dia=ph(9.7, "FRONT+D_FRONT", "at the foot; the drawing gives 9.7", 0.4),
        h=ph(7.8, "HERO+LOW", "end in front of the wall, from two solved cameras; the drawing says 5.9", 0.7),
        protrude=ph(7.8, "HERO+LOW", "end in front of the wall, from two solved cameras; the drawing says 5.9", 0.7),
        top_dia=ph(8.2, "FRONT+S_MICKNOB", "flat end", 0.4),
    ),
    look=dict(type="knob", style="knurled pointer", cap_color="#151517", body_color="#151517", ribs=12),
    dims=dict(
        groove_w=ph(0.7, "S_MICKNOB", "narrow grooves", 0.2),
        pointer_w=ph(1.0, "FRONT", "white line on the end, wider toward the edge", 0.3),
        length=ph(
            11.7,
            "S_MICKNOB",
            "whole knob, from its width on the picture of the spare; the rest stands in the hole of the wall",
            1.0,
        ),
        hole_dia=est(10.7, "the knob passes through the wall with a narrow dark gap", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, -3.5], [4.85, -3.5], [4.85, -0.5], [4.6, 7.3], [4.1, 7.8], [0, 7.8]]),
            *[
                dict(
                    cyl=[0.8, 9],
                    at=[
                        round(4.85 * math.sin(math.radians(15 + 30 * k)), 3),
                        round(-4.85 * math.cos(math.radians(15 + 30 * k)), 3),
                        -0.3,
                    ],
                    cut=True,
                )
                for k in range(12)
            ],
            dict(xy=[[-0.25, -1.0], [0.25, -1.0], [0.65, -4.2], [-0.65, -4.2]], h=0.05, at=[0, 0, 7.78], turn=210, colour=WHITE),
        ],
        base="front wall",
        c="photo",
        src="S_MICKNOB+FRONT+HERO+LOW",
        tol=0.5,
    ),
    material="soft-touch plastic (est)",
    colour="#151517",
    finish="satin black, narrow grooves that stop above the foot; white line on the end",
    detail=["12 narrow grooves (count read from the visible half of the spare part)."],
    motion=dict(kind="rotate", axis="y", range_deg=est(300, "usual range of a small potentiometer", 15)),
    mount="pushed on a knurled 6 mm shaft (est)",
    refs=[("S_MICKNOB", "the piece on its own"), ("FRONT", "straight on"), ("LOW", "from the right"), ("HERO", "from above")],
    build=[
        "Turn the slightly conical body.",
        "Cut the grooves from the end down to 3 mm above the wall side.",
        "Print the white line on the end.",
    ],
    unknown=["how far the white line runs down the side"],
)
P.spare(
    "mic_knob",
    "P-HL9M20-6002-2087-00",
    SPIC + "P-HL9M20-6002-2087-00.jpg",
    SPARES + "mic-volume-knob-front-panel-for-r2-and-r4/",
    "microphone volume knob",
)
P.part(
    "push_cap",
    "Push cap (PHONO / LINE, CUE, SPLIT, FILTER, FILTER MODE)",
    "button",
    dict(
        dia=drw(7.0, "D_FRONT+D_TOP", None, 0.15),
        h=drw(4.67, "D_FRONT", "above the plate, not pressed; FILTER MODE on the front photo gives 4.5", 0.3),
    ),
    look=dict(type="button", style="round cap", cap_color="#1a1a1d"),
    dims=dict(
        top_dia=drw(6.15, "D_FRONT", "flat end inside the rounded edge", 0.2),
        h_pressed=ph(2.2, "FRONT+HERO", "locked position: lit FILTER and CUE keys", 0.4),
        opening_dia=drw(7.5, "D_TOP", "hole in the plate", 0.15),
    ),
    profile=dict(
        kind="turned",
        rz=[[0, -1.5], [3.5, -1.5], [3.5, 4.17], [3.44, 4.37], [3.3, 4.54], [3.075, 4.67], [0, 4.67]],
        base="face of the top plate",
        c="drw",
        src="D_FRONT",
        tol=0.3,
    ),
    material="plastic",
    colour="#1a1a1d",
    finish="satin black, very fine grain",
    motion=dict(kind="press", axis="z", travel_mm=ph(2.4, "FRONT+HERO", "locks in the lower position", 0.5)),
    mount="pushed on the post of the switch",
    refs=[
        ("S_CAP", "the cap on its own"),
        ("L_FILTER", "in place, close up"),
        ("L_CH1", "in place, close up"),
        ("TOP", "from above"),
    ],
    build=["Turn the outline."],
)
P.spare(
    "push_cap",
    "P-HL9M21-6750-2007-00",
    SPIC + "P-HL9M21-6750-2007-00.jpg",
    SPARES + "push-button-cap-for-r2-and-r4/",
    "push button cap",
)


def led(id, name, off, light, ref, shows):
    P.part(
        id,
        name,
        "led",
        dict(dia=drw(3.0, "D_TOP", "in a hole of 3.2", 0.15), h=ph(2.1, "HERO+LOW", "top of the dome above the plate", 0.6)),
        look=dict(type="led", light=light),
        dims=dict(opening_dia=drw(3.2, "D_TOP", "hole in the plate", 0.1)),
        profile=dict(
            kind="turned",
            rz=[
                [0, -2.5],
                [1.5, -2.5],
                [1.5, 0.6],
                [1.44, 1.0],
                [1.28, 1.38],
                [1.04, 1.68],
                [0.73, 1.91],
                [0.38, 2.05],
                [0, 2.1],
            ],
            base="face of the top plate",
            c="photo",
            src="HERO+LOW",
            tol=0.4,
        ),
        material="tinted epoxy",
        colour=off,
        finish="gloss dome",
        detail=["Lit: the whole dome glows, its colour lies as a soft halo on the plate."],
        light=dict(colour=light, where="whole dome", off=f"tinted {off}"),
        standard="led_3mm",
        refs=[(ref, shows), ("TOP", "from above"), ("HERO", "in place")],
        build=["Turn the cylinder with its half-ball end.", "Glow inside when lit."],
    )


led("led_blue", "Blue LED, 3 mm", "#27557a", "#2f49ff", "L_FILTER", "HIGH PASS light off beside the lit LOW PASS light")
led("led_yellow", "Yellow LED, 3 mm", "#b8881a", "#ffc926", "L_FILTER", "CUE lights, lit")
led("led_red", "Red LED, 3 mm", "#7a1115", "#ff2a24", "L_CH1", "PEAK light")
led("led_green", "Green LED, 3 mm", "#5f8f35", "#a5ea1e", "L_CH1", "power light, lit")
P.part(
    "meter_lens",
    "Meter lens",
    "lens",
    dict(
        w=drw(4.4, "D_TOP", None, 0.15),
        d=drw(55.4, "D_TOP", None, 0.2),
        h=drw(0.2, "D_FRONT", "raised edge above the plate in the drawing", 0.2),
    ),
    look=dict(type="lens"),
    dims=dict(
        corner_r=drw(0.5, "D_TOP", None, 0.2),
        opening_w=drw(4.3, "D_TOP", None, 0.2),
        opening_d=drw(55.3, "D_TOP", None, 0.2),
        window_w=ph(1.7, "TOP+L_CH1", "clear strip over the segments", 0.3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[4.4, 55.4, 1.4], at=[0, 0, -1.25], r=0.5, alpha=0.45),
            dict(box=[4.2, 55.2, 0.3], at=[0, 0, -1.7], colour="#19181a"),
        ],
        base="face of the top plate",
        c="drw",
        src="D_TOP",
        tol=0.3,
    ),
    material="clear smoked plastic over a black segment block",
    colour="#2b2a2c",
    finish="gloss; looks dark grey and a little milky beside the segments",
    refs=[
        ("L_CH1", "both meters lit, close up"),
        ("TOP", "from above"),
        ("L_MID", "close up"),
        ("D_TOP", "outline and segments"),
    ],
    build=["Set the bar flush into its slot.", "Twelve segments shine through a strip 1.6 mm wide."],
    unknown=["depth of the segments below the lens"],
)


def segment(id, name, off, light):
    P.part(
        id,
        name,
        "light",
        dict(
            w=drw(1.5, "D_TOP", None, 0.15),
            d=drw(4.0, "D_TOP", None, 0.15),
            h=est(0.25, "printed so that it shows through the lens", 0.2),
        ),
        look=dict(type="led", light=light),
        profile=dict(kind="solids", solids=[dict(box=[1.5, 4.0, 0.25])], base="face of the lens", c="drw", src="D_TOP", tol=0.2),
        material="light window",
        colour=off,
        finish="even glow, 0.3 mm dark gap to the next segment",
        light=dict(colour=light, where="whole bar", off=off),
        refs=[("TOP", "all twelve lit"), ("L_CH1", "lit up to 0"), ("D_TOP", "places")],
        build=["Flat glowing bar below the lens."],
    )


segment("seg_red", "Meter segment, red (+18, +12)", "#6b5550", "#ff3b30")
segment("seg_amber", "Meter segment, amber (+9, +6, +3)", "#6b5d4a", "#ffab2e")
segment("seg_yellow", "Meter segment, yellow-green (0 to -25)", "#5f6040", "#e2f03a")

P.part(
    "combo_socket",
    "Combo microphone socket (XLR and 6.3 mm)",
    "socket",
    dict(
        dia=ph(21.9, "FRONT", "outer ring", 0.4),
        protrude=drw(2.2, "D_FRONT", "ring in front of the wall", 0.6),
        h=drw(2.2, "D_FRONT", "ring in front of the wall", 0.6),
        recess=est(9, "usual depth", 1.5),
    ),
    look=dict(type="socket", style="combo_xlr"),
    dims=dict(
        insert_dia=ph(15.7, "FRONT", "round insert with the openings", 0.3),
        ring_in_dia=ph(19.6, "FRONT", "inner edge of the ring", 0.4),
        jack_hole_dia=ph(6.4, "FRONT", "middle of the three-lobed opening", 0.3),
        notch_w=ph(11.0, "FRONT", "gap of the ring at the top, where other versions carry a latch", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[19.8, 0.4], at=[0, 0, -1.4], colour=HOLE),
            dict(rz=[[9.8, -1.5], [10.95, -1.5], [10.95, 1.8], [10.6, 2.2], [9.9, 2.2], [9.8, 2.0], [9.8, -1.5]]),
            dict(box=[11.0, 4.0, 4.0], at=[0, -10.4, 0.6], cut=True),
            dict(cyl=[15.7, 3.0], at=[0, 0, -1.4], colour="#29292c"),
            dict(cyl=[6.4, 0.1], at=[0, 0, 1.57], colour="#000000"),
            *[dict(cyl=[3.0, 0.1], at=[a, b, 1.57], colour="#000000") for a, b in ((-3.9, 0), (3.9, 0), (0, 3.9))],
        ],
        base="front wall",
        c="photo",
        src="FRONT+LOW",
        tol=0.5,
    ),
    material="black plastic",
    colour="#1b1b1e",
    finish="fine grain, satin",
    detail=[
        "Three-lobed opening: a 6.4 mm hole for a jack plug with contact holes left, right and below.",
        "This unit has no PUSH latch, although the manual draws one; the ring is open at the top over 11 mm.",
    ],
    refs=[("FRONT", "straight on"), ("LOW", "from the right"), ("L_LEFT", "from the left"), ("D_FRONT", "place and screws")],
    build=[
        "Turn the ring and cut its gap.",
        "Set the round insert 0.7 mm behind the ring and sink the three-lobed opening 9 mm or more.",
    ],
    standard="combo_xlr_jack",
)
P.part(
    "xlr_male",
    "XLR output socket",
    "socket",
    dict(
        dia=ph(21.6, "REAR+D_REAR", "black ring behind the wall", 0.4),
        protrude=drw(5.6, "D_TOP", "ring behind the wall", 0.6),
        h=drw(5.6, "D_TOP", "ring behind the wall", 0.6),
    ),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        mouth_dia=ph(16.6, "REAR", "inner edge of the ring", 0.3),
        pin_dia=ph(1.65, "REAR", "bright pin ends", 0.3),
        pins_from_centre=drw(3.9, "D_REAR", None, 0.2),
        depth=est(12, "usual depth of a male XLR", 1.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[8.3, -3.0], [10.8, -3.0], [10.8, 5.0], [10.2, 5.6], [8.6, 5.6], [8.3, 5.3], [8.3, -3.0]]),
            dict(cyl=[16.7, 0.4], at=[0, 0, -3.0], colour=HOLE),
            dict(box=[2.4, 0.8, 6.0], at=[5.9, -5.9, -0.6], turn=45, colour="#1b1b1e"),
            *[dict(cyl=[2.3, 6.2], at=[a, b, -2.8], colour="#c9b98c", metal=True) for a, b in ((-3.9, 0), (3.9, 0), (0, 3.85))],
        ],
        base="rear wall",
        c="photo",
        src="REAR+D_REAR+D_TOP",
        tol=0.5,
    ),
    material="black plastic, bright pins",
    colour="#232327",
    finish="fine grain, satin",
    detail=[
        "Two pins side by side, the third below them.",
        "A small coding rib at the upper right of the mouth.",
        "Two flat bites in the ring leave room for the screws at the upper left and lower right.",
    ],
    refs=[
        ("REAR", "four sockets straight on"),
        ("L_REAR", "from above"),
        ("D_REAR", "places and screws"),
        ("D_TOP", "how far it stands out"),
    ],
    build=["Turn the ring.", "Sink the mouth 12 mm and stand three pins in it.", "Add the rib and the two bites."],
    standard="xlr_male_pcb_neutrik_b",
)


def rca(id, name, colour):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(8.15, "REAR", "metal barrel", 0.2),
            protrude=ph(7.0, "L_REAR+TOP+D_TOP", "end of the barrel behind the wall: drawing 6.6, two cameras 5.9 and 7.1", 0.8),
            h=ph(7.0, "L_REAR+TOP+D_TOP", "end of the barrel behind the wall", 0.8),
        ),
        look=dict(type="socket", style=id),
        dims=dict(
            base_dia=drw(10.5, "D_REAR", "black collar on the wall", 0.3),
            base_h=drw(1.5, "D_TOP", None, 0.3),
            insulator_dia=ph(6.1, "REAR", None, 0.2),
            hole_dia=drw(3.5, "D_REAR", None, 0.2),
        ),
        profile=dict(
            kind="solids",
            solids=[
                dict(cyl=[6.1, 0.4], at=[0, 0, 6.65], colour=colour),
                dict(cyl=[8.15, 7.0], colour=NICKEL, metal=True, bevel=0.3),
                dict(cyl=[10.5, 1.5], colour="#141416", bevel=0.3),
                dict(cyl=[3.5, 0.1], at=[0, 0, 7.0], colour="#050505"),
            ],
            base="rear wall",
            c="photo",
            src="REAR+D_REAR",
            tol=0.6,
        ),
        material="nickel-plated metal, plastic insert, black plastic collar",
        colour=colour,
        finish="bright nickel, matt insert",
        refs=[("REAR", "straight on"), ("L_REAR", "from above"), ("D_REAR", "diameters"), ("D_TOP", "side outline")],
        build=["Turn the barrel on its black collar.", "Set the coloured insert into the mouth and bore the hole."],
        standard="rca_jack_pcb_2x2_switchcraft_pjras2x2s01",
    )


rca("rca_red", "RCA socket, red (right)", "#d8402a")
rca("rca_white", "RCA socket, white (left)", "#e9e6e0")
P.part(
    "socket_screw",
    "Screw beside an XLR, RCA or combo socket",
    "screw",
    dict(dia=ph(4.9, "REAR", "head; drawn 5.2", 0.3), h=drw(2.0, "D_TOP", "head height", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [2.45, 0], [2.45, 0.9], [2.1, 1.6], [1.3, 2.0], [0, 2.0]]), *CROSS(2.9, 0.75, 1.1, 2.0)],
        base="wall",
        c="photo",
        src="REAR+D_TOP",
        tol=0.4,
    ),
    material="steel",
    colour=SCREW,
    finish="black, half gloss",
    refs=[("REAR", "twelve of them, cross recess"), ("FRONT", "beside the combo socket"), ("L_REAR", "from above")],
    build=["Turn the pan head and cut the cross recess."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "case_screw",
    "Countersunk screw of the case (top, front and rear)",
    "screw",
    dict(
        dia=drw(5.6, "D_TOP+D_REAR", "head", 0.2),
        h=drw(0.3, "D_FRONT", "about level with the sheet, 0.25 to 0.45 in the drawing", 0.3),
    ),
    look=dict(type="screw"),
    dims=dict(countersink_dia=ph(5.9, "FRONT+TOP", "dark ring round the head", 0.3)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[5.9, 0.05], colour="#050506"),
            dict(rz=[[0, -0.8], [2.0, -0.8], [2.8, 0.05], [2.7, 0.25], [2.2, 0.3], [0, 0.3]]),
            *CROSS(2.9, 0.75, 1.0, 0.3),
        ],
        base="face of the sheet",
        c="drw",
        src="D_TOP+D_FRONT",
        tol=0.3,
    ),
    material="steel",
    colour=SCREW,
    finish="black, half gloss",
    refs=[
        ("TOP", "all six of the top"),
        ("FRONT", "six on the front wall"),
        ("REAR", "three on the rear wall"),
        ("L_CH1", "close up between the wood and the MID knob"),
    ],
    build=["Turn the flat head and cut the cross recess."],
    standard="screw_countersunk_phillips_iso7046",
)
P.part(
    "wood_screw",
    "Screw of a wooden side",
    "screw",
    dict(dia=ph(7.6, "HERO+LOW", "head", 0.5), h=est(2.2, "pan head of this width", 0.6)),
    look=dict(type="screw"),
    profile=dict(
        kind="solids",
        solids=[dict(rz=[[0, 0], [3.8, 0], [3.8, 0.9], [3.3, 1.7], [2.0, 2.2], [0, 2.2]]), *CROSS(4.2, 1.0, 1.3, 2.2)],
        base="floor of the counterbore",
        c="photo",
        src="LOW",
        tol=0.6,
    ),
    material="steel",
    colour=SCREW,
    finish="black, half gloss",
    refs=[
        ("LOW", "all four of the right side"),
        ("HERO", "all four of the right side from above"),
        ("S_WOOD", "the empty holes"),
    ],
    build=["Pan head with a cross recess, sunk into the wood."],
    standard="screw_pan_phillips_iso7045",
)
P.part(
    "ground_post",
    "Ground terminal",
    "terminal",
    dict(
        dia=ph(7.9, "REAR+D_REAR", "knurled head", 0.3),
        protrude=ph(7.8, "TOP+L_REAR+D_TOP", "end behind the wall: drawing 7.0, two cameras 7.8 and 8.6", 0.8),
        h=ph(7.8, "TOP+L_REAR+D_TOP", "end behind the wall: drawing 7.0, two cameras 7.8 and 8.6", 0.8),
    ),
    look=dict(type="terminal", style="ground"),
    dims=dict(neck_dia=drw(7.0, "D_TOP", "plain neck", 0.4), neck_h=drw(2.0, "D_TOP", None, 0.4)),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[7.0, 2.1]),
            dict(xy=teeth(3.95, 3.7, 36), h=5.4, at=[0, 0, 2.0]),
            dict(rz=[[0, 7.3], [3.7, 7.3], [3.5, 7.65], [3.2, 7.8], [0, 7.8]]),
        ],
        base="rear wall",
        c="drw",
        src="D_TOP+D_REAR",
        tol=0.4,
    ),
    material="brass",
    colour="#b48a3e",
    finish="brass, fine straight knurl, turned rings on the end",
    refs=[("REAR", "straight on"), ("L_REAR", "from above"), ("D_REAR", "teeth"), ("D_TOP", "side outline")],
    build=["Turn the head and give it its fine teeth."],
    unknown=["number of teeth (36 est)"],
)
P.part(
    "line_switch",
    "Phono / line push switch",
    "button",
    dict(
        w=ph(6.4, "REAR", None, 0.2),
        hgt=ph(6.2, "REAR", None, 0.2),
        protrude=ph(4.5, "TOP+L_REAR", "cap behind the wall, from two cameras", 0.8),
        h=ph(4.5, "TOP+L_REAR", "cap behind the wall, from two cameras", 0.8),
    ),
    look=dict(type="switch", style="push"),
    dims=dict(hole_w=ph(7.0, "REAR", "dark gap round the cap", 0.4), hole_h=ph(6.8, "REAR", None, 0.4)),
    profile=dict(
        kind="solids",
        solids=[dict(box=[7.0, 6.8, 0.04], colour=HOLE), dict(box=[6.4, 6.2, 4.5], r=0.3, bevel=0.3)],
        base="rear wall",
        c="photo",
        src="REAR",
        tol=0.5,
    ),
    material="plastic",
    colour="#d3d0cd",
    finish="light grey-white, satin",
    motion=dict(kind="press", axis="y", travel_mm=est(2, "usual stroke of a locking push switch", 0.8)),
    refs=[("REAR", "straight on"), ("L_REAR", "from above"), ("D_REAR", "opening")],
    build=["Square cap in a slightly larger hole."],
)
P.part(
    "power_button",
    "Power button",
    "switch",
    dict(
        dia=ph(22.7, "REAR", "ring; the drawing shows a smaller one, 19.0", 0.3),
        protrude=drw(6.0, "D_TOP", "dome of the button behind the wall", 0.8),
        h=drw(6.0, "D_TOP", "dome of the button behind the wall", 0.8),
    ),
    look=dict(type="switch", style="push round"),
    dims=dict(
        button_dia=ph(16.9, "REAR+TOP", "gloss button inside the ring; drawn 12.9", 0.4), ring_h=drw(2.0, "D_TOP", None, 0.4)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[0, 0], [11.35, 0], [11.35, 0.8], [9.3, 2.0], [8.7, 2.0], [0, 2.0]]),
            dict(rz=[[0, 1.0], [8.45, 1.0], [8.45, 4.4], [7.9, 4.9], [5.6, 5.5], [2.8, 5.9], [0, 6.0]], colour="#060607"),
        ],
        base="rear wall",
        c="drw",
        src="D_TOP+REAR",
        tol=0.5,
    ),
    material="black plastic",
    colour="#2b2c31",
    finish="ring satin black-grey, button high gloss black",
    motion=dict(kind="press", axis="y", travel_mm=est(2.5, "usual stroke of a locking push switch", 1)),
    refs=[("REAR", "straight on"), ("L_REAR", "from above"), ("D_REAR", "diameters"), ("D_TOP", "side outline")],
    build=["Turn the sloping ring.", "Set the domed gloss button into it."],
)
P.part(
    "dc_socket",
    "DC input, mini XLR with three pins",
    "socket",
    dict(
        dia=ph(11.9, "REAR+D_REAR", "metal ring", 0.3),
        protrude=ph(3.0, "L_REAR", "ring behind the wall", 1.5),
        h=ph(3.0, "L_REAR", "ring behind the wall", 1.5),
    ),
    look=dict(type="socket", style="mini_xlr"),
    dims=dict(
        mouth_dia=drw(8.5, "D_REAR", None, 0.3),
        pin_dia=drw(1.1, "D_REAR", None, 0.2),
        depth=est(8, "usual depth of a mini XLR", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [5.95, 0], [5.95, 0.6], [5.0, 0.9], [5.0, 2.8], [4.8, 3.0], [4.3, 3.0], [4.25, 0.4], [0, 0.4]],
                colour="#a9a9a6",
                metal=True,
            ),
            dict(cyl=[8.5, 0.1], at=[0, 0, 0.38], colour=HOLE),
            *[
                dict(cyl=[1.1, 2.0], at=[a, b, 0.4], colour="#c79f55", metal=True)
                for a, b in ((-1.6, -0.6), (1.6, -0.6), (0, 2.2))
            ],
        ],
        base="rear wall",
        c="photo",
        src="REAR+D_REAR",
        tol=0.6,
    ),
    material="nickel-plated metal, brass-coloured pins",
    colour="#a9a9a6",
    finish="bright nickel, black inside",
    refs=[("REAR", "straight on"), ("L_REAR", "from above"), ("D_REAR", "diameters and pins")],
    build=[
        "Turn the ring with its flange.",
        "Sink the mouth 8 mm; stand two pins side by side and one below, coding notch at the top.",
    ],
    standard="mini_xlr_3_male_panel",
)


def jack(id, name, dia, hole, high, inner, style, std):
    P.part(
        id,
        name,
        "socket",
        dict(
            dia=ph(dia, "FRONT+D_FRONT", None, 0.3),
            protrude=drw(high, "D_FRONT", "ring in front of the wall", 0.4),
            h=drw(high, "D_FRONT", "ring in front of the wall", 0.4),
        ),
        look=dict(type="socket", style=style),
        dims=dict(hole_dia=drw(hole, "D_FRONT", None, 0.2), step_dia=ph(inner, "FRONT", "inner edge of the bright ring", 0.3)),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=[
                        [0, -1.05],
                        [dia / 2, -1.05],
                        [dia / 2, high - 0.25],
                        [dia / 2 - 0.25, high],
                        [inner / 2, high],
                        [hole / 2, high - 0.35],
                        [hole / 2, -1.0],
                        [0, -1.0],
                    ]
                ),
                dict(cyl=[hole + 0.05, 0.1], at=[0, 0, -1.0], colour="#040404"),
                dict(
                    rz=[
                        [hole / 2 - 0.02, -0.95],
                        [hole / 2 + 0.01, -0.95],
                        [hole / 2 + 0.01, round(high - 0.45, 2)],
                        [hole / 2 - 0.02, round(high - 0.45, 2)],
                        [hole / 2 - 0.02, -0.95],
                    ],
                    colour="#1a1918",
                ),
            ],
            base="front wall",
            c="photo",
            src="FRONT+D_FRONT",
            tol=0.4,
        ),
        material="nickel-plated metal",
        colour="#b9b5ab",
        finish="bright nickel ring, dark inside",
        refs=[("FRONT", "straight on"), ("LOW", "from the right"), ("HERO", "from above"), ("D_FRONT", "diameters")],
        build=["Turn the smooth ring; there is no nut.", "Bore the hole."],
        standard=std,
    )


jack("jack_63", "Headphone socket 6.3 mm", 9.5, 6.4, 0.95, 7.6, "jack_6_35", "jack_6_35_pcb")
jack("jack_35", "Headphone socket 3.5 mm", 6.6, 3.6, 0.75, 5.0, "jack_3_5", "jack_3_5_pcb")
P.part(
    "power_supply",
    "External power supply with its cable and locking plug",
    "other",
    dict(
        w=est(80, "size not published, only shown on a picture without a scale", 25),
        d=est(50, "as the width", 20),
        h=est(35, "as the width", 15),
    ),
    look=dict(type="other"),
    material="black plastic",
    colour="#17171a",
    finish="satin",
    refs=[("S_PSU", "the supply on its own"), ("PAGE", "power data")],
    build=["A loose piece in the box; model it only when it is wanted in the scene."],
    unknown=["size", "length of the cable"],
)
P.spare(
    "power_supply",
    "P-HL9S90-0022-A102-00",
    SPIC + "P-HL9S90-0022-A102-00.jpg",
    SPARES + "power-supply-for-r2-and-r4-us/",
    "power supply, US version",
    of="R2 and R4 (first version)",
)

# ---- 4. places -------------------------------------------------------------------------------------------------------------------
P.place("case", "body", w / 2, OY + md / 2, 0)
P.place("top_cover", "cover", w / 2, OY + md / 2, round(h - SHEET, 2), parent="body")
P.place("bottom_tray", "bottom_tray", w / 2, OY + md / 2, foot, parent="body")
WZ = round(foot + WOOD_Z + WOOD_H / 2, 2)
P.place("wood_side", "wood_right", w - wt, d / 2, ph(WZ, "FRONT+REAR", "middle of the board", 0.5), parent="body", face="right")
P.place(
    "wood_side", "wood_left", wt, d / 2, ph(WZ, "FRONT+REAR", "middle of the board", 0.5), parent="body", face="left", mirror=True
)
for side, x in (("right", w - 3.0), ("left", 3.0)):
    for n, (y, z) in enumerate(WS, 1):
        P.place(
            "wood_screw",
            f"wood_screw_{side}_{n}",
            x,
            ph(y, "HERO+LOW", None, 0.6),
            ph(round(foot + WOOD_Z + z, 2), "HERO+LOW", None, 0.5),
            parent=f"wood_{side}",
            face=side,
        )
for n, x, y in (("rear_left", 20, 20), ("rear_right", 170, 20), ("front_left", 20, 280), ("front_right", 170, 280)):
    P.place(
        "foot",
        f"foot_{n}",
        drw(x + wt, "D_REAR", None, 0.4),
        ph(
            y + OY,
            "FRONT+REAR",
            "20.5 behind the front wall on the low photo (solved camera), 20 before the rear wall by how much smaller the feet look",
            3,
        ),
        0,
        parent="body",
    )

EQ_SCALE = dict(dots=8, centre_mark=False, r_mm=15.47, dot_mm=1.47)
RING = dict(dots=11, centre_mark=False, r_mm=12.38, dot_mm=1.47)
for i, x in enumerate((34.4, 154.4), 1):
    ch = f"channel_{i}"
    P.put(
        "knob_gain",
        f"{ch}.gain",
        xy(x, 72.83),
        ch,
        f"GAIN, channel {i}",
        label="GAIN",
        scale=dict(dots=8, centre_mark=False, r_mm=9.79, dot_mm=1.47),
    )
    for band, y in (("high", 111.83), ("mid", 147.83), ("low", 183.83)):
        P.put("knob_eq", f"{ch}.{band}", xy(x, y), ch, f"{band.upper()}, channel {i}", label=band.upper(), scale=EQ_SCALE)
    P.put(
        "knob_large",
        f"{ch}.volume",
        xy(x, 244.83),
        ch,
        f"Volume, channel {i}",
        label=f"CHANNEL {i}",
        scale=dict(dots=11, centre_mark=False, r_mm=19.74, dot_mm=1.47),
    )
    P.put("push_cap", f"{ch}.input", xy(x + 7, 50.83), ch, f"Input switch, channel {i}")
    P.put("led_blue", f"{ch}.input_led", xy(x + 7.5, 40.83), ch, f"PHONO / LINE light, channel {i}")
    P.put("led_red", f"{ch}.peak_led", xy(x + 7.5, 91.83), ch, f"PEAK light, channel {i}", label="PEAK")
    P.put("push_cap", f"{ch}.cue", xy(x + 7, 215.83), ch, f"CUE, channel {i}", label="CUE")
    P.put("led_yellow", f"{ch}.cue_led", xy(x + 7.5, 205.83), ch, f"CUE light, channel {i}")
    P.put("push_cap", f"{ch}.filter", xy(x + 7, 279.83), ch, f"FILTER on, channel {i}", label="FILTER")
    P.put("led_blue", f"{ch}.filter_led", xy(x + 7.5, 269.83), ch, f"FILTER light, channel {i}")
P.put("knob_medium", "master.level", xy(94.4, 43.83), "master", "MASTER level", label="MASTER", scale=RING)
P.put("knob_medium", "master.booth", xy(94.4, 79.83), "master", "BOOTH level", label="BOOTH", scale=RING)
P.put("led_green", "power_led", xy(101.9, 63.83), "master", "Power light")
P.put(
    "knob_medium",
    "cue.mix",
    xy(94.4, 131.33),
    "cue",
    "CUE MIX",
    label="CUE MIX",
    scale=dict(dots=9, centre_mark=False, r_mm=12.38, dot_mm=1.47),
)
P.put("knob_medium", "cue.level", xy(94.4, 167.33), "cue", "CUE LEVEL", label="CUE LEVEL", scale=RING)
P.put("push_cap", "cue.split", xy(101.4, 110.33), "cue", "Headphone SPLIT", label="SPLIT")
P.put("led_yellow", "cue.split_led", xy(101.9, 100.33), "cue", "SPLIT light")
P.put("knob_medium", "filter.resonance", xy(94.4, 204.83), "filter", "Filter RESONANCE", label="RESONANCE", scale=RING)
P.put("knob_large", "filter.frequency", xy(94.4, 244.83), "filter", "Filter frequency")
P.put("push_cap", "filter.mode", xy(101.4, 279.83), "filter", "FILTER MODE", label="FILTER MODE")
P.put("led_blue", "filter.low_pass_led", xy(101.9, 269.83), "filter", "LOW PASS light", label="LOW PASS")
P.put("led_blue", "filter.high_pass_led", xy(101.9, 289.83), "filter", "HIGH PASS light", label="HIGH PASS")
METER = ["+18", "+12", "+9", "+6", "+3", "0", "-3", "-6", "-11", "-16", "-21", "-25"]
for side, x in (("left", 64.4), ("right", 124.4)):
    P.place("meter_lens", f"meter_{side}_lens", *xy(x, 68.33), h, parent="cover", face="top")
    for k, text in enumerate(METER):
        P.put(
            "seg_red" if k < 2 else "seg_amber" if k < 5 else "seg_yellow",
            f"meter_{side}.{k + 1:02d}",
            xy(x, 44.68 + 4.3 * k),
            f"meter_{side}",
            f"Meter {side}, {text}",
            label=text,
        )
for n, (x, y) in enumerate(((5, 10.7), (5, 150), (5, 289.3), (185, 10.7), (185, 150), (185, 289.3)), 1):
    P.place("case_screw", f"top_screw_{n}", *xy(x, y), h, parent="cover", face="top")

P.put("combo_socket", "front.mic", fz(*COMBO_AT), "front", "Microphone input", face="front", label="MIC")
P.put("mic_knob", "front.mic_volume", fz(*MICKNOB_AT), "front", "Microphone VOLUME", face="front", label="VOLUME")
P.put("jack_63", "front.phones_63", fz(*JACK63_AT), "front", "Headphones 6.3 mm", face="front", label="PHONES")
P.put("jack_35", "front.phones_35", fz(*JACK35_AT), "front", "Headphones 3.5 mm", face="front", label="PHONES")


def on_wall(part, id, x, z, face, src, tol=0.3):
    P.place(
        part,
        id,
        photo(round(x + wt, 2), src, None, tol),
        OY + md if face == "front" else OY,
        photo(round(foot + z, 2), src, "above the desk", tol + 0.1),
        parent="body",
        face=face,
    )


for n, (x, z) in enumerate(FRONT_SCREWS, 1):
    on_wall("case_screw", f"front_screw_{n}", x, z, "front", "FRONT")
for n, (x, z) in enumerate(((15.0, 37.4), (34.95, 17.6)), 1):
    on_wall("socket_screw", f"front_mic_screw_{n}", x, z, "front", "FRONT")
for n, (x, z) in enumerate(REAR_SCREWS, 1):
    on_wall("case_screw", f"rear_screw_{n}", x, z, "rear", "REAR")
for n, x in XLR_X.items():
    out, s_ = n.split("_")
    P.put(
        "xlr_male",
        f"rear.{n}_xlr",
        rz(x, XLR_Z),
        "rear",
        f"BALANCED {out.upper()} OUTPUTS {s_.upper()}, XLR",
        face="rear",
        label=f"BALANCED {out.upper()} OUTPUTS",
    )
    on_wall("socket_screw", f"rear_{n}_screw_1", x + 9.9, XLR_Z + 9.9, "rear", "REAR")
    on_wall("socket_screw", f"rear_{n}_screw_2", x - 9.9, XLR_Z - 9.9, "rear", "REAR")
for id, (x, label) in RCA_X.items():
    P.put("rca_white", f"rear.{id}_l", rz(x, WHITE_Z), "rear", f"{id.replace('_', ' ')} L, RCA", face="rear", label=label)
    P.put("rca_red", f"rear.{id}_r", rz(x, RED_Z), "rear", f"{id.replace('_', ' ')} R, RCA", face="rear", label=label)
for n, x in enumerate((45.24, 73.24, 87.24, 115.24), 1):
    on_wall("socket_screw", f"rear_rca_screw_{n}", x, RCA_SCREW_Z, "rear", "REAR")
for ch in (1, 2):
    P.put("ground_post", f"rear.ground_{ch}", rz(*POST_AT[ch - 1]), "rear", f"Ground, channel {ch}", face="rear", label="GND")
    P.put(
        "line_switch",
        f"rear.phono_line_{ch}",
        rz(*LINE_AT[ch - 1]),
        "rear",
        f"Phono / line switch, channel {ch}",
        face="rear",
        label="LINE",
    )
P.put("power_button", "rear.power", rz(*POWER_AT), "rear", "Power", face="rear")
P.put("dc_socket", "rear.dc_in", rz(*DC_AT), "rear", "DC IN", face="rear", label="DC IN")
P.place("power_supply", "power_supply", 400, 100, 0, shown=False)

# ---- 5. printing -----------------------------------------------------------------------------------------------------------------
INK = "#e6e9ee"


def place(face, x, y):
    return [round(x + wt, 2), round(y + OY, 2)] if face == "top" else [round(x + wt, 2), round(foot + y, 2)]


def words(face, src, rows, color=INK):
    """rows of (text, x0, x1, low, high) in the metal case's own coordinates"""
    for text, x0, x1, a, b in rows:
        P.text(text, [*place(face, x0, a), *place(face, x1, b)], src, face=face, color=color)


def lines(face, src, width, *runs, color=INK):
    for run in runs:
        pts = [place(face, x, y) for x, y in run]
        a, b = [p[0] for p in pts], [p[1] for p in pts]
        P.print("printed_line", [min(a), min(b), max(a), max(b)], src, face=face, points=pts, line_mm=width, color=color)


def ring(x, y, r, angles, dia=1.47):
    pts = [place("top", x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a))) for a in angles]
    P.print(
        "printed_dots", [*place("top", x - r, y - r), *place("top", x + r, y + r)], "D_TOP", points=pts, dot_mm=dia, color=INK
    )


def crescent(x, y, a0, a1, r_in, r_out, n=48):
    """ring piece whose inner and outer radius run from the first to the second value; round end at a0"""
    turn = [a0 + (a1 - a0) * k / n for k in range(n + 1)]
    mix = lambda p, k: p[0] + (p[1] - p[0]) * k / n
    at = lambda a, r: place("top", x + r * math.sin(math.radians(a)), y - r * math.cos(math.radians(a)))
    mid, half = (r_in[0] + r_out[0]) / 2, (r_out[0] - r_in[0]) / 2
    back = -1 if a1 > a0 else 1
    cap = []
    for k in range(1, 8):
        t = math.pi * k / 8
        cap.append(at(a0 + back * math.degrees(half * math.sin(t) / mid), mid - half * math.cos(t)))
    return (
        [at(a, mix(r_out, k)) for k, a in enumerate(turn)]
        + [at(a, mix(r_in, k)) for k, a in reversed(list(enumerate(turn)))]
        + cap
    )


ALL11, EIGHT = [-150 + 30 * k for k in range(11)], [-120, -90, -60, -30, 30, 60, 90, 120]
for x in (34.4, 154.4):
    ring(x, 72.83, 9.79, EIGHT)
    for y in (111.83, 147.83, 183.83):
        ring(x, y, 15.47, EIGHT)
        words(
            "top",
            "D_TOP",
            [
                ("0", x - 0.65, x + 0.66, y - 16.24, y - 14.72),
                ("-∞", x - 10.49, x - 6.98, y + 12.5, y + 14.31),
                ("+9", x + 7.0, x + 9.78, y + 12.54, y + 14.31),
            ],
        )
    ring(x, 244.83, 19.74, ALL11)
    words(
        "top",
        "D_TOP",
        [
            ("0", x - 0.68, x + 0.66, 62.16, 63.93),
            ("-12", x - 7.15, x - 4.5, 80.27, 82.04),
            ("+12", x + 4.09, x + 7.32, 80.27, 82.04),
        ],
    )
for y in (43.83, 79.83, 167.33, 204.83):
    ring(94.4, y, 12.38, ALL11)
ring(94.4, 131.33, 12.38, ALL11[1:-1])
for dx in (0, 120):
    words(
        "top",
        "D_TOP",
        [
            ("• PHONO / LINE", 14.14 + dx, 31.35 + dx, 48.67, 50.51),
            ("LINE", 15.83 + dx, 20.5 + dx, 52.93, 54.71),
            ("PEAK", 46.88 + dx, 52.75 + dx, 91.01, 92.79),
            ("GAIN", 30.95 + dx, 37.83 + dx, 83.65, 85.92),
            ("HIGH", 31.12 + dx, 37.67 + dx, 127.53, 129.8),
            ("MID", 31.8 + dx, 36.98 + dx, 163.37, 165.64),
            ("LOW", 31.25 + dx, 37.57 + dx, 199.22, 201.61),
            ("CUE", 29.06 + dx, 34.38 + dx, 214.87, 217.14),
            ("FILTER", 25.08 + dx, 34.3 + dx, 278.9, 281.16),
        ],
    )
    lines(
        "top",
        "D_TOP",
        0.35,
        [
            (14.0 + dx, 51.85),
            (32.0 + dx, 51.85),
            (32.45 + dx, 51.75),
            (32.8 + dx, 51.4),
            (32.9 + dx, 50.95),
            (32.9 + dx, 42.3),
            (33.0 + dx, 41.8),
            (33.35 + dx, 41.45),
            (33.8 + dx, 41.35),
            (37.8 + dx, 41.35),
        ],
    )
words(
    "top",
    "D_TOP",
    [
        ("CHANNEL 1", 26.88, 41.97, 263.4, 265.67),
        ("CHANNEL 2", 146.32, 162.45, 263.4, 265.67),
        ("MASTER", 88.33, 100.54, 57.11, 59.38),
        ("BOOTH", 89.42, 99.43, 92.89, 95.28),
        ("SPLIT", 88.2, 94.19, 109.37, 111.15),
        ("CUE", 84.7, 88.88, 141.12, 142.9),
        ("MSTR", 99.89, 106.21, 141.12, 142.9),
        ("CUE MIX", 88.73, 100.16, 143.99, 146.26),
        ("CUE LEVEL", 86.71, 102.23, 180.11, 182.38),
        ("RESONANCE", 85.56, 103.31, 218.13, 220.53),
        ("LP", 87.62, 90.21, 262.93, 264.71),
        ("HP", 98.41, 101.32, 262.93, 264.71),
        ("FILTER MODE", 75.38, 94.2, 278.83, 281.23),
        ("LOW PASS", 108.37, 120.03, 268.94, 270.78),
        ("HIGH PASS", 108.37, 120.23, 288.86, 290.64),
        ("R2", 138.35, 149.15, 288.35, 295.22),
        ("MARK2", 151.0, 170.2, 291.55, 294.25),
    ],
)
lines("top", "D_TOP", 0.35, [(150.95, 290.59), (170.28, 290.59)], [(150.95, 295.22), (170.28, 295.22)])
for k, text in enumerate(METER):
    y = 44.55 + 4.327 * k
    half = 1.62 if len(text) == 3 else 1.32 if text[0] == "+" else 0.95 if len(text) == 2 else 0.7
    words("top", "D_TOP", [(text, c - half, c + half, y - 0.88, y + 0.88) for c in (71.4, 117.6)])
lines(
    "top",
    "D_TOP",
    0.35,
    [(57.26, 31.01), (57.26, 283.7)],
    [(131.69, 31.01), (131.69, 283.7)],
    [(60.81, 97.25), (128.0, 97.25)],
    [(60.81, 186.86), (128.0, 186.86)],
)
lines(
    "top",
    "D_TOP",
    0.3,
    [(94.47, 269.96), (87.03, 269.96), (86.5, 270.1), (86.17, 270.45), (86.03, 270.96), (86.03, 275.81)],
    [(94.47, 289.92), (87.03, 289.92), (86.5, 289.78), (86.17, 289.43), (86.03, 288.92), (86.03, 284.07)],
)
R_ = 22.6
P.print(
    "printed_icon",
    [*place("top", 94.4 - R_, 244.83 - R_), *place("top", 94.4 + R_, 244.83 + R_)],
    "D_TOP",
    icon="filled sickle of the filter scale, wide at LP",
    outline=crescent(94.4, 244.83, 206, 472, (19.25, 19.3), (22.0, 19.5)),
    color=INK,
)
P.print(
    "printed_icon",
    [*place("top", 94.4 - R_, 244.83 - R_), *place("top", 94.4 + R_, 244.83 + R_)],
    "D_TOP",
    icon="outlined sickle of the filter scale, wide at HP",
    outline=crescent(94.4, 244.83, 154, -104, (19.2, 21.95), (22.2, 22.2)),
    line_mm=0.2,
    color=INK,
)
P.print(
    "printed_line",
    [*place("top", 33.1, 80.7), *place("top", 35.8, 81.6)],
    "TOP",
    points=[place("top", 33.2, 81.2), place("top", 35.7, 81.2)],
    line_mm=0.8,
    color="#7d7f84",
)
P.print(
    "printed_line",
    [*place("top", 153.1, 80.7), *place("top", 155.8, 81.6)],
    "TOP",
    points=[place("top", 153.2, 81.2), place("top", 155.7, 81.2)],
    line_mm=0.8,
    color="#7d7f84",
)


def power_sign(face, src, x, y, r, line, up):
    """open ring with a bar; up = -1 where y grows downward"""
    pts = [
        place(face, x + r * math.sin(math.radians(a)), y + up * r * math.cos(math.radians(a)))
        for a in [25 + 310 * k / 30 for k in range(31)]
    ]
    P.print(
        "printed_path",
        [*place(face, x - r, y - r), *place(face, x + r, y + r)],
        src,
        face=face,
        points=pts,
        line_mm=line,
        color=INK,
    )
    lines(face, src, line, [(x, y + up * r * 0.35), (x, y + up * r * 1.25)])


power_sign("top", "D_TOP", 108.96, 63.9, 1.72, 0.35, -1)
P.brand([*place("top", 72.61, 9.21), *place("top", 115.95, 21.57)], "D_TOP", "maker's word mark, white")

# front
words("front", "FRONT", [("VOLUME", 42.7, 55.2, 31.2, 33.7), ("PHONES", 147.3, 159.2, 31.0, 33.5)])
P.print(
    "printed_frame",
    [*place("front", 7.4, 11.2), *place("front", 67.9, 48.6)],
    "FRONT",
    face="front",
    line_mm=0.35,
    corner_r=1.0,
    color=INK,
)
P.print("printed_box", [*place("front", 7.4, 43.3), *place("front", 67.9, 48.6)], "FRONT", face="front", color=INK)
words("front", "FRONT", [("MIC", 34.4, 40.6, 44.4, 47.1)], color="#0f0f11")

# rear
words(
    "rear",
    "REAR",
    [
        ("CHANNEL 1 INPUTS", 27.3, 51.0, 74.6, 76.75),
        ("UNBALANCED OUTPUTS", 64.7, 95.0, 74.55, 76.7),
        ("CHANNEL 2 INPUTS", 108.1, 132.6, 74.55, 76.7),
        ("PHONO/LINE", 30.2, 44.8, 68.85, 71.05),
        ("LINE", 49.2, 54.1, 68.85, 71.05),
        ("BOOTH", 61.85, 69.95, 68.85, 71.05),
        ("REC", 77.7, 82.1, 68.85, 71.05),
        ("MASTER", 88.8, 98.6, 68.85, 71.05),
        ("LINE", 105.3, 110.2, 68.85, 71.05),
        ("PHONO/LINE", 114.25, 128.8, 68.8, 71.0),
        ("LINE", 22.2, 27.1, 59.45, 61.6),
        ("LINE", 132.2, 137.1, 59.4, 61.55),
        ("GND", 11.4, 16.3, 49.9, 52.0),
        ("GND", 143.4, 148.3, 49.75, 51.9),
        ("RED = RIGHT", 6.2, 18.4, 62.75, 64.45),
        ("WHITE = LEFT", 5.1, 18.4, 60.2, 61.85),
        ("R", 22.9, 25.2, 33.5, 36.1),
        ("L", 53.3, 55.1, 33.5, 36.1),
        ("R", 83.05, 85.35, 33.5, 36.1),
        ("L", 113.4, 115.2, 33.5, 36.1),
        ("BALANCED BOOTH OUTPUTS", 22.1, 55.1, 8.55, 10.75),
        ("BALANCED MASTER OUTPUTS", 102.8, 137.5, 8.5, 10.7),
        ("DC IN", 162.8, 171.7, 6.9, 10.05),
        ("R2", 169.2, 179.2, 56.0, 62.3),
        ("MARK2", 150.3, 167.5, 56.85, 59.5),
    ],
)
lines("rear", "REAR", 0.35, [(150.2, 60.2), (167.6, 60.2)], [(150.2, 55.95), (167.6, 55.95)])
cor = lambda x, y, r, a0, a1: [tuple(p) for p in arc(x, y, r, a0, a1, 6)]
P.print(
    "printed_frame",
    [*place("rear", 58.7, 38.95), *place("rear", 101.05, 73.45)],
    "REAR",
    face="rear",
    line_mm=0.3,
    corner_r=1.8,
    color=INK,
)
lines(
    "rear",
    "REAR",
    0.3,
    [(58.6, 73.4), *cor(21.6, 71.55, 1.85, 90, 180), (19.75, 41.1)],
    [(101.0, 73.4), *cor(138.15, 71.55, 1.85, 90, 0), (140.0, 41.1)],
    [(58.6, 39.1), *cor(21.6, 37.25, 1.85, 90, 180), *cor(21.6, 8.0, 1.85, 180, 270), (78.3, 6.15)],
    [(101.0, 39.1), *cor(138.1, 37.25, 1.85, 90, 0), *cor(138.1, 8.0, 1.85, 0, -90), (98.0, 6.15)],
    [(92.1, 6.15), (81.4, 6.15)],
    [(79.8, 7.7), (79.8, 37.5)],
    [(29.05, 69.95), *cor(25.55, 68.85, 1.1, 90, 180), (24.45, 63.0)],
    [(130.25, 69.9), *cor(133.7, 68.8, 1.1, 90, 0), (134.8, 62.95)],
)
for x in (13.95, 145.9):
    lines(
        "rear",
        "REAR",
        0.35,
        [(x, 32.9), (x, 36.1)],
        [(x - 2.75, 32.8), (x + 2.75, 32.8)],
        [(x - 2.15, 31.95), (x + 2.15, 31.95)],
        [(x - 1.7, 31.05), (x + 1.7, 31.05)],
    )
power_sign("rear", "REAR", 184.0, 42.2, 2.75, 0.75, 1)
P.brand([*place("rear", 142.8, 64.8), *place("rear", 186.5, 77.4)], "REAR", "maker's word mark, white", face="rear")
for side in ("left", "right"):
    P.brand([87.0, 28.0, 215.5, 65.0], "LOW", "maker's word mark, engraved into the wood", face=side)

# ---- 6. proof and words ----------------------------------------------------------------------------------------------------------
P.check("width of the metal case on the photo from above, scale from its printing", 190.0, 190, "D_TOP", 0.6)
P.check("height of the case, mean of the front and the rear photo", 80.65, 81.0, "D_REAR", 1.0)
P.check("height over all: feet 6.0 + case 80.7 + channel knob 17.84", 104.54, 106, "PAGE", 2.0)
P.check("depth over all: ground terminal 7.8 + case 300 + microphone knob 7.8", 315.6, 320, "PAGE", 2.0)
P.flat_file("TOP", "work/flat.json", "layout over the maker's straight top photo")
P.camera_file("HERO", "work/cam-01b.json", note="92 marks: 87 printed scale dots, five marks of the front wall")
P.camera_file("L_REAR", "work/cam-08b.json", note="83 marks: 62 printed scale dots, 21 marks of the rear wall and the top")
P.camera_file("LOW", "work/cam-03.json", note="18 marks read by hand on the front wall, the right side and the lights")
P.gaps = [
    "In the Blender overlay on the maker's oblique photo everything lies on the picture except the rear right corner: metal edge about 1 mm and wood about 1 to 1.5 mm farther out than on the photo. The top photo confirms the 302.6 length, so it was kept; not explained.",
    "Three links of the bonedo test have no view and no description because the pictures could not be opened.",
    "Underside: no picture anywhere (maker's page and spare shop, shops, the bonedo test, used offers, picture search). Foot y (3 mm tolerance), foot fixing, screws of the bottom tray and vents are estimates or left out.",
    "Inside: no picture anywhere. Bottom tray, power supply, sheet thickness, openings of the rear and front wall and everything behind the panels are estimates; circuit boards are not described.",
    "Width: the maker writes 219 mm, three straight photos scaled on the drawing give 212.8. The packet keeps 212.8; the difference is not explained. Depth 315.6 against 320 and height 104.5 against 106 lie within 2 %.",
    "Knob heights come from the drawing in the manual; photos with a solved camera read 16.4 to 18 mm where the drawing gives 17.5, so the tolerance is 0.7.",
    "On the photographed unit the white print of the top is turned about 0.17 degrees against holes and lights (0.5 mm to the right at the front, 0.2 to the left at the rear). The packet keeps the drawn, straight places.",
    "The drawing in the manual is wrong for the rear wall (sockets and words sit about 2.15 mm higher on the unit, more printed frames) and partly for the front wall and the power button; there the straight photos are used.",
    "The maker's Mark2 pictures are studio photos and labelled real=no. Pictures of the first R2 are used as relatives only: its wooden sides are light and have two screws each instead of four.",
    "The link to the manual on the maker's page carries a random key and was not opened; the same manual was taken from recordcase.de. Three bonedo pictures and one zZounds sheet refused the download; only their links are kept.",
    "The word marks on the top and in the wood are not drawn (blank zones); depth of the engraving about 1 mm by eye.",
]
P.brief = dict(
    summary="Small black steel two-channel rotary mixer between two dark lacquered wooden sides, 14 fluted knobs with spun aluminium discs, two flush bar meters, filter section in the middle and a full rear panel.",
    start_from="Headliner R4 Mark2 uses the same knobs, caps, sockets and wooden sides; the first R2 has the same case with light beech.",
    new_shapes=[
        "fluted knob with skirt and sunk aluminium disc in four sizes",
        "flush 12-segment meter bar",
        "engraved wooden side with sunk screws",
        "round domed power button in a sloping ring",
    ],
)
P.play = [
    "PHONO / LINE push caps choose the input of a channel.",
    "FILTER push caps send a channel through the middle filter; FILTER MODE changes low pass and high pass.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
