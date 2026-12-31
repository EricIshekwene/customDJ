"""Reloop Flux (6 x 6 USB-C DVS audio interface) packet.
     /home/user/envs/measure/bin/python tools/packet.py            (from the packet folder)
Frame: x from the left end, y from the rear edge toward the player, z above the desk. It is the frame of the maker's own drawing
(manual p.3, 160 x 120 x 34 mm). The player sees the INPUTS panel (front); OUTPUTS, USB-A and USB-C are at the rear.
Photos were measured through ten solved cameras (tools/cameras.py: test marks 0.02 to 0.05 mm off)."""

import json, math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *

ID = "reloop-flux"
RAW = os.environ.get("RAW", f"/home/user/raw/{ID}")
P = Packet(ID, raw=RAW, kit=KIT)

# ---- 1. SOURCES ------------------------------------------------------------------------------------------------------------------
IM = "manual/245389_Reloop_IM.pdf"
P.source("TOP_D", IM, page=3, title="Manual p.3: top view (vector drawing)", tag="drw", tol=0.15)
P.source("FRONT_D", IM, page=3, title="Manual p.3: front view (vector drawing)", tag="drw", tol=0.15)
P.source("REAR_D", IM, page=3, title="Manual p.3: rear view (vector drawing)", tag="drw", tol=0.15)
P.source("FUNC", IM, page=4, title="Manual p.4: functions, numbered")
P.source("LINEPHONO", IM, page=5, title="Manual p.5: PHONO / LINE switches and connections")
P.source("SPEC", IM, page=6, title="Manual p.6: specifications")
P.source("HIGHLIGHTS", "manual/Reloop-Flux_Highlights_Overview.pdf", page=1, title="Maker's highlights sheet")
PHOTOS = dict(
    P_TOP=("thomann_18689082.jpg", "Real unit straight from above, lights on"),
    P_GLASS=("thomann_18689091.jpg", "Real unit, close-up of the glass, buttons and lights"),
    P_FRONT=("thomann_18689062.jpg", "Real unit, straight front"),
    P_REAR=("thomann_18689068.jpg", "Real unit, straight rear"),
    P_ENDR=("thomann_18689052.jpg", "Real unit, low view on the front and the right end"),
    P_REARSIDE=("thomann_18689047.jpg", "Real unit, close-up of the rear sockets from the side"),
    P_FRONTUP=("thomann_18689098.jpg", "Real unit, front from above, lights on"),
    P_REARUP=("thomann_18689093.jpg", "Real unit, rear from above, lights on"),
    P_LEFTUP=("thomann_18689069.jpg", "Real unit from the front left, lights on"),
    P_RIGHTUP=("thomann_18689057.jpg", "Real unit from the front, turned to the right, lights on"),
    P_BELOW=("thomann_18689087.jpg", "Real unit straight from below: tray, feet, screws, label"),
    P_BOX=("thomann_18689067.jpg", "Real unit with the four cables of the box"),
    B_TOP=("bonedo_04_Reloop_Flux_Top-68655.jpg", "Review photo: top, lights off"),
    B_IN=("bonedo_05_Reloop_Flux_Inputs-68640.jpg", "Review photo: front panel"),
    B_OUT=("bonedo_06_Reloop_Flux_Outputs-68625.jpg", "Review photo: rear panel"),
    B_BOX=("bonedo_07_Reloop_Flux_Lieferumfang-68646.jpg", "Review photo: everything in the box"),
    B_FRONT=("bonedo_08_Reloop_Flux_Vorn-68634.jpg", "Review photo: front, lights off"),
    B_BELOW=("bonedo_09_Reloop_Flux_Button-68643.jpg", "Review photo: underside"),
    B_LEFT=("bonedo_10_Reloop_Flux_Seite-68637.jpg", "Review photo: left end"),
    B_USE=("bonedo_11_Reloop_Flux_Setup-68658.jpg", "Review photo: unit in use, cable plugged in"),
    DIP_PHOTO=("reloop_02_switches.jpg", "Maker's FAQ: photo of the three DIP switches"),
    BAG=("reloop_246711_Reloop_AB1.jpg", "Maker's photo of the bag: real unit and cables in it, lights off"),
)
for key, (file, title) in PHOTOS.items():
    P.source(key, "photo/" + file, title=title, tag="photo", tol=0.15)
RENDERS = dict(
    R_TOP=("reloop_245389_Reloop_TP.jpg", "Maker's render, straight from above"),
    R_FRONT=("reloop_245389_Reloop_AB7.jpg", "Maker's render, straight front"),
    R_REAR=("reloop_245389_Reloop_AB6.jpg", "Maker's render, straight rear"),
    R_JACKS=("reloop_245389_Reloop_AB5.jpg", "Maker's render, close-up of the rear phono sockets and the edge of the case"),
    R_ANGLE=("reloop_245389_Reloop_PP.jpg", "Maker's render from the front right"),
    R_BACK=("reloop_245389_Reloop_BA.jpg", "Maker's render, rear from above"),
    S_ANGLE=("sera_reloop-flux-hardware-gallery-angle-xl.jpg", "Serato hardware page: render from the front right"),
    S_FRONT=("sera_reloop-flux-hardware-gallery-front-xl.jpg", "Serato hardware page: render, straight front"),
    S_REAR=("sera_reloop-flux-hardware-gallery-back-xl.jpg", "Serato hardware page: render, straight rear"),
    SHOP_ANGLE=("co_reloop-flux-angle.jpg", "Shop picture 1,800 px: render from the front right"),
    CASE_UDG=("energyson_u8496bl-flux.png", "Hard case UDG U8496BL for this unit, open (sold separately)"),
)
for key, (file, title) in RENDERS.items():
    P.source(key, "photo/" + file, title=title, tag="photo", tol=0.4)
T = P.drawing("work/top.json", "TOP_D")
F = P.drawing("work/front.json", "FRONT_D")
R = P.drawing("work/rear.json", "REAR_D")

# ---- 2. BODY ---------------------------------------------------------------------------------------------------------------------
W, D, H = pub(160, "SPEC"), pub(120, "SPEC"), pub(34, "SPEC")
UNDER = drw(3.0, "FRONT_D", "underside of the tray above the desk (drawing 2.97, straight photos 2.9)", 0.2)
FOOT = drw(3.0, "FRONT_D", "height of the feet (drawing 2.97, straight photos 2.9)", 0.2)
SW = photo(
    159.1,
    "P_TOP",
    "outside width of the shell: 159.30, 158.82 and 159.05 on three photos from above, 159.0 in the joint solve, 158.8 on the straight front",
    0.3,
)
SD = photo(119.4, "P_TOP", "depth of the shell, front edge y 119.6 and rear edge y 0.3 in the joint solve of ten photos", 0.2)
TD = photo(120.0, "P_BELOW", "depth of the tray: 119.7 on the photo from below, 120.3 in the joint solve", 0.4)
SHEET = photo(1.5, "P_ENDR", "thickness of the painted sheet at the open edge", 0.15)
LENS_Z = photo(33.09, "P_GLASS", "print face of the glass above the desk, joint solve", 0.1)
FY = photo(110.75, "P_FRONTUP", "outside face of the front panel, joint solve of ten photos", 0.3)
RY = photo(9.32, "P_REARUP", "outside face of the rear panel, joint solve of ten photos", 0.3)
SINK = float(LENS_Z) - 34.0  # print level of the glass against the top face
P.identity = dict(
    brand="Reloop",
    model="Flux",
    maker="Global Distribution GmbH & Co. KG (label on the underside)",
    name_on_unit="FLUX",
    category="audio interface (controller accessory)",  # the studio only knows words with controller, mixer, player ...
    decks=3,
    mixer_channels=0,
    connector="USB-C (computer) and USB-C (power)",
    software="Serato DJ Pro (DVS licence included)",
    year_released=tp(2023, "B_TOP", "reviews of April 2023"),
    status="current",
    colours=["black"],
    order_no="245389",
)
P.body(
    W,
    D,
    H,
    FOOT,
    corner_r=photo(0.4, "P_TOP", "corners seen from above: square-cut sheet, only broken", 0.3),
    published=dict(width_mm=W, depth_mm=D, height_mm=H, weight_kg=pub(0.85, "SPEC")),
    measured=dict(
        shell_width_mm=SW,
        shell_depth_mm=SD,
        tray_depth_mm=TD,
        case_height_without_feet_mm=drw(31.0, "FRONT_D", "31.03 in the drawing, 30.8 on the straight photos", 0.2),
        sheet_thickness_mm=SHEET,
        bend_radius_outside_mm=photo(1.9, "P_FRONT", "top corner seen from the front (drawing 1.87 to 1.97)", 0.2),
        glass_below_top_mm=photo(0.91, "P_GLASS", "print face of the glass", 0.1),
        front_panel_recess_mm=photo(8.85, "P_FRONTUP", "from the front edge of the shell to the front panel", 0.35),
        rear_panel_recess_mm=photo(9.0, "P_REARUP", "from the rear edge of the shell to the rear panel", 0.35),
    ),
    feet=dict(count=4, shape="square, 15.4 x 15.4", centres_mm=[[11.8, 10.1], [147.9, 10.8], [11.5, 109.6], [148.2, 109.9]]),
    engine=dict(
        body_color="#1d1c21",
        face_color="#1e1d22",
        top_color="#201f24",
        legend_color="#e9e9ec",
        top_roughness=0.5,
        top_metalness=0.0,
    ),
)
P.plane(
    "front_panel",
    (0, float(FY), 34.0),
    90,
    (160, 31),
    "P_FRONTUP",
    "front panel, 8.9 mm inside the mouth of the case; u = x, v = 34 - z",
)
P.plane(
    "rear_panel",
    (0, float(RY), 3.0),
    -90,
    (160, 31),
    "P_REARUP",
    "rear panel, 9.0 mm inside the mouth of the case; u = x, v = z - 3 (upward)",
)
P.materials = [
    dict(
        part="shell, tray, front and rear panel",
        material="sheet steel, powder coated (est)",
        finish="satin black, very fine grain",
        color="#201f24",
        src="P_TOP",
    ),
    dict(
        part="top glass",
        material="acrylic or polycarbonate, printed (est)",
        finish="high gloss black",
        color="#0c0e13",
        src="P_GLASS",
    ),
    dict(
        part="phono sockets",
        material="brass, gold plated; red and white plastic",
        finish="polished",
        color="#d9b45b",
        src="P_REARSIDE",
    ),
    dict(part="feet", material="rubber", finish="matt, dusty", color="#3a3a3c", src="P_BELOW"),
]

