"""The shapes of the Akai Force in the words of the kit's SHAPES.md. Every function gives the list for profile.solids.

Axes of a piece: x right, y toward the player, z up from its own base. A piece on a wall is seen from outside that wall: x right, y down,
z out of the wall; things inside the wall have a negative z. No size is made up here: all numbers come in from packet.py."""

import math

rad = math.radians


def r2(v):
    """rounds every number in lists and dicts to 0.01 mm"""
    if isinstance(v, dict):
        return {k: (v[k] if k in ("axis",) else r2(v[k])) for k in v}
    if isinstance(v, (list, tuple)):
        return [r2(q) for q in v]
    return round(float(v), 2) + 0.0 if isinstance(v, (int, float)) and not isinstance(v, bool) else v


def unit(*v):
    n = math.sqrt(sum(q * q for q in v))
    return [round(q / n, 5) + 0.0 for q in v]


# ---- outlines -------------------------------------------------------------------------------------------------------------
def arc(cx, cy, r, a0, a1, n=6):
    return [
        [cx + r * math.cos(rad(a0 + (a1 - a0) * i / n)), cy + r * math.sin(rad(a0 + (a1 - a0) * i / n))] for i in range(n + 1)
    ]


def rect(w, d, r=0.0, x=0.0, y=0.0, n=4):
    """rounded rectangle seen from above"""
    if r < 0.02:
        return [[x - w / 2, y - d / 2], [x + w / 2, y - d / 2], [x + w / 2, y + d / 2], [x - w / 2, y + d / 2]]
    r = min(r, w / 2 - 1e-3, d / 2 - 1e-3)
    P = []
    for cx, cy, a in (
        (w / 2 - r, -d / 2 + r, -90),
        (w / 2 - r, d / 2 - r, 0),
        (-w / 2 + r, d / 2 - r, 90),
        (-w / 2 + r, -d / 2 + r, 180),
    ):
        P += arc(x + cx, y + cy, r, a, a + 90, n)
    return P


def circle(dia, x=0.0, y=0.0, n=36):
    return [[x + dia / 2 * math.cos(2 * math.pi * i / n), y + dia / 2 * math.sin(2 * math.pi * i / n)] for i in range(n)]


def turned(P, deg, x=0.0, y=0.0):
    """clockwise seen from above, then moved"""
    c, s = math.cos(rad(deg)), math.sin(rad(deg))
    return [[a * c - b * s + x, a * s + b * c + y] for a, b in P]


def slot(length, wide, deg=0.0, x=0.0, y=0.0, n=4):
    """a slot with round ends, its length along x before it is turned"""
    a, r = length / 2 - wide / 2, wide / 2
    return turned(arc(a, 0, r, -90, 90, n) + arc(-a, 0, r, 90, 270, n), deg, x, y)


def fillet(P, r, n=3):
    """rounds the corners of an outline; r: one radius or one for each corner"""
    R, out, m = r if isinstance(r, (list, tuple)) else [r] * len(P), [], len(P)
    for i, (x, y) in enumerate(P):
        (ax, ay), (bx, by) = P[i - 1], P[(i + 1) % m]
        ua, ub = (ax - x, ay - y), (bx - x, by - y)
        la, lb = math.hypot(*ua), math.hypot(*ub)
        ua, ub = (ua[0] / la, ua[1] / la), (ub[0] / lb, ub[1] / lb)
        half = math.acos(max(-1, min(1, ua[0] * ub[0] + ua[1] * ub[1]))) / 2
        if R[i] < 0.02 or half > rad(89.5):
            out.append([x, y])
            continue
        t = min(R[i] / math.tan(half), 0.49 * la, 0.49 * lb)
        q = t * math.tan(half)
        mid = (ua[0] + ub[0], ua[1] + ub[1])
        lm = math.hypot(*mid)
        cx, cy = x + mid[0] / lm * q / math.sin(half), y + mid[1] / lm * q / math.sin(half)
        a0, a1 = math.atan2(y + ua[1] * t - cy, x + ua[0] * t - cx), math.atan2(y + ub[1] * t - cy, x + ub[0] * t - cx)
        d = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [[cx + q * math.cos(a0 + d * k / n), cy + q * math.sin(a0 + d * k / n)] for k in range(n + 1)]
    return out


def grown(P, by):
    """an outline with every side moved outwards"""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1]))
    s, out = (1 if area > 0 else -1), []
    for i, p in enumerate(P):
        a, b = P[i - 1], P[(i + 1) % len(P)]
        e, f = (p[0] - a[0], p[1] - a[1]), (b[0] - p[0], b[1] - p[1])
        le, lf = math.hypot(*e), math.hypot(*f)
        n1, n2 = (s * e[1] / le, -s * e[0] / le), (s * f[1] / lf, -s * f[0] / lf)
        k = by / max(0.2, 1 + n1[0] * n2[0] + n1[1] * n2[1])
        out.append([p[0] + (n1[0] + n2[0]) * k, p[1] + (n1[1] + n2[1]) * k])
    return out


