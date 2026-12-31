"""Audio Innovate Innobender and the Mini Innofader family: replacement crossfaders for DJ mixers and controllers.
Run it with   /home/user/envs/measure/bin/python tools/packet.py   from the packet folder (needs the private raw folder).

The main unit (P.body) is the Innobender of the second generation (Innofader PNP body, 90 degree bracket for the DJM-350 and
DJM-400), upright as it is mounted: knob up, printed label down, sockets toward the rear. The smaller faders of the family stand
beside it as units of their own (P.extra['units']).

Frames used in this file
  Innobender: x along the fader (0 = middle), z along the fader stem (0 = face with the slit), up = away from the printed label
              (0 = label side of the housing).  Packet: X = x + 44.7, Y = z + 45.1, Z = up + 1.32
  minis:      x from the left end as seen on the printed side, y from the rear (0 = side with the embossed word, 16 = printed side),
              z as in the maker's CAD drawing (3.39 = lower edge of the housing, 11 = face with the slit)
              mx = 72 - x and yy = 16 - y are the readings in pictures of the underside"""

import math, os, sys

KIT = os.environ.get("MEASURE_KIT", "/home/user/measure-kit")
sys.path.insert(0, KIT)
from kit import *
import kit as _kit

ID = "audio-innovate-mini-innofader-innobender"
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
    title="Maker: installation help, sizes of the full and the mini Innofader",
    kind="page",
)
src(
    "PRODUCTS", url="https://www.innofader.com/products.php", title="Maker: list of all products, current and legacy", kind="page"
)
for k, n, t in (
    ("P14", 14, "Innobender"),
    ("P15", 15, "mini Innofader"),
    ("P16", 16, "mini Innofader PNP P"),
    ("P17", 17, "mini Innofader PNP S"),
    ("P24", 24, "mini Innofader Plus"),
    ("P25", 25, "mini Innofader Plus S"),
    ("P41", 41, "mini Innofader Pro STX"),
):
    src(k, url=f"https://www.innofader.com/products.php?id={n}", title=f"Maker: product page {t}", kind="page")
for i, t in enumerate(
    (
        "Innobender with DJM-350/400 bracket and knob beside its box, from the front",
        "Innobender from the label side, loose S4/VCI-300 bracket, stem adapters and cables",
        "Innobender from its left end, straight on",
        "Innobender from below at an angle: open knob, bent stem, socket screws, bracket",
    )
):
    src(f"GB{i}", f"guitarcenter_J47263000000000-0{i}-2000x2000.jpg", title="Shop photo: " + t, tag="photo", tol=0.3)
for i, t in enumerate(
    ("label side with knob and ribbon cable", "with knob and the supplied cables", "back label straight on", "with its box")
):
    src(
        f"GP{i}",
        f"guitarcenter_J47264000000000-0{i}-2000x2000.jpg",
        title="Shop photo: Mini Innofader PNP P, " + t,
        tag="photo",
        tol=0.3,
    )
for i, t in enumerate(
    ("label side with knob, solder pins and button on wires", "with its box", "bare circuit board straight on")
):
    src(
        f"GS{i}",
        f"guitarcenter_J47265000000000-0{i}-2000x2000.jpg",
        title="Shop photo: Mini Innofader PNP S, " + t,
        tag="photo",
        tol=0.2,
    )
src(
    "CAD",
    "Reloop-Calibration_PDF_RMX_innofader_Web.pdf",
    page=1,
    title="Maker's CAD views of the first Mini Innofader body (RMX Innofader calibration sheet)",
    tag="drw",
    tol=0.05,
)
src(
    "RMX_PP",
    "reloop_234052_Reloop_PP.jpg",
    title="Maker photo: RMX Innofader (first Mini Innofader without label), stem, slit, connector, cable",
    tag="photo",
    tol=0.2,
)
src(
    "RMX_AB1",
    "reloop_234052_Reloop_AB1.jpg",
    title="Maker photo: RMX Innofader with knob, end wall, slit, threaded holes",
    tag="photo",
    tol=0.2,
)
src(
    "FIRST",
    "djtechtools_PC230125-640x480.jpg",
    title="Real photo: first Mini Innofader from below, green board rev 2",
    tag="photo",
    tol=0.4,
)
src("FIRST2", "pcdn_miniinnofader-.jpg.optimal.jpg", title="Real photo: first Mini Innofader, slit, stem and carriage")
src("FIRST3", "innofader_Mini_Innofader_Pic.jpg", title="Maker photo: first Mini Innofader, plain black housing")
src(
    "OEM",
    "innofader_Mini_Innofader_OEM_version_with_Black_Background.png",
    title="Maker drawing: plain Mini Innofader (OEM) straight from the front",
    tag="drw",
    tol=0.2,
)
src(
    "PLUS_D",
    "innofader_Mini_Innofader_Plus2_Assembly_Drawing_upright.png",
    title="Maker drawing: Mini Innofader Plus, underside with label and two sockets",
    tag="drw",
    tol=0.2,
)
src(
    "PLUSS_D",
    "innofader_Mini_Innofader_Plus2_S_Assembly_Drawing_upright.png",
    title="Maker drawing: Mini Innofader Plus S, circuit board with every part",
    tag="drw",
    tol=0.2,
)
src(
    "PLUS_F",
    "bigcommerce_photo-shot.png_-_2025-07-31T135241.614__33475.1753984385.webp",
    title="Shop photo: Mini Innofader Plus, label side, bare stem, sockets below",
)
src(
    "PLUS_B",
    "bigcommerce_photo-shot.png_-_2025-07-31T135238.078__09483.1753984385.png",
    title="Shop photo: Mini Innofader Plus from behind at an angle: label, sockets, button",
)
src(
    "PLUS_C",
    "bigcommerce_photo-shot.png_-_2025-07-31T135235.425__66102.1753984385.png",
    title="Shop photo: the eight cables of the Mini Innofader Plus",
)
src(
    "PLUS_P",
    "bigcommerce_photo-shot.png_-_2025-07-31T135233.922__05776.1753984385.png",
    title="Shop photo: the three adapter plates of the Mini Innofader Plus from straight above",
)
src(
    "PLUS_K",
    "bigcommerce_photo-shot.png_-_2025-07-31T135236.760__34233.1753984386.png",
    title="Shop photo: complete box contents of the Mini Innofader Plus",
)
src(
    "STX",
    "innofader_mini_Pro_STX_Pic.jpg",
    title="Maker picture: Mini Innofader Pro STX, label side, blue knob with white stripe",
    tag="photo",
    tol=0.4,
)
src(
    "PRO_F",
    "innofader_Mini_Innofader_Pro_with_Black_Background.png",
    title="Maker drawing: Mini Innofader Pro straight from the front",
    tag="drw",
    tol=0.2,
)
src(
    "PRO_R",
    "innofader_mini_inno_Pro_Retail_photo2.jpg",
    title="Maker photo: Mini Innofader Pro in its bag, two sockets, cable, two knobs",
)
for k, f, t in (
    ("DW1", "djworx_mini-innofader_1.jpg", "PNP S from its left end with knob"),
    ("DW2", "djworx_mini-innofader_2.jpg", "PNP S, complete box contents"),
    ("DW3", "djworx_mini-innofader_3.jpg", "PNP P, complete box contents"),
    ("DW4", "djworx_mini-innofader_4.jpg", "PNP P from the unlabelled side, stem and slit"),
    ("DW5", "djworx_mini-innofader_5.jpg", "PNP P underside straight on: label, switch, ribbon cable"),
    ("DW6", "djworx_mini-innofader_6.jpg", "PNP P straight from the front, bare stem"),
    ("DW7", "djworx_mini-innofader_7.jpg", "PNP S straight from the front, bare stem, wrapped button"),
    ("DW8", "djworx_mini-innofader_8.jpg", "PNP S, bare circuit board straight on"),
    ("DW9", "djworx_mini-innofader_9.jpg", "PNP S, end of the board close up"),
    ("DW13", "djworx_mini-innofader_13.jpg", "PNP P with all its cables"),
    ("DW14", "djworx_mini-innofader_14.jpg", "PNP P, slide switch and LEDs close up"),
    ("DW15", "djworx_mini-innofader_15.jpg", "PNP S with knob and PNP P with bare stem side by side"),
    ("DW17", "djworx_mini-innofader_17.jpg", "PNP S with knob: end wall, slit, label"),
    ("RULE", "djworx_mini-innofader-denon-mc2000_10.jpg", "the knob beside a steel rule"),
):
    src(k, f, title="Real photo (review): " + t, tag="photo", tol=0.2)
src("INSIDE", "innofader_inno_rough_technology.jpg", title="Maker photo: inside of the original Innofader, rods and carriage")
src("INSIDEPAGE", url="https://www.innofader.com/feel.php", title="Maker: page on carriage, rails and lubricant", kind="page")
src(
    "PNPBODY",
    "innofader_Innofader_PNP.jpg",
    title="Maker photo: Innofader PNP body (body of the second Innobender), label side",
    tag="photo",
    tol=0.4,
)
src("ACC", "Innobender-PNP-Accessories.jpg", title="Maker sheet: box contents of the Innobender")
src("KIT_P", "Mini-Innofader-PNP-P-Kit-Contents.jpg", title="Maker sheet: box contents of the Mini Innofader PNP P")
src("KIT_PLUS", "Mini-Innofader-Plus-Kit-Contents.jpg", title="Maker sheet: box contents of the Mini Innofader Plus")
src("IB_M1", "Innobender-Manual-p1r2.jpg", title="Maker: Innobender manual, page 1")
src("IB_M2", "Innobender-Manual-p2r2.jpg", title="Maker: Innobender manual, page 2")
src("S4A", "pcdn_IMG_0120.jpg", title="Real photo: first Innobender on the S4 bracket, straight on")
src("S4B", "pcdn_IMG_0105.jpg", title="Real photo: first Innobender, screwing it to the S4 bracket")
src("STEP5", "innofader_step-5-mount-inno.jpg", title="Maker photo: first Innobender on the DJM-400 bracket")
src("TRIM", "A700000013768648.pdf", page=1, title="Bourns 3362 trimmer data sheet (same size and shape as the blue trimmers)")
src("PH", "ePH.pdf", page=2, title="JST PH connector data sheet", tag="pub")

# ------------------------------------------------------------------------------------------------- 2. TOOLS FOR THIS PACKET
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
    size = dict(w=num_(hi[0] - lo[0]), d=num_(hi[1] - lo[1]), h=num_(hi[2] - lo[2]))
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
    t = num_ or (lambda v: photo(v, "GB1", "place of the unit in the layout", 0.2))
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


WHITE, RED, GREEN = "#e9e9ea", "#c9241c", "#2f7d4a"

# ---------------------------------------------------------------------------------------------------------------- 3. BODY
W, D, H = (
    photo(89.4, "GB1", "length of the bracket, solved camera", 0.5),
    photo(61.9, "GB2", "board edge to front edge of the bracket", 0.5),
    photo(27.96, "GB2", "lower edge of the bracket to its top face", 0.4),
)
P.identity = dict(
    brand="Audio Innovate",
    model="Innobender and Mini Innofader family",
    maker="Audio Innovate",
    category="fader (mixer accessory)",
    status="Innobender, mini Innofader PNP P, PNP S and duo: legacy, no longer made; mini Innofader, Plus, Plus S, DJM, Pro: current",
    colours=["black", "nickel", "zinc"],
)
P.body(
    W,
    D,
    H,
    est(0, "has no feet: it hangs under the faceplate of the mixer", 0),
    corner_r=photo(1.4, "GB2", "corners of the wide bracket flange", 0.3),
    published=dict(
        width_mm=pub(77.5, "FIT"),
        thickness_mm=pub(13, "FIT"),
        depth_mm=pub(45, "FIT"),
        note="the maker's 77.5 x 13 x 45 mm is the fader housing alone, without bracket, stem and knob; W, D and H of this packet are the box round housing and bracket as mounted, up to the top face of the wide flange",
    ),
    feet=dict(count=0),
    engine=dict(
        body_color="#aeaa9f",
        face_color="#b4bdc0",
        top_color="#b4bdc0",
        legend_color="#e9e9ea",
        top_roughness=0.35,
        top_metalness=0.9,
    ),
)
UNITS["innobender"] = (0.0, 0.0, 0.0)
OX, OY, OZ = 44.7, 45.1, 1.32  # fader axes -> packet
bx = lambda x0, x1, z0, z1, u0, u1, **k: dict(
    box=[r2(x1 - x0), r2(z1 - z0), r2(u1 - u0)], at=[r2(OX + (x0 + x1) / 2), r2(OY + (z0 + z1) / 2), r2(OZ + u0)], **k
)
SIDE = lambda L: [[r2(OY + z), r2(OZ + u)] for z, u in L]  # outline seen from the end: [z, up]
G1 = lambda how, tol=0.3: lambda v: photo(v, "GB1", how, tol)
G2 = lambda how, tol=0.2: lambda v: photo(v, "GB2", how, tol)
NICKEL, ZINC, BLACK = "#aeaa9f", "#b4bdc0", "#1c1b1d"
STEEL = dict(material="nickel-plated steel", colour=NICKEL, finish="nickel, fine brushed, a little cloudy")

# housing: one folded sheet (stem face, both ends, plate over the circuit board); the printed cover is a sheet of its own
END = [
    (-36.1, 1.0),
    (-1.1, 1.0),
    (-1.1, 10.7),
    (-2.0, 11.45),
    (-35.0, 11.5),
    (-36.1, 10.4),
    (-36.1, 10.3),
    (-38.7, 10.3),
    (-38.9, 10.5),
    (-38.9, 11.3),
    (-38.7, 11.47),
    (-35.4, 11.47),
]
WALL = [
    (-36.1, 1.0),
    (-1.1, 1.0),
    (-1.1, 10.7),
    (-2.0, 11.48),
    (-35.0, 11.48),
    (-36.05, 10.35),
    (-36.05, 4.2),
    (-38.7, 4.2),
    (-38.9, 4.0),
    (-38.9, 1.5),
    (-38.7, 1.26),
    (-36.1, 1.26),
]
UPTAB = [(-35.5, 10.32), (-38.6, 10.32), (-38.9, 10.6), (-38.9, 11.2), (-38.6, 11.47), (-35.2, 11.47)]
shell = [bx(-38.3, 38.3, -0.5, 0.0, 0.5, 12.35), bx(-38.2, 38.2, -36.2, -0.5, 11.85, 12.35)]
for s in (-1, 1):
    shell.append(dict(side=SIDE(WALL), w=0.5, at=[r2(OX + s * 38.5), 0, 0]))
    shell.append(dict(side=SIDE(UPTAB), w=0.5, at=[r2(OX + s * 38.5), 0, 0]))
    shell.append(
        dict(
            path=[[r2(OX + s * 38.15), r2(OY - 35.0), r2(OZ + 12.0)], [r2(OX + s * 38.15), r2(OY - 1.5), r2(OZ + 12.0)]], dia=0.7
        )
    )  # rolled edge of the plate
    for z in (-33.92, -17.9, -4.1):
        shell.append(bx(s * 38.85 - 0.15, s * 38.85 + 0.15, z - 0.65, z + 0.65, 0.0, 1.86))
        shell.append(bx(min(s * 36.0, s * 39.0), max(s * 36.0, s * 39.0), z - 0.65, z + 0.65, -0.3, 0.0))
