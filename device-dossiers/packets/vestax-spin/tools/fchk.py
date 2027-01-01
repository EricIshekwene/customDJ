from endfit import *


def fr(z, off=0):
    x0, x1, y0, y1, r = off, 354 - off, off, 241.55 - off, 15.4
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        t = np.radians(np.linspace(a0, a0 + 90, 12))
        pts.append(np.c_[cx + r * np.cos(t), cy + r * np.sin(t)])
    p = np.concatenate(pts)
    return np.c_[p[:, 0], -p[:, 1], np.full(len(p), z - 37.4)]


if __name__ == "__main__":
    L = []
    for n in E:
        im = R[n]["im"].copy()
        im = cv2.convertScaleAbs(im, alpha=1.3, beta=15)
        im = cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        for z, c in ((37.7, (0, 0, 255)), (31, (0, 200, 0))):
            U = project(R[n]["v"], fr(z), R[n]["wh"], V[n][4])
            cv2.polylines(im, [np.round(U * 2 * 8).astype(np.int32)], True, c, 1, cv2.LINE_AA, 3)
        for z in (30.2, 16, 2.6):
            U = project(R[n]["v"], outline(z, ends(z), ends(z), ends(z)), R[n]["wh"], V[n][4])
            cv2.polylines(im, [np.round(U * 2 * 8).astype(np.int32)], True, (255, 120, 0), 1, cv2.LINE_AA, 3)
        L.append(np.hstack([im[1140:1480, 60:760], im[1140:1480, 1700:2400]]))
    cv2.imwrite(RAW + "work/fchk.png", np.vstack(L))
