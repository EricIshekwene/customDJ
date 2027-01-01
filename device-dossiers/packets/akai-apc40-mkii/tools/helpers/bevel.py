"""height of the bevelled upper edge: brightness along a line square to the edge, for guesses of the bevel height"""

import sys, json, numpy as np, cv2


def run(cam, pic, side, ats, W=424.0, D=253.0, H=29.7, inner=2.25):
    c = json.load(open(cam))
    im = cv2.imread(pic).astype(np.float32).mean(2)
    s = im.shape[1] / c["frame"][0]
    R = np.array(c["rotation"])
    C = np.array(c["camera_position_mm"])

    def px(x, y, z):
        q = R @ (np.array([x - W / 2, D / 2 - y, z]) - C)
        return s * (np.array(c["centre_px"]) + c["focal_px"] * q[:2] / q[2])

    out = []
    for a in ats:
        p = (lambda u, h: px(a, D - u, H - h)) if side == "front" else (lambda u, h: px(W - u, a, H - h))
        a0, a1 = p(inner, 0), p(0, 0)
        far = p(0, 3)
        n = p(0, 0) - p(5, 0)
        n /= np.linalg.norm(n)
        t = np.arange(-15, np.linalg.norm(far - a0) * 1.6 + 25, 0.25) if True else 0
        prof = np.array([cv2.getRectSubPix(im, (1, 1), tuple(map(float, a0 + n * k)))[0, 0] for k in t])
        pos = {h: float((p(0, h) - a0) @ n) for h in (0, 1, 1.5, 2, 2.25, 2.5, 3, 4)}
        out.append((a, t, prof, pos))
    return out


for a, t, prof, pos in run(sys.argv[1], sys.argv[2], sys.argv[3], [float(v) for v in sys.argv[4].split(",")]):
    print(a, {k: round(v, 1) for k, v in pos.items()})
    st = max(1, int(len(t) / 60))
    print("  ", " ".join(f"{x:.0f}:{v:.0f}" for x, v in zip(t[::st], prof[::st])))