shell.append(dict(bx(-28.3, 28.3, -2.0, 1.0, 4.0, 8.3), cut=True))
for s in (-1, 1):
    shell.append(dict(cyl=[2.5, 4], at=[r2(OX + s * 32.5), r2(OY - 2), r2(OZ + 6.15)], axis=[0, 1, 0], cut=True))
piece(
    "bender_shell",
    "Innobender housing: stem face, both ends and board plate folded from one sheet",
    "chassis",
    shell,
    G2("end view, solved camera"),
    "innobender",
    "body.shell",
    dims=dict(
        sheet=est(0.5, "edge of the board plate reads 0.45 mm in the end view", 0.1),
        screw_hole_spacing=pub(65, "FIT"),
        screw_hole_thread=est(3.0, "maker: M3 style screw; the hole is drawn with its core 2.5 mm", 0.1),
        slit_long=photo(56.6, "GB1", "gap in the folded cover on the stem face", 0.5),
        slit_wide=est(4.3, "hidden behind the bracket; the stem is 1.15 thick and 1.1 mm off the middle", 1.0),
    ),
    detail=[
        "Three hooks at each end are bent over the edge of the printed cover.",
        "Two tabs at the rear of each end, the board and the sockets stand out between them.",
        "Both rear corners of the ends are cut at 45 degrees, 1.1 mm.",
        "A yellow test mark of a marker pen is on one end wall of the pictured sample: leave it out.",
    ],
    refs=[
        ("GB2", "end wall, tabs, hooks, folded edge", [0, 1420, 1480, 1920]),
        ("GB3", "other view of the end wall and the hooks"),
        ("GB1", "outline from the label side"),
        ("PNPBODY", "the same body without bracket"),
    ],
    build=[
        "Fold the U of stem face and board plate from 0.5 mm sheet.",
        "Add both ends with their tabs, then bend the hooks over the cover.",
        "Cut the slit and the two threaded holes.",
    ],
    unknown=["shape of the slit's edges: the bracket covers them on every picture of this version"],
    **STEEL,
)
cover = [
    bx(-37.9, 37.9, -36.2, -0.1, 0.0, 0.5),
    bx(-28.3, 28.3, -0.5, 0.0, 0.3, 3.6),
    dict(cyl=[2.6, 4], at=[r2(OX), r2(OY - 7.6), r2(OZ - 1)], cut=True),
]
piece(
    "bender_cover",
    "Innobender cover sheet under the label, with a lip along the slit",
    "plate",
    cover,
    G1("label plane, solved camera"),
    "innobender",
    "body.cover",
    dims=dict(
        sheet=est(0.5, "same sheet as the housing", 0.1),
        tension_hole_dia=photo(2.6, "GB1", "hole at TENSION ADJUST", 0.4),
        lip_length=photo(56.6, "GB1", "gap ends at x -28.3 and 28.3", 0.5),
        lip_height=est(3.3, "lip is seen only edge-on", 1.0),
    ),
    detail=["The tension screw of the fader is reached through the hole in the label."],
    refs=[("GB1", "cover, its edge and the hole"), ("GB3", "cover edge with the hooks over it")],
    build=["Flat sheet, lip bent up 90 degrees between the two gaps, one hole."],
    **STEEL,
)
LX0, LX1, LZ0, LZ1 = -35.1, 34.35, -34.37, -2.66
piece(
    "bender_label",
    "Innobender label: settings and quick start",
    "label",
    [bx(LX0, LX1, LZ0, LZ1, -0.1, 0.0), dict(cyl=[2.6, 2], at=[r2(OX), r2(OY - 7.6), r2(OZ - 1)], cut=True)],
    G1("printed plane laid flat with the solved camera", 0.4),
    "innobender",
    "body.label",
    material="printed film",
    colour="#232225",
    finish="satin black, white, red and green print",
    detail=[
        "Lies on the underside as mounted; read it from below with the knob side up.",
        "The maker's sign and name at the left end stay a blank zone.",
    ],
    refs=[("GB1", "whole label"), ("GB3", "label from the other side"), ("PNPBODY", "the same label straight on")],
    build=["Film 0.1 mm with one hole; print the texts of the plane 'inno_label'."],
)

# circuit board and what stands on it; the board lies right under the board plate and stands out at the rear
BU = 10.95  # its lower face, up
board = [bx(-37.3, 37.0, -45.1, -14.0, BU, BU + 0.85)]
smd = lambda x0, x1, z0, z1, h, code, **k: bx(x0, x1, z0, z1, BU - h, BU, colour=code, **k)
board += [
    smd(8.35, 9.4, -44.5, -42.0, 0.9, "#d9d2b4"),
    smd(10.3, 11.35, -44.5, -42.0, 0.9, "#d9d2b4"),
    smd(13.5, 15.5, -42.4, -40.4, 1.1, "#232326"),
    smd(19.0, 21.2, -42.4, -40.4, 1.1, "#232326"),
    smd(12.0, 16.0, -44.8, -43.2, 0.5, "#26262a"),
    smd(21.5, 25.7, -44.8, -43.2, 0.5, "#26262a"),
    smd(22.7, 29.1, -42.6, -38.6, 1.5, "#1d1d20"),
]
for i in range(5):
    board.append(
        dict(cyl=[1.6, 1.0], at=[r2(OX - 35.3 + 2.0 * i), r2(OY - 42.3), r2(OZ + BU + 0.85)], colour="#8f8d88", metal=True)
    )
for i in range(4):
    board.append(
        dict(cyl=[1.6, 1.0], at=[r2(OX - 0.9 + 2.0 * i), r2(OY - 42.3), r2(OZ + BU + 0.85)], colour="#8f8d88", metal=True)
    )
piece(
    "bender_board",
    "Innobender circuit board, part that stands out at the rear",
    "panel",
    board,
    G2("board edge and faces, solved camera"),
    "innobender",
    "body.board",
    dims=dict(
        thickness=photo(0.85, "GB2", "end of the board", 0.15),
        stands_out=photo(8.9, "GB2", "from the board plate to the rear edge", 0.3),
    ),
    material="glass epoxy board",
    colour="#2c6b47",
    finish="green lacquer, glossy",
    detail=[
        "Solder joints of the sockets on the upper face.",
        "Two small LEDs, two SOT-23 parts, two resistors and one IC at the rear edge on the label side.",
    ],
    refs=[
        ("GB2", "board end and solder joints", [0, 1420, 330, 1620]),
        ("GB1", "parts along the rear edge"),
        ("GB3", "board end from below"),
    ],
    build=["Board 0.85 mm.", "Add the parts as listed, all on the label side."],
    unknown=["how far the board runs into the housing (drawn 31 mm deep)"],
)


def ph_top(n, x0, z0, unit_pins="#c9c4b4"):
    """JST PH header, top entry, hanging from the board: its left rear corner at x0, z0; opening toward the label side"""
    w = 2.0 * (n - 1) + 3.9
    u1, u0 = BU, BU - 6.0
    S = [bx(x0, x0 + w, z0, z0 + 4.5, u0, u1)]
    S.append(dict(bx(x0 + 0.8, x0 + w - 0.8, z0 + 0.65, z0 + 3.9, u0 - 0.1, u0 + 4.2), cut=True))
    S.append(dict(bx(x0 + 2.9, x0 + w - 2.9, z0 + 3.5, z0 + 4.6, u0 - 0.1, u0 + 4.2), cut=True))
    for x in (x0 - 0.1, x0 + w - 0.75):
        S.append(dict(bx(x, x + 0.85, z0 + 1.2, z0 + 2.25, u0 - 0.1, u0 + 2.0), cut=True))
    for i in range(n):
        x = x0 + 1.95 + 2 * i
        S.append(bx(x - 0.25, x + 0.25, z0 + 1.45, z0 + 1.95, u0 + 1.3, u1, colour=unit_pins, metal=True))
    return S


PHN = lambda v: photo(v, "GB2", "measured 6.1 high and 4.5 deep; JST PH drawing: 4.5 deep, 2.0 pitch", 0.15)
for n, x0, code in ((5, -37.45, "socket_ph5"), (4, -2.35, "socket_ph4")):
    piece(
        code,
        f"{n}-pin socket, JST PH type, top entry",
        "socket",
        ph_top(n, x0, -43.85),
        PHN,
        "innobender",
        f"body.socket_{n}pin",
        look=dict(type="socket", style="jst_ph"),
        dims=dict(pitch=pub(2.0, "PH"), depth=pub(4.5, "PH"), pins=pub(n, "GB1")),
        material="polyamide PA 66",
        colour="#dedbd0",
        finish="natural white, slightly see-through",
        standard="JST B%dB-PH-K (by its shape and size)" % n,
        detail=[
            "Opening looks to the label side, notch in both end walls, wide opening in the long wall on the side of the housing.",
            "5-pin: innoJUSTER. 4-pin: XF CABLE." if n == 5 else "This is the socket for the mixer cable (XF CABLE).",
        ],
        refs=[
            ("GB1", "both white sockets under the label", [130, 1080, 640, 1220]),
            ("GB2", "end of the 5-pin socket", [30, 1560, 230, 1780]),
            ("PH", "drawing of the connector type"),
        ],
        build=["Box with its opening, two notches, pins 0.5 mm square."],
    )
trim = []
piece(
    "trimmer",
    "Trimmer for cut-in and curve, blue with yellow cross-slot rotor",
    "knob",
    [
        bx(-24.9, -17.9, -44.0, -37.4, BU - 4.88, BU, r=0.3),
        dict(cyl=[3.84, 0.3], at=[r2(OX - 21.4), r2(OY - 40.7), r2(OZ + BU - 4.88 + 0.05)], axis=[0, 0, -1], colour="#b9992c"),
        dict(bx(-22.79, -20.01, -41.02, -40.38, BU - 5.4, BU - 4.45), cut=True),
        dict(bx(-21.72, -21.08, -42.09, -39.31, BU - 5.4, BU - 4.45), cut=True),
    ],
    lambda v: photo(v, "GB1", "7.0 mm wide in the label plane; size as the common 3362 trimmer 6.99 x 6.60 x 4.88", 0.3),
    "innobender",
    "body.trimmer_cut_in",
    look=dict(type="knob", style="trimmer"),
    dims=dict(
        rotor_dia=photo(3.6, "GB1", "yellow disc", 0.4),
        slot_w=tp(0.64, "TRIM"),
        slot_l=tp(2.77, "TRIM"),
        slot_deep=tp(0.89, "TRIM"),
        turn_deg=tp(240, "TRIM"),
    ),
    material="plastic",
    colour="#1c4f7c",
    finish="blue, matt; rotor yellow",
    motion=dict(kind="rotate", axis="toward the label side", range_deg=tp(240, "TRIM")),
    detail=["Cross slot in the rotor, turned with a small screwdriver from the label side."],
    refs=[
        ("GB1", "both trimmers", [270, 1110, 480, 1200]),
        ("PNPBODY", "both trimmers from the label side"),
        ("TRIM", "drawing of the common trimmer of this size"),
    ],
    build=["Blue block, yellow rotor with a cross slot 0.64 wide."],
)
P.place(
    "trimmer",
    "body.trimmer_curve",
    *[photo(v, "GB1", "label plane", 0.3) for v in (OX - 13.6, OY - 40.7, OZ + BU - 5.18)],
    parent="innobender",
)
JX = -6.55
piece(
    "jumper_header",
    "Pin header for the jumper TEST / RUN",
    "terminal",
    [bx(JX - 2.54, JX + 2.54, -44.6, -39.5, BU - 2.5, BU)]
    + [
        bx(JX + a - 0.32, JX + a + 0.32, z - 0.32, z + 0.32, BU - 8.5, BU, colour="#c8b98a", metal=True)
        for a in (-1.27, 1.27)
        for z in (-43.3, -40.8)
    ],
    lambda v: est(v, "standard 2.54 mm header, mostly hidden by its jumper", 0.5),
    "innobender",
    "body.jumper_header",
    material="plastic, gold-plated pins",
    colour="#17171a",
    finish="black, satin",
    refs=[
        ("GB1", "between trimmers and 4-pin socket", [460, 1080, 520, 1150]),
        ("GB3", "header and jumper from below", [1850, 1140, 2000, 1400]),
    ],
    build=["Block 5.1 x 5.1 x 2.5 with four pins."],
)
piece(
    "jumper",
    "Jumper with a long handle",
    "switch",
    [bx(JX - 2.5, JX + 0.1, -44.7, -39.4, BU - 8.6, BU - 2.5, r=0.2), bx(JX - 2.4, JX, -44.6, -39.5, BU - 14.6, BU - 8.6, r=0.3)]
    + [bx(JX - 2.62, JX - 2.48, z - 0.5, z + 0.5, BU - 7.5, BU - 3.0, colour="#c8b98a", metal=True) for z in (-43.3, -40.8)],
    lambda v: photo(v, "GB3", "handle beside the label edge", 0.8),
    "innobender",
    "body.jumper",
    look=dict(type="switch", style="jumper"),
    material="plastic, metal contacts",
    colour="#17171a",
    finish="black, satin",
    motion=dict(kind="move", states=["TEST", "RUN"]),
    detail=["Sits on the left pair of pins to run the fader, on the right pair to test the polarity."],
    refs=[
        ("GB3", "handle with its contacts", [1850, 1140, 2000, 1400]),
        ("GB1", "place", [440, 1060, 530, 1200]),
        ("PNPBODY", "jumper from the label side"),
    ],
    build=["Cap 2.6 x 5.3 with a flat handle above it."],
)
piece(
    "calibration_button",
    "Calibration button (tact switch)",
    "button",
    [
        bx(30.3, 36.3, -44.1, -38.1, BU - 3.6, BU, r=0.2),
        dict(cyl=[3.5, 1.4], at=[r2(OX + 33.3), r2(OY - 41.1), r2(OZ + BU - 3.6)], axis=[0, 0, -1], colour="#4a3328"),
    ],
    lambda v: photo(v, "GB1", "right end of the board", 0.5),
    "innobender",
    "body.calibration_button",
    look=dict(type="button", style="tact"),
    material="plastic, steel frame",
    colour="#2a2a2c",
    finish="black with a brown round plunger",
    motion=dict(kind="press", axis="toward the board", travel_mm=est(0.25, "usual for 6 mm tact switches", 0.1)),
    detail=["Below the word CALIBRATION of the label."],
    refs=[("GB1", "right end below the label", [770, 1030, 840, 1100]), ("PNPBODY", "the same place straight on")],
    build=["6 x 6 mm switch body, round plunger."],
)
INS = [(-13.3, 12.4), (-36.0, 12.45), (-41.0, 13.4), (-45.1, 14.9)]
piece(
    "insulator_sheet",
    "Insulating sheet over the board plate and the board",
    "other",
    [dict(side=SIDE(strip(INS, 0.15)), w=76.0, at=[r2(OX - 0.3), 0, 0], alpha=0.75)],
    G2("sheet and its two ends, solved camera", 0.4),
    "innobender",
    "body.insulator",
    dims=dict(thickness=est(0.15, "thin polyester film, edge not visible", 0.08)),
    material="polyester film",
    colour="#d3d4cf",
    finish="milky white, see-through, satin",
    detail=["Glued to the board plate, rises to 3 mm above the board at its rear edge because of the solder joints."],
    refs=[("GB2", "whole sheet", [0, 940, 1420, 1510]), ("GB3", "sheet edge from below")],
    build=["Film 76 wide, 32 long, bent up along the rear edge of the housing."],
)

