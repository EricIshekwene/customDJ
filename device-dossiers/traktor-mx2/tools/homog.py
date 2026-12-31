"""homog.py dossier.json points.json: homography from panel mm (control centres at panel level) to image px.
Prints the four top-face corners (rear_left rear_right front_right front_left) for overlay_layout.py --corners,
the residual per point, and px per mm."""
import sys, json, numpy as np, cv2
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']
C = {c['id']: c for c in d['top_panel']['controls']}
src = np.float32([[C[p['id']]['x'], C[p['id']]['y']] for p in P]); dst = np.float32([p['px'] for p in P])
H, _ = cv2.findHomography(src, dst, 0)
pr = cv2.perspectiveTransform(src[None], H)[0]; res = np.sqrt(((pr - dst) ** 2).sum(1))
for p, r in zip(P, res): print(f"  {p['id']:28s} {r:5.2f} px")
cor = cv2.perspectiveTransform(np.float32([[[0, 0], [W, 0], [W, D], [0, D]]]), H)[0]
print('mean residual px', round(float(res.mean()), 2), 'max', round(float(res.max()), 2), 'px/mm', round(float(np.linalg.norm(cor[1] - cor[0]) / W), 3))
print('CORNERS', ' '.join(f'{x:.1f},{y:.1f}' for x, y in cor))
