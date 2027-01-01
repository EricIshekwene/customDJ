import numpy as np, json, glob
from PIL import Image
from scipy import ndimage as nd

R = "/home/user/raw/akai-lpd8-mk2/"
d = json.load(open(R + "work/top.json"))
ds = [
    (q["x"], q["y"], q["w"])
    for q in d["features"]
    if q["fill"] == "#231f20"
    and 0.5 < q["w"] < 1.5
    and abs(q["w"] - q["h"]) < 0.25
    and 185 < q["x"] < 295
    and (32 < q["y"] < 35 or 66 < q["y"] < 69)
]
print(len(ds))
for q in sorted(ds):
    print([round(v, 2) for v in q])
im = np.asarray(Image.open(glob.glob(R + "photo/builder*")[0]).convert("L")).astype(float)
s = 1752 / 306
P = []
for x, y, w in ds:
    px, py = 121 + x * s, 398 + y * s
    sub = im[int(py) - 14 : int(py) + 14, int(px) - 14 : int(px) + 14]
    b = np.median(sub)
    m = np.clip(sub - b - 15, 0, None)
    lab, n = nd.label(m > 30)
    if n == 0:
        P.append((np.nan,) * 3)
        continue
    sz = nd.sum(m, lab, range(1, n + 1))
    k = np.argmax(sz) + 1
    mm = np.where(nd.binary_dilation(lab == k, iterations=2), m, 0)
    cy, cx = nd.center_of_mass(mm)
    P.append((cx + int(px) - 14 + 0.5, cy + int(py) - 14 + 0.5, 2 * np.sqrt(mm.sum() / 200 / np.pi) / s))
P = np.array(P)
X = np.array(ds)
A = np.c_[X[:, :2], np.ones(len(X))]
for nm, c in (("x", 0), ("y", 1)):
    k, *_ = np.linalg.lstsq(A, P[:, c], rcond=None)
    r = A @ k - P[:, c]
    print(nm, k, "rms mm", (r**2).mean() ** 0.5 / 5.72)
print(P[:, 2].round(2))