# mounting bracket for the DJM-350 and DJM-400: 90 degrees
T, HALF = 1.02, 44.7
BR = (
    [(0.17, -1.32), (1.19, -1.32), (1.19, 24.4)]
    + arc(2.41, 24.4, 1.22, 180, 90)[1:]
    + [(16.83, 25.62), (16.83, 26.64), (2.4, 26.64)]
    + arc(2.4, 24.41, 2.23, 90, 180)[1:]
)
SL = lambda x0, x1, w, at, axis, t=6: dict(box=[r2(x1 - x0), w, t], r=r2(w / 2 - 0.01), at=at, axis=axis, cut=True)
br = [
    dict(side=SIDE(BR), w=89.4, at=[r2(OX), 0, 0]),
    SL(-27.84, 27.56, 3.3, [r2(OX - 0.14), r2(OY + 9.56), r2(OZ + 22)], [0, 0, 1], 8),
    SL(-27.38, 27.82, 3.3, [r2(OX + 0.22), r2(OY - 2), r2(OZ + 6.1)], [0, 1, 0]),
]
for s in (-1, 1):
    br.append(
        dict(
            rz=[[1.7, -1], [1.7, 0], [3.05, 1.05], [3.05, 2]],
            at=[r2(OX + s * 32.5), r2(OY + 0.17), r2(OZ + 6.15)],
            axis=[0, 1, 0],
            cut=True,
        )
    )
    br.append(dict(cyl=[4.2, 4], at=[r2(OX + s * 39.92), r2(OY + 9.43), r2(OZ + 24)], cut=True))
BRN = lambda v: photo(v, "GB1", "solved from four pictures at once", 0.4)
piece(
    "bracket_djm",
    "Mounting bracket 90 degrees for DJM-350 and DJM-400",
    "plate",
    br,
    BRN,
    "innobender",
    "body.bracket",
    dims=dict(
        sheet=photo(1.02, "GB2", "both edges in the end view", 0.07),
        slit_long=photo(55.3, "GB1", "both slits", 0.5),
        slit_wide=photo(3.3, "GB1", "both slits", 0.2),
        nut_spacing=photo(79.8, "GB1", "clinch nuts", 0.5),
        screw_spacing=pub(65, "FIT"),
    ),
    material="zinc-plated steel",
    colour=ZINC,
    finish="bluish zinc with faint rainbow tint, sheared edges brighter",
    detail=[
        "Upright flange lies on the stem face of the fader, wide flange under the faceplate of the mixer.",
        "Two countersunk holes in the upright flange, two clinch nuts in the wide flange.",
    ],
    refs=[
        ("GB1", "whole bracket from the label side", [0, 440, 910, 800]),
        ("GB2", "both flanges from the end", [1330, 500, 2000, 1990]),
        ("GB0", "from the front"),
        ("ACC", "listed as plate for DJM-350/400"),
    ],
    build=[
        "Bend 1.0 mm sheet 90 degrees, inner radius 1.2.",
        "Cut the slits with round ends, countersink two holes, press in the nuts.",
    ],
)
nut = [
    dict(
        rz=[[1.25, 0], [3.0, 0], [3.0, 2.14], [2.1, 2.14], [2.1, 3.1], [1.25, 3.1], [1.25, 0]],
        at=[r2(OX - 39.92), r2(OY + 9.43), r2(OZ + 25.62 - 2.14)],
    )
]
piece(
    "clinch_nut",
    "Clinch nut M3 of the brackets",
    "screw",
    nut,
    lambda v: photo(v, "GB1", "solved from four pictures at once", 0.15),
    "innobender",
    None,
    place=False,
    look=dict(type="screw"),
    dims=dict(
        thread=est(3.0, "takes the M3 screws of the kit", 0.1), sticks_out=photo(2.14, "GB2", "below the wide flange", 0.13)
    ),
    material="steel, zinc-plated",
    colour="#c3c7c8",
    finish="bright zinc",
    refs=[
        ("GB1", "both nuts from below", [60, 500, 830, 650]),
        ("GB2", "nut from the side", [1640, 1040, 1830, 1190]),
        ("GB3", "close view", [460, 1170, 610, 1320]),
    ],
    build=["Ring 6.0 x 2.14 with a neck 4.2 pressed into the sheet."],
)
for s, n in ((-1, "left"), (1, "right")):
    P.place(
        "clinch_nut",
        f"body.clinch_nut_{n}",
        *[photo(v, "GB1", "solved", 0.3) for v in (OX + s * 39.92, OY + 9.43, OZ + 25.62 - 2.14)],
        axis=(0, 0, 1),
        parent="body.bracket",
    )
P.part(
    "screw_flat_slotted",
    "Countersunk screw M3 x 8, black, slotted, insulating",
    "screw",
    dict(dia=photo(5.95, "GB0", "head beside the bracket slit", 0.2), h=pub(8, "KIT_P")),
    look=dict(type="screw", style="slotted"),
    dims=dict(slot_w=photo(0.8, "GB1", "slot of the head", 0.2), thread=pub(3, "KIT_P")),
    profile=dict(
        solids=[
            dict(rz=[[0, 0], [1.2, 0], [1.5, 0.4], [1.5, 6.35], [2.95, 7.9], [2.95, 8.0], [0, 8.0]]),
            dict(box=[7, 0.8, 1.2], at=[0, 0, 7.1], cut=True),
        ],
        c="photo",
        src="GB0",
        tol=0.2,
        base="tip of the thread",
    ),
    material="polyamide (insulated screw, by the maker's list)",
    colour="#1a1a1c",
    finish="black, satin",
    refs=[
        ("GB0", "two heads in the upright flange", [280, 1760, 830, 1940]),
        ("GB1", "two heads", [180, 640, 820, 780]),
        ("KIT_P", "listed: insulated black slotted screws M3 x 8"),
    ],
    build=["Turn the 90 degree head and the shaft, cut the slot."],
)
for s, n in ((-1, "left"), (1, "right")):
    P.place(
        "screw_flat_slotted",
        f"body.screw_{n}",
        *[photo(v, "GB1", "solved", 0.3) for v in (OX + s * 32.5, OY + 1.19 - 8.0, OZ + 6.15)],
        axis=(0, 1, 0),
        parent="body.bracket",
        note="point = tip of the thread; the head lies flush in the upright flange",
    )

# stem of the fader, stem adapter, its screws, the knob
SK = dict(material="nickel-plated steel", colour="#b9b6ac", finish="nickel, satin")
piece(
    "bender_stem",
    "Innobender fader stem with two holes",
    "lever",
    [
        bx(-4.0, 4.0, -8.0, 12.3, 4.25, 5.4, r=0.1),
        dict(cyl=[3.0, 4], at=[r2(OX + 2.15), r2(OY + 10.16), r2(OZ + 3)], cut=True),
        dict(cyl=[3.0, 4], at=[r2(OX - 0.43), r2(OY + 5.33), r2(OZ + 3)], cut=True),
    ],
    lambda v: photo(v, "GB3", "two pictures from below, solved cameras", 0.3),
    "innobender",
    "stem",
    dims=dict(
        width=pub(8, "FIT"), thickness=photo(1.15, "GB3", "edge", 0.15), hole_dia=est(3.0, "threaded for the M3 screws", 0.2)
    ),
    detail=["Two holes for the screws of the stem adapter, one behind the other and 2.6 mm aside."],
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    refs=[
        ("GB3", "stem between the bracket and the adapter", [780, 560, 1060, 900]),
        ("GB1", "end of the stem with both screws", [440, 580, 530, 760]),
        ("FIT", "stem width 8 mm, travel 41 mm"),
    ],
    build=["Strip 8 x 1.15, two threaded holes."],
    unknown=["length inside the housing"],
    **SK,
)
AD = [(3.0, 5.9), (11.7, 5.9)] + arc(11.7, 7.75, 1.85, -90, -8, 5)[1:] + [(10.45, 22.5), (10.12, 24.4), (10.12, 44.0)]
piece(
    "stem_adapter_djm",
    "Stem adapter for DJM-350 and DJM-400, bent",
    "lever",
    [dict(side=SIDE(strip(AD, 0.9)), w=8.0, at=[r2(OX), 0, 0])],
    lambda v: photo(v, "GB2", "three pictures, solved cameras", 0.4),
    "innobender",
    "stem_adapter",
    dims=dict(
        thickness=photo(0.9, "GB2", "edge of the leg", 0.12),
        width=photo(8.0, "GB0", "7.6 to 8.5 in three pictures", 0.5),
        foot_length=photo(10.0, "GB3", "foot under the screws", 0.5),
        leg_lean_deg=photo(13.4, "GB2", "leg between the slit and the bend", 1.5),
    ),
    detail=[
        "Foot lies on the fader stem, held by two M3 screws whose threads stand out above it.",
        "Its upper end stands in the knob.",
    ],
    refs=[
        ("GB2", "side outline in the slit", [1600, 470, 1760, 1340]),
        ("GB3", "bend and foot", [500, 600, 1060, 1200]),
        ("GB0", "front", [590, 1650, 760, 1920]),
        ("ACC", "listed as DJM-350/400 stem"),
    ],
    build=[
        "Strip 8 x 0.9, bend the foot 98 degrees with 1.4 mm inner radius, bend the leg upright under the knob, tap two M3 holes in the foot."
    ],
    unknown=["how far the end reaches into the knob (drawn 9 mm)"],
    material="zinc-plated steel",
    colour="#b7bdbf",
    finish="zinc, bright",
)
CAPN = lambda v: photo(v, "GB3", "close view from below", 0.25)
P.part(
    "screw_socket",
    "Socket head screw M3 of the stem adapter",
    "screw",
    dict(dia=CAPN(5.5), h=CAPN(9.75)),
    look=dict(type="screw", style="hex_socket"),
    dims=dict(
        head_h=CAPN(3.0),
        hex=est(2.5, "hexagon of an M3 socket head screw", 0.1),
        thread=est(3.0, "M3 by the maker's list of hex screws and the 3 mm thread on the pictures", 0.1),
    ),
    profile=dict(
        solids=[
            dict(rz=[[0, 0], [1.2, 0], [1.5, 0.35], [1.5, 6.75], [2.75, 6.75], [2.75, 9.5], [2.5, 9.75], [0, 9.75]]),
            dict(
                xy=[[1.44 * math.cos(math.radians(a)), 1.44 * math.sin(math.radians(a))] for a in range(0, 360, 60)],
                h=2,
                at=[0, 0, 8.25],
                cut=True,
            ),
        ],
        c="photo",
        src="GB3",
        tol=0.25,
        base="tip of the thread",
    ),
    material="steel, nickel-plated",
    colour="#8c8a86",
    finish="nickel, glossy; threads dark",
    refs=[
        ("GB3", "both heads and thread ends", [800, 560, 1060, 900]),
        ("GB1", "both heads from the label side", [470, 590, 560, 740]),
        ("ACC", "listed: hex screws with washers"),
    ],
    build=["Cylinder head 5.5 x 3 with a 2.5 hexagon, shaft M3."],
)
WASH = lambda v: photo(v, "GB3", "between head and stem", 0.2)
P.part(
    "lock_washer",
    "Spring lock washer M3",
    "ring",
    dict(dia=WASH(5.6), h=WASH(0.8)),
    look=dict(type="ring"),
    profile=dict(
        solids=[
            dict(rz=[[1.6, 0], [2.8, 0], [2.8, 0.8], [1.6, 0.8], [1.6, 0]]),
            dict(box=[3, 0.35, 2], at=[2.8, 0, -0.5], turn=25, cut=True),
        ],
        c="photo",
        src="GB3",
        tol=0.2,
        base="lower face",
    ),
    material="steel, nickel-plated",
    colour="#8c8a86",
    finish="nickel",
    refs=[
        ("GB3", "under both heads", [800, 560, 1060, 900]),
        ("GB1", "edge of the washers"),
        ("ACC", "listed with the hex screws"),
    ],
    build=["Split ring."],
)
for i, (x, z) in enumerate(((2.15, 10.16), (-0.43, 5.33))):
    P.place(
        "screw_socket",
        f"adapter.screw_{i + 1}",
        *[photo(v, "GB3", "solved", 0.3) for v in (OX + x, OY + z, OZ + 10.2)],
        axis=(0, 0, -1),
        parent="stem_adapter",
        note="point = tip of the thread, above the foot of the adapter",
    )
    P.place(
        "lock_washer",
        f"adapter.washer_{i + 1}",
        *[photo(v, "GB3", "solved", 0.3) for v in (OX + x, OY + z, OZ + 3.45)],
        parent="stem_adapter",
    )

KNW, KNT, KND, KNH = 11.1, 6.8, 19.0, 14.0


