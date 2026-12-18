"""Find knob cap-top circles on the maker top render (HoughCircles on a crop around each knob) to compare with the
printed scale-ring centre at panel level; the outward shift of the top gives the knob height once the camera is known.
usage: python3 -I captops_tp.py <image> <out.png>"""
import sys, json
import numpy as np, cv2
X0, Y0, K = 557.97, 103.09, 670.67 / 129.0
img = cv2.imread(sys.argv[1]); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
knobs = {'main': (64.54, 18.55, 5.0, 7.0), 'gain_l': (25.98, 29.75, 5.0, 7.0), 'gain_r': (103.07, 29.77, 5.0, 7.0), 'high_l': (20.48, 51.3, 6.5, 9.0), 'high_r': (108.58, 51.29, 6.5, 9.0),
         'mid_l': (20.49, 76.85, 6.5, 9.0), 'low_l': (20.49, 102.38, 6.5, 9.0), 'filter_l': (20.43, 128.22, 6.5, 9.5), 'drywet': (64.54, 163.53, 6.5, 9.5),
         'cue_vol': (64.53, 239.12, 4.0, 6.5), 'cue_mix': (64.51, 262.69, 4.0, 6.5), 'browse': (64.53, 40.3, 5.5, 8.0)}
out = {}; vis = img.copy()
for k, (x, y, r0, r1) in knobs.items():
    cx, cy = X0 + x * K, Y0 + y * K; R = int(r1 * K * 1.6); x0, y0 = int(cx - R), int(cy - R)
    crop = cv2.GaussianBlur(g[y0:y0 + 2 * R, x0:x0 + 2 * R], (5, 5), 1.2)
    cs = cv2.HoughCircles(crop, cv2.HOUGH_GRADIENT, dp=1, minDist=2, param1=60, param2=12, minRadius=int(r0 * K), maxRadius=int(r1 * K))
    if cs is None: out[k] = None; continue
    best = min(cs[0], key=lambda c: np.hypot(c[0] + x0 - cx, c[1] + y0 - cy))
    px, py, pr = best[0] + x0, best[1] + y0, best[2]
    out[k] = {'ring_mm': [x, y], 'top_px': [round(float(px), 1), round(float(py), 1)], 'top_mm': [round(float(px - X0) / K, 2), round(float(py - Y0) / K, 2)], 'top_dia_mm': round(float(2 * pr / K), 2)}
    cv2.circle(vis, (int(px), int(py)), int(pr), (0, 255, 255), 1); cv2.circle(vis, (int(cx), int(cy)), 2, (255, 0, 255), -1)
cv2.imwrite(sys.argv[2], vis[50:1750, 500:1300]); print(json.dumps(out, indent=0))