# ---- helpers ---------------------------------------------------------------------------------------------------------------------
cx, cy = 80.0, 60.0


def ring(r, n=48, x=0.0, y=0.0):
    return [[round(x + r * math.cos(2 * math.pi * i / n), 3), round(y + r * math.sin(2 * math.pi * i / n), 3)] for i in range(n)]


def rounded(w, h, r, x=0.0, y=0.0, n=6):
    """rounded rectangle as an outline, middle at x, y"""
    out = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append([round(x + sx * (w / 2 - r) + r * math.cos(a), 3), round(y + sy * (h / 2 - r) + r * math.sin(a), 3)])
    return out


def arc(x, y, r, a0, a1, n=8):
    return [
        [
            round(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 3),
            round(y + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 3),
        ]
        for i in range(n + 1)
    ]


def inside(p, poly):
    hit = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0:
            hit = not hit
    return hit


def glyphs(drawing, box, eps=0.012):
    """true outlines of the letters inside a box of a drawing; the holes of o, a, p ... are joined to the outside by a thin cut"""
    L = []
    for f in drawing.inside(*box):
        q = [[float(a), float(b)] for a, b in (f.get("pts") or [])]
        if len(q) > 2:
            q = q[:-1] if q[0] == q[-1] else q
            L.append([[round(a, 3), round(b, 3)] for a, b in simplify(q + q[:1], eps)[:-1]])
        elif f["kind"] in ("rrect", "rect"):
            L.append(rounded(f["w"], f["h"], f.get("corner_r") or 0.01, f["x"], f["y"], 4))
    depth = [sum(inside(p[0], q) for q in L if q is not p) for p in L]
    out = []
    for p, k in zip(L, depth):
        if k % 2:
            continue
        for hole, j in zip(L, depth):
            if j == k + 1 and inside(hole[0], p):
                a, b = min(
                    ((a, b) for a in range(len(p)) for b in range(len(hole))), key=lambda t: math.dist(p[t[0]], hole[t[1]])
                )
                p = p[: a + 1] + hole[b:] + hole[: b + 1] + p[a:]
        out.append(p)
    return out


def front_text(word, box, **kw):
    x0, z0, x1, z1 = box
    P.text(word, [x0, z0, x1, z1], "FRONT_D", face="front", on="front_panel", uv=[x0, 34 - z1, x1, 34 - z0], color=WHITE, **kw)


def rear_word(word, box, what=None, **kw):
    """words of the rear panel keep the true outline of their letters (font text would stand on its head on this plane)"""
    x0, z0, x1, z1 = box
    L = glyphs(R, [x0 - 0.15, z0 - 0.15, x1 + 0.15, z1 + 0.15])
    P.print(
        "printed_icon",
        [x0, z0, x1, z1],
        "REAR_D",
        face="rear",
        on="rear_panel",
        uv=[x0, z0 - 3, x1, z1 - 3],
        icon=what or f"word {word}",
        text=word,
        size_mm=round(z1 - z0, 2),
        outlines=L,
        outlines_uv=[[[a, round(b - 3, 3)] for a, b in q] for q in L],
        color=WHITE,
        **kw,
    )


def wall_path(face, points, line=0.35):
    a = [min(p[0] for p in points), min(p[1] for p in points), max(p[0] for p in points), max(p[1] for p in points)]
    turn = (lambda z: round(34 - z, 3)) if face == "front" else (lambda z: round(z - 3, 3))
    P.print(
        "printed_path",
        a,
        "FRONT_D" if face == "front" else "REAR_D",
        face=face,
        on=face + "_panel",
        points=[list(p) for p in points],
        points_uv=[[p[0], turn(p[1])] for p in points],
        line_mm=line,
        color=WHITE,
    )


def wall_brand(face, box, what):
    x0, z0, x1, z1 = box
    uv = [x0, 34 - z1, x1, 34 - z0] if face == "front" else [x0, z0 - 3, x1, z1 - 3]
    P.brand(box, "FRONT_D" if face == "front" else "REAR_D", what, face=face, on=face + "_panel", uv=uv)


WHITE = "#e9e9ec"
BLACK, GLOSS = "#201f24", "#0c0e13"

# ---- 3. CASE PIECES --------------------------------------------------------------------------------------------------------------
sw, sd, t = float(SW) / 2, float(SD), float(SHEET)
HI = 31.0  # underside to top face
RO, RI = 1.9, 0.45  # bend, outside and inside
SHELL = (
    [[-sw, 0]]
    + arc(-sw + RO, HI - RO, RO, 180, 90)
    + arc(sw - RO, HI - RO, RO, 90, 0)
    + [[sw, 0], [sw - t, 0]]
    + arc(sw - t - RI, HI - t - RI, RI, 0, 90, 4)
    + arc(-sw + t + RI, HI - t - RI, RI, 90, 180, 4)
    + [[-sw + t, 0]]
)
SIDE_Y, SIDE_Z = (32.0, 88.5), 9.0
CONE = [[0, -1.7], [1.45, -1.7], [3.15, 0.0], [3.15, 0.2], [0, 0.2]]  # countersink, 0 = outside face
WIN_W, WIN_D = photo(151.0, "P_GLASS", "window of the shell round the glass", 0.2), photo(
    36.1, "P_GLASS", "window of the shell round the glass", 0.2
)
P.part(
    "top_shell",
    "Top shell (top and both ends, one bent sheet)",
    "chassis",
    dict(w=SW, d=SD, h=drw(HI, "FRONT_D", "underside of the ends to the top face", 0.2)),
    dims=dict(
        sheet=SHEET,
        bend_r_outside=photo(1.9, "P_FRONT", "", 0.2),
        window_w=WIN_W,
        window_d=WIN_D,
        window_corner_r=photo(1.1, "P_GLASS", "", 0.3),
        end_screw_recess_dia=photo(6.3, "P_ENDR", "countersink round the end screws", 0.3),
        end_screw_y1=photo(32.0, "P_ENDR", "from the rear", 0.3),
        end_screw_y2=photo(88.5, "P_ENDR", "from the rear", 0.3),
        end_screw_z=photo(9.0, "P_ENDR", "above the desk", 0.3),
        dimple_dia=photo(3.0, "P_ENDR", "shallow round mark at y 66.5, z 9 in both ends", 0.3),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="bent sheet, open at the front, the rear and below",
        c="photo",
        src="P_FRONT",
        tol=0.2,
        base="underside of the ends, 3.0 mm above the desk",
        solids=[
            dict(pts=SHELL, d=sd),
            dict(xy=rounded(float(WIN_W), float(WIN_D), 1.1), h=6, at=[0, 0, HI - 4], cut=True),
            *[dict(rz=CONE, at=[s * sw, y - cy, SIDE_Z - 3], axis=[s, 0, 0], cut=True) for s in (-1, 1) for y in SIDE_Y],
            *[dict(cyl=[3.0, 0.6], at=[s * (sw - 0.3), 66.5 - cy, SIDE_Z - 3], axis=[s, 0, 0], cut=True) for s in (-1, 1)],
        ],
    ),
    material="sheet steel, powder coated (est)",
    colour=BLACK,
    finish="satin black powder coat, very fine grain; edges square-cut and painted",
    detail=[
        "One sheet: the top and both ends, bent down along the left and right edges. The front and rear edges are plain cuts that stand 8.9 and 9 mm over the panels.",
        "Window for the glass in the middle of the top.",
        "Each end: two countersunk screws and one shallow round mark between them.",
    ],
    refs=[
        ("FRONT_D", "outline of the mouth"),
        ("P_FRONT", "sheet edge and bends"),
        ("P_ENDR", "right end with screws"),
        ("B_LEFT", "left end"),
        ("P_TOP", "width, depth, window"),
    ],
    build=[
        "Draw the U outline seen from the front (159.1 x 31, bend radius 1.9 outside) and pull it 119.4 mm along the depth.",
        "Cut the window 151.0 x 36.1 mm, corners 1.1, middle at x 80, y 60.",
        "Countersink four holes in the ends, press the shallow mark, break every cut edge by 0.15 mm.",
        "Satin powder coat with a fine grain bump.",
    ],
    unknown=["metal of the sheet (steel by weight, 0.85 kg in all)", "depth of the round mark in the ends"],
)

# the tray: bottom plate with two ears at the front and rear, side flanges between them
EAR, BEND_IN, FL_OUT, FL_IN = 78.0, 75.7, 77.55, 76.3
SLOTS = [(10, 17), (28, 35), (50, 57.5), (85, 92), (103, 110)]
TYH = float(TD) / 2


def tray_side(s):
    """right edge (s = 1) of the bottom plate from the rear to the front; the left one is its mirror image"""
    e = EAR
    L = [[e - 1.2, -TYH]] + [
        [round(e - 1.2 + 1.2 * math.sin(math.radians(a)), 3), round(-TYH + 1.2 - 1.2 * math.cos(math.radians(a)), 3)]
        for a in (22, 45, 68, 90)
    ]
    for a, b in SLOTS:
        L += [[L[-1][0], a - cy], [BEND_IN, a - cy], [BEND_IN, b - cy], [FL_IN if b < 110 else e, b - cy]]
    L += [
        [round(e - 1.2 + 1.2 * math.cos(math.radians(a)), 3), round(TYH - 1.2 + 1.2 * math.sin(math.radians(a)), 3)]
        for a in (0, 22, 45, 68, 90)
    ]
    return [[s * x, y] for x, y in L]


