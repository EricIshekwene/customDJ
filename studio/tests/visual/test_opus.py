"""Check the measured lips of the assembled OPUS enclosure."""

from pathlib import Path
from types import SimpleNamespace
import sys
import math
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "factory"))
from opus_pan import profiles


class OpusPan(unittest.TestCase):
    def test_shell_envelope_and_cheeks(self):
        d = SimpleNamespace(
            W=925.7, D=422.4, H=109.42, t=1.6, height=lambda y: -math.tan(math.radians(5)) * y
        )
        rings = list(profiles(d))
        widths = []
        for ring in rings:
            xs, ys, zs = zip(*ring)
            widths.append((round(zs[0] + d.H, 2), round(max(xs) - min(xs), 3)))
            self.assertAlmostEqual(max(xs), -min(xs))
            self.assertLessEqual(max(xs) - min(xs), d.W)
            self.assertEqual(len(set(ring)), len(rings[0]))
        for bottom, top in zip(rings, rings[1:]):
            self.assertTrue(all(a[2] < b[2] for a, b in zip(bottom, top)))
        self.assertEqual([h for h, w in widths if w == d.W], [20.39, 58.28, 59.54])
        self.assertLess(widths[-1][1], d.W)
