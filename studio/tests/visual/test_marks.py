"""Ink coverage checks for measured icon keys and split pad lighting."""

import json
from pathlib import Path
import sys
import unittest

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "factory"))
import ink, marks


class Artwork(unittest.TestCase):
    def test_all_icons_have_ink(self):
        ids = set()
        for file in (STUDIO.parent / "device-dossiers").glob("*/dossier.json"):
            if file.parent.name == "omnis-duo":
                continue  # Navy controls use a different painter.
            for entry in json.loads(file.read_text())["top_panel"]["controls"]:
                tag = marks.label(entry)
                if not tag.startswith(marks.PREFIX):
                    continue
                ids.add(tag)
                pixels = ink.cap(tag, "#ffffff", "#161616", entry.get("w", 12), entry.get("d", 10))
                lo, hi = pixels.convert("L").getextrema()
                self.assertEqual(lo, 22, tag)
                self.assertGreater(hi, 212 if tag.startswith(marks.PREFIX + "meter:") else 254, tag)
        self.assertGreater(len(ids), 20)

    def test_whitespace_and_gear(self):
        self.assertEqual(marks.label({"id": "slip", "cap_text": " "}), "")
        self.assertEqual(
            marks.label({"id": "control_center", "cap_text": " ", "style": "round_icon gear_icon"}),
            marks.PREFIX + "gear",
        )

    def test_rearward_strip(self):
        class Fake:
            def gel(self, hue):
                self.hue = hue

            def box(self, *args):
                self.args = args

        state = Fake()
        marks.light_bar(
            state, None, {"light_bar": {"dy": -8.8, "w": 16.3, "d": 1.3}, "photo_color": "#f5c518"}, 3.5
        )
        self.assertEqual(state.args[2], 8.8)
        self.assertEqual(state.args[4:6], (16.3, 1.3))
        self.assertEqual(state.hue, "#f5c518")


if __name__ == "__main__":
    unittest.main()
