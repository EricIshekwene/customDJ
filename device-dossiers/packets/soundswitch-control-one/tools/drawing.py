"""SoundSwitch Control One: turn the two vector drawings of the maker's quick start guide into named shapes in mm.
Run it before packet.py:   /home/user/envs/measure/bin/python tools/drawing.py
Reads   <raw>/manual/User_Guide_Control_One.pdf   page 1 (view from above) and page 3 (view from the rear)
Writes  <raw>/work/top.json and <raw>/work/rear.json, in the form that P.drawing(...) of the kit reads.

The drawings are CAD exports: every outline is made of loose lines and arcs. rrects() puts four lines together to a rounded
rectangle, circles() puts arcs together to a circle. Scale: see W below.
Where x and y count from: the case of the drawing is 167.0 x 270.0 mm. The real one, read off seven shop photos, is 166.5 x 269.0 mm, and its
rear left corner lies 0.25 / 0.20 mm further in, while keys, knobs and sockets stand where they are drawn. So every place written here is the
drawn one less (0.25, 0.20): it counts from the rear left corner of the real case."""

import sys, os, json, math

sys.path.insert(0, os.environ.get("MEASURE_KIT", "/home/user/measure-kit"))
import numpy as np, pymupdf
from vec import subpaths

RAW = os.environ.get("RAW", "/home/user/raw/soundswitch-control-one")
PDF = f"{RAW}/manual/User_Guide_Control_One.pdf"
W = 167.0  # drawn width at the foot of the walls. From the rear view: the four XLR sockets stand 25.00 mm apart and their screws 19.8 x 19.8 mm
DX, DY = 0.25, 0.20  # see above


def runs(page, clip):
    out = []
    for di, d in enumerate(pymupdf.open(PDF)[page - 1].get_drawings()):
        r = d["rect"]
        if r.x0 < clip[0] or r.y0 < clip[1] or r.x1 > clip[2] or r.y1 > clip[3]:
            continue
        for P, k in subpaths(d):
            out.append(dict(di=di, P=np.array(P), fill=d.get("fill")))
    return out


def fit_circle(P):
    s = np.linalg.lstsq(np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))], (P**2).sum(1), rcond=None)[0]
    r = math.sqrt(max(0, s[2] + s[0] ** 2 + s[1] ** 2))
    return s[0], s[1], r, float(np.abs(np.hypot(P[:, 0] - s[0], P[:, 1] - s[1]) - r).max())


def rrects(R, tol=0.06, rmax=4):
    H, V = [], []
    for q in R:
        P = q["P"]
        if len(P) != 2 or q["fill"] is not None:
            continue
        (x0, y0), (x1, y1) = P
        if abs(y1 - y0) < 0.012 and abs(x1 - x0) > 0.5:
            H.append((min(x0, x1), max(x0, x1), (y0 + y1) / 2))
        elif abs(x1 - x0) < 0.012 and abs(y1 - y0) > 0.5:
            V.append((min(y0, y1), max(y0, y1), (x0 + x1) / 2))

    def uniq(L):
        o = []
        for l in sorted(L):
            if not any(all(abs(a - b) < 0.012 for a, b in zip(l, m)) for m in o):
                o.append(l)
        return o

    H, V, out = uniq(H), uniq(V), []
    for i, a in enumerate(H):
        for b in H[i + 1 :]:
            if abs(a[0] - b[0]) < tol and abs(a[1] - b[1]) < tol and abs(a[2] - b[2]) > 1:
                y0, y1 = sorted((a[2], b[2]))
                xa, xb = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
                for c in V:
                    if not (
                        y0 - 0.02 <= c[0]
                        and c[1] <= y1 + 0.02
                        and c[0] - y0 < rmax
                        and y1 - c[1] < rmax
                        and -0.02 <= xa - c[2] < rmax
                    ):
                        continue
                    for d in V:
                        if abs(c[0] - d[0]) < tol and abs(c[1] - d[1]) < tol and -0.02 <= d[2] - xb < rmax:
                            r = [xa - c[2], d[2] - xb, c[0] - y0, y1 - c[1]]
                            if max(r) - min(r) < 0.12:
                                out.append((c[2], y0, d[2], y1, max(0.0, float(np.mean(r)))))
    o = []
    for q in sorted(out):
        if not any(max(abs(a - b) for a, b in zip(q[:4], m[:4])) < 0.03 for m in o):
            o.append(q)
    return o


