"""jog plates: place and height from the 60 dots of both plates in five solved photos"""

from marks import *
from scipy.optimize import least_squares
import itertools

ob = []
P0 = dict(l=64.15, r=289.85)
for n, r in R.items():
    for j, t in zip("lr", TURN[n]):
        for i in range(12):
            for q, a in zip(RAD, ANG):
                b = np.radians(a + 30 * i + t)
                x = P0[j] + q * np.sin(b)
                y = 147.35 - q * np.cos(b)
                u = project(r["v"], np.array([[x, -y, JT]]), r["wh"], V[n][4])[0]
                s = spot(r["g"], u, 0.75 / r["mm"])
                if s is not None:
                    ob.append((n, j, q, a + 30 * i, s))
print(len(ob))
keys = [(n, j) for n in R for j in "lr"]


def res(p, use, rad=False):
    o = []
    for n, j, q, a, s in ob:
        if n not in use:
            continue
        b = np.radians(a + p[4 + keys.index((n, j))])
        cx = p[0] if j == "l" else p[1]
        o.append((cx + q * np.sin(b), -(p[2] - q * np.cos(b)), p[3], n, s))
    e = []
    for n in use:
        X = np.array([x[:3] for x in o if x[3] == n])
        S = np.array([x[4] for x in o if x[3] == n])
        e.append(((project(R[n]["v"], X, R[n]["wh"], V[n][4]) - S) * R[n]["mm"]).ravel())
    return np.concatenate(e)


p0 = np.r_[64.15, 289.85, 147.35, 9.1, np.array([TURN[n] for n in R]).ravel()]
for use in [list(R)] + [[n for n in R if n != m] for m in R] + [[n] for n in R]:
    s = least_squares(res, p0, args=(use,), loss="soft_l1", f_scale=0.3)
    e = res(s.x, use).reshape(-1, 2)
    print(
        use,
        "xl %.2f xr %.2f y %.2f h %.2f" % tuple(s.x[:4]),
        "rms %.2f" % np.sqrt((e**2).sum(1).mean()),
        s.x[4:].round(1).tolist() if len(use) == 5 else "",
    )
