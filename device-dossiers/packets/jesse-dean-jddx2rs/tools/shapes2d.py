"""Flat outlines used by packet.py: circles, slots, the metal ring with its arms and tabs, and the stroke letters of the circuit board.
mm; x right, y toward the player, origin = middle of the round plate."""

import math

import cv2
import numpy as np


def circle(r, x=0.0, y=0.0, n=48):
    return [[round(x + r * math.cos(2 * math.pi * k / n), 3), round(y + r * math.sin(2 * math.pi * k / n), 3)] for k in range(n)]


def pill(x0, x1, y, w, n=12):
    """slot with round ends from x0 to x1, its middle line at y"""
    r = w / 2
    right = [[x1 - r + r * math.cos(a), y + r * math.sin(a)] for a in (math.radians(-90 + 180 * k / n) for k in range(n + 1))]
    left = [[x0 + r + r * math.cos(a), y + r * math.sin(a)] for a in (math.radians(90 + 180 * k / n) for k in range(n + 1))]
    return [[round(a, 3), round(b, 3)] for a, b in right + left]


# ---- the ring with its two arms: measured edges (picture ABOVE, straight from above), joined on a fine grid ------------------------------
S, WX, WY = 100, 31.0, 24.0  # points per mm, half width and half depth of the grid


def _bracket():
    gx, gy = np.meshgrid((np.arange(int(2 * WX * S)) + 0.5) / S - WX, (np.arange(int(2 * WY * S)) + 0.5) / S - WY)
    gx, gy = gx.astype(np.float32), gy.astype(np.float32)
    rr = np.hypot(gx, gy)

    def beside(p, deg):
        """signed distance from the line through p at this angle"""
        a = math.radians(deg)
        return (gx - p[0]) * -math.sin(a) + (gy - p[1]) * math.cos(a)

    bar = (gx > -29.0) & (gx < 29.09) & (np.abs(gy) < 7.70)
    core = rr < 17.38
    front = (rr < 22.08) & (gy > 0)
    left = (rr < 22.05) & (gy <= 0) & (gx < -6.07 + (gy + 19.9) * math.tan(math.radians(2)))
    tab = (rr < 22.09) & (gy < 0) & (gx > -2.906) & (gx < 3.048)
    corner = (rr < 22.10) & (beside((11.898, -16.044), 135.4) < 0) & (beside((16.01, -11.93), 133.5) > 0) & (gy < 0) & (gx > 0)
    if corner.sum() == 0:
        corner = (
            (rr < 22.10) & (beside((11.898, -16.044), 135.4) > 0) & (beside((16.01, -11.93), 133.5) < 0) & (gy < 0) & (gx > 0)
        )
    m = (bar | core | front | left | tab | corner).astype(np.uint8)

    far = lambda q: cv2.distanceTransform(q.astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)

    def local(fill, r, x0, x1, y0, y1):
        """round the corners inside this window with radius r: fill = hollow corners, else outer corners"""
        i = lambda v, half: int(round((v + half) * S))
        g, (r0, r1), (c0, c1) = 2.2 * r, (i(y0, WY), i(y1, WY)), (i(x0, WX), i(x1, WX))
        a0, a1, b0, b1 = (
            max(0, r0 - int(g * S)),
            min(m.shape[0], r1 + int(g * S)),
            max(0, c0 - int(g * S)),
            min(m.shape[1], c1 + int(g * S)),
        )
        q = m[a0:a1, b0:b1]
        q = (far(far(1 - q) <= r * S) > r * S) if fill else (far(1 - (far(q) > r * S)) <= r * S)
        m[r0:r1, c0:c1] = q[r0 - a0 : r1 - a0, c0 - b0 : c1 - b0]

    # hollow corners: notch, feet of the two tabs, ring to arm
    local(True, 1.40, -8.0, -2.0, -23.0, -10.0)
    local(True, 0.80, 2.0, 8.0, -23.0, -10.0)
    local(True, 1.20, 8.0, 21.0, -20.0, -3.0)
    # outer corners: arms, tabs, end of the left quarter
    local(False, 0.80, -30.0, -24.0, -10.0, 10.0)
    local(False, 0.80, 24.0, 30.0, -10.0, 10.0)
    local(False, 0.50, -9.0, 5.0, -23.5, -18.0)
    local(False, 0.40, 9.0, 20.0, -20.0, -9.0)
    ring, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = cv2.approxPolyDP(max(ring, key=cv2.contourArea), 1.6, True)[:, 0, :].astype(float)
    return [[round((x + 0.5) / S - WX, 3), round((y + 0.5) / S - WY, 3)] for x, y in c]


def bracket():
    """outer outline and the round opening (radius 15.17)"""
    return _bracket(), circle(15.17, n=72)


