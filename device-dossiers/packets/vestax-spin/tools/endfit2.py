"""lean and lower round of the rear and of the front wall, fitted to the outline of the case in both photos of the ends"""

from fchk import *

ob = {n: edges(n) for n in E}


def wall(a, b, c):
    def f(z):
        z = np.asarray(z, float)
        i = a * (30.2 - z) / 27.6
        t = np.clip((2.6 + c - z) / c, 0, 1)
        return i + b * (1 - np.sqrt(1 - t * t))

    return f


def res(p, full=False):
    o = []
    for n in E:
        L, Q = hullrow(n, wall(*p[:3]), wall(*p[3:6]), ob[n][:, 0])
        m = L < 1e8
        o.append(np.clip(np.r_[(L - ob[n][:, 1])[m], (Q - ob[n][:, 2])[m]], -25, 25) * R[n]["mm"])
    a = np.concatenate(o)
    return a if full else np.r_[a, 0.05 * (p - p0)]


p0 = np.array([3, 12, 8, 6, 12, 8.0])
s = least_squares(
    res, p0, loss="soft_l1", f_scale=0.4, diff_step=0.02, bounds=([0, 1, 1, 0, 1, 1], [20, 30, 20, 20, 30, 20]), max_nfev=40
)
e = res(s.x, True)
print(s.x.round(2), "rms %.2f" % np.sqrt((e**2).mean()), "max %.1f" % abs(e).max())
z = np.array([2.6, 3, 3.5, 4.5, 5.65, 6.8, 7.9, 9, 10.1, 11.25, 12.35, 14.7, 19.1, 23.5, 30.2])
print("rear ", np.c_[z, wall(*s.x[:3])(z).round(1)].tolist())
print("front", np.c_[z, wall(*s.x[3:])(z).round(1)].tolist())
print("ends ", ends(z).round(1).tolist())
L = []
for n in E:
    im = cv2.convertScaleAbs(R[n]["im"], alpha=1.3, beta=15)
    im = cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    mk = np.zeros(im.shape[:2], np.uint8)
    for zz in np.arange(2.6, 30.3, 0.4):
        U = project(R[n]["v"], outline(zz, wall(*s.x[:3])(zz), wall(*s.x[3:])(zz), ends(zz)), R[n]["wh"], V[n][4])
        cv2.fillPoly(mk, [np.round(U * 2).astype(np.int32)], 255)
    cs, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(im, cs, -1, (0, 0, 255), 1)
    L.append(np.hstack([im[1240:1500, 60:760], im[1240:1500, 1700:2400]]))
cv2.imwrite(RAW + "work/endfit.png", np.vstack(L))
