import json, sys, glob, numpy as np, cv2
from scipy.optimize import least_squares

R = "/home/user/raw/akai-midimix/"
d = json.load(open(R + "work/top.json"))
DOTS = sorted(
    {
        (round(q["x"], 2), round(q["y"], 2), round(q["w"], 2))
        for q in d["features"]
        if q["kind"] == "circle" and 0.9 < q["w"] < 1.6 and q["y"] < 105
    }
)
XY = np.array([(a, b) for a, b, _ in DOTS])


def g(p):
    return glob.glob(R + "photo/" + p + "*")[0]


PIC = dict(
    H1=(
        g("builder*_6f62b"),
        [
            ((19.1, 119.6), (273 + 312, 298 + 70)),
            ((219.9, 119.6), (971 + 312, 547 + 70)),
            ((219.9, 28.1), (1185 + 312, 230 + 70)),
            ((19.1, 136), (229 + 312, 344 + 70)),
            ((19.1, 28.1), (492 + 312, 83 + 70)),
        ],
    ),
    H2=(
        g("builder*_056b6"),
        [
            ((19.1, 119.6), (113 + 167, 204 + 89)),
            ((219.9, 119.6), (672 + 167, 202 + 89)),
            ((219.9, 28.1), (631 + 167, 47 + 89)),
            ((19.1, 136), (105 + 167, 237 + 89)),
            ((19.1, 28.1), (151 + 167, 57 + 89)),
        ],
    ),
    R1=(g("gear4music_preview_1_58b300"), None),
    M1=(
        g("marktplaats_d4a5"),
        [
            ((219.9, 28.1), (96, 210)),
            ((219.9, 60.3), (131, 143)),
            ((219.9, 92.4), (160, 90)),
            ((219.9, 119.6), (181, 50)),
            ((19.1, 28.1), (898, 170)),
            ((19.1, 60.3), (853, 106)),
            ((19.1, 92.4), (818, 56)),
            ((194.8, 28.1), (199, 207)),
        ],
    ),
    A1=(
        g("audiofanzine*6699541"),
        [
            ((19.1, 119.6), (288 * 2048 / 1500, 771 * 2048 / 1500)),
            ((119.5, 119.6), (976 * 2048 / 1500, 762 * 2048 / 1500)),
            ((19.1, 136), (283 * 2048 / 1500, 885 * 2048 / 1500)),
            ((119.5, 136), (992 * 2048 / 1500, 870 * 2048 / 1500)),
            ((44.2, 28.1), (460 * 2048 / 1500, 264 * 2048 / 1500)),
            ((19.1, 92.4), (293 * 2048 / 1500, 610 * 2048 / 1500)),
        ],
    ),
)


def blobs(im, s):
    L = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (s * 2 + 1, s * 2 + 1))
    T = L - cv2.morphologyEx(L, cv2.MORPH_OPEN, k)
    B = (T > max(18, np.percentile(T, 97) * 0.6)).astype(np.uint8)
    n, lab, st, c = cv2.connectedComponentsWithStats(B)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a <= (2 * s) ** 2 and w <= 2 * s and h <= 2 * s:
            x0, y0 = max(0, x - 2), max(0, y - 2)
            t = T[y0 : y + h + 2, x0 : x + w + 2]
            yy, xx = np.mgrid[y0 : y0 + t.shape[0], x0 : x0 + t.shape[1]]
            t = np.clip(t - 4, 0, None)
            out.append(((t * xx).sum() / t.sum(), (t * yy).sum() / t.sum()))
    return np.array(out)


def H(src, dst):
    return cv2.findHomography(np.float64(src), np.float64(dst), 0)[0]


def ap(M, p):
    q = np.c_[p, np.ones(len(p))] @ M.T
    return q[:, :2] / q[:, 2:]


if __name__ == "__main__":
    res = {}
    for k, (f, c) in PIC.items():
        if not c:
            continue
        im = cv2.imread(f)
        s = {"H1": 6, "H2": 3, "M1": 4, "A1": 8}[k]
        b = blobs(im, s)
        M = H([a for a, _ in c], [a for _, a in c])
        print(k, len(b), im.shape)
        for it, tol in enumerate((14, 10, 7, 5, 3, 2.5, 2, 2, 2, 2)):
            tol *= {"H1": 1, "H2": 0.6, "M1": 0.9, "A1": 2}[k]
            p = ap(M, XY)
            D = np.linalg.norm(p[:, None] - b[None], axis=2)
            j = D.argmin(1)
            i2 = D.argmin(0)
            ok = [(a, j[a]) for a in range(len(p)) if D[a, j[a]] < tol and i2[j[a]] == a]
            if len(ok) < 8:
                print("few", len(ok))
                break
            S = np.array([XY[a] for a, _ in ok])
            T = b[[q for _, q in ok]]
            M, _ = cv2.findHomography(S, T, cv2.RANSAC, tol * 0.7)
        e = np.linalg.norm(ap(M, S) - T, axis=1)
        print(" matched", len(ok), "px rms %.3f max %.2f" % ((e**2).mean() ** 0.5, e.max()))
        res[k] = dict(file=f, M=M.tolist(), xy=S.tolist(), px=T.tolist())
    json.dump(res, open(R + "work/dots.json", "w"))
