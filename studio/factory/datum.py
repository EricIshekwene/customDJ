"""Shared dimensions. XY origin at top left, Y toward player. World Z is up."""

from pathlib import Path
from math import tan, radians
import json, os

HERE = Path(__file__).resolve().parent
LIB = HERE.parent.parent / "device-dossiers"
KEY_PROFILES = json.loads((HERE / "control-profiles.json").read_text())
CALIBRATION = json.loads((HERE.parent / "inspection" / "turntable-measures.json").read_text())[
    "instruments"
]
OUT = Path(os.environ.get("FACTORY_OUT", HERE / ".build"))
PRIMARY = "rane-four ddj-flx4 djm-s11 cdj-3000 ddj-rev7 ddj-flx10 djm-a9 opus-quad".split()
ORDER = PRIMARY + sorted(
    p.parent.name for p in LIB.glob("*/dossier.json") if p.parent.name not in PRIMARY
)


def v(value, default=0):
    if isinstance(value, dict):
        value = value.get("v")
    if isinstance(value, (int, float)):
        return value
    return default


def slot(c):
    s = c.get("slot") or {}
    x, y = c["x"], c["y"]
    hor = "x0" in s or c.get("orientation") == "horizontal" or (not s and c["type"] == "crossfader")
    start, end = ("x0", "x1") if hor else ("y0", "y1")
    width = v(s.get("w"), 2.5)
    if start in s and end in s:
        a, b = s[start], s[end]
        mid = (a + b) * 0.5
        if hor:
            x, y = mid, s.get("y", y)
        else:
            x, y = s.get("x", x), mid
        length = abs(a - b)
    else:
        length = v(c.get("travel_mm"), 45) + 5
    return x, y, hor, max(width, 1), max(length, 2)


def size(c):
    w = v(c.get("w"), v(c.get("dia"), v(c.get("diameter"), 10)))
    d = v(c.get("d"), v(c.get("hgt"), w))
    return max(0.4, w), max(0.4, d)


class Device:
    def __init__(self, id):
        self.id = id
        data = self.data = json.loads((LIB / id / "dossier.json").read_text())
        self.W, self.D = data["top_panel"]["size_mm"]
        b = self.body = data["body"]
        self.m = m = b["measured"]
        self.H = v(m["top_face_above_desk_mm"])
        self.foot = v(b.get("feet", {}).get("height_mm"), 3)
        self.radius = max(0.45, min(24, v(b["silhouette_top"].get("corner_radius_mm"), 1.3)))
        self.tilt = radians(v(m.get("top_tilt_deg"))) if id == "opus-quad" else 0
        self.t = 1.6 if self.H < 55 else 2
        self.home = OUT / "build" / id
        self.home.mkdir(exist_ok=True, parents=True)
        self.ctrls = [
            (face, c)
            for face in ("top", "front", "rear", "left", "right")
            for c in (data.get(face + "_panel", {}) or {}).get("controls", [])
        ]
        bay = m.get("rear_bay_mm", {}).get("depth") or m.get("rear_plate_mm", {}).get("recess")
        if bay and id in ("cdj-3000", "cdj-3000x", "xdj-az", "xdj-rx3", "xdj-xz"):
            for face, q in self.ctrls:
                if face == "rear" and q.get("in_bay"):
                    q["face_y"] = v(bay)
        if id == "prime-2":
            panel = data["rear_panel"]["io_panel"]
            for face, q in self.ctrls:
                if face == "rear" and q["z"] < panel["z"][1]:
                    q["face_y"] = v(panel["recess_mm"])
        for face, q in self.ctrls:
            if face not in ("front", "rear"):
                continue
            rear = data.get("rear_panel") or {}
            if face == "rear" and id in ("plx-1000", "plx-crss12"):
                q["face_y"] = v((rear.get("recess") or rear["well"])["depth_mm"])
            elif face == "rear" and id == "technics-sl-1200gr2" and q["type"] != "hinge_block":
                q["face_y"] = v(q.get("depth_mm"), 3)
            elif id in ("sc6000-prime", "sc6000m-prime", "sc5000-prime"):
                q["face_y"] = (
                    q["face_setback_mm"] if face == "rear" else self.D - q["face_setback_mm"]
                )
        self.deck = [c for face, c in self.ctrls if face == "top"]
        # Calibrated dial top heights use the deck datum. The plinth
        # height is local to the cap. The same evidence includes revised
        # speed cap dimensions and indicator centerlines on two models.
        corrections = CALIBRATION.get(id, {}).get("overrides", {})
        for c in self.deck:
            c.update(corrections.get(c["id"], {}))
        # Elite manual p15: horizontal cutouts have an explicit frame size.
        # The DJ-808 stores its horizontal mic gate in local slide axes.
        for face, c in self.ctrls:
            if (
                id == "reloop-elite"
                and face == "front"
                and c.get("orientation") == "horizontal"
                and c.get("frame")
            ):
                c.update(w=c["frame"]["w"], hgt=c["frame"]["hgt"])
            elif (
                id == "roland-dj-808"
                and c["id"] == "vt.mic_switch"
                and c.get("rotation_deg") == -90
            ):
                c.update(w=c["d"], d=c["w"], rotation_deg=0)
            elif id in ("prime-4-plus", "denon-dj-prime-4") and c["id"].endswith(".xf_assign"):
                # The nominal drawing gives the 4.3 x 5.3 mm tip and a separate 12.7 x 8.5 mm seat.
                c.update(lever_w=c["w"], lever_d=c["d"], rotation_deg=0, **c["frame"])
        if id == "ddj-flx10":
            io = json.loads((HERE / "flx-measures.json").read_text())["overrides"]
            for face, c in self.ctrls:
                if face == "rear":
                    c.update(io.get(c["id"], {}))
        if id == "opus-quad":
            knobs = json.loads((HERE / "opus-measures.json").read_text())
            for face, c in self.ctrls:
                if face == "front" and c["id"] in knobs["tips"]:
                    c["protrude"] = knobs["standOff"]
        for profile in KEY_PROFILES.get(id, []):
            for c in self.deck:
                group, _, key = c["id"].partition(".")
                if group in ("deck_left", "deck_right") and key in profile["controls"]:
                    if "width" in profile:
                        c.update(w=profile["width"], d=profile["depth"])
                        continue
                    c["h"] = profile["height"]
                    c["key_profile"] = profile
        if id == "xdj-az":
            # Dimension addendum p1. The outer rim stands 0.5 mm
            # above the central transport key in both elevations.
            for c in self.deck:
                if c["type"] == "performance_pad":
                    c["h"] = 2.0
                elif c["id"] in (
                    "deck_left.play",
                    "deck_right.play",
                    "deck_left.cue",
                    "deck_right.cue",
                ):
                    c["h"] = 1.5
                    c["ring_h"] = 2.0
        # The manual depicts only 95.39 mm of a nominal 100 mm pitch fader.
        # In the 1200 x 750 maker top image, both openings cover rows 271..432,
        # columns 430–431 / 1021–1022. The 597 mm case spans 902 pixels.
        if id == "ns4fx":
            for c in self.deck:
                if c["id"] in ("deck_left.pitch", "deck_right.pitch"):
                    mid = slot(c)[1]
                    half = round(162 * 597 / 902, 2) / 2
                    c["slot"] = {**c["slot"], "y0": mid - half, "y1": mid + half}

    def height(self, y):
        return -y * tan(self.tilt)
