"""Corrections for mounted hardware, in local millimetres."""


def component(dev, p, c, w, d, h):
    return False


TRAKTOR = {"traktor-kontrol-s2-mk3", "traktor-kontrol-s3", "traktor-s4-mk3"}


def wall_rows(dev, face, rows):
    # The three rear photos all show light lettering on dark grey strips.
    if dev.id in TRAKTOR:
        return [
            dict(r, text_color="#f2f3f5", text=r["text"].replace("∩", "🎧"))
            if r.get("kind") == "printed_box" and isinstance(r.get("text"), str)
            else dict(r, text=r["text"].replace("∩", "🎧"))
            if isinstance(r.get("text"), str) and "∩" in r["text"]
            else r
            for r in rows
        ]
    if dev.id == "xone-96" and face == "rear":
        return [r for r in rows if r.get("text") not in ("CH 1", "CH 2", "CH 3", "CH 4")]
    return rows


def wall(dev, face, mark, draw, xy, fg):
    if dev.id != "xone-96" or face != "rear":
        return
    # Native rear photo 96-Rear-2800.jpg, indexed to the socket geometry.
    fg = "#edeef0"
    for f, c in dev.ctrls:
        if f != "rear":
            continue
        x, z = c["x_rear_view"], c["z"]
        if c["id"].endswith("_usb_ln_ph"):
            n = c["id"][7]
            mark(x + 6.3, z + 0.85, "USB", 1.92, fg, 5.1)
            mark(x + 6.3, z - 0.97, "CH" + n, 1.76, fg, 5.1)
            mark(x + 12.9, z + 0.85, "LN / PH", 1.73, fg, 7.1)
            draw.rectangle((*xy(x-3.0,87.35), *xy(x+3.0,84.6)), fill=fg)
            mark(x, 85.95, "LINE", 2, "#151517", 5.8)
            mark(x + 6.8, 85.95, n, 3.25, fg, 3)
            mark(x + 14.0, 85.95, "PHONO", 2, fg, 7.5)
        if c["id"] == "rear.line_hiz":
            mark(x, z+7.4, "HI Z", 1.83, fg, 6.5)
            mark(x, z-5.14, "LINE / HI Z", 1.71, fg, 10.1)
            mark(x, z-6.94, "RTN A / SND 1", 1.65, fg, 11.7)


def panels(d, marks):
    if d.id == "xone-96":
        # MUTE is outside the 14.48 mm circular switch well.
        return [dict(m, rect=[316.2,192.38,323.65,195.14]) if m.get("text") == "MUTE" else m for m in marks]
    return marks


def print_control(d, c, text, segment, white, dim):
    return False
