"""undercam2.py: the same camera, held by whole edges as well: joint line and crease of the slanted front edge, read in every tenth column to a fraction of a pixel"""

import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np, cv2
from scipy.optimize import least_squares
from under import im, r, g, b
import undercam as U
from undercam import proj, back, wy

sm = cv2.GaussianBlur(im.astype("float32"), (0, 0), 0.8)
# joint: red above, black below, near the front wall
joint = []
for u in range(60, 1070, 10):
    c = sm[770:815, u, 0] - sm[770:815, u, 1]
    k = np.argmin(np.diff(c))
    hi, lo = c[max(k - 5, 0)], c[min(k + 5, len(c) - 1)]
    h = (hi + lo) / 2
    j = next(i for i in range(max(k - 6, 0), len(c) - 1) if c[i] >= h > c[i + 1])
    joint.append((u, 770 + j + (c[j] - h) / (c[j] - c[j + 1])))
joint = np.array(joint)
# crease: a thin light line between the flat underside and the slanted edge (largest change of green)
crease = []
for u in range(90, 1050, 10):
    lo = int(760.7 + (u - 56.4) / 1015 * 9.7) - 7
    c = sm[lo : lo + 14, u, 1] + sm[lo : lo + 14, u, 2]
    k = int(np.argmax(np.diff(c)))
    crease.append((u, lo + k + 0.5))
crease = np.array(crease)


def line(q, y, z, U0):
    X = np.c_[np.linspace(-20, 336, 60), np.full(60, y), np.full(60, z)]
    p = proj(q, X)
    o = np.argsort(p[:, 0])
    return np.interp(U0, p[o, 0], p[o, 1])


ends = [(0, 7.5), (316, 7.5)]
P3 = np.array([k[0] for k in U.known[:7]])
P2 = np.array([k[1] for k in U.known[:7]])
FE = {k: v for k, v in U.feet.items()}
FP = np.array([tuple(map(float, k.split(","))) + (3.76,) for k in FE])
FQ = np.array(list(FE.values()))


def res(q):
    cam, yf = q[:7], q[7]
    X = FP.copy()
    X[2:, 1] = yf
    a = (proj(cam, P3) - P2).ravel() * 0.7
    f = (proj(cam, X) - FQ).ravel()
    j = (line(cam, 165.9, 10.2, joint[:, 0]) - joint[:, 1]) * 0.35
    c = (line(cam, q[8], 3.76, crease[:, 0]) - crease[:, 1]) * 0.35
    return np.r_[a, f, j, c, (q[8] - 161.6) * 1.0]


if __name__ == "__main__":
    q0 = np.r_[np.load("/home/user/raw/akai-fire/work/undercam.npy"), 141.0, 161.6]
    s = least_squares(res, q0, loss="soft_l1", f_scale=0.7, x_scale=np.r_[0.01, 0.01, 0.01, 5, 5, 20, 60, 1, 1])
    q = s.x
    e = res(q)
    c = -cv2.Rodrigues(q[:3])[0].T @ q[3:6]
    print("f %.0f, camera x %.0f y %.0f z %.0f; front feet y %.2f, crease y %.2f" % (q[6], c[0], -c[1], c[2], q[7], q[8]))
    print(
        "letters",
        np.round(np.hypot(*(proj(q[:7], P3) - P2).T), 2),
        "feet",
        np.round(e[14:22], 2),
        "joint line rms %.2f crease rms %.2f px"
        % (np.sqrt(np.mean((e[22 : 22 + len(joint)] / 0.35) ** 2)), np.sqrt(np.mean((e[22 + len(joint) : -1] / 0.35) ** 2))),
    )
    np.save("/home/user/raw/akai-fire/work/undercam2.npy", q[:7])
    Q = q[:7]
    W = dict(
        rear=[(127.35, 371.31), (441.59, 373.98), (685.58, 376.4), (978.29, 378.95)],
        inner_rear=[(333.69, 452.86), (795.03, 457.29)],
        ends=[(94.59, 569.21), (1034.5, 580.64)],
        inner_front=[(311.85, 684.17), (808.83, 689.63)],
        front=[(63.32, 752.61), (393.11, 754.02), (695.03, 757.3), (1059.56, 763.33)],
    )
    for k, L in W.items():
        print(k, [tuple(np.round(back(Q, u, 3.76), 2)) for u in L])
    print("feet", {k: tuple(np.round(back(Q, u, 3.76), 2)) for k, u in FE.items()})
    print(
        "corners rear",
        np.round(back(Q, (111.4, 362.1), 3.76), 2),
        np.round(back(Q, (1025.7, 370.4), 3.76), 2),
        "at z 8:",
        np.round(back(Q, (111.4, 362.1), 8), 2),
        np.round(back(Q, (1025.7, 370.4), 8), 2),
    )
    lab = dict(
        barcode=[(807, 212), (1185, 217), (1185, 282), (806, 277)],
        caution=[(779, 288), (1190, 292), (1191, 518), (767, 513)],
        small=[(765, 520), (934, 522), (935, 559), (763, 557)],
    )
    for k, L in lab.items():
        print(k, [tuple(np.round(back(Q, (20 + a / 1.8, 330 + b / 1.8), 3.76), 2)) for a, b in L])