def circles(R, minspan=300):
    C = []
    for q in R:
        P = q["P"]
        if len(P) < 6 or q["fill"] is not None:
            continue
        cx, cy, r, e = fit_circle(P)
        if r < 60 and e < 0.03 * max(r, 0.6):
            a = np.unwrap(np.arctan2(P[:, 1] - cy, P[:, 0] - cx))
            C.append([cx, cy, r, abs(np.degrees(a[-1] - a[0])), P])
    used, out = [0] * len(C), []
    for i, c in enumerate(C):
        if used[i] or c[3] < 20:
            continue
        g = [
            j
            for j, d in enumerate(C)
            if not used[j] and abs(d[0] - c[0]) < 0.12 and abs(d[1] - c[1]) < 0.12 and abs(d[2] - c[2]) < 0.06 * max(1, c[2] / 4)
        ]
        if sum(C[j][3] for j in g) >= minspan:
            for j in g:
                used[j] = 1
            out.append(fit_circle(np.vstack([C[j][4] for j in g]))[:3])
    return out


class Sheet:
    """collects named shapes; X and Y turn points of the page into mm"""

    def __init__(s, page, clip, x0, x1, X, Y, k, body, mirror=False, bottom=False, z0=0):
        s.page, s.clip, s.X, s.Y, s.k, s.L = page, clip, X, Y, k, []
        s.meta = dict(
            pdf=PDF,
            page=page,
            origin="rear left corner of the real case: drawn place less (0.25, 0.20) mm",
            origin_shift_mm=[DX, DY],
            clip=clip,
            mm_per_pt=k,
            mirror=mirror,
            origin_bottom=bottom,
            z0=z0,
            body_pt=body,
            body_mm=[round((body[2] - body[0]) * k, 2), round((body[3] - body[1]) * k, 2)],
        )
        s.R = runs(page, clip)
        s.rr, s.cc = rrects(s.R), circles(s.R)
        s.fill = [(q["P"].min(0), q["P"].max(0)) for q in s.R if q["fill"] is not None]

    def box(s, id, x0, y0, x1, y1, r=None, kind="rrect", pts=None):
        a, b = sorted((s.X(x0), s.X(x1)))
        c, d = sorted((s.Y(y0), s.Y(y1)))
        f = dict(
            id=id,
            kind=kind,
            x=round((a + b) / 2, 3),
            y=round((c + d) / 2, 3),
            w=round(b - a, 3),
            h=round(d - c, 3),
            x0=round(a, 3),
            x1=round(b, 3),
            y0=round(c, 3),
            y1=round(d, 3),
        )
        if r is not None:
            f["corner_r"] = round(r * s.k, 2)
        if pts is not None:
            f["pts"] = [[round(s.X(p[0]), 3), round(s.Y(p[1]), 3)] for p in pts]
        s.L.append(f)
        return f

    def rect(s, id, near):
        """the rounded rectangle whose corners lie nearest to the four given numbers (pt)"""
        q = min(s.rr, key=lambda q: max(abs(a - b) for a, b in zip(q[:4], near)))
        assert max(abs(a - b) for a, b in zip(q[:4], near)) < 0.12, (id, near, q)
        return s.box(id, *q[:4], r=q[4])

    def circle(s, id, cx, cy, r):
        q = min(s.cc, key=lambda q: abs(q[0] - cx) + abs(q[1] - cy) + abs(q[2] - r))
        assert abs(q[0] - cx) + abs(q[1] - cy) + abs(q[2] - r) < 0.3, (id, cx, cy, r, q)
        f = s.box(id, q[0] - q[2], q[1] - q[2], q[0] + q[2], q[1] + q[2], kind="circle")
        f["dia"] = f["w"] = f["h"] = round(2 * q[2] * s.k, 3)
        return f

    def word(s, id, x0, y0, x1, y1):
        """the box round every printed letter that lies inside the given region (pt)"""
        g = [(lo, hi) for lo, hi in s.fill if lo[0] >= x0 and lo[1] >= y0 and hi[0] <= x1 and hi[1] <= y1]
        assert g, (id, "no letters")
        lo, hi = np.min([a for a, _ in g], 0), np.max([b for _, b in g], 0)
        return s.box(id, lo[0], lo[1], hi[0], hi[1], kind="word")

    def save(s, name):
        os.makedirs(f"{RAW}/work", exist_ok=True)
        json.dump(dict(s.meta, features=s.L, text=[]), open(f"{RAW}/work/{name}.json", "w"), indent=0)
        print(name, len(s.L), "shapes, scale", round(s.k, 5), "mm/pt, body", s.meta["body_mm"])


