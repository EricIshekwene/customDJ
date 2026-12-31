"""Audio Innovate Innofader Pro 2: replacement crossfader for DJ mixers, with everything in its box.
Run it with   /home/user/envs/measure/bin/python tools/packet.py   from the packet folder (needs the private raw folder).

Frame of the main unit, upright as it hangs in the mixer, printed label toward the player:
  X from the left end of the housing (0 .. 77.5), Y from the rear face (0; label face 12.6), Z from the lower edge of the
  circuit board (0; face with the slit 45.1).
How: bundle adjustment of six pictures (work/ba3.py), planes laid flat with those cameras (work/rect.py, work/lab.py).
The four plates: all four lie flat in one photo; one camera, 65 mm screw spacing as scale (work/plates4.py)."""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "audio-innovate-innofader-pro-2"
P = Packet(ID, raw=os.environ.get("RAW", f"/home/user/raw/{ID}"), kit=KIT)

# ---------------------------------------------------------------------------------------------------------------- 1. SOURCES
src = P.source
src(
    "FIT",
    url="https://www.innofader.com/fitting.php",
    title="Maker: fitting guide with size, screw holes, travel and stem width",
    kind="page",
)
src(
    "HELP",
    url="https://www.innofader.com/help.php",
    title="Maker: installation help, sizes, washers, higher knob, screws",
    kind="page",
)
src("PAGE", url="https://www.innofader.com/products.php?id=21", title="Maker: product page Innofader Pro2", kind="page")
src("FEEL", url="https://www.innofader.com/feel.php", title="Maker: page on carriage, rails and lubricant", kind="page")
D_ = "djworx_innofader-pro-2-review-"
src("A", D_ + "6.jpg", title="Real photo (review): Innofader Pro2 straight from the label side, bare stem", tag="photo", tol=0.15)
src(
    "B",
    D_ + "7.jpg",
    title="Real photo (review): Innofader Pro2 from front left, end wall, stem face, card behind the board",
    tag="photo",
    tol=0.3,
)
src("BOXFRONT", D_ + "2.jpg", title="Real photo (review): retail box standing")
src("OPEN", D_ + "3.jpg", title="Real photo (review): opened retail box with manual, record labels, cue markers")
src("L8", D_ + "8.jpg", title="Real photo (review): label close up")
src("ALL", D_ + "9.jpg", title="Real photo (review): all contents laid out, four plates lying flat", tag="photo", tol=0.4)
src("L10", D_ + "10.jpg", title="Real photo (review): label close up, instructions")
src("L11", D_ + "11.jpg", title="Real photo (review): label close up")
src("ADA", D_ + "12.jpg", title="Real photo (review): adapter boards close up in their bag")
src(
    "SHEET",
    "innofader_Innofader_Pro2_screws_washers_and_adapters.jpg",
    title="Maker's sheet: Innofader Pro2 accessories, a photo of every item in the box",
    tag="photo",
    tol=0.8,
)
for i, t in enumerate(
    ("connection to the mixer", "names of the controls, front drawing", "dial-in presets", "single step presets")
):
    src(f"M{i + 1}", f"innofader_Innofader_Pro2_Manual_p.{i + 1}.jpg", title=f"Maker: Innofader Pro2 manual, page {i + 1}: {t}")
src(
    "NOISE",
    "innofader_Innofader_Pro2_Analog_Mixer_Noise_Fix_Rev._2.png",
    title="Maker's drawing: 8-pin extension cable against noise, newer units",
)
src("APP", "innofader_Innofader_Pro2_for_app.png", title="Maker's front drawing of the Innofader Pro2", tag="drw", tol=0.3)
src("BOXART", "innofader_Innofader_Pro2_box.png", title="Maker's rendering of the Innofader Pro2 on the box")
src(
    "C",
    "Innofader-Pro2_59097e17-94bb-4f0d-87a0-7b33e82e74d6_1.3cc1bdd5093934de3fbf62ec4f.jpg",
    title="Shop photo: Innofader Pro2 with knob, near straight on, tilted",
    tag="photo",
    tol=0.3,
)
src(
    "D",
    "687f356f-beb2-4adb-83c0-191089906e85_1.5f6ebcc2a452a7ae6bcba2f5f5ee72f0.jpg",
    title="Shop photo: Innofader Pro2 with knob from the upper left, beside its box",
    tag="photo",
    tol=0.3,
)
src(
    "K",
    "8a4bf3af-86e8-4cdc-a43a-29ffecfb91ac_1.2b7d4aa23ee3deca5496766c004aadb6.jpg",
    title="Shop photo: Innofader Pro2 with all 17 adapters and five cables",
    tag="photo",
    tol=1.0,
)
src(
    "BOXREAR",
    "16df6e87-ebe8-4369-bccf-6bc398275432_1.48b969e1a86bf4488117a9a8adb89312.jpg",
    title="Shop photo: rear of the retail box, labels of all adapters straight on",
    tag="photo",
    tol=1.0,
)
src(
    "T",
    "cloudfront_EDodYPfHtPNxn7OeS0l9ZSwSE5bQoOaU83DEPpyS.jpg",
    title="Shop photo: face with the slit, end tabs, knob from above",
    tag="photo",
    tol=0.3,
)
src(
    "INSIDE",
    "innofader_inno_rough_technology.jpg",
    title="Maker photo: inside of the original Innofader, rod, carriage, red rubber stopper, two circuit boards",
)
src("INSIDE2", "innofader_inno_rough_feel.jpg", title="Maker photo: carriage of the original Innofader")
src("SCREWS", "innofader_inno_man_insulatedscrews.jpg", title="Maker photo: insulated screws of the Innofader kit")
src("LUBE", "innofader_inno_man_lube_top.jpg", title="Maker photo: lubricating the older Innofader through its slit")
src("PNPACC", "innofader_Innofader-PNP-Accessories.jpg", title="Maker's sheet: box contents of the sister unit Innofader PNP")


# ------------------------------------------------------------------------------------------------- 2. TOOLS
VEC = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def corners(q):
    """points on the skin of one solid in the piece's own axes (x right, y toward the player, z up), by the builder's own rules"""
    ring = [(math.cos(a * math.pi / 12), math.sin(a * math.pi / 12)) for a in range(24)]
    if "box" in q:
        w, d, h = q["box"]
        L = [(x * w / 2, y * d / 2, z) for x in (-1, 1) for y in (-1, 1) for z in (0, h)]
    elif "cyl" in q:
        L = [(q["cyl"][0] / 2 * c, q["cyl"][0] / 2 * s, z) for c, s in ring for z in (0, q["cyl"][1])]
    elif "rz" in q:
        L = [(r * c, r * s, z) for r, z in q["rz"] for c, s in ring]
    elif "inset" in q:
        L = [(x * (q["w"] / 2 - i), y * (q["d"] / 2 - i), z) for i, z in q["inset"] for x in (-1, 1) for y in (-1, 1)]
    elif "xy" in q:
        L = [(x, y, z) for x, y in q["xy"] for z in (0, q["h"])]
    elif "pts" in q:
        L = [(x, y * q["d"] / 2, z) for x, z in q["pts"] for y in (-1, 1)]
    elif "side" in q:
        L = [(x * q["w"] / 2, y, z) for y, z in q["side"] for x in (-1, 1)]
    elif "path" in q:
        r = q["dia"] / 2
        L = [
            (x + a * r, y + b * r, z + c * r)
            for x, y, z in q["path"]
            for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
        ]
    else:
        r = q["ball"] / 2
        L = [(a * r, b * r, r + c * r) for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    axis = (0, 0, 1) if "xy" in q or "path" in q else q.get("axis") or (0, 0, 1)
    t = 0.0 if "path" in q else math.radians(q.get("turn") or 0.0)
    n = math.sqrt(sum(v * v for v in axis))
    out = (axis[0] / n, -axis[1] / n, axis[2] / n)
    up = (0, 0, 1) if abs(out[2]) < 0.999 else (0, 1 if out[2] > 0 else -1, 0)
    k = sum(a * b for a, b in zip(up, out))
    up = tuple(a - k * b for a, b in zip(up, out))
    m = math.sqrt(sum(v * v for v in up))
    up = tuple(v / m for v in up)
    right = VEC(up, out)
    at, R = q.get("at") or (0, 0, 0), []
    for x, y, z in L:
        y = -y
        x, y = x * math.cos(t) + y * math.sin(t), -x * math.sin(t) + y * math.cos(t)
        v = [x * right[i] + y * up[i] + z * out[i] for i in range(3)]
        R.append((v[0] + at[0], -v[1] + at[1], v[2] + at[2]))
    return R


UNITS = {}  # name -> (x0, y0, z0) of the unit's own origin in the packet
HOME = {}  # part -> its place inside its unit
r2 = lambda v: round(float(v), 3)


def piece(
    id,
    name,
    kind,
    solids,
    num_,
    unit,
    inst=None,
    shown=None,
    parent=None,
    note=None,
    place=True,
    dims=None,
    rot=None,
    extra=None,
    tags=None,
    **kw,
):
    """declare a part whose solids are written in the axes of its unit, and place it there. num_ = function that tags a number"""
    pts = [p for q in solids if not q.get("cut") for p in corners(q)]
    lo, hi = [min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)]
    c = ((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2])
    own = []
    for q in solids:
        a = q.get("at") or (0, 0, 0)
        q = dict(q, at=[r2(a[i] - c[i]) for i in range(3)])
        for k in ("within",):
            if isinstance(q.get(k), dict):
                b = q[k].get("at") or (0, 0, 0)
                q[k] = dict(q[k], at=[r2(b[i] - c[i]) for i in range(3)])
        own.append(q)
    s = num_(1.0)
    tags = tags or {}  # another function for an axis that the main picture does not show
    size = {k: tags.get(k, num_)(hi[i] - lo[i]) for i, k in enumerate(("w", "d", "h"))}
    kw.setdefault("look", dict(type=kind))
    P.part(
        id,
        name,
        kind,
        size,
        dims=dims or {},
        profile=dict(kind="solids", solids=own, c=s.c, src=s.src, tol=s.tol, base="lowest point of the piece", **(extra or {})),
        **kw,
    )
    HOME[id] = c
    if place:
        put(id, unit, inst, shown, parent, note, num_, rot)
    return id


def put(id, unit, inst=None, shown=None, parent=None, note=None, num_=None, rot=None, dx=0.0):
    """place a declared part at its own place inside a unit"""
    o, c = UNITS[unit], HOME[id]
    t = FREE if unit == "box" else FAB if num_ in (None, FA) else num_
    P.place(
        id,
        inst or f"{unit}.{id}",
        t(o[0] + c[0] + dx),
        t(o[1] + c[1]),
        t(o[2] + c[2]),
        rot=rot,
        parent=parent or unit,
        note=note,
        shown=shown,
    )


def strip(line, t):
    """outline of a bent strip: its middle line and its thickness"""
    n = len(line)
    left, right = [], []
    for i in range(n):
        d = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if 0 <= a and b < n:
                u, v = line[b][0] - line[a][0], line[b][1] - line[a][1]
                m = math.hypot(u, v)
                d.append((-v / m, u / m))
        if len(d) == 1:
            nx, ny, k = d[0][0], d[0][1], 1.0
        else:
            nx, ny = d[0][0] + d[1][0], d[0][1] + d[1][1]
            m = math.hypot(nx, ny)
            nx, ny = nx / m, ny / m
            k = 1 / max(0.3, nx * d[0][0] + ny * d[0][1])
        left.append([r2(line[i][0] + nx * k * t / 2), r2(line[i][1] + ny * k * t / 2)])
        right.append([r2(line[i][0] - nx * k * t / 2), r2(line[i][1] - ny * k * t / 2)])
    return left + right[::-1]


def arc(cx, cy, r, a0, a1, n=6):
    """points on an arc, degrees counted from +x toward +y"""
    return [
        [r2(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))), r2(cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))]
        for i in range(n + 1)
    ]


def ringxy(cx, cy, dia, n=28):
    return [
        [r2(cx + dia / 2 * math.cos(2 * math.pi * i / n)), r2(cy + dia / 2 * math.sin(2 * math.pi * i / n))] for i in range(n)
    ]


class Face:
    """a flat face with any two directions of its own: prints on undersides, end walls and turned words (the kit's plane always runs right)"""

    def __init__(s, at, u, v, size, what):
        s.at, s.u, s.v, s.size, s.what, s.lean = at, u, v, size, what, 0.0
        s.n = VEC(u, v)  # right and down of the print give the side it looks to (packet axes are left-handed)

    def spot(s, a, b, h=0.0):
        return tuple(s.at[i] + a * s.u[i] + b * s.v[i] + h * s.n[i] for i in range(3))

    def uv(s, x, y, h=0.0):
        d = (x - s.at[0], y - s.at[1], 0)
        return sum(p * q for p, q in zip(d, s.u)), sum(p * q for p, q in zip(d, s.v))


def face(name, at, u, v, size, src_, what, tol=0.3, c="photo"):
    q = P.planes[name] = Face(tuple(float(k) for k in at), u, v, size, what)
    P.leans[name] = dict(
        what=what,
        origin_mm=[r2(k) for k in q.at],
        u_axis=list(u),
        v_axis=list(v),
        normal=[k + 0.0 for k in q.n],
        tilt_deg=round(math.degrees(math.acos(q.n[2])), 1),
        size_uv_mm=[r2(k) for k in size],
        c=c,
        src=src_,
        tol=tol,
    )


WHITE, RED, SILK = "#e9e9ea", "#c9241c", "#dfe6df"
SETS = {}
UNITS["fader"] = (0.0, 0.0, 0.0)
bx = lambda x0, x1, y0, y1, z0, z1, **k: dict(
    box=[r2(x1 - x0), r2(y1 - y0), r2(z1 - z0)], at=[r2((x0 + x1) / 2), r2((y0 + y1) / 2), r2(z0)], **k
)
N = lambda s, how, tol: lambda v: photo(v, s, how, tol)
FA = N("A", "straight front photo, camera solved with five others", 0.15)
FB = N("B", "angled photo, solved camera", 0.3)
FT = N("T", "photo of the slit face, solved camera", 0.3)
FAB = N("B", "x and z from the straight photo A, y from the angled photo B, both cameras solved together", 0.3)
FREE = lambda v: est(v, "loose in the box: its place is free, laid out beside the unit", 5)
E_ = lambda how, tol: lambda v: est(v, how, tol)

