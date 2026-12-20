"""Offline checks for plate-only legends, including the measured scales."""
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "factory"))
import datum
import ink


class PanelCaptions(unittest.TestCase):
    def test_duplicates_and_omissions(self):
        d = SimpleNamespace(id="sample", deck=[])
        plate = Image.new("L", (220, 120))
        record = dict(rect=[5, 3, 25, 11], kind="printed_text", text=["IN", "ADJUST"])
        for mark in (dict(record, on_cap=True), dict(record, kind="brand_mark"),
                     dict(record, text=["PION", "EER"])):
            ink._panel_lines(plate, d, mark, 7, [], 255)
        ink._panel_lines(plate, d, record, 7, [("inadjust", 15, 7)], 255)
        self.assertIsNone(plate.getbbox())
        printed = []
        ink._panel_lines(plate, d, record, 7, printed, 255)
        self.assertTrue(plate.crop((35, 21, 175, 49)).getbbox())
        self.assertTrue(plate.crop((35, 49, 175, 77)).getbbox())
        saved = plate.copy()
        ink._panel_lines(plate, d, dict(record, text=[" in ", "adjust"]), 7, printed, 255)
        self.assertIsNone(ImageChops.difference(plate, saved).getbbox())

    def test_dossier_stacks_stay_inside_rectangles(self):
        seen = 0
        with TemporaryDirectory() as out, patch.object(datum, "OUT", Path(out)):
            for slug in datum.ORDER:
                d = datum.Device(slug)
                marks = [m for m in d.data["top_panel"].get("panels_and_prints") or []
                         if isinstance(m.get("text"), list) and not m.get("on_cap")]
                if not marks:
                    continue
                with self.subTest(device=slug):
                    painted = ink.plate(d)
                    with patch.object(ink, "_panel_lines"):
                        original = ink.plate(d)
                    diff = ImageChops.difference(painted, original)
                    ppm = min(7, 4096 / max(d.W, d.D))
                    for m in marks:
                        box = tuple(round(v * ppm) for v in m["rect"])
                        self.assertIsNotNone(diff.crop(box).getbbox(), m.get("id"))
                        seen += 1
                    for c in d.deck:
                        if c["type"] == "button":
                            w, h = datum.size(c)
                            x, y = c["x"], c["y"]
                            box = (x-w/2, y-h/2, x+w/2, y+h/2)
                            self.assertIsNone(diff.crop(tuple(round(p * ppm) for p in box)).getbbox(), c["id"])
                    for m in marks:
                        diff.paste(0, tuple(round(v * ppm) for v in m["rect"]))
                    self.assertIsNone(diff.getbbox())
        self.assertGreaterEqual(seen, 147)


if __name__ == "__main__":
    unittest.main()
