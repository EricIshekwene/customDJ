"""SoundSwitch Control One: solve the cameras of the shop's 3,000 px photos (and of the maker's press photo) on the printed shapes of the
maker's drawing.    /home/user/envs/measure/bin/python tools/photocam.py [--show <folder>]

Every word, bar, frame and LED window of the drawing (quick start guide, pages 1 and 3) has a known place in mm. Each one is drawn as the camera
would see it and slid over the photo until it fits best (a small fraction of a pixel). Then all photos of the unit are fitted together:
nine numbers for each camera, and for every shape how far it really lies from its drawn place (keys have play, print is a little shifted), its
height included. One look at a shape in five is kept out as the test.
Writes <raw>/work/cam-<name>.json in the form that P.camera_file(...) reads, and <raw>/work/photofit.json: the true place of every shape.
"""

import sys, os, json, math

sys.path.insert(0, os.environ.get("MEASURE_KIT", "/home/user/measure-kit"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix

RAW = os.environ.get("RAW", "/home/user/raw/soundswitch-control-one")
W, D, H, KEYH, REARY = (
    166.5,
    269.0,
    41.7,
    2.01,
    0.3,
)  # case of the real unit (see drawing.py), heights of the drawing; REARY: the printed rear wall leans, about 0.3 mm in front of y = 0
T = "thomann_%s.jpg"
# name: picture, long side of the cut-out before it was made smaller (from the picture file), how much smaller it is used here, marks read by eye on the
# 800 px copy {shape: (px, py)} and the size of that copy
SHOTS = {
    "top": (
        T % 16897376,
        4723,
        2,
        (384, 600),
        dict(
            led_1=(289, 406),
            led_10=(289, 547),
            bar_1_1=(62, 330),
            bar_4_8=(240, 546),
            frame_color_1=(72, 206),
            frame_white=(310, 206),
            txt_shift=(61, 138),
            txt_bpm_tap=(320, 104),
        ),
    ),
    "front": (
        T % 16896618,
        3664,
        2,
        (453, 600),
        dict(
            led_1=(337, 356),
            led_10=(341, 498),
            bar_1_1=(89, 281),
            bar_1_8=(79, 496),
            bar_4_8=(284, 495),
            bar_4_1=(280, 281),
            frame_color_1=(104, 173),
            frame_white=(352, 172),
            txt_shift=(95, 115),
            txt_bpm_tap=(359, 88),
        ),
    ),
    "rearhigh": (
        T % 16896656,
        3576,
        2,
        (458, 600),
        dict(
            led_1=(124, 163),
            led_10=(128, 48),
            bar_1_8=(358, 44),
            bar_4_8=(179, 44),
            bar_1_1=(361, 225),
            bar_4_1=(170, 225),
            frame_color_1=(362, 341),
            frame_white=(95, 342),
            txt_shift=(374, 408),
            txt_bpm_tap=(78, 443),
        ),
    ),
    "left": (
        T % 16896661,
        4151,
        2,
        (588, 600),
        dict(
            led_1=(414, 289),
            led_10=(491, 394),
            bar_1_8=(295, 503),
            frame_color_1=(139, 235),
            frame_white=(331, 146),
            txt_shift=(101, 196),
            txt_bpm_tap=(292, 79),
        ),
    ),
    "right": (
        T % 16896666,
        4151,
        2,
        (588, 600),
        dict(
            led_1=(341, 370),
            led_10=(269, 482),
            bar_1_8=(75, 380),
            bar_4_8=(223, 461),
            frame_color_1=(257, 146),
            frame_white=(451, 230),
            txt_shift=(281, 99),
            txt_bpm_tap=(503, 164),
        ),
    ),
    "off": (
        T % 16897371,
        4179,
        2,
        (647, 600),
        dict(
            led_1=(343, 370),
            led_10=(259, 474),
            frame_color_1=(282, 145),
            frame_white=(468, 237),
            txt_shift=(317, 98),
            txt_bpm_tap=(527, 180),
        ),
    ),
    "knobsleft": (
        T % 16897391,
        6703,
        3,
        (800, 535),
        dict(
            txt_back=(510, 107),
            txt_shift=(182, 448),
            sign_play=(132, 387),
            txt_movement=(253, 495),
            txt_strobe=(406, 372),
            txt_hue=(546, 260),
            txt_smoke=(677, 155),
            txt_bpm_tap=(587, 47),
            frame_color_3=(598, 318),
            txt_white=(733, 213),
            txt_link=(614, 72),
        ),
    ),
    "knobsright": (
        T % 16897401,
        6703,
        3,
        (800, 538),
        dict(
            txt_back=(507, 323),
            txt_bpm_tap=(606, 408),
            txt_link=(566, 444),
            txt_smoke=(409, 484),
            txt_hue=(270, 332),
            txt_strobe=(158, 214),
            txt_movement=(68, 118),
            txt_shift=(131, 82),
            sign_play=(205, 58),
            frame_color_3=(172, 377),
            frame_color_2=(68, 261),
        ),
    ),
    "pads": (
        T % 16897396,
        6703,
        3,
        (800, 560),
        dict(
            bar_1_8=(564, 478),
            bar_2_8=(668, 346),
            bar_3_8=(752, 238),
            bar_1_7=(458, 424),
            bar_2_7=(568, 301),
            bar_3_7=(660, 202),
            bar_4_7=(735, 115),
            bar_1_6=(359, 379),
            led_10=(785, 65),
        ),
    ),
    "strip": (
        T % 16897382,
        6080,
        3,
        (800, 511),
        dict(
            led_10=(225, 349),
            led_1=(543, 168),
            bar_4_8=(144, 255),
            bar_3_8=(64, 160),
            bar_4_7=(222, 215),
            bar_3_7=(133, 125),
            bar_4_1=(602, 10),
        ),
    ),
}
LENS = (
    45.0,
    35.9 / 8256,
)  # mm; named in the picture files: 45 mm lens, camera with 8,256 px across 35.9 mm. It guides the focal length (0.5 %)
# the maker's press photos are of another unit and another camera (55 and 58 mm lens, 8,688 px across 36 mm, not cropped): each solved by itself
PRESS = dict(press=(55.0, 36.0 / 8688), hands=(58.0, 36.0 / 8688))
REAR_SHOTS = {
    "rear": (
        T % 16897366,
        6444,
        2,
        (800, 273),
        dict(
            txt_universe_2_r=(390, 96.2),
            txt_in_2_r=(335.3, 235.8),
            txt_usb_1_r=(200.2, 235.6),
            txt_usb_2_r=(124.4, 235.6),
            txt_universe_1_r=(620.4, 96.2),
            txt_out_2_r=(449.3, 235.8),
            txt_in_1_r=(563.8, 235.8),
            txt_out_1_r=(677.1, 235.1),
        ),
    ),
}
PRESS_SHOTS = {
    "press": (
        "djtechtools_Control-One-Lifestyle-1-scaled.jpg",
        8688,
        1,
        (2560, 1707),
        dict(
            led_1=(1622.7, 1331.7),
            led_10=(1530.7, 1388),
            bar_1_8=(1372, 1310),
            bar_4_8=(1495, 1367.7),
            bar_1_1=(1510.7, 1230),
            bar_4_1=(1634.3, 1285),
            frame_color_1=(1593.3, 1191.7),
            frame_white=(1760, 1260),
        ),
    ),
}
HANDS_SHOTS = {
    "hands": (
        "co_Control-One-Lifestyle-4-Hands.jpg",
        8688,
        2,
        (8688, 5792),
        dict(
            led_1=(6868, 4670.7),
            led_10=(6502.7, 4878.7),
            frame_white=(7426.7, 4410.7),
            frame_color_1=(6584, 4112),
            txt_shift=(6704, 4016),
            txt_bpm_tap=(7694.7, 4290.7),
            bar_4_8=(6321.3, 4789.3),
            bar_4_1=(6877.3, 4481.3),
            bar_2_1=(6454.7, 4322.7),
        ),
    ),
}
# the maker's own renders of the design (straight top view and both three-quarter views): no lens is known, so the focal length is free
RENDER_SHOTS = {
    "design": (
        "co_Control-One-Overhead-White-BKD-scaled-e1637676024724.jpg",
        2339,
        1,
        (1384, 2000),
        dict(
            led_1=(1018, 1352),
            led_10=(1018, 1822),
            frame_white=(1086, 685),
            frame_color_1=(294, 685),
            txt_shift=(258, 454),
            txt_bpm_tap=(1121, 343),
            bar_1_1=(261, 1097),
            bar_4_8=(855, 1828),
            txt_bank_1=(261, 996),
            txt_select=(954, 233),
            txt_usb=(1121, 209),
            txt_pan=(558, 333),
        ),
    ),
    "quarterright": (
        "soundswitch_Control_One_3-4_Right.png",
        3360,
        1,
        (3360, 1890),
        dict(
            led_1=(1859, 1095),
            led_10=(1614, 1388),
            frame_color_1=(1634, 454),
            frame_white=(2232, 727),
            txt_shift=(1716, 325),
            txt_bpm_tap=(2410, 551),
            bar_1_1=(1409, 675),
            bar_4_8=(1481, 1310),
            bar_1_8=(1018, 1073),
            bar_4_1=(1841, 872),
            txt_select=(2333, 450),
            txt_usb=(2470, 492),
        ),
    ),
    "quarterleft": (
        "soundswitch_Control_One_3-4_Left.png",
        3360,
        1,
        (3360, 1890),
        dict(
            led_1=(2080, 846),
            led_10=(2337, 1122),
            frame_color_1=(1197, 728),
            frame_white=(1791, 453),
            txt_shift=(1064, 614),
            txt_bpm_tap=(1655, 272),
            bar_1_1=(1365, 972),
            bar_4_8=(2211, 1180),
            bar_1_8=(1739, 1421),
            bar_4_1=(1823, 758),
            txt_select=(1485, 277),
            txt_usb=(1593, 213),
        ),
    ),
}
# what a hand, a knob or a key hides in a picture, or what differs there
HIDDEN = {
    "quarterright": {"txt_pan", "txt_tilt", *(f"txt_position_{n}" for n in range(1, 7)), "txt_white_hold", "txt_black_hold"},
    "quarterleft": {"txt_pan", "txt_tilt", *(f"txt_position_{n}" for n in range(1, 7)), "txt_white_hold", "txt_black_hold"},
    "hands": {
        *(f"txt_position_{n}" for n in range(1, 7)),
        "txt_white_hold",
        "txt_black_hold",
        "txt_link",
        "txt_static_looks",
        "txt_scripted",
        "txt_pan",
        "txt_tilt",
        "txt_group_1",
        "txt_group_3",
        *(f"bar_1_{n}" for n in range(5, 9)),
        "bar_2_6",
        "bar_2_7",
        "bar_2_8",
        "bar_3_8",
    },
}
RENDER_REAR = {
    "designrear": (
        "soundswitch_Control_One_Rear.png",
        3360,
        1,
        (3360, 1890),
        dict(
            txt_universe_2_r=(1663.5, 626.8),
            txt_universe_1_r=(2492.0, 626.8),
            txt_in_2_r=(1456.5, 1128.1),
            txt_out_2_r=(1870.4, 1128.1),
            txt_in_1_r=(2284.2, 1128.1),
            txt_out_1_r=(2698.1, 1128.1),
            txt_usb_2_r=(691.9, 1128.1),
            txt_usb_1_r=(968.7, 1128.1),
        ),
    ),
}
ALL = {**SHOTS, **REAR_SHOTS, **RENDER_REAR, **PRESS_SHOTS, **HANDS_SHOTS, **RENDER_SHOTS}
OTHER = "bottom", "designfront", "designleft", "designright"  # solved on outlines
REAR0 = [0.5, 0, -0.4]  # mm: first guess for the print on the rear wall, from the rear photo and the knobs in it
KEYOF = {
    "txt_override_1": "override",
    "txt_override_2": "override",
    "txt_auto": "auto_loop",
    "txt_loop": "auto_loop",
    "txt_intensity_1": "intensity",
    "txt_intensity_2": "intensity",
    "sign_play": "play",
}
KEYOF.update(
    {
        f"txt_{n}": n
        for n in "bpm_tap back shift movement strobe hue smoke white black uv bank_1 bank_2 bank_3 bank_4 group_1".split()
    }
)
SKIP = {"txt_professional", "txt_group_2", "txt_group_3"}  # other words on the real unit
GROUPS = ["key", "panel", "led", "static", "scripted", "logo_word", "logo_ss", "rear"]  # what may move together


def picture(file):
    im = cv2.imread(f"{RAW}/photo/{file}", cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 4:
        a = im[:, :, 3:] / 255.0
        im = (im[:, :, :3] * a + 255 * (1 - a)).round().astype(np.uint8)  # the maker's renders have a clear ground: made white
    return im


def shapes():
    """{id: dict(P=polygons as n x 3 points in the plan's mm, mid, group, key)}"""
    import drawing

    out = {}

    def fills(page, d, flip):
        k, bx, g = d["mm_per_pt"], d["body_pt"], {}
        for q in drawing.runs(page, d["clip"]):
            if q["fill"] is not None:
                g.setdefault(q["di"], []).append(
                    np.c_[(bx[2] - q["P"][:, 0]) * k, (bx[3] - q["P"][:, 1]) * k] if flip else (q["P"] - [bx[0], bx[1]]) * k
                )
        return [p - (d["origin_shift_mm"] if not flip else [d["origin_shift_mm"][0], 0]) for v in g.values() for p in v]

    inside = lambda f, L: [
        p
        for p in L
        if p[:, 0].min() > f["x0"] - 0.03
        and p[:, 0].max() < f["x1"] + 0.03
        and p[:, 1].min() > f["y0"] - 0.03
        and p[:, 1].max() < f["y1"] + 0.03
    ]
    top = json.load(open(f"{RAW}/work/top.json"))
    L = fills(1, top, False)
    for f in top["features"]:
        i = f["id"]
        P = None
        if f["kind"] == "word" and i not in SKIP:
            P = inside(f, L)
        elif i.startswith("led_") and i.endswith(".window"):
            i = i[:-7]
            P = [np.array([[f["x0"], f["y0"]], [f["x1"], f["y0"]], [f["x1"], f["y1"]], [f["x0"], f["y1"]]])]
        if P:
            key = KEYOF.get(i) or ("pad_" + i[4:] if i.startswith("bar_") else i[6:] if i.startswith("frame_") else None)
            group = (
                "key"
                if key
                else (
                    "led"
                    if i.startswith("led")
                    else {
                        "txt_static_looks": "static",
                        "txt_scripted": "scripted",
                        "logo_word": "logo_word",
                        "logo_ss": "logo_ss",
                    }.get(i, "panel")
                )
            )
            z = H + (KEYH if key else 0)
            out[i] = dict(P=[np.c_[p, np.full(len(p), z)] for p in P], mid=np.array([f["x"], f["y"], z]), group=group, key=key)
    rear = json.load(open(f"{RAW}/work/rear.json"))
    L = fills(3, rear, True)
    for f in rear["features"]:
        if f["kind"] == "word":
            out[f["id"] + "_r"] = dict(
                P=[np.c_[p[:, 0], np.full(len(p), REARY), p[:, 1]] for p in inside(f, L)],
                mid=np.array([f["x"], REARY, f["y"]]),
                group="rear",
                key=None,
            )
    return out


def project(q, X):
    """q: f, cx, cy, k1, rotation vector, translation / 100. X in the plan's mm (x right, y toward the player, z above the desk)"""
    R = cv2.Rodrigues(np.asarray(q[4:7], float))[0]
    X = np.atleast_2d(X)
    Y = np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]] @ R.T + np.asarray(q[7:10]) * 100
    a, b = Y[:, 0] / Y[:, 2], Y[:, 1] / Y[:, 2]
    s = 1 + q[3] * (a * a + b * b)
    return np.c_[q[0] * a * s + q[1], q[0] * b * s + q[2]]


def template(P, q, blur, margin):
    """the shape as this camera sees it: small grey picture and the pixel of its corner"""
    U = [project(q, p) for p in P]
    lo, hi = np.min([u.min(0) for u in U], 0), np.max([u.max(0) for u in U], 0)
    x0, y0 = np.floor(lo).astype(int) - margin
    w, h = np.ceil(hi).astype(int) - [x0, y0] + margin + 1
    if w > 1500 or h > 1500 or w < 4 or h < 4:
        return None
    S = 4
    m = np.zeros((h * S, w * S), np.uint8)
    cv2.fillPoly(m, [np.round((((u - [x0, y0]) + 0.5) * S - 0.5) * 16).astype(np.int32) for u in U], 255, cv2.LINE_AA, 4)
    m = cv2.resize(m.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    return cv2.GaussianBlur(m, (0, 0), blur), x0, y0


def slide(g, t, x0, y0, reach):
    """best shift of the template over the picture, how well it fits (1 = the same) and how sharp the fit is each way"""
    h, w = t.shape
    X0, Y0 = x0 - reach, y0 - reach
    if X0 < 0 or Y0 < 0 or X0 + w + 2 * reach > g.shape[1] or Y0 + h + 2 * reach > g.shape[0]:
        return None
    c = cv2.matchTemplate(g[Y0 : Y0 + h + 2 * reach, X0 : X0 + w + 2 * reach], t, cv2.TM_CCOEFF_NORMED).astype(float)
    j, i = np.unravel_index(c.argmax(), c.shape)
    if not (0 < i < c.shape[1] - 1 and 0 < j < c.shape[0] - 1):
        return None
    n = c[j - 1 : j + 2, i - 1 : i + 2]
    b = n[1, 1]
    A = -np.array([[n[1, 0] - 2 * b + n[1, 2], (n[2, 2] - n[2, 0] - n[0, 2] + n[0, 0]) / 4], [0, n[0, 1] - 2 * b + n[2, 1]]])
    A[1, 0] = A[0, 1]
    G = np.array([n[1, 2] - n[1, 0], n[2, 1] - n[0, 1]]) / 2
    v, E = np.linalg.eigh(A)
    v = np.maximum(v, 5e-4)
    d = np.clip(E @ ((E.T @ G) / v), -0.8, 0.8)
    return np.array([i - reach, j - reach]) + d, float(b), (E * np.sqrt(np.clip(v / 0.02, 0, 1))) @ E.T


SCALE = np.array([500, 30, 30, 0.05, 0.05, 0.05, 0.05, 0.2, 0.2, 0.5])
FREE = np.r_[0, 1, 2, 4:10]


class Shot:
    def __init__(s, name, S):
        s.name = name
        s.file, long, less, small, marks = ALL[name]
        press = name in PRESS
        s.optic = PRESS.get(name, None if name in {**RENDER_SHOTS, **RENDER_REAR} else LENS)
        s.loose = 25 if press else 800 / less * 3  # px: the shop photos are cut-outs, so their optical middle is not known
        im = picture(s.file)
        s.full = (im.shape[1], im.shape[0])
        s.less = less
        s.im = (
            cv2.resize(im, (round(s.full[0] / less), round(s.full[1] / less)), interpolation=cv2.INTER_AREA) if less > 1 else im
        )
        s.g = s.im.max(2).astype(np.float32)
        s.wh = (s.im.shape[1], s.im.shape[0])
        s.px = s.optic[0] / s.optic[1] * max(s.wh) / long if s.optic else 0
        k = [s.wh[0] / small[0], s.wh[1] / small[1]]
        X = np.vstack([S[i]["mid"] for i in marks])
        X = np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]]
        U = (np.array(list(marks.values()), float) + 0.5) * k - 0.5
        best = None
        for f in np.geomspace(0.8, 1.5 if name in RENDER_REAR else 14, 24) * max(
            s.wh
        ):  # words on one straight wall do not tell the distance: begin near the maker's other renders
            K = np.array([[f, 0, s.wh[0] / 2], [0, f, s.wh[1] / 2], [0, 0, 1]], float)
            ok, rv, tv = cv2.solvePnP(X, U, K, None, flags=cv2.SOLVEPNP_SQPNP)
            if not ok or tv[2] < 0:
                continue
            q = np.r_[f, s.wh[0] / 2, s.wh[1] / 2, 0, rv.ravel(), tv.ravel() / 100]
            e = np.hypot(*(project(q, np.vstack([S[i]["mid"] for i in marks])) - U).T).mean()
            if best is None or e < best[0]:
                best = (e, q)
        s.q = best[1]
        for _ in range(5):  # begin with the focal length of the lens
            f = s.lens(s.q)
            K = np.array([[f, 0, s.wh[0] / 2], [0, f, s.wh[1] / 2], [0, 0, 1]], float)
            ok, rv, tv = cv2.solvePnP(X, U, K, None, s.q[4:7].copy(), s.q[7:10] * 100, True, cv2.SOLVEPNP_ITERATIVE)
            s.q = np.r_[f, s.wh[0] / 2, s.wh[1] / 2, 0, rv.ravel(), tv.ravel() / 100]
        print(
            f'{name}: hand marks off by {np.hypot(*(project(s.q, np.vstack([S[i]["mid"] for i in marks])) - U).T).mean():.1f} px of {k[0]:.1f}'
        )

    def lens(s, q):
        return q[0] if not s.optic else s.px * (1 + s.optic[0] / max(100, np.linalg.norm(q[7:10]) * 100 - s.optic[0]))

    def look(s, S, off, reach, blur, least):
        s.rows = []
        for i, f in S.items():
            if i in HIDDEN.get(s.name, ()):
                continue
            t = template([p + off[i] for p in f["P"]], s.q, blur, 3)
            r = slide(s.g, *t, reach) if t else None
            if r and r[1] > least:
                s.rows.append((i, project(s.q, f["mid"] + off[i])[0] + r[0], r[1], r[2]))