# ---------------------------------------------------------------------------------------------------------------- 3. BODY
W, D, H = pub(77.5, "FIT"), pub(13, "FIT"), photo(45.1, "A", "lower edge of the board to the face with the slit", 0.15)
P.identity = dict(
    brand="Audio Innovate",
    model="Innofader Pro 2",
    also_called="Innofader Pro2",
    maker="Audio Innovate",
    year=2015,
    category="crossfader (mixer accessory)",
    colours=["nickel", "black"],
)
P.body(
    W,
    D,
    H,
    est(0, "has no feet: it hangs under the faceplate of the mixer", 0),
    corner_r=photo(0.5, "B", "bend radius of the housing sheet", 0.2),
    published=dict(
        width_mm=pub(77.5, "FIT"),
        thickness_mm=pub(13, "FIT"),
        depth_mm=pub(45, "FIT"),
        screw_hole_spacing_mm=pub(65, "FIT"),
        travel_mm=pub(41, "FIT"),
        stem_width_mm=pub(8, "FIT"),
        note="the maker's 77.5 x 13 x 45 mm is the housing with its circuit board, without stem and knob; packet W, D, H are the same, upright as mounted",
    ),
    feet=dict(count=0),
    engine=dict(
        body_color="#b9b2ab",
        face_color="#b9b2ab",
        top_color="#c4beb8",
        legend_color="#e9e9ea",
        top_roughness=0.3,
        top_metalness=0.9,
    ),
)
STEEL = dict(material="nickel-plated steel sheet", colour="#b9b2ab", finish="nickel, glossy, mirrors its surroundings")

# housing
face_ = [
    [1.05, 0.3],
    [76.4, 0.3],
    [76.4, 11.55],
    [67.7, 11.55],
    [67.7, 6.9],
    [67.8, 4.4],
    [66.7, 3.3],
    [12.2, 3.3],
    [10.9, 4.4],
    [9.8, 6.9],
    [9.8, 11.55],
    [1.05, 11.55],
]
wall = [
    [0.3, 45.1],
    [12.05, 45.1],
    [12.05, 9.0],
    [11.3, 9.0],
    [11.3, 6.1],
    [7.6, 6.1],
    [7.6, 9.0],
    [3.0, 9.0],
    [3.0, 6.6],
    [1.5, 6.6],
    [1.5, 9.0],
    [0.3, 10.2],
]
shell = [dict(xy=face_, h=0.5, at=[0, 0, 44.6]), bx(0.95, 76.55, 0.3, 0.8, 9.0, 45.1)]
for x, s in ((0.7, -1), (76.8, 1)):
    shell.append(dict(side=wall, w=0.5, at=[x, 0, 0]))
    for z in (40.9, 27.3, 11.4):
        shell.append(bx(x - 0.3 if s < 0 else x, x if s < 0 else x + 0.3, 11.2, 12.9, z - 0.6, z + 0.6))
        a, b = (0.4, 3.0) if s < 0 else (74.5, 77.1)
        shell.append(bx(a, b, 12.6, 12.9, z - 0.6, z + 0.6))
for x in (6.41, 71.41):
    shell.append(dict(cyl=[2.8, 3], at=[x, 6.1, 43.5], cut=True))
piece(
    "housing",
    "Housing: slit face with end tabs, both ends and rear plate folded from one sheet",
    "chassis",
    shell,
    FB,
    "fader",
    "body.housing",
    dims=dict(
        sheet=est(0.5, "edges of the end tabs in the photo of the slit face", 0.1),
        width=pub(77.5, "FIT"),
        screw_hole_spacing=pub(65, "FIT"),
        screw_hole_dia=FT(2.8),
        screw_thread=est(3.0, "maker: M3 style screw", 0.05),
        slit_long=FT(56.6),
        slit_wide=FT(3.9),
        end_wall_lower_edge_z=FB(9.0),
        front_tab_z=FB(6.1),
        rear_tab_z=FB(6.6),
    ),
    detail=[
        "The slit face is C-shaped: a strip along the rear and a tab at each end with an M3 hole; the lip of the cover closes the front half.",
        "The slit ends are slanted, not square.",
        "Three hooks at each end are bent over the edge of the cover sheet, 1.2 high, 2.5 long.",
        "Each end wall has two tabs at its lower edge; the green board stands out between them.",
        "Rear lower corner of the ends cut at 45 degrees.",
    ],
    refs=[
        ("B", "end wall with tabs and hooks, slit face", [330, 440, 520, 1290]),
        ("T", "slit, seams and end tabs"),
        ("D", "slit face from the upper left"),
        ("A", "hooks and outline from the front"),
    ],
    build=[
        "Fold face, ends and rear plate from 0.5 mm sheet.",
        "Cut the slit outline and two holes, cut the tabs of the ends.",
        "Bend the six hooks over the cover.",
    ],
    unknown=["rear plate: no picture from behind was found; drawn plain"],
    **STEEL,
)

# cover sheet: front plate, lip over the top, flange under it
lip = (
    [[7.2, 44.85], [11.55, 44.85]]
    + arc(11.55, 44.05, 0.8, 90, 0)[1:]
    + [[12.35, 9.55]]
    + arc(11.45, 9.55, 0.9, 0, -90)[1:]
    + [[1.75, 8.65]]
)
sidep = [[12.35, 43.9], [12.35, 9.55]] + arc(11.45, 9.55, 0.9, 0, -90)[1:] + [[1.75, 8.65]]
cover = [
    dict(side=strip(lip, 0.5), w=56.65, at=[38.68, 0, 0]),
    dict(side=strip(sidep, 0.5), w=9.9, at=[5.4, 0, 0]),
    dict(side=strip(sidep, 0.5), w=10.05, at=[72.02, 0, 0]),
]
cover += [
    bx(30.0, 31.1, 6.0, 13.0, 8.0, 9.35, cut=True),
    bx(35.3, 36.3, 6.0, 13.0, 8.0, 9.35, cut=True),
    dict(cyl=[3.3, 3], at=[38.7, 10.8, 37.1], axis=[0, 1, 0], cut=True),
]
piece(
    "cover",
    "Cover sheet under the label, bent back at the top and at the lower edge",
    "panel",
    cover,
    FA,
    "fader",
    "body.cover",
    tags=dict(d=FB),
    dims=dict(
        sheet=est(0.5, "same sheet as the housing", 0.1),
        lip_long=FA(56.65),
        lip_back_to_y=FB(7.2),
        flange_z=FB(8.65),
        tension_hole_dia=FA(3.3),
        cut_wide=FA(1.05),
    ),
    detail=[
        "The lip over the top forms the front edge of the slit.",
        "The flange along the lower edge reaches back to the board and mirrors it.",
        "Two cuts beside a small tongue in the flange, X 30.0 to 31.1 and 35.3 to 36.3.",
        "The screw for the fader tension is reached through the hole.",
    ],
    refs=[
        ("A", "cover round the label, hooks, lower edge", [290, 280, 1770, 1010]),
        ("B", "bends at the top and below"),
        ("T", "lip and seams"),
        ("D", "bright upper bend"),
    ],
    build=[
        "Bend a 0.5 mm sheet: lip 5.4 deep over the middle, plate, flange 10.6 deep.",
        "Cut the two notches in the flange and the hole.",
    ],
    **STEEL,
)
LX0, LX1, LZ0, LZ1 = 3.6, 73.75, 10.75, 42.3
piece(
    "label",
    "Printed label: names, quick start, dial marks",
    "label",
    [dict(bx(LX0, LX1, 12.6, 12.7, LZ0, LZ1)), dict(cyl=[3.5, 1], at=[38.7, 12.2, 37.1], axis=[0, 1, 0], cut=True)],
    FA,
    "fader",
    "body.label",
    tags=dict(d=E_("printed film", 0.05)),
    dims=dict(corner_r=FA(0.5), thickness=est(0.1, "printed film", 0.05), hole_dia=FA(3.5)),
    material="printed film",
    colour="#1a1819",
    finish="satin black, white and red print",
    detail=[
        "Upright when the knob is up; faces the DJ or is turned to the rear of the mixer.",
        "Sign, name and address in the upper left corner stay a blank zone.",
    ],
    refs=[
        ("A", "whole label straight on", [335, 335, 1715, 945]),
        ("L8", "left half close up"),
        ("L10", "instructions close up"),
        ("M2", "the same label drawn by the maker"),
    ],
    build=["Film 70.2 x 31.6 with one hole; print the texts of the plane 'label'."],
)

# circuit board
via = [(50.1, 5.6), (54.3, 6.0), (56.2, 6.0), (62.0, 7.9), (64.0, 6.9), (65.8, 6.1)]
board = [bx(2.0, 75.9, 0.75, 1.6, 0.0, 42.0), bx(2.6, 74.6, 1.6, 1.65, 0.05, 0.6, colour="#c9c7bd", metal=True)]
for x, z in via:
    board.append(dict(cyl=[1.3, 0.05], at=[x, 1.6, z], axis=[0, 1, 0], colour="#e4e6e0"))
    board.append(dict(cyl=[0.75, 0.07], at=[x, 1.6, z], axis=[0, 1, 0], colour="#1d2420"))
for x, z in ((3.7, 7.0), (68.2, 5.8)):
    board.append(
        dict(
            rz=[[0, 0], [0.75, 0], [0.55, 0.3], [0.2, 0.45], [0, 0.47]],
            at=[x, 1.6, z],
            axis=[0, 1, 0],
            colour="#c9c7bd",
            metal=True,
        )
    )


def solder(xs, z):
    return [
        dict(
            rz=[[0, 0], [0.8, 0], [0.35, 0.7], [0.3, 1.1], [0, 1.1]],
            at=[x, 0.75, z],
            axis=[0, -1, 0],
            colour="#a9a79e",
            metal=True,
        )
        for x in xs
    ]


board += solder([4.1 + 2 * i for i in range(5)], 2.25) + solder([51.6 + 2 * i for i in range(8)], 2.25)
piece(
    "board",
    "Circuit board, green, stands out below the housing",
    "panel",
    board,
    FA,
    "fader",
    "body.board",
    tags=dict(
        d=E_("board 0.85 thick in photo B; solder joints on its rear drawn 1.6 high, hidden", 0.6),
        h=E_("only the lower 9 mm are seen; upper edge hidden in the housing", 6),
    ),
    dims=dict(thickness=FB(0.85), stands_out=FA(9.0), front_face_y=FB(1.6)),
    material="glass epoxy board",
    colour="#1f7a4c",
    finish="green lacquer, glossy, white legends",
    detail=[
        "Tinned strip along the lower edge.",
        "White traces and six plated holes right of the 2-pin sockets.",
        "Legends J3, J2, J1, J4, SW1.",
    ],
    refs=[
        ("A", "band below the housing", [300, 960, 1760, 1190]),
        ("B", "board at an angle", [440, 960, 1430, 1260]),
        ("INSIDE", "both boards of the original Innofader"),
    ],
    build=["Board 73.9 wide, 0.85 thick; only its lower 9 mm are seen.", "Add holes, solder joints and the tinned strip."],
    unknown=[
        "how far the board runs up inside the housing (drawn 42 mm high)",
        "rear side: solder joints drawn after the usual joints of such sockets, hidden behind the card",
    ],
)


# sockets
def ph(x0, z0, n, pin0, across=False):
    """JST PH header, top entry, on the board; opening toward the DJ. across: turned so that its pins stand one above the other"""
    y0, y1, PIN = 1.6, 7.6, "#cfcabb"
    long_ = 2.0 * (n - 1) + 3.9
    if not across:
        S = [
            bx(x0, x0 + long_, y0, y1, z0, z0 + 4.5),
            bx(x0 + 0.8, x0 + long_ - 0.8, 3.2, 7.8, z0 + 0.65, z0 + 3.9, cut=True),
            bx(x0 + 3.2, x0 + long_ - 3.0, 3.6, 7.8, z0 - 0.1, z0 + 1.0, cut=True),
        ]
        for x in (x0 - 0.1, x0 + long_ - 0.9):
            S.append(bx(x, x + 1.0, 5.6, 7.8, z0 + 2.2, z0 + 3.3, cut=True))
        return S + [
            bx(pin0 + 2 * i - 0.25, pin0 + 2 * i + 0.25, 1.6, 6.5, z0 + 1.25, z0 + 1.75, colour=PIN, metal=True) for i in range(n)
        ]
    S = [
        bx(x0, x0 + 4.6, y0, y1, z0, z0 + long_),
        bx(x0 + 0.65, x0 + 3.95, 3.2, 7.8, z0 + 0.8, z0 + long_ - 0.8, cut=True),
        bx(x0 + 3.6, x0 + 4.8, 3.6, 7.8, z0 + 1.9, z0 + long_ - 1.9, cut=True),
    ]
    for z in (z0 - 0.1, z0 + long_ - 0.9):
        S.append(bx(x0 + 1.2, x0 + 2.3, 5.6, 7.8, z, z + 1.0, cut=True))
    return S + [
        bx(pin0 - 0.25, pin0 + 0.25, 1.6, 6.5, z0 + 1.6 + 2 * i, z0 + 2.1 + 2 * i, colour=PIN, metal=True) for i in range(n)
    ]


