import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
import hero
from hero import *

for i, (x, y) in enumerate([(a, b) for b in (13.6, 48.2) for a in (188.5, 217.6, 246.6, 275.6)]):
    TX["K%d" % (i + 1)] = (x - 1.9, y - 1.5, x + 1.9, y + 1.5)
CAMS = {
    "L": (
        "gearnews_akai-lpd8-angle.jpg",
        G["gearnews_akai-lpd8-angle.jpg"],
        ["AKAI", "LPD8", "PROG", "NOTE", "CC", "PROGRAM"] + ["K%d" % i for i in (1, 2, 3, 4, 5, 6, 7, 8)],
    ),
    "R": (
        "energyson_lpd8-mk2_1c7814.png",
        G["energyson_lpd8-mk2_1c7814.png"],
        ["AKAI", "LPD8", "PROG", "NOTE", "CC", "PROGRAM", "PAD1", "K1", "K2", "K3", "K4"],
    ),
}
k = 1200 / 1540
if __name__ == "__main__":
    for c, (n, g, nm) in CAMS.items():
        im = load(n)
        print(c, n)
        P, Q, H = marks(im, g, names=nm)
        q, sh = solve(P, Q, im.shape)
        e = project(q, sh, np.c_[P, np.zeros(len(P))]) - Q
        print(np.c_[P, e].round(2).tolist())
        q2, _ = solve(P, Q, im.shape, freepp=True)
        np.savez("cam_" + c + ".npz", q=q, sh=sh, P=P, Q=Q)
        np.savez("camf_" + c + ".npz", q=q2, sh=sh)