# ---- page 1: seen from above ------------------------------------------------------------------------------------------------
bx = [111.032, 129.331, 320.099, 467.354]
k = W / (bx[2] - bx[0])
T = Sheet(1, [105, 122, 325, 472], bx[0], bx[2], lambda v: (v - bx[0]) * k - DX, lambda v: (v - bx[1]) * k - DY, k, bx)
T.box("case.foot", *bx, r=2.517)  # outer edge of the walls at their lower end
T.rect("case.wall_top", (111.827, 129.551, 319.349, 466.559))  # where the wall ends and the rounded edge begins
T.rect("case.flat", (114.344, 132.068, 316.831, 464.041))  # flat part of the top face
T.rect("display.opening", (195.030, 142.138, 236.145, 172.654))
T.rect("display.lens", (195.251, 142.358, 235.925, 172.434))
T.rect("display.screen", (200.638, 149.513, 230.537, 165.279))
for n, x in (("left", (205.143, 210.31)), ("right", (220.908, 226.032))):
    T.box(f"display.notch_{n}", x[0], 172.434, x[1], 172.654, kind="rect")
T.rect("switch.opening", (283.886, 146.068, 297.929, 156.093))
T.rect("switch.foot", (285.652, 147.084, 292.409, 155.078))
T.rect("switch.cap", (285.873, 147.349, 292.144, 154.856))
T.rect("switch.top", (286.138, 147.570, 291.923, 154.592))
T.rect("switch.slot", (288.390, 148.276, 289.627, 153.929))
for n, c in (("select", (261.829, 151.103)), ("pan", (192.625, 194.190)), ("tilt", (238.547, 194.188))):
    T.circle(f"{n}.skirt", *c, 9.214)
    T.circle(f"{n}.body", *c, 7.962)
    T.circle(f"{n}.disc", *c, 5.325)
for n, r in (("hole", 6.886), ("", 6.574), ("top", 6.320)):
    T.circle("back" + ("." + n if n else ""), 261.836, 183.825, r)
LINE = {"hole": 0, "": 0.309, "top": 0.574}


def key(id, x0, y0, x1, y1):
    for n, g in LINE.items():
        T.rect(id + ("." + n if n else ""), (x0 + g, y0 + g, x1 - g, y1 - g))


BIG = [(125.915, 167.472), (171.844, 213.401), (217.773, 259.331), (263.703, 305.260)]
PAD = [(125.915, 155.990), (160.362, 190.436), (194.809, 224.884), (229.256, 259.331)]
Y = dict(
    play=(176.938, 190.717),
    shift=(196.326, 210.104),
    fx=(215.757, 229.492),
    c1=(236.381, 250.161),
    c2=(254.533, 268.311),
    c3=(272.684, 286.462),
    bank=(293.352, 307.130),
)
ROWS = [
    (311.502, 325.282),
    (329.654, 343.433),
    (347.804, 361.583),
    (365.956, 379.735),
    (384.107, 397.885),
    (402.257, 416.036),
    (420.409, 434.188),
    (438.560, 452.338),
]


def at(x, y):
    return x[0], y[0], x[1], y[1]


key("play", *at((125.915, 154.974), Y["play"]))
key("bpm_tap", *at((276.201, 305.260), Y["play"]))
key("shift", *at((125.915, 154.974), Y["shift"]))
key("override", *at((276.201, 305.260), Y["shift"]))
for n, x in zip(("movement", "strobe", "hue", "smoke"), BIG):
    key(n, *at(x, Y["fx"]))
for r, names in (
    ("c1", ("color_1", "color_2", "color_3", "white")),
    ("c2", ("color_4", "color_5", "color_6", "black")),
    ("c3", ("color_7", "color_8", "color_9", "uv")),
):
    for n, x in zip(names, BIG):
        key(n, *at(x, Y[r]))
