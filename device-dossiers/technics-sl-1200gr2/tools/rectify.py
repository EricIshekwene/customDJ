"""Warp a straight top render into deck mm (origin rear-left of the top face) at a fixed px/mm, from its 4 plate corners.
usage: python3 -I tools/rectify.py <image> <out.png> <W_mm> <D_mm> <pxmm> x,y x,y x,y x,y  (corners rear-left, rear-right, front-right, front-left)
Pixel (u, v) of the output = deck mm (u/pxmm, v/pxmm)."""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]) if not a[0].endswith('.webp') else cv2.cvtColor(np.asarray(__import__('PIL.Image', fromlist=['Image']).open(a[0]).convert('RGB')), cv2.COLOR_RGB2BGR)
W, D, k = float(a[2]), float(a[3]), float(a[4]); src = np.float32([list(map(float, s.split(','))) for s in a[5:9]])
dst = np.float32([[0, 0], [W * k, 0], [W * k, D * k], [0, D * k]])
H = cv2.getPerspectiveTransform(src, dst)
out = cv2.warpPerspective(im, H, (int(round(W * k)), int(round(D * k))), flags=cv2.INTER_CUBIC, borderValue=(255, 255, 255))
cv2.imwrite(a[1], out); print(a[1], out.shape)
