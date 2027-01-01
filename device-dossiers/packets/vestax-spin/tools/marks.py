"""writes the matched marks of the solved photos (printing on the sheets at H, dots of the jog plates found in the photo itself) for camera.py points"""

from hv import *
import json

H = 37.4
JT = 9.0
RAD = [27.7, 31.9, 36.45, 41.25, 46.2]
ANG = [17.3, 24.3, 29.55, 33.66, 36.89]
TURN = dict(total=(9.0, 26.1), samy=(10.8, 0.4), brear=(9.7, 10.8), lp9=(15.0, 16.5), owner=(1.9, 7.0))
NAME = dict(total="TOTAL", samy="SAMY", brear="B_REAR", lp9="LP9", owner="OWNER")


def spot(g, u, r):
    x, y = u
    h = int(np.ceil(2.6 * r))
    a = cv2.getRectSubPix(g.astype(np.float32), (2 * h + 1, 2 * h + 1), (float(x), float(y)))
    a = cv2.GaussianBlur(a, (0, 0), max(0.5, r * 0.35))
    Y, X = np.mgrid[-h : h + 1, -h : h + 1]
    bg = np.median(a)
    d = bg - a
    i = np.unravel_index(np.argmax(d - 0.02 * bg * np.hypot(X, Y) / r), d.shape)
    if d[i] < 0.18 * bg or max(abs(i[0] - h), abs(i[1] - h)) > 1.7 * r + 1:
        return None
    w = np.clip(d - 0.5 * d[i], 0, None) * (np.hypot(X - X[i], Y - Y[i]) < 1.2 * r + 1)
    return np.array([x + (w * X).sum() / w.sum(), y + (w * Y).sum() / w.sum()])


for n, r in R.items():
    M = [
        [[round(float(x), 3), round(float(-y), 3), H], [round(float(u), 2), round(float(v), 2)]]
        for (x, y, _), (u, v) in zip(r["X"], r["dst"])
    ]
    mis = []
    for cx, t in zip((64.15, 289.85), TURN[n]):
        k = 0
        for i in range(12):
            for q, a in zip(RAD, ANG):
                b = np.radians(a + 30 * i + t)
                x = cx + q * np.sin(b)
                y = 147.35 - q * np.cos(b)
                u = project(r["v"], np.array([[x, -y, JT]]), r["wh"], V[n][4])[0]
                s = spot(r["g"], u, 0.75 / r["mm"])
                if s is not None:
                    mis.append(s - u)
                    k += 1
                    (i % 3 == 0) and M.append(
                        [[round(x, 3), round(y, 3), H + JT], [round(float(s[0]), 2), round(float(s[1]), 2)]]
                    )
    mis = np.array(mis)
    json.dump(M, open(RAW + f"work/marks-{NAME[n]}.json", "w"))
    print(
        n,
        r["pic"],
        len(M),
        "dots",
        len(mis),
        "mean miss px",
        mis.mean(0).round(2) if len(mis) else "",
        "rms mm",
        (np.sqrt((mis**2).sum(1).mean()) * r["mm"]).round(2) if len(mis) else "",
    )
