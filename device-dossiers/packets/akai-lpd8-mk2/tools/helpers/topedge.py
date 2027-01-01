import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from edges import *
from hero import A

n = "builder_assets_47c5d023e7b3451a86ac03602c65dce8_7e8f18773e7d44a9ab06e00f923a76fa.jpg"
B = np.linalg.inv(A[:, :2])
mm = lambda u, v: (B @ (np.array([u, v]) - 0.5 + 0 - A[:, 2])).round(2)
for c in (128, 130, 1865, 1867):
    print("cheek col", c, [(mm(c, p)[1], g) for p, g in edge(n, "y", c, 385, 415) + edge(n, "y", c, 840, 870)])
for c in (300, 800, 1300, 1700):
    print(
        "cover col", c, [(mm(c, p)[1], g) for p, g in edge(n, "y", c, 392, 425, w=15, k=2) + edge(n, "y", c, 825, 862, w=15, k=2)]
    )
for r in (500, 620, 800):
    print("row", r, [(mm(p, r)[0], g) for p, g in edge(n, "x", r, 110, 150, k=4) + edge(n, "x", r, 1845, 1880, k=4)])
for nm, r in (("pad5", 525), ("pad1", 725)):
    print(nm, [(mm(p, r)[0], g) for p, g in edge(n, "x", r, 365, 1140, w=20, k=4)])
for c in (455, 650, 850, 1050):
    print(
        "pad col", c, [(mm(c, p)[1], g) for p, g in edge(n, "y", c, 438, 615, w=20, k=4) + edge(n, "y", c, 638, 815, w=20, k=4)]
    )
for c in (201, 287):
    print("key col", c, [(mm(c, p)[1], g) for p, g in edge(n, "y", c, 645, 805, w=6, k=4)])
for r in (680, 768):
    print("key row", r, [(mm(p, r)[0], g) for p, g in edge(n, "x", r, 160, 325, w=6, k=4)])
