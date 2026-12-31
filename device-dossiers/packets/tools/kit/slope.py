"""The top face of a unit seen from the side: level, sloping, or made of several slopes (a wedge, a step, a curve in short straight pieces).

body.top_profile = [[y, z], ...] from the rear to the front: y in plan (seen from straight above, 0 = rear edge), z above the desk. A level
top has none. A piece on the top stands at its x and y on that line and leans with it: its own height runs along the normal there.
lean = degrees the surface goes down toward the player (minus: up). Used by kit.py, camera.py, zoom.py, pic.py and assemble.py."""

import math


class Top:
    def __init__(self, H, D, line=None):
        self.H, self.D = float(H), float(D)
        self.line = [(float(y), float(z)) for y, z in line] if line else [(0.0, self.H), (self.D, self.H)]
        if len(self.line) < 2 or any(b[0] < a[0] - 1e-6 for a, b in zip(self.line, self.line[1:])):
            raise SystemExit("the top profile needs two or more points [y, z], from the rear to the front")
        self.level = all(abs(z - self.H) < 1e-9 for _, z in self.line)
        self.runs = [(a, b) for a, b in zip(self.line, self.line[1:]) if b[0] - a[0] > 1e-6]  # a step straight up is no surface

    @classmethod
    def of(cls, dossier):
        H = dossier["body"]["measured"]["top_face_above_desk_mm"]
        line = (dossier["body"].get("top_profile") or {}).get("points")
        return cls(H["v"] if isinstance(H, dict) else H, dossier["top_panel"]["size_mm"][1], line)

    def run(self, y):
        y = float(y)
        return next((r for r in self.runs if y < r[1][0]), self.runs[-1])

    def z(self, y):
        if self.level:
            return self.H
        a, b = self.run(y)
        return a[1] + (b[1] - a[1]) * (float(y) - a[0]) / (b[0] - a[0])

    def angle(self, y):
        """radians"""
        if self.level:
            return 0.0
        a, b = self.run(y)
        return math.atan2(a[1] - b[1], b[0] - a[0])

    def lean(self, y):
        return round(math.degrees(self.angle(y)), 3) + 0.0

    def up(self, x, y, h, dx=0.0, dy=0.0):
        """a point of a piece that stands at x, y: dx and dy along the surface from its middle, h away from the surface"""
        if self.level:
            return (x + dx, y + dy, self.H + h)
        t = self.angle(y)
        return (x + dx, y + dy * math.cos(t) + h * math.sin(t), self.z(y) - dy * math.sin(t) + h * math.cos(t))

    def plan(self, along):
        """plan y of a point that lies so many mm from the rear edge, measured along the surface (steps count too)"""
        left = float(along)
        for a, b in zip(self.line, self.line[1:]):
            long = math.hypot(b[0] - a[0], b[1] - a[1])
            if left <= long or b == self.line[-1]:
                return a[0] + (b[0] - a[0]) * left / long
            left -= long

    def along(self, y):
        """the other way round: mm from the rear edge along the surface"""
        far = 0.0
        for a, b in zip(self.line, self.line[1:]):
            long = math.hypot(b[0] - a[0], b[1] - a[1])
            if float(y) <= b[0] or b == self.line[-1]:
                return far + long * (float(y) - a[0]) / (b[0] - a[0]) if b[0] > a[0] else far
            far += long

    def under(self, y, z):
        """the foot on the top face and the height square above it of a point at y, z"""
        best = None
        for a, b in self.runs:
            t = math.atan2(a[1] - b[1], b[0] - a[0])
            c, s = math.cos(t), math.sin(t)
            h = (float(y) - a[0]) * s + (float(z) - a[1]) * c
            foot = float(y) - h * s
            out = max(a[0] - foot, foot - b[0], 0.0)  # how far beside this slope it lies
            if best is None or out < best[0] - 1e-9:
                best = (out, foot, h)
        return best[1], best[2]
