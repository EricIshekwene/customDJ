"""flatten.py <draw.json> <photo> <out.png> <W> <D> [--scale s] [--add dx,dy] [--ppmm 8] [--pad 6] [--lo x] [--hi x] [--skip ids] [--max 17] F12=u,v F40=u,v ...
Lays a straight photo flat on a line drawing: four or more marks by hand, then every small closed mark of the drawing is looked for. Prints how far the two differ
(a check of the drawing, too) and writes <out.png>, <out.png>.json and an overlay <out>-check.jpg. Marks on raised pieces shift away from the camera: leave them out.
"""

import sys, json, os, cv2, numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from match import match

a = sys.argv[1:]
o = {"--scale": "1", "--add": "0,0", "--ppmm": "8", "--pad": "6", "--lo": "-1e9", "--hi": "1e9", "--skip": "", "--max": "17"}
for k in list(o):
    if k in a:
        i = a.index(k)
        o[k] = a[i + 1]
        del a[i : i + 2]
draw, pic, out, W, D, *seeds = a
W, D = float(W), float(D)
F = json.load(open(draw))["features"]
F = F if isinstance(F, dict) else {f["id"]: f for f in F}
im = cv2.imread(pic)
add = np.array([float(v) for v in o["--add"].split(",")])
S = np.array([(F[s.split("=")[0]]["x"], F[s.split("=")[0]]["y"]) for s in seeds], float)
U = np.array([[float(v) for v in s.split("=")[1].split(",")] for s in seeds]) / float(o["--scale"]) + add
ap = lambda H, p: cv2.perspectiveTransform(np.float64(p).reshape(-1, 1, 2), H).reshape(-1, 2)
H = cv2.findHomography(S, U)[0]
print("by hand, off by px:", dict(zip([s.split("=")[0] for s in seeds], np.hypot(*(ap(H, S) - U).T).round(1).tolist())))
ppm = float(np.linalg.norm(U.max(0) - U.min(0)) / np.linalg.norm(S.max(0) - S.min(0)))
K, p = float(o["--ppmm"]), float(o["--pad"])
json.dump(dict(px_per_mm=ppm, pad_mm=0, source_px_per_mm=ppm), open("/tmp/flat-src.png.json", "w"))
cv2.imwrite("/tmp/flat-src.png", im)
skip = set(o["--skip"].split(","))
seen = set()
L = []
for i, f in F.items():
    key = (round(f["x"], 1), round(f["y"], 1), round(f["w"], 1), round(f["h"], 1))
    if (
        i in skip
        or key in seen
        or not (
            f.get("pts")
            and f.get("closed")
            and 1.2 < max(f["w"], f["h"]) < float(o["--max"])
            and min(f["w"], f["h"]) > 0.3
            and float(o["--lo"]) < f["x"] < float(o["--hi"])
            and 0 < f["y"] < D
        )
    ):
        continue
    seen.add(key)
    L.append(f)
for it, reach in enumerate((2.0, 1.0)):
    r = match(
        "/tmp/flat-src.png", [dict(id=f["id"], polys=[(ap(H, f["pts"]) / ppm).tolist()]) for f in L], search=reach, scales=(1.0,)
    )
    k = [f for f in L if r.get(f["id"]) and r[f["id"]]["score"] > 0.7]
    A = np.float64([(f["x"], f["y"]) for f in k])
    B = ap(H, A) + ppm * np.float64([(r[f["id"]]["dx"], r[f["id"]]["dy"]) for f in k])
    H, m = cv2.findHomography(A, B, cv2.RANSAC, 0.4 * ppm)
    m = m.ravel() > 0
    e = (B - ap(H, A)) / ppm
    print(
        f"looked for {len(L)}, found {len(k)}, agree {m.sum()}, off by {np.abs(e[m]).mean(0).round(3)} mm, x {A[m][:,0].min():.0f}..{A[m][:,0].max():.0f} y {A[m][:,1].min():.0f}..{A[m][:,1].max():.0f}"
    )
T = np.float64([[1 / K, 0, -p], [0, 1 / K, -p], [0, 0, 1]])
v = cv2.warpPerspective(im, H @ T, (int((W + 2 * p) * K), int((D + 2 * p) * K)), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
cv2.imwrite(out, v)
json.dump(
    dict(picture=os.path.basename(pic), size_mm=[W, D], px_per_mm=K, pad_mm=p, source_px_per_mm=ppm, H=H.tolist()),
    open(out + ".json", "w"),
)
ok = {f["id"] for f, q in zip(k, m) if q}
for f in F.values():
    if f.get("pts") and len(f["pts"]) > 1:
        cv2.polylines(
            v,
            [np.int32((np.float64(f["pts"]) + p) * K)],
            bool(f.get("closed")),
            (0, 255, 0) if f["id"] in ok else (0, 120, 255),
            1,
        )
cv2.imwrite(os.path.splitext(out)[0] + "-check.jpg", v)