for i, x in enumerate(PAD):
    key(f"bank_{i + 1}", *at(x, Y["bank"]))
    for j, y in enumerate(ROWS):
        key(f"pad_{i + 1}_{j + 1}", *at(x, y))
key("auto_loop", *at((275.185, 293.778), Y["bank"]))
key("intensity", *at(BIG[3], ROWS[0]))
key("group_1", *at((263.703, 282.296), ROWS[1]))
key("group_2", *at((286.668, 305.260), ROWS[1]))
LED = [357.521, 366.663, 375.804, 384.946, 394.087, 403.229, 412.327, 421.468, 430.610, 439.752]
for i, y in enumerate(LED):
    T.rect(f"led_{i + 1}", (271.123, y, 274.876, y + 4.26))
    T.rect(f"led_{i + 1}.window", (271.255, y + 0.132, 274.744, y + 4.13))
T.box("strip.opening", 282.870, 347.452, 305.747, 454.105, r=2.78)
T.box("strip.rim", 283.179, 347.539, 305.437, 453.973, r=2.5)
T.box("strip.floor", 285.343, 354.695, 303.229, 446.818, r=1.42)
T.rect("strip.pad", (285.520, 355.003, 303.052, 446.509))
# printed bars and frames: middle of the coloured shapes
for i, x in enumerate(PAD):
    for j, y in enumerate(ROWS):
        T.word(f"bar_{i + 1}_{j + 1}", x[0], y[0] + 1.5, x[1], y[0] + 5.5)
for r, names in (
    ("c1", ("color_1", "color_2", "color_3", "white")),
    ("c2", ("color_4", "color_5", "color_6")),
    ("c3", ("color_7", "color_8", "color_9")),
):
    for n, x in zip(names, BIG):
        T.word(f"frame_{n}", x[0], Y[r][0], x[1], Y[r][1])
# words: the box round their letters
for id, a in dict(
    professional=(248, 135, 307, 139),
    select=(256, 161, 268, 166),
    usb=(287, 158, 295, 162),
    usb_1=(279, 149, 282, 153),
    usb_2=(299, 149, 303, 153),
    pan=(189, 179.5, 196, 183.5),
    tilt=(235, 179.5, 242, 183.5),
    speed=(187, 205, 198, 209),
    color=(233, 205, 244, 209),
    bpm_tap=(282, 182, 299, 186),
    back=(256, 182, 267, 186),
    link=(287, 191.5, 295, 195.5),
    override_1=(281, 199.5, 301, 203),
    override_2=(283, 203.5, 299, 207),
    shift=(135, 201.5, 146, 205),
    movement=(136, 221, 157, 224.5),
    strobe=(185, 221, 200, 224.5),
    hue=(234, 221, 243, 224.5),
    smoke=(278, 221, 291, 224.5),
    white=(278, 241.5, 291, 245),
    white_hold=(275, 250.5, 294, 254),
    black=(278, 259.5, 291, 263.5),
    black_hold=(275, 268.8, 294, 272.4),
    uv=(281, 277.8, 288, 281.5),
    uv_hold=(277.5, 287, 292, 290.4),
    bank_1=(135, 295, 147.5, 299),
    bank_2=(169, 295, 182, 299),
    bank_3=(203.5, 295, 216.5, 299),
    bank_4=(238, 295, 251, 299),
    auto=(279, 296.5, 290, 300),
    loop=(279, 300.5, 290, 304),
    static_looks=(273.5, 307.8, 296, 311),
    intensity_1=(275, 314.8, 295, 318),
    intensity_2=(275, 318.8, 294, 322),
    scripted=(269, 326, 300, 329),
    group_1=(266, 335, 281, 338.2),
    group_2=(288.5, 335, 304, 338.2),
    group_3=(266, 344, 280.5, 347),
    group_4=(289, 344, 303, 347),
).items():
    T.word("txt_" + id, *a)
for r, y in enumerate((250.8, 268.9, 287.0)):
    for c, x in enumerate((137, 183, 229)):
        T.word(f"txt_position_{3 * r + c + 1}", x, y, x + 20, y + 3.4)
T.word("sign_play", 136, 182, 145, 186)
T.word("logo_word", 129, 147, 181, 162)
T.word("logo_ss", 211, 188, 220, 201)
T.save("top")

