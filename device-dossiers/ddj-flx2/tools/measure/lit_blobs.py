"""Find the lit (orange / green / lime) features of a render or photo as connected blobs, so that camera points
can be picked by number. Writes an annotated copy with each blob's number and prints centroid, size and colour.

usage: python3 -I tools/measure/lit_blobs.py <image> <annotated_out.jpg> [min_area_px] [close_px]
"""
import sys
import numpy as np, cv2

a = sys.argv[1:]; im = cv2.imread(a[0]); out = a[1]; amin = int(a[2]) if len(a) > 2 else 30; close = int(a[3]) if len(a) > 3 else 3
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); H, S, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
masks = {'orange': (H >= 5) & (H <= 22) & (S > 120) & (V > 120), 'green': (H >= 45) & (H <= 75) & (S > 120) & (V > 110), 'lime': (H >= 28) & (H < 45) & (S > 120) & (V > 120)}
ann = im.copy(); n = 0; rows = []
for name, m in masks.items():
    m = m.astype(np.uint8) * 255
    if close: m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    k, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    for i in range(1, k):
        x, y, w, h, area = st[i]
        if area < amin: continue
        rows.append((name, cen[i][0], cen[i][1], w, h, area, x + w / 2, y + h / 2))
rows.sort(key=lambda r: (round(r[2] / 40), r[1]))
for i, (name, cx, cy, w, h, area, bx, by) in enumerate(rows):
    print(f'{i:3d} {name:6s} centroid=({cx:8.2f},{cy:8.2f}) box_centre=({bx:8.2f},{by:8.2f}) size={w}x{h} area={area}')
    cv2.rectangle(ann, (int(bx - w / 2), int(by - h / 2)), (int(bx + w / 2), int(by + h / 2)), (255, 255, 0), 1)
    cv2.putText(ann, str(i), (int(cx) + 4, int(cy) - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 255), 1, cv2.LINE_AA)
cv2.imwrite(out, ann)
