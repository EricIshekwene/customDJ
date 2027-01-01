"""camera of the photo from below (bonedo_04), then feet, wells and labels on the flat underside (h -27 under the top face)"""

import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
from cams import *
from scipy.optimize import least_squares

RC = [(118.1, 872.5, 141.5), (103.1, 937, 144), (88.05, 1001, 145), (73.05, 1064, 145.5), (47, 1174, 147.5), (31.95, 1237, 148)]
PT = [((x, -6.9, 8.4), (u, v)) for x, u, v in RC]
# lines: point (x,y,z) known, one pixel coordinate read
LN = [
    ((66.5, 8.1, 27.0), 1, 230.5),
    ((66.5, 243.9, 27.0), 1, 1032),
    ((66.5, 252, 20.6), 1, 1038),
    ((133, 60, 20.6), 0, 811.5),
    ((133, 220, 20.6), 0, 819),
    ((0, 60, 20.6), 0, 1364),
    ((0, 220, 20.6), 0, 1318),
    ((66.5, 0, 20.0), 1, 186),
]


def e(p):
    r = [(proj(p, np.array([a], float))[0] - b) / 1.0 for a, b in PT]
    r += [[(proj(p, np.array([a], float))[0, k] - c) / 2] for a, k, c in LN]
    return np.r_[np.concatenate(r), (p[8] - 1024) / 60, (p[9] - 602) / 60, p[7] / 0.05, np.log(abs(p[0]) / 3000) * 1.5]


PT += [
    ((116.4, 17.0, 29.9), (881, 266)),
    ((16.6, 17.0, 29.9), (1302, 272)),
    ((116.4, 235.2, 29.9), (883, 1006)),
    ((16.6, 235.2, 29.9), (1253, 1002)),
]
best = None
for rx in (0, 0.3, -0.3):
    # seen from below: x runs to the left, y down, the desk side toward the camera
    Rm = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, -1.0]]) @ cv2.Rodrigues(np.array([rx, 0, 0.0]))[0]
    rv = cv2.Rodrigues(Rm)[0].ravel()
    t = np.array([20, -10, 900.0]) - Rm @ np.array([66.5, 126, 0])
    s = least_squares(e, np.r_[3000, rv, t, 0, 1024, 602], x_scale="jac", loss="soft_l1", max_nfev=4000)
    if best is None or s.cost < best.cost:
        best = s
p = best.x
print("cost", best.cost, p.round(3))
print("rca", [(proj(p, np.array([a], float))[0] - b).round(1).tolist() for a, b in PT])
print("lines", [round(proj(p, np.array([a], float))[0, k] - c, 1) for a, k, c in LN])


def on(u, v, h=27.0):
    return least_squares(lambda t: (proj(p, np.array([[t[0], t[1], h]])) - [u, v]).ravel(), [66, 126]).x.round(2).tolist()


for i, q in enumerate([(881, 266), (1302, 272), (883, 1006), (1253, 1002)]):
    print("foot", i, on(*q, h=29.9))
print("foot dia sole", on(855, 266, 29.0), on(907, 266, 29.0), "seat ring", on(852, 266), on(911, 266))
for q in [(1025, 288), (1156, 289), (949, 612), (1211, 613), (968, 967), (1172, 965)]:
    print("well", on(*q))
print("well dia", on(1006.5, 290), on(1044, 290))
for q in [(942, 525), (1228, 528), (1226, 580), (941, 579), (928, 651), (1228, 650), (1221, 814), (928, 816)]:
    print("label", on(*q))
json.dump(p.tolist(), open(R + "work/cam-under.json", "w"))
sys.path.insert(0, R + "tools")
import hts

print(
    "well depth: px of the floor edge front right for depth 0..3",
    [[hts.proj(np.array(hts.B["front"]), np.array([[121.1, 216.5, d]]))[0].round(1).tolist()] for d in (0, 1, 1.5, 2, 3)],
)