def bundle(shots, S, off, free=FREE, points=True, test=False):
    """all cameras and all shapes at once -> new off {id: [dx, dy, dz]}"""
    ids = sorted({r[0] for s in shots for r in s.rows})
    at = {i: n for n, i in enumerate(ids)}
    n, m = len(free), len(ids)
    sc = SCALE[free]
    g = np.array([GROUPS.index(S[i]["group"]) for i in ids])
    data = []
    for c, s in enumerate(shots):
        rows = [r for j, r in enumerate(s.rows) if not (test and (j + c) % 5 == 2)]
        data.append(
            (
                np.array([at[r[0]] for r in rows], int),
                np.array([r[1] for r in rows]).reshape(-1, 2),
                np.array([r[3] * max(0, r[2] - 0.3) / 0.7 for r in rows]).reshape(-1, 2, 2),
            )
        )
    mid = np.array([S[i]["mid"] for i in ids])
    nc = len(shots) * n
    # how far a single shape may lie from the middle of its group (mm): keys have play, print has not
    own = np.array([{"key": [0.15, 0.15, 0.05], "rear": [0.04, 0.03, 0.04]}.get(S[i]["group"], [0.04, 0.04, 0.01]) for i in ids])
    wide = {"key": [0.02, 0.02, 0.3], "panel": [1.5, 1.5, 0.001], "led": [1.5, 1.5, 0.3], "rear": [1.5, 0.15, 1.5]}
    broad = np.array([wide.get(k, [2.5, 2.5, 0.001]) for k in GROUPS])
    ng = 3 * len(GROUPS)

    def split(p):
        return p[:nc].reshape(len(shots), n), p[nc : nc + ng].reshape(-1, 3), p[nc + ng :].reshape(-1, 3)

    def res(p):
        C, G, O = split(p)
        X = mid + G[g] + O
        out = []
        for s, c, (w, U, A) in zip(shots, C, data):
            q = s.q.copy()
            q[free] = c * sc
            out += [
                np.einsum("nij,nj->ni", A, project(q, X[w]) - U).ravel(),
                [
                    (q[0] / s.lens(q) - 1) / 0.005 * 0.2,
                    (q[1] - s.wh[0] / 2) / s.loose * 0.2,
                    (q[2] - s.wh[1] / 2) / s.loose * 0.2,
                ],
            ]
        return np.concatenate(out + [(G / broad).ravel() * 0.2, (O / own).ravel() * 0.2])

    G0 = np.array([np.median([off[i] for i in ids if S[i]["group"] == k] or [[0, 0, 0]], 0) for k in GROUPS])
    O0 = np.array([off[i] for i in ids]) - G0[g]
    p0 = np.concatenate([np.concatenate([s.q[free] / sc for s in shots]), G0.ravel(), O0.ravel()])
    rows = sum(2 * len(d[0]) + 3 for d in data)
    sp = lil_matrix((rows + ng + 3 * m, len(p0)), dtype=int)
    a = 0
    for k, (w, _, _) in enumerate(data):
        l = 2 * len(w)
        sp[a : a + l + 3, k * n : (k + 1) * n] = 1
        for j, i in enumerate(w):
            sp[a + 2 * j : a + 2 * j + 2, nc + 3 * g[i] : nc + 3 * g[i] + 3] = 1
            sp[a + 2 * j : a + 2 * j + 2, nc + ng + 3 * i : nc + ng + 3 * i + 3] = 1
        a += l + 3
    for j in range(ng + 3 * m):
        sp[a + j, nc + j] = 1
    o = least_squares(res, p0, loss="soft_l1", f_scale=0.25, jac_sparsity=sp.tocsr(), x_scale="jac", max_nfev=60)
    C, G, O = split(o.x)
    for s, c in zip(shots, C):
        s.q = s.q.copy()
        s.q[free] = c * sc
    new = {i: (G[GROUPS.index(S[i]["group"])]).copy() for i in S}
    for i, v in zip(ids, O):
        new[i] = new[i] + v
    return new, {k: G[j] for j, k in enumerate(GROUPS) if (g == j).any()}