def centred(P):
    x, y = [q[0] for q in P], [q[1] for q in P]
    mx, my = (min(x) + max(x)) / 2, (min(y) + max(y)) / 2
    return [[a - mx, b - my] for a, b in P]


def together(L, h, **kw):
    """one cutter for many openings: the first outline in xy, the others in holes; none lies inside another, so each one is a body of its own"""
    return dict(xy=L[0], holes=L[1:], h=h, cut=True, **kw)


# ---- keys, pads ------------------------------------------------------------------------------------------------------------
def edge(h, e):
    """side of a key: upright, with a round top edge of radius e"""
    return [[0, 0], [0, h - e], [0.3 * e, h - 0.3 * e], [e, h]]


def cut_plan(P, h, e, r=1.0, slope=None):
    """a key or pad with its own outline; slope: (fold, tip, drop, along) lets the end from fold to tip fall by drop"""
    L = [dict(xy=fillet(centred(P), r), h=h, round=e)]
    if slope:
        fold, tip, drop, along = slope
        a, mid = math.atan2(drop, tip - fold), (fold + tip) / 2
        at, axis = (
            ([mid, 0, h - drop / 2], unit(math.sin(a), 0, math.cos(a)))
            if along == "x"
            else ([0, mid, h - drop / 2], unit(0, math.sin(a), math.cos(a)))
        )
        L.append(dict(box=[40, 40, 6], at=at, axis=axis, cut=True))
    return r2(L)


# ---- knobs -------------------------------------------------------------------------------------------------------------------
def v_grooves(first, step, n, r0, z0, r1, z1, wide, deep, skip=()):
    """V grooves down the side of a cap; their floor runs from (r0, z0) below to (r1, z1) above"""
    L, (dr, dz) = [], (r1 - r0, z1 - z0)
    long, k, reach = math.hypot(dr, dz), wide / 2 / deep, 2.5
    for i in range(n):
        if i in skip:
            continue
        c, s = math.cos(rad(first + step * i)), math.sin(rad(first + step * i))
        L.append(
            dict(
                pts=[[0, 0], [k * reach, reach], [-k * reach, reach]],
                d=long + 1.0,
                at=[(r0 + r1) / 2 * c, (r0 + r1) / 2 * s, (z0 + z1) / 2],
                axis=unit(dz * c, dz * s, -dr),
                cut=True,
            )
        )
    return L


def round_flutes(first, step, n, r0, z0, r1, z1, chord, deep):
    """finger flutes: round bars that lie against the side of a cap, their inner line from (r0, z0) to (r1, z1)"""
    L, (dr, dz) = [], (r1 - r0, z1 - z0)
    long, q = math.hypot(dr, dz), (chord * chord / 4 + deep * deep) / (2 * deep)
    nr, nz, over = dz / long, -dr / long, 2.0
    for i in range(n):
        c, s = math.cos(rad(first + step * i)), math.sin(rad(first + step * i))
        r, z = r0 + q * nr - dr / long * over, z0 + q * nz - dz / long * over
        L.append(dict(cyl=[2 * q, long + 2 * over], at=[r * c, r * s, z], axis=unit(dr * c, dr * s, dz), cut=True))
    return L


# ---- crossfader --------------------------------------------------------------------------------------------------------------
def fader_cap(wide, narrow, long, across, line, stem):
    """own x along the long side of the cap; the unit turns it by 90 degrees (orientation: horizontal)"""
    return r2(
        [
            dict(pts=wide, d=across, within=dict(pts=narrow, d=long + 4, turn=90), round=0.25),
            dict(pts=[[x + (0.04 if x > 0 else -0.04), z + (0.04 if z > 5 else 0)] for x, z in wide], d=line, colour="#f2f2f2"),
            dict(box=[stem[1], stem[0], stem[2] + 6], at=[0, 0, -6], colour="#1a1a1b"),
        ]
    )


# ---- side wall ---------------------------------------------------------------------------------------------------------------
def louvre(field, yc, zc, bars, slots, slot_size, face_h, side):
    """the ventilation field seen from outside. field: outline [y, z] on the unit; bars: angle, step edge at z 25, repeat along y, face width,
    ramp depth; slots: middles [y, z]. side +1: left wall (front is to the right), -1: right wall"""
    own = lambda y, z: [side * (y - yc), -(z - zc)]
    ang, step_y, rep, face_w, ramp = bars
    a = -(90 - ang)  # direction square to the bars, up and toward the front
    along = lambda y, z: (y - yc) * math.cos(rad(a)) - (z - zc) * math.sin(rad(a))
    s0, pitch = along(step_y, 25.0), rep * math.sin(rad(ang))
    P = [[s0 - 3 * pitch, 0], [s0 - 3 * pitch, face_h - ramp]]
    for k in range(-2, 14):
        s = s0 + k * pitch
        P += [[s - face_w, face_h], [s, face_h], [s + 0.02, face_h - ramp]]
    P.append([P[-1][0], 0])
    F = [own(y, z) for y, z in field]
    if side < 0:
        P = [[-u, h] for u, h in P]
    return r2(
        [
            dict(pts=P, d=520, turn=side * a, within=dict(xy=F, h=face_h + 2)),
            together([slot(slot_size[1], slot_size[0], side * a, *own(y, z)) for y, z in slots], face_h + 4, at=[0, 0, -2]),
        ]
    )