TRAY = tray_side(1) + tray_side(-1)[::-1]
BENDS = [(17, 28), (35, 50), (57.5, 85), (92, 103)]
L_BEND = (
    [[FL_IN - 0.3, 0]]
    + arc(FL_OUT - 1.5, 1.5, 1.5, -90, 0, 6)
    + [[FL_OUT, 3.2], [FL_IN, 3.2]]
    + [[FL_IN, 1.8], [FL_IN - 0.3, 1.5]]
)
SCREWS_B = [(38, 15), (122, 15), (38, 105), (122, 105)]
PINS = [(80.1, 15.4), (80.2, 104.4)]
TT = 1.5
P.part(
    "tray",
    "Bottom tray",
    "chassis",
    dict(
        w=photo(156.0, "P_BELOW", "over the ears at the front and rear edge", 0.4),
        d=TD,
        h=photo(12.5, "P_ENDR", "up to the top of the side flanges, z 15.5", 0.6),
    ),
    dims=dict(
        sheet=photo(1.5, "P_FRONT", "lower lip of the mouth, painted", 0.15),
        flange_outside_w=photo(155.1, "P_BELOW", "over the side flanges", 0.4),
        flange_sheet=photo(1.25, "P_ENDR", "", 0.25),
        ear_corner_r=photo(1.2, "P_BELOW", "", 0.3),
        slot_reach=photo(75.7, "P_BELOW", "inner end of the slots from the middle line", 0.4),
        screw_hole_dia=photo(6.4, "P_BELOW", "countersink round the bottom screws", 0.3),
        pin_dia=photo(2.7, "P_BELOW", "two pressed marks on the middle line", 0.4),
    ),
    look=dict(type="chassis"),
    profile=dict(
        kind="bent sheet",
        c="photo",
        src="P_BELOW",
        tol=0.4,
        base="underside, 3.0 mm above the desk",
        solids=[
            dict(xy=TRAY, h=TT),
            *[
                dict(rz=[[0, -0.2], [3.2, -0.2], [3.2, 0.0], [1.6, 1.6], [0, 1.6]], at=[x - cx, y - cy, 0], cut=True)
                for x, y in SCREWS_B
            ],
            *[dict(cyl=[2.7, 0.35], at=[x - cx, y - cy, -0.05], cut=True) for x, y in PINS],
            *[dict(pts=[[s * x, z] for x, z in L_BEND], d=b - a, at=[0, (a + b) / 2 - cy, 0]) for s in (1, -1) for a, b in BENDS],
            *[
                dict(side=[[-50, 3.2], [-50, 12.5], [50, 12.5], [50, 3.2]], w=FL_OUT - FL_IN, at=[s * (FL_OUT + FL_IN) / 2, 0, 0])
                for s in (1, -1)
            ],
        ],
    ),
    material="sheet steel, powder coated (est)",
    colour=BLACK,
    finish="satin black powder coat",
    detail=[
        "Flat bottom plate that lies between the two ends of the shell and forms the lower lip of the mouth at the front and the rear.",
        "Between y 10 and 110 the plate is bent up into a side flange on each side; five slots cross each bend. Light falls through the corner slots beside the panels.",
        "Four countersunk screws, two pressed round marks on the middle line, four rubber feet and the white label.",
    ],
    refs=[
        ("P_BELOW", "outline, slots, screws, marks"),
        ("B_BELOW", "second photo of the underside"),
        ("P_FRONT", "lower lip"),
        ("P_ENDR", "lip and side flange"),
    ],
    build=[
        "Cut the plate with its two ears (156 mm wide, y 0 to 10 and 110 to 120) and ten slots.",
        "Bend the side flanges up, radius 1.5 outside, to 12.5 mm above the underside.",
        "Countersink the four screw holes, press the two marks, break the edges.",
    ],
    unknown=["what lies inside the unit: no picture shows it", "exact height of the slots in the side flanges"],
)

# front and rear panel: upright face with a foot bent inward
FT = est(1.2, "sheet of the panels: like the tray, seen only edge-on through the socket holes", 0.4)
PX0, PX1, PZ0, PZ1 = 2.9, 157.2, 5.3, 32.4
PW, PH, PCX, PCZ = PX1 - PX0, PZ1 - PZ0, (PX0 + PX1) / 2, (PZ0 + PZ1) / 2
JACKS_X, JACK_Z = [15, 29, 47, 61, 79, 93], 18.7
HOLE = photo(12.09, "P_ENDR", "round hole in the panel for each phono socket", 0.1)


def panel_outline():
    """x right, y down, middle of the face = 0; three notches at the foot (x 38, 80, 122: the bottom screws and the mark)"""
    a, b, lo, up = PX0 - PCX, PX1 - PCX, PCZ - PZ0, PCZ - PZ1
    L = [[a, up], [b, up], [b, lo]]
    for x in (122, 80, 38):
        L += [[x + 2.3 - PCX, lo], [x + 2.3 - PCX, lo - 1.0], [x - 2.3 - PCX, lo - 1.0], [x - 2.3 - PCX, lo]]
    return L + [[a, lo]]


def mirror(L):
    return [[-x, y] for x, y in L][::-1]


FOOT_IN = est(11.0, "foot of the panel under the tray screws at y 105 and 15; not visible from outside", 2)
DIP_X, DIP_Z = 145.0, 15.7
GND_X, GND_Z = 107.4, 15.33
front_holes = [ring(float(HOLE) / 2, 48, x - PCX, PCZ - JACK_Z) for x in JACKS_X]
front_holes += [rounded(9.6, 10.55, 0.4, DIP_X - PCX, PCZ - DIP_Z)]
P.part(
    "front_panel",
    "Front panel (INPUTS), recessed",
    "panel",
    dict(
        w=photo(PW, "P_ENDR", "left and right end of the panel inside the shell, x 2.9 to 157.2", 0.4),
        d=photo(PH, "P_ENDR", "z 5.3 to the underside of the top", 0.4),
        h=FT,
    ),
    dims=dict(
        jack_hole_dia=HOLE,
        dip_window_w=photo(9.6, "P_ENDR", "window round the DIP switch", 0.2),
        dip_window_h=photo(10.55, "P_ENDR", "window round the DIP switch", 0.2),
        notch_w=photo(4.6, "P_FRONT", "three notches at the lower edge", 0.3),
        notch_h=photo(1.0, "P_FRONT", "", 0.3),
        bent_foot=FOOT_IN,
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="upright sheet with a foot bent inward",
        c="photo",
        src="P_ENDR",
        tol=0.3,
        base="back of the sheet; x right, y down, heights toward the player",
        solids=[
            dict(xy=panel_outline(), holes=front_holes, h=float(FT)),
            dict(box=[PW, 1.2, float(FOOT_IN)], r=0.1, at=[0, PCZ - PZ0 - 0.6, -float(FOOT_IN)]),
        ],
    ),
    material="sheet steel, powder coated (est)",
    colour="#232328",
    finish="satin black, white print",
    detail=["Faces the player. Its face lies 8.9 mm inside the front edge of the shell, under the overhanging top."],
    refs=[
        ("FRONT_D", "holes and print"),
        ("P_FRONT", "straight photo"),
        ("P_ENDR", "depth, holes and lower edge"),
        ("B_IN", "second real unit"),
    ],
    build=[
        "Cut the face 154.3 x 27.1 mm with six holes of 12.1 mm, the DIP window and three notches at the lower edge.",
        "Bend the foot inward at the lower edge.",
        "Print the white words and lines on the face.",
    ],
    unknown=["thickness of the sheet", "depth of the foot inside the unit"],
)
USB_A = [(113.0, 14.7), (113.0, 23.2)]
USB_C = [(131.97, 12.38), (146.95, 12.38)]
rear_holes = [ring(float(HOLE) / 2, 48, x - PCX, PCZ - JACK_Z) for x in JACKS_X]
rear_holes += [rounded(13.4, 6.1, 1.2, x - PCX, PCZ - z) for x, z in USB_A]
rear_holes += [rounded(9.4, 4.08, 1.3, x - PCX, PCZ - z) for x, z in USB_C]
P.part(
    "rear_panel",
    "Rear panel (OUTPUTS, USB), recessed",
    "panel",
    dict(
        w=photo(PW, "P_REARSIDE", "left and right end of the panel inside the shell", 0.4),
        d=photo(PH, "P_REARSIDE", "z 5.3 to the underside of the top", 0.4),
        h=FT,
    ),
    dims=dict(
        jack_hole_dia=HOLE,
        usb_a_window_w=photo(13.4, "P_REARSIDE", "each of the two windows", 0.2),
        usb_a_window_h=photo(6.1, "P_REARSIDE", "each of the two windows", 0.2),
        usb_a_window_r=photo(1.2, "P_REARSIDE", "", 0.2),
        usb_c_window_w=photo(9.4, "P_REARSIDE", "each of the two windows", 0.2),
        usb_c_window_h=photo(4.08, "P_REARSIDE", "each of the two windows", 0.2),
        usb_c_window_r=photo(1.3, "P_REARSIDE", "", 0.4),
        bent_foot=FOOT_IN,
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="upright sheet with a foot bent inward",
        c="photo",
        src="P_REARSIDE",
        tol=0.3,
        base="back of the sheet; x right and y down as you look at the rear, heights toward the viewer",
        solids=[
            dict(xy=mirror(panel_outline()), holes=[mirror(q) for q in rear_holes], h=float(FT)),
            dict(box=[PW, 1.2, float(FOOT_IN)], r=0.1, at=[0, PCZ - PZ0 - 0.6, -float(FOOT_IN)]),
        ],
    ),
    material="sheet steel, powder coated (est)",
    colour="#232328",
    finish="satin black, white print",
    detail=[
        "Its face lies 9 mm inside the rear edge of the shell. The two USB-A and the two USB-C sockets sit behind windows of their own."
    ],
    refs=[
        ("REAR_D", "holes and print"),
        ("P_REAR", "straight photo"),
        ("P_REARSIDE", "depth and windows"),
        ("B_OUT", "second real unit"),
    ],
    build=[
        "Cut the face 154.3 x 27.1 mm with six holes of 12.1 mm, two windows 13.4 x 6.1 mm, two windows 9.4 x 4.1 mm and three notches at the lower edge.",
        "Bend the foot inward at the lower edge.",
        "Print the white words, lines and the two frames on the face.",
    ],
    unknown=["thickness of the sheet", "depth of the foot inside the unit"],
)

