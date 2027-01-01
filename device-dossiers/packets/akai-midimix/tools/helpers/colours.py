import json, cv2, numpy as np

T = json.load(open("/home/user/raw/akai-midimix/work/tops.json"))
hx = lambda b: "#%02x%02x%02x" % tuple(int(round(v)) for v in b[::-1])
for k in ("T1", "T2"):
    im = cv2.imread(T[k]["file"])
    M = np.array(T[k]["M"])
    print(k, M.shape, M.round(3).tolist())

    def at(x, y, r=2):
        q = M @ np.array([x, y, 1.0])
        q = q[:2] / (q[2] if len(q) > 2 else 1)
        u, v = int(round(q[0])), int(round(q[1]))
        return hx(np.median(im[max(0, v - r) : v + r + 1, u - r : u + r + 1].reshape(-1, 3), axis=0))

    for n, x, y in (
        ("mute key", 19.08, 119.5),
        ("mute3", 69.29, 119.5),
        ("solo", 219.92, 119.5),
        ("arm1", 19.08, 135.96),
        ("arm3", 69.29, 135.96),
        ("send", 219.92, 28.1),
        ("bankL", 219.92, 60.27),
        ("bankR", 219.92, 92.42),
        ("case", 120, 103),
        ("case2", 208, 40),
        ("case3", 6, 100),
        ("well floor", 14.4, 151.5),
        ("well floor2", 14.4, 175),
        ("knob top", 19.08, 30.5),
        ("knob skirt", 25.4, 28.1),
    ):
        print(n, at(x, y), end="  ")
    print()
    # mute lines width: vertical profile averaged
    x0, x1 = 26, 37
    ys = np.arange(115.5, 123.5, 0.05)
    S = []
    for y in ys:
        q = M @ np.array([[x, y, 1.0] for x in np.linspace(x0, x1, 60)]).T
        q = q[:2] / (q[2] if len(q) > 2 else 1)
        S.append(
            cv2.remap(
                cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), q[0].astype(np.float32), q[1].astype(np.float32), cv2.INTER_LINEAR
            ).mean()
        )
    S = np.array(S)
    b = np.median(S)
    for a, c in ((116.5, 119.4), (119.6, 122.5)):
        w = (ys > a) & (ys < c)
        print(
            "line at",
            (ys[w] * (S[w] - b)).sum() / (S[w] - b).sum(),
            "integral/255-base",
            ((S[w] - b).sum() * 0.05 / (250 - b)),
            "peak",
            S[w].max(),
            b,
        )
C = json.load(open("/home/user/raw/akai-midimix/work/cams.json"))


def patch(f, u, v, r=3):
    im = cv2.imread("/home/user/raw/akai-midimix/photo/" + f)
    return hx(np.median(im[v - r : v + r + 1, u - r : u + r + 1].reshape(-1, 3), axis=0))


print(
    "red R1",
    patch("gear4music_preview_1_58b300.jpg", 600, 648),
    "red used",
    patch("audiofanzine_akai-professional-midimix-6699544.jpg", 488, 720),
    "black used wall",
    patch("audiofanzine_akai-professional-midimix-6699544.jpg", 440, 700),
    "top used",
    patch("audiofanzine_akai-professional-midimix-6699544.jpg", 330, 600),
    "key used",
    patch("audiofanzine_akai-professional-midimix-6699544.jpg", 196, 1810),
    "keys 9af",
    [patch("marktplaats_9af94cbb-5962-45d8-87e0-188ca9e9944d.jpg", u, v) for u, v in ((184, 1147), (1034, 769), (630, 1227))],
)