PHM = dict(material="polyamide", colour="#e3dfd6", finish="natural white, satin, slightly see-through")
piece(
    "socket_5pin",
    "5-pin socket J3 for the innoJUSTER",
    "socket",
    ph(2.1, 0.75, 5, 4.1),
    FA,
    "fader",
    "body.socket_j3",
    tags=dict(d=FB),
    look=dict(type="socket", style="jst_ph"),
    dims=dict(pitch=FA(2.0), pins=FA(5), depth=FA(4.5), stands_out=FB(6.0)),
    detail=[
        "Opening faces the DJ; wide opening in the lower long wall, notch in both ends.",
        "Empty in use unless the innoJUSTER is connected.",
    ],
    refs=[
        ("A", "socket at the left end", [330, 1080, 560, 1180]),
        ("B", "socket at an angle", [440, 1150, 730, 1290]),
        ("M2", "B: innoJUSTER control cable"),
    ],
    build=["Box 11.9 x 4.5 x 6 with its opening, two notches, five pins 0.5 mm square."],
    standard="JST PH type by shape and 2.0 mm pitch",
    **PHM,
)
piece(
    "socket_2pin",
    "2-pin socket J2 and J1, POWER I/O",
    "socket",
    ph(38.2, 0.95, 2, 41.0, True),
    FA,
    "fader",
    "body.socket_j2",
    tags=dict(d=FB),
    look=dict(type="socket", style="jst_ph"),
    dims=dict(pitch=FA(1.9), pins=FA(2), depth=FA(4.6), stands_out=FB(6.0)),
    detail=[
        "Turned 90 degrees: the wide opening of the long wall looks to the right.",
        "Shares power with Innofader Pro2 channel faders.",
    ],
    refs=[("A", "both sockets", [990, 1055, 1190, 1180]), ("B", "both at an angle"), ("M2", "E: POWER I/O")],
    build=["Box 4.6 x 5.9 x 6 with its opening, two pins."],
    standard="JST PH type by shape and pitch",
    **PHM,
)
P.place("socket_2pin", "body.socket_j1", *[FAB(v) for v in (46.25, 4.6, 0.95)], parent="fader")
piece(
    "socket_8pin",
    "8-pin socket J4 for the XF CABLE",
    "socket",
    ph(49.7, 0.75, 8, 51.65),
    FA,
    "fader",
    "body.socket_j4",
    tags=dict(d=FB),
    look=dict(type="socket", style="jst_ph"),
    dims=dict(pitch=FA(2.0), pins=FA(8), depth=FA(4.5), stands_out=FB(6.0)),
    detail=["Its plug stands in it when the unit is delivered."],
    refs=[("A", "socket with its plug", [1190, 1075, 1520, 1180]), ("B", "socket and plug at an angle"), ("M2", "F: XF CABLE")],
    build=["Box 17.9 x 4.5 x 6 with its opening, eight pins."],
    standard="JST PH type by shape and 2.0 mm pitch",
    **PHM,
)

# XF CABLE with both plugs
CC = ["#17171a", "#b3161c", "#17171a", "#3f9b46", "#d3ad16", "#17171a", "#3f9b46", "#d3ad16"]
plug = [bx(50.75, 66.55, 3.4, 9.6, 1.45, 4.55, r=0.15)] + [
    bx(51.6 + 2 * i - 0.75, 51.6 + 2 * i + 0.75, 8.6, 9.8, 1.9, 4.1, cut=True) for i in range(8)
]
cab = list(plug)


def smooth(q, m=4):
    """Catmull-Rom curve through the points"""
    R = []
    for i in range(len(q) - 1):
        p0, p1, p2, p3 = q[max(0, i - 1)], q[i], q[i + 1], q[min(len(q) - 1, i + 2)]
        for j in range(m):
            t = j / m
            R.append(
                [
                    r2(
                        0.5
                        * (2 * b1 + (c1 - a1) * t + (2 * a1 - 5 * b1 + 4 * c1 - d1) * t * t + (3 * b1 - a1 - 3 * c1 + d1) * t**3)
                    )
                    for a1, b1, c1, d1 in zip(p0, p1, p2, p3)
                ]
            )
    return R + [[r2(v) for v in q[-1]]]


MID = [(75.0, -6.8), (87.0, -11.0), (99.0, -12.0), (109.0, -8.0), (114.0, -0.5), (113.0, 7.5), (107.5, 14.0), (101.0, 18.6)]
TURN = [1, 1, 1, 0.95, 0.75, 0.2, -0.45, -0.95]  # the row of wires turns over on its way to the free plug
PCX, PCZ, PU = 90.6, 24.4, (0.62, 0.785)  # free plug: middle, direction of its row
PN = (PU[1], -PU[0])  # side where the wires leave
for i, code in enumerate(CC):
    x, k = 51.6 + 2 * i, (i - 3.5) * 1.0
    q = [[x, 8.7, 3.0], [x - 0.4, 12.0, 2.6], [x + 0.6, 15.0, 0.8 - 0.1 * i]]
    for j, (px_, pz_) in enumerate(MID):
        u0, u1 = MID[max(0, j - 1)], MID[min(len(MID) - 1, j + 1)]
        m = math.hypot(u1[0] - u0[0], u1[1] - u0[1])
        nx, nz = (u1[1] - u0[1]) / m, -(u1[0] - u0[0]) / m  # outer side of the loop
        q.append([px_ + nx * k * TURN[j], 16.0 + 1.6 * (1 - abs(TURN[j])) * (1 if i % 2 else -1), pz_ + nz * k * TURN[j]])
    e_ = (3.5 - i) * 2.0
    q += [
        [PCX + PU[0] * e_ + PN[0] * 5.0, 16.0, PCZ + PU[1] * e_ + PN[1] * 5.0],
        [PCX + PU[0] * e_ + PN[0] * 2.6, 16.0, PCZ + PU[1] * e_ + PN[1] * 2.6],
    ]
    cab.append(dict(path=smooth(q), dia=1.5, colour=code))
rim = lambda half, n0, n1: [
    [r2(PCX + PU[0] * e + PN[0] * n), r2(PCZ + PU[1] * e + PN[1] * n)]
    for e, n in ((-half, n0), (half, n0), (half, n1), (-half, n1))
]
cab.append(dict(pts=rim(7.9, -3.1, 3.1), d=3.1, at=[0, 16.0, 0]))
for i in range(8):
    e = (3.5 - i) * 2.0
    cab.append(
        dict(
            pts=[[r2(a_ + PU[0] * e), r2(b_ + PU[1] * e)] for a_, b_ in rim(0.45, -1.9, 1.3)],
            d=0.1,
            at=[0, 17.58, 0],
            colour="#8e8a80",
        )
    )
piece(
    "xf_cable",
    "XF CABLE, eight wires, a plug at both ends",
    "cable",
    cab,
    lambda v: photo(
        v, "K", "course and length in two shop photos, solved cameras; plug in the socket from the straight photo", 1.5
    ),
    "fader",
    "xf_cable",
    tags=dict(d=E_("depth of the hanging loop: not readable", 5)),
    dims=dict(
        free_length=photo(105, "K", "along the middle wire, plug to plug", 10),
        wire_dia=FA(1.5),
        wire_pitch=FA(2.0),
        plug_w=FA(15.8),
        plug_d=FA(3.1),
        wires=FA(8),
    ),
    material="PVC wires, polyamide plugs",
    colour="#e3dfd6",
    finish="wires satin, plugs natural white",
    detail=[
        "Colours from the left at the unit: black, red, black, green, yellow, black, green, yellow.",
        "Wires carry a small black print.",
        "Plugs into the adapter for the mixer, or into the innoJUSTER.",
    ],
    motion=dict(kind="flexible"),
    refs=[
        ("A", "plug in the socket, colours", [1190, 1060, 1720, 1360]),
        ("K", "whole cable and its free plug", [185, 300, 400, 465]),
        ("D", "whole cable from the upper left", [250, 800, 540, 990]),
        ("T", "wires at the unit"),
    ],
    build=["Two plugs, eight wires 1.5 mm side by side; let them hang in a loop to the lower right."],
    unknown=["bend of the cable is free; drawn as in the shop photos"],
)


# trimmers
def trimmer(cx):
    cz, F, S = 3.9, 7.3, []
    S.append(bx(cx - 2.85, cx + 2.85, 1.6, F, 1.1, 6.9, r=0.25))
    S.append(bx(cx - 3.4, cx + 3.4, 1.6, F - 0.25, 1.9, 5.0, r=0.25))
    S.append(dict(cyl=[3.6, 0.5], at=[cx, F - 0.4, cz], axis=[0, 1, 0], cut=True))
    for i in range(11):
        t = math.radians(-125 + 25 * i)
        S.append(
            dict(
                box=[0.3, 0.55, 0.6],
                at=[r2(cx + 2.3 * math.sin(t)), r2(F - 0.12), r2(cz + 2.3 * math.cos(t))],
                axis=[0, 1, 0],
                turn=-125 + 25 * i,
                cut=True,
            )
        )
    S.append(dict(cyl=[3.35, 0.55], at=[cx, F - 0.55, cz], axis=[0, 1, 0], colour="#e2c614"))
    S.append(bx(cx - 1.35, cx + 1.35, F - 0.45, F + 0.2, cz - 0.28, cz + 0.28, cut=True))
    S.append(bx(cx - 0.28, cx + 0.28, F - 0.45, F + 0.2, cz - 1.35, cz + 1.35, cut=True))
    S.append(bx(cx - 1.35, cx + 1.35, F - 0.5, F - 0.4, cz - 0.28, cz + 0.28, colour="#b99d10"))
    S.append(bx(cx - 0.28, cx + 0.28, F - 0.5, F - 0.4, cz - 1.35, cz + 1.35, colour="#b99d10"))
    for i in range(11):
        t = math.radians(-125 + 25 * i)
        S.append(
            dict(
                box=[0.28, 0.53, 0.05],
                at=[r2(cx + 2.3 * math.sin(t)), r2(F - 0.12), r2(cz + 2.3 * math.cos(t))],
                axis=[0, 1, 0],
                turn=-125 + 25 * i,
                colour="#1a559c",
            )
        )
    return S


piece(
    "trimmer",
    "Dial CUT, CURVE, CUT: blue trimmer with yellow cross-slot rotor",
    "knob",
    trimmer(18.05),
    FA,
    "fader",
    "body.dial_cut_left",
    tags=dict(d=FB),
    look=dict(type="knob", style="trimmer"),
    dims=dict(
        rotor_dia=FA(3.35),
        body_w=FA(6.8),
        top_w=FA(5.7),
        slot_w=FA(0.56),
        slot_l=FA(2.7),
        scale_marks=FA(11),
        scale_step_deg=FA(25),
        turn_deg=est(250, "first to last scale mark", 10),
    ),
    material="plastic",
    colour="#2a79c5",
    finish="blue, matt; rotor yellow, satin",
    motion=dict(kind="rotate", axis="toward the DJ", range_deg=est(250, "first to last scale mark", 10)),
    detail=[
        "Eleven sunk scale marks round the rotor.",
        "The slot arm with an arrow point shows the setting: right, up, right as delivered.",
        "Trimmer maker's name is embossed on the lower side wall: leave blank.",
        "Turned with the mini screwdriver of the kit.",
    ],
    refs=[("A", "three trimmers", [560, 1040, 990, 1185]), ("B", "trimmers at an angle"), ("M2", "C and D: CUT and CURVE")],
    build=["Blue body with lugs at both sides, sunk ring with 11 marks, yellow rotor with a cross slot."],
    unknown=["type number of the trimmer"],
)
for x, n in ((25.7, "curve"), (33.7, "cut_right")):
    P.place("trimmer", f"body.dial_{n}", *[FAB(v) for v in (x, 4.45, 1.1)], parent="fader")

studs = [dict(cyl=[1.15, 0.35], at=[x, 5.15, z], axis=[0, 1, 0], colour="#2b2928") for x in (70.0, 74.1) for z in (1.95, 6.0)]
piece(
    "calibrate",
    "CALIBRATE button (tact switch)",
    "button",
    [bx(68.95, 75.05, 1.6, 4.9, 0.95, 6.95, r=0.2), bx(69.2, 74.8, 4.9, 5.2, 1.25, 6.65, colour="#a9a6a4", metal=True)]
    + studs
    + [
        dict(cyl=[3.75, 0.05], at=[71.95, 5.2, 4.0], axis=[0, 1, 0], colour="#1f1c1b"),
        dict(cyl=[3.5, 1.55], at=[71.95, 5.2, 4.0], axis=[0, 1, 0], colour="#5b4a44", bevel=0.15),
    ],
    FA,
    "fader",
    "body.calibrate",
    tags=dict(d=FB),
    look=dict(type="button", style="tact"),
    dims=dict(plunger_dia=FA(3.5), plunger_front_y=FB(6.75), body=FA(6.0)),
    material="plastic body, brushed steel plate",
    colour="#26262a",
    finish="black, steel plate brushed, plunger brown satin",
    motion=dict(kind="press", axis="toward the board", travel_mm=est(0.25, "usual for 6 mm tact switches", 0.1)),
    detail=["Four round black studs in the corners of the steel plate."],
    refs=[
        ("A", "right end of the board", [1535, 1050, 1690, 1185]),
        ("B", "at an angle", [1290, 920, 1430, 1040]),
        ("M2", "G: CALIBRATE"),
    ],
    build=["Switch body 6 x 6, steel plate, four studs, round plunger."],
)
card = [[0.15, 24.0], [0.15, 11.5], [-1.9, 9.4], [-3.5, -0.4]]
piece(
    "card",
    "Insulating card behind the board",
    "other",
    [dict(side=strip(card, 0.15), w=74.4, at=[38.75, 0, 0], alpha=0.85)],
    N("B", "both ends of the card at the left end, solved camera", 0.6),
    "fader",
    "body.card",
    tags=dict(
        w=E_("left end seen; drawn as wide as the board", 1), h=E_("lower 10 mm seen, upper edge hidden in the housing", 6)
    ),
    dims=dict(
        thickness=est(0.15, "thin film, its edge cannot be read", 0.08),
        stands_off_at_edge=photo(3.5, "B", "behind the rear face", 0.6),
    ),
    material="fibre card or film (est)",
    colour="#c99a86",
    finish="pinkish brown, matt",
    detail=["Keeps the solder joints of the board away from metal of the mixer; stands out to the rear toward its lower edge."],
    refs=[
        ("B", "card behind the board", [380, 1080, 460, 1260]),
        ("A", "its edge left of and below the board", [310, 1100, 345, 1190]),
    ],
    build=["Film 74 wide, bent once at the lower edge of the housing."],
    unknown=["height above the edge of the housing: hidden on the rear, drawn to Z 24"],
)