def save(s, S, off, folder, c=0):
    ids = [r[0] for r in s.rows]
    U = np.array([r[1] for r in s.rows])
    X = np.vstack([S[i]["mid"] + off[i] for i in ids])
    r = project(s.q, X) - U
    A = np.array([q[3] for q in s.rows])
    e = np.hypot(*np.einsum("nij,nj->ni", A, r).T)
    test = (np.arange(len(ids)) + c) % 5 == 2
    k = s.less
    q = s.q
    R = cv2.Rodrigues(q[4:7])[0]
    pos = -R.T @ (q[7:10] * 100)
    mmpx = float(np.median(np.linalg.norm(np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]] - pos, axis=1)) / q[0] / k)
    out = dict(
        picture=s.file,
        how="printed words, frames, bars and LED windows of the maker's drawing slid over the photo; all photos of the unit solved together, one look in five kept out",
        frame=list(s.full),
        marks=int((~test).sum()),
        focal_px=round(float(q[0]) * k, 1),
        centre_px=[round((float(v) + 0.5) * k - 0.5, 1) for v in q[1:3]],
        camera_position_mm=[round(float(v), 2) for v in pos],
        rotation=[[round(float(v), 7) for v in t] for t in R],
        mm_per_px=round(mmpx, 5),
        solve_px=round(float(e[~test].mean()) * k, 2),
        test_px=round(float(e[test].mean()) * k, 2),
        test_marks=int(test.sum()),
    )
    out["test_mm"] = round(out["test_px"] * mmpx, 3)
    json.dump(out, open(f"{RAW}/work/cam-{s.name}.json", "w"), indent=1)
    print(
        f"{s.name:10s} {out['marks']:3d} looks, solve {out['solve_px']:.2f} px, test {out['test_px']:.2f} px = {out['test_mm']:.3f} mm on {out['test_marks']}; {1 / mmpx:.1f} px/mm, camera {np.round(pos).astype(int).tolist()}, focal {q[0] * k:.0f} (lens {s.lens(q) * k:.0f}), centre {out['centre_px']}"
    )
    far = sorted(((float(v), i, [round(float(a), 2) for a in d]) for v, i, d in zip(e * k, ids, r * k)), reverse=True)[:5]
    print("           furthest off:", "; ".join(f"{i} {d}" for v, i, d in far))
    if folder:
        o = s.im.copy()
        for i, f in S.items():
            for p in f["P"]:
                cv2.polylines(
                    o, [np.round((project(q, p + off[i])) * 16).astype(np.int32)], True, (255, 0, 255), 1, cv2.LINE_AA, 4
                )
        cv2.imwrite(f"{folder}/fit-{s.name}.jpg", o, [1, 90])