# ---- page 3: seen from the rear ----------------------------------------------------------------------------------------------
by = [319.138, 81.308, 516.452, 130.575]
kr = W / (by[2] - by[0])
R = Sheet(
    3,
    [315, 60, 520, 135],
    by[0],
    by[2],
    lambda v: (by[2] - v) * kr - DX,
    lambda v: (by[3] - v) * kr,
    kr,
    by,
    mirror=True,
    bottom=True,
)
R.box("case.foot", 319.138, 81.308, 516.452, 126.198)
R.box("case.wall_top", 319.889, 81.308, 515.702, 126.198)
R.box("case.flat", 322.223, 81.308, 513.326, 83.685)
R.box("plate", 327.391, 126.198, 508.158, 129.157)
R.box("plate.lower", 327.474, 128.824, 508.074, 129.157)
for n, a, b in (("right", (344.605, 357.484), (345.522, 356.526)), ("left", (478.106, 490.985), (479.023, 490.027))):
    R.box(f"foot_{n}", a[0], 129.157, a[1], 130.575)
    R.box(f"foot_{n}.flat", b[0], 130.199, b[1], 130.575)
for n, c, kind in (
    ("xlr_2_in", 401.957, "m"),
    ("xlr_2_out", 431.497, "f"),
    ("xlr_1_in", 461.030, "m"),
    ("xlr_1_out", 490.569, "f"),
):
    R.circle(f"{n}.hole", c, 103.988, 13.2333)
    (
        R.circle(f"{n}.collar", c, 103.986, 12.9965)
        if kind == "m" or n == "xlr_1_out"
        else R.box(f"{n}.collar", c - 12.984, 91.0, c + 12.984, 116.97, kind="circle")
    )
    if kind == "m":
        R.circle(f"{n}.cup", c, 103.983, 9.4515)
        for p, (u, v) in dict(pin_a=(c - 4.787, 103.983), pin_b=(c + 4.787, 103.983), pin_c=(c, 108.651)).items():
            R.circle(f"{n}.{p}", u, v, 1.408)
    else:
        R.circle(f"{n}.bore", c, 103.986, 11.8138)
        R.circle(f"{n}.insert", c, 103.990, 9.217)
        R.circle(f"{n}.insert_face", c, 103.987, 8.624)
        for p, (u, v) in dict(hole_2=(c - 4.846, 103.984), hole_1=(c + 4.846, 103.984), hole_3=(c, 108.830)).items():
            R.circle(f"{n}.{p}", u, v, 1.538)
            R.circle(f"{n}.{p}_rim", u, v, 1.772)
    for q, (u, v) in dict(screw_a=(c - 11.695, 92.291), screw_b=(c + 11.695, 115.680)).items():
        R.circle(f"{n}.{q}", u, v, 3.247)
    for q, (u, v) in dict(cross_a=(c - 13.55, 90.436), cross_b=(c + 9.837, 113.819)).items():
        R.rect(f"{n}.{q}", (u, v, u + 3.71, v + 3.71))
for n, x in (("usb_2", 339.937), ("usb_1", 359.568)):
    R.rect(f"{n}.shell", (x, 105.525, x + 14.88, 118.862))
    R.rect(f"{n}.inner", (x + 0.5, 106.067, x + 14.171, 118.279))
    R.rect(f"{n}.tongue", (x + 4.085, 110.276, x + 10.587, 113.819))
for n, a in dict(
    universe_1=(467, 85, 485, 88),
    universe_2=(408, 85, 426, 88),
    in_2=(400, 121, 404, 124),
    out_2=(428, 121, 435, 124),
    in_1=(459, 121, 463, 124),
    out_1=(487, 121, 494, 124),
    usb_1=(366, 121, 368, 124),
    usb_2=(346, 121, 349, 124),
).items():
    R.word("txt_" + n, *a)
R.word("logo_word", 338, 89, 377, 100)
# side outline of a knob, left half of the SELECT knob: straight ribs, then a flare
for n, c in (("select", 374.12), ("tilt", 396.08), ("pan", 439.44)):
    R.box(f"knob_{n}", c - 6.42, 65.345, c + 6.42, 81.308)
R.box("switch.cap", 343.51, 77.88, 349.62, 81.308)
R.box("key_top", 333.45, 78.933, 502.0, 81.308)
R.save("rear")