# the glass with two holes
LX, LY = photo(80.0, "P_GLASS", "middle of the glass", 0.2), photo(60.0, "P_GLASS", "middle of the glass", 0.2)
BUTTONS = [(37.0, 60.0), (69.0, 60.0)]
P.part(
    "top_glass",
    "Black glass with the printed signs",
    "lens",
    dict(
        w=drw(T["F23"].w, "TOP_D", "F23", 0.2),
        d=drw(T["F23"].h, "TOP_D", "F23", 0.2),
        h=est(2.0, "usual printed acrylic of this size; its edge is hidden in the window", 0.7),
    ),
    dims=dict(
        corner_r=drw(1.0, "TOP_D", "F23", 0.2),
        button_hole_dia=photo(18.5, "P_GLASS", "two round holes", 0.15),
        below_top_face=photo(0.91, "P_GLASS", "printed face against the top of the shell", 0.1),
    ),
    look=dict(type="label"),
    profile=dict(
        kind="flat glass with two holes",
        c="photo",
        src="P_GLASS",
        tol=0.2,
        base="its underside, z 31.09",
        solids=[
            dict(
                xy=rounded(float(T["F23"].w), float(T["F23"].h), 1.0),
                holes=[ring(9.25, 64, x - cx, y - cy) for x, y in BUTTONS],
                h=2.0,
            )
        ],
    ),
    material="acrylic or polycarbonate, printed from behind (est)",
    colour=GLOSS,
    finish="high gloss black, mirrors the room; white print, light windows for 12 green, 2 long blue and 3 small blue signs",
    detail=[
        "Lies 0.9 mm below the top face in the window of the shell, with a dark gap of 0.15 to 0.2 mm all round.",
        "Lights off: the windows are pale grey squares; lights on: green for signal, blue for THRU, HUB, PD and USB / DC.",
    ],
    refs=[
        ("TOP_D", "outline and print"),
        ("P_GLASS", "close-up, lights on"),
        ("B_TOP", "lights off"),
        ("R_TOP", "maker's render"),
    ],
    build=[
        "Cut 150.7 x 35.7 mm, corners 1.0, with two holes of 18.5 mm at x 37 and 69.",
        "Set it 0.9 mm below the top face.",
        "Print the white signs, leave the light windows open, put lights behind them.",
    ],
    unknown=["thickness", "whether it is acrylic or polycarbonate"],
)

# THRU buttons: fixed ring with a funnel, small round key at its bottom
RING = [
    [5.65, 0.0],
    [9.15, 0.0],
    [9.15, 2.85],
    [9.0, 3.0],
    [8.1, 3.05],
    [7.85, 3.1],
    [7.65, 2.95],
    [7.1, 2.35],
    [6.4, 1.8],
    [5.65, 1.5],
    [5.65, 0.0],
]
P.part(
    "thru_ring",
    "Funnel ring of the THRU button",
    "ring",
    dict(
        dia=drw(T["F24"].dia, "TOP_D", "F24", 0.15),
        h=photo(3.1, "P_GLASS", "visible part: rim at z 33.5 down to the funnel's foot at z 31.9; the rest hidden", 0.5),
    ),
    dims=dict(
        rim_inner_dia=drw(T["F22"].dia, "TOP_D", "F22", 0.15),
        funnel_top_dia=photo(15.6, "P_GLASS", "", 0.2),
        hole_dia=drw(T["F42"].dia, "TOP_D", "F42", 0.15),
        rim_above_glass=photo(0.4, "P_GLASS", "", 0.15),
    ),
    look=dict(type="label"),
    profile=dict(kind="revolve", rz=RING, base="z 30.4, hidden", c="photo", src="P_GLASS", tol=0.25),
    material="plastic (est)",
    colour="#262530",
    finish="flat rim with a fine grain, funnel inside glossy",
    detail=["Fixed. The finger presses the small key at the bottom of the funnel."],
    refs=[("TOP_D", "circles"), ("P_GLASS", "close-up"), ("B_TOP", "lights off"), ("P_LEFTUP", "depth from the side")],
    build=["Revolve the outline.", "Fine grain on the flat rim, gloss in the funnel."],
    unknown=["shape below the glass"],
)
KEY_TOP = photo(31.65, "P_GLASS", "top of the key above the desk, two solved photos", 0.2)
P.part(
    "thru_key",
    "THRU key",
    "button",
    dict(dia=photo(9.6, "P_GLASS", "", 0.2), h=est(2.5, "only its top shows inside the funnel", 1)),
    dims=dict(top_below_glass=photo(1.44, "P_GLASS", "", 0.2)),
    look=dict(type="button", style="round", cap_color="#27262c"),
    material="plastic (est)",
    colour="#27262c",
    finish="matt black, flat top",
    motion=dict(kind="press", axis="z", travel_mm=est(0.4, "tact switch below a small key", 0.3)),
    detail=["Dark gap of 0.85 mm between the key and the funnel."],
    refs=[("P_GLASS", "close-up"), ("TOP_D", "place"), ("B_TOP", "lights off"), ("FUNC", "function")],
    build=["Cylinder 9.6 mm with an edge radius of 0.25 mm.", "Set it 1.44 mm below the glass."],
    unknown=["height of the key inside the unit"],
)

# light windows in the glass
LED = dict(corner_r=0.05)
GREEN, BLUE = "#31e23b", "#2f7dff"
P.part(
    "led_green",
    "Signal light, green",
    "led",
    dict(
        w=drw(2.5, "TOP_D", "12 squares", 0.1),
        d=drw(2.5, "TOP_D", "12 squares", 0.1),
        h=est(0.05, "window in the print of the glass, flush", 0.05),
    ),
    dims=LED,
    look=dict(type="led", color=GREEN),
    light=dict(colour=GREEN, where="whole square, nearly white in the middle", off="#8d9096"),
    material="clear window in the print, LED behind it",
    colour="#8d9096",
    finish="glossy, part of the glass",
    refs=[("TOP_D", "places"), ("P_GLASS", "lit"), ("B_TOP", "not lit"), ("FUNC", "meaning")],
    build=["Square of 2.5 mm in the plane of the glass; glow green when there is a signal."],
)
P.part(
    "led_blue",
    "Status light, blue",
    "led",
    dict(
        w=drw(2.5, "TOP_D", "3 squares", 0.1),
        d=drw(2.5, "TOP_D", "3 squares", 0.1),
        h=est(0.05, "window in the print of the glass, flush", 0.05),
    ),
    dims=LED,
    look=dict(type="led", color=BLUE),
    light=dict(colour=BLUE, where="whole square", off="#8d9096"),
    material="clear window in the print, LED behind it",
    colour="#8d9096",
    finish="glossy, part of the glass",
    refs=[("TOP_D", "places"), ("P_GLASS", "lit"), ("B_TOP", "not lit"), ("FUNC", "meaning")],
    build=["Square of 2.5 mm in the plane of the glass; glow blue."],
)
P.part(
    "thru_sign",
    "THRU sign, blue",
    "led",
    dict(
        w=drw(7.0, "TOP_D", "2 fields", 0.1),
        d=drw(2.5, "TOP_D", "2 fields", 0.1),
        h=est(0.05, "window in the print of the glass, flush", 0.05),
    ),
    dims=LED,
    look=dict(type="led", color=BLUE),
    light=dict(colour=BLUE, where="whole field, the word THRU stays dark", off="#8d9096"),
    material="clear window in the print, LED behind it",
    colour="#8d9096",
    finish="glossy, part of the glass; dark word THRU",
    refs=[("TOP_D", "places"), ("P_GLASS", "lit"), ("B_TOP", "not lit"), ("FUNC", "meaning")],
    build=["Field of 7.0 x 2.5 mm in the plane of the glass with the word THRU left dark; glow blue."],
)

# ---- 4. SOCKETS, SWITCH, POST, SCREWS --------------------------------------------------------------------------------------------
GOLD, NICKEL = "#d9b45b", "#c9c6bd"


def rca(colour):
    return [
        dict(rz=[[1.74, -3.0], [2.94, -3.0], [2.94, 6.34], [2.1, 6.34], [1.74, 5.97], [1.74, -3.0]], colour=colour),
        dict(
            rz=[[2.94, 0.0], [4.15, 0.0], [4.15, 6.0], [4.0, 6.35], [3.7, 6.55], [3.3, 6.6], [2.94, 6.5], [2.94, 0.0]],
            colour=GOLD,
            metal=True,
        ),
        dict(
            rz=[[4.15, 0.0], [5.65, 0.0], [5.65, 0.35], [5.5, 0.5], [4.45, 0.5], [4.15, 0.35], [4.15, 0.0]],
            colour=NICKEL,
            metal=True,
        ),
        dict(rz=[[0, -3.2], [6.0, -3.2], [6.0, -0.6], [2.94, -0.6], [2.94, -3.0], [0, -3.0], [0, -3.2]], colour="#0d0d0f"),
        dict(rz=[[1.35, -3.0], [1.74, -3.0], [1.74, 5.4], [1.35, 5.4], [1.35, -3.0]], colour=GOLD, metal=True),
    ]


