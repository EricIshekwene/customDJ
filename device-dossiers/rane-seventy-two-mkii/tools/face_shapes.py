"""List shapes of a face drawing (guide p.7 rear / p.8 front) in mm.
usage: python3 -I face_shapes.py work/p8.json X0_PT X1_PT DESK_Y_PT [minsize_mm] [ymin_pt ymax_pt]
X0..X1 = the top plate's drawn width (= published 285 mm); DESK_Y = bottom of the feet.
Prints: index, x_mm (from the drawing's left), z_mm (up from the desk), w_mm, h_mm, path types, fill, stroke, width."""
import sys, json
d = json.load(open(sys.argv[1])); P = d['paths']
X0, X1, DY = map(float, sys.argv[2:5])
K = 285.0 / (X1 - X0)
mins = float(sys.argv[5]) if len(sys.argv) > 5 else 0
for i, p in enumerate(P):
    w = (p['x1'] - p['x0']) * K; h = (p['y1'] - p['y0']) * K
    if w < mins and h < mins: continue
    cx = ((p['x0'] + p['x1']) / 2 - X0) * K; cz = (DY - (p['y0'] + p['y1']) / 2) * K
    fill = p['fill'] and round(p['fill'][0], 2); col = p['color'] and round(p['color'][0], 2)
    print(i, round(cx, 2), round(cz, 2), round(w, 2), round(h, 2), p['types'][:10], fill, col, p['width'] and round(p['width'], 3))
print('K', K)