# stem, carriage, rods, stoppers, tension screw
XS = 38.75
c = 1.7
tip = (
    [[XS - 3.95, 38.0], [XS + 3.95, 38.0], [XS + 3.95, 56.85 - c]]
    + arc(XS + 3.95 - c, 56.85 - c, c, 0, 90)[1:]
    + arc(XS - 3.95 + c, 56.85 - c, c, 90, 180)
)
piece(
    "stem",
    "Fader stem",
    "lever",
    [dict(pts=tip, d=1.0, at=[0, 5.7, 0])],
    FA,
    "fader",
    "stem",
    tags=dict(d=FB, h=E_("11.75 above the slit face is measured; the length inside is hidden", 6)),
    dims=dict(width=pub(8, "FIT"), thickness=FB(1.0), above_face=FA(11.75), corner_r=FA(1.7)),
    material="nickel-plated steel",
    colour="#b3aaa2",
    finish="nickel, satin",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    detail=["Flat strip with two round upper corners, no holes in the part that is seen."],
    refs=[
        ("A", "bare stem straight on", [560, 100, 720, 290]),
        ("B", "stem at an angle", [900, 170, 1050, 400]),
        ("FIT", "stem width 8 mm, travel 41 mm"),
    ],
    build=["Strip 7.9 x 1.0, round the upper corners."],
    unknown=["length inside the housing"],
)
IN_ = lambda v: est(
    v, "inside the closed housing; shape from the maker's photo of the original Innofader, size from the room there is", 2.0
)
piece(
    "carriage",
    "Carriage with the stem",
    "other",
    [bx(XS - 7, XS + 7, 2.6, 10.6, 33.2, 41.6, r=0.4), bx(XS - 1.5, XS + 1.5, 2.2, 11.0, 34.0, 40.8, r=0.3)],
    IN_,
    "fader",
    "carriage",
    material="acetal plastic (est)",
    colour="#141416",
    finish="black, smooth",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    detail=["Dark top is seen in the slit beside the stem."],
    refs=[
        ("INSIDE", "carriage on its rod"),
        ("INSIDE2", "carriage close up"),
        ("FEEL", "maker's text"),
        ("D", "dark carriage in the slit"),
    ],
    build=["Block with bores for the rods; the stem is clamped in it."],
    unknown=["true shape in the Pro 2: no picture of an opened one was found"],
)
piece(
    "rods",
    "Guide rods",
    "other",
    [dict(cyl=[3.0, 75.6], at=[0.95, y, 37.4], axis=[1, 0, 0]) for y in (4.4, 8.6)],
    IN_,
    "fader",
    "rods",
    material="polished steel",
    colour="#8f9194",
    finish="polished, a film of oil",
    refs=[("INSIDE", "polished rod"), ("FEEL", "maker's text on the rails"), ("LUBE", "lubricating the rods through the slit")],
    build=["Two round rods from end wall to end wall."],
    unknown=["diameter, number and place"],
)
piece(
    "stopper",
    "Rubber stopper at the end of a rod",
    "ring",
    [dict(rz=[[1.5, 0], [2.9, 0], [2.9, 3.0], [1.5, 3.0], [1.5, 0]], at=[0.95, y, 37.4], axis=[1, 0, 0]) for y in (4.4, 8.6)],
    IN_,
    "fader",
    "stoppers_left",
    material="silicone rubber",
    colour="#d2332f",
    finish="red, matt",
    detail=["Maker: screws of 8 mm must not go straight into the fader, they would press on these stoppers."],
    refs=[("INSIDE", "red stopper on the rod"), ("HELP", "maker's text on screw length")],
    build=["Ring 3 mm thick on each rod."],
    unknown=["size"],
)
P.place("stopper", "stoppers_right", *[IN_(v) for v in (75.05, 6.5, 34.5)], parent="fader")
TS = lambda v: est(v, "only a dark screw head in a green ring is seen through the hole", 0.8)
P.part(
    "tension_screw",
    "Tension screw behind the hole of the label",
    "screw",
    dict(dia=TS(2.9), h=TS(4.4)),
    look=dict(type="screw", style="slotted"),
    profile=dict(
        solids=[
            dict(rz=[[0, 0], [1.0, 0], [1.0, 3.2], [1.45, 3.2], [1.45, 4.4], [0, 4.4]]),
            dict(box=[3.4, 0.5, 1.0], at=[0, 0, 3.8], cut=True),
        ],
        c="est",
        src="A",
        tol=0.8,
        base="tip of the thread",
    ),
    material="steel",
    colour="#4c4a48",
    finish="dark",
    motion=dict(kind="rotate", axis="toward the DJ"),
    detail=["Right turn: more tension, left turn: less."],
    refs=[("A", "hole beside TENSION ADJUST", [930, 380, 1030, 480]), ("L11", "hole close up"), ("M2", "A: TENSION ADJUST")],
    build=["Small slotted screw, head 4 mm behind the label."],
    unknown=["true size and slot"],
)
P.place("tension_screw", "body.tension_screw", FA(38.7), TS(5.9), FA(37.1), axis=(0, 1, 0), parent="fader")
piece(
    "tension_ring",
    "Green ring round the tension screw (edge of the inner board)",
    "ring",
    [dict(rz=[[1.45, 0], [3.6, 0], [3.6, 0.8], [1.45, 0.8], [1.45, 0]], at=[38.7, 10.9, 37.1], axis=[0, 1, 0])],
    lambda v: est(v, "a green edge is seen just inside the hole", 0.8),
    "fader",
    "body.tension_ring",
    material="glass epoxy board",
    colour="#1f7a4c",
    finish="green lacquer",
    refs=[("A", "green ring in the hole", [930, 380, 1030, 480]), ("INSIDE", "second board of the original Innofader")],
    build=["Ring 0.8 thick right behind the cover."],
    unknown=["size of the inner board it belongs to"],
)

# knob
KNW, KNT, KND, KNH, KZ = 10.9, 6.65, 18.8, 13.7, 50.2


def knob_solids(line="#b3202a", cap="#1d1d20", raise_=0.0):
    front = [
        [-KNW / 2, 0],
        [KNW / 2, 0],
        [KNT / 2 + 0.35, KNH - 1.6],
        [KNT / 2 - 0.05, KNH - 0.75],
        [KNT / 2 - 0.75, KNH - 0.15],
        [KNT / 2 - 1.3, KNH],
        [-KNT / 2 + 1.3, KNH],
        [-KNT / 2 + 0.75, KNH - 0.15],
        [-KNT / 2 + 0.05, KNH - 0.75],
        [-KNT / 2 - 0.35, KNH - 1.6],
    ]
    side = [
        [-KND / 2, 0],
        [KND / 2, 0],
        [KND / 2 - 0.25, KNH - 1.0],
        [KND / 2 - 0.5, KNH - 0.3],
        [KND / 2 - 1.0, KNH],
        [-KND / 2 + 1.0, KNH],
        [-KND / 2 + 0.5, KNH - 0.3],
        [-KND / 2 + 0.25, KNH - 1.0],
    ]
    S = [
        dict(pts=front, d=30, within=dict(side=side, w=30)),
        dict(pts=[[-KNW / 2 + 1.2, -0.01], [KNW / 2 - 1.2, -0.01], [2.85, 9.5], [-2.85, 9.5]], d=KND - 2.4, cut=True),
        dict(box=[1.0, 30, 0.35], at=[0, 0, KNH - 0.3], cut=True),
        dict(box=[1.0, 1, 30], at=[0, KND / 2 + 0.05, 0], cut=True),
        dict(box=[1.0, 1, 30], at=[0, -KND / 2 - 0.05, 0], cut=True),
        dict(box=[0.9, KND - 1.2, 0.2], at=[0, 0, KNH - 0.3], colour=line),
        dict(box=[0.9, 0.2, KNH - 1], at=[0, KND / 2 - 0.6, 0], colour=line),
        dict(box=[0.9, 0.2, KNH - 1], at=[0, -KND / 2 + 0.6, 0], colour=line),
        dict(box=[4.4, 10.4, 9.3], at=[0, 0, 0.4]),
        dict(box=[8.1, 1.3, 7.2 - raise_], at=[0, 0, 0.2], cut=True),
    ]
    return S


KN = lambda v: photo(v, "D", "fitted to its corners in four solved shop photos", 0.3)
KNK = dict(
    material="ABS (est)",
    colour="#1d1d20",
    finish="fine satin grain; the red line lies in a shallow groove over front, top and back",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
)


def knob_part(id, name, raise_, more, refs, unk):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=KN(KNW),
                d=photo(KND, "D", "fitted to its corners in four solved shop photos", 0.5),
                h=KN(KNH),
                color="#1d1d20",
                line=True,
                line_color="#b3202a",
            )
        ),
        look=dict(type="crossfader"),
        dims=dict(
            top_w=KN(KNT),
            line_w=photo(0.9, "C", "line on the front, solved camera", 0.15),
            hollow_deep=est(9.5, "open from below, the depth is in shadow", 2.0),
            stem_slot_w=est(1.3, "takes the 1.0 mm stem", 0.3),
            stem_slot_l=est(8.1, "takes the 8 mm stem", 0.3),
        ),
        profile=dict(
            solids=knob_solids(raise_=raise_)
            + ([dict(cyl=[2.0, 0.06], at=[-3.3, 0, 9.4], axis=[0, 0, -1], colour="#c9cbcc", metal=True)] if raise_ else []),
            c="photo",
            src="D",
            tol=0.4,
            base="lower edge",
        ),
        detail=more,
        refs=refs,
        build=[
            "Body shared by the front outline and the side outline.",
            "Hollow it from below, 1.2 mm walls, stem socket in the middle.",
            "Cut the groove and lay the red line in it.",
        ],
        unknown=unk,
        **KNK,
    )


knob_part(
    "knob",
    "Innofader knob, black with a red line",
    0.0,
    ["Leaning ends, nearly upright long sides, rounded upper edges.", "Hollow from below with a socket for the stem."],
    [
        ("D", "knob from the upper left", [85, 690, 185, 805]),
        ("C", "front of the knob", [130, 210, 270, 365]),
        ("T", "knob from above", [250, 365, 325, 500]),
        ("SHEET", "Original Fader Knob: open underside", [370, 625, 475, 710]),
    ],
    ["ribs inside"],
)
P.place(
    "knob",
    "knob",
    photo(XS, "A", "carriage drawn in the middle of its travel", 0.5),
    photo(5.9, "D", "middle of the knob above the slit", 0.8),
    photo(KZ, "D", "lower edge in four solved photos", 0.4),
    parent="stem",
)
P.control_of(
    ["stem", "carriage", "knob"],
    "fader.crossfader",
    (photo(XS, "A", "middle of the travel", 0.5), photo(5.7, "B", "stem", 0.3)),
    "fader",
    "Crossfader: stem with carriage and knob",
    "crossfader",
    src="A",
    cap=dict(w=KNW, d=KND, h=round(KNH + KZ - 45.1, 2), color="#1d1d20", line=True, line_color="#b3202a"),
    slot=dict(y=5.1, x0=10.9, x1=67.8, w=3.9),
    travel_mm=41,
    motion=dict(kind="slide", axis="x", travel_mm=41),
)
# --------------------------------------------------------------------------------------------- 4. THE BOX: PLATES, SCREWS, CABLES, ADAPTERS
UNITS["box"] = (0.0, 0.0, 0.0)
PL = N(
    "ALL",
    "four plates flat in one photo, one solved camera, 65 mm screw spacing as scale; width also from the maker's sheet",
    0.4,
)
SH = lambda how, tol: N("SHEET", how, tol)
BOX = dict(shown=False)
ZINC = dict(material="zinc-plated steel", colour="#8f8e84", finish="zinc, satin, edges brighter")


def csk(x, y, d, D_o, t):
    return dict(
        rz=[[0, -1], [d / 2, -1], [d / 2, max(0.1, t - (D_o - d) / 2)], [D_o / 2, t], [D_o / 2, t + 1], [0, t + 1]],
        at=[x, y, 0],
        cut=True,
    )


def hole(x, y, d, z=-1, h=9):
    return dict(cyl=[d, h], at=[x, y, z], cut=True)


def slotcut(x, y, l, w, r=None, z=-1, h=9):
    return dict(box=[l, w, h], r=r2(w / 2 - 0.02 if r is None else r), at=[x, y, z], cut=True)


T_ = 1.5
THICK = est(T_, "side face of the DJM-800 plate at its near end in the photo; not measurable better", 0.4)

PX, PY = 0.0, 70.0
pl = lambda cx, cy: (lambda S: [dict(q, at=[r2(q["at"][0] + cx), r2(q["at"][1] + cy), q["at"][2]]) for q in S])


def plate(id, name, cx, cy, S, dims, detail, crop, sheetcrop, build, note=()):
    piece(
        id,
        name,
        "panel",
        pl(cx, cy)(S),
        PL,
        "box",
        f"box.{id}",
        shown=False,
        tags=dict(
            h=E_("sheet 1.5 (and the step of the DJM-900 plate) seen only at the near ends", 1.2 if id == "plate_djm900" else 0.4)
        ),
        dims=dict(thickness=THICK, screw_spacing=pub(65, "FIT"), **dims),
        detail=detail,
        refs=[("ALL", "plate lying flat", crop), ("SHEET", "the plate on its own", sheetcrop)],
        build=build,
        unknown=list(note),
        **ZINC,
    )