for key, name, colour, word in (
    ("rca_white", "Phono socket, white (left)", "#eceae4", "white"),
    ("rca_red", "Phono socket, red (right)", "#c4202a", "red"),
):
    P.part(
        key,
        name,
        "socket",
        dict(
            dia=photo(8.3, "P_REARSIDE", "gold sleeve; standard phono socket 8.3", 0.15),
            protrude=photo(6.6, "P_ENDR", "end of the sleeve in front of the panel", 0.3),
        ),
        dims=dict(
            insulator_dia=photo(5.88, "P_ENDR", "coloured ring inside the sleeve, 5.85 to 5.92", 0.1),
            insulator_face=photo(6.34, "P_ENDR", "in front of the panel", 0.2),
            bore_dia=photo(3.475, "P_ENDR", "", 0.1),
            flange_dia=photo(11.3, "P_REARSIDE", "metal ring in the hole of the panel, 11.1 to 11.5", 0.3),
            panel_hole_dia=HOLE,
        ),
        look=dict(type="socket", style=key),
        profile=dict(
            kind="turned pieces",
            c="photo",
            src="P_ENDR",
            tol=0.3,
            base="outside face of the panel, heights outward",
            solids=rca(colour),
        ),
        material=f"gold plated brass sleeve, {word} plastic ring, gold contact",
        colour=colour,
        finish="sleeve polished gold with a rounded end, ring glossy",
        standard="rca_jack",
        detail=[
            f"{word.capitalize()} ring all round the contact, flush inside the sleeve.",
            "The sleeve stands on a pale metal ring that lies in a 12.1 mm hole of the panel; black plastic shows in the gap.",
        ],
        refs=[
            ("P_REARSIDE", "from the side"),
            ("P_ENDR", "front sockets"),
            ("R_JACKS", "maker's close-up"),
            ("B_IN", "straight view"),
        ],
        build=[
            "Revolve sleeve, ring, flange and contact as separate pieces.",
            "Slit the contact four times, leave the bore dark.",
        ],
        unknown=["thickness of the sleeve wall behind the ring"],
    )


def cross(top, size=3.2, w=0.75, deep=1.2):
    """cross recess in a screw head"""
    return [
        dict(box=[size, w, deep], at=[0, 0, top - deep + 0.05], r=0.1, cut=True),
        dict(box=[w, size, deep], at=[0, 0, top - deep + 0.05], r=0.1, cut=True),
    ]


P.part(
    "rca_screw",
    "Screw between two phono sockets",
    "screw",
    dict(dia=photo(6.1, "P_ENDR", "pan head", 0.15), h=photo(2.1, "P_REARSIDE", "head in front of the panel", 0.4)),
    look=dict(type="screw"),
    profile=dict(
        kind="pan head with cross recess",
        c="photo",
        src="P_ENDR",
        tol=0.3,
        base="outside face of the panel",
        solids=[dict(rz=[[0, 0], [3.05, 0], [3.05, 0.9], [2.85, 1.45], [2.35, 1.85], [1.4, 2.05], [0, 2.1]]), *cross(2.1)],
    ),
    material="steel, black",
    colour="#17171a",
    finish="glossy black",
    maker_part=None,
    detail=["One for every pair of phono sockets, front and rear: x 22, 54, 86."],
    refs=[("FRONT_D", "places"), ("P_ENDR", "from the side"), ("B_IN", "straight view"), ("P_REARSIDE", "rear")],
    build=["Revolve the head, cut a cross recess size PH2."],
    unknown=["thread (est. M3 tapping screw)"],
)
P.part(
    "usb_c_screw",
    "Small screw above each USB-C socket",
    "screw",
    dict(dia=photo(3.0, "P_REARSIDE", "head", 0.2), h=photo(0.45, "P_REARSIDE", "head in front of the panel", 0.2)),
    look=dict(type="screw"),
    profile=dict(
        kind="flat head with cross recess",
        c="photo",
        src="P_REARSIDE",
        tol=0.2,
        base="outside face of the panel",
        solids=[dict(rz=[[0, 0], [1.5, 0], [1.5, 0.3], [1.35, 0.42], [0, 0.45]]), *cross(0.45, 1.7, 0.4, 0.3)],
    ),
    material="steel, black",
    colour="#1a1a1d",
    finish="satin black",
    refs=[("REAR_D", "places"), ("P_REARSIDE", "close-up"), ("B_OUT", "straight view")],
    build=["Low cylinder with a small cross recess."],
    unknown=["thread (est. M2)"],
)
CSK = [[0, -6.0], [1.45, -6.0], [1.45, -1.55], [2.9, -0.12], [2.9, 0.0], [0, 0.0]]
P.part(
    "case_screw",
    "Countersunk case screw",
    "screw",
    dict(
        dia=photo(5.9, "P_BELOW", "head: 5.9 to 6.0 below, 5.6 to 6.0 at the ends", 0.2),
        h=est(6.0, "M3 x 6, only the head shows", 2),
    ),
    look=dict(type="screw"),
    profile=dict(
        kind="countersunk head with cross recess",
        c="photo",
        src="P_BELOW",
        tol=0.2,
        base="0 = flat face of the head, the shank runs inward (negative)",
        solids=[dict(rz=CSK), *cross(0.0, 3.4, 0.75, 1.3)],
    ),
    material="steel, black",
    colour="#141417",
    finish="satin black, a little darker than the sheet",
    detail=["Four in the underside, two in each end; the head is flush with the sheet."],
    refs=[("P_BELOW", "underside"), ("P_ENDR", "right end"), ("B_LEFT", "left end"), ("FRONT_D", "heads at both ends")],
    build=["Revolve head and shank, cut a cross recess size PH2 (or PH1)."],
    unknown=["thread length"],
)

C_SHELL = [rounded(8.94, 3.16, 1.57, n=8), rounded(8.34, 2.56, 1.27, n=8)]
P.part(
    "usb_c",
    "USB-C socket",
    "socket",
    dict(
        w=tp(8.94, "std:usb_c_receptacle", "shell of the shared part", 0.1),
        hgt=tp(3.16, "std:usb_c_receptacle", "shell of the shared part", 0.1),
        protrude=photo(-1.2, "P_REARSIDE", "its front lies 1.2 mm behind the face of the panel", 0.4),
    ),
    dims=dict(
        window_w=photo(9.4, "P_REARSIDE", "opening in the panel", 0.2),
        window_h=photo(4.08, "P_REARSIDE", "opening in the panel", 0.2),
        sunk=photo(1.2, "P_REARSIDE", "", 0.4),
    ),
    look=dict(type="socket", style="usb_c"),
    profile=dict(
        kind="shell with a tongue",
        c="photo",
        src="P_REARSIDE",
        tol=0.4,
        base="outside face of the panel, heights outward",
        solids=[
            dict(xy=C_SHELL[0], holes=[C_SHELL[1]], h=7.0, at=[0, 0, -8.2]),
            dict(xy=C_SHELL[1], h=0.6, at=[0, 0, -8.2], colour="#0c0c0e"),
            dict(box=[6.69, 0.7, 5.6], r=0.3, at=[0, 0, -7.6], colour="#0f0f11"),
        ],
    ),
    material="stainless steel shell, black plastic tongue",
    colour="#a9aaae",
    finish="satin steel",
    standard="usb_c_receptacle",
    refs=[
        ("REAR_D", "places"),
        ("P_REARSIDE", "close-up from the side"),
        ("B_OUT", "straight view"),
        ("R_REAR", "maker's render"),
    ],
    build=["Pull the ring outline 7 mm inward, put the tongue in the middle.", "Set it 1.2 mm behind the face of the panel."],
    unknown=["exact set-back"],
)
P.part(
    "usb_a",
    "USB-A socket (hub)",
    "socket",
    dict(
        w=tp(13.1, "std:usb_a_stacked", "opening 12.5 plus a 0.3 mm shell", 0.2),
        hgt=tp(5.72, "std:usb_a_stacked", "opening 5.12 plus a 0.3 mm shell", 0.2),
        protrude=photo(-1.2, "P_REARSIDE", "its front lies 1.2 mm behind the face of the panel", 0.4),
    ),
    dims=dict(
        window_w=photo(13.4, "P_REARSIDE", "opening in the panel", 0.2),
        window_h=photo(6.1, "P_REARSIDE", "opening in the panel", 0.2),
        sunk=photo(1.2, "P_REARSIDE", "", 0.4),
        tongue_sunk=photo(2.0, "P_REARSIDE", "front of the tongue behind the face of the panel", 0.4),
    ),
    look=dict(type="socket", style="usb_a"),
    profile=dict(
        kind="shell with a tongue",
        c="photo",
        src="P_REARSIDE",
        tol=0.4,
        base="outside face of the panel, heights outward; y down",
        solids=[
            dict(xy=rounded(13.1, 5.72, 0.5), holes=[rounded(12.5, 5.12, 0.3)], h=9.0, at=[0, 0, -10.2]),
            dict(box=[12.5, 5.12, 0.6], r=0.2, at=[0, 0, -10.2], colour="#0c0c0e"),
            dict(box=[11.1, 1.84, 7.6], r=0.1, at=[0, -1.0, -9.6], colour="#101012"),
        ],
    ),
    material="steel shell, black plastic tongue",
    colour="#b9babd",
    finish="bright nickel",
    standard="usb_a_stacked",
    detail=[
        "Two, one above the other, for controllers and sticks (DC 5 V, 0.8 A). The tongue lies in the upper half of the opening."
    ],
    refs=[
        ("REAR_D", "places"),
        ("P_REARSIDE", "close-up from the side"),
        ("B_OUT", "straight view"),
        ("R_REAR", "maker's render"),
    ],
    build=[
        "Pull the ring outline 9 mm inward, add the black tongue in the upper half with four contacts below it.",
        "Set it 1.2 mm behind the face of the panel.",
    ],
    unknown=["exact set-back"],
)

