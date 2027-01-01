"""a level patch of the unit laid flat through a camera: cam pic x0 y0 x1 y1 height_over_top out [ppmm]"""

import sys, json, numpy as np, cv2

c = json.load(open(sys.argv[1]))
im = cv2.imread(sys.argv[2])
x0, y0, x1, y1, h = map(float, sys.argv[3:8])
k = float(sys.argv[9]) if len(sys.argv) > 9 else 20
s = im.shape[1] / c["frame"][0]
R = np.array(c["rotation"])
C = np.array(c["camera_position_mm"])


def px(x, y):
    q = R @ (np.array([x - 212, 126.5 - y, 29.7 + h]) - C)
    return s * (np.array(c["centre_px"]) + c["focal_px"] * q[:2] / q[2])


P = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
M = cv2.getPerspectiveTransform(np.float32([px(*p) for p in P]), np.float32([[(x - x0) * k, (y - y0) * k] for x, y in P]))
o = cv2.warpPerspective(im, M, (int((x1 - x0) * k), int((y1 - y0) * k)), flags=cv2.INTER_AREA)
g = o.max(2)
n, lab, st, cen = cv2.connectedComponentsWithStats((g > 130).astype(np.uint8))
for a in st[1:]:
    if a[4] > 0.4 * k * k:
        print(
            "white mark x %.2f to %.2f  y %.2f to %.2f  area %.2f mm2"
            % (x0 + a[0] / k, x0 + (a[0] + a[2]) / k, y0 + a[1] / k, y0 + (a[1] + a[3]) / k, a[4] / k / k)
        )
for v in range(int(np.ceil(x0)), int(x1) + 1, 5):
    cv2.line(o, (int((v - x0) * k), 0), (int((v - x0) * k), 12), (0, 255, 255), 1)
cv2.imwrite(sys.argv[8], o)
