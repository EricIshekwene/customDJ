"""Verify the exported enclosure assembly, independent of the live model inputs.

Run with the CadQuery environment, e.g. python model/check_fit.py Enclosure.step
Use --csv path/to/pairs.csv to save the complete pair table.
"""
import argparse
import csv
import itertools
import math
import os
from pathlib import Path
import sys

import cadquery as cq


PARTS = {
    "PanelLeft", "PanelRight", "PanelMixer", "PanelFaders", "Pan",
    "RailLeft", "RailRight", "BumperLeft", "BumperRight",
    "Front0", "Front1", "Front2", "Rear0", "Rear1", "Rear2",
}
# A volume threshold matching the original enclosure audit, plus independent
# clearance checks to catch touching surfaces even when volumes are zero.
VOLUME_LIMIT = .001  # cubic mm
EPS = 1.e-5          # mm of STEP rounding allowance
MIN_SEPARATION = .05
JOINT_MINIMUM = {
    frozenset(("Pan", name)): .20 for name in PARTS
    if name.startswith(("Rail", "Bumper", "Front", "Rear"))
}
for side, front in [("Left", "Front0"), ("Right", "Front2")]:
    JOINT_MINIMUM[frozenset(("Bumper"+side, front))] = .20
    JOINT_MINIMUM[frozenset(("Bumper"+side, "Rail"+side))] = .70


def import_solids(step):
    # Assembly import preserves names and instance placement. Apply placement
    # to the B-rep before computing extents or comparing individual parts.
    shapes = {}
    for shape, path, loc, _ in cq.Assembly.importStep(str(step)):
        name = path.rsplit("/", 1)[-1]
        solids = shape.moved(loc).Solids()
        if name in shapes or len(solids) != 1:
            raise ValueError(f"{path} must contain one uniquely named solid")
        solid = solids[0]
        if not solid.isValid() or solid.Volume() <= 0:
            raise ValueError(f"{path} is invalid or has nonpositive volume")
        shapes[name] = solid
    if set(shapes) != PARTS:
        raise ValueError(f"Unexpected or missing parts: {set(shapes) ^ PARTS}")
    return shapes


def lower_bound(a, b):
    # The distance between axis-aligned bounds cannot exceed the gap between
    # their enclosed solids. A positive value rules out a volume intersection.
    def interval_gap(axis):
        return max(0., getattr(a,axis+"min") - getattr(b,axis+"max"),
                   getattr(b,axis+"min") - getattr(a,axis+"max"))
    return math.hypot(*(interval_gap(axis) for axis in "xyz"))


def check_pairs(shapes):
    boxes = {name: shape.BoundingBox() for name, shape in shapes.items()}
    for left, right in itertools.combinations(sorted(shapes), 2):
        a, b = shapes[left], shapes[right]
        bound = lower_bound(boxes[left], boxes[right])
        joint = JOINT_MINIMUM.get(frozenset((left, right)))
        required = joint or MIN_SEPARATION
        # Use a full Boolean where bounds touch or overlap. For disjoint
        # bounds the intersection is empty by construction.
        boolean = bound <= EPS
        volume = sum(abs(s.Volume()) for s in a.intersect(b).Solids()) if boolean else 0.
        # Measure all 14 reworked pairs, plus any pair close to failing the
        # minimum separation. Label remaining distances as lower bounds only.
        exact = joint is not None or bound < MIN_SEPARATION + EPS
        # Interference and spacing are separate questions. For a pair already
        # proven disjoint, measure the boundaries directly. OCC's solid-level
        # containment shortcut misclassifies a vertex inside a blind recess.
        gap = bound
        if exact:
            gap = 0. if volume > 0 else min(
                sa.distance(sb) for sa in a.Shells() for sb in b.Shells()
            )
        yield dict(part_a=left, part_b=right,
                   volume_test="boolean" if boolean else "disjoint bounds",
                   overlap_mm3=round(volume, 9),
                   gap_test="surface distance" if exact else "lower bound",
                   gap_mm=round(gap, 6), required_mm=required,
                   reworked=joint is not None,
                   passed=bool(math.isfinite(gap) and math.isfinite(volume) and
                               gap + EPS >= required and volume <= VOLUME_LIMIT))


def check_keys(shapes):
    # Independent longitudinal sections through the two locating tongues.
    # Testing both endpoints catches missing tongues and through-cut pockets.
    failures = 0
    for sign, side, wall in [(-1, "Left", "Front0"), (1, "Right", "Front2")]:
        for z in (35.25, 55.75, 76.25):
            x = sign * 379.4
            line = cq.Edge.makeLine((x, -205, z), (x, -180, z))
            for name, interval in [("Bumper"+side, (-202.85, -186.85)),
                                   (wall, (-186.65, -184.85))]:
                spans = sorted(v.Y for v in shapes[name].intersect(line).Vertices())
                if len(spans) != 2 or math.dist(spans, interval) > EPS:
                    print(f"Unexpected {name} section at {x=}, {z=}: {spans}")
                    failures += 1
    if not failures:
        print("Six sections confirm 0.20 mm tongue end gaps and 1.80 mm blind pocket floors")
    return failures


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    default_dir = Path(os.environ.get("BUILD", Path(__file__).resolve().parents[1]/"dist"))
    cli.add_argument("step", nargs="?", type=Path, default=default_dir/"Enclosure.step")
    cli.add_argument("--csv", type=Path)
    args = cli.parse_args()
    shapes = import_solids(args.step)
    rows = list(check_pairs(shapes))
    if len(rows) != 105 or sum(r["reworked"] for r in rows) != 14:
        raise ValueError("Incomplete pair coverage")
    if args.csv:
        with args.csv.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    failed = [r for r in rows if not r["passed"]]
    for r in rows:
        if r["reworked"] or not r["passed"]:
            print(f"{r['part_a']:12} {r['part_b']:12} "
                  f"gap {r['gap_mm']:8.4f} mm, common {r['overlap_mm3']:12.6f} mm³  "
                  f"{'pass' if r['passed'] else 'FAIL'}")
    count = sum(r["volume_test"] == "boolean" for r in rows)
    collisions = sum(r["overlap_mm3"] > VOLUME_LIMIT for r in rows)
    print(f"{len(shapes)} valid solids, {len(rows)} pairs, {count} Boolean intersections, "
          f"{len(rows)-count} disjoint bounds, {collisions} overlaps above {VOLUME_LIMIT} mm³, "
          f"{len(failed)} failures")
    return 1 if failed or check_keys(shapes) else 0


if __name__ == "__main__":
    sys.exit(main())