# y of a plate: its screw line = 0, the wide side toward +y
plate(
    "plate_djm800",
    "Plate for Pioneer DJM-800",
    62,
    80,
    [dict(box=[117.2, 21.9, T_], r=2.5, at=[0, 3.35, 0]), slotcut(0, 0, 56.1, 3.4, 0.2)]
    + [csk(x, 0, 3.4, 5.1, T_) for x in (-32.5, 32.5)]
    + [
        hole(-54.1, 0, 4.6),
        hole(54.1, 0, 4.6),
        hole(-54.1, 8.8, 3.45),
        slotcut(54.15, 8.8, 4.7, 3.5),
        hole(-40.15, 0, 3.5),
        slotcut(40.15, 0, 4.6, 3.4),
    ],
    dict(
        slit_long=PL(56.1),
        slit_wide=PL(3.4),
        end_holes_spacing=PL(108.2),
        side_holes_off_line=PL(8.8),
        mid_holes_spacing=PL(80.3),
        corner_r=PL(2.5),
        edge_to_screw_line=PL(7.6),
    ),
    [
        "Row of screws lies 7.6 mm from one long edge and 14.3 mm from the other.",
        "At one end round holes, at the other end two of them are oval to adjust.",
        "Both screw holes for the fader are countersunk.",
        "Slit with square ends.",
    ],
    [845, 385, 1015, 885],
    [920, 798, 1225, 864],
    ["Cut 117.2 x 21.9 with 2.5 mm corners from 1.5 mm sheet.", "Cut the slit, eight holes, countersink two."],
)
Hs = 2.2
line9 = [[-64.8, Hs + 0.75], [-50.65, Hs + 0.75], [-39.35, 0.75], [39.35, 0.75], [50.65, Hs + 0.75], [64.8, Hs + 0.75]]
plate(
    "plate_djm900",
    "Plate for Pioneer DJM-900, ends stepped",
    65,
    112,
    [dict(pts=strip(line9, T_), d=17.1, at=[0, 0, 0]), slotcut(0, 0, 55.3, 3.8)]
    + [csk(x, 0, 4.0, 6.3, T_) for x in (-32.5, 32.5)]
    + [hole(x, 0, 4.35) for x in (-55.1, 55.1)]
    + [hole(x, 0, 3.3) for x in (-61.25, 61.25)],
    dict(
        slit_long=PL(55.3),
        slit_wide=PL(3.8),
        step=est(Hs, "from the perspective of the ends in one photo: 0.9 to 3.3", 1.2),
        inner_fold_x=PL(39.35),
        outer_fold_x=PL(50.65),
        big_holes_spacing=PL(110.2),
        small_holes_spacing=PL(122.5),
    ),
    [
        "Middle lies lower than the ends, seen from the side of the countersinks; the slopes are 11.3 mm long.",
        "Slit with round ends, two holes at each end 4.35 and 3.3 mm.",
    ],
    [965, 355, 1115, 912],
    [905, 500, 1250, 578],
    ["Cut 129.6 x 17.1, bend four folds.", "Cut the slit and six holes, countersink two."],
    ["height of the step: only one usable photo"],
)
plate(
    "plate_rane",
    "Plate for Rane TTM",
    40,
    142,
    [dict(box=[78.8, 22.35, T_], r=0.3, at=[0, 3.75, 0]), slotcut(0, 0, 55.4, 3.2, 0.2)]
    + [csk(x, 0, 3.4, 5.2, T_) for x in (-32.5, 32.5)]
    + [hole(x, 10.0, 3.0) for x in (-35.0, 35.0)],
    dict(
        slit_long=PL(55.4),
        slit_wide=PL(3.2),
        small_holes_spacing=PL(70.0),
        small_holes_off_line=PL(10.0),
        edge_to_screw_line=PL(7.4),
    ),
    [
        "Screw row lies 7.4 mm from one long edge.",
        "Two small holes for the tiny black screws, 10 mm beside the screw row.",
        "Square corners, slit with square ends.",
    ],
    [1090, 412, 1265, 748],
    [968, 598, 1170, 658],
    ["Cut 78.8 x 22.35, slit, two countersunk and two small holes."],
)
plate(
    "plate_stanton",
    "Plate for Stanton and Allen & Heath",
    48,
    172,
    [dict(box=[95.1, 21.1, T_], r=0.3, at=[0, 0, 0]), slotcut(0, 0, 57.5, 2.9, 0.2)]
    + [csk(x, 0, 4.0, 6.6, T_) for x in (-32.5, 32.5)]
    + [slotcut(x, 0, 6.4, 4.5) for x in (-42.4, 42.4)]
    + [slotcut(x, 0, 8.3, 6.5, z=0.7) for x in (-42.4, 42.4)],
    dict(slit_long=PL(57.5), slit_wide=PL(2.9), oval_spacing=PL(84.8), oval=PL(6.4), oval_countersink=PL(8.3)),
    ["All holes lie on the middle line; the slit runs up to the countersinks.", "Two oval countersunk holes at the ends."],
    [1190, 405, 1385, 808],
    [945, 698, 1192, 760],
    ["Cut 95.1 x 21.1, slit, two round and two oval countersunk holes."],
)


# screws, washers
def screw(id, name, L, head, mat, code, fin, style, refs, detail, n, at, src_):
    q = src_
    hh = (head - 3.0) / 2 + 0.1
    S = [dict(rz=[[0, 0], [1.2, 0], [1.5, 0.35], [1.5, r2(L - hh)], [head / 2, r2(L - 0.1)], [head / 2, L], [0, L]])]
    if style == "slotted":
        S.append(dict(box=[8, 0.8, 1.2], at=[0, 0, r2(L - 0.8)], cut=True))
    else:
        S += [
            dict(box=[3.2, 0.7, 2], at=[0, 0, r2(L - 1.3)], cut=True),
            dict(box=[0.7, 3.2, 2], at=[0, 0, r2(L - 1.3)], cut=True),
        ]
    P.part(
        id,
        name,
        "screw",
        dict(dia=q(head), h=pub(L, "HELP") if id != "screw_standard" else q(L)),
        look=dict(type="screw", style=style),
        dims=dict(thread=pub(3, "FIT")),
        profile=dict(solids=S, c="photo", src="SHEET", tol=0.5, base="tip of the thread"),
        material=mat,
        colour=code,
        finish=fin,
        refs=refs,
        detail=detail,
        build=["Turn head and shaft with a 90 degree cone, cut the recess."],
    )
    for i in range(n):
        P.place(
            id,
            f"box.{id}_{i + 1}",
            *[FREE(v) for v in (at[0], at[1] + 10 * i, 3.0)],
            axis=(1, 0, 0),
            parent="box",
            shown=False,
            note="loose in the box, place is free",
        )