SL_X = [142.44, 144.96, 147.54]
P.part(
    "dip_body",
    "Body of the DIP switch",
    "panel",
    dict(
        w=photo(9.6, "P_ENDR", "fills the window of the panel", 0.2),
        d=photo(10.4, "P_ENDR", "fills the window of the panel", 0.3),
        h=est(4.0, "only its face shows, 0.5 mm in front of the panel", 1.5),
    ),
    dims=dict(
        slot_w=photo(1.6, "P_ENDR", "", 0.2),
        slot_h=photo(5.2, "P_ENDR", "z 13.2 to 18.4", 0.3),
        face_out=photo(0.5, "P_ENDR", "in front of the panel", 0.3),
    ),
    look=dict(type="panel"),
    profile=dict(
        kind="block with three slots",
        c="photo",
        src="P_ENDR",
        tol=0.3,
        base="face of the panel, heights toward the player; y down",
        solids=[
            dict(xy=rounded(9.5, 10.4, 0.2), h=2.4, at=[0, 0, -3.5]),
            dict(
                xy=rounded(9.5, 10.4, 0.2),
                holes=[rounded(1.6, 5.2, 0.1, x - DIP_X, DIP_Z - 15.8) for x in SL_X],
                h=1.6,
                at=[0, 0, -1.1],
            ),
        ],
    ),
    material="black plastic",
    colour="#141416",
    finish="matt",
    detail=["Pale brown-grey marks on it, hard to see: ON DIP above the slots, 1 2 3 below them."],
    refs=[
        ("DIP_PHOTO", "maker's close-up"),
        ("P_ENDR", "from the side"),
        ("P_FRONT", "straight view"),
        ("B_IN", "second real unit"),
    ],
    build=["Block with three slots 1.6 x 5.2 mm.", "Marks ON DIP and 1 2 3 in pale brown-grey, 1.4 mm high."],
    unknown=["height of the body behind the panel"],
)
P.part(
    "dip_slider",
    "PHONO / LINE slider",
    "switch",
    dict(
        w=photo(1.45, "P_ENDR", "", 0.15),
        hgt=photo(3.5, "P_ENDR", "knob and foot, z 14.1 to 17.6", 0.4),
        protrude=photo(1.5, "P_ENDR", "knob in front of the panel", 0.3),
    ),
    dims=dict(knob_h=photo(1.5, "P_ENDR", "raised part, z 16.1 to 17.6", 0.3)),
    look=dict(type="switch", style="dip", cap_color="#e6e4dc"),
    profile=dict(
        kind="stepped slider",
        c="photo",
        src="P_ENDR",
        tol=0.3,
        base="face of the panel, heights toward the player; y down, knob up",
        solids=[
            dict(box=[1.45, 3.5, 1.4], r=0.1, at=[0, 0, -1.1]),
            dict(
                side=[[-1.75, 0.3], [-1.75, 1.45], [-1.45, 1.5], [-1.0, 1.3], [-0.55, 1.5], [-0.25, 1.45], [-0.25, 0.3]], w=1.45
            ),
        ],
    ),
    material="white plastic",
    colour="#e6e4dc",
    finish="matt white",
    motion=dict(
        kind="slide",
        axis="z",
        travel_mm=est(1.7, "slot 5.2 mm less the slider", 0.4),
        positions=["LINE (down)", "PHONO (up)"],
        shown="PHONO (up)",
    ),
    refs=[
        ("DIP_PHOTO", "maker's close-up"),
        ("P_ENDR", "from the side"),
        ("LINEPHONO", "function"),
        ("B_IN", "second real unit"),
    ],
    build=["Small white block in the slot with a raised, saddle-shaped knob on its upper half."],
    unknown=["exact travel"],
)

KN = 27
P.part(
    "ground_post",
    "Ground post (GND)",
    "terminal",
    dict(dia=photo(8.15, "P_ENDR", "over the knurl", 0.15), protrude=photo(7.2, "P_ENDR", "end face in front of the panel", 0.3)),
    dims=dict(
        knurls=photo(KN, "P_ENDR", "ribs round the nut, 26 to 28 counted from the spacing", 1),
        slot_w=photo(1.1, "P_ENDR", "slot of the screw", 0.3),
    ),
    look=dict(type="terminal", style="ground_post"),
    profile=dict(
        kind="knurled nut on a slotted screw",
        c="photo",
        src="P_ENDR",
        tol=0.3,
        base="outside face of the panel",
        solids=[
            dict(cyl=[6.6, 0.8], colour="#b9b6ae", metal=True),
            dict(
                xy=[
                    [
                        round((4.075 if i % 4 in (0, 1) else 3.85) * math.cos(math.pi * i / (2 * KN)), 3),
                        round((4.075 if i % 4 in (0, 1) else 3.85) * math.sin(math.pi * i / (2 * KN)), 3),
                    ]
                    for i in range(4 * KN)
                ],
                h=5.4,
                at=[0, 0, 1.2],
            ),
            dict(cyl=[7.4, 0.6], at=[0, 0, 6.6]),
            dict(box=[9, 1.1, 1.2], at=[0, 0, 6.2], cut=True),
        ],
    ),
    material="brass, nickel plated",
    colour="#c9c7c1",
    finish="bright nickel",
    detail=["For the ground wires of turntables. Turn it out, clamp the fork under it."],
    refs=[("FRONT_D", "place"), ("P_ENDR", "from the side"), ("B_IN", "straight view"), ("FUNC", "function")],
    build=["Cylinder 8.15 mm with 27 straight ribs, broken edges, a slot across the end face."],
    unknown=["count of the ribs (26 to 28)"],
)

# ---- 5. FEET, LABEL --------------------------------------------------------------------------------------------------------------
P.part(
    "foot",
    "Square rubber foot",
    "foot",
    dict(
        w=photo(15.9, "P_BELOW", "widest line, at the desk", 0.3),
        d=photo(15.9, "P_BELOW", "widest line, at the desk", 0.3),
        h=FOOT,
    ),
    dims=dict(top_w=photo(15.4, "P_BELOW", "at the tray", 0.3)),
    look=dict(type="foot"),
    profile=dict(
        kind="pad with hollow sides",
        inset=[[0, 0], [0.12, 0.5], [0.27, 1.3], [0.33, 2.0], [0.3, 3.0]],
        base="desk",
        c="photo",
        src="P_FRONT",
        tol=0.2,
    ),
    material="rubber, stuck on",
    colour="#343436",
    finish="matt, picks up dust",
    detail=[
        "Die-cut from a sheet: the sides are slightly hollow and the lower edge is the widest.",
        "Stuck on by hand: each one is turned a little.",
    ],
    refs=[
        ("P_BELOW", "outline and places"),
        ("P_FRONT", "height and hollow sides"),
        ("B_BELOW", "second real unit"),
        ("P_REAR", "rear feet"),
    ],
    build=["Square pad 15.4 mm, 3 mm high, sides hollow by 0.3 mm, edges sharp."],
)
LX0, LX1, LY0, LY1 = 43.0, 115.5, 39.1, 81.3
LW, LH = LX1 - LX0, LY1 - LY0
LCX, LCY = (LX0 + LX1) / 2, (LY0 + LY1) / 2
bar = lambda x0, y0, x1, y1: dict(
    box=[x1 - x0, y1 - y0, 0.02], r=0.01, at=[LCX - (x0 + x1) / 2, (y0 + y1) / 2 - LCY, 0.1], colour="#1c1c1e"
)
LINES = [
    bar(44.5, 40.9, 113.9, 41.15),
    bar(44.5, 79.05, 113.9, 79.3),
    bar(44.5, 40.9, 44.75, 79.3),
    bar(113.65, 40.9, 113.9, 79.3),
]
LINES += [bar(44.5, y - 0.12, 113.9, y + 0.12) for y in (53.8, 58.5, 63.0)]
LINES += [bar(75.38, 40.9, 75.62, 53.8), bar(75.38, 63.0, 75.62, 79.3), bar(91.18, 58.5, 91.42, 63.0)]
P.part(
    "label",
    "White label on the underside",
    "label",
    dict(w=photo(LW, "P_BELOW", "", 0.4), d=photo(LH, "P_BELOW", "", 0.4), h=est(0.1, "paper sticker", 0.05)),
    dims=dict(corner_r=photo(2.0, "P_BELOW", "", 0.5)),
    look=dict(type="label"),
    profile=dict(
        kind="sticker with printed lines",
        c="photo",
        src="P_BELOW",
        tol=0.4,
        base="the underside of the tray; heights point down to the desk",
        solids=[dict(xy=rounded(LW, LH, 2.0), h=0.1), *LINES],
    ),
    material="paper or foil sticker",
    colour="#eeeeec",
    finish="satin white, black print",
    printed="see underside_label in dossier.json: every word with its place",
    refs=[("P_BELOW", "all words and lines"), ("B_BELOW", "second real unit")],
    build=[
        "Rounded white sheet 72.5 x 42.2 mm with a thin black frame, three lines across and four short uprights.",
        "Set the words as listed in underside_label; leave the serial number, the maker logo and the approval marks blank.",
    ],
    unknown=["small print of the approval marks"],
)

# ---- 6. IN THE BOX ---------------------------------------------------------------------------------------------------------------
P.part(
    "rca_cable",
    "Stereo phono cable",
    "cable",
    dict(dia=photo(3.4, "P_BOX", "each of the two leads", 0.6), l=est(1500, "usual length; not stated", 500)),
    dims=dict(plug_dia=photo(9.5, "P_BOX", "", 1.0), plug_l=photo(36, "P_BOX", "with its sleeve", 3)),
    look=dict(type="cable"),
    profile=dict(kind="tube, laid straight", path=[[-60, 0, 1.7], [60, 0, 1.7]], c="est", src="P_BOX", tol=1),
    material="PVC, gold plated plugs",
    colour="#161618",
    finish="matt black twin lead, red and white plug rings",
    refs=[("P_BOX", "both cables"), ("B_BOX", "contents of the box"), ("SPEC", "contents of the box")],
    build=["Twin lead with two phono plugs at each end, white and red."],
    unknown=["length"],
)
for key, name, plug in (
    ("usb_cc_cable", "USB-C to USB-C cable", "USB-C at both ends"),
    ("usb_ac_cable", "USB-C to USB-A cable", "USB-C and USB-A"),
):
    P.part(
        key,
        name,
        "cable",
        dict(dia=photo(4.0, "P_BOX", "", 0.6), l=est(1000, "usual length; not stated", 500)),
        dims=dict(plug_w=photo(11.5, "P_BOX", "housing of the USB-C plug", 1.5)),
        look=dict(type="cable"),
        profile=dict(kind="tube, laid straight", path=[[-60, 0, 2.0], [60, 0, 2.0]], c="est", src="P_BOX", tol=1),
        material="PVC",
        colour="#161618",
        finish="matt black",
        detail=[plug],
        refs=[("P_BOX", "all cables"), ("B_BOX", "contents of the box"), ("SPEC", "contents of the box")],
        build=["Round lead with a moulded plug at each end."],
        unknown=["length"],
    )
