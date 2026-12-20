"""Synthetic regression and local inventory checks. No private images required."""

import math
import unittest

import numpy as np

import geometry
import grade
import optical
import performer


class InspectionTests(unittest.TestCase):
    def test_units_and_rotation(self):
        root = geometry.matrix(dict(scale=[0.001] * 3))
        node = geometry.matrix(
            dict(rotation=[0, math.sqrt(0.5), 0, math.sqrt(0.5)], translation=[19, 3, 6])
        )
        p = np.diag([1000, 1000, 1000, 1]) @ root @ node @ [10, 0, 0, 1]
        np.testing.assert_allclose(p, [19, 3, -4, 1], atol=1e-6)

    def test_top_target_rejects_a_shift_even_when_rms_passes(self):
        view = dict(name="Top", kind="render")
        im = np.zeros((80, 160, 3))
        pairs = {str(k): (np.array([0.0, 0.0]), np.array([2.01, 0.0])) for k in range(12)}
        extras = dict(pixelsPerMm=2, span=[0.5, 0.5], eligible=12)
        result = optical.assess(im, view, pairs, extras)
        self.assertLess(result["rmsPx"], 5)
        self.assertFalse(result["passed"])
        self.assertIn("Top p90 over 1 mm", result["failures"])

    def test_narrow_coverage_fails(self):
        pairs = {str(k): (np.zeros(2), np.zeros(2)) for k in range(8)}
        measured = optical.assess(
            np.zeros((100, 100)),
            dict(name="Top", kind="render"),
            pairs,
            dict(pixelsPerMm=1, span=[0.98, 0.03], eligible=8),
        )
        self.assertFalse(measured["passed"])

    def test_no_shared_correspondences(self):
        with self.assertRaisesRegex(ValueError, "disjoint"):
            optical.perspective(
                np.zeros((120, 120)),
                dict(frame=[120, 0], anchors={"a": [10, 10]}, test={"a": [10, 10]}),
                {},
            )

    def test_tilt_held_out_error_cannot_be_absorbed_into_registration(self):
        a = math.radians(5)
        image = np.zeros((250, 250, 3))
        points = {}
        pairs = {}
        for i in range(20):
            x, y, z = (i * 11) % 89, i % 3 * 3, i * 4
            points[str(i)] = [x, y, z]
            seen = np.array([x, z * math.cos(a) - y * math.sin(a)]) * 2 + [10, 20]
            if i % 2:
                seen[1] += 3
            pairs[str(i)] = (np.array([x, z]) * 2 + [10, 20], seen)
        ref = dict(registration="pitch", cameraPitchDeg=5)
        updated, meta = optical.register_top(
            image, ref, pairs, dict(pixelsPerMm=2, span=[1, 1]), points, 100
        )
        self.assertEqual(len(updated), 10)
        self.assertTrue(set(updated).isdisjoint(meta["_anchors"]))
        self.assertAlmostEqual(meta["anchorRmsPx"], 0)
        for p, q in updated.values():
            self.assertAlmostEqual(np.linalg.norm(p - q), 3)

    def test_reference_index(self):
        refs = grade.read(grade.HERE / "references.json")
        inventory = {p.parent.name for p in grade.DATA.glob("*/components.json")}
        self.assertEqual(set(refs), inventory)
        for name, records in refs.items():
            self.assertEqual(records[0]["name"], "Top")
            self.assertEqual(len({v["sha256"] for v in records}), len(records))
            fixed = {
                p["id"] for p in grade.read(grade.DATA / name / "dossier.json")["top_panel"]["controls"]
            }
            for rec in records:
                self.assertNotIn("..", rec["file"].split("/"))
                self.assertFalse(rec["file"].startswith("/"))
                if "test" not in rec:
                    continue
                anchors = set(rec["anchors"])
                test = set(rec["test"])
                self.assertTrue(anchors.isdisjoint(test))
                self.assertTrue((anchors | test).issubset(fixed))
                self.assertGreaterEqual(min(len(anchors), len(test)), 6)

    def test_offsets_only_change_paired_controls(self):
        base = grade.read(performer.MODEL / "measurements.json")
        correction = grade.read(grade.HERE / "performer-offsets.json")
        variant = performer.apply(base, correction)
        self.assertEqual(len(variant), 191)
        self.assertEqual(sum(variant[k] != v for k, v in base.items()), 72)
        for k, v in correction["offsets"].items():
            if k.startswith("deck_left"):
                self.assertEqual(v["dx"], -correction["offsets"][k.replace("left", "right")]["dx"])
            self.assertEqual(variant[k]["y"], base[k]["y"])
        for split in correction["panels"].values():
            self.assertTrue(set(split["train"]).isdisjoint(split["reserved"]))
            self.assertEqual(len(split["train"]), 24)
        extra = grade.read(grade.HERE / "performer-validation.json")
        self.assertNotIn(extra[0]["sha256"], correction["sources"])


if __name__ == "__main__":
    unittest.main()
