import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from lines3d import *
from cams import CAMS

for c, xo, xi in (("R", 305.77, 302.95), ("L", -0.28, 2.8)):
    im = load(CAMS[c][0])
    for f in ("cam_", "camf_"):
        d = np.load(f + c + ".npz")
        q, sh = d["q"], d["sh"]
        print(c, f)
        for k, a, b, ch in (
            ("cheek bot", (xo, 20, -19.3), (xo, 60, -19.3), 0),
            ("cheek bot", (xo, 20, -19.3), (xo, 60, -19.3), 1),
            ("cheek top", (xo, 20, 1.5), (xo, 60, 1.5), 1),
            ("inner", (xi, 20, 1), (xi, 60, 1), 1),
            ("cover rear", (60, 2.25, -1), (285, 2.25, -1), None),
            ("cover front", (30, 79.75, -19), (280, 79.75, -19), None),
            ("cheek front x", (xo, 81, -6), (xo, 81, -14), 1),
            ("cheek rear", (xo, 1.1, -6), (xo, 1.1, -14), 1),
            ("cheekfrontinner", (xi, 81, -6), (xi, 81, -14), 1),
        ):
            pk, nn = off(im, q, sh, a, b, ch=ch, srch=8)
            sy, sz = sens(q, sh, a, b, (0, 1, 0), nn), sens(q, sh, a, b, (0, 0, 1), nn)
            sx = sens(q, sh, a, b, (1, 0, 0), nn)
            print("  %-16s ch%s px per mm x %.2f y %.2f z %.2f" % (k, ch, sx, sy, sz), [p for p in pk if abs(p[1]) > 12])
