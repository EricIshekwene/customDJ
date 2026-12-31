"""undercam.py: camera of the underside photo from places known by the drawings and the front pictures; then feet, screw wells and labels in mm"""

import numpy as np, cv2, json
from scipy.optimize import least_squares

C = (549.5, 550.0)
# (x, y, z) mm -> pixel: letters on the front wall (y = 166 - lean), crease of the slanted front edge, joint
wy = lambda z: 166 - max(0, (z - 10.307) * 0.254 / 14.545)
known = [
    ((262.3, wy(14.1), 14.1), (222.1, 791.0), 1),
    ((262.3, wy(19.9), 19.9), (222.1, 800.4), 1),
    ((300.1, wy(17), 17.0), (96.0, 795.2), 1),
    ((36.95, wy(18.3), 18.3), (957.0, 807.0), 1),
    ((7.54, wy(14.1), 14.1), (1056.4, 799.5), 1),
    ((7.6, wy(15.6), 15.6), (1055.0, 803.6), 1),
    ((36.95, wy(21.2), 21.2), (956.6, 811.0), 1),
    ((311.5, 161.5, 3.76), (56.4, 760.7), 1),
    ((4.5, 161.5, 3.76), (1071.4, 770.4), 1),
    ((25.0, 25.0, 3.76), (173.3, 409.6), 1),
    ((291.0, 25.0, 3.76), None, 1),
]
feet = {"25,25": (959.7, 416.5), "291,25": (173.3, 409.6), "25,141": (993.2, 709.2), "291,141": (130.8, 700.4)}
P3 = [k[0] for k in known[:9]] + [tuple(map(float, k.split(","))) + (3.76,) for k in feet]
P2 = [k[1] for k in known[:9]] + list(feet.values())
P3, P2 = np.array(P3), np.array(P2)
w = np.r_[np.ones(9), np.ones(4)]
FL = np.array([1, -1, 1.0])  # x right, y to the player, z up is left-handed: y is turned round for the camera


def proj(q, X):
    K = np.array([[q[6], 0, C[0]], [0, q[6], C[1]], [0, 0, 1.0]])
    return cv2.projectPoints((np.asarray(X, float) * FL).reshape(-1, 1, 3), q[:3], q[3:6], K, None)[0].reshape(-1, 2)


def solve():
    best = None
    for f in (900.0, 1300.0, 1800.0):
        K = np.array([[f, 0, C[0]], [0, f, C[1]], [0, 0, 1.0]])
        ok, r, t = cv2.solvePnP(P3 * FL, P2, K, None, flags=cv2.SOLVEPNP_SQPNP)
        s = least_squares(
            lambda q: ((proj(q, P3) - P2) * w[:, None]).ravel(), np.r_[r.ravel(), t.ravel(), f], loss="soft_l1", f_scale=1.0
        )
        if best is None or s.cost < best.cost:
            best = s
    return best.x


def back(q, uv, z):
    """pixel -> x, y on the level z"""
    K = np.array([[q[6], 0, C[0]], [0, q[6], C[1]], [0, 0, 1.0]])
    R = cv2.Rodrigues(q[:3])[0]
    c = -R.T @ q[3:6]
    d = R.T @ np.linalg.inv(K) @ np.r_[uv, 1.0]
    k = (z - c[2]) / d[2]
    return ((c + k * d) * FL)[:2]


if __name__ == "__main__":
    q = solve()
    R = cv2.Rodrigues(q[:3])[0]
    c = -R.T @ q[3:6]
    e = np.hypot(*(proj(q, P3) - P2).T)
    print("f %.0f px, camera at x %.0f y %.0f z %.0f" % (q[6], *(c * FL)))
    print("miss px", np.round(e, 2))
    np.save("/home/user/raw/akai-fire/work/undercam.npy", q)
    W = dict(
        rear=[(127.35, 371.31), (441.59, 373.98), (685.58, 376.4), (978.29, 378.95)],
        inner_rear=[(333.69, 452.86), (795.03, 457.29)],
        ends=[(94.59, 569.21), (1034.5, 580.64)],
        inner_front=[(311.85, 684.17), (808.83, 689.63)],
        front=[(63.32, 752.61), (393.11, 754.02), (695.03, 757.3), (1059.56, 763.33)],
    )
    for k, L in W.items():
        print(k, [tuple(np.round(back(q, u, 3.76), 2)) for u in L])
    print("feet", {k: tuple(np.round(back(q, u, 3.76), 2)) for k, u in feet.items()})
    print("corners rear", np.round(back(q, (111.4, 362.1), 3.76), 2), np.round(back(q, (1025.7, 370.4), 3.76), 2))
    lab = dict(
        barcode=[(807, 212), (1185, 217), (1185, 282), (806, 277)],
        caution=[(779, 288), (1190, 292), (1191, 518), (767, 513)],
        small=[(765, 520), (934, 522), (935, 559), (763, 557)],
    )
    for k, L in lab.items():
        print(k, [tuple(np.round(back(q, (20 + a / 1.8, 330 + b / 1.8), 3.76), 2)) for a, b in L])
