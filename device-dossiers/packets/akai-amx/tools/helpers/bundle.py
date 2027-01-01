"""all maker pictures together: cameras + heights over the top face. marks read by eye on enlarged pictures. saves work/bundle.json"""

import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
import json, cv2, numpy as np
from cams import *

XL, XR = 22.4, 110.55
YG, YT, YM, YB, YF = 37.65, 60.7, 83.7, 106.8, 131.8
# name: x, y, height variable
P3 = {
    "bro": (66.45, 27.6, "browse"),
    "gL": (XL, YG, "gain"),
    "gR": (110.45, YG, "gain"),
    "tL": (XL, YT, "eq"),
    "tR": (XR, YT, "eq"),
    "mL": (XL, YM, "eq"),
    "mR": (XR, YM, "eq"),
    "bL": (XL, YB, "eq"),
    "bR": (XR, YB, "eq"),
    "fL": (XL, YF, "filter"),
    "fR": (XR, YF, "filter"),
    "cm": (51.5, 134.9, "cue"),
    "cg": (81.5, 134.9, "cue"),
    "ma": (66.5, 159.5, "cue"),
    "rca1": (118.1, -6.9, "rca"),
    "rca2": (103.1, -6.9, "rca"),
    "rca3": (88.05, -6.9, "rca"),
    "rca4": (73.05, -6.9, "rca"),
    "rca5": (47.0, -6.9, "rca"),
    "rca6": (31.95, -6.9, "rca"),
}
MK = {
    "rear": {
        "gR": (596, 353),
        "gL": (1415, 352),
        "bro": (1004, 354),
        "tR": (628, 302),
        "tL": (1376, 302),
        "mR": (657, 266),
        "mL": (1348, 266),
        "fR": (700, 217),
        "fL": (1292, 217),
        "rca1": (435, 737),
        "rca2": (597, 737),
        "rca3": (767, 737),
        "rca4": (929, 737),
        "rca5": (1218, 737),
        "rca6": (1384, 737),
    },
    "front": {"fL": (671, 305), "fR": (1329, 305), "cm": (888, 303), "cg": (1114, 303), "ma": (1001, 335)},
    "angle": {
        "bro": (910, 209),
        "gL": (705, 236),
        "gR": (1089, 267),
        "tL": (721, 348),
        "tR": (1108, 367),
        "mL": (732, 461),
        "mR": (1121, 468),
        "bL": (745, 578),
        "bR": (1138, 576),
        "fL": (756, 709),
        "fR": (1150, 690),
        "cm": (897, 718),
        "cg": (1032, 703),
        "ma": (982, 840),
    },
    "flat": {
        "bro": (902, 209),
        "gL": (728, 250),
        "gR": (1077, 250),
        "tL": (728, 340),
        "tR": (1079, 340),
        "mL": (728, 427),
        "mR": (1079, 427),
        "bL": (727, 519),
        "bR": (1079, 519),
        "fL": (728, 617),
        "fR": (1079, 617),
    },
}
# edges: one coordinate only. (x, y, height name or number, picture, axis, px, sigma)
ED = [("rear", 60, 2.05, 0.0, 1, 617, 1.0), ("front", 60, 249.9, 0.0, 1, 720, 1.5)]
HV = ["browse", "gain", "eq", "filter", "cue", "rca"]
H0 = dict(browse=19, gain=17, eq=17.5, filter=16, cue=14, rca=-9)
NM = ["rear", "front", "angle", "flat"]


def cost(v, D, full=False):
    h = dict(zip(HV, v[: len(HV)]))
    o = []
    rep = {}
    for i, n in enumerate(NM):
        p = v[len(HV) + 10 * i : len(HV) + 10 * i + 10]
        sh = D[n]["shape"]
        m = np.array(D[n]["marks"])
        r = proj(p, np.c_[m[:, :2], np.zeros(len(m))]) - m[:, 2:4]
        o.append(r.ravel() / 0.6)
        rep[n, "labels"] = np.hypot(*r.T)
        X = np.array([[P3[k][0], P3[k][1], -h[P3[k][2]]] for k in MK[n]])
        q = np.array([MK[n][k] for k in MK[n]], float)
        r = proj(p, X) - q
        o.append(r.ravel() / 1.5)
        rep[n, "marks"] = dict(zip(MK[n], r.round(1).tolist()))
        for e in ED:
            if e[0] == n:
                r = proj(p, np.array([[e[1], e[2], -e[3]]]))[0, e[4]] - e[5]
                o.append([r / e[6]])
                rep[n, "edge%s" % (e[2:4],)] = round(float(r), 2)
        o.append([(p[8] - sh[1] / 2) / 60, (p[9] - sh[0] / 2) / 150, p[7] / 0.03])
    return rep if full else np.concatenate(o)


if __name__ == "__main__":
    J = json.load(open(R + "work/planes.json"))
    D = {}
    for n in NM:
        D[n] = dict(
            shape=J[n]["shape"],
            marks=[
                m
                for m in J[n]["marks"]
                if m[1] < 205
                and not (n == "angle" and abs(m[0] - 59.9) < 1 and m[1] < 5)
                and not (n == "flat" and abs(m[0] - 66.6) < 1 and 13 < m[1] < 15)
            ],
        )
    v = np.r_[
        [H0[k] for k in HV],
        np.concatenate([start(np.array(J[n]["H"]), J[n]["shape"], f) for n, f in zip(NM, (2050, 2110, 2800, 9000))]),
    ]
    for k in range(3):
        s = least_squares(lambda v: cost(v, D), v, loss="soft_l1", x_scale="jac", max_nfev=2000)
        v = s.x
    J_ = s.jac
    C = np.linalg.pinv(J_.T @ J_)
    print({k: (round(float(a), 2), round(float(np.sqrt(C[i, i])), 2)) for i, (k, a) in enumerate(zip(HV, v))})
    rep = cost(v, D, True)
    for i, n in enumerate(NM):
        p = v[len(HV) + 10 * i :][:10]
        print(
            n,
            "f %.0f pp %.0f %.0f k1 %.3f" % (p[0], p[8], p[9], p[7]),
            "eye",
            (-cv2.Rodrigues(p[1:4])[0].T @ p[4:7]).round(0),
            "labels rms %.2f" % np.sqrt((rep[n, "labels"] ** 2).mean()),
        )
        for k in rep:
            if k[0] == n and k[1] != "labels":
                print("  ", k[1], rep[k])
    json.dump(
        dict(h=dict(zip(HV, v.tolist())), cams={n: v[len(HV) + 10 * i :][:10].tolist() for i, n in enumerate(NM)}),
        open(R + "work/bundle.json", "w"),
    )
