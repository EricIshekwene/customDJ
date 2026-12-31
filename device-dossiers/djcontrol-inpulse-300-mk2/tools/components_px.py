"""Find lit (red / green / blue) parts on a top render as connected components and print their bounding boxes in px and mm.
usage: python3 -I tools/components_px.py <image> ox oy k [min_area]"""
import sys, json, numpy as np, cv2
im = cv2.imread(sys.argv[1]); ox, oy, k = map(float, sys.argv[2:5]); amin = int(sys.argv[5]) if len(sys.argv) > 5 else 30
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
H, S, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
masks = {'red': (((H < 8) | (H > 170)) & (S > 110) & (V > 110)), 'green': ((H > 45) & (H < 85) & (S > 90) & (V > 100)), 'blue': ((H > 95) & (H < 125) & (S > 60) & (V > 90))}
out = []
for name, m in masks.items():
    n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < amin: continue
        out.append({'col': name, 'px': [int(x), int(y), int(x + w - 1), int(y + h - 1)], 'area': int(a),
                    'mm': [round((x - ox) / k, 1), round((y - oy) / k, 1), round((x + w - 1 - ox) / k, 1), round((y + h - 1 - oy) / k, 1)],
                    'c_mm': [round((x + (w - 1) / 2 - ox) / k, 1), round((y + (h - 1) / 2 - oy) / k, 1)], 'wd_mm': [round(w / k, 1), round(h / k, 1)]})
out.sort(key=lambda o: (o['c_mm'][1] // 8, o['c_mm'][0]))
for o in out: print(json.dumps(o))