def knob_solids(line="#a8282f", cap="#161618"):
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
        [KND / 2 - 0.35, KNH - 1.4],
        [KND / 2 - 0.75, KNH - 0.4],
        [KND / 2 - 1.4, KNH],
        [-KND / 2 + 1.4, KNH],
        [-KND / 2 + 0.75, KNH - 0.4],
        [-KND / 2 + 0.35, KNH - 1.4],
    ]
    return [
        dict(pts=front, d=30, within=dict(side=side, w=30)),
        dict(box=[KNW - 2.6, KND - 2.4, 9.5], r=0.5, at=[0, 0, -0.01], cut=True),
        dict(box=[1.0, 30, 0.35], at=[0, 0, KNH - 0.3], cut=True),
        dict(box=[1.0, 1, 30], at=[0, KND / 2 + 0.05, 0], cut=True),
        dict(box=[1.0, 1, 30], at=[0, -KND / 2 - 0.05, 0], cut=True),
        dict(box=[0.9, KND - 1.6, 0.2], at=[0, 0, KNH - 0.3], colour=line),
        dict(box=[0.9, 0.2, KNH - 1], at=[0, KND / 2 - 0.62, 0], colour=line),
        dict(box=[0.9, 0.2, KNH - 1], at=[0, -KND / 2 + 0.62, 0], colour=line),
        dict(box=[4.6, 6.4, 9.3], at=[0, 0, 0.4]),
        dict(box=[1.5, 4.4, 9.5], at=[0, 0, 0.2], cut=True),
    ]


KN = lambda v: photo(v, "RULE", "beside a steel rule, corrected for the distance", 0.4)
P.part(
    "knob",
    "Innofader knob, black with a red line",
    "fader_cap",
    dict(
        cap=dict(
            w=KN(KNW),
            d=photo(KND, "GB2", "18 to 19.7 in three solved pictures", 0.8),
            h=KN(KNH),
            color="#161618",
            line=True,
            line_color="#a8282f",
        )
    ),
    look=dict(type="crossfader"),
    dims=dict(
        top_w=KN(KNT),
        line_w=KN(0.9),
        hollow_deep=est(9.5, "open from below, the depth is in shadow", 2.0),
        stem_slot_w=est(1.5, "takes stems of 0.9 to 1.2 mm", 0.3),
    ),
    profile=dict(solids=knob_solids(), c="photo", src="RULE", tol=0.4, base="lower edge"),
    material="ABS (est)",
    colour="#161618",
    finish="fine satin grain; the red line lies in a shallow groove over front, top and back",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    detail=[
        "Hollow from below with a socket for the stem; open edge visible in the picture from below.",
        "A second knob in the box carries a silver dot inside and sits 1.2 mm higher on the stem.",
    ],
    refs=[
        ("RULE", "side by side with a steel rule"),
        ("GB0", "from the front", [530, 1460, 740, 1680]),
        ("GB3", "open underside", [0, 1010, 620, 1640]),
        ("GB2", "from the end", [1330, 0, 1940, 480]),
        ("DW17", "close view on the PNP S"),
    ],
    build=[
        "Body shared by the front outline and the side outline.",
        "Hollow it from below, 1.2 mm walls, stem socket in the middle.",
        "Cut the groove and lay the red line in it.",
    ],
    unknown=["inner ribs"],
)
KZ = 35.2
P.place(
    "knob",
    "knob",
    photo(OX, "GB1", "carriage drawn in the middle of its travel", 0.5),
    photo(OY + 10.12, "GB2", "over the upright end of the stem adapter", 0.4),
    photo(OZ + KZ, "GB2", "lower edge above the wide flange", 0.4),
    parent="stem_adapter",
)

# inside, seen only through the slit and on the maker's picture of the original Innofader
piece(
    "bender_carriage",
    "Carriage of the Innobender with the stem",
    "other",
    [bx(-7.0, 7.0, -11.0, -3.0, 2.0, 9.6, r=0.4)],
    lambda v: est(
        v,
        "inside the housing; shape from the maker's picture of the original Innofader, size from the room between cover and board",
        2.0,
    ),
    "innobender",
    "carriage",
    material="acetal plastic (est)",
    colour="#141416",
    finish="black, smooth",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    refs=[("INSIDE", "carriage on its rod"), ("INSIDEPAGE", "maker's text on carriage, rod and lubricant")],
    build=["Block with two bores for the rods; the stem is clamped in it."],
    unknown=["true shape: nobody shows it open for this version"],
)
piece(
    "bender_rods",
    "Guide rods of the Innobender",
    "other",
    [dict(cyl=[3.0, 75.0], at=[r2(OX - 37.5), r2(OY - 5.2), r2(OZ + u)], axis=[1, 0, 0]) for u in (3.9, 7.7)],
    lambda v: est(v, "inside the housing; the maker's picture of the original Innofader shows round polished rods", 1.0),
    "innobender",
    "rods",
    material="polished steel",
    colour="#8f9194",
    finish="polished, black reflections, a film of oil",
    refs=[("INSIDE", "polished rod"), ("INSIDEPAGE", "maker's text on the rails")],
    build=["Two round rods from end wall to end wall."],
    unknown=["diameter and place"],
)
P.control_of(
    ["stem", "stem_adapter", "adapter.screw_1", "adapter.screw_2", "adapter.washer_1", "adapter.washer_2", "knob", "carriage"],
    "fader.crossfader",
    (photo(OX, "GB1", "middle of the travel", 0.5), photo(OY + 10.12, "GB2", "stem adapter", 0.4)),
    "fader",
    "Crossfader: stem with carriage and knob",
    "crossfader",
    src="GB1",
    cap=dict(w=KNW, d=KND, h=round(KNH + KZ - 26.64, 2), color="#161618", line=True, line_color="#a8282f"),
    slot=dict(y=round(OY + 9.56, 2), x0=round(OX - 27.84, 2), x1=round(OX + 27.56, 2), w=3.3),
    travel_mm=41,
    motion=dict(kind="slide", axis="x", travel_mm=41),
)

# ------------------------------------------------------------------------------------------------------- 4. THE MINI INNOFADERS
GAP = 20.0
MX0 = 89.4 + GAP
for name, row, low in (
    ("mini_first", 0, 3.69),
    ("mini_plus", 1, 3.69),
    ("mini_plus_s", 2, 2.4),
    ("mini_pro_stx", 3, 3.69),
    ("pnp_p", 4, 0.75),
    ("pnp_s", 5, 2.4),
):
    UNITS[name] = (MX0, row * (16 + GAP), low)
C1 = lambda how="maker's CAD views, 2.1665 pt for each mm", tol=0.05: lambda v: drw(v, "CAD", how, tol)
m = lambda x0, x1, y0, y1, z0, z1, **k: dict(
    box=[r2(x1 - x0), r2(y1 - y0), r2(z1 - z0)], at=[r2((x0 + x1) / 2), r2((y0 + y1) / 2), r2(z0)], **k
)  # unit axes
u = lambda mx0, mx1, yy0, yy1, z0, z1, **k: m(
    72 - mx1, 72 - mx0, 16 - yy1, 16 - yy0, z0, z1, **k
)  # read in a picture of the underside

TOPZ, EDGE, SHEET = 11.0, 3.39, 0.51
case_ = [dict(inset=[[0, 0], [0, 7.11], [0.15, 7.46], [0.5, 7.61]], w=72.0, d=16.0, r=0.2, at=[36, 8, EDGE])]
case_.append(dict(m(SHEET, 72 - SHEET, SHEET, 16 - SHEET, 2.0, TOPZ - SHEET), cut=True))
case_.append(dict(m(7.47, 64.53, 8 - 1.36, 8 + 1.36, 9.0, 12.0), cut=True))
for x in (3.5, 68.5):
    case_.append(dict(rz=[[1.25, -3], [1.25, 0.62], [1.7, 1.0], [1.7, 2.0]], at=[x, 8, TOPZ - 1.0 + 0.02], cut=True))
for y in (1.33, 5.08, 8.82, 12.58):
    for x in (-0.5, 71.0):
        case_.append(dict(m(x, x + 1.5, y, y + 2.1, 3.0, 4.0), cut=True))
for x in (-0.2, 71.7):  # slit where the end wall meets the long walls
    for y in (-0.02, 15.72):
        case_.append(dict(m(x, x + 0.5, y, y + 0.3, 3.0, 9.4), cut=True))
for y in (0.0, 16 - SHEET):  # lugs that hold the circuit board, the same on both long sides
    for x in (10.0, 36.0, 62.0):
        case_ += [m(x - 1.4, x + 1.4, y, y + SHEET, 2.9, 3.6), m(x - 1.0, x + 1.0, y, y + SHEET, 1.5, 2.9)]
    case_ += [m(15.61, 20.39, y, y + SHEET, 0.9, 3.6), m(52.1, 55.9, y, y + SHEET, 0.9, 3.6)]
piece(
    "mini_case",
    "Mini Innofader housing, black, pressed from one sheet",
    "chassis",
    case_,
    C1(),
    "mini_first",
    "mini_first.case",
    dims=dict(
        sheet=drw(0.51, "CAD", "double lines of the end view", 0.05),
        width_published=pub(73, "HELP"),
        depth_published=pub(17, "HELP"),
        height_published=pub(11, "HELP"),
        slit_long=photo(57.06, "RMX_PP", "two solved pictures", 0.2),
        slit_wide=photo(2.72, "RMX_PP", "two solved pictures", 0.2),
        screw_hole_spacing=pub(65, "FIT"),
        screw_hole_core=est(2.5, "core of the M3 thread the maker names", 0.1),
    ),
    material="steel sheet, black",
    colour="#17161b",
    finish="smooth glossy black lacquer, mirrors the stem and the knob",
    detail=[
        "Five lugs on each long side reach through notches of the circuit board; the middle one is soldered to it.",
        "Embossed word on the long side without label: maker's mark of the housing, leave a blank zone (x 20.6 to 34.5, z 6.0 to 8.4).",
        "Threaded holes with a pressed rim.",
        "Four small windows in the lower edge of each end wall.",
    ],
    refs=[
        ("CAD", "end and side views in true scale"),
        ("RMX_PP", "face with the slit, side with the lugs"),
        ("RMX_AB1", "end wall with its windows"),
        ("DW4", "unlabelled side"),
        ("DW17", "end wall and slit"),
    ],
    build=[
        "Fold the box from 0.5 mm sheet, outer radius 0.5.",
        "Cut slit, two threaded holes and the end windows.",
        "Bend out nothing: the ten lugs run straight down.",
    ],
)
UN = ("mini_plus", "mini_plus_s", "mini_pro_stx", "pnp_p", "pnp_s")
LAY = lambda v: photo(v, "RMX_PP", "unit placed 20 mm beside the next one", 0.2)
for n in UN:
    put("mini_case", n, f"{n}.case", num_=LAY)


def mini_stem(top, shoulder):
    c = 0.5
    L = [
        [-2.5, 6.0],
        [2.5, 6.0],
        [2.5, shoulder - 0.2],
        [2.3, shoulder],
        [2.0, shoulder],
        [2.0, top - c],
        [2.0 - c, top],
        [-2.0 + c, top],
        [-2.0, top - c],
        [-2.0, shoulder],
        [-2.3, shoulder],
        [-2.5, shoulder - 0.2],
    ]
    return [dict(pts=L, d=1.2, at=[36, 8, 0])]


MS = dict(
    material="nickel-plated steel",
    colour="#dcd0b5",
    finish="nickel, satin, sheared edges",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    unknown=["length inside the housing"],
)
piece(
    "mini_stem_15",
    "Mini Innofader stem, 15 mm above the housing",
    "lever",
    mini_stem(26.0, 16.0),
    C1(),
    "mini_first",
    "mini_first.stem",
    dims=dict(
        foot_w=drw(5.0, "CAD", "side view", 0.05),
        upper_w=drw(4.0, "CAD", "side view", 0.05),
        thickness=drw(1.2, "CAD", "end view", 0.05),
        above_housing=drw(15.0, "CAD", "side view", 0.05),
        shoulder_above_housing=drw(5.0, "CAD", "side view", 0.05),
    ),
    detail=["Cross-section 1.2 x 4.0, below the shoulder 1.2 x 5.0; upper corners cut 0.5."],
    refs=[
        ("CAD", "side and end view"),
        ("DW7", "bare stem straight on, PNP S"),
        ("FIRST2", "first version"),
        ("OEM", "plain version"),
    ],
    build=["Flat strip with a shoulder on both sides."],
    **MS,
)
piece(
    "mini_stem_20",
    "Mini Innofader stem, 20 mm above the housing",
    "lever",
    mini_stem(31.2, 21.2),
    lambda v: photo(v, "DW6", "straight front picture, scaled by the 72 mm housing", 0.3),
    "pnp_p",
    "pnp_p.stem",
    dims=dict(
        foot_w=photo(4.95, "DW6", "front picture", 0.1),
        upper_w=photo(3.95, "DW6", "front picture", 0.1),
        thickness=drw(1.2, "CAD", "same strip", 0.1),
        above_housing=photo(20.2, "DW6", "front picture", 0.4),
        shoulder_above_housing=photo(10.2, "DW6", "front picture", 0.4),
    ),
    detail=["As the 15 mm stem, but the wide part is 5 mm longer."],
    refs=[
        ("DW6", "bare stem straight on", [1150, 130, 1450, 520]),
        ("DW4", "stem at an angle", [760, 260, 1000, 660]),
        ("DW15", "stem of the PNP P", [1330, 330, 1560, 700]),
    ],
    build=["Flat strip with a shoulder on both sides."],
    **MS,
)
for n in ("mini_plus_s", "mini_pro_stx", "pnp_s"):
    put("mini_stem_15", n, f"{n}.stem", num_=LAY)