SQ = SH("scaled by the M3 thread in the same photo", 0.5)
screw(
    "screw_insulated",
    "Insulated screw M3 x 6, black, flat head, slotted",
    6.0,
    5.8,
    "polyamide (maker: insulated screw)",
    "#1a1a1c",
    "black, satin",
    "slotted",
    [("SHEET", "2x insulated screws", [375, 935, 445, 995]), ("SCREWS", "insulated screws"), ("FIT", "M3 screws")],
    ["Length by the fitting guide of the maker; one photo reads 6.2 to 7."],
    2,
    (-60, 80),
    SQ,
)
screw(
    "screw_long",
    "Long screw M3 x 8, silver, flat head",
    8.0,
    5.8,
    "steel, nickel-plated",
    "#a39d8c",
    "nickel",
    "phillips",
    [("SHEET", "2x long screws", [375, 1008, 425, 1062]), ("HELP", "8 mm screws: never without a plate or washers")],
    ["Only for use through a plate or with washers."],
    2,
    (-60, 105),
    SQ,
)
screw(
    "screw_standard",
    "Standard screw M3, short, silver, flat head",
    6.0,
    5.8,
    "steel, nickel-plated",
    "#a39d8c",
    "nickel",
    "phillips",
    [("SHEET", "2x standard screws", [378, 1280, 430, 1342]), ("FIT", "M3 screws")],
    ["Length read in the photo, scaled by its thread: 6 mm with the head."],
    2,
    (-60, 130),
    SQ,
)
screw(
    "screw_mini",
    "Mini screw 5 mm, black, flat head",
    5.0,
    5.4,
    "steel, black",
    "#1b1b1f",
    "black oxide",
    "phillips",
    [("SHEET", "6x 5mm mini screws", [295, 1100, 505, 1135]), ("HELP", "tiny black screws for the Rane and Pioneer plates")],
    ["For the Rane and Pioneer plates."],
    6,
    (-60, 155),
    SQ,
)
WQ = SH("scaled by the 5 mm mini screws beside it", 0.6)
P.part(
    "washer",
    "Washer 0.5 mm, self-adhesive",
    "ring",
    dict(dia=WQ(9.0), h=pub(0.5, "HELP")),
    look=dict(type="ring"),
    dims=dict(hole_dia=WQ(3.4)),
    profile=dict(
        solids=[
            dict(rz=[[1.7, 0], [4.5, 0], [4.5, 0.42], [1.7, 0.42], [1.7, 0]]),
            dict(rz=[[1.7, 0.42], [4.5, 0.42], [4.5, 0.5], [1.7, 0.5], [1.7, 0.42]], colour="#d9d5c6"),
        ],
        c="photo",
        src="SHEET",
        tol=0.6,
        base="red face",
    ),
    material="vulcanised fibre with adhesive film",
    colour="#8f3a26",
    finish="red-brown, matt; the other face white backing paper",
    detail=[
        "Lowers the fader by 0.5 mm each and insulates it.",
        "Backing paper carries a red print of the tape maker on one unit.",
    ],
    refs=[
        ("SHEET", "12x 0.5mm washers, both faces", [280, 1138, 510, 1228]),
        ("ALL", "washers in their bag", [880, 200, 1090, 360]),
        ("HELP", "0.5 mm thick"),
    ],
    build=["Ring 9.0 / 3.4, 0.42 fibre and a thin backing on top."],
)
for i in range(12):
    P.place(
        "washer",
        f"box.washer_{i + 1}",
        *[FREE(v) for v in (-90 + 12 * (i % 2), 80 + 12 * (i // 2), 0)],
        parent="box",
        shown=False,
        note="loose in the box, place is free",
    )

# knob, tools, printed matter
knob_part(
    "knob_high",
    "Second knob, sits 1.2 mm higher",
    1.2,
    ["Same outside; a silver dot inside marks it.", "Its stem socket ends 1.2 mm earlier, so the knob stands 1.2 mm higher."],
    [("SHEET", "1.2mm higher fader knob", [365, 735, 465, 815]), ("HELP", "maker: silver dot, 1.2 mm higher")],
    ["ribs inside", "exact place of the silver dot"],
)
P.place("knob_high", "box.knob_high", *[FREE(v) for v in (-85, 170, 0)], parent="box", shown=False)
KS = SH("scaled by the knob in the same photo", 3.0)
piece(
    "lube_nozzle",
    "Lube application tube",
    "other",
    [dict(rz=[[0.4, 0], [0.9, 0], [0.9, 21], [0.4, 21], [0.4, 0]], at=[-120, 80, 0.9], axis=[1, 0, 0])],
    SH("scaled by the knob in the same photo", 1.0),
    "box",
    "box.lube_nozzle",
    shown=False,
    material="plastic tube",
    colour="#1b1b1d",
    finish="black, satin",
    refs=[("SHEET", "Lube application tube", [362, 865, 465, 885]), ("HELP", "maker's text on lubricating")],
    build=["Thin tube 1.8 outside, 21 long."],
    unknown=["bore"],
)
piece(
    "lube_tube",
    "Tube of contact lubricant",
    "other",
    [
        dict(
            rz=[[0, 0], [2.0, 0], [2.2, 9.4], [2.7, 9.8], [2.7, 15.5], [0, 15.5]],
            at=[-190, 100, 6.0],
            axis=[1, 0, 0],
            colour="#e6e2d6",
        ),
        dict(cyl=[3.6, 3.5], at=[-174.5, 100, 6.0], axis=[1, 0, 0]),
        dict(
            xy=[
                [-171, 93.5],
                [-169, 92.0],
                [-146, 92.0],
                [-133, 91.0],
                [-133, 109.0],
                [-146, 108.0],
                [-169, 108.0],
                [-171, 106.5],
            ],
            h=6.0,
            at=[0, 0, 3.0],
        ),
        dict(xy=[[-133, 91.0], [-127, 91.0], [-127, 109.0], [-133, 109.0]], h=0.8, at=[0, 0, 5.6], colour="#cfccc6"),
    ],
    KS,
    "box",
    "box.lube_tube",
    tags=dict(h=E_("thickness of the filled tube is not seen", 2)),
    shown=False,
    dims=dict(length=KS(63), width=KS(16)),
    material="soft plastic tube with red liquid, white cap",
    colour="#b7242c",
    finish="see-through red, glossy",
    detail=[
        "White label with the name of the lubricant: leave the name blank.",
        "The unit of one review holds the same lubricant in a red pen with a black cap.",
    ],
    refs=[("SHEET", "Lube", [250, 1375, 548, 1455]), ("ALL", "another version in the bag", [790, 175, 1035, 290])],
    build=["Flat tube with a crimped end, round neck, cap with a long nozzle cover."],
    unknown=["thickness of the filled tube"],
)
dr = [
    dict(
        rz=[
            [1.3, 0],
            [1.9, 0.2],
            [2.3, 5.0],
            [2.45, 9.7],
            [2.45, 10.0],
            [2.55, 10.0],
            [2.55, 24.7],
            [2.35, 24.7],
            [2.35, 25.0],
            [2.55, 25.0],
            [2.55, 39.0],
            [2.35, 39.0],
            [2.35, 39.3],
            [2.55, 39.3],
            [2.55, 57.5],
            [2.1, 58.2],
            [0, 58.2],
            [0, 0],
            [1.3, 0],
        ],
        at=[-190, 130, 2.6],
        axis=[1, 0, 0],
    )
]
dr += [
    dict(rz=[[10.6, 0], [11.6, 0], [11.6, 1.4], [10.6, 1.4], [10.6, 0]], at=[-150, 150, 0]),
    dict(rz=[[2.4, 0], [3.1, 0], [3.1, 0.8], [2.4, 0.8], [2.4, 0]], at=[-136.5, 137.5, 2.2]),
    dict(rz=[[1.8, 0], [2.5, 0], [2.5, 0.8], [1.8, 0.8], [1.8, 0]], at=[-140.0, 140.2, 1.4]),
]
piece(
    "screwdriver",
    "Mini screwdriver on a key ring",
    "other",
    dr,
    KS,
    "box",
    "box.screwdriver",
    shown=False,
    dims=dict(length=KS(58), dia=photo(5.1, "SHEET", "scaled by the knob in the same photo", 0.6), ring_dia=KS(23)),
    material="steel, nickel-plated",
    colour="#a9a28c",
    finish="fine cross knurl between smooth grooves, smooth tapered cap at one end",
    detail=[
        "Three knurled sections with fine grooves between them; bits are kept inside.",
        "Short chain links join it to the key ring.",
    ],
    refs=[("SHEET", "Mini screwdriver", [260, 1490, 525, 1605]), ("ALL", "ring and driver in the bag", [980, 220, 1090, 330])],
    build=["Turned rod with grooves and tapered cap, knurl as a bump map, two links, split ring."],
    unknown=["bits inside"],
)
FLAT = lambda how, tol: lambda v: est(v, how, tol)
CARD = dict(material="paper", finish="matt")
piece(
    "sticker",
    "Sticker with the maker's name",
    "label",
    [bx(-190, -135, 170, 187, 0, 0.1), bx(-179, -149, 171, 185.5, 0.1, 0.2, colour="#151416")],
    KS,
    "box",
    "box.sticker",
    tags=dict(h=E_("printed film on backing paper", 0.1)),
    shown=False,
    material="printed film on backing paper",
    colour="#e4e2dc",
    finish="glossy",
    detail=["Print is the maker's logo: blank zone."],
    refs=[("SHEET", "Sticker", [278, 528, 525, 610]), ("PNPACC", "the same sticker in the box of the sister unit")],
    build=["Black film 30 x 14.5 on white backing paper 55 x 17."],
)
piece(
    "record_label",
    "Record label (two in the box)",
    "label",
    [dict(cyl=[100, 0.1], at=[-250, 120, 0], colour="#151416")],
    FLAT("no scale in the pictures; record labels are 100 mm wide", 4),
    "box",
    "box.record_label_1",
    shown=False,
    colour="#151416",
    detail=["Black with a red pointer and the maker's logo: leave the logo blank."],
    refs=[("SHEET", "2 vinyl labels", [365, 352, 635, 476]), ("OPEN", "both beside the opened box")],
    build=["Black disc with a red wedge from near the middle to the edge."],
    **CARD,
)
P.place("record_label", "box.record_label_2", *[FREE(v) for v in (-250, 230, 0)], parent="box", shown=False)
piece(
    "cue_markers",
    "Sheet of 25 cue markers",
    "label",
    [bx(-300, -240, 300, 356, 0, 0.12)],
    FLAT("no scale in the pictures; taken from its size beside the record labels in the photo of the opened box", 15),
    "box",
    "box.cue_markers",
    shown=False,
    colour="#141a16",
    detail=["Five rows of five small outlines of the maker's sign: leave them blank."],
    refs=[("SHEET", "25 cue markers", [248, 356, 363, 472]), ("OPEN", "beside the box")],
    build=["Black sheet of stickers."],
    **CARD,
)
piece(
    "manual",
    "Manual, four pages",
    "label",
    [bx(-200, -52, 220, 430, 0, 0.3)],
    FLAT("pages of the scan have the shape 0.707 to 1 of a DIN sheet; folded to A5 in the photo of the opened box", 6),
    "box",
    "box.manual",
    shown=False,
    colour="#f3f3f1",
    refs=[("M1", "page 1"), ("M2", "page 2"), ("M3", "page 3"), ("M4", "page 4"), ("OPEN", "folded sheet beside the box")],
    build=["White paper with the scanned text left out."],
    **CARD,
)
BQ = lambda v: photo(v, "D", "beside the 77.5 mm unit in the same photo", 6)
piece(
    "retail_box",
    "Retail box with hang tab",
    "other",
    [
        dict(box=[121, 170, 32], r=0.5, at=[-400, 160, 0]),
        dict(bx(-460.5, -339.5, 48, 75, 31.4, 32.0)),
        dict(box=[29, 7, 3], r=3.4, at=[-400, 61, 30.5], cut=True),
    ],
    BQ,
    "box",
    "box.retail_box",
    tags=dict(h=E_("side against front in the photo of the standing box", 6)),
    shown=False,
    dims=dict(width=BQ(121), height=BQ(170), tab=BQ(27), depth=est(32, "side against front in the photo of the standing box", 6)),
    material="printed card",
    colour="#131114",
    finish="glossy black print",
    detail=["Front: picture of the unit and the maker's names; rear: list of adapters. Print is left out."],
    refs=[("BOXFRONT", "front and side"), ("BOXREAR", "rear"), ("D", "beside the unit"), ("BOXART", "print of the front")],
    build=["Folded card box with a hang tab and a hanger hole."],
)

# cables
CO = dict(g="#3f9b46", r="#b3161c", w="#6b3f24", y="#d3ad16", o="#e0601f", k="#17171a", b="#2452a8", a="#9a9a98")


def ph_end(x, y, n, d, S):
    """white 2 mm plug; x = where its wires enter, d = +1 when it points to +x"""
    w = 2.0 * (n - 1) + 1.8
    a, b_ = sorted((x, x + d * 6.2))
    S.append(bx(a, b_, y - w / 2, y + w / 2, 0.0, 3.1, r=0.15, colour="#e3dfd6"))
    for i in range(n):
        c_ = y - (n - 1) + 2 * i
        S.append(
            bx(a - 0.1, b_ + 0.1, c_ - 0.3, c_ + 0.3, 1.2, 1.9, cut=True)
            if False
            else bx(
                min(x + d * 2.4, x + d * 5.0), max(x + d * 2.4, x + d * 5.0), c_ - 0.45, c_ + 0.45, 3.0, 3.13, colour="#8e8a80"
            )
        )
    return [y - (n - 1) + 2 * i for i in range(n)]


def kk_end(x, y, n, d, S, col="#cdc4a6"):
    """cream 2.54 mm wire housing with its polarising ridges"""
    w = 2.54 * n
    a, b_ = sorted((x, x + d * 13.2))
    S.append(bx(a, b_, y - w / 2, y + w / 2, 0.0, 5.0, r=0.2, colour=col))
    f0, f1 = sorted((x + d * 5.5, x + d * 13.2))
    for e in (-1, 1):
        S.append(bx(f0, f1, y + e * (w / 2 - 0.9) - 0.6, y + e * (w / 2 - 0.9) + 0.6, 5.0, 6.2, colour=col))
    for i in range(n):
        c_ = y - (n - 1) * 1.27 + 2.54 * i
        q0, q1 = sorted((x + d * 5.0, x + d * 9.0))
        S.append(bx(q0, q1, c_ - 0.4, c_ + 0.4, 4.98, 5.05, colour="#7c7461" if col == "#cdc4a6" else "#8e8a80"))
    return [y - (n - 1) * 1.27 + 2.54 * i for i in range(n)]


def wires(x0, Y0, x1, Y1, codes, S, dia=1.5, order=None):
    m = len(codes)
    for i, c_ in enumerate(codes):
        j = order[i] if order else i
        mid = (i - (m - 1) / 2) * 1.55 + (sum(Y0) / len(Y0) + sum(Y1) / len(Y1)) / 2
        L_ = x1 - x0
        S.append(
            dict(
                path=[
                    [r2(x0 - 0.8), r2(Y0[i]), 1.6],
                    [r2(x0 + 0.12 * L_), r2(Y0[i] * 0.75 + mid * 0.25), 1.5],
                    [r2(x0 + 0.38 * L_), r2(mid), 1.2],
                    [r2(x0 + 0.66 * L_), r2(mid), 1.2],
                    [r2(x0 + 0.88 * L_), r2(Y1[j] * 0.75 + mid * 0.25), 1.5],
                    [r2(x1 + 0.8), r2(Y1[j]), 1.6],
                ],
                dia=dia,
                colour=CO[c_],
            )
        )


CQ = SH("sheet photo, scaled by the 2.54 mm pitch of its plugs, 2.5 px for each mm", 6)
CXO = 160.0


def cable(id, name, y, L, ends, codes, order, refs, detail, unknown=(), extra=None, dims=None):
    S, x0 = [], CXO + 14
    A_ = (
        kk_end(x0, y, ends[0][1], -1, S, *(["#e3dfd6"] if id == "cable_denon" else []))
        if ends[0][0] == "kk"
        else ph_end(x0, y, ends[0][1], -1, S)
    )
    B_ = (kk_end if ends[1][0] == "kk" else ph_end)(x0 + L, y, ends[1][1], 1, S)
    if ends[0][0] == "kk" and ends[0][1] > len(codes):
        A_ = A_[: len(codes)]
    wires(x0, A_[: len(codes)], x0 + L, B_[: len(codes)], codes, S, order=order)
    if extra:
        S += extra(x0, y, L)
    piece(
        id,
        name,
        "cable",
        S,
        CQ,
        "box",
        f"box.{id}",
        shown=False,
        tags=dict(h=E_("plug height, usual for plugs of this pitch; seen only from above", 1.5)),
        dims=dict(wire_length=CQ(L), wire_dia=est(1.5, "as the wires of the XF CABLE", 0.2), **(dims or {})),
        material="PVC wires, plastic plugs",
        colour="#e3dfd6",
        finish="wires satin, plugs satin",
        detail=detail,
        refs=refs,
        build=["Two plugs, single wires between them, laid out straight."],
        unknown=list(unknown),
        motion=dict(kind="flexible"),
    )


cable(
    "cable_sh1200",
    "Cable for Technics SH-DJ1200 and SH-DX1200",
    90,
    108,
    (("kk", 6), ("ph", 6)),
    "grwyok",
    [0, 5, 4, 1, 2, 3],
    [("SHEET", "SH DJ/DX1200 cable", [885, 1000, 1215, 1050]), ("K", "third cable from above", [240, 590, 665, 680])],
    [
        "Six wires; large plug from one edge: green, red, brown, yellow, orange, black.",
        "Small plug: green, yellow, orange, black, brown, red.",
    ],
)
cable(
    "cable_denon",
    "Cable for Denon and Rane Empath",
    115,
    107,
    (("kk", 3), ("ph", 3)),
    "bag",
    None,
    [("SHEET", "Denon/Rane Empath cable", [905, 1045, 1210, 1100]), ("K", "fourth cable from above", [255, 640, 655, 720])],
    ["Three wires: blue, grey, green.", "The larger plug is white, about 11.5 wide."],
    ["type of the larger plug: drawn with the shape of the cream ones"],
)
cable(
    "cable_power_io",
    "Power I/O cable",
    135,
    154,
    (("ph", 2), ("ph", 2)),
    "rk",
    None,
    [("SHEET", "Power I/O cable", [970, 1098, 1180, 1172]), ("M2", "E: POWER I/O")],
    ["Two wires, red and black, a 2-pin plug at both ends."],
)
cable(
    "cable_numark",
    "Numark power cable",
    155,
    160,
    (("kk", 3), ("kk", 3)),
    "rkr",
    None,
    [("SHEET", "Numark power cable", [948, 1165, 1180, 1252]), ("K", "red and black cable at the top", [165, 495, 735, 630])],
    ["Three wires: red, black, red, a cream 3-pin plug at both ends."],
)


def sleeves(x0, y, L):
    return [
        dict(cyl=[2.3, 17.0], at=[r2(x0 + 0.5), r2(y - 3.81 + 2.54 * i), 1.6], axis=[1, 0, 0], colour="#17171a") for i in range(4)
    ] + [
        dict(cyl=[0.7, 6.5], at=[r2(x0 - 13.2), r2(y - 3.81 + 2.54 * i), 2.5], axis=[-1, 0, 0], colour="#cfcabb", metal=True)
        for i in range(4)
    ]


cable(
    "cable_xone23",
    "Cable for Allen & Heath Xone:23 and Xone:43",
    178,
    97,
    (("kk", 4), ("ph", 4)),
    "gbay",
    [0, 1, 2, 3],
    [("SHEET", "Xone:23/23C and 43/43C cable", [940, 885, 1172, 918]), ("K", "second cable from above", [210, 550, 640, 640])],
    [
        "Large end is a cream pin strip with four pins; black sleeves over its four soldered wires.",
        "Four wires: green, blue, grey, yellow.",
    ],
    ["shape of the pin strip behind its wires"],
    sleeves,
    dict(sleeve_l=est(17, "15 and 19 mm in two photos", 3)),
)
RX, RY = CXO + 14, 205.0
rb = [dict(box=[148.0, 12.7, 0.9], r=0.2, at=[RX + 74, RY, 1.4])] + [
    bx(RX, RX + 148.05, RY - 6.35 + 1.27 * i - 0.12, RY - 6.35 + 1.27 * i + 0.12, 2.25, 2.35, colour="#84847f")
    for i in range(1, 10)
]
rb += [
    bx(RX, RX + 148.05, RY - 6.38, RY - 5.2, 1.38, 2.36, colour="#a3242c"),
    bx(RX - 9, RX + 0.5, RY - 8.6, RY + 8.6, 0.0, 6.0, r=0.2, colour="#17171a"),
    bx(RX - 7.5, RX - 1, RY - 2.2, RY + 2.2, 6.0, 7.0, colour="#17171a"),
]
rb += [
    bx(RX - 9.2, RX - 6, RY - 5.08 + 2.54 * i - 0.45, RY - 5.08 + 2.54 * i + 0.45, z - 0.45, z + 0.45, cut=True)
    for i in range(5)
    for z in (1.75, 4.25)
]
for i, y_ in enumerate(kk_end(RX + 165, RY, 8, 1, rb)):
    a_ = RY - 5.7 + 1.27 * i * 9 / 7
    rb.append(
        dict(
            path=[[RX + 147, r2(a_), 1.85], [RX + 151, r2(a_), 1.85], [RX + 161, r2(y_), 1.85], [RX + 166, r2(y_), 1.85]],
            dia=1.0,
            colour="#a3242c" if i == 0 else "#b9b8b4",
        )
    )
piece(
    "cable_xone22",
    "Ribbon cable for Allen & Heath Xone:22",
    "cable",
    rb,
    CQ,
    "box",
    "box.cable_xone22",
    tags=dict(h=E_("plug height, usual for plugs of this pitch; seen only from above", 1.5)),
    shown=False,
    dims=dict(
        ribbon_length=CQ(165),
        ribbon_w=est(12.7, "ten wires at the usual 1.27 mm", 0.3),
        wires=est(10, "2 x 5 plug; wires counted 9 to 10 in the photo", 1),
    ),
    material="PVC ribbon, plastic plugs",
    colour="#b9b8b4",
    finish="light grey, satin, one red edge",
    motion=dict(kind="flexible"),
    detail=[
        "Black 2 x 5 plug at one end, cream 8-pin plug at the other; eight single wires run into it.",
        "Red edge marks wire 1.",
    ],
    refs=[("SHEET", "Xone:22 cable", [940, 928, 1185, 1018]), ("K", "lowest cable", [225, 690, 900, 780])],
    build=["Flat ribbon, black plug clamped on it, cream plug."],
    unknown=["which of the ten ribbon wires end at the plug: eight are drawn, over the last 17 mm"],
)

# adapter boards: size from the labels on the box rear (straight on) and the shop photo
AD_ = {
    1: (19.2, 12.9, ["(1) A&H Xone,", "Vestax PMC,", "Stanton SA/SK,", "AEM-100 / i"]),
    2: (18.6, 12.4, ["(2) Numark", "SM2, SM3"]),
    3: (18.8, 11.5, ["(3) Ecler Evo5 Nuo2,", "HAK 300, 310, 320", "Tascam XS-4, XS-8"]),
    4: (19.4, 12.0, ["(4) Reloop RMX", "Korg, Urei 1601", "Denon, Pioneer", "Rane Empath"]),
    5: (18.6, 13.4, ["(5) Urei 1603", "Numark NS6,", "NS7, DXM, X"]),
    6: (19.0, 11.5, ["(6) ADJ MXR", "NI Z2, Epsilon", "DJ Tech DIF/TR"]),
    7: (19.0, 11.4, ["(7) Technics", "SH-EX1200"]),
    8: (19.3, 12.4, ["(8) Vestax", "PMC-08"]),
    9: (29.6, 12.9, ["(9) Ecler Eternal", "Nuo 2.0, 3/3.0, 4/4.0, 5", "HAK 360 / 380, EVO4"]),
    10: (25.2, 12.9, ["(10) Rane ONLY", "61, 62, 64, 68", "TTM-56, TTM-57"]),
    11: (20.5, 12.2, ["(11) Numark", "M101, M101USB", "POWER"]),
    12: (32.4, 12.2, ["(12) Vestax PMC Channel", "Power comes from", "Innofader Pro2 Xfader"]),
    13: (20.0, 12.2, ["(13) Technics", "SH-DJ1200,", "SH-DX1200"]),
    14: (22.8, 12.7, ["(14) Vestax", "VMC-002, -004", "PMC-280"]),
    15: (33.7, 12.3, ["(15) A&H Xone:22,", "Numark M2, M3, M4, M6,", "DM1050, DM2050"]),
    16: (18.6, 12.7, ["(16) Numark", "M101USB, M1", "M101, M1USB"]),
    17: (22.2, 12.0, ["(17) Numark", "M1, M1USB", "POWER"]),
}
AQ = N("BOXREAR", "its label straight on, scaled by the box; agrees with the shop photo to 1 mm", 1.2)
AT, faces_ = {}, []
for i, n in enumerate(sorted(AD_)):
    AT[n] = (20 + 45 * (i % 6), 260 + 32 * (i // 6)) if n not in (7, 11, 17) else (320 + 45 * (7, 11, 17).index(n), 360)


def adapter(n):
    w, d, T = AD_[n]
    cx, cy = AT[n]
    zb = 6.0
    S = [
        bx(cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2, zb, zb + 1.0),
        dict(box=[w - 0.4, d - 0.3, 1.7], r=0.2, at=[cx, cy, zb + 1.0], colour="#1c1a1c"),
        dict(box=[w - 0.6, d - 0.2, 0.12], r=0.3, at=[cx, cy, zb + 2.7], colour="#dcdbdc"),
    ]

    def sock(x0, y0, m, across=2.0):
        lw = 2.0 * (m - 1) + 3.9
        S.append(bx(x0, x0 + lw, y0, y0 + 4.5, 0, zb, colour="#e3dfd6"))
        S.append(bx(x0 + 0.8, x0 + lw - 0.8, y0 + 0.65, y0 + 3.9, -0.1, 4.4, cut=True))
        for k in range(m):
            S.append(
                bx(
                    x0 + 1.95 + 2 * k - 0.25,
                    x0 + 1.95 + 2 * k + 0.25,
                    y0 + 1.25,
                    y0 + 1.75,
                    0.9,
                    zb,
                    colour="#cfcabb",
                    metal=True,
                )
            )

    if w >= 18.5 and n not in (12,):
        sock(cx - 8.95, cy + d / 2 - 4.7, 8)
    pins2 = {12: 5, 9: 5, 15: 8}.get(n, 4)
    if n == 10:
        S.append(bx(cx - 7.3, cx + 7.3, cy - d / 2 - 4.5, cy - d / 2 + 3.0, zb - 2.6, zb, colour="#4b4b4e"))
    elif n not in (7, 11, 17):
        sock(cx - (2.0 * (pins2 - 1) + 3.9) / 2, cy - d / 2 + 0.2, pins2)
    if n == 12:
        sock(cx - 15.5, cy + d / 2 - 4.7, 2)
        sock(cx - 4.0, cy + d / 2 - 4.7, 4)
    if n in (7, 11, 17):
        codes = {7: "gy", 11: "gkroyg", 17: "ygyokrg"}[n]
        m, L = len(codes), {7: 115, 11: 118, 17: 118}[n]
        S.append(bx(cx - m - 0.9, cx + m + 0.9, cy - d / 2 - 1.0, cy - d / 2 + 4.6, 0.5, zb, colour="#e3dfd6"))
        y1 = cy - d / 2 - L
        for k, c_ in enumerate(codes):
            xa = cx - (m - 1) + 2 * k
            xb_ = cx + (k - (m - 1) / 2) * (2.54 if n == 11 else 8.0 if n == 7 else 2.0)
            S.append(
                dict(
                    path=[
                        [r2(xa), r2(cy - d / 2), 3.0],
                        [r2(xa), r2(cy - d / 2 - 12), 2.4],
                        [r2(cx + (k - (m - 1) / 2) * 1.6), r2(cy - d / 2 - L * 0.5), 1.3],
                        [r2(xb_), r2(y1 + 12), 1.6],
                        [r2(xb_), r2(y1 - 0.8), 1.8],
                    ],
                    dia=1.3 if n == 7 else 1.5,
                    colour=CO[c_],
                )
            )
        if n == 11:
            S.append(bx(cx - 7.62, cx + 7.62, y1 - 13.2, y1, 0, 5.0, r=0.2, colour="#cdc4a6"))
            for e in (-1, 1):
                S.append(bx(cx + e * 6.7 - 0.6, cx + e * 6.7 + 0.6, y1 - 13.2, y1 - 5.5, 5.0, 6.2, colour="#cdc4a6"))
        elif n == 17:
            S.append(bx(cx - 6.9, cx + 6.9, y1 - 6.2, y1, 0, 3.4, r=0.15, colour="#e3dfd6"))
        else:
            S.append(bx(cx - 10, cx + 10, y1 - 7.0, y1, 0, 4.4, r=0.3, colour="#e3dfd6"))
    more = {
        10: ["A dark grey strip stands out at the mixer side."],
        7: ["Two wires, green and yellow, to a long white plug, about 115 mm."],
        11: ["Six wires to a cream 6-pin plug, about 118 mm."],
        17: ["Seven wires to a white 7-pin plug, about 118 mm."],
        6: ["Small upright word at the right edge of the label: NO RANE!"],
    }.get(n, [])
    piece(
        f"adapter_{n:02d}",
        f"Adapter board ({n}): " + " ".join(T).split(") ", 1)[1],
        "panel",
        S,
        AQ,
        "box",
        f"box.adapter_{n:02d}",
        shown=False,
        tags=dict(
            h=E_("board, foam and sockets together, estimated in the close-up photo", 1.5),
            **(
                {"d": SH("board, wires and plug laid out straight; wires scaled at 2.5 px for each mm", 8)}
                if n in (7, 11, 17)
                else {"d": E_("label 12.9 measured; dark strip at the mixer side drawn 4.5 longer", 1.5)} if n == 10 else {}
            ),
        ),
        dims=dict(
            board_thickness=est(1.0, "edge in the close-up photo against the 4.5 mm deep sockets", 0.3),
            foam_thickness=est(1.7, "same close-up photo", 0.5),
            sockets_high=est(6.0, "same type as the sockets of the unit", 0.3),
            sockets=est(
                2,
                "8-pin socket for the XF CABLE is needed on each; number of pins of the mixer side is not readable for every board",
                1,
            ),
        ),
        material="glass epoxy board, foam rubber, paper label, polyamide sockets",
        colour="#1f7a4c",
        finish="board glossy green, foam black, label white with black print",
        detail=["Label side up: paper label on black foam on the green board, white sockets on the other side."] + more,
        refs=[
            ("BOXREAR", "its label straight on"),
            ("K", "the adapter itself"),
            ("ADA", "adapters of this kind close up"),
            ("SHEET", "Adapter boards (1) to (17)", [865, 1262, 1235, 1595]),
        ],
        build=["Board, foam 1.7 mm, label; sockets below."],
        unknown=["type and number of pins of the socket for the mixer", "exact place of the sockets"],
    )


for n in sorted(AD_):
    adapter(n)

# --------------------------------------------------------------------------------------------------------------- 5. PRINTING
face(
    "label",
    (LX0, 12.7, LZ1),
    (1, 0, 0),
    (0, 0, -1),
    (LX1 - LX0, LZ1 - LZ0),
    "A",
    "printed label on the cover, faces the DJ",
    0.15,
)
face("board", (2.0, 1.6, 9.0), (1, 0, 0), (0, 0, -1), (73.9, 9.0), "A", "front face of the circuit board below the housing", 0.2)
uv = lambda x0, z1, x1, z0: [r2(x0 - LX0), r2(LZ1 - z1), r2(x1 - LX0), r2(LZ1 - z0)]
LT = lambda t, x0, x1, z1, z0, color=WHITE, **k: P.text(t, None, "A", on="label", uv=uv(x0, z1, x1, z0), color=color, **k)
P.brand(None, "A", "maker's sign, name, product name and web address", on="label", uv=uv(5.0, 41.6, 25.9, 31.9))
for t, x0, x1, z1, z0 in (
    ("TENSION", 28.5, 35.4, 39.1, 37.4),
    ("ADJUST", 28.5, 34.7, 36.6, 34.9),
    ("Less", 36.6, 39.85, 42.1, 40.4),
    ("More", 36.4, 40.4, 34.4, 32.8),
    ("QUICK START INSTRUCTIONS:", 44.2, 62.7, 41.8, 40.5),
    ("1) Mixer OFF, then remove the original fader.", 44.2, 72.2, 39.75, 38.4),
    ("2) Plug mixer cable into the matching adapter.", 44.2, 73.2, 37.6, 36.3),
    ("3) Plug XF CABLE into this adapter.", 44.2, 65.9, 35.5, 34.2),
    ("4) Assemble mixer, power on, and enjoy!", 44.2, 69.6, 33.4, 32.0),
    ("|<-- CUT and CUT -->| are separate left/right lag controls.", 37.85, 72.9, 30.1, 28.8),
    ("Use CURVE only if mixer curve is offset or missing.", 37.85, 68.9, 28.0, 26.65),
    ("See manual for 25 presets: Rane calibration, delay, reset,", 37.85, 73.2, 25.9, 24.6),
    ("JUSTER, reverse, X/Y, delay, I/O overlap, precise lag.", 40.7, 73.2, 23.8, 22.5),
    ("More", 15.5, 19.5, 30.3, 28.6),
    ("More", 23.2, 27.2, 30.3, 28.6),
    ("More", 31.0, 35.0, 30.3, 28.6),
    ("lag", 16.5, 18.8, 28.2, 26.5),
    ("blend", 23.2, 27.6, 28.2, 26.5),
    ("lag", 32.0, 34.3, 28.2, 26.5),
    ("Less", 16.0, 19.3, 19.4, 17.8),
    ("More", 23.2, 27.2, 19.4, 17.8),
    ("Less", 31.6, 34.9, 19.4, 17.8),
    ("lag", 16.5, 18.8, 17.4, 15.7),
    ("sharp", 23.2, 27.6, 17.4, 15.7),
    ("lag", 32.1, 34.4, 17.4, 15.7),
    ("External", 4.1, 10.5, 21.2, 19.5),
    ("Cut & Curve", 4.1, 13.2, 18.6, 17.0),
    ("controls on", 4.1, 12.8, 16.1, 14.4),
    ("JUSTER", 7.55, 13.35, 13.15, 11.5),
    ("|<-- CUT", 14.6, 20.7, 13.2, 11.5),
    ("CURVE", 23.0, 28.2, 13.2, 11.5),
    ("CUT -->|", 30.5, 36.6, 13.2, 11.5),
    ("POWER I/O", 38.8, 47.2, 13.2, 11.5),
    ("XF CABLE", 54.65, 62.0, 13.2, 11.5),
    ("CALIBRATE", 64.65, 73.3, 13.2, 11.5),
    ("(if needed)", 38.8, 47.1, 16.2, 14.4),
    ("To adapter or", 53.0, 63.5, 19.1, 17.4),
    ("JUSTER", 57.1, 63.0, 16.2, 14.5),
):
    LT(t, x0, x1, z1, z0)
for x0, x1, z1, z0 in ((37.9, 40.7, 23.8, 22.5), (4.1, 7.5, 13.15, 11.5), (53.6, 57.1, 16.2, 14.5)):
    LT("inno", x0, x1, z1, z0, RED)
ICON = lambda what, O_, color=WHITE: P.print(
    "printed_icon",
    None,
    "A",
    on="label",
    icon=what,
    uv=uv(
        min(p[0] for q in O_ for p in q),
        max(p[1] for q in O_ for p in q),
        max(p[0] for q in O_ for p in q),
        min(p[1] for q in O_ for p in q),
    ),
    outlines_uv=[[[r2(p[0] - LX0), r2(LZ1 - p[1])] for p in q] for q in O_],
    color=color,
)


def bow(cx, cz, r, a0, a1, w, tip_at):
    """curved arrow: band from a0 to a1 (degrees from +x toward up) with its point at one end"""
    o = arc(cx, cz, r + w / 2, a0, a1, 10) + arc(cx, cz, r - w / 2, a1, a0, 10)
    a = math.radians(a0 if tip_at == 0 else a1)
    s = -1 if tip_at == 0 else 1
    s = s * (1 if a1 > a0 else -1)
    px_, pz_ = cx + r * math.cos(a), cz + r * math.sin(a)
    tx, tz = -math.sin(a) * s, math.cos(a) * s
    nx, nz = math.cos(a), math.sin(a)
    head = [
        [r2(px_ + nx * 0.55 - tx * 0.1), r2(pz_ + nz * 0.55 - tz * 0.1)],
        [r2(px_ + tx * 0.95), r2(pz_ + tz * 0.95)],
        [r2(px_ - nx * 0.55 - tx * 0.1), r2(pz_ - nz * 0.55 - tz * 0.1)],
    ]
    return [o, head]


ICON("curved arrow to the left above the tension screw", bow(38.35, 37.55, 2.2, 52, 128, 0.32, 1))
ICON("curved arrow to the left below the tension screw", bow(38.35, 37.55, 2.2, 308, 232, 0.32, 1))
for x, turn in ((17.74, 0), (25.4, 90), (33.26, 0)):
    z, r = 22.9, 1.5
    ICON("round dial, white", [arc(x, z, r, 0, 345, 23)])
    t = math.radians(turn)
    R_ = lambda a, b: [r2(x + a * math.cos(t) - b * math.sin(t)), r2(z + a * math.sin(t) + b * math.cos(t))]
    ICON(
        "cross with an arrow point: setting of the dial",
        [
            [R_(*p) for p in q]
            for q in (
                [(-1.4, -0.22), (0.5, -0.22), (0.5, 0.22), (-1.4, 0.22)],
                [(0.55, -0.5), (1.3, 0), (0.55, 0.5)],
                [(-0.22, -1.4), (0.22, -1.4), (0.22, 1.4), (-0.22, 1.4)],
            )
        ],
        "#1a1819",
    )
    ICON("curved arrow above the dial, to the left", bow(x - 0.1, z, 2.15, 48, 132, 0.3, 1))
    ICON("curved arrow below the dial, to the left", bow(x - 0.1, z, 2.15, 312, 228, 0.3, 1))
dash = []
for x, za, zb in ((26.98, 32.65, 41.6), (43.0, 32.65, 41.6), (36.96, 22.1, 30.2)):
    z = za
    while z < zb - 0.3:
        dash.append([r2(x - LX0), r2(LZ1 - z - 0.6), r2(x - LX0), r2(LZ1 - z)])
        z += 1.06
for z, xa, xb in ((31.3, 5.3, 71.7), (21.35, 37.2, 71.8)):
    x = xa
    while x < xb - 0.3:
        dash.append([r2(x - LX0), r2(LZ1 - z), r2(x - LX0 + 0.6), r2(LZ1 - z)])
        x += 1.06
P.print("printed_lines", None, "A", on="label", uv=uv(5.3, 41.6, 71.8, 21.35), points_uv=dash, line_mm=0.28, color=RED)
BT = lambda t, x0, z1, x1, z0, **k: P.text(
    t, None, "A", on="board", uv=[r2(x0 - 2.0), r2(9.0 - z1), r2(x1 - 2.0), r2(9.0 - z0)], color=SILK, **k
)
BT("J3", 5.1, 7.0, 6.6, 6.2)
BT("J4", 60.9, 6.4, 62.4, 5.7)
BT("SW1", 68.4, 8.6, 70.6, 7.8)
BT("J1", 48.7, 9.0, 50.0, 7.3, turn_deg=90)
BT("J2", 38.0, 9.0, 39.3, 7.7, turn_deg=90)
tr = [
    [(50.1, 5.6), (51.6, 7.2), (54.9, 7.2), (56.2, 6.0)],
    [(50.1, 5.6), (52.0, 6.7), (54.0, 6.7), (54.3, 6.0)],
    [(68.2, 5.8), (66.9, 7.0), (65.6, 7.0), (64.4, 8.6)],
    [(65.8, 6.1), (64.3, 8.5)],
]
for q in tr:
    P.print(
        "printed_path",
        None,
        "A",
        on="board",
        uv=[
            r2(min(p[0] for p in q) - 2.0),
            r2(9.0 - max(p[1] for p in q)),
            r2(max(p[0] for p in q) - 2.0),
            r2(9.0 - min(p[1] for p in q)),
        ],
        points_uv=[[r2(a - 2.0), r2(9.0 - b)] for a, b in q],
        line_mm=0.25,
        color="#cfe0d2",
        title="edge of a wide trace",
    )
# ink of every line of the labels as shares of the label (left, top, right, bottom), read row by row in the photo of the box rear
LINES = {
    1: [[0.134, 0.108, 0.876, 0.262], [0.175, 0.323, 0.845, 0.462], [0.103, 0.538, 0.918, 0.692], [0.206, 0.754, 0.825, 0.892]],
    2: [[0.144, 0.262, 0.866, 0.446], [0.186, 0.538, 0.814, 0.708]],
    3: [[0.031, 0.196, 0.959, 0.357], [0.062, 0.411, 0.918, 0.571], [0.062, 0.625, 0.918, 0.786]],
    4: [[0.146, 0.089, 0.865, 0.25], [0.146, 0.304, 0.854, 0.482], [0.146, 0.536, 0.865, 0.679], [0.198, 0.732, 0.812, 0.911]],
    5: [[0.093, 0.154, 0.907, 0.338], [0.072, 0.415, 0.918, 0.569], [0.103, 0.662, 0.887, 0.846]],
    6: [[0.103, 0.179, 0.753, 0.339], [0.072, 0.411, 0.794, 0.607], [0.052, 0.661, 0.825, 0.821]],
    7: [[0.144, 0.226, 0.866, 0.453], [0.155, 0.547, 0.845, 0.717]],
    8: [[0.2, 0.281, 0.8, 0.469], [0.26, 0.547, 0.74, 0.703]],
    9: [[0.17, 0.136, 0.81, 0.333], [0.033, 0.394, 0.948, 0.591], [0.072, 0.652, 0.915, 0.833]],
    10: [[0.138, 0.136, 0.877, 0.318], [0.177, 0.409, 0.808, 0.576], [0.108, 0.652, 0.892, 0.833]],
    11: [[0.155, 0.156, 0.845, 0.328], [0.039, 0.391, 0.961, 0.562], [0.301, 0.641, 0.699, 0.781]],
    12: [[0.036, 0.138, 0.947, 0.338], [0.154, 0.4, 0.834, 0.569], [0.089, 0.646, 0.911, 0.815]],
    13: [[0.137, 0.145, 0.902, 0.323], [0.176, 0.403, 0.863, 0.565], [0.186, 0.661, 0.863, 0.823]],
    14: [[0.202, 0.159, 0.781, 0.333], [0.114, 0.413, 0.895, 0.587], [0.272, 0.667, 0.728, 0.83]],
    15: [[0.168, 0.161, 0.809, 0.339], [0.052, 0.419, 0.931, 0.581], [0.179, 0.677, 0.809, 0.839]],
    16: [[0.116, 0.175, 0.884, 0.333], [0.074, 0.429, 0.916, 0.587], [0.074, 0.667, 0.937, 0.841]],
    17: [[0.183, 0.156, 0.852, 0.359], [0.209, 0.422, 0.826, 0.609], [0.322, 0.688, 0.713, 0.844]],
}
for n in sorted(AD_):
    w, d, T = AD_[n]
    cx, cy = AT[n]
    face(
        f"adapter_{n:02d}",
        (cx - w / 2 + 0.3, cy - d / 2 + 0.1, 8.82),
        (1, 0, 0),
        (0, 1, 0),
        (w - 0.6, d - 0.2),
        "BOXREAR",
        f"paper label of adapter {n}",
        0.8,
    )
    ww, dd = w - 0.6, d - 0.2
    for t, (a, b, c_, e) in zip(T, LINES[n]):
        P.text(t, None, "BOXREAR", on=f"adapter_{n:02d}", uv=[r2(ww * a), r2(dd * b), r2(ww * c_), r2(dd * e)], color="#1b1b1d")

# ------------------------------------------------------------------------------------------------------------ 6. PROOF AND WORDS
for k, n in (
    ("A", "straight front"),
    ("B", "angle from front left"),
    ("C", "tilted front with knob"),
    ("D", "upper left with knob"),
    ("T", "slit face from above"),
    ("K", "with adapters"),
):
    P.camera_file(k, f"cams/{k}.json", name=n)
P.check("width over the hooks at both ends, scaled by the 65 mm screw spacing", 77.1 - 0.4, pub(77.5, "FIT"), "FIT", 1.5)
P.check("lower edge of the board to the slit face", 45.07, pub(45, "FIT"), "FIT", 1.0)
P.check("rear plate to the front of the hooks", 12.9 - 0.3, pub(13, "FIT"), "FIT", 3.5)
P.check("stem width", 7.9, pub(8, "FIT"), "FIT", 2.0)
P.gaps = [
    "Size in the list (78 x 26 x 18 mm) is wrong: the maker gives 77.5 mm wide, 13 mm thick, 45 mm deep without the stem. With stem and knob it is 63.9 mm high from the board edge to the top of the knob, 18.8 mm deep at the knob.",
    "The crossfader reaches outside the top face on purpose: the knob is 18.8 mm deep and stands on a housing of only 13 mm (sources A, C, K).",
    "Has no feet: it hangs under the faceplate of a mixer by two M3 screws 65 mm apart.",
    "rear, right and bottom view: no picture found. The rear plate is drawn plain, the right end as the mirror image of the left end, the board edge below from the front and angled photos.",
    "left view: no straight picture; the left end wall was read in the angled photo (source B) with its solved camera.",
    "inside: only the maker's pictures of the original Innofader; carriage, rods, stoppers and the tension screw are estimates.",
    "Adapter boards: seen in one shop photo, one close-up in the bag and on the box rear. Label sizes are measured; which socket each board has for the mixer is not readable, so the lower sides are estimates.",
    "Newer units come with an 8-pin extension cable with a 160 ohm resistor against noise (maker's sheet, source NOISE). It is no part of the 2015 box and is not drawn.",
    "The lubricant is a small tube on the maker's sheet and a pen with a black cap in the review photo; the tube is drawn.",
    "Record labels, cue markers and manual have no scale in any picture: sizes are estimates.",
    "looked for pictures on: innofader.com, djworx.com, walmart.com, gear4music.com, musikhaus-korn.de and other shops by picture search, Yahoo Auctions Japan. Refused by the site: guitarcenter.com, musiciansfriend.com, wwbw.com, musicarts.com, juno.co.uk, thomann.de.",
]
P.brief = dict(
    summary="A nickel-plated crossfader housing 77.5 x 13 x 45 mm with a black printed label, a green board with blue trimmers and white sockets below it, an 8 mm stem with a black knob with a red line, and a box with four plates, 17 adapter boards, six cables and small parts.",
    start_from="The Innobender in packet audio-innovate-mini-innofader-innobender has the housing of the sister unit and the same knob.",
    new_shapes=["bent cover sheet with lip and flange", "adapter boards with foam and label", "four mounting plates"],
)
P.play = [
    "The knob slides 41 mm from end to end with stem and carriage.",
    "The three dials and the tension screw are set with the mini screwdriver; CALIBRATE is pressed after a full move of the fader.",
]
P.extra["versions"] = [
    dict(
        name="Innofader Pro (first)",
        differs_in="older housing and board, one label without the three dials; one shop shows it under the name Pro 2",
    ),
    dict(name="Innofader PNP and PNP3", differs_in="sister units in the same housing with fewer sockets"),
    dict(name="newer Innofader Pro2", differs_in="8-pin extension cable with 160 ohm resistor in the box"),
]
P.extra["box_contents"] = dict(
    list="unit with XF CABLE; two knobs; plates DJM-900, Rane TTM, Stanton/A&H, DJM-800; cables Xone:23/43, Xone:22, SH-DJ/DX1200, Denon/Rane Empath, Power I/O, Numark power; adapter boards (1) to (17); 2 insulated, 2 long, 2 standard, 6 mini screws; 12 washers; lubricant with application tube; mini screwdriver; sticker; 2 record labels; 25 cue markers; manual",
    source="maker's sheet (SHEET)",
)
if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
