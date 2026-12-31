"""Correct the small stretch between the two axes of a vec.py drawing: every circle must be round.
fix.py <raw.json> <out.json> top  <y_raw that becomes 0>
fix.py <raw.json> <out.json> elev <z_raw that becomes 0>"""

import json, sys
import numpy as np

src, out, kind, zero = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
d = json.load(open(src))
C = [f for f in d["features"] if f["kind"] in ("circle", "ellipse") and f["w"] > 5 and abs(f["w"] / f["h"] - 1) < 0.02]
r = np.array([f["w"] / f["h"] for f in C])
k = float(np.median(r))
print(f"{len(C)} circles, w/h median {k:.5f}, spread {r.std():.5f}, min {r.min():.4f} max {r.max():.4f}")
Y = lambda v: round((v - zero) * k, 3)
for f in d["features"]:
    f["y"], f["y0"], f["y1"] = Y(f["y"]), Y(f["y0"]), Y(f["y1"])
    f["h"] = round(f["h"] * k, 3)
    if "dia" in f:
        f["dia"] = round((f["w"] + f["h"]) / 2, 3)
    if "pts" in f:
        f["pts"] = [[p[0], round((p[1] - zero) * k, 2)] for p in f["pts"]]
for t in d["text"]:
    t["y"] = Y(t["y"])
d["aniso"] = dict(factor=k, zero=zero, circles=len(C))
d["body_mm"][1] = round(d["body_mm"][1] * k, 2)
json.dump(d, open(out, "w"))
print(out, "body", d["body_mm"])