P.part(
    "manual_booklet",
    "Manual",
    "other",
    dict(w=photo(148, "B_BOX", "A5 booklet", 4), d=photo(210, "B_BOX", "A5 booklet", 5), h=est(1.0, "a few sheets", 0.5)),
    look=dict(type="label"),
    material="paper",
    colour="#e8e8e6",
    finish="matt",
    refs=[("B_BOX", "contents of the box"), ("SPEC", "the manual itself")],
    build=["Thin booklet, plain cover: leave the maker logo blank."],
)
P.part(
    "stickers",
    "Two stickers",
    "other",
    dict(w=photo(100, "B_BOX", "", 15), d=photo(40, "B_BOX", "", 10), h=est(0.1, "paper", 0.05)),
    look=dict(type="label"),
    material="paper",
    colour="#d8d8d6",
    finish="glossy",
    refs=[("B_BOX", "contents of the box"), ("P_BOX", "contents of the box")],
    build=["Plain rectangles: maker logos, leave blank."],
)

# ---- 7. PLACES -------------------------------------------------------------------------------------------------------------------
P.place("top_shell", "shell", 80, 60, UNDER)
P.place("tray", "tray", 80, 60, UNDER, parent="shell")
P.place("front_panel", "front_panel", PCX, float(FY) - float(FT), PCZ, face="front", parent="shell")
P.place("rear_panel", "rear_panel", PCX, float(RY) + float(FT), PCZ, face="rear", parent="shell")
P.place("top_glass", "glass", LX, LY, float(LENS_Z) - 2.0, parent="shell")
for i, (x, y) in enumerate(BUTTONS, 1):
    P.place("thru_ring", f"thru_ring_{i}", drw(x, "TOP_D", "F24 / F25"), drw(y, "TOP_D", "F24 / F25"), 30.4, parent="glass")
    P.put(
        "thru_key",
        f"thru_{i}",
        T["F24" if i == 1 else "F25"],
        "thru",
        f"THRU, deck {i}",
        z_base=float(KEY_TOP) - 2.5,
        base_z=float(KEY_TOP) - 36.5,
        label="THRU",
        manual_ref="THRU",
    )
LEDX = [(19.0, 1, "L"), (25.0, 1, "R"), (51.0, 2, "L"), (57.0, 2, "R"), (83.0, 3, "L"), (89.0, 3, "R")]
for y, side in ((51.5, "output"), (68.5, "input")):
    for x, n, ch in LEDX:
        P.put(
            "led_green",
            f"led_{side}_{n}_{ch.lower()}",
            (drw(x, "TOP_D", "", 0.1), drw(y, "TOP_D", "", 0.1)),
            f"{side}s",
            f"Signal light, {side} deck {n} {ch}",
            z_base=float(LENS_Z),
            base_z=round(SINK, 2),
            label=ch,
        )
for i, x in enumerate((22.0, 54.0), 1):
    P.put(
        "thru_sign",
        f"thru_sign_{i}",
        (drw(x, "TOP_D", "", 0.1), drw(60.0, "TOP_D", "", 0.1)),
        "thru",
        f"THRU sign, deck {i}",
        z_base=float(LENS_Z),
        base_z=round(SINK, 2),
        label="THRU",
    )
for x, key, name, word in (
    (112.0, "hub", "Hub light", "HUB"),
    (125.75, "pd", "Power delivery light", "PD"),
    (139.5, "usb", "USB / DC light", "USB / DC"),
):
    P.put(
        "led_blue",
        f"led_{key}",
        (drw(x, "TOP_D", "", 0.1), drw(51.5, "TOP_D", "", 0.1)),
        "status",
        name,
        z_base=float(LENS_Z),
        base_z=round(SINK, 2),
        label=word,
    )

fy, ry = float(FY), float(RY)
for i, x in enumerate(JACKS_X):
    n, ch = i // 2 + 1, "L" if i % 2 == 0 else "R"
    deck = "3 / AUX" if n == 3 else str(n)
    P.put(
        "rca_white" if ch == "L" else "rca_red",
        f"front.in_{n}_{ch.lower()}",
        (drw(x, "FRONT_D", "", 0.15), photo(JACK_Z, "P_FRONT", "drawing 18.75", 0.15)),
        "inputs",
        f"Input deck {deck}, {'left' if ch == 'L' else 'right'}",
        face="front",
        face_y=fy,
        label=ch,
        group_label="DECK 3/AUX" if n == 3 else f"DECK {n}",
    )
    P.put(
        "rca_white" if ch == "L" else "rca_red",
        f"rear.out_{n}_{ch.lower()}",
        (drw(x, "REAR_D", "", 0.15), photo(JACK_Z, "P_REAR", "", 0.15)),
        "outputs",
        f"Output deck {deck}, {'left' if ch == 'L' else 'right'}",
        face="rear",
        face_y=ry,
        label=ch,
        group_label="DECK 3/AUX" if n == 3 else f"DECK {n}",
    )
for i, x in enumerate(SL_X, 1):
    P.put(
        "dip_slider",
        f"front.source_{i}",
        (photo(x, "P_ENDR", "", 0.15), photo(15.85, "P_ENDR", "middle of the slider, up", 0.2)),
        "source",
        f"PHONO / LINE switch, deck {i}",
        face="front",
        face_y=fy,
        positions=["LINE", "PHONO"],
        label="SOURCE",
    )
P.put(
    "ground_post",
    "front.gnd",
    (drw(GND_X, "FRONT_D", "", 0.15), drw(GND_Z, "FRONT_D", "", 0.15)),
    "inputs",
    "Ground post",
    face="front",
    face_y=fy,
    label="GND",
)
P.put(
    "usb_a",
    "rear.hub_low",
    (drw(113.0, "REAR_D", "", 0.15), photo(14.7, "P_REAR", "", 0.15)),
    "hub",
    "USB-A hub socket, lower",
    face="rear",
    face_y=ry,
    label="HUB",
    sublabel="DC 5V 0.8A",
)
P.put(
    "usb_a",
    "rear.hub_high",
    (drw(113.0, "REAR_D", "", 0.15), photo(23.2, "P_REAR", "", 0.15)),
    "hub",
    "USB-A hub socket, upper",
    face="rear",
    face_y=ry,
    label="HUB",
    sublabel="DC 5V 0.8A",
)
P.put(
    "usb_c",
    "rear.pc",
    (drw(131.97, "REAR_D", "", 0.15), photo(12.38, "P_REAR", "", 0.15)),
    "pc",
    "USB-C to the computer, power delivery 60 W",
    face="rear",
    face_y=ry,
    label="USB-C PD",
    group_label="PC",
)
P.put(
    "usb_c",
    "rear.dc_in",
    (drw(146.95, "REAR_D", "", 0.15), photo(12.38, "P_REAR", "", 0.15)),
    "power",
    "USB-C power input",
    face="rear",
    face_y=ry,
    label="USB-C DC IN",
    sublabel="DC 5-20V / 2-3A",
)

P.place(
    "dip_body",
    "dip_body",
    photo(DIP_X, "P_ENDR", "", 0.2),
    fy,
    photo(DIP_Z, "P_ENDR", "", 0.2),
    face="front",
    parent="front_panel",
)
for i, x in enumerate((22.0, 54.0, 86.0), 1):
    P.place(
        "rca_screw",
        f"screw_in_{i}",
        drw(x, "FRONT_D", "", 0.15),
        fy,
        drw(25.7, "FRONT_D", "", 0.15),
        face="front",
        parent="front_panel",
    )
    P.place(
        "rca_screw",
        f"screw_out_{i}",
        drw(x, "REAR_D", "", 0.15),
        ry,
        drw(25.7, "REAR_D", "", 0.15),
        face="rear",
        parent="rear_panel",
    )
for i, (x, z) in enumerate(((132.02, 19.0), (147.09, 19.15)), 1):
    P.place(
        "usb_c_screw",
        f"screw_usb_c_{i}",
        drw(x, "REAR_D", "", 0.15),
        ry,
        drw(z, "REAR_D", "", 0.15),
        face="rear",
        parent="rear_panel",
    )
for i, (x, y) in enumerate(SCREWS_B, 1):
    P.place(
        "case_screw",
        f"screw_below_{i}",
        photo(x, "P_BELOW", "", 0.25),
        photo(y, "P_BELOW", "", 0.25),
        3.0,
        axis=(0, 0, -1),
        parent="tray",
        rot=(20, 65, -15, 40)[i - 1],
    )
for s, side in ((-1, "left"), (1, "right")):
    for i, y in enumerate(SIDE_Y, 1):
        P.place(
            "case_screw",
            f"screw_{side}_{i}",
            80 + s * sw,
            photo(y, "P_ENDR", "", 0.3),
            photo(SIDE_Z, "P_ENDR", "", 0.3),
            axis=(s, 0, 0),
            parent="shell",
            rot=(10, 50)[i - 1],
        )
for key, x, y, turn in (
    ("rear_right", 147.95, 10.8, 0.5),
    ("rear_left", 11.8, 10.1, -0.25),
    ("front_right", 148.25, 109.9, 1.25),
    ("front_left", 11.55, 109.6, -1.75),
):
    P.place("foot", f"foot_{key}", photo(x, "P_BELOW", "", 0.4), photo(y, "P_BELOW", "", 0.4), 0, parent="tray", rot=turn)
P.place("label", "label", photo(LCX, "P_BELOW", "", 0.4), photo(LCY, "P_BELOW", "", 0.4), 3.0, axis=(0, 0, -1), parent="tray")
P.place("rca_cable", "cable_phono_1", 80, 200, 0, shown=False, note="in the box")
P.place("rca_cable", "cable_phono_2", 80, 215, 0, shown=False, note="in the box")
P.place("usb_cc_cable", "cable_usb_cc", 80, 230, 0, shown=False, note="in the box")
P.place("usb_ac_cable", "cable_usb_ac", 80, 245, 0, shown=False, note="in the box")
P.place("manual_booklet", "manual", 300, 60, 0, shown=False, note="in the box")
P.place("stickers", "stickers", 450, 60, 0, shown=False, note="in the box")

