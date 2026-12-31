"""frontprint.py: boxes of the lettering on the front wall, from two straight front pictures"""

import sys

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
import numpy as np, cv2
from facefit import Fit


def boxes(F, p, y=166.0, mn=3):
    a = F.uv(p, 2, y, 25.5)
    b = F.uv(p, 314, y, 11.2)
    x0, x1 = sorted((int(a[0]), int(b[0])))
    y0, y1 = int(a[1]), int(b[1])
    g = F.im[y0:y1, x0:x1].min(2)
    bg = np.median(g)
    m = (g > bg + 70).astype("uint8")
    n, lab, st, c = cv2.connectedComponentsWithStats(m, connectivity=8)
    out = []
    for i in range(1, n):
        x, yy, w, h, ar = st[i]
        if ar < mn:
            continue
        P = F.xz(p, x0 + x - 0.5, y0 + yy - 0.5, y)
        Q = F.xz(p, x0 + x + w - 0.5, y0 + yy + h - 0.5, y)
        out.append((round(min(P[0], Q[0]), 2), round(max(P[0], Q[0]), 2), round(Q[1], 2), round(P[1], 2), int(ar)))
    return sorted(out)


if __name__ == "__main__":
    R = "/home/user/raw/akai-fire/photo/"
    for f, j, crop in (
        ("sonovente_69853_3.jpg", 637, None),
        ("co_akai-fire-front.jpg", 418, None),
        ("pcdn_akai-fire-front-rear.jpg", 172, (0, 0, 1500, 250)),
        ("djworx_x", 0, None),
    ):
        if "djworx_x" in f:
            continue
        try:
            F = Fit(R + f, 1, crop=crop)
            p = F.solve(j)
            print(f, "scale %.3f dist %.0f rest %.2f/%.2f px face %.1f joint %.1f" % (p[0], p[1], *F.rest, F.face, F.joint))
            for b in boxes(F, p):
                print("  x %.2f..%.2f  z %.2f..%.2f  (%d px)" % b)
        except Exception as e:
            print(f, "failed", repr(e)[:200])
