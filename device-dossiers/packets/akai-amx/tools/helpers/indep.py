import sys

sys.path.insert(0, "/home/user/raw/akai-amx/tools")
from hts import *
import cv2

H = np.array(json.load(open(R + "work/planes.json"))["flat"]["H"])
Hi = np.linalg.inv(H)


def pl(u, v):
    q = Hi @ [u, v, 1]
    return (q[:2] / q[2]).round(2)


im = cv2.imread(R + "photo/sera_akai-pro-amx-top-down-flat-xl.jpg").mean(2)
X0 = []
X1 = []
for y in range(330, 980, 20):
    r = im[y]
    d = np.where(r < 128)[0]
    X0.append(pl(d.min() - 0.5, y)[0])
    X1.append(pl(d.max() + 0.5, y)[0])
X0, X1 = np.array(X0), np.array(X1)
w = X1 - X0
print(
    "flat case width at top-plane scale: median %.2f sd %.2f" % (np.median(w), w.std()),
    "left %.2f right %.2f" % (np.median(X0), np.median(X1)),
)
Y0 = []
Y1 = []
for x in list(range(730, 750, 4)) + list(range(1000, 1010, 4)):
    c = im[:, x]
    d = np.where(c < 128)[0]
    Y0.append(d.min())
    Y1.append(d.max())
print("cols rear/front px", Y0, Y1)
for x in (700, 1120):
    c = im[:, x]
    d = np.where(c < 128)[0]
    print(x, d.min(), d.max(), pl(x, d.min()), pl(x, d.max()))
c = im[95:140, 866:890]
print(c.min(1).astype(int))
print("screw end at top plane", pl(876, 105), pl(876, 106), "knob end", pl(709, 1101), pl(709, 1102), "rca end", pl(978, 117))
B_ = B["flat"]
print("flat cam: rca end y=-7.1 h=-4.5", P("flat", 88.05, -7.1, -4.4) if "P" in globals() else "")
