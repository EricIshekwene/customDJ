"""the labels of the drawing found one by one in a picture -> marks on the top face (mm, px) and the homography. plane2.py picture out.json x,y,px,py ... (4+ rough marks)"""

import sys, json, cv2, numpy as np

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
import plane

PP, OX, OY = plane.PP, plane.OX, plane.OY


def labels(a):
    a = a.copy()
    n, l, s, _ = cv2.connectedComponentsWithStats((a > 90).astype(np.uint8))
    for i in range(1, n):
        x, y, w, h, ar = s[i]
        if (w > 38 and h > 38 and ar > 900) or (w > 90 and h > 30 and y < 760):
            a[l == i] = 0
    for x0, y0, x1, y1 in [(40, 55, 62, 112), (71, 55, 92, 112), (33, 18, 43, 29), (89, 18, 100, 29), (40, 155, 50, 165)]:
        a[int((y0 + OY) * PP) : int((y1 + OY) * PP), int((x0 + OX) * PP) : int((x1 + OX) * PP)] = 0
    g = cv2.dilate(a, np.ones((9, 25), np.uint8))
    n, l, s, _ = cv2.connectedComponentsWithStats((g > 90).astype(np.uint8))
    return a, [tuple(s[i][:4]) for i in range(1, n) if s[i][4] > 250]


