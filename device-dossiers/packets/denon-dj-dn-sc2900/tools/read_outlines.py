"""Chains the open strokes of the converted maker drawing into closed outlines -> tools/outlines.json (numbers only).
Run: python read_outlines.py <raw work folder> <out.json>"""

import json, math, sys

W, OUT = sys.argv[1:3]
F = {n: {f["id"]: f for f in json.load(open(f"{W}/{n}.json"))["features"]} for n in ("top", "front", "side", "rear")}
lines = json.load(open(f"{W}/outlines.json"))
r2 = lambda P: [[round(a, 2), round(b, 2)] for a, b in P]


def thin(P, eps=0.03):
    if len(P) < 3:
        return P
    (x0, y0), (x1, y1) = P[0], P[-1]
    L = math.hypot(x1 - x0, y1 - y0)
    D = [abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / L if L > 1e-6 else math.hypot(x - x0, y - y0) for x, y in P]
    i = max(range(len(P)), key=D.__getitem__)
    return [P[0], P[-1]] if D[i] <= eps else thin(P[: i + 1], eps)[:-1] + thin(P[i:], eps)


def chain(S, tol=0.12):
    """greedy: joins strokes end to end; returns closed rings and what stays open"""
    S, rings, left = [list(map(tuple, s)) for s in S if len(s) > 1], [], []
    while S:
        c = S.pop(0)
        while math.dist(c[0], c[-1]) > tol or len(c) < 6:
            best = min(((math.dist(c[-1], s[-k]), i, k) for i, s in enumerate(S) for k in (0, 1)), default=(9, 0, 0))
            if best[0] > tol:
                break
            s = S.pop(best[1])
            c += s[1:] if best[2] == 0 else s[::-1][1:]
        (rings if math.dist(c[0], c[-1]) <= tol and len(c) >= 6 else left).append(c)
    return rings, left


out = {"body": r2(lines["top"])}
sw = [
    f["pts"]
    for f in F["top"].values()
    if f.get("pts") and f["kind"] == "open" and all(math.hypot(x - 163, y - 215) < 29.5 for x, y in f["pts"])
]
rings, left = chain(sw)
print("swirls", len(rings), "open", len(left))
out["swirls"] = [r2(thin(r[: len(r) // 2 + 1], 0.04)[:-1] + thin(r[len(r) // 2 :], 0.04)[:-1]) for r in rings]
for n, box, name in (("front", (96, 18, 230, 37.3), "slot"), ("top", (104, 35, 222, 100), "glass")):
    S = [
        f.get("pts") or [[f["x0"], f["y0"]], [f["x1"], f["y1"]]]
        for f in F[n].values()
        if f["kind"] in ("open", "line") and f["x0"] > box[0] and f["y0"] > box[1] and f["x1"] < box[2] and f["y1"] < box[3]
    ]
    rings, left = chain(S, 0.06)
    big = sorted(
        rings, key=lambda r: -(max(p[0] for p in r) - min(p[0] for p in r)) * (max(p[1] for p in r) - min(p[1] for p in r))
    )[:3]
    for r in big:
        print(name, len(r), [round(f(p[k] for p in r), 2) for k in (0, 1) for f in (min, max)])
    out[name] = r2(thin(big[0][: len(big[0]) // 2 + 1])[:-1] + thin(big[0][len(big[0]) // 2 :])[:-1]) if big else None
json.dump(out, open(OUT, "w"), separators=(",", ":"))