def solve(names, S, folder, out):
    shots = [Shot(n, S) for n in names]
    zero = {i: np.array(REAR0 if f["group"] == "rear" else [0.0, 0, 0]) for i, f in S.items()}
    pose = np.r_[0, 4:10]
    for s in shots:  # each photo by itself first
        n = s.q[0] / np.linalg.norm(s.q[7:10] * 100) / 2.2  # px per mm against the 800 px copies the marks were read on
        for reach, blur, least in ((12, 1.3, 0.35), (8, 0.9, 0.4), (4, 0.6, 0.45)):
            s.look(S, zero, round(reach * max(1, n)), blur * max(1, n * 0.7), least)
            bundle([s], S, zero, pose if reach > 8 else FREE)
        print(f"   {s.name}: {len(s.rows)} shapes seen")
    off = zero
    for reach, blur, least in ((8, 1.2, 0.5), (5, 0.8, 0.55), (4, 0.7, 0.55), (3, 0.7, 0.55), (3, 0.7, 0.55)):
        for s in shots:
            s.look(S, off, reach, blur, least)
        off, G = bundle(shots, S, off)
    for s in shots:
        s.look(S, off, 3, 0.7, 0.55)
    off, G = bundle(shots, S, off, test=True)
    for k, v in G.items():
        print(f"{k:10s} lies {v[0]:+.3f}, {v[1]:+.3f}, {v[2]:+.3f} mm (x, y, z) from its drawn place")
    for c, s in enumerate(shots):
        save(s, S, off, folder, c)
    seen = {i: sum(i == r[0] for s in shots for r in s.rows) for i in S}
    json.dump(
        dict(
            key_top_mm=round(KEYH + float(G["key"][2]), 3),
            groups={k: [round(float(x), 3) for x in v] for k, v in G.items()},
            shapes={
                i: dict(
                    group=S[i]["group"],
                    key=S[i]["key"],
                    looks=seen[i],
                    at=[round(float(x), 3) for x in S[i]["mid"] + off[i]],
                    off=[round(float(x), 3) for x in off[i]],
                )
                for i in S
                if seen[i]
            },
        ),
        open(f"{RAW}/work/{out}", "w"),
        indent=1,
    )