put("mini_stem_20", "mini_plus", "mini_plus.stem", num_=LAY)
piece(
    "mini_carriage",
    "Carriage of the Mini Innofader",
    "other",
    [
        m(30.5, 41.5, 3.2, 12.8, 4.2, 9.0, r=0.4),
        m(32.0, 33.1, 7.4, 8.6, 9.0, 10.0, colour="#cfc7b4", metal=True),
        m(38.9, 40.0, 7.4, 8.6, 9.0, 10.0, colour="#cfc7b4", metal=True),
    ],
    lambda v: est(v, "inside the housing: only the top with two bright ends of its metal clip is seen through the slit", 1.5),
    "mini_first",
    "mini_first.carriage",
    material="plastic with a metal clip",
    colour="#141417",
    finish="black, satin",
    motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
    detail=["Two bright bent metal ends stand 1 mm beside the stem on both sides, just under the slit."],
    refs=[
        ("DW15", "both metal ends in the slit", [1330, 560, 1560, 700]),
        ("DW4", "the same from the other side", [760, 540, 1000, 680]),
        ("RMX_PP", "carriage top", [980, 1390, 1180, 1500]),
    ],
    build=["Block that slides on the rods, metal clip holds the stem."],
    unknown=["shape below the top"],
)
piece(
    "mini_rods",
    "Guide rods of the Mini Innofader",
    "other",
    [dict(cyl=[2.5, 70.9], at=[0.55, y, 7.6], axis=[1, 0, 0]) for y in (4.6, 8.0 + 3.4)]
    + [dict(cyl=[2.0, 70.9], at=[0.55, 8.0, 8.2], axis=[1, 0, 0])],
    lambda v: est(v, "one polished rod is seen in the slit; diameter and number behind the housing are not shown anywhere", 1.0),
    "mini_first",
    "mini_first.rods",
    material="polished steel",
    colour="#b9bcc0",
    finish="mirror-bright",
    refs=[
        ("DW15", "bright rod in the slit", [830, 580, 1400, 820]),
        ("RMX_PP", "bright rod in the slit", [1150, 1100, 1700, 1400]),
    ],
    build=["Round rods from end wall to end wall."],
    unknown=["diameter, number and place"],
)
for n in UN:
    put("mini_carriage", n, f"{n}.carriage", num_=LAY)
    put("mini_rods", n, f"{n}.rods", num_=LAY)

BLOW, BTOP = 1.8, 3.39


def outline():
    """circuit board seen from above in unit axes, with the notches for the lugs"""
    y0, y1, L = -0.1, 16.3, []
    cut = [(8.45, 11.55), (15.2, 20.8), (34.4, 37.6), (51.7, 56.3), (60.45, 63.55)]
    L += [(0.12, y0)]
    for a, b in cut:
        L += [(a, y0), (a, 0.75), (b, 0.75), (b, y0)]
    L += [(71.9, y0), (71.9, y1)]
    for a, b in cut[::-1]:
        L += [(b, y1), (b, 15.25), (a, 15.25), (a, y1)]
    return [list(q) for q in L + [(0.12, y1)]]


def on_board(table):
    """parts on the underside: (mx0, mx1, yy0, yy1, height, colour[, metal])"""
    S = []
    for q in table:
        x0, x1, y0, y1, h, code = q[:6]
        S.append(u(x0, x1, y0, y1, BLOW - h, BLOW, colour=code, **(dict(metal=True) if len(q) > 6 else {})))
    return S


IC, CAPA, RES, TIN, GOLD, LEDC = "#1b1b1e", "#b2946a", "#202024", "#b8b5aa", "#d0ae6e", "#e4dcc0"


def pins(x0, x1, y0, y1, n, w=0.24, h=0.35):
    """two rows of pins of an IC: rows at yy0 and yy1, n on each side"""
    step = (x1 - x0) / (n - 1)
    return [(x0 + i * step - w / 2, x0 + i * step + w / 2, y0, y1, h, TIN, 1) for i in range(n)]


def chip(x0, x1, y0, y1, px0, px1, ya, yb, n, h=1.1):
    return [(x0, x1, y0, y1, h, IC)] + pins(px0, px1, ya, yb, n)


def two(x0, x1, y0, y1, h, code, along):
    """a chip capacitor or resistor with its bright ends; along = 'x' or 'y'"""
    e = 0.2 * (x1 - x0 if along == "x" else y1 - y0)
    if along == "x":
        return [(x0 + e, x1 - e, y0, y1, h, code), (x0, x0 + e, y0, y1, h, TIN, 1), (x1 - e, x1, y0, y1, h, TIN, 1)]
    return [(x0, x1, y0 + e, y1 - e, h, code), (x0, x1, y0, y0 + e, h, TIN, 1), (x0, x1, y1 - e, y1, h, TIN, 1)]


BOARDZ = dict(xy=outline(), h=r2(BTOP - BLOW), at=[0, 0, BLOW])
FR4 = "glass epoxy board, cut edges yellow-brown"

# ---- circuit boards. Tables: mx from the left, yy from the printed side, as read in pictures of the underside -----------------------------
PNP_S = (
    [
        (0.49, 3.55, 8.26, 11.23, 0.05, GOLD, 1),
        (0.51, 3.54, 4.5, 7.52, 0.05, GOLD, 1),
        (68.53, 71.63, 11.77, 14.73, 0.05, GOLD, 1),
        (68.57, 71.65, 8.06, 11.04, 0.05, GOLD, 1),
        (68.65, 71.7, 4.41, 7.36, 0.05, GOLD, 1),
        (68.7, 71.75, 0.66, 3.59, 0.05, GOLD, 1),
    ]
    + two(2.61, 3.46, 12.45, 15.17, 0.9, CAPA, "y")
    + two(5.45, 8.24, 14.01, 15.21, 0.5, RES, "x")
    + two(5.42, 8.22, 11.76, 13.0, 0.5, RES, "x")
    + two(5.14, 8.05, 9.69, 10.86, 0.5, RES, "x")
    + [(5.92, 7.28, 6.95, 8.83, 1.0, IC)]
    + [(5.22, 5.92, y - 0.15, y + 0.15, 0.3, TIN, 1) for y in (7.05, 7.9, 8.75)]
    + [(7.28, 7.95, y - 0.15, y + 0.15, 0.3, TIN, 1) for y in (7.05, 8.75)]
    + two(9.14, 9.99, 8.13, 10.7, 0.5, RES, "y")
    + two(12.41, 13.76, 11.72, 15.52, 1.1, CAPA, "y")
    + two(14.86, 15.88, 11.13, 13.88, 0.5, RES, "y")
    + two(6.33, 9.02, 4.22, 5.48, 0.5, RES, "x")
    + two(4.2, 5.09, 1.94, 4.77, 0.9, CAPA, "y")
    + two(6.4, 7.33, 0.27, 3.11, 0.5, RES, "y")
    + two(1.97, 2.9, 1.39, 4.03, 0.5, RES, "y")
    + [(4.18, 7.25, 3.65, 5.65, 0.05, GOLD, 1)]
    + chip(19.39, 24.42, 6.92, 11.29, 19.92, 24.08, 11.29, 13.26, 7)
    + chip(19.39, 24.42, 6.92, 11.29, 19.92, 24.08, 5.4, 6.92, 7)[1:]
    + chip(27.42, 32.4, 5.62, 9.91, 27.87, 31.99, 9.91, 12.01, 7)
    + chip(27.42, 32.4, 5.62, 9.91, 27.87, 31.99, 4.05, 5.62, 7)[1:]
    + two(20.69, 23.57, 14.47, 15.59, 0.5, RES, "x")
    + two(25.44, 26.5, 8.15, 11.03, 0.9, CAPA, "y")
    + two(39.57, 42.37, 13.53, 14.77, 0.9, CAPA, "x")
    + [(34.19, 36.42, 7.53, 9.9, 0.9, IC)]
    + [(a, b, y - 0.12, y + 0.12, 0.3, TIN, 1) for a, b in ((33.31, 34.19), (36.42, 37.29)) for y in (7.75, 8.38, 9.0, 9.63)]
    + [(34.7, 37.72, 12.28, 14.79, 0.7, "#cfcabd", 1), (34.86, 37.61, 6.02, 7.11, 0.05, "#cfcabd", 1)]
    + [
        (a, b, y, y + 1.02, 0.05, "#cfcabd", 1)
        for a, b, y in (
            (43.45, 44.5, 14.23),
            (43.47, 44.53, 12.66),
            (43.46, 44.48, 10.55),
            (43.49, 44.51, 8.98),
            (41.17, 42.19, 10.53),
            (41.19, 42.21, 8.95),
        )
    ]
    + [(52.37, 55.81, 12.27, 13.85, 0.05, GOLD, 1), (52.4, 55.83, 1.68, 3.17, 0.05, GOLD, 1)]
    + [(45.64, 50.43, y, y + 1.0, 0.05, GOLD, 1) for y in (10.24, 8.27, 6.25, 4.24)]
    + [(56.1, 60.7, y, y + 1.0, 0.05, GOLD, 1) for y in (10.2, 8.22, 6.2, 4.2)]
    + [(63.6, 67.15, y, y + 1.0, 0.05, GOLD, 1) for y in (11.1, 9.2, 7.2)]
    + two(57.0, 60.2, 13.4, 14.5, 0.5, RES, "x")[1:]
    + two(57.0, 60.2, 11.5, 12.6, 0.5, RES, "x")[1:]
    + two(27.0, 28.4, 0.4, 2.6, 0.5, RES, "y")
    + two(23.9, 25.4, 0.4, 1.9, 0.5, RES, "x")
)
PIN = lambda mx, yy, low, out: [  # flat bent solder pin: lies on its pad, then runs straight down
    u(mx - 0.85, mx + 0.85, yy - 0.6, yy + 0.6, BLOW - 0.3, BLOW, colour="#c9c5b8", metal=True),
    u(mx - 0.45, mx + 0.45, yy - 1.4, yy - 1.1, low, BLOW, colour="#c9c5b8", metal=True),
]
SDOT = [
    dict(cyl=[1.25, 0.04], at=[r2(72 - a), r2(16 - b), BLOW - 0.04], colour=GOLD, metal=True)
    for a, b in (
        (14.87, 15.08),
        (11.4, 11.39),
        (17.52, 10.1),
        (8.86, 6.67),
        (3.62, 1.13),
        (16.84, 3.95),
        (15.83, 2.17),
        (19.03, 11.09),
        (19.02, 7.43),
        (24.96, 13.42),
        (26.42, 12.27),
        (26.85, 4.13),
        (29.48, 14.05),
        (31.41, 14.38),
        (32.9, 10.1),
        (33.25, 6.33),
        (32.94, 4.49),
        (32.34, 0.36),
        (38.91, 11.65),
        (39.85, 5.24),
        (45.41, 12.35),
        (47.41, 14.73),
        (49.91, 12.64),
        (47.43, 2.3),
        (47.42, 0.45),
        (53.66, 10.4),
        (59.38, 15.18),
        (57.73, 0.52),
        (59.41, 0.54),
        (56.4, 12.64),
    )
]
S2 = lambda v: photo(v, "GS2", "board laid flat on the maker's outline 72.0 x 16.0", 0.15)
piece(
    "board_pnp_s",
    "Circuit board of the Mini Innofader PNP S with its parts",
    "panel",
    [BOARDZ]
    + on_board(PNP_S)
    + SDOT
    + [q for mx, yy in ((1.05, 9.6), (1.05, 5.9)) for q in PIN(mx + 0.2, yy, -2.4, 1)]
    + [q for mx, yy in ((71.0, 13.2), (71.0, 9.5), (71.0, 5.8), (71.0, 2.1)) for q in PIN(mx - 0.2, yy, -2.4, 1)],
    S2,
    "pnp_s",
    "pnp_s.board",
    dims=dict(
        thickness=photo(1.55, "RMX_PP", "board edge in two solved pictures", 0.15),
        solder_pins=pub(6, "GS2"),
        pin_reach_below_board=photo(4.2, "GS0", "solved front picture", 0.3),
    ),
    material=FR4,
    colour="#24292e",
    finish="black lacquer, satin; white legends",
    detail=[
        "Legends: innoFADER mini PNP, rev 2, R, C, IC, LED, SW and J numbers beside the parts.",
        "Two chips with 14 pins, one with 8 pins, about 30 round gold test points.",
        "Six flat solder pins stand down at the ends: two at the right end, four at the left end as seen on the label side.",
    ],
    refs=[
        ("GS2", "whole board straight on"),
        ("DW8", "board of another sample straight on"),
        ("DW9", "end with the four pins close up"),
    ],
    build=[
        "Board with ten notches, 1.6 mm.",
        "Set every part of the list at its place.",
        "Solder the middle lug of the housing to its pad.",
    ],
)
piece(
    "adjust_button",
    "Adjust button on the board, yellow",
    "button",
    [
        u(10.97, 16.26, 5.09, 10.17, BLOW - 0.9, BLOW, colour="#4a4a46"),
        u(11.2, 16.0, 5.3, 9.95, BLOW - 1.15, BLOW - 0.9, colour="#8d8a7e", metal=True),
        dict(cyl=[3.6, 0.6], at=[r2(72 - 13.55), r2(16 - 7.4), BLOW - 1.15], axis=[0, 0, -1], bevel=0.25),
    ],
    lambda v: photo(v, "GS2", "board laid flat", 0.2),
    "pnp_s",
    "pnp_s.adjust_button",
    look=dict(type="button", style="tact"),
    material="plastic with steel frame",
    colour="#b99a1d",
    finish="yellow, slightly see-through dome",
    motion=dict(kind="press", axis="toward the board", travel_mm=est(0.25, "usual for this flat tact switch", 0.1)),
    refs=[
        ("GS2", "yellow dome between the parts", [500, 900, 780, 1150]),
        ("DW5", "the same button in the hole of the PNP P label", [380, 460, 470, 560]),
        ("DW8", "other sample"),
    ],
    build=["Frame 5.3 x 5.1, round dome 3.6."],
)
for n in ("mini_first", "mini_plus", "mini_plus_s", "mini_pro_stx", "pnp_p"):
    put("adjust_button", n, f"{n}.adjust_button", num_=LAY)
WB = [[4.0, 10.2, 1.5], [7.0, 10.6, 0.9], [8.0, 13.0, 0.4], [4.0, 17.5, -0.3], [-3.0, 20.5, -0.6], [-8.0, 21.5, -0.6]]
WC = [[4.0, 12.3, 1.5], [6.0, 13.2, 0.9], [6.0, 15.0, 0.3], [2.0, 18.6, -0.3], [-3.0, 22.2, -0.6], [-8.0, 23.4, -0.6]]
piece(
    "button_on_wires",
    "Outside calibration button on two wires (PNP S)",
    "button",
    [
        dict(path=WB, dia=1.3, colour="#2c5cb5"),
        dict(path=WC, dia=1.3, colour="#2c5cb5"),
        m(-15.0, -7.0, 19.3, 25.6, -2.2, 4.0, r=1.2, colour="#1b1b1d"),
        m(-18.2, -15.0, 19.4, 25.4, -2.1, 3.9, r=0.2),
        m(-18.5, -18.2, 19.4, 25.4, -2.1, 3.9, colour="#c9c7c0", metal=True),
        dict(cyl=[3.5, 1.4], at=[-18.5, 22.4, 0.9], axis=[-1, 0, 0], colour="#141416"),
    ],
    lambda v: photo(v, "DW17", "size of the 6 mm tact switch and its sleeve beside the housing", 0.6),
    "pnp_s",
    "pnp_s.button_on_wires",
    look=dict(type="button", style="tact"),
    material="plastic, steel frame, heat-shrink sleeve",
    colour="#2a2a2c",
    finish="black sleeve, bright steel frame, black plunger",
    detail=[
        "Two wires soldered to the third and fourth pad beside the pins; blue in one sample, grey in the other.",
        "Lies loose; drawn beside the left end as on the photos.",
    ],
    refs=[
        ("DW17", "wrapped button close up", [230, 900, 740, 1300]),
        ("GS0", "sample with blue wires"),
        ("DW7", "straight from the front", [110, 580, 420, 840]),
    ],
    build=["6 x 6 mm switch at the end of a black sleeve, two wires 1.3 mm."],
    unknown=["length of the wires (drawn 25 mm)"],
)

