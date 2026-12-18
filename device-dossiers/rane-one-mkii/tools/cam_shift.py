"""Solve a camera whose principal point is NOT the image centre (2-point perspective / shift-lens product renders keep
vertical edges vertical, which a centred pinhole cannot reproduce). Finds f, cx, cy with cv2.calibrateCamera (no lens
distortion), then writes a padded copy of the image in which (cx, cy) is the centre, plus a points file shifted to it,
so the stock tools/solve_camera.py and compare.py can be used on the padded copy.
usage: python3 -I tools/cam_shift.py <dossier.json> <points.json> <padded image out> <padded points out>"""
import json, sys
import numpy as np, cv2
from PIL import Image
d = json.load(open(sys.argv[1])); P = json.load(open(sys.argv[2])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
C = {c['id']: c for c in d['top_panel']['controls']}
obj = []
for p in P['points']:
    if 'id' in p: c = C[p['id']]; obj.append([c['x'] - W / 2, TOP + ((c.get('h') or (c.get('cap') or {}).get('h') or 0) if p.get('at') == 'cap' else 0), c['y'] - D / 2])
    elif 'corner' in p: x = 0 if 'left' in p['corner'] else W; y = 0 if 'rear' in p['corner'] else D; obj.append([x - W / 2, TOP, y - D / 2])
    else: x, h, y = p['xyz']; obj.append([x - W / 2, h, y - D / 2])
obj = np.array(obj, np.float32); img = np.array([p['px'] for p in P['points']], np.float32); w, h = P['size']
flags = cv2.CALIB_USE_INTRINSIC_GUESS | cv2.CALIB_FIX_ASPECT_RATIO | cv2.CALIB_ZERO_TANGENT_DIST | cv2.CALIB_FIX_K1 | cv2.CALIB_FIX_K2 | cv2.CALIB_FIX_K3
best = None
for f0 in np.geomspace(0.6 * w, 6 * w, 12):
    for cy0 in (h / 2, -0.5 * h, -1.5 * h):
        K0 = np.array([[f0, 0, w / 2], [0, f0, cy0], [0, 0, 1]], np.float64)
        try: rms, K, dist, rv, tv = cv2.calibrateCamera([obj], [img], (w, h), K0, np.zeros(5), flags=flags)
        except cv2.error: continue
        if best is None or rms < best[0]: best = (rms, K)
rms, K = best; f, cx, cy = K[0, 0], K[0, 2], K[1, 2]
print('rms %.2f px  f %.0f  principal point (%.0f, %.0f) vs centre (%.0f, %.0f)' % (rms, f, cx, cy, w / 2, h / 2))
# pad so that (cx, cy) becomes the centre
L = max(0, int(round(2 * cx - w))) if cx > w / 2 else 0; R = max(0, int(round(w - 2 * cx))) if cx < w / 2 else 0
T = max(0, int(round(h - 2 * cy))) if cy < h / 2 else 0; B = max(0, int(round(2 * cy - h))) if cy > h / 2 else 0
im = Image.open(P['image'] if not P['image'].startswith('raw/') else P['image']).convert('RGB')
out = Image.new('RGB', (w + L + R + 0, h + T + B), 'white'); out.paste(im, (R if False else L * 0 + (int(round(w - 2 * cx)) if cx < w / 2 else 0), T))
ox = int(round(w - 2 * cx)) if cx < w / 2 else 0
out = Image.new('RGB', (w + L + R, h + T + B), 'white'); out.paste(im, (ox, T)); out.save(sys.argv[3], quality=92)
Q = {'image': sys.argv[3], 'size': list(out.size), 'points': [dict(p, px=[p['px'][0] + ox, p['px'][1] + T]) for p in P['points']],
     'note': 'points of %s shifted by (%d, %d) px into the padded copy' % (P['image'], ox, T)}
json.dump(Q, open(sys.argv[4], 'w'), indent=1); print('padded', out.size, 'offset', (ox, T))
