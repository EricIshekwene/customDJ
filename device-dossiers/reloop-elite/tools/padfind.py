"""Find the 16 performance pads in an image (bright blobs of similar size) and print their centroids sorted
into the dossier order (deck_left pad1-8, deck_right pad1-8). usage: python3 -I tools/padfind.py <image> [vmin=150] [smin=0]"""
import sys, json
import numpy as np, cv2
im = cv2.imread(sys.argv[1]); vmin = int(sys.argv[2]) if len(sys.argv) > 2 else 150; smin = int(sys.argv[3]) if len(sys.argv) > 3 else 0
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); m = ((hsv[..., 2] >= vmin) & (hsv[..., 1] >= smin)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m)
bl = [(st[i, cv2.CC_STAT_AREA], cen[i], st[i]) for i in range(1, n)]
bl.sort(key=lambda b: -b[0]); a0 = np.median([b[0] for b in bl[:16]])
pads = [b for b in bl if 0.5 * a0 < b[0] < 1.6 * a0 and 0.6 < b[2][2] / max(1, b[2][3]) < 1.8][:16]
pads.sort(key=lambda b: b[1][1]); rows = [sorted(pads[:8], key=lambda b: b[1][0]), sorted(pads[8:], key=lambda b: b[1][0])]
out = []
for deck in (0, 1):
    for r in (0, 1):
        for i in range(4):
            b = rows[r][deck * 4 + i]; out.append({'id': '%s.pad%d' % ('deck_left' if deck == 0 else 'deck_right', r * 4 + i + 1), 'px': [round(float(b[1][0]), 1), round(float(b[1][1]), 1)], 'at': 'cap', 'area': int(b[0])})
print(json.dumps(out))
