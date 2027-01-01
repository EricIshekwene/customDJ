"""look.py cam x,y,z half_px zoom out.png [draw.json]  -- crop around a unit point; draw = [[colour,[[x,y,z],...]],...]; z over the top face"""

import json, sys, numpy as np, cv2

sys.path.insert(0, "/home/user/raw/akai-midimix/scripts")
import importlib.util as iu

sp = iu.spec_from_file_location("cams", "/home/user/raw/akai-midimix/scripts/cams.py")
cams = iu.module_from_spec(sp)
sp.loader.exec_module(cams)
R = "/home/user/raw/akai-midimix/"
C = json.load(open(R + "work/cams.json"))


def P(k, X):
    X = np.array(X, float)
    X = X.copy()
    X[:, 1] *= -1
    return cams.proj(np.array(C[k]["c"]), X)


COL = dict(g=(0, 255, 0), r=(60, 60, 255), y=(0, 255, 255), c=(255, 255, 0), m=(255, 0, 255), b=(255, 120, 0))


def look(k, at, half, zoom, out, draw=(), grid=True):
    im = cv2.imread(C[k]["file"])
    u, v = P(k, [at])[0]
    x0, y0 = int(u - half), int(v - half)
    hh = int(half)
    x0 = max(0, x0)
    y0 = max(0, y0)
    a = im[y0 : y0 + 2 * hh, x0 : x0 + 2 * hh]
    a = cv2.resize(a, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_CUBIC)
    a = np.clip(a.astype(float) * 1.5 + 15, 0, 255).astype(np.uint8)
    for col, L in draw:
        q = ((P(k, L) - [x0, y0] + 0.5) * zoom).astype(int)
        cv2.polylines(a, [q.reshape(-1, 1, 2)], False, COL[col], 1, cv2.LINE_AA)
    if grid:
        for i in range(0, 2 * hh, 10):
            cv2.putText(a, str(x0 + i), (int(i * zoom), 10), 0, 0.35, (0, 200, 255), 1)
            cv2.putText(a, str(y0 + i), (0, int(i * zoom) + 4), 0, 0.35, (0, 200, 255), 1)
            cv2.line(a, (int((i + 0.5) * zoom), 12), (int((i + 0.5) * zoom), 18), (0, 200, 255))
            cv2.line(a, (26, int((i + 0.5) * zoom)), (32, int((i + 0.5) * zoom)), (0, 200, 255))
    cv2.imwrite(out, a)


def side(*ims, out):
    A = [cv2.imread(i) for i in ims]
    h = max(a.shape[0] for a in A)
    cv2.imwrite(
        out, np.hstack([cv2.copyMakeBorder(a, 0, h - a.shape[0], 0, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for a in A])
    )
