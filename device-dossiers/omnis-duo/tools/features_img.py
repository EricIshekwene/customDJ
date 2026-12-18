"""Find camera-solve features in a reference image: the two lit jog rings (ellipse centres), the 14 meter LEDs and a bright screen.
usage: python3 -I tools/features_img.py <image> <x0,y0,x1,y1 jog L box> <jog R box> <meter box> [screen box]  (boxes in image px)
Prints JSON with the found pixel positions (read only; nothing is written)."""
import sys, json
import numpy as np, cv2
from PIL import Image
a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('RGB')).astype(int); R, G, B = im[..., 0], im[..., 1], im[..., 2]
box = lambda s: list(map(int, s.split(',')))
out = {}
blue = (B > 140) & (B - R > 90) & (B - G > 30)
for name, s in [('jog_left', a[1]), ('jog_right', a[2])]:
    x0, y0, x1, y1 = box(s); ys, xs = np.nonzero(blue[y0:y1, x0:x1])
    if len(xs) > 20: (cx, cy), (w, h), ang = cv2.fitEllipse(np.c_[xs + x0, ys + y0].astype(np.float32)); out[name] = [round(cx, 1), round(cy, 1), round(w, 1), round(h, 1)]
x0, y0, x1, y1 = box(a[3]); sub = im[y0:y1, x0:x1]; r, g, b = sub[..., 0], sub[..., 1], sub[..., 2]
lit = ((r > 200) & (g < 140)) | ((r > 200) & (g > 150) & (b < 120)) | ((r > 215) & (g > 215) & (b > 215))
n, lab, st, cen = cv2.connectedComponentsWithStats(lit.astype(np.uint8))
leds = [[round(c[0] + x0, 1), round(c[1] + y0, 1), int(s[4])] for c, s in zip(cen[1:], st[1:]) if s[4] > 6]
out['leds'] = sorted(leds, key=lambda t: (round(t[0] / 15), t[1]))
if len(a) > 4:
    x0, y0, x1, y1 = box(a[4]); sub = im[y0:y1, x0:x1].sum(2); m = sub > 420; ys, xs = np.nonzero(m)
    if len(xs): pts = np.c_[xs + x0, ys + y0].astype(np.float32); hull = cv2.convexHull(pts); ap = cv2.approxPolyDP(hull, 8, True).reshape(-1, 2); out['screen_quad'] = ap.round(1).tolist()
print(json.dumps(out))
