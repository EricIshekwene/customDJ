"""Mounted key and panel artwork for the production FLX4 layout."""

from pathlib import Path
import json, sys, unittest
from PIL import Image, ImageDraw

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "factory"))
import flx4

layout = json.loads((STUDIO.parent / "device-dossiers/ddj-flx4/dossier.json").read_text())["top_panel"]


class FLX4(unittest.TestCase):
    def test_glyphs_emit_on_dark_cap_only(self):
        count = 0
        for q in layout["controls"]:
            name = q["id"].split(".")[-1]
            if name not in flx4.ARROWS | flx4.SMART:
                continue
            count += 1
            base, light = flx4.artwork(q, q.get("w", q.get("dia")), q.get("d", q.get("dia")))
            self.assertEqual(light.getpixel((0, 0)), (0, 0, 0))
            self.assertLess(max(base.getpixel((0, 0))), 30)
            self.assertGreater(light.convert("L").getextrema()[1], 120)
            if name in flx4.SMART:
                self.assertIsNotNone(light.crop((140, 140, 328, 328)).getbbox())
                self.assertIsNotNone(light.crop((215, 5, 260, 60)).getbbox())
            else:
                self.assertLess(light.convert("L").resize((1, 1)).getpixel((0, 0)), 50)
        self.assertEqual(count, 9)

    def test_frames_and_marks(self):
        s = 7
        P = lambda *v: tuple(round(i * s) for i in v)
        panel = Image.new("RGB", P(*layout["size_mm"]))
        pen = ImageDraw.Draw(panel)
        marks = [q["id"] for q in layout["panels_and_prints"] if flx4.mark(q, panel, s, pen, P)]
        self.assertCountEqual(
            marks, ["mixer.load_1_sub_icon", "mixer.xf_marks", "deck_left.search", "deck_right.search"]
        )
        for x in [31.35, 346.05]:
            left = panel.crop(P(x - 6, 59.86, x, 65.86))
            upper = panel.crop(P(x - 6, 53.86, x, 59.86))
            self.assertGreater(sum(left.convert("L").tobytes()), sum(upper.convert("L").tobytes()))
        for x in (221.55, 241.03, 260.52):
            self.assertEqual(panel.getpixel(P(x, 242)), (201, 202, 205))