FIRST = (
    [(33.0, 40.0, 13.2, 15.9, 0.8, "#c4a886", 1)]
    + chip(14.7, 23.8, 5.6, 9.4, 15.6, 22.9, 9.4, 11.7, 7, 1.6)
    + chip(14.7, 23.8, 5.6, 9.4, 15.6, 22.9, 4.7, 5.6, 7)[1:]
    + [(0.2, 4.4, 5.9, 7.7, 1.2, IC)]
    + pins(0.9, 3.7, 7.7, 9.3, 4)
    + pins(0.9, 3.7, 5.2, 5.9, 4)
    + sum((two(26.5, 29.6, y - 0.65, y + 0.65, 0.5, RES, "x") for y in (15.3, 13.1, 11.0, 6.9, 4.7, 2.4)), [])
    + two(30.3, 31.9, 11.1, 13.7, 0.9, CAPA, "y")
    + two(30.0, 31.3, 2.1, 4.9, 0.9, CAPA, "y")
    + two(33.6, 36.6, 10.3, 11.6, 0.5, RES, "x")
    + two(33.3, 36.4, 5.0, 6.4, 0.5, RES, "x")
    + two(37.4, 40.0, 9.9, 11.5, 0.9, CAPA, "x")
    + two(37.4, 40.0, 5.1, 6.9, 0.9, CAPA, "x")
    + two(40.7, 43.5, 12.1, 13.7, 0.9, CAPA, "x")
    + two(40.0, 43.0, 3.4, 4.8, 0.5, RES, "x")
    + two(12.5, 14.4, 12.3, 16.0, 1.2, CAPA, "y")
    + two(15.3, 16.7, 12.3, 15.5, 0.9, CAPA, "y")
    + two(20.4, 23.3, 12.6, 14.0, 0.5, RES, "x")
    + two(4.3, 7.2, 14.3, 15.6, 0.5, RES, "x")
    + two(4.9, 7.7, 11.6, 12.9, 0.5, RES, "x")
    + two(0.6, 1.8, 10.8, 13.2, 0.5, RES, "y")
    + two(2.3, 3.6, 10.6, 13.2, 0.9, CAPA, "y")
    + two(6.8, 8.0, 8.2, 11.0, 0.5, RES, "y")
    + two(0.0, 1.2, 1.8, 4.6, 0.9, CAPA, "y")
    + two(2.6, 3.9, 1.9, 4.7, 0.5, RES, "y")
    + two(4.8, 6.4, 1.8, 4.8, 0.5, RES, "y")
    + [(66.5, 71.2, y - 0.45, y + 0.45, 0.05, GOLD, 1) for y in (12.6, 10.6, 8.6, 6.6, 4.4)]
    + [(11.2, 14.4, 1.4, 5.0, 0.05, GOLD, 1)]
)
F1 = lambda v: photo(v, "FIRST", "small photo laid flat on the outline 72 x 16", 0.4)
piece(
    "board_first",
    "Circuit board of the first Mini Innofader with its parts",
    "panel",
    [BOARDZ] + on_board(FIRST),
    F1,
    "mini_first",
    "mini_first.board",
    dims=dict(thickness=photo(1.55, "RMX_PP", "board edge in two solved pictures", 0.15)),
    material=FR4,
    colour="#26614f",
    finish="green lacquer, glossy; white legends",
    detail=[
        "Legends: innoFADER mini rev 2, part numbers.",
        "Large solder blob on the middle lug.",
        "Five empty gold pads at the end beside the socket.",
    ],
    refs=[("FIRST", "whole board at an angle"), ("CAD", "board edge and thickness"), ("RMX_PP", "board edge between the lugs")],
    build=["Board with ten notches.", "Set the parts at their places."],
    unknown=["values and exact heights of the small parts"],
)


def side_socket(x0, n, colour="#e6e2d6"):
    """white side-entry socket under the board; x0 = its edge on the pin side in the CAD view (mx), opening toward larger mx.
    Heights as in the CAD view (board face at 2.2), then moved 0.4 down to the real board (1.6 thick, face at 1.8)"""
    w = 2.0 * (n - 1) + 4.0
    y0, y1 = 8 - w / 2, 8 + w / 2
    prof = [[0, 2.2], [0, -1.12], [1.8, -2.12], [1.8, -3.29], [7.8, -3.29], [7.8, 2.2]]
    S = [dict(pts=[[r2(72 - x0 - a), b] for a, b in prof], d=w, at=[0, 8, 0], colour=colour)]
    S.append(dict(m(72 - x0 - 8.0, 72 - x0 - 2.2, y0 + 0.6, y1 - 0.6, -2.71, 1.53), cut=True))
    S.append(dict(m(72 - x0 - 8.0, 72 - x0 - 5.8, y0 - 0.1, y1 + 0.1, -1.8, -0.8), cut=True))
    S.append(dict(m(72 - x0 - 3.0, 72 - x0 - 2.4, y0 - 0.1, y1 + 0.1, -3.4, -2.49), cut=True))
    for i in range(n):
        y = 8 - (n - 1) + 2 * i
        S.append(m(72 - x0 - 6.6, 72 - x0 + 0.3, y - 0.3, y + 0.3, -0.75, -0.34, colour="#c9c4b4", metal=True))
        S.append(m(72 - x0 - 0.2, 72 - x0 + 1.4, y - 0.3, y + 0.3, 1.9, 2.2, colour="#c9c4b4", metal=True))
    for a in (y0 - 0.9, y1 - 0.1):
        S.append(m(72 - x0 - 6.2, 72 - x0 - 3.4, a, a + 1.0, 1.6, 2.2, colour="#c9c4b4", metal=True))
    return [dict(q, at=[q["at"][0], q["at"][1], r2(q["at"][2] - 0.4)]) for q in S]


for n, x0, code, k in ((4, 48.0, "mini_socket_4", "mini_first"), (5, 63.3, "mini_socket_5", "mini_plus")):
    piece(
        code,
        f"{n}-pin socket of the Mini Innofader, side entry",
        "socket",
        side_socket(x0, n),
        (
            C1()
            if n == 4
            else lambda v: drw(v, "PLUS_D", "maker's drawing laid flat; profile as the 4-pin socket of the CAD views", 0.2)
        ),
        k,
        f"{k}.socket_{n}",
        look=dict(type="socket", style="jst_ph"),
        dims=dict(
            pitch=drw(2.0, "CAD", "pins of the end view", 0.05),
            pins=pub(n, "PLUS_D" if n == 5 else "CAD"),
            opening_w=drw(2.0 * (n - 1) + 2.8, "CAD", "end view", 0.1),
            opening_h=drw(4.24, "CAD", "end view", 0.05),
        ),
        material="polyamide",
        colour="#e6e2d6",
        finish="natural white, satin",
        standard="JST PH type, side entry",
        detail=["Opening looks toward the left end as seen on the printed side; the plug lies flat under the board."],
        refs=[
            ("CAD", "three views of the socket") if n == 4 else ("PLUS_D", "right socket"),
            ("FIRST", "socket on the green board") if n == 4 else ("PLUS_B", "both sockets"),
            ("PH", "drawing of the connector family"),
        ],
        build=["Pull the side outline across the width, cut the opening, add the pins."],
    )
put("mini_socket_4", "mini_plus", "mini_plus.socket_4", num_=LAY, dx=2.9)  # board rev 8: this socket stands at 45.1, not at 48.0
put("mini_socket_4", "mini_pro_stx", "mini_pro_stx.socket_4", num_=LAY)
put("mini_socket_5", "mini_pro_stx", "mini_pro_stx.socket_5", num_=LAY, dx=-1.4)

PLUS_S = (
    two(2.4, 3.9, 11.8, 15.2, 1.1, CAPA, "y")
    + two(5.3, 8.4, 13.7, 15.5, 0.5, RES, "x")
    + two(4.8, 7.9, 11.5, 13.4, 0.5, RES, "x")
    + two(5.1, 8.2, 9.3, 11.0, 0.5, RES, "x")
    + two(12.3, 13.8, 11.5, 15.0, 1.1, CAPA, "y")
    + two(14.5, 16.1, 10.5, 13.8, 0.5, RES, "y")
    + two(20.4, 23.6, 14.0, 15.7, 0.5, RES, "x")
    + chip(19.6, 24.2, 6.9, 10.9, 19.9, 23.8, 10.9, 13.0, 7)
    + chip(19.6, 24.2, 6.9, 10.9, 19.9, 23.8, 4.8, 6.9, 7)[1:]
    + two(25.0, 26.5, 7.4, 10.7, 0.9, CAPA, "y")
    + chip(27.5, 32.0, 5.7, 9.5, 27.7, 31.7, 9.5, 11.4, 7)
    + chip(27.5, 32.0, 5.7, 9.5, 27.7, 31.7, 3.5, 5.7, 7)[1:]
    + [(34.8, 36.8, 7.1, 9.5, 0.9, IC)]
    + [(a, b, y - 0.13, y + 0.13, 0.3, TIN, 1) for a, b in ((33.0, 34.8), (36.8, 38.3)) for y in (7.4, 7.95, 8.5, 9.05)]
    + [(34.4, 37.3, 5.4, 6.4, 0.05, TIN, 1), (34.3, 37.4, 11.9, 14.6, 0.7, "#c9c5b9", 1)]
    + [(41.1, 42.6, 10.2, 13.4, 1.0, IC), (42.1, 43.5, 6.2, 9.3, 1.0, IC)]
    + [(a, a + 0.6, y - 0.2, y + 0.2, 0.3, TIN, 1) for a in (40.2, 42.7) for y in (10.7, 11.7, 12.7)]
    + [(a, a + 0.7, y - 0.2, y + 0.2, 0.3, TIN, 1) for a in (41.0, 43.6) for y in (6.6, 7.6, 8.7)]
    + two(39.1, 42.2, 14.0, 15.7, 0.9, "#d8a51c", "x")
    + two(41.2, 44.5, 3.4, 5.0, 0.5, RES, "x")
    + two(56.2, 57.8, 11.2, 14.7, 0.5, RES, "y")
    + [(50.1, 52.7, 10.6, 12.6, 0.05, TIN, 1), (50.1, 52.7, 1.8, 3.8, 0.05, TIN, 1)]
    + [(45.4, 47.2, y - 0.35, y + 0.35, 0.05, TIN, 1) for y in (9.1, 7.8, 6.5, 5.2)]
    + [(55.8, 60.2, y - 0.5, y + 0.5, 0.05, TIN, 1) for y in (10.3, 8.2, 6.2, 4.2)]
    + [(63.6, 65.4, y - 0.35, y + 0.35, 0.05, TIN, 1) for y in (9.75, 8.4, 7.1, 5.9, 4.6)]
    + [(68.2, 71.2, a, b, 0.05, TIN, 1) for a, b in ((11.4, 14.8), (7.6, 10.7), (3.9, 6.8), (0.1, 3.3))]
    + [(0.8, 3.6, a, b, 0.05, TIN, 1) for a, b in ((7.6, 10.7), (3.9, 6.8))]
    + [(5.4, 6.9, 5.7, 8.7, 1.0, IC)]
    + [(a, a + 0.8, y - 0.2, y + 0.2, 0.3, TIN, 1) for a in (4.5, 7.1) for y in (6.0, 7.0, 8.1)]
    + two(8.9, 10.5, 7.1, 10.4, 0.5, RES, "y")
    + [(4.2, 7.0, 2.9, 4.8, 0.05, TIN, 1)]
    + two(6.3, 9.1, 3.2, 4.9, 0.5, RES, "x")
    + two(2.0, 3.6, 0.4, 3.5, 0.9, CAPA, "y")
    + two(4.1, 5.7, -0.1, 2.3, 0.5, RES, "y")
    + two(20.2, 22.2, -0.1, 4.4, 0.6, RES, "y")
    + two(22.6, 24.2, 0.3, 3.6, 0.5, RES, "y")
    + two(24.7, 26.3, -0.1, 2.1, 0.5, RES, "y")
    + [(28.4, 30.3, 0.4, 2.7, 0.9, IC)]
    + [(a, b, y - 0.13, y + 0.13, 0.3, TIN, 1) for a, b in ((26.6, 28.4), (30.3, 32.0)) for y in (0.6, 1.2, 1.8, 2.4)]
    + [
        (a, a + 1.05, y, y + 1.05, 0.05, TIN, 1)
        for a, y in (
            (12.4, 2.3),
            (13.4, 2.3),
            (14.4, 2.3),
            (12.4, 0.3),
            (14.4, 0.3),
            (16.7, 2.6),
            (18.3, 2.6),
            (16.7, 0.6),
            (18.3, 0.6),
            (41.4, 1.7),
            (43.1, 1.7),
            (41.4, -0.1),
            (43.1, -0.1),
            (56.9, 1.2),
            (56.9, -0.1),
            (58.6, 13.3),
            (58.6, 11.6),
        )
    ]
)
PDOT = [
    dict(cyl=[1.25, 0.04], at=[r2(72 - a), r2(16 - b), BLOW - 0.04], colour="#c9c768", metal=True)
    for a, b in (
        (4.7, 14.0),
        (18.9, 10.4),
        (17.3, 9.4),
        (26.2, 11.6),
        (32.6, 9.5),
        (32.5, 5.4),
        (32.6, 3.7),
        (26.0, 3.1),
        (24.8, 2.0),
        (14.5, 4.0),
        (15.4, 1.3),
        (9.7, 5.0),
        (5.4, 5.5),
        (5.7, 8.5),
        (44.3, 12.7),
        (45.4, 10.8),
        (40.1, 4.8),
        (38.8, 2.8),
        (50.5, 0.5),
        (59.2, 0.4),
        (66.6, 0.8),
        (63.4, 11.0),
        (61.6, 9.6),
        (59.8, 8.1),
    )
]
PS = lambda v: drw(v, "PLUSS_D", "maker's drawing laid flat on the outline 72.0 x 16.0", 0.2)
piece(
    "board_plus_s",
    "Circuit board of the Mini Innofader Plus S with its parts",
    "panel",
    [BOARDZ]
    + on_board(PLUS_S)
    + PDOT
    + [q for yy in (9.3, 5.4) for q in PIN(1.9, yy, -2.4, 1)]
    + [q for yy in (13.2, 9.3, 5.4, 1.8) for q in PIN(70.0, yy, -2.4, 1)],
    PS,
    "mini_plus_s",
    "mini_plus_s.board",
    dims=dict(thickness=photo(1.55, "RMX_PP", "same housing", 0.15), solder_pins=drw(6, "PLUSS_D", "counted", 0)),
    material=FR4,
    colour="#141517",
    finish="black lacquer, satin; white legends",
    detail=[
        "Legends: Innofader mini PLUS rev 8, part numbers, pins B0 B1 at one end and W0 A0 A1 W1 at the other.",
        "Empty pads for the two sockets of the Plus: the Plus S is soldered in by its six flat pins.",
    ],
    refs=[
        ("PLUSS_D", "whole board, straight on"),
        ("P25", "maker's product page with this drawing"),
        ("GS2", "the older PNP S board has the same layout idea"),
    ],
    build=["Board with ten notches.", "Set every part of the list at its place.", "Bend the six pins straight down."],
    unknown=["heights of the small parts: usual package heights"],
)
piece(
    "board_plus",
    "Circuit board of the Mini Innofader Plus and Pro, under its label",
    "panel",
    [BOARDZ, u(33.3, 38.4, 11.9, 15.0, 1.1, BLOW, colour="#c9c5b9", metal=True)]
    + on_board([q for q in PLUS_S if q[0] > 61 or q[4] > 0.8]),
    PS,
    "mini_plus",
    "mini_plus.board",
    dims=dict(thickness=photo(1.55, "RMX_PP", "same housing", 0.15)),
    material=FR4,
    colour="#141517",
    finish="black lacquer, satin",
    detail=[
        "The same board as in the Plus S, with both sockets fitted and no solder pins; nearly all of it lies under the back label."
    ],
    refs=[
        ("PLUS_D", "board edge round the sockets"),
        ("PLUS_B", "board edge and sockets"),
        ("PLUSS_D", "all parts of the bare board"),
    ],
    build=["Board with ten notches; only parts higher than 0.8 mm are drawn, they carry the label."],
)
put("board_plus", "mini_pro_stx", "mini_pro_stx.board", num_=LAY)
piece(
    "board_pnp_p",
    "Circuit board of the Mini Innofader PNP P, under its label",
    "panel",
    [BOARDZ]
    + on_board(
        [q for q in PNP_S if q[4] > 0.8 and q[0] < 44]
        + [(56.4, 61.4, y, y + 0.95, 0.9, "#a9a69c", 1) for y in (10.0, 8.04, 6.14, 4.3)]
        + [(41.56, 42.63, 8.66, 11.46, 0.7, LEDC), (43.71, 44.78, 8.64, 11.45, 0.7, LEDC)]
    ),
    lambda v: photo(v, "GP2", "back laid flat on the outline 72.0 x 16.0", 0.2),
    "pnp_p",
    "pnp_p.board",
    dims=dict(thickness=photo(1.55, "RMX_PP", "same housing", 0.15)),
    material=FR4,
    colour="#24292e",
    finish="black lacquer, satin",
    detail=[
        "Seen only in the two windows of the back label: two LEDs with the legend LED2, the slide switch, the four solder joints of the cable."
    ],
    light=None,
    refs=[
        ("GP2", "both windows", [900, 850, 1650, 1150]),
        ("DW14", "switch and LEDs close up"),
        ("DW5", "underside straight on"),
        ("GS2", "all parts of the sister board"),
    ],
    build=["Board with ten notches; set the parts seen in the windows."],
)
BLZ = 0.5  # level of the back labels: they lie on the chips


