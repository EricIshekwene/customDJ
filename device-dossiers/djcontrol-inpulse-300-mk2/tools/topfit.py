"""Fit scale + offset (no rotation, no perspective) between dossier control centres and component centres found
on a near-orthographic top image; report the residual in px and mm.
usage: python3 -I tools/topfit.py dossier.json components.jsonl
components.jsonl: output of tools/components_px.py (one JSON per line, with "px" bbox and "c_mm")"""
import sys, json, numpy as np
d = json.load(open(sys.argv[1])); C = [c for c in d['top_panel']['controls'] if c['type'] in ('button', 'performance_pad', 'encoder')]
rows = []
for line in open(sys.argv[2]):
    if not line.startswith('{'): continue
    o = json.loads(line); cx, cy = o['c_mm']; best = min(C, key=lambda c: (c['x'] - cx) ** 2 + (c['y'] - cy) ** 2)
    if (best['x'] - cx) ** 2 + (best['y'] - cy) ** 2 > 9: continue
    rows.append((best['id'], best['x'], best['y'], (o['px'][0] + o['px'][2]) / 2, (o['px'][1] + o['px'][3]) / 2))
A = []; b = []
for _, x, y, u, v in rows: A += [[x, 1, 0], [y, 0, 1]]; b += [u, v]
(k, ox, oy), *_ = np.linalg.lstsq(np.array(A, float), np.array(b, float), rcond=None)
res = [((ox + k * x - u), (oy + k * y - v)) for _, x, y, u, v in rows]; e = np.hypot(*np.array(res).T)
print(json.dumps({'points': len(rows), 'scale_px_per_mm': round(k, 4), 'origin_px': [round(ox, 1), round(oy, 1)],
                  'rms_px': round(float(np.sqrt((e ** 2).mean())), 2), 'max_px': round(float(e.max()), 2), 'rms_mm': round(float(np.sqrt((e ** 2).mean()) / k), 2),
                  'worst': sorted(((r[0], round(float(ee / k), 2)) for r, ee in zip(rows, e)), key=lambda t: -t[1])[:4]}))