# ---- stroke letters of the circuit board ------------------------------------------------------------------------------------------------
_O = [(1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 1), (3, 0), (1, 0)]
_P = [(0, 0), (0, 6), (3, 6), (4, 5), (4, 3.8), (3, 2.8), (0, 2.8)]
FONT = {
    "A": (4, [[(0, 0), (2, 6), (4, 0)], [(0.67, 2), (3.33, 2)]]),
    "C": (4, [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0), (3, 0), (4, 1)]]),
    "D": (4, [[(0, 0), (0, 6), (2.6, 6), (4, 4.6), (4, 1.4), (2.6, 0), (0, 0)]]),
    "E": (3.6, [[(3.6, 6), (0, 6), (0, 0), (3.6, 0)], [(0, 3), (2.7, 3)]]),
    "F": (3.6, [[(3.6, 6), (0, 6), (0, 0)], [(0, 3), (2.7, 3)]]),
    "G": (4, [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0), (3, 0), (4, 1), (4, 3), (2.4, 3)]]),
    "H": (4, [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]]),
    "I": (1.6, [[(0.8, 0), (0.8, 6)], [(0, 6), (1.6, 6)], [(0, 0), (1.6, 0)]]),
    "J": (3, [[(3, 6), (3, 1), (2, 0), (1, 0), (0, 1)]]),
    "L": (3.5, [[(0, 6), (0, 0), (3.5, 0)]]),
    "M": (4.6, [[(0, 0), (0, 6), (2.3, 2.6), (4.6, 6), (4.6, 0)]]),
    "N": (4, [[(0, 0), (0, 6), (4, 0), (4, 6)]]),
    "O": (4, [_O]),
    "P": (4, [_P]),
    "R": (4, [_P, [(1.8, 2.8), (4, 0)]]),
    "S": (4, [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 4), (1, 3), (3, 3), (4, 2), (4, 1), (3, 0), (1, 0), (0, 1)]]),
    "T": (4, [[(0, 6), (4, 6)], [(2, 6), (2, 0)]]),
    "U": (4, [[(0, 6), (0, 1), (1, 0), (3, 0), (4, 1), (4, 6)]]),
    "V": (4, [[(0, 6), (2, 0), (4, 6)]]),
    "X": (4, [[(0, 0), (4, 6)], [(0, 6), (4, 0)]]),
    "0": (4, [_O, [(0.6, 1.1), (3.4, 4.9)]]),
    "1": (2.6, [[(0, 4.6), (1.4, 6), (1.4, 0)], [(0, 0), (2.6, 0)]]),
    "2": (4, [[(0, 5), (1, 6), (3, 6), (4, 5), (4, 4), (0, 0), (4, 0)]]),
    "3": (4, [[(0, 5), (1, 6), (3, 6), (4, 5), (4, 4), (3, 3), (4, 2), (4, 1), (3, 0), (1, 0), (0, 1)], [(1.6, 3), (3, 3)]]),
    "4": (4, [[(3, 0), (3, 6), (0, 2), (4, 2)]]),
    "5": (4, [[(4, 6), (0, 6), (0, 3.4), (1, 4), (3, 4), (4, 3), (4, 1), (3, 0), (1, 0), (0, 1)]]),
    "6": (4, [[(4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0), (3, 0), (4, 1), (4, 2.4), (3, 3.4), (1, 3.4), (0, 2.4)]]),
    "7": (4, [[(0, 6), (4, 6), (1.4, 0)]]),
    "8": (
        4,
        [
            [
                (1, 3),
                (0, 4),
                (0, 5),
                (1, 6),
                (3, 6),
                (4, 5),
                (4, 4),
                (3, 3),
                (1, 3),
                (0, 2),
                (0, 1),
                (1, 0),
                (3, 0),
                (4, 1),
                (4, 2),
                (3, 3),
            ]
        ],
    ),
    "9": (4, [[(0, 1), (1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (1, 6), (0, 5), (0, 3.6), (1, 2.6), (3, 2.6), (4, 3.6)]]),
    "-": (3, [[(0.2, 3), (2.8, 3)]]),
    "+": (4, [[(0.4, 3), (3.6, 3)], [(2, 1.4), (2, 4.6)]]),
    ".": (0.6, [[(0.3, 0), (0.3, 0.5)]]),
    " ": (2.6, []),
}


def silk(words, size, long=None, gap=1.7):
    """strokes [u0, v0, u1, v1] of one row: u to the right from the start of the row, v down, 0 = foot of the capitals. size = height of a capital"""
    k, x, out = size / 6, 0.0, []
    for ch in words:
        w, lines = FONT[ch]
        for line in lines:
            for (a, b), (c, d) in zip(line, line[1:]):
                out.append([(x + a) * k, -b * k, (x + c) * k, -d * k])
        x += w + gap
    total = (x - gap) * k
    if long:
        out = [[a * long / total, b, c * long / total, d] for a, b, c, d in out]
        total = long
    return out, total
