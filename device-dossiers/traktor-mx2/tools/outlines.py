"""Find closed near-black outlines (key, pad, knob and jog gaps) in the top render; print the holes they enclose in mm."""
import sys, json, numpy as np, cv2
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
X0, Y0, S = 479.5, 1198.5, 4034 / 511.4
im = np.array(Image.open(src))
rgb = im[..., :3].astype(np.float32); a = im[..., 3]
g = rgb.mean(2)
TH = float(sys.argv[3]) if len(sys.argv) > 3 else 14
mask = ((g < TH) & (a > 200)).astype(np.uint8) * 255
cnts, hier = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
res = []
for i, c in enumerate(cnts):
    if hier[0][i][3] < 0: continue  # keep holes only
    area = cv2.contourArea(c)
    if area < 300: continue
    x, y, w, h = cv2.boundingRect(c)
    per = cv2.arcLength(c, True)
    circ = 4 * np.pi * area / per ** 2
    (cx, cy), r = cv2.minEnclosingCircle(c)
    m = cv2.moments(c)
    mx, my = m['m10'] / m['m00'], m['m01'] / m['m00']
    res.append({'cx': round((mx - X0) / S, 2), 'cy': round((my - Y0) / S, 2), 'w': round(w / S, 2), 'd': round(h / S, 2),
                'area_mm2': round(area / S / S, 1), 'circ': round(circ, 3), 'px': [x, y, w, h]})
res.sort(key=lambda r: (round(r['cy'] / 5), r['cx']))
json.dump(res, open(out, 'w'), indent=0)
for r in res: print(r['cx'], r['cy'], r['w'], r['d'], r['area_mm2'], r['circ'])
print(len(res))
