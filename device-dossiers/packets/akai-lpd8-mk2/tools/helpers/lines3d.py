import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from hero import *
from scipy.ndimage import map_coordinates, gaussian_filter1d


def off(im, q, sh, a, b, srch=12, n=60, ch=None, pol=0, wt=None):
    "signed offset px of the strongest edge from the projected 3D line a-b, along the normal (left of the direction a->b = +)"
    a, b = np.array(a, float), np.array(b, float)
    T = np.linspace(0, 1, n)[:, None]
    P = project(q, sh, a + (b - a) * T)
    d = P[-1] - P[0]
    d /= np.hypot(*d)
    nn = np.array([d[1], -d[0]])
    s = np.arange(-srch, srch + 0.01, 0.25)
    g = im.astype(float).mean(2) if ch is None else im[:, :, ch].astype(float)
    pr = np.array([map_coordinates(g, [P[i, 1] + s * nn[1], P[i, 0] + s * nn[0]], order=1) for i in range(n)])
    m = np.median(pr, 0)
    gr = gaussian_filter1d(m, 2, order=1) * 4
    pk = [
        (round(float(s[i]), 2), round(float(gr[i]), 1))
        for i in range(1, len(s) - 1)
        if abs(gr[i]) >= abs(gr[i - 1]) and abs(gr[i]) > abs(gr[i + 1]) and abs(gr[i]) > 5
    ]
    return pk, nn


def sens(q, sh, a, b, dv, nn):
    m = (np.array(a, float) + np.array(b, float)) / 2
    p0 = project(q, sh, m)[0]
    p1 = project(q, sh, m + np.array(dv, float))[0]
    return float((p1 - p0) @ nn)


if __name__ == "__main__":
    for n, xo in (("energyson_lpd8-mk2_1c7814.png", 306), ("gearnews_akai-lpd8-angle.jpg", 0)):
        im = load(n)
        d = np.load(R + "work/h_" + n[:8] + n[-8:-4] + ".npz")
        q, sh = d["q"], d["sh"]
        print(n)
        xi = 302.95 if xo else 3.05
        xc = xo - 0.0
        L = {
            "cheek bottom outer z=-20": ((xc, 15, -20), (xc, 65, -20), (0, 0, 1)),
            "cheek top outer z=1": ((xc, 15, 1), (xc, 65, 1), (0, 0, 1)),
            "cheek inner top (x)": ((xi, 15, 1), (xi, 65, 1), (1, 0, 0)),
            "cover rear y=2.25 z=-1": ((60, 2.25, -1), (290, 2.25, -1), (0, 1, 0)),
            "cover front y=79.75 z=-19": ((20, 79.75, -19), (290, 79.75, -19), (0, 0, 1)),
            "cover front as y": ((20, 79.75, -19), (290, 79.75, -19), (0, 1, 0)),
            "front bend y=77.5 z=0": ((20, 77.5, 0), (290, 77.5, 0), (0, 1, 0)),
        }
        for k, (a, b, dv) in L.items():
            for ch in ((None,) if "cover" in k or "bend" in k else (0, 2)):
                pk, nn = off(im, q, sh, a, b, ch=ch)
                s = sens(q, sh, a, b, dv, nn)
                print("  ", k, "ch", ch, "px/mm", round(s, 2), [(round(p / s, 2), g) for p, g in pk])
