"""rearmm.py x0,z0,x1,z1 [min size] : the rear drawing (p.5, true pen strokes) in mm: x as in the top view (mirrored back), z above the desk
scale from the pads: columns 2 and 16 lie 240.801 mm apart in the top drawing and 246.517 pt apart here"""

import json, sys, numpy as np

K = 240.801 / (304.359 - 57.842)
FX = lambda X: 296.001 - (X - 57.842) * K
FZ = lambda Y: (333.626 - Y) * K
RAW = json.load(open("/home/user/raw/akai-fire/work/rear-raw.json"))
ALL = [
    dict(
        path=r["path"],
        type=r["type"],
        grey=r["grey"],
        kinds="".join(r["kinds"]) if isinstance(r["kinds"], list) else r["kinds"],
        pts=[[FX(a), FZ(b)] for a, b in r["pts"]],
    )
    for r in RAW
]
for r in ALL:
    P = np.array(r["pts"])
    r["box"] = [P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()]


def inside(x0, z0, x1, z1):
    return [r for r in ALL if r["box"][0] >= x0 and r["box"][1] >= z0 and r["box"][2] <= x1 and r["box"][3] <= z1]


if __name__ == "__main__":
    x0, z0, x1, z1 = map(float, sys.argv[1].split(","))
    mn = float(sys.argv[2]) if len(sys.argv) > 2 else 0
    print("mm per pt", K)
    for r in sorted(inside(x0, z0, x1, z1), key=lambda r: -r["box"][3]):
        b = r["box"]
        w, h = b[2] - b[0], b[3] - b[1]
        if max(w, h) < mn:
            continue
        P = r["pts"]
        print(
            "%s x %.3f..%.3f z %.3f..%.3f  w %.3f h %.3f  %s n%d  from %.2f,%.2f to %.2f,%.2f"
            % (r["type"], b[0], b[2], b[1], b[3], w, h, r["kinds"][:14], len(P), *P[0], *P[-1])
        )