# ---- case and tray ------------------------------------------------------------------------------------------------------------
def shell(side, inner, W, D, lean, rounding, cuts):
    """side, inner: [y, z] outlines; the walls lean in by lean degrees; cuts: entries that take the openings out"""
    k, z0 = math.tan(rad(lean)), 9.6
    turned_side = lambda P: [[y - D / 2, z] for y, z in P]
    frame = [[-W / 2 - k * z0, 0], [W / 2 + k * z0, 0], [W / 2 - k * (60 - z0), 60], [-W / 2 + k * (60 - z0), 60]]
    return r2(
        [
            dict(pts=turned_side(side), d=W, turn=90, within=dict(pts=frame, d=D + 20), round=rounding),
            dict(pts=turned_side(inner[0]), d=inner[1], turn=90, cut=True),
        ]
    ) + r2(cuts)


def u_notch(edge_side, at, r, reach):
    """points of a U that is open to one edge of a plate: edge_side left, right or front; at: middle of its round end"""
    x, y = at
    if edge_side == "left":  # walked from the front to the rear
        return [[reach, y + r]] + arc(x, y, r, 90, -90, 8) + [[reach, y - r]]
    if edge_side == "right":  # from the rear to the front
        return [[reach, y - r]] + arc(x, y, r, 270, 90, 8) + [[reach, y + r]]
    return [[x + r, reach]] + arc(x, y, r, 0, -180, 8) + [[x - r, reach]]  # front, from the right to the left


def ring(points):
    """closed side outline of a turned ring"""
    return dict(rz=points + [points[0]])


def dish(r_hole, r_floor, r_out, r_plate, deep, t):
    """a round dish pressed into a plate of thickness t: section from the hole to the plate round it; the outside of the plate is z 0"""
    mid = (r_floor + r_out) / 2
    return ring(
        [
            [r_hole, deep],
            [r_floor, deep],
            [mid, deep / 2],
            [r_out, 0],
            [r_plate, 0],
            [r_plate, t],
            [r_out + 0.3, t],
            [mid + 0.5, deep / 2 + t],
            [r_floor + 0.4, deep + t],
            [r_hole, deep + t],
        ]
    )


# ---- screws, foot -------------------------------------------------------------------------------------------------------------
def cross_cut(arm, wide, deep, top):
    """a cross recess from the top of a head"""
    return [
        dict(box=[arm, wide, deep + 1], at=[0, 0, top - deep], cut=True),
        dict(box=[wide, arm, deep + 1], at=[0, 0, top - deep], cut=True),
    ]


def pan_screw(dia, h, arm, wide, deep):
    r = dia / 2
    return r2(
        [dict(rz=[[r, 0], [r, 0.45 * h], [0.93 * r, 0.72 * h], [0.72 * r, 0.93 * h], [0.45 * r, h], [0, h]])]
        + cross_cut(arm, wide, deep, h)
    )


def flat_screw(dia, arm, wide, deep):
    r = dia / 2
    return r2([dict(rz=[[0.4 * r, -1.4], [r, -0.1], [r, 0.02], [0, 0.02]])] + cross_cut(arm, wide, deep, 0.02))


def foot(outer, hole_r, floor_z, h, treads):
    """outer: [radius, z] of the disc from its lower face up; treads: inner and outer radius, length in degrees, height, middle of the first"""
    r0, r1, span, high, first = treads
    q, mid = (r1 - r0) / 2, (r0 + r1) / 2
    L = [dict(rz=[[0, floor_z], [hole_r, floor_z], [hole_r, outer[0][1]]] + outer + [[0, h]])]
    turn = span / 2 - math.degrees(q / mid)
    for k in range(4):
        c = first + 90 * k
        P = (
            arc(0, 0, r1, c - turn, c + turn, 6)
            + arc(mid * math.cos(rad(c + turn)), mid * math.sin(rad(c + turn)), q, c + turn, c + turn + 180, 5)[1:]
        )
        P += (
            arc(0, 0, r0, c + turn, c - turn, 6)[1:]
            + arc(mid * math.cos(rad(c - turn)), mid * math.sin(rad(c - turn)), q, c - turn + 180, c - turn + 360, 5)[1:-1]
        )
        L.append(dict(xy=P, h=high + 0.1))
    return r2(L)


def clip(P, x0, x1):
    """an outline cut off at two upright lines"""
    for s, x in ((1, x0), (-1, x1)):
        out = []
        for a, b in zip(P, P[1:] + P[:1]):
            if s * a[0] >= s * x:
                out.append(a)
            if (s * a[0] >= s * x) != (s * b[0] >= s * x):
                t = (x - a[0]) / (b[0] - a[0])
                out.append([x, a[1] + (b[1] - a[1]) * t])
        P = out
    return P
