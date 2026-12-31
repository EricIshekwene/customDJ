"""read_keys.py <top.json> <out.json>: opening, body and top face of every key and pad, read from the line positions of the top drawing.
The guide draws each key with three parallel outlines: the hole in the deck, the side walls and the edge of the top face."""

import json, sys

d = json.load(open(sys.argv[1]))
LAST = 10559  # shapes after this one are the guide's number discs
F = [f for f in d["features"] if f["fill"] is None and f["path"] <= LAST]
V, H = [], []
for f in F:
    p = f.get("pts") or [[f["x0"], f["y0"]], [f["x1"], f["y1"]]]
    for a, b in zip(p, p[1:]):
        if abs(a[0] - b[0]) < 0.03 and abs(a[1] - b[1]) > 2.5:
            V.append(((a[0] + b[0]) / 2, min(a[1], b[1]), max(a[1], b[1])))
        if abs(a[1] - b[1]) < 0.03 and abs(a[0] - b[0]) > 2.5:
            H.append(((a[1] + b[1]) / 2, min(a[0], b[0]), max(a[0], b[0])))


def groups(L):
    o = []
    for v in L:
        if not o or abs(v - o[-1][-1]) > 0.06:
            o.append([v])
        else:
            o[-1].append(v)
    return [sum(q) / len(q) for q in o]


def lines(x, y, w, h):
    """distinct lines on the left, right, rear and front side, from the outside in"""
    out = []
    for L, c, o, a, b in ((V, x, y, w, h), (H, y, x, h, w)):
        for s in (-1, 1):
            out.append(
                groups(
                    sorted(
                        {
                            v[0]
                            for v in L
                            if abs(v[0] - (c + s * a / 2)) < 1.3
                            and v[1] < o + b * 0.3
                            and v[2] > o - b * 0.3
                            and v[2] - v[1] > b * 0.4
                        },
                        key=lambda q: -s * q,
                    )
                )
            )
    return out


K = {}
X3 = (20.98, 44.98, 68.99)
COL = [60.19, 93.0, 125.8, 158.6, 191.41, 224.21, 257.02, 289.82]
ROW = [205.52, 223.52, 241.52, 259.53, 277.53, 295.54, 313.54, 331.54]
for n, c, y in (
    ("play", 0, 58),
    ("stop", 1, 58),
    ("rec", 2, 58),
    ("undo", 0, 75),
    ("load", 1, 75),
    ("save", 2, 75),
    ("matrix", 0, 92),
    ("clip", 1, 92),
    ("mixer", 2, 92),
    ("navigate", 0, 109),
    ("shift", 0, 126),
    ("menu", 2, 30),
):
    K[n] = (X3[c], y, 21.6, 14.6)
for n, x, y in (("minus", 293.02, 75), ("plus", 317.02, 75), ("assign_a", 293.02, 92), ("assign_b", 317.02, 92)):
    K[n] = (x, y, 21.6, 14.6)
for n, y, h in (
    ("knobs", 183.5, 15.6),
    ("launch_mode", 205.52, 15.6),
    ("note", 223.52, 15.6),
    ("step_seq", 241.53, 15.6),
    ("select", 256.5, 8.6),
    ("edit", 267.1, 8.6),
    ("copy", 277.65, 8.6),
    ("delete", 288.2, 8.6),
    ("arp", 301.29, 11.1),
    ("tap_tempo", 314.79, 11.1),
    ("mute", 327.9, 8.6),
    ("solo", 338.4, 8.6),
    ("rec_arm", 348.95, 8.6),
    ("clip_stop", 359.5, 8.6),
):
    K[n] = (24.79, y, 25.6, h)
for i, y in enumerate(ROW):
    K[f"scene_{i + 1}"] = (325.22, y, 25.6, 15.6)
K["master"], K["stop_all"] = (325.22, 347.04, 25.6, 9.6), (325.22, 359.55, 25.6, 9.6)
for r, y in enumerate(ROW):
    for c, x in enumerate(COL):
        K[f"pad_{r + 1}_{c + 1}"] = (x, y, 30.4, 15.6)
for c, x in enumerate(COL):
    K[f"track_{c + 1}"], K[f"assign_{c + 1}"] = (x, 347.04, 30.4, 9.6), (x, 359.55, 30.4, 9.6)
out = {}
for n, q in K.items():
    S = lines(*q)
    m = [len(s) for s in S]
    if min(m) < 2:
        print("LOOK AT", n, S)
    e = dict(x=round((S[0][0] + S[1][0]) / 2, 2), y=round((S[2][0] + S[3][0]) / 2, 2))
    for i, k in enumerate(("opening", "body", "top")):
        a = [s[min(i, len(s) - 1)] if i < 2 else s[-1] for s in S]
        e[k] = [round(a[1] - a[0], 2), round(a[3] - a[2], 2)]
    e["lines"] = [[round(v, 2) for v in s] for s in S]
    out[n] = e
json.dump(out, open(sys.argv[2], "w"), indent=0)
print(len(out), "keys and pads")
