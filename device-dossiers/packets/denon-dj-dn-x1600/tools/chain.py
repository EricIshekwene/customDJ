"""Join the loose pieces of line of a converted drawing end to end, so that knobs, keys and caps become whole outlines.

   python chain.py <in.json> <out.json> [gap in mm]
The DN-X1700 manual draws every circle and key as many separate strokes; a shape is only measurable once they are joined. Shapes that are
already closed are kept with their own ids (F..), joined ones get new ids (C..). Every closed or arc-like outline also gets its best circle.
"""

import json, math, sys, collections
import numpy as np


def circle(P):
    A = np.c_[2 * P, np.ones(len(P))]
    b = (P**2).sum(1)
    s, *_ = np.linalg.lstsq(A, b, rcond=None)
    r = math.sqrt(max(s[2] + s[0] ** 2 + s[1] ** 2, 0))
    e = np.abs(np.hypot(P[:, 0] - s[0], P[:, 1] - s[1]) - r)
    return s[0], s[1], r, float(e.max())


def main():
    d = json.load(open(sys.argv[1]))
    gap = float(sys.argv[3]) if len(sys.argv) > 3 else 0.03
    F = d["features"]
    done, loose = [], collections.defaultdict(list)
    for f in F:
        if f["closed"] or f["fill"]:
            done.append(f)
        else:
            loose[(f["pen"], f["stroke"])].append(f)
    n = 0
    for key, L in loose.items():
        ends = collections.defaultdict(list)
        cell = lambda p: (round(p[0] / gap), round(p[1] / gap))
        for i, f in enumerate(L):
            for e in (0, -1):
                ends[cell(f["pts"][e])].append((i, e))

        def near(p):
            cx, cy = cell(p)
            return [
                (i, e)
                for ax in (-1, 0, 1)
                for ay in (-1, 0, 1)
                for i, e in ends.get((cx + ax, cy + ay), ())
                if math.dist(L[i]["pts"][e], p) <= gap
            ]

        used = set()
        for i, f in enumerate(L):
            if i in used:
                continue
            used.add(i)
            P = [list(p) for p in f["pts"]]
            members = [f["id"]]
            for side in (1, 0):  # grow at the end, then at the start
                while True:
                    tip = P[-1] if side else P[0]
                    c = {j for j, e in near(tip)} - used
                    if len(c) != 1:
                        break
                    j = c.pop()
                    Q = [list(p) for p in L[j]["pts"]]
                    used.add(j)
                    members.append(L[j]["id"])
                    if math.dist(Q[-1], tip) < math.dist(Q[0], tip):
                        Q.reverse()
                    P = P + Q[1:] if side else Q[:0:-1] + P
            A = np.array(P)
            lo, hi = A.min(0), A.max(0)
            closed = math.dist(P[0], P[-1]) <= gap * 1.5 and len(P) > 3
            g = dict(
                id=f"C{n}",
                kind="shape" if closed else ("line" if len(P) == 2 else "open"),
                x=round(float(lo[0] + hi[0]) / 2, 3),
                y=round(float(lo[1] + hi[1]) / 2, 3),
                w=round(float(hi[0] - lo[0]), 3),
                h=round(float(hi[1] - lo[1]), 3),
                x0=round(float(lo[0]), 3),
                x1=round(float(hi[0]), 3),
                y0=round(float(lo[1]), 3),
                y1=round(float(hi[1]), 3),
                closed=closed,
                fill=None,
                stroke=f["stroke"],
                pen=f["pen"],
                made_of=members,
            )
            if len(P) >= 6:
                cx, cy, r, e = circle(A)
                if e < max(0.05, 0.012 * r) and r < 60:
                    a = np.unwrap(np.arctan2(A[:, 1] - cy, A[:, 0] - cx))
                    turn = math.degrees(abs(a[-1] - a[0]))
                    g["circle"] = dict(x=round(cx, 3), y=round(cy, 3), dia=round(2 * r, 3), off=round(e, 3), turn_deg=round(turn))
                    if closed or turn > 330:
                        g["kind"] = "circle"
                        g["dia"] = round(2 * r, 3)
            g["pts"] = [[round(float(a), 3), round(float(b), 3)] for a, b in P]
            done.append(g)
            n += 1
    d["features"] = done
    json.dump(d, open(sys.argv[2], "w"))
    print(
        sys.argv[2],
        len(F),
        "->",
        len(done),
        "shapes,",
        sum(1 for f in done if f["id"][0] == "C" and f["closed"]),
        "joined outlines are closed",
        dict(collections.Counter(f["kind"] for f in done)),
    )


main()