# ---- the straight photos of the rear and of the underside ------------------------------------------------------------------------
KNOBS = dict(
    select=(119.96, 17.52, 13.88), tilt=(101.53, 51.61, 13.63), pan=(64.93, 51.69, 13.72)
)  # x, y and height of the top disc above the face, fitted in five to eight of the other photos each
KNOB = np.array(
    [
        (11.69, 0.02),
        (11.18, 0.10),
        (10.72, 0.20),
        (10.41, 0.30),
        (10.16, 0.40),
        (9.81, 0.60),
        (9.58, 0.80),
        (9.41, 1.0),
        (9.31, 1.4),
        (9.27, 2),
        (9.27, 4),
        (9.22, 6),
        (9.19, 8),
        (9.15, 10),
        (9.12, 12),
        (9.10, 13.3),
        (8.95, 13.45),
        (8.51, 13.5),
    ]
)  # diameter at each height, rear drawing


def crossing(v, level, rising):
    i = np.nonzero(((v[:-1] - level) * (v[1:] - level) < 0) & ((v[1:] > v[:-1]) == rising))[0]
    return i + (level - v[i]) / (v[i + 1] - v[i])


def upright(g, x0, x1, y0, y1, rising, level=150):
    return np.array(
        [(y, x0 + crossing(g[y, x0:x1], level, rising)[0]) for y in range(y0, y1, 6) if len(crossing(g[y, x0:x1], level, rising))]
    )


