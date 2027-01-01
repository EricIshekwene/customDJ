"""heights over the printing: a patch of the maker's top picture is laid at height h, projected into each solved photo and compared"""

from views import *
import pickle, os

HT = 1262.0
CX, CY = 177.0, 120.8


def solve():
    f = RAW + "work/views.pkl"
    if os.path.exists(f):
        return pickle.load(open(f, "rb"))
    r = {n: go(n) for n in V}
    pickle.dump(r, open(f, "wb"))
    return r


def sample(r, n, x, y, w, d, h, s=5.44, ox=0, oy=0):
    """photo n sampled where the seen patch lies if it is at height h"""
    free = V[n][4]
    xs = np.arange(-w / 2, w / 2, 1 / s) + x
    ys = np.arange(-d / 2, d / 2, 1 / s) + y
    X, Y = np.meshgrid(xs, ys)
    k = (HT - h) / HT
    Xt = CX + (X - CX) * k + ox
    Yt = CY + (Y - CY) * k + oy
    U = (
        project(r["v"], np.c_[Xt.ravel(), -Yt.ravel(), np.full(X.size, h)], r["wh"], free)
        .reshape(X.shape + (2,))
        .astype(np.float32)
    )
    return cv2.remap(r["sm"], U[..., 0], U[..., 1], cv2.INTER_LINEAR)


def gr(a, sg=1.0):
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), sg)
    return np.hypot(cv2.Sobel(a, cv2.CV_32F, 1, 0), cv2.Sobel(a, cv2.CV_32F, 0, 1))


def tpatch(x, y, w, d, s=5.44):
    xs = (np.arange(-w / 2, w / 2, 1 / s) + x + PAD) * PP
    ys = (np.arange(-d / 2, d / 2, 1 / s) + y + PAD) * PP
    X, Y = np.meshgrid(xs.astype(np.float32), ys.astype(np.float32))
    return cv2.remap(cv2.GaussianBlur(TOP, (0, 0), 1.0), X, Y, cv2.INTER_LINEAR)


def ncc(a, b):
    a = a - a.mean()
    b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9))


def curve(R, n, p, hs):
    t = gr(tpatch(*p))
    return np.array([ncc(t, gr(sample(R[n], n, *p, h))) for h in hs])


def peak(hs, c):
    i = int(np.argmax(c))
    if 0 < i < len(c) - 1:
        a, b, d = c[i - 1 : i + 2]
        return hs[i] + 0.5 * (a - d) / (a - 2 * b + d) * (hs[1] - hs[0]), c[i]
    return hs[i], c[i]


R = solve()
for n, r in R.items():
    r["sm"] = r["g"]
if __name__ == "__main__":
    hs = np.arange(-1.5, 3.6, 0.1)
    P = dict(
        print_up=(144.6, 12, 21, 5),
        print_sh=(176.4, 62.6, 12, 4),
        print_ch=(164, 154, 10, 60),
        print_l=(36, 229.1, 27, 6),
        play_l=(36.05, 218.2, 24.5, 14.6),
        set_l=(67.6, 218.1, 21, 11),
        jump_l=(93.65, 218.07, 21, 11),
        play_r=(261.7, 218.2, 24.5, 14.6),
        set_r=(293.4, 218, 21, 11),
        jump_r=(319.4, 218, 21, 11),
        scratch_l=(128.9, 95.5, 21, 11),
        cue_l=(154.9, 95.5, 21, 11),
        cue_r=(198.8, 95.5, 21, 11),
        scratch_r=(224.9, 95.5, 21, 11),
        auto_l=(70.17, 42.99, 17, 7),
        inout_l=(70.05, 58.88, 17, 7),
        fx_l=(70.1, 75.2, 17, 7),
        auto_r=(283.5, 43.1, 17, 7),
        automix=(176.75, 19.4, 17, 7),
        mic=(144.8, 20.3, 8, 8),
        rec=(208.8, 20.3, 8, 8),
        cross=(176.7, 47.4, 27, 27),
        status=(176.87, 95.66, 11, 11),
        sync_l=(31.85, 76.07, 15, 7),
    )
    for k, p in P.items():
        cs = []
        o = []
        for n in R:
            try:
                c = curve(R, n, p, hs)
            except Exception:
                continue
            h, s = peak(hs, c)
            if s > 0.45:
                cs.append(c)
            o.append(f"{n} {h:5.2f}({s:.2f})")
        a = peak(hs, np.mean(cs, 0)) if cs else (9, 0)
        print(f"{k:9s} all {a[0]:5.2f} ({a[1]:.2f})  " + " ".join(o))
