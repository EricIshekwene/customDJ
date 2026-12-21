"""Physical register checks for panels previously missing mounted controls."""

import json
from pathlib import Path
import sys
import unittest

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "factory"))
from mk3_review import divisions, wing_z


def controls(device):
    spec = json.loads((STUDIO.parent / "device-dossiers" / device / "dossier.json").read_text())
    return {c["id"]: c for c in spec["top_panel"]["controls"]}


class MountedControls(unittest.TestCase):
    def test_rx3_wing_elevation(self):
        wing = [c for c in controls("xdj-rx3").values() if c.get("on_wing")]
        self.assertEqual(len(wing), 7)
        for c in wing:
            self.assertAlmostEqual(wing_z(c["y"]), c["base_z"], delta=0.015, msg=c["id"])

    def test_touch_strip_labels_in_measured_windows(self):
        for device, key in [("x1850-prime", "fx.touch_strip"), ("xdj-xz", "mixer.x_pad")]:
            c = controls(device)[key]
            strip = divisions(c).convert("L")

            def crop(x, y, width, height):
                u = strip.width / 2 + 18 * (x - c["x"])
                v = strip.height / 2 + 18 * (y - c["y"])
                return strip.crop((u - width * 9, v - height * 9, u + width * 9, v + height * 9))

            if key == "fx.touch_strip":
                labels = c["labels"]
                for word, y in zip(labels["text"], labels["y"]):
                    hi = crop(labels["x"], y, 5, 8).getextrema()[1]
                    self.assertGreater(hi, 125)
                    self.assertEqual(hi > 210, word == labels["lit"])
                pills = c["pills"]
                for x in pills["x"]:
                    for y in pills["y"]:
                        self.assertGreater(crop(x, y, 1, 1).getextrema()[0], 60)
            else:
                for x in c["segment_cols"]:
                    for y in c["segment_rows"]:
                        # Ignore the border so an empty outline cannot pass.
                        self.assertGreater(crop(x, y, 7.3, 6).getextrema()[1], 210)


if __name__ == "__main__":
    unittest.main()