def hole_box(mx0, mx1, yy0, yy1):
    return [
        [r2(72 - mx1), r2(16 - yy1)],
        [r2(72 - mx0), r2(16 - yy1)],
        [r2(72 - mx0), r2(16 - yy0)],
        [r2(72 - mx1), r2(16 - yy0)],
    ]


RECT = [[0.3, 0.2], [71.7, 0.2], [71.7, 15.9], [0.3, 15.9]]
LAB = dict(material="printed film", colour="#1d1d22", finish="satin black, white, red and green print")
piece(
    "label_back_pnp_p",
    "Back label of the PNP P: start, polarity, adjust",
    "label",
    [
        dict(
            xy=RECT,
            holes=[hole_box(39.02, 46.2, 0.82, 11.74), hole_box(55.43, 63.52, 3.06, 12.45), ringxy(72 - 13.9, 16 - 7.45, 3.1)],
            h=0.12,
            at=[0, 0, BLZ],
        )
    ],
    lambda v: photo(v, "GP2", "back laid flat on the outline 72.0 x 16.0", 0.2),
    "pnp_p",
    "pnp_p.label_back",
    detail=[
        "Lies on the chips, 1.2 mm below the board, a little wavy.",
        "Text upright with the embossed long side up. Windows for switch with LEDs, for the solder joints, and a hole for the yellow button.",
    ],
    refs=[("GP2", "whole label straight on"), ("DW5", "another sample straight on"), ("DW6", "label edge from the front")],
    build=["Film with two windows and one hole; print the plane 'pnp_p_back'."],
    **LAB,
)
piece(
    "slide_switch",
    "Slide switch of the PNP P",
    "switch",
    [
        u(41.04, 43.76, 1.04, 6.12, 0.0, BLOW, colour="#bcb6a3", metal=True),
        u(41.56, 43.2, 6.01, 6.68, 0.2, BLOW, colour="#cbbf9a", metal=True),
        u(41.8, 43.0, 1.5, 3.0, -0.5, 0.1, colour="#e4ddca"),
    ]
    + [
        u(a, b, y0, y1, 1.0, BLOW, colour=TIN, metal=True)
        for a, b, y0, y1 in (
            (43.76, 44.62, 5.83, 6.34),
            (43.76, 44.89, 3.01, 3.52),
            (43.76, 44.92, 1.66, 2.16),
            (39.68, 41.04, 3.03, 3.82),
            (39.7, 41.04, 1.45, 2.58),
        )
    ],
    lambda v: photo(v, "GP2", "back laid flat", 0.2),
    "pnp_p",
    "pnp_p.slide_switch",
    look=dict(type="switch", style="slide"),
    material="steel shell",
    colour="#bcb6a3",
    finish="bright steel, brushed",
    motion=dict(kind="slide", axis="across the fader", states=["1 test", "3 run"]),
    refs=[
        ("DW14", "switch close up"),
        ("GP2", "in its window", [980, 900, 1200, 1150]),
        ("DW6", "lever below the label", [1190, 660, 1290, 700]),
    ],
    build=["Shell 2.7 x 5.1 x 1.8 with five legs, short white lever."],
)
CZ = 0.35
wires = [
    dict(
        path=[
            [72 - 61.4, 16 - y, 0.9],
            [72 - 66, 16 - y, 0.5],
            [0.5, 16 - y, 0.1],
            [-6, 16 - y, -0.1],
            [-26.0, 16 - y - 1.0, 0.2],
        ],
        dia=1.7,
    )
    for y in (10.45, 8.5, 6.6, 4.75)
]
piece(
    "ribbon_cable_pnp_p",
    "Ribbon cable of the PNP P, four wires, with its 4-pin plug",
    "cable",
    wires
    + [m(-37.0, -26.0, 1.8, 13.0, -0.55, 2.6, r=0.6, colour="#1d1c1e")]
    + [
        dict(cyl=[0.64, 6.0], at=[-37.0, 7.4 + a, 1.0], axis=[-1, 0, 0], colour="#cdb57a", metal=True)
        for a in (-3.81, -1.27, 1.27, 3.81)
    ],
    lambda v: photo(v, "DW6", "front picture scaled by the 72 mm housing", 0.8),
    "pnp_p",
    "pnp_p.cable",
    material="PVC ribbon, heat-shrink sleeve, gold-plated pins",
    colour="#a5a5a3",
    finish="light grey, satin",
    dims=dict(
        free_length=photo(26, "DW6", "from the housing to the plug", 1.5),
        plug_l=photo(11.0, "DW6", "sleeve", 0.8),
        pin_pitch=est(2.54, "standard pin row; the pins of the photos fit it", 0.1),
        pins=pub(4, "KIT_P"),
    ),
    detail=[
        "Soldered to the board in the second window of the back label, leaves at the left end as seen on the printed side.",
        "The plug may be turned over: this reverses the polarity.",
    ],
    refs=[
        ("DW6", "cable and plug from the front", [70, 560, 760, 720]),
        ("DW5", "root of the cable and plug from below"),
        ("DW15", "cable and plug at an angle", [270, 880, 850, 1260]),
        ("GP0", "another sample"),
    ],
    build=["Four wires 1.9 mm apart side by side, sleeve 11 x 11 x 3, four square pins."],
)
piece(
    "label_back_plus",
    "Back label of the Plus: adjust, plug, warning",
    "label",
    [
        dict(
            xy=RECT,
            holes=[hole_box(45.1, 53.0, 1.6, 14.4), hole_box(62.4, 71.4, 0.7, 15.3), ringxy(72 - 13.6, 16 - 7.7, 3.0)],
            h=0.12,
            at=[0, 0, BLZ],
        )
    ],
    lambda v: drw(v, "PLUS_D", "maker's drawing laid flat", 0.2),
    "mini_plus",
    "mini_plus.label_back",
    detail=["Text upright with the printed long side up. Openings for both sockets, hole for the adjust button."],
    refs=[("PLUS_D", "whole label"), ("PLUS_B", "label on a real unit at an angle")],
    build=["Film with two openings and one hole; print the plane 'plus_back'."],
    **LAB,
)
for n, k, s, how, more in (
    (
        "label_front_pnp",
        "pnp_p",
        "GP0",
        "label plane, solved camera",
        ["White: mini, FADER, pnp; red: inno; sign of a knob in white and red. All of it is the maker's logo: blank zone."],
    ),
):
    piece(
        n,
        "Front label, mini innofader pnp",
        "label",
        [m(0.56, 71.07, 16.0, 16.08, 4.06, 10.48)],
        lambda v: photo(v, s, how, 0.15),
        k,
        f"{k}.label_front",
        detail=more,
        refs=[("GP0", "label straight on"), ("GS0", "same label on the PNP S"), ("DW6", "straight on"), ("DW7", "straight on")],
        build=["Film 70.5 x 6.4; keep the logo zone blank."],
        **LAB,
    )
put("label_front_pnp", "pnp_s", "pnp_s.label_front", num_=LAY)
piece(
    "label_front_plus",
    "Front label of the Plus and Plus S",
    "label",
    [m(0.6, 71.4, 16.0, 16.08, 4.0, 10.6)],
    lambda v: photo(v, "PLUS_F", "front photo at an angle, scaled by the 72 mm housing", 0.4),
    "mini_plus",
    "mini_plus.label_front",
    detail=[
        "White: mini, FADER; red: inno, and PLUS in brush letters; sign of a knob: all of it is the maker's logo, blank zone.",
        "A fine white line runs round the edge, 0.5 mm inside.",
    ],
    refs=[("PLUS_F", "label on a real unit"), ("P24", "maker's product page"), ("P25", "Plus S, the same label")],
    build=["Film 70.8 x 6.6; keep the logo zone blank."],
    **LAB,
)
put("label_front_plus", "mini_plus_s", "mini_plus_s.label_front", num_=LAY)
piece(
    "label_front_pro",
    "Front label of the Mini Innofader Pro",
    "label",
    [m(0.6, 71.4, 16.0, 16.08, 4.0, 10.6)],
    lambda v: photo(v, "STX", "maker's picture at an angle, scaled by the 72 mm housing", 0.4),
    "mini_pro_stx",
    "mini_pro_stx.label_front",
    detail=["As the label of the Plus, with PRO in brush letters in place of PLUS: maker's logo, blank zone."],
    refs=[("STX", "label on the Pro STX"), ("PRO_F", "label drawn straight on"), ("PRO_R", "label on a retail unit")],
    build=["Film 70.8 x 6.6; keep the logo zone blank."],
    **LAB,
)


def knob_like(id, name, cap, line, line_w, refs, detail, why):
    q = lambda v: est(v, why, 1.0)
    P.part(
        id,
        name,
        "fader_cap",
        dict(cap=dict(w=q(KNW), d=q(KND), h=q(KNH), color=cap, line=True, line_color=line)),
        look=dict(type="crossfader"),
        profile=dict(
            solids=[
                dict(s_, box=[line_w, *s_["box"][1:]]) if s_.get("box") and s_["box"][0] in (0.9, 1.0) else s_
                for s_ in knob_solids(line, cap)
            ],
            c="est",
            src="STX",
            tol=1.0,
            base="lower edge",
        ),
        material="ABS (est)",
        colour=cap,
        finish="fine satin grain",
        motion=dict(kind="slide", travel_mm=pub(41, "FIT")),
        detail=detail,
        refs=refs,
        build=["As the black knob, with its own colours."],
    )


knob_like(
    "knob_blue",
    "Knob of the Pro STX, blue with a white stripe",
    "#2f6db0",
    "#eceae2",
    1.7,
    [("STX", "knob on the unit", [460, 0, 960, 590]), ("P41", "maker: two caps in this colour are supplied")],
    ["Two of them are supplied."],
    "taken as wide, deep and high as the black knob",
)
for n, part, z in (("mini_pro_stx", "knob_blue", 15.4), ("pnp_s", "knob", 15.9)):
    P.place(
        part,
        f"{n}.knob",
        *[photo(v, "DW17", "knob on its stem", 0.5) for v in (UNITS[n][0] + 36, UNITS[n][1] + 8, UNITS[n][2] + z)],
        parent=n,
    )

