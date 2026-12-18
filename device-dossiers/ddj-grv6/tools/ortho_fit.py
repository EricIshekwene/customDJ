# copied from ddj-flx10/tools (same method)
"""Fit an orthographic top camera (scale + offset) to a straight-on top image from the same point list
solve_camera.py uses, and print the viewer query plus the RMS residual in px.
usage: python3 -I tools/ortho_fit.py dossier.json work/cam-top.json"""
import sys, json, math
d = json.load(open(sys.argv[1])); cam = json.load(open(sys.argv[2]))
W, H = cam['size']
pos = {}
for c in d['top_panel']['controls']:
    pos[c['id']] = (c['x'], c['y'])
M = d['body']['measured']; TW = M['top_face_width_mm']['v']; TD = M['top_face_depth_mm']['v']
corners = {'rear_left': (0, 0), 'rear_right': (TW, 0), 'front_left': (0, TD), 'front_right': (TW, TD)}
P = []
for p in cam['points']:
    if 'id' in p and p['id'] in pos: P.append((pos[p['id']], p['px']))
    elif 'corner' in p: P.append((corners[p['corner']], p['px']))
n = len(P)
# least squares u = s*x + ou, v = s*y + ov (shared s)
Sx = sum(a[0] for a, _ in P); Sy = sum(a[1] for a, _ in P); Su = sum(b[0] for _, b in P); Sv = sum(b[1] for _, b in P)
mx, my, mu, mv = Sx / n, Sy / n, Su / n, Sv / n
num = sum((a[0] - mx) * (b[0] - mu) + (a[1] - my) * (b[1] - mv) for a, b in P)
den = sum((a[0] - mx) ** 2 + (a[1] - my) ** 2 for a, _ in P)
s = num / den; ou = mu - s * mx; ov = mv - s * my
res = [math.hypot(s * a[0] + ou - b[0], s * a[1] + ov - b[1]) for a, b in P]
rms = math.sqrt(sum(r * r for r in res) / n)
cx = (W / 2 - ou) / s - TW / 2; cz = (H / 2 - ov) / s - TD / 2
print(json.dumps({'points': n, 'px_per_mm': round(s, 4), 'rms_px': round(rms, 2), 'max_px': round(max(res), 2),
                  'query': f'view=top&w={W / s:.2f}&cx={cx:.2f}&cz={cz:.2f}'}))
