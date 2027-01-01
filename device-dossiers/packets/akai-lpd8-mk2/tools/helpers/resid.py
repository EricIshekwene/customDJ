import sys

sys.path.insert(0, "/home/user/raw/akai-lpd8-mk2/work")
from lines3d import *
from used import U, nm
from cams import TX

for c, (n, g) in U.items():
    im = load(n)
    P, Q, H = marks(im, g, names=nm)
    H, _ = cv2.findHomography(Q, P, 0)
    W = cv2.perspectiveTransform(Q[None].astype(float), H)[0]
    print(c)
    print(np.c_[P, (W - P).round(2)].tolist())
    # only knobs side homography
    K = P[:, 0] > 185
    H, _ = cv2.findHomography(Q[K], P[K], 0)
    W = cv2.perspectiveTransform(Q[None].astype(float), H)[0]
    print("knob side rms", np.abs((W - P)[K]).max(0), "left side then", (W - P)[~K].round(2).tolist())
