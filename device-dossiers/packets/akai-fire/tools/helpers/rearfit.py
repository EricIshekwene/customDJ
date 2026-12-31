"""rearfit.py: scale of the rear drawing (p.5) from the pieces that both drawings show"""

import json, numpy as np

S = [r for r in json.load(open("/home/user/raw/akai-fire/work/rear-raw.json")) if r["type"] == "s"]


def bb(r):
    P = np.array(r["pts"])
    return P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()


B = np.array([bb(r) for r in S])
# knob tops: level lines at 289.576
for y0, tol, name in (
    (289.576, 0.02, "knob top"),
    (305.967, 0.03, "knob foot"),
    (304.328, 0.02, "pad top"),
    (305.88, 0.02, "pad edge"),
):
    k = [
        (round(b[0], 3), round(b[2], 3), round((b[0] + b[2]) / 2, 3), round(b[2] - b[0], 3))
        for b in B
        if abs(b[1] - y0) < tol and abs(b[3] - y0) < tol and b[2] - b[0] > 2
    ]
    print(name, len(k))
    print(sorted(k))
