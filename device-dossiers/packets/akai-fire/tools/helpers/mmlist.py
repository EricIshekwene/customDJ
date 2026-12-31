"""mmlist.py x0,y0,x1,y1 [min size]: the middle lines of p.4 inside a box, in mm from the rear left corner (middle line of the body outline = 0, 316 wide)"""

import json, sys, numpy as np

S = json.load(open("/home/user/raw/akai-fire/work/top-fast.json"))
X0, Y0, KX, KY = 43.664, 97.0115, 316 / (365.9605 - 43.664), 316 / (365.9605 - 43.664) * 1.00052
mx = lambda v: (v - X0) * KX
my = lambda v: (v - Y0) * KY


def conv(s):
    b = s["box"]
    r = dict(kind=s["kind"], path=s["path"], fill=s["fill"], kinds=s["kinds"], box=[mx(b[0]), my(b[1]), mx(b[2]), my(b[3])])
    w = 0.128
    if s["kind"] == "h":
        r.update(at=my(s["at"]), a=mx(s["a"] + w), b=mx(s["b"] - w))
    if s["kind"] == "v":
        r.update(at=mx(s["at"]), a=my(s["a"] + w), b=my(s["b"] - w))
    if s["kind"] == "bent":
        r["mid"] = [[mx(p[0]), my(p[1])] for p in s["mid"]]
    if s["kind"] == "area":
        r["pts"] = [[mx(p[0]), my(p[1])] for p in s["pts"]]
    return r


ALL = [conv(s) for s in S]


def inside(x0, y0, x1, y1):
    return [r for r in ALL if r["box"][0] >= x0 and r["box"][1] >= y0 and r["box"][2] <= x1 and r["box"][3] <= y1]


if __name__ == "__main__":
    x0, y0, x1, y1 = map(float, sys.argv[1].split(","))
    mn = float(sys.argv[2]) if len(sys.argv) > 2 else 0
    for r in inside(x0, y0, x1, y1):
        b = r["box"]
        size = max(b[2] - b[0], b[3] - b[1])
        if size < mn:
            continue
        if r["kind"] == "h":
            print("h  y %.3f  x %.3f..%.3f  len %.3f" % (r["at"], r["a"], r["b"], r["b"] - r["a"]), r["path"])
        elif r["kind"] == "v":
            print("v  x %.3f  y %.3f..%.3f  len %.3f" % (r["at"], r["a"], r["b"], r["b"] - r["a"]), r["path"])
        elif r["kind"] == "bent":
            m = r["mid"]
            print(
                "b  from %.3f,%.3f  mid %.3f,%.3f  to %.3f,%.3f" % (*m[0], *m[len(m) // 2], *m[-1]),
                r["path"],
                "".join(r["kinds"]) if isinstance(r["kinds"], list) else r["kinds"][:16],
            )
        else:
            print("a  box", " ".join("%.3f" % v for v in b), "n", len(r["pts"]), r["kinds"][:16], r["fill"], r["path"])
