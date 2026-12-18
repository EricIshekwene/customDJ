"""Back-project the points found on the Silver top render (work/top_px.json) through the solved camera onto the plane at
each control's measured height, and compare with the dossier position. Writes work/top_mm_silver.json.
usage: python3 -I tools/backproject.py <dossier.json>"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(sys.argv[1])); W, D = d['top_panel']['size_mm']; TOP = d['body']['measured']['top_face_above_desk_mm']['v']
cam = json.load(open(os.path.join(ROOT, 'work/cams/solved_top.json')))
q = dict(kv.split('=') for kv in cam['query'].split('&'))
pos = np.array(list(map(float, q['pos'].split(',')))); look = np.array(list(map(float, q['look'].split(',')))); up = np.array(list(map(float, q['up'].split(','))))
fov = float(q['fov']); w, h = cam['size']; f = h / 2 / math.tan(math.radians(fov) / 2)
fwd = (look - pos) / np.linalg.norm(look - pos); r = np.cross(fwd, up); r /= np.linalg.norm(r); u = np.cross(r, fwd)
def back(px, py, hh):
    ray = fwd + r * (px - w / 2) / f - u * (py - h / 2) / f; t = (TOP + hh - pos[1]) / ray[1]; p = pos + ray * t
    return p[0] + W / 2, p[2] + D / 2
found = json.load(open(os.path.join(ROOT, 'work/top_px.json'))); C = {c['id']: c for c in d['top_panel']['controls']}
out = {}
for k, v in found.items():
    c = C[k]; hh = (c.get('h') or (c.get('cap') or {}).get('h') or 0) if v['at'] == 'cap' else 0
    x, y = back(*v['px'], hh); e = {'x': round(x, 1), 'y': round(y, 1), 'dx': round(x - c['x'], 2), 'dy': round(y - c['y'], 2), 'how': v['how'], 'h_used': hh}
    if v.get('box'):
        x0, y0 = back(v['box'][0], v['box'][1], hh); x1, y1 = back(v['box'][2], v['box'][3], hh); e['w'] = round(x1 - x0, 1); e['d'] = round(y1 - y0, 1)
    if v.get('r_px'):
        xa, _ = back(v['px'][0] - v['r_px'], v['px'][1], hh); xb, _ = back(v['px'][0] + v['r_px'], v['px'][1], hh); e['dia'] = round(xb - xa, 1)
    out[k] = e
json.dump(out, open(os.path.join(ROOT, 'work/top_mm_silver.json'), 'w'), indent=1)
for k, e in out.items():
    flag = ' <<' if math.hypot(e['dx'], e['dy']) > 1.0 else ''
    print(f"{k:26s} {e['how']:16s} silver ({e['x']:6.1f},{e['y']:6.1f}) parent ({C[k]['x']:6.1f},{C[k]['y']:6.1f}) d=({e['dx']:+.2f},{e['dy']:+.2f}) size {e.get('w','')} {e.get('d','')} {e.get('dia','')}{flag}")
print('not found:', [c['id'] for c in d['top_panel']['controls'] if c['id'] not in out])
dd = [math.hypot(e['dx'], e['dy']) for e in out.values()]
print('n', len(dd), 'median %.2f mean %.2f  <=0.5: %d  <=1.0: %d' % (np.median(dd), np.mean(dd), sum(x <= 0.5 for x in dd), sum(x <= 1.0 for x in dd)))
