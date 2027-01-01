"""height of flat keys from one solved picture: the far edge of the key top (away from the camera) is found on the picture and compared with
its place on the drawing; heights.py <camera.json> <straightened picture> <type> ..."""

import json, sys, cv2, numpy as np

c = json.load(open(sys.argv[1]))
im = cv2.imread(sys.argv[2]).astype(np.float32).max(2)
R = np.array(c["rotation"])
C = np.array(c["camera_position_mm"])
f = c["focal_px"]
cc = np.array(c["centre_px"])
H = 29.7


def px(x, y, h):
    v = R @ (
        np.stack(
            [np.asarray(x, float) - 212, 126.5 - np.asarray(y, float), np.broadcast_to(H + np.asarray(h, float), np.shape(x))]
        )
        - C[:, None]
    )
    return (cc[:, None] + f * v[:2] / v[2]).astype(np.float32)


cam = np.array([C[0] + 212, 126.5 - C[1], C[2] - H])
D = json.load(open("/home/user/packets/akai-apc40-mkii/dossier.json"))["top_panel"]["controls"]
out = {}
for k in D:
    if sys.argv[3:] and k["part"] not in sys.argv[3:]:
        continue
    if "w" not in k or "d" not in k:
        continue
    w, d = (k.get("w"), k.get("d"))
    for ax in (0, 1):
        a = np.array([k["x"], k["y"]])
        s = np.sign(a[ax] - cam[ax])
        half = (w, d)[ax] / 2
        other = (w, d)[1 - ax]
        edge = a[ax] + s * half
        tan = (edge - cam[ax]) / cam[2]
        if abs(tan) < 0.3:
            continue
        got = []
        t = np.arange(-2.5, 2.5, 0.05)
        for u in np.linspace(-0.3, 0.3, 9) * other:
            q = np.zeros((2, t.size))
            q[ax] = edge + s * t
            q[1 - ax] = a[1 - ax] + u
            p = px(q[0], q[1], 0.0)
            if p.min() < 3 or p[0].max() > im.shape[1] - 4 or p[1].max() > im.shape[0] - 4:
                continue
            v = cv2.remap(im, p[0][None], p[1][None], cv2.INTER_LINEAR)[0]
            g = -np.gradient(np.convolve(np.pad(v, 3, "edge"), np.ones(7) / 7, "valid"))
            i = int(np.argmax(g))
            if g[i] < 1.2 or i in (0, t.size - 1):
                continue
            got.append(t[i] / abs(tan))
        if len(got) > 4:
            out.setdefault((k["part"], "xy"[ax] + ("+" if s > 0 else "-")), []).append(float(np.median(got)))
for k, v in sorted(out.items()):
    a = np.array(v)
    print(k, len(a), "median", round(float(np.median(a)), 2), "middle half", np.percentile(a, [25, 75]).round(2))