# --------------------------------------------------------------------------------------------- 5. LOOSE PIECES IN THE BOXES
LX, LY = 0.0, 90.0  # beside and in front of the main unit; shown=False
UNITS["box"] = (LX, LY, 0.0)
S4N = lambda v: photo(v, "GB1", "loose bracket on the picture, plane laid flat with the solved camera", 0.5)
prof = [(0, 1.4)] + arc(1.4, 1.4, 1.4, 180, 270)[1:] + [(16.8, 0), (16.8, 1.0), (1.6, 1.0), (1.0, 1.6), (1.0, 22.6), (0, 22.6)]
s4 = [
    dict(side=[[a, b] for a, b in prof], w=112.3, at=[56.15, 0, 0]),
    SL(28.25, 84.05, 3.9, [56.15, -2, 12.3], [0, 1, 0]),
    SL(28.85, 83.45, 3.3, [56.15, 9.8, -2], [0, 0, 1]),
]
for x, z, dd in (
    (-51.2, 12.3, 3.85),
    (51.2, 12.3, 3.85),
    (-45.2, 5.2, 4.1),
    (45.2, 5.2, 4.1),
    (-32.5, 12.6, 4.2),
    (32.5, 12.6, 4.2),
):
    s4.append(dict(cyl=[dd, 4], at=[56.15 + x, -1, z], axis=[0, 1, 0], cut=True))
for x in (-32.8, 32.8):
    s4.append(dict(cyl=[3.4, 4], at=[56.15 + x, 9.4, -1], cut=True))
for x in (-32.5, 32.5):
    s4.append(dict(rz=[[1.25, 0], [2.9, 0], [2.9, 2.1], [1.25, 2.1], [1.25, 0]], at=[56.15 + x, 1.0, 12.6], axis=[0, 1, 0]))
piece(
    "bracket_s4",
    "Mounting bracket 90 degrees for Traktor S4 and Vestax VCI-300",
    "plate",
    s4,
    S4N,
    "box",
    "box.bracket_s4",
    shown=False,
    dims=dict(sheet=photo(1.0, "GB1", "0.83 to 1.0", 0.15), hole_big=photo(4.1, "GB1", "holes at the ends", 0.2)),
    material="zinc-plated steel",
    colour=ZINC,
    finish="bluish zinc",
    detail=[
        "Standing flange with slit, two clinch nuts M3 and four holes; lying flange with slit and two screw holes 65 mm apart."
    ],
    refs=[
        ("GB1", "loose bracket", [1040, 680, 2000, 1010]),
        ("S4A", "in use, straight on"),
        ("ACC", "listed as S4/VCI-300 plate"),
    ],
    build=["Bend 1.0 mm sheet 90 degrees, cut slits and holes, press in two nuts."],
)

# --------------------------------------------------------------------------------------------------------------- 6. PRINTING
face(
    "inno_label",
    (OX + LX0, OY + LZ1, OZ - 0.1),
    (1, 0, 0),
    (0, -1, 0),
    (LX1 - LX0, LZ1 - LZ0),
    "GB1",
    "printed label of the Innobender, on its underside; read from below with the knob side up",
    0.4,
)
LT = lambda text, x0, z1, x1, z0, color=WHITE, **k: P.text(
    text, None, "GB1", on="inno_label", uv=[r2(x0 - LX0), r2(LZ1 - z1), r2(x1 - LX0), r2(LZ1 - z0)], color=color, **k
)
P.brand(None, "GB1", "maker's name, sign and address", on="inno_label", uv=[2.1, 0.8, 21.6, 13.6])
for n, w, k in (
    ("pnp_p", "maker's logo with the word pnp", "GP0"),
    ("pnp_s", "maker's logo with the word pnp", "GS0"),
    ("mini_plus", "maker's logo with PLUS", "PLUS_F"),
    ("mini_plus_s", "maker's logo with PLUS", "PLUS_F"),
    ("mini_pro_stx", "maker's logo with PRO", "STX"),
):
    o = UNITS[n]
    face(n + "_front", (o[0], o[1] + 16.08, o[2] + 10.6), (1, 0, 0), (0, 0, -1), (72.0, 6.6), k, "front label of " + n, 0.3)
    P.brand(None, k, w, on=n + "_front", uv=[8.0, 0.7, 65.5, 5.9])
o = UNITS["pnp_p"]
face(
    "pnp_p_back",
    (o[0] + 72, o[1], o[2] + BLZ),
    (-1, 0, 0),
    (0, 1, 0),
    (72.0, 16.0),
    "GP2",
    "back label of the PNP P on its underside; read from below with the embossed long side up",
    0.2,
)
BT = lambda text, x0, y0, x1, y1, color=WHITE: P.text(
    text, None, "GP2", on="pnp_p_back", uv=[r2(x0), r2(16 - y1), r2(x1), r2(16 - y0)], color=color
)
for t, x0, y0, x1, y1, c in (
    ("1. Start switch up", 16.31, 13.18, 33.12, 14.64, WHITE),
    ("THEN power on.", 16.38, 11.16, 28.65, 12.8, WHITE),
    ("2. Check polarity", 16.4, 8.77, 32.67, 10.47, WHITE),
    ("if", 16.47, 7.0, 17.6, 8.48, WHITE),
    ("green", 18.2, 6.86, 23.66, 8.1, GREEN),
    ("then good", 24.3, 6.84, 34.06, 8.48, WHITE),
    ("if", 16.54, 4.95, 17.6, 6.24, WHITE),
    ("red", 18.27, 4.94, 21.27, 6.25, RED),
    ("then", 21.9, 4.93, 26.43, 6.24, WHITE),
    ("3. Pull switch down", 16.51, 2.07, 35.2, 3.55, WHITE),
    ("Fader now works!", 16.46, -0.03, 33.64, 1.45, WHITE),
    ("Use", 47.36, 12.93, 50.9, 14.38, WHITE),
    ("Adjust", 51.68, 12.76, 57.99, 14.27, GREEN),
    ("for:", 58.8, 12.93, 62.27, 14.38, WHITE),
    ("cut-in,", 47.4, 10.9, 53.51, 12.3, WHITE),
    ("curve,", 47.45, 8.21, 53.4, 9.5, WHITE),
    ("reverse", 47.48, 6.07, 54.84, 7.36, WHITE),
    ("Please read the manual!!", 47.19, 0.14, 71.28, 1.94, WHITE),
):
    BT(t, x0, max(y0, 0.05), x1, y1, c)
P.print("printed_frame", None, "GP2", on="pnp_p_back", uv=[0.75, 0.8, 11.6, 15.7], color=RED, line_mm=0.45, title="warning")

# ------------------------------------------------------------------------------------------------------------ 7. PROOF AND WORDS
P.check("length of the fader housing, solved from four pictures", 77.57, pub(77.5, "FIT"), "FIT", 1.0)
P.check("rear edge of the board to the stem face", 45.1, pub(45, "FIT"), "FIT", 1.0)
P.check("thickness: hooks to insulating sheet", 0.3 + 12.55, pub(13, "FIT"), "FIT", 2.0)
P.check("stem width of the Innobender", 8.0, pub(8, "FIT"), "FIT", 2.0)
P.check("height of the Mini Innofader housing above its board parts", 11.0, pub(11, "HELP"), "HELP", 1.0)
P.check("length of the Mini Innofader housing", 72.0, pub(73, "HELP"), "HELP", 2.0)
P.gaps = [
    "Size in the list: 77.5 x 13 x 45 mm is the maker's size of the fader housing with its board, without stem, knob and bracket. The box of the main unit as mounted (with the DJM bracket) is 89.4 x 61.9 x 28.0 mm.",
    "Has no feet, no front, rear or bottom panel of its own.",
    "Inside: no picture of the opened second Innobender or of an opened Mini Innofader was found; carriage and rods are estimates after the maker's picture of the original Innofader.",
    "rear and right view of the Innobender: no straight picture found; the rear edge was read in the pictures from the left end and from below, the right end is taken as the mirror image of the left end.",
    "Stem slit of the Innobender: hidden behind the bracket on every picture of this version.",
    "Loose adapter plates, cables, washers and small screws of the boxes are listed in P.extra['box_contents'] and get their own shapes in the next round.",
    "looked for pictures on: innofader.com, reloop.com, guitarcenter.com, djworx.com, djtechtools.com, bigcommerce shop of the maker, bopdj.com, westenddj.co.uk, Yahoo Auctions Japan.",
]
P.brief = dict(
    summary="A nickel-plated crossfader housing 77.5 x 13 x 45 mm hanging flat under a zinc bracket, with a bent stem that brings the knob to the side: the Innobender; beside it six black Mini Innofaders 72 x 16 mm that share one housing and differ in board, label, connector and stem.",
    start_from="Nothing measured so far shares these shapes; the sister packet audio-innovate-innofader-pro-2 has the full-size housing of the same maker.",
    new_shapes=[
        "bracket and stem adapter",
        "Mini Innofader housing with lugs",
        "circuit boards with all parts",
        "Innofader knob",
    ],
)
P.play = [
    "The knob slides 41 mm from end to end with its stem and carriage; nothing else moves in use.",
    "Trimmers, jumper and buttons are set once with a small screwdriver before mounting.",
]
UN_ = lambda id, name, u_, h, txt: dict(
    id=id,
    name=name,
    x0=UNITS[u_][0],
    y0=UNITS[u_][1],
    z0=UNITS[u_][2],
    w=72.0 if u_ != "innobender" else float(W),
    d=16.4 if u_ != "innobender" else float(D),
    h=h,
    travel_mm=41,
    control=f"{u_}.stem" if u_ != "innobender" else "fader.crossfader",
    differs=txt,
    pieces=[
        i["id"]
        for i in P.items
        if i["id"].split(".")[0] == u_
        or (u_ == "innobender" and (i.get("parent") or "") in ("innobender", "body.bracket", "stem_adapter"))
    ],
)
P.extra["units"] = [
    UN_("innobender", "Innobender, second generation with the bracket for DJM-350 and DJM-400", "innobender", 50.5, "main unit"),
    UN_(
        "mini_first",
        "Mini Innofader, first version (2012), also sold without label",
        "mini_first",
        29.7,
        "green board rev 2, one 4-pin socket, no labels, stem 15 mm",
    ),
    UN_(
        "mini_plus",
        "Mini Innofader Plus",
        "mini_plus",
        34.9,
        "two sockets for a separate cable, back label with openings, stem 20 mm",
    ),
    UN_("mini_plus_s", "Mini Innofader Plus S", "mini_plus_s", 28.4, "no sockets, no back label, six solder pins"),
    UN_(
        "mini_pro_stx",
        "Mini Innofader Pro for the Stanton STX",
        "mini_pro_stx",
        33.1,
        "label PRO, blue knob with white stripe, two sockets",
    ),
    UN_(
        "pnp_p",
        "Mini Innofader PNP P (plug in)",
        "pnp_p",
        32.0,
        "fixed ribbon cable with 4-pin plug, back label with switch and LEDs, stem 20 mm",
    ),
    UN_(
        "pnp_s",
        "Mini Innofader PNP S (solder)",
        "pnp_s",
        32.3,
        "bare black board with six solder pins, outside button on two wires, stem 15 mm",
    ),
]
P.extra["versions"] = [
    dict(
        name="mini Innofader PNP",
        differs_in="no third shape: 'mini innofader pnp' is the print on the housing and box of both the PNP P and the PNP S",
    ),
    dict(
        name="Innobender, first generation (2011)",
        differs_in="the body of the original Innofader in stead of the PNP body: brass-coloured sheet, other label and board, no holes in the stem",
    ),
    dict(
        name="Innobender for Stanton m.207 and Mackie d.2",
        differs_in="no 90 degree bracket: faceplate on 20 degree angled washers and 4 mm hex spacers, stem piece bent by 20 degrees",
    ),
    dict(name="Innobender for Traktor S4 and Vestax VCI-300", differs_in="the wider bracket (112.3 mm) and its own stem piece"),
    dict(
        name="Mini Innofader DJM",
        differs_in="board with an ear for the 6-pin cable at the embossed side, solder pads, for DJM-300, 500 and 600",
    ),
    dict(
        name="Mini Innofader S3/S9",
        differs_in="Plus with changed connection and an adapter plate for the DJM-S3, S5, S7, S9 and S11",
    ),
    dict(
        name="Mini Innofader Pro PT, SC, SP",
        differs_in="the Pro with black knob and red line; cable, plate and screws for Numark PT01 Scratch, SC-1000 and Reloop Spin",
    ),
    dict(name="Mini Innofader for Handytraxx and PTB2", differs_in="Plus S changed to a plug-in cable, two knobs"),
    dict(name="mini Innofader duo", differs_in="two PNP minis in one box"),
    dict(name="RMX Innofader (Reloop)", differs_in="first version without any label; knob with blue line of the mixer maker"),
    dict(name="Xone Innofader (Allen & Heath)", differs_in="first version with a red housing and the mixer maker's knob"),
    dict(name="innoTRAINER", differs_in="the same mechanical parts in a red printed housing with a key ring lug, no electronics"),
    dict(
        name="Upgrade kits for Gemini MM1 and Hercules T7",
        differs_in="Mini Innofader with outside calibration button, plate and cable for that unit",
    ),
]
P.extra["box_contents"] = dict(
    innobender="cables: S4, 3-pin DJM-350, Denon/Rane Empath, 3-pin small, 4-pin small, 4-pin large; 4-pin wire socket for the d.2; four 20 degree washers; stem pieces for d.2, m.207, DJM-350/400, S4/VCI-300; two hex threaded spacers; two 10 mm Phillips screws; two hex screws with washers; two insulated screws; two 8 mm and two 5 mm screws; 12 self-adhesive washers; plates for S4/VCI-300, DJM-350/400, Vestax/Stanton/Xone; insulating card; two knobs; lubricant; key ring screwdriver; sticker, two record labels, sheet",
    pnp_p_and_plus="cables: 4-pin large, 3-pin large, 4-pin small, 3-pin small, Empath/Denon, S4, DJM-350 (the Plus has eight); Pioneer plate; S4/VCI plate bent at both ends; Vestax/Stanton plate; two hex spacers 4 mm; two M3 x 5 black; two M3 x 8 insulated black slotted; two M3 x 8 silver; 16 washers 0.5 mm; d.2 plug; two knobs; lubricant; sticker, two record labels, 25 cue markers, sheet",
    source="maker's box contents sheets (ACC, KIT_P, KIT_PLUS)",
)
# one tag was given to all three sides of these pieces, but their pictures do not show this one: an estimate
for _part, _side in dict(
    bender_label="h",
    bender_cover="h",
    board_pnp_s="h",
    board_first="h",
    board_pnp_p="h",
    label_back_pnp_p="h",
    slide_switch="h",
    adjust_button="h",
    label_front_pnp="d",
    label_front_plus="d",
    label_front_pro="d",
    ribbon_cable_pnp_p="d",
    mini_stem_20="d",
).items():
    _n = P.parts[_part]["size"][_side]
    P.parts[_part]["size"][_side] = est(float(_n), "this side is not to be seen in the picture (" + (_n.how or "") + ")", _n.tol)

if __name__ == "__main__":
    sys.exit(
        0 if P.write(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) else 1
    )
