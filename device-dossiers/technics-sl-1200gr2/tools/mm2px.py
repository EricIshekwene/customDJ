"""Map deck mm measured on a rectified top render back to the original image px (inverse of rectify.py's homography).
usage: python3 -I tools/mm2px.py <W_mm> <D_mm> x,y x,y x,y x,y  mmx,mmy [mmx,mmy ...]"""
import sys, numpy as np, cv2
a = sys.argv[1:]; W, D = float(a[0]), float(a[1]); src = np.float32([list(map(float, s.split(','))) for s in a[2:6]])
H = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, D], [0, D]]), src)
for s in a[6:]:
    x, y = map(float, s.split(',')); v = H @ np.array([x, y, 1.0]); print(f'{x},{y} -> {v[0] / v[2]:.2f},{v[1] / v[2]:.2f}')
