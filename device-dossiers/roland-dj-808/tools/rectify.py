"""Rectify a top image to panel mm with a homography on the 4 top-face corners.
usage: python3 -I rectify.py <img> <out.png> W D S x,y x,y x,y x,y [margin_mm]
corners in px: rear-left, rear-right, front-right, front-left. Output: S px per mm, origin = rear-left corner (+margin)."""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]); W, D, S = map(float, a[2:5]); C = np.float32([list(map(float, p.split(','))) for p in a[5:9]])
m = float(a[9]) if len(a) > 9 else 0.0
dst = np.float32([[m * S, m * S], [(W + m) * S, m * S], [(W + m) * S, (D + m) * S], [m * S, (D + m) * S]])
H = cv2.getPerspectiveTransform(C, dst)
out = cv2.warpPerspective(im, H, (int(round((W + 2 * m) * S)), int(round((D + 2 * m) * S))), flags=cv2.INTER_CUBIC, borderValue=(255, 255, 255))
cv2.imwrite(a[1], out); print('wrote', a[1], out.shape, 'H=', H.tolist())
