"""Rasterize physical readouts from the same initial state as the editor."""

from pathlib import Path
from functools import lru_cache
import io, subprocess
from PIL import Image

SCREENS = {
    "sc5000-prime": "screen_panel.touchscreen",
    "denon-dj-lc6000-prime":"deck.jog",
    "sc6000m-prime": "screen_panel.touchscreen",
    "djs-1000": "hood.display",
    "xdj-1000mk2": "hood.display",
    "xdj-700":"hood.display",
    "numark-ndx500":"deck.display",
    "allen-heath-xone-px5": "mixer.fx_screen",
    "cdj-3000x": "hood.display",
    "alphatheta-euphonia": "mixer.fx_meter",
    "djm-v10": "mixer.fx_screen",
    "djm-v10-lf": "mixer.fx_screen",
    "djm-750mk2": "fx.screen",
    "djm-450": "fx.screen",
    "djm-a7": "mixer.fx_display",
    "ddj-flx10": "fx.display",
    "ddj-rev7": "mixer.fx_display",
    "rane-seventy": "display",
    "plx-crss12": "display.oled",
    "reloop-rp-8000-mk2": "pitch.lcd",
}


@lru_cache(None)
def _preview(device, key, w, d):
    runner = Path(__file__).with_suffix(".mjs")
    data = subprocess.check_output(["node", str(runner), device, key, str(w), str(d)])
    return Image.open(io.BytesIO(data)).convert("RGB")


def draw(device, q, width_mm, depth_mm):
    if device == "denon-dj-prime-4" and (q["id"].endswith(".jog") or q["id"]=="screen.touchscreen" or q["id"].endswith("_display")):
        return _preview(device, q["id"], width_mm, depth_mm)
    if device == "sc5000-prime" and q["id"] == "deck.jog":
        return _preview(device, q["id"], width_mm, depth_mm)
    if SCREENS.get(device) != q["id"]:
        return None
    return _preview(device, q["id"], width_mm, depth_mm)
