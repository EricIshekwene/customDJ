"""height of the jog plates: the 60 printed dots, turned freely, laid at height h in each solved photo"""

from hv import *
from scipy.optimize import minimize

RAD = [27.81, 32.03, 36.60, 41.43, 46.41]
ANG = [17.3, 24.3, 29.55, 33.66, 36.89]
P = np.array([(r, a + 30 * k) for k in range(12) for r, a in zip(RAD, ANG)])


def score(n, c, h, a, dx=0, dy=0, full=False):
    r = R[n]
    free = V[n][4]
    t = np.radians(P[:, 1] + a)
    X = c[0] + dx + P[:, 0] * np.sin(t)
    Y = c[1] + dy - P[:, 0] * np.cos(t)
    rings = [(0, 0)] + [(1.6 * np.cos(q), 1.6 * np.sin(q)) for q in np.arange(0, 6.2, np.pi / 4)]
    v = []
    for ox, oy in rings:
        k = (HT - h) / HT
        U = project(r["v"], np.c_[CX + (X + ox - CX) * k, -(CY + (Y + oy - CY) * k), np.full(len(X), h)], r["wh"], free).astype(
            np.float32
        )
        v.append(cv2.remap(r["blur"], U[:, :1], U[:, 1:], cv2.INTER_LINEAR).ravel())
    v = np.array(v, float)
    q = (np.median(v[1:], 0) - v[0]) / (np.median(v[1:], 0) + 20)
    return np.clip(q, -0.1, 0.35).mean()


if __name__ == "__main__":
    res = []
    for n in R:
        px = 1 / R[n]["mm"]
        R[n]["blur"] = cv2.GaussianBlur(R[n]["g"].astype(np.float32), (0, 0), max(0.6, 0.4 * px))
        for j, c in (("l", (63.31, 147.48)), ("r", (290.63, 147.67))):
            g = max((score(n, c, h, a), h, a) for h in np.arange(6.5, 11.6, 0.5) for a in np.arange(0, 30, 0.5))
            f = lambda p: -score(n, c, p[0] * 3, p[1])
            s = minimize(f, [g[1] / 3, g[2]], method="Nelder-Mead", options=dict(xatol=0.003, fatol=1e-5))
            f4 = lambda p: -score(n, c, p[0] * 3, p[1], p[2], p[3])
            s4 = minimize(
                f4,
                [*s.x, 0, 0],
                method="Nelder-Mead",
                options=dict(
                    xatol=0.003,
                    fatol=1e-5,
                    initial_simplex=np.array(
                        [[*s.x, 0, 0], [s.x[0] + 0.3, s.x[1], 0, 0], [s.x[0], s.x[1] + 0.5, 0, 0], [*s.x, 0.4, 0], [*s.x, 0, 0.4]]
                    ),
                ),
            )
            res.append(s.x[0] * 3)
            print(
                f"{n:6s}{j} h {s.x[0]*3:5.2f} turn {s.x[1]:6.2f} score {-s.fun:.3f} | free: h {s4.x[0]*3:5.2f} dx {s4.x[2]:.2f} dy {s4.x[3]:.2f} score {-s4.fun:.3f}",
                flush=True,
            )
    print("median", np.median(res), "mean", np.mean(res), "std", np.std(res))
