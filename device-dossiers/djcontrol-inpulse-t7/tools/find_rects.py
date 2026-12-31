"""Find key and pad faces on the partner's straight-down render (raw/photos-official/serato_t7-gallery-top-down-flat-xl.jpg)
by brightness: key faces are grey (about 36-45) on a near-black panel (15-22); pads are bright. Text inside a face is filled
by a morphological close. Prints every rectangular component (px) and writes work/rects_px.json and work/rects_vis.png."""
import sys, json, cv2, numpy as np
src = sys.argv[1]; out = sys.argv[2]; vis_out = sys.argv[3]
img = cv2.imread(src); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gb = cv2.GaussianBlur(g, (3, 3), 0)
res = []
for name, lo in (('key', 29), ('bright', 90)):
    m = (gb >= lo).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w < 12 or h < 12 or w > 200 or h > 200: continue
        fill = a / (w * h)
        if fill < 0.80: continue
        res.append({'kind': name, 'box': [int(x), int(y), int(x + w), int(y + h)], 'fill': round(float(fill), 2)})
res.sort(key=lambda r: (r['box'][1] // 20, r['box'][0]))
json.dump(res, open(out, 'w'), indent=0)
vis = img.copy()
for r in res:
    x0, y0, x1, y1 = r['box']; cv2.rectangle(vis, (x0, y0), (x1, y1), (255, 255, 0) if r['kind'] == 'key' else (0, 0, 255), 1)
cv2.imwrite(vis_out, vis)
for r in res: print(r)