def run(pic, rough, rot=0, iters=5, scale=1, show=None):
    im = cv2.imread(plane.R + "photo/" + pic)
    g = im.max(2).astype(np.uint8)
    a, L = labels(plane.art())
    S = np.array([[PP, 0, OX * PP], [0, PP, OY * PP], [0, 0, 1.0]])
    r = np.array(rough, float)
    H, _ = cv2.findHomography(r[:, :2], r[:, 2:], 0)
    for it in range(iters):
        M = H @ np.linalg.inv(S)
        W = cv2.warpPerspective(g, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        out = []
        m = int([4, 2.5, 1.5, 1, 0.8][min(it, 4)] * PP)
        for x, y, w, h in L:
            t = cv2.GaussianBlur(a[y : y + h, x : x + w], (0, 0), 1.5)
            x0, y0 = x - m, y - m
            if x0 < 0 or y0 < 0 or x + w + m > W.shape[1] or y + h + m > W.shape[0]:
                continue
            q = cv2.GaussianBlur(W[y0 : y + h + m, x0 : x + w + m], (0, 0), 0.8)
            c = cv2.matchTemplate(q, t, cv2.TM_CCOEFF_NORMED)
            _, v, _, (u, k) = cv2.minMaxLoc(c)
            if v < [0.45, 0.5, 0.55, 0.6, 0.6][min(it, 4)] or u in (0, c.shape[1] - 1) or k in (0, c.shape[0] - 1):
                continue
            du = (c[k, u - 1] - c[k, u + 1]) / (2 * (c[k, u - 1] + c[k, u + 1] - 2 * v))
            dk = (c[k - 1, u] - c[k + 1, u]) / (2 * (c[k - 1, u] + c[k + 1, u] - 2 * v))
            cxm, cym = (x + w / 2) / PP - OX, (y + h / 2) / PP - OY
            px = H @ [cxm + (u + du - m) / PP, cym + (k + dk - m) / PP, 1]
            out.append([cxm, cym, *(px[:2] / px[2]), v])
        o = np.array(out)
        H2, ins = cv2.findHomography(o[:, :2], o[:, 2:4], cv2.RANSAC, [12, 6, 4, 2.5, 2.5][min(it, 4)])
        ins = ins.ravel() > 0
        H = H2
        p = (H @ np.c_[o[:, :2], np.ones(len(o))].T).T
        e = np.hypot(*(p[:, :2] / p[:, 2:] - o[:, 2:4]).T)
        print(pic, it, len(o), ins.sum(), "rms px %.2f" % np.sqrt((e[ins] ** 2).mean()))
    if show:
        M = H @ np.linalg.inv(S)
        W = cv2.warpPerspective(im, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP)
        W[..., 1] = np.maximum(W[..., 1], a // 1 * (a > 90)) if 0 else W[..., 1]
        e = cv2.Canny(a, 60, 160)
        W[e > 0] = (0, 255, 0)
        cv2.imwrite(show, W)
    return H, o[ins], im.shape


if __name__ == "__main__":
    # rough marks read by eye
    P = {
        "front": (
            "djworx_akai-AMX-front.jpg",
            [
                [20.3, 226.5, 522, 641],
                [112.5, 226.5, 1470, 641],
                [20.3, 248.5, 482, 714],
                [112.5, 248.5, 1525, 714],
                [44.9, 172.6, 812 - 20, 498],
                [88.2 + 3.6, 166.5, 1217, 484],
                [43.8, 219, 775, 618],
                [89, 219, 1220, 620],
            ],
        ),
        "rear": (
            "djworx_akai-AMX-rear.jpg",
            [
                [18.1, 4.2, 1513, 606],
                [79.5, 4.2, 857, 608],
                [111, 4.2, 535, 607],
                [38.8, 4.2, 1297, 608],
                [16.3, 16.7, 1505, 565],
                [116.4, 16.4, 510, 567],
                [66.2, 14.2, 1005, 576],
                [47.7, 125.3, 1130, 335],
                [84.8, 125.3, 878, 335],
            ],
        ),
        "angle": (
            "djworx_akai-AMX-angle.jpg",
            [
                [18.1, 4.2, 648, 123],
                [79.5, 4.2, 918, 152],
                [111, 4.2, 1037, 165],
                [38.8, 4.2, 742, 133],
                [13.6, 244, 749, 1325],
                [117.6, 245, 1207, 1225],
                [43.8, 219, 893, 1166],
                [96.7, 219, 1067, 1134],
                [47.7, 125.3, 843, 690],
                [84.8, 125.3, 1003, 680],
            ],
        ),
        "flat": (
            "sera_akai-pro-amx-top-down-flat-xl.jpg",
            [
                [18.1, 4.2, 719, 147],
                [79.5, 4.2, 955, 148],
                [13.6, 244, 702, 1045],
                [117.6, 245, 1095, 1045],
                [43.8, 219, 826, 953],
                [96.7, 219, 977, 953],
            ],
        ),
        "test_b": (
            "bonedo_03_AKAI_AMX_Backpanel-2048x1205.jpg",
            [
                [18.1, 4.2, 1594 * 1.024, 845 * 1.024],
                [79.5, 4.2, 840 * 1.024, 843 * 1.024],
                [111, 4.2, 468 * 1.024, 840 * 1.024],
                [66.2, 14.2, 1009 * 1.024, 755 * 1.024],
                [47.7, 125.3, 1145 * 1.024, 58 * 1.024],
                [84.8, 125.3, 820 * 1.024, 60 * 1.024],
            ],
        ),
    }
    res = {}
    for k in sys.argv[1:] or P:
        H, o, sh = run(*P[k], show=plane.R + f"work/plan-{k}.png")
        res[k] = dict(H=H.tolist(), marks=o.round(3).tolist(), shape=sh)
        K = None
        # focal length with the middle of the picture as the principal point
        cx, cy = sh[1] / 2, sh[0] / 2
        T = np.array([[1, 0, -cx], [0, 1, -cy], [0, 0, 1.0]])
        h = T @ H
        h1, h2 = h[:, 0], h[:, 1]
        f1 = -(h1[0] * h2[0] + h1[1] * h2[1]) / (h1[2] * h2[2])
        f2 = (h2[0] ** 2 + h2[1] ** 2 - h1[0] ** 2 - h1[1] ** 2) / (h1[2] ** 2 - h2[2] ** 2)
        print(k, "f from orthogonality", np.sqrt(abs(f1)) * np.sign(f1), "from equal scale", np.sqrt(abs(f2)) * np.sign(f2))
    old = json.load(open(plane.R + "work/planes.json")) if len(sys.argv) > 1 else {}
    old.update(res)
    json.dump(old, open(plane.R + "work/planes.json", "w"))
