"""Write solve_camera points for the maker top render from the measured layout (homography of the 4 top-face corners).
usage: python3 -I tools/top_points.py <dossier.json> <out.json>  (reference: work/ref-top-F_FR.jpg = F_FR scaled to 1600 px)"""
import sys, json
import numpy as np, cv2
d = json.load(open(sys.argv[1])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
s = 1600 / 3840
dst = np.float32([[288.6, 276.6], [3508.3, 274.4], [3512.4, 2261.6], [288.2, 2259.3]]) * s
H = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, D], [0, D]]), dst)
def P(x, y): v = H @ np.array([x, y, 1.0]); return [round(float(v[0] / v[2]), 2), round(float(v[1] / v[2]), 2)]
C = {c['id']: c for c in d['top_panel']['controls']}
pts = [{'corner': k, 'px': P(*xy)} for k, xy in (('rear_left', (0, 0)), ('rear_right', (W, 0)), ('front_right', (W, D)), ('front_left', (0, D)))]
for cid in ('trs.step1', 'trs.step16', 'deck_left.pad1', 'deck_left.pad8', 'deck_right.pad4', 'deck_right.pad5', 'trs.scale', 'vt.auto_pitch', 'mixer.ch3.cue', 'mixer.ch4.cue'):
    c = C[cid]; pts.append({'id': cid, 'at': 'cap', 'px': P(c['x'], c['y'])})
# jog tops: top-ring centres measured on the rectified render (pushed outward by the render's perspective)
for (mx, my), cid in (((118.9, 224.9), 'deck_left.jog'), ((547.5, 224.7), 'deck_right.jog')):
    c = C[cid]; pts.append({'xyz': [c['x'], TOP + c['h'], c['y']], 'px': P(mx, my), 'note': cid + ' top centre'})
json.dump({'image': 'work/ref-top-F_FR.jpg', 'size': [1600, 1087], 'points': pts}, open(sys.argv[2], 'w'), indent=1)
print(len(pts), 'points')
