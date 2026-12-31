"""List bright coloured blobs (lit keys) in an image window: centroid, bbox, area.
usage: python3 -I blobs.py <image> x0,y0,x1,y1 <hue_lo> <hue_hi> [min_area=30] [sat_min=90] [val_min=150]   (OpenCV hue 0..180)"""
import sys
import numpy as np, cv2
a = sys.argv[1:]; im = cv2.imread(a[0]) if not a[0].endswith('.webp') else cv2.cvtColor(np.asarray(__import__('PIL.Image', fromlist=['x']).open(a[0]).convert('RGB')), cv2.COLOR_RGB2BGR)
x0, y0, x1, y1 = map(int, a[1].split(',')); h0, h1 = int(a[2]), int(a[3]); amin = int(a[4]) if len(a) > 4 else 30
smin = int(a[5]) if len(a) > 5 else 90; vmin = int(a[6]) if len(a) > 6 else 150
hsv = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)
m = ((hsv[..., 0] >= h0) & (hsv[..., 0] <= h1) & (hsv[..., 1] >= smin) & (hsv[..., 2] >= vmin)).astype(np.uint8)
n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
for i in sorted(range(1, n), key=lambda i: (cen[i][1], cen[i][0])):
    if st[i, 4] >= amin: print(f'c=({cen[i][0] + x0:.1f},{cen[i][1] + y0:.1f}) bbox=({st[i,0]+x0},{st[i,1]+y0},{st[i,2]},{st[i,3]}) area={st[i,4]}')
