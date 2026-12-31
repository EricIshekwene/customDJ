"""words.py: every printed word and sign of p.4 with its box in mm (cap height from the letters with a flat foot), white boxes with their letters and corner radius, and the outlines of the signs"""

import sys, json

sys.path.insert(0, "/home/user/packets/akai-fire/tools/helpers")
sys.argv = ["x"]
from mmlist import ALL

by = {}
for r in ALL:
    by.setdefault(r["path"], []).append(r)


def un(L):
    return [min(b[0] for b in L), min(b[1] for b in L), max(b[2] for b in L), max(b[3] for b in L)]


W = {
    "VOLUME a": (9076, 9081),
    "VOLUME b": (9082, 9087),
    "PAN b": (9088, 9090),
    "PAN a": (9091, 9093),
    "LOW EQ": (9094, 9098),
    "FILTER": (9099, 9104),
    "HIGH EQ": (9105, 9110),
    "RESONANCE": (9111, 9119),
    "CHANNEL": (9120, 9126),
    "MIXER": (9127, 9131),
    "USER 1": (9132, 9136),
    "USER 2": (9137, 9141),
    "MUTE": (9146, 9149),
    "PATTERN": (9150, 9156),
    "BROWSER": (9159, 9165),
    "GRID": (9166, 9169),
    "PATTERN/": (9172, 9179),
    "SONG": (9180, 9183),
    "SELECT": (9187, 9192),
    "STEP": (9213, 9216),
    "NOTE": (9217, 9220),
    "DRUM": (9221, 9224),
    "PERFORM": (9225, 9231),
    "ALT": (9248, 9250),
    "AKAI": (9193, 9195),
    "PROF": (9196, 9207),
    "FIRE": (9208, 9211),
    "FRUIT": (9212, 9212),
}
print("WORDS")
for w, (a, b) in W.items():
    G = [un([r["box"] for r in by[p]]) for p in range(a, b + 1) if p in by]
    flat = min(G, key=lambda g: (round(g[3] - g[1], 2)) if w not in ("PATTERN/",) else -g[0] * 0 + (g[3] - g[1]))
    u = un(G)
    print("  %-10s [%.2f, %.2f, %.2f, %.2f]   flat letters y %.2f..%.2f" % (w, *u, flat[1], flat[3]), len(G))
print("BOXES")
for w, p in {
    "SOLO": 9145,
    "METRONOME": 9235,
    "ACCENT": 9237,
    "SNAP": 9238,
    "TAP": 9243,
    "OVERVIEW": 9246,
    "SHIFT": 9247,
    "WAIT": 9252,
    "COUNTDOWN": 9256,
    "LOOP REC": 9261,
}.items():
    R = sorted(by[p], key=lambda r: -(r["box"][2] - r["box"][0]))
    o, L = R[0], R[1:]
    pts = o.get("pts") or o.get("mid")
    x0, y0, x1, y1 = o["box"]
    top = [q[0] for q in pts if abs(q[1] - y0) < 0.02] if o["kind"] == "area" else []
    print(
        "  %-10s box [%.2f, %.2f, %.2f, %.2f] %s  flat top edge %s  letters"
        % (w, *o["box"], o["kind"], "%.2f..%.2f" % (min(top), max(top)) if top else "-"),
        "[%.2f, %.2f, %.2f, %.2f]" % tuple(un([r["box"] for r in L])),
        len(L),
    )


def thin(P, eps=0.03):
    import math

    def go(P):
        if len(P) < 3:
            return P
        (a, b), (c, d) = P[0], P[-1]
        L = math.hypot(c - a, d - b) or 1e-9
        k, m = max(
            (
                (
                    i,
                    (
                        abs((c - a) * (b - P[i][1]) - (a - P[i][0]) * (d - b)) / L
                        if L > 1e-6
                        else math.hypot(P[i][0] - a, P[i][1] - b)
                    ),
                )
                for i in range(1, len(P) - 1)
            ),
            key=lambda t: t[1],
        )
        return [P[0], P[-1]] if m < eps else go(P[: k + 1])[:-1] + go(P[k:])

    k = max(range(len(P)), key=lambda i: math.hypot(P[i][0] - P[0][0], P[i][1] - P[0][1]))
    return go(P[: k + 1])[:-1] + go(P[k:])


print("SIGNS")
for w, p in {
    "pad mark": 9288,
    "up": 9157,
    "down": 9158,
    "right": 9170,
    "left": 9171,
    "play": 9184,
    "stop": 9185,
    "rec": 9186,
}.items():
    for r in by[p]:
        P = r.get("pts") or r.get("mid")
        print(" ", w, r["kind"], [round(v, 2) for v in r["box"]], [[round(a, 2), round(b, 2)] for a, b in thin(P, 0.02)][:40])