def level_edge(g, x0, x1, y0, y1, rising, level=150):
    return np.array(
        [(x, y0 + crossing(g[y0:y1, x], level, rising)[0]) for x in range(x0, x1, 6) if len(crossing(g[y0:y1, x], level, rising))]
    )


def knob_outline(q, k, scale, n=72, knobs=KNOBS):
    x, y, hk = knobs[k]
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = KNOB[:, 0] / 2 * scale
    h = np.where(KNOB[:, 1] < 2, KNOB[:, 1], 2 + (KNOB[:, 1] - 2) * (hk - 2) / 11.5)
    return project(
        q,
        np.c_[(x + np.outer(r, np.cos(t))).ravel(), (y + np.outer(r, np.sin(t))).ravel(), (H + np.outer(h, np.ones(n))).ravel()],
    ).reshape(len(r), n, 2)


def record(s, name, how, pos, R, f, c, mmpx, **kw):
    out = dict(
        picture=s.file,
        how=how,
        frame=list(s.full),
        focal_px=round(float(f), 1),
        centre_px=[round(float(v), 1) for v in c],
        camera_position_mm=[round(float(v), 2) for v in pos],
        rotation=[[round(float(v), 7) for v in t] for t in R],
        mm_per_px=round(float(mmpx), 5),
        **kw,
    )
    json.dump(out, open(f"{RAW}/work/cam-{name}.json", "w"), indent=1)
    print(name, {k: v for k, v in out.items() if k not in ("how", "rotation", "picture")})


