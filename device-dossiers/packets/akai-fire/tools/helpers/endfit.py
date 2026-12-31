"""endfit.py: camera of the straight end picture from what the two drawings fix (case end, knob 1 and SELECT knob), then heights of everything else"""

import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np
from scipy.optimize import least_squares
from endon import top, bot, left, right, dark, first

Z = np.array(
    [
        27.018,
        28.842,
        29.145,
        29.61,
        30.08,
        30.57,
        31.22,
        31.89,
        32.58,
        33.39,
        34.2,
        35.02,
        36.09,
        37.17,
        38.26,
        39.39,
        40.52,
        41.65,
        41.94,
        43.02,
    ]
)
RR = np.array(
    [9.0, 8.937, 8.85, 8.55, 8.27, 8.02, 7.75, 7.53, 7.34, 7.13, 6.95, 6.79, 6.61, 6.46, 6.33, 6.23, 6.15, 6.07, 5.93, 5.06]
)
rad = lambda z: np.interp(z, Z, RR)


def wall(z):
    return np.where(z > 10.307, (z - 10.307) * 0.254 / 14.545, 0)  # upper half leans inward


def model(p, x):
    S0, D, uc, vc, yc, zc = p
    return S0 * D / (D + 316 - x)


rows_case = np.arange(583, 672, 3)
rows_k5 = np.arange(482, 556, 2)
rows_k1 = np.arange(492, 548, 2)


def res(p):
    S0, D, uc, vc, yc, zc = p
    r = []
    S = model(p, 314.0)
    for v in rows_case:
        z = zc + (vc - v) / S
        r += [uc - S * (166 - wall(z) - yc) - left[v], uc - S * (0 + wall(z) - yc) - right[v]]
    S = model(p, 253.6)
    for v in rows_k5:
        z = zc + (vc - v) / S
        r.append(uc - S * (27 - rad(z) - yc) - right[v])
    r.append(3 * (vc - S * (43.029 - zc) - np.nanmin(top[915:960])))
    S = model(p, 41.6)
    for v in rows_k1:
        z = zc + (vc - v) / S
        r.append(uc - S * (27 + rad(z) - yc) - left[v])
    # joint: black above, red below at the near end
    r.append(3 * (vc - model(p, 316.0) * (26.818 - zc) - np.nanmedian(top[1010:1120])))
    return np.array(r)


p = np.array([6.6, 1500.0, 600, 600, 83, 20])
s = least_squares(res, p, loss="soft_l1", f_scale=0.5)
p = s.x
if __name__ == "__main__":
    print("scale at the end %.4f px/mm, distance %.0f mm, axis at u %.1f v %.1f = y %.1f z %.1f" % tuple(p))
    e = res(p)
    print("rest: median %.2f px, 90 %% %.2f px, max %.2f" % (np.median(abs(e)), np.quantile(abs(e), 0.9), abs(e).max()))
    n = len(rows_case) * 2
    print("case", np.round(e[:n:6], 2))
    print("k5", np.round(e[n : n + len(rows_k5)][::4], 2), "top", e[n + len(rows_k5)] / 3)
    print("k1", np.round(e[n + len(rows_k5) + 1 : -1][::4], 2), "face", e[-1] / 3)