# ---- 8. PRINTING -----------------------------------------------------------------------------------------------------------------
G = dict(level=round(SINK, 2), color=WHITE)
for word, box in (
    ("DECK 1", (18.5, 46.4, 25.3, 48.7)),
    ("DECK 1", (18.5, 71.2, 25.3, 73.5)),
    ("DECK 2", (50.5, 46.4, 57.4, 48.7)),
    ("DECK 2", (50.5, 71.2, 57.4, 73.5)),
    ("DECK 3 / AUX", (79.9, 46.4, 92.2, 48.7)),
    ("DECK 3 / AUX", (79.9, 71.2, 92.2, 73.5)),
    ("OUTPUTS", (30.9, 46.5, 43.1, 49.0)),
    ("INPUTS", (32.2, 71.3, 41.8, 73.8)),
    ("HUB", (109.0, 46.5, 113.0, 48.7)),
    ("PD", (124.2, 46.5, 127.3, 48.7)),
    ("USB / DC", (135.4, 46.6, 143.5, 48.7)),
):
    P.text(word, T.box(*box), **G)
for x, _, ch in LEDX:
    for y0, y1 in ((54.0, 56.1), (64.0, 66.1)):
        P.text(ch, T.box(x - 1.1, y0, x + 1.1, y1), **G)
P.text(
    "FLUX",
    [110.75, 54.98, 140.75, 64.09],
    "TOP_D",
    note="wide name, letters 9.1 high: own letter shapes, close to a bold extended grotesque",
    **G,
)
P.text("6×6 IN/OUT - USB-C DVS INTERFACE", [110.75, 65.16, 140.75, 66.67], "TOP_D", **G)
for x in (22.0, 54.0):
    P.text("THRU", [x - 2.35, 59.2, x + 2.35, 60.8], "P_GLASS", level=round(SINK + 0.06, 2), color="#0b0d14")
bolt = glyphs(T, [113.2, 46.4, 114.9, 48.9])
P.print("printed_icon", [113.39, 46.56, 114.67, 48.69], "TOP_D", icon="lightning flash after HUB", outlines=bolt, **G)
for y in (47.52, 72.48):
    P.print(
        "printed_lines",
        [26.25, y - 0.18, 79.2, y + 0.18],
        "TOP_D",
        points=[[26.25, y, 30.06, y], [43.7, y, 49.75, y], [58.25, y, 79.2, y]],
        line_mm=0.36,
        **G,
    )
for path in (
    [(17.63, 47.52), (16.36, 47.52), (14.49, 49.39), (14.49, 52.25)],
    [(92.77, 47.46), (93.83, 48.53), (93.83, 51.39)],
    [(17.63, 72.48), (16.36, 72.48), (14.49, 70.61), (14.49, 67.75)],
    [(92.75, 71.69), (93.83, 70.61), (93.83, 67.75)],
):
    a = [min(p[0] for p in path), min(p[1] for p in path), max(p[0] for p in path), max(p[1] for p in path)]
    P.print("printed_path", a, "TOP_D", points=[list(p) for p in path], line_mm=0.36, **G)
P.brand([80 - 23.19, 16.72 - 3.68, 80 + 23.19, 16.72 + 3.68], "TOP_D", "maker logo in a box, on the shell behind the glass")
P.brand(
    [80 - 15.68, 105.62 - 3.74, 80 + 15.68, 105.62 + 3.74],
    "TOP_D",
    "partner logo of the software, on the shell in front of the glass",
)

for x in (15, 47, 79):
    front_text("L", (x - 0.48, 8.85, x + 0.48, 10.51))
    rear_word("L", (x - 0.48, 8.85, x + 0.48, 10.51))
for x in (29, 61, 93):
    front_text("R", (x - 0.61, 8.85, x + 0.61, 10.51))
    rear_word("R", (x - 0.61, 8.85, x + 0.61, 10.51))
for word, box in (
    ("DECK 1", (18.98, 8.82, 25.02, 10.54)),
    ("DECK 2", (50.82, 8.82, 57.18, 10.54)),
    ("DECK 3/AUX", (80.44, 8.82, 91.56, 10.54)),
):
    front_text(word, box)
    rear_word(word, box)
for word, box in (
    ("DECKS", (142.02, 7.79, 147.98, 9.51)),
    ("LINE", (150.38, 13.87, 153.83, 15.26)),
    ("PHONO", (150.38, 16.29, 155.77, 17.73)),
    ("SOURCE", (141.21, 22.02, 148.79, 23.74)),
    ("GND", (105.57, 22.02, 109.43, 23.74)),
    ("FLUX", (116.99, 13.26, 135.26, 18.81)),
    ("INPUTS", (33.98, 25.8, 42.9, 27.65)),
):
    front_text(word, box)
wall_brand("front", (116.86, 20.83, 135.26, 23.75), "maker logo")
wall_brand("front", (140.39, 27.0, 156.54, 29.34), "mark of the maker's series PREMIERELINE")
LZ = 26.755
for a, b in ((24.8, 32.6), (43.4, 51.24), (56.78, 83.21)):
    wall_path("front", [(a, LZ), (b, LZ)])
for a, b in ((24.62, 51.22), (56.67, 63.5), (76.5, 83.29)):
    wall_path("rear", [(a, LZ), (b, LZ)])
wall_path("front", [(9.5, 23.26), (9.5, 24.9), (11.09, LZ), (19.2, LZ)])
wall_path("front", [(88.84, LZ), (96.9, LZ), (98.5, 24.9), (98.5, 23.26)])
wall_path("rear", [(9.5, 23.26), (9.5, 24.9), (11.12, LZ), (19.25, LZ)])
wall_path("rear", [(88.59, LZ), (96.86, LZ), (98.5, 24.9), (98.5, 23.26)])
wall_path("rear", [(107.0, 7.94), (105.57, 7.94), (104.21, 9.31), (104.21, 27.41), (105.57, 28.78), (110.59, 28.78)])
wall_path("rear", [(115.41, 28.78), (120.39, 28.78), (121.76, 27.41), (121.76, 9.31), (120.39, 7.94), (119.0, 7.94)])
wall_path("rear", [(128.6, 7.94), (127.29, 7.94), (125.92, 9.31), (125.92, 27.41), (127.29, 28.78), (130.32, 28.78)])
wall_path("rear", [(133.68, 28.78), (136.71, 28.78), (138.08, 27.41), (138.08, 9.31), (136.71, 7.94), (135.4, 7.94)])
for word, box in (
    ("OUTPUTS", (64.23, 25.8, 75.77, 27.65)),
    ("HUB", (111.34, 27.99, 114.66, 29.54)),
    ("PC", (130.96, 27.98, 133.04, 29.57)),
    ("USB-C DC IN", (141.21, 15.24, 152.8, 16.96)),
    ("USB-C PD", (127.49, 15.24, 136.51, 16.96)),
    ("DC 5-20V / 2-3A", (139.77, 7.31, 154.06, 9.03)),
    ("DC 5V 0.8A", (108.28, 7.27, 117.72, 8.96)),
    ("www.reloop.com", (140.06, 24.48, 155.94, 26.45)),
):
    rear_word(word, box)
rear_word("PD 60W", (128.02, 22.38, 135.98, 26.9), "laptop outline with a flash and PD 60W on its screen")
rear_word("", (129.55, 6.94, 134.48, 9.33), "USB plug")
rear_word("", (153.25, 10.51, 155.51, 14.26), "lightning flash beside the power input")
wall_brand("rear", (139.79, 26.62, 156.23, 29.22), "maker logo")

# ---- 9. PROOF AND WORDS ----------------------------------------------------------------------------------------------------------
P.check("width of the case (shell)", SW, 160, "SPEC", 1.0)
P.check("depth of the case (tray)", TD, 120, "SPEC", 1.0)
P.check("overall height on the straight photos (case 30.8, feet 2.9)", 33.7, 34, "SPEC", 1.0)
P.check("pitch of a phono pair, straight front photo", 14.0, 14.0, "FRONT_D", 1.0)
P.check("width of the case in the maker's render, scaled by the lights", 159.6, 160, "SPEC", 1.0)
for key, n in (
    ("P_FRONTUP", 98),
    ("P_REARUP", 93),
    ("P_LEFTUP", 69),
    ("P_RIGHTUP", 57),
    ("P_GLASS", 91),
    ("P_TOP", 82),
    ("P_ENDR", 52),
    ("P_REARSIDE", 47),
    ("P_FRONT", 62),
    ("P_REAR", 68),
):
    P.camera_file(key, f"work/cam-186890{n}.json", name=PHOTOS[key][1] + " (photo)")
P.extra["orientation"] = dict(
    front="INPUTS panel: six phono inputs, ground post, PHONO / LINE switches. It faces the player (the words on the top read from this side).",
    rear="OUTPUTS panel: six phono outputs, two USB-A sockets (HUB), USB-C to the computer (PC), USB-C power input (DC IN).",
)
P.gaps = [
    "inside: no picture of the inside, no exploded view, no teardown and no spare part list found; looked for pictures on 17 shop sites, reverb, second-hand sites, review sites and two web searches",
    "sheet thickness of the two panels and the depth of their feet are estimates (hidden)",
    "length of the cables in the box is not stated by the maker",
]
P.brief = dict(
    summary="Small black sheet-metal box, 160 x 120 x 34 mm: a bent shell over a flat tray, recessed socket panels at the front and rear, and a glossy black glass strip in the top with two round THRU keys and 17 light windows.",
    start_from="No measured unit shares this case; phono, USB and screw shapes are the shared standard parts.",
    new_shapes=[
        "bent sheet shell with a window",
        "tray with slotted side bends",
        "funnel ring with a sunk key",
        "three-way DIP switch",
    ],
)
P.play = [
    "THRU keys: send the phono input of deck 1 or 2 straight to its output; the blue THRU sign lights.",
    "Green lights: signal at the inputs (lower row) and outputs (upper row), left and right.",
    "Blue lights: HUB, PD and USB / DC show power and connection.",
    "DIP switches at the front: PHONO (up) or LINE (down) for decks 1, 2 and 3.",
]
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