def rear_shot(S, name="rear"):
    """words on the rear wall + the outlines of three knobs and the rear edges of two keys: the depth between them gives the perspective"""
    S = {i: f for i, f in S.items() if f["group"] == "rear"}
    s = Shot(name, S)
    less = s.less
    g = picture(s.file).max(2).astype(np.float32)
    z = s.full[0] / 800
    E = {}
    photo = name == "rear"
    boxes = (
        dict(select=(217.5, 257, 22, 66), tilt=(305.4, 340.4, 34, 70), pan=(449.6, 484.5, 34, 70))
        if photo
        else dict(select=(246.5, 280.1, 92, 126), tilt=(323.8, 353.8, 106, 126), pan=(445.4, 475.4, 106, 126))
    )
    if not photo:
        g = cv2.GaussianBlur(g, (0, 0), 0.8)
    for n, b in boxes.items():
        l, r, t, b = [int(v * z) for v in b]
        E[n] = (
            upright(g, l - 25, l + 25, t, b, False),
            upright(g, r - 25, r + 25, t, b, True),
            level_edge(g, (l + r) // 2 - 40, (l + r) // 2 + 40, t - 60, t + 30, False),
        )
    top = {f["id"]: f for f in json.load(open(f"{RAW}/work/top.json"))["features"]}
    KZ = {}
    knobs = KNOBS if photo else {k: (top[k + ".disc"]["x"], top[k + ".disc"]["y"], 13.5) for k in KNOBS}
    if photo:
        E["play"] = level_edge(g, int(605 * z), int(680 * z), int(66 * z), int(74 * z), False)
        E["bpm_tap"] = level_edge(g, int(160 * z), int(193 * z), int(66 * z), int(74 * z), False)
        fit = json.load(open(f"{RAW}/work/photofit.json"))["shapes"]
        KZ = dict(play=fit["sign_play"]["at"][2], bpm_tap=fit["txt_bpm_tap"]["at"][2])
    q, sh, sr = s.q, np.array([0.4, -0.35]) if photo else np.zeros(2), 1.0
    for reach, blur, least in ((10, 1.5, 0.4), (6, 0.9, 0.5), (4, 0.7, 0.55), (3, 0.7, 0.6)):
        s.q = q
        s.look(S, {i: np.array([sh[0], 0, sh[1]]) for i in S}, reach, blur, least)
        if os.environ.get("SHOW"):
            print(
                "  ",
                len(s.rows),
                "words; camera",
                np.round(-cv2.Rodrigues(q[4:7])[0].T @ (q[7:10] * 100)).tolist(),
                "focal",
                round(q[0]),
                "knobs",
                {k: [len(v) for v in E[k]] for k in KNOBS},
            )
        M = np.array([S[r[0]]["mid"] for r in s.rows])
        U = np.array([r[1] for r in s.rows])
        A = np.array([r[3] * max(0, r[2] - 0.3) / 0.7 for r in s.rows])

        def res(p, full=False):
            v = q.copy()
            v[FREE] = p[:9] * SCALE[FREE]
            Q = v.copy()
            Q[0] *= less
            Q[1:3] = (v[1:3] + 0.5) * less - 0.5
            out = []
            e = np.einsum("nij,nj->ni", A, project(v, M + [p[9], 0, p[10]]) - U)
            out.append(e.ravel())
            far = []
            for k in KNOBS:
                a = knob_outline(Q, k, p[11], knobs=knobs)
                for j, side in enumerate(("argmin", "argmax")):
                    i = getattr(a[:, :, 0], side)(1)
                    xx, yy = a[np.arange(len(a)), i].T
                    o = np.argsort(yy)
                    m = np.interp(E[k][j][:, 0], yy[o], xx[o]) - E[k][j][:, 1]
                    out.append(m / less * 1.2 / np.sqrt(len(m)))
                    far.append(m.mean())
                m = a[:, :, 1].min() - np.median(E[k][2][:, 1])
                out.append([m / less * 1.2])
                far.append(m)
            for k in KZ:
                f = top[k]
                u = project(Q, np.c_[[f["x0"] + 3, f["x1"] - 3], [f["y0"] + 0.2] * 2, [KZ[k]] * 2])
                u = u[np.argsort(u[:, 0])]
                m = (np.interp(E[k][:, 0], u[:, 0], u[:, 1]) - E[k][:, 1]).mean()
                out.append([m / less * 1.2])
                far.append(m)
            out.append([(v[0] / s.lens(v) - 1) / 0.005 * 0.3, (p[11] - 1) / 0.02 * 0.2])
            return (e * less, np.array(far)) if full else np.concatenate([np.ravel(o) for o in out])

        o = least_squares(res, np.r_[q[FREE] / SCALE[FREE], sh, sr], loss="soft_l1", f_scale=0.3, x_scale="jac", max_nfev=300)
        q = q.copy()
        q[FREE] = o.x[:9] * SCALE[FREE]
        sh, sr = o.x[9:11], o.x[11]
    e, far = res(o.x, True)
    R = cv2.Rodrigues(q[4:7])[0]
    pos = -R.T @ (q[7:10] * 100)
    f = q[0] * less
    mm = (pos[1] - D / 2) / f
    err = np.r_[np.hypot(*e.T), np.abs(far)]
    print(
        f"rear print lies {sh[0]:+.2f}, {sh[1]:+.2f} mm (x, z) from its drawn place; words off by",
        {r[0]: v.round(1).tolist() for r, v in zip(s.rows, e)},
        "knobs and keys off by",
        far.round(1).tolist(),
        "px",
    )
    record(
        s,
        name,
        "printed words of the rear drawing slid over the picture, together with the outlines of three knobs"
        + (" and two keys whose places are known from the other photos" if photo else " of the drawing"),
        pos,
        R,
        f,
        (q[1:3] + 0.5) * less - 0.5,
        mm,
        marks=len(s.rows) + len(far),
        solve_px=round(float(err.mean()), 2),
        solve_mm=round(float(err.mean() * mm), 3),
    )


def side_shot(face):
    """the maker's straight front, left and right renders: outline of the shell, of the raised base and of the feet, the key tops and (from the side) one knob.
    The design is 167.0 x 270.0 mm at the foot of the walls: it stands 0.25 mm out of our zero at the left and right and 0.2 / 0.8 mm at the rear and front.
    Also fitted: how much the two visible walls lean, the height of the shell's lower edge and of the raised base, and where the raised base begins and ends
    """

    class s:
        file = f"soundswitch_Control_One_{face.title()}.png"

    im = cv2.imread(f"{RAW}/photo/{s.file}", cv2.IMREAD_UNCHANGED)
    a = im[:, :, 3].astype(np.float32) / 255
    s.full = (im.shape[1], im.shape[0])
    front = face == "front"

    def span(y):
        r = a[y]
        i = np.nonzero(r > 0.5)[0]
        return i[0] - (r[i[0]] - 0.5) / max(1e-6, r[i[0]] - r[i[0] - 1]), i[-1] + (r[i[-1]] - 0.5) / max(
            1e-6, r[i[-1]] - r[i[-1] + 1]
        )

    n = np.array([np.count_nonzero(a[y] > 0.5) for y in range(a.shape[0])])
    rows = np.nonzero(n)[0]
    top, end, wide = rows[0], rows[-1], n.argmax()
    drop = [y for y in range(wide, end) if n[y] < n[y - 1] - 60]
    ys = np.arange(top, end)
    sp = np.array([span(k) for k in ys])
    row = lambda y, e: np.interp(y, ys, sp[:, e])
    x0, x1, y0, y1 = -0.25, 166.75, -0.2, 269.8
    px0, px1 = 6.77, 159.77  # raised base 153.0 wide in the rear drawing
    # p: focal / 1000, camera place, three small turns, base from, base to, lean of the wall at the first and at the second end, z of the shell's edge and of the base
    if front:
        B = np.array([[1.0, 0, 0], [0, 0, -1], [0, 1, 0]])
        at = [0, -D / 2 - 300, 20]
        start = [px0, px1, 0.635, 0.635, 3.7, 1.2]
        far = 300
        ends = lambda z, p: [[x0 + p[9] * (z - p[11]) / 36, y1 - 2.2, z], [x1 - p[10] * (z - p[11]) / 36, y1 - 2.2, z]]
        base = lambda z, p: [[p[7], 261.2, z], [p[8], 261.2, z]]
        low = lambda p: [[80, y1, p[11]], [80, 262.7, p[12]], [26.8, 251.6, 0]]
        key, knob = [25.9, 257.9, 43.7], None
    elif face == "left":
        B = np.array([[0, -1.0, 0], [0, 0, -1], [1, 0, 0]])
        at = [-W / 2 - 550, 0, 20]
        start = [7.1, 262.7, 0.2, 0.65, 3.7, 1.2]
        far = 550
        ends = lambda z, p: [[x0 + 2.2, y0 + p[9] * (z - p[11]) / 36, z], [x0 + 2.2, y1 - p[10] * (z - p[11]) / 36, z]]
        base = lambda z, p: [[px0 + 1.5, p[7], z], [px0 + 1.5, p[8], z]]
        low = lambda p: [[x0, 120, p[11]], [px0, 100, p[12]], [22.2, 247.5, 0]]
        key, knob = [11.6, 50, 43.7], (64.93, 51.6)
    else:
        B = np.array([[0, 1.0, 0], [0, 0, -1], [-1, 0, 0]])
        at = [W / 2 + 550, 0, 20]
        start = [262.7, 7.1, 0.65, 0.2, 3.7, 1.2]
        far = 550
        ends = lambda z, p: [[x1 - 2.2, y1 - p[9] * (z - p[11]) / 36, z], [x1 - 2.2, y0 + p[10] * (z - p[11]) / 36, z]]
        base = lambda z, p: [[px1 - 1.5, p[7], z], [px1 - 1.5, p[8], z]]
        low = lambda p: [[x1, 120, p[11]], [px1, 100, p[12]], [144.3, 247.5, 0]]
        key, knob = [154.6, 50, 43.7], (120.21, 17.2)
    start = np.array(start)
    sure = np.array([0.5, 0.5, 0.3, 0.3, 0.15, 0.15])

    def cam(p):
        return cv2.Rodrigues(p[4:7] * 0.01)[0] @ B, np.array(at, float) + p[1:4], p[0] * 1000

    def px(p, X):
        R, pos, f = cam(p)
        X = np.atleast_2d(np.array(X, float))
        Y = (np.c_[X[:, 0] - W / 2, D / 2 - X[:, 1], X[:, 2]] - pos) @ R.T
        return np.c_[f * Y[:, 0] / Y[:, 2] + (s.full[0] - 1) / 2, f * Y[:, 1] / Y[:, 2] + (s.full[1] - 1) / 2]

    def res(p, full=False):
        out = []
        for z in np.linspace(5, 38, 12):
            u = px(p, ends(z, p))
            out += [(row(u[0, 1], 0) - u[0, 0]) * 0.6, (row(u[1, 1], 1) - u[1, 0]) * 0.6]
        for z in (2.0, 3.0):
            u = px(p, base(z, p))
            out += [
                row(np.clip(u[0, 1], drop[0] + 1, drop[1] - 2), 0) - u[0, 0],
                row(np.clip(u[1, 1], drop[0] + 1, drop[1] - 2), 1) - u[1, 0],
            ]
        out += list(px(p, low(p))[:, 1] - [drop[0] - 0.5, drop[1] - 0.5, end + 0.4])
        v = px(p, key)[0]
        c = a[:, int(np.clip(round(v[0]), 400, s.full[0] - 400))]
        j = np.nonzero(c > 0.5)[0][0]
        out.append(v[1] - (j - (c[j] - 0.5) / max(1e-6, c[j] - c[j - 1])))
        if knob:
            k = px(p, [[knob[0], knob[1] - 4.59, 50], [knob[0], knob[1] + 4.59, 50]])
            q = np.sort(k[:, 0])
            l = np.nonzero(a[int(np.clip(round(k[0, 1]), 0, a.shape[0] - 1))] > 0.5)[0]
            l = l[(l > q[0] - 25) & (l < q[1] + 25)]
            l = l if len(l) else np.array([0, 3000])
            out += [l[0] - 0.5 - q[0]] + ([l[-1] + 0.5 - q[1]] if face == "right" else [])
        return np.array(out) if full else np.r_[out, p[4:7] * 0.2, (p[7:13] - start) / sure * 0.2]

    f0 = n[wide] / (167.0 if front else 270.0) * far / 1000
    p = least_squares(
        res,
        np.r_[f0, 0, 0, 0, 0, 0, 0, start],
        x_scale=[0.1, 20, 20, 5, 1, 1, 1, 0.5, 0.5, 0.1, 0.1, 0.1, 0.1],
        loss="soft_l1",
        f_scale=0.5,
        max_nfev=600,
    ).x
    R, pos, f = cam(p)
    e = res(p, True)
    mm = abs((pos[1] + D / 2) if front else (abs(pos[0]) - W / 2)) / f
    print(
        f"{face}: edges off by",
        e.round(2).tolist(),
        "px; raised base from %.2f to %.2f, walls lean %.2f and %.2f mm over 36 mm, shell ends at z %.2f, base at z %.2f;"
        % tuple(p[7:13]),
        "turned by",
        (p[4:7] * 0.01 * 57.3).round(2).tolist(),
        "degrees",
    )
    record(
        s,
        "design" + face,
        "outline of the design (shell, raised base, feet, key tops) against the clear ground",
        pos,
        R,
        f,
        ((s.full[0] - 1) / 2, (s.full[1] - 1) / 2),
        mm,
        marks=len(e),
        solve_px=round(float(np.abs(e).mean()), 2),
        solve_mm=round(float(np.abs(e).mean() * mm), 3),
    )


def bottom_shot():
    """the outline of the case foot (z 3.7) against the white ground; focal length from the lens"""

    class s:
        file = T % 16897381

    im = picture(s.file)
    s.full = (im.shape[1], im.shape[0])
    g = im.max(2).astype(np.float32)
    h, w = g.shape
    px = LENS[0] / LENS[1] * h / 4842
    sides = dict(
        l=upright(g, 60, 260, 500, h - 500, False),
        r=upright(g, w - 260, w - 60, 500, h - 500, True),
        t=level_edge(g, 300, 1300, 60, 260, False),
        b=level_edge(g, 400, w - 400, h - 260, h - 60, True),
    )  # rear edge: only the part without screw heads
    lines = {k: np.polyfit(v[:, 0], v[:, 1], 1, w=1 / (1 + np.abs(v[:, 1] - np.median(v[:, 1])))) for k, v in sides.items()}
    # seen from below with the rear edge up: the unit's right side is on the left of the photo
    P = dict(
        l=[(W, 30, 3.7), (W, D - 30, 3.7)],
        r=[(0, 30, 3.7), (0, D - 30, 3.7)],
        t=[(W - 15, 0, 3.7), (W - 70, 0, 3.7)],
        b=[(20, D, 3.7), (W - 20, D, 3.7)],
    )

    def res(p):
        f = px * (1 + LENS[0] / max(100, abs(p[5] * 100) - LENS[0])) * (1 + p[8] * 0.01)
        q = np.r_[f, w / 2 + p[6] * 100, h / 2 + p[7] * 100, 0, p[:3], p[3:6]]
        out = []
        for k, pts in P.items():
            u = project(q, np.array(pts, float))
            a, b = (u[:, 1], u[:, 0]) if k in "lr" else (u[:, 0], u[:, 1])
            out += list(np.polyval(lines[k], a) - b)
        return np.r_[np.array(out), p[6:8] * 0.3, p[8] * 1.0]

    best = least_squares(
        res, np.r_[0, 0, np.pi, 0, 0, 6.5, 0, 0, 0], x_scale=[0.05, 0.05, 0.05, 0.1, 0.1, 0.1, 1, 1, 1]
    )  # camera under the unit, looking up
    p = best.x
    f = px * (1 + LENS[0] / (abs(p[5] * 100) - LENS[0])) * (1 + p[8] * 0.01)
    R = cv2.Rodrigues(p[:3])[0]
    pos = -R.T @ (p[3:6] * 100)
    mm = abs(pos[2] - 3.7) / f
    print("underside: edges off by", res(p)[:8].round(2).tolist(), "px")
    record(
        s,
        "bottom",
        "outline of the case foot against the white ground, focal length from the lens",
        pos,
        R,
        f,
        (w / 2 + p[6] * 100, h / 2 + p[7] * 100),
        mm,
        marks=8,
        solve_px=round(float(np.abs(res(p)[:8]).mean()), 2),
        solve_mm=round(float(np.abs(res(p)[:8]).mean() * mm), 3),
    )


def main(a):
    folder = a[a.index("--show") + 1] if "--show" in a else None
    S = shapes()
    for group, out in (
        (SHOTS, "photofit.json"),
        (PRESS_SHOTS, "photofit-press.json"),
        (HANDS_SHOTS, "photofit-hands.json"),
        (RENDER_SHOTS, "photofit-design.json"),
    ):
        names = [n for n in group if n in a or not any(n in a for n in [*ALL, *OTHER])]
        if names:
            solve(names, {i: f for i, f in S.items() if f["group"] != "rear"}, folder, out)
    if "rear" in a or not any(n in a for n in [*ALL, *OTHER]):
        rear_shot(S)
    if "designrear" in a or not any(n in a for n in [*ALL, *OTHER]):
        rear_shot(S, "designrear")
    for face in ("front", "left", "right"):
        if "design" + face in a or not any(n in a for n in [*ALL, *OTHER]):
            side_shot(face)
    if "bottom" in a or not any(n in a for n in [*ALL, *OTHER]):
        bottom_shot()


if __name__ == "__main__":
    main(sys.argv[1:])
