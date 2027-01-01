# ---- 1. sources ------------------------------------------------------------------------------------------------------------
P.source(
    "SPEC",
    url="https://www.reloop.com/reloop-mixtour",
    title="Maker's product page: technical data (129 x 310 x 26 mm, 809 g), box contents",
    kind="page",
)
M = "manual/Reloop-Mixtour_Quickstart_Guide.pdf"
P.source("NAMES", M, page=2, title="Quick start guide V1.2 p.2: names of the 20 numbered controls")
P.source("PADS", M, page=3, title="Quick start guide V1.2 p.3: T and C mode of the keys")
P.source("USE", M, page=4, title="Quick start guide V1.2 p.4: connections")
P.source("PRESS", "manual/PR-Reloop-Mixtour-01-2016-GB.pdf", page=1, title="Maker's press release, Muenster, 20 January 2016")
for k, n, t, tol in (
    ("TP", "TP", "straight from above, switched on", 0.2),
    ("PP", "PP", "three-quarter view, front and right end", 0.3),
    ("AB1", "AB1", "three-quarter view, front and left end", 0.3),
    ("FR", "FR", "front wall straight on", 0.25),
    ("BA", "BA", "rear wall straight on", 0.2),
    ("AB2", "AB2", "low view, front and right end", 0.4),
    ("AB3", "AB3", "low view, rear wall and left end", 0.7),
):
    P.source(k, f"reloop_235385_Reloop_{n}.jpg", title=f"Maker's studio photo, 2,953 px: {t}", tag="photo", tol=tol)
P.source(
    "TEA",
    "bonedo_reloop_mixtour_teaser.jpg",
    title="Magazine bonedo.de, studio photo of its test unit, 2,560 px: keys lit and unlit",
    tag="photo",
    tol=0.5,
)
P.source(
    "USED",
    "marktplaats_11d2aaf1-37c3-4994-a7ae-080e041fa94d.jpg",
    title="Photo of a used unit from above, switched off, with power supply, USB, Lightning and OTG cable",
    tag="photo",
    tol=1.5,
)
P.source(
    "USED2",
    "marktplaats_13a3a451-55ec-4413-b3e0-0f63315f35aa.jpg",
    title="Photo of the same used unit with its box",
    tag="photo",
    tol=2,
)
P.source("DETFX", "reloop_detail_fx.jpg", title="Maker picture, FILTER / FX sections from above, close")
P.source(
    "DETNAV",
    "reloop_detail_track_navigation.jpg",
    title="Maker picture, LOAD keys, TRACK SELECT knob, headphone keys and BACK from above, close",
)
T = P.drawing("work/layout.json", "TP")
a = lambda v, how, tol=0.2: photo(v, "TP", how, tol)  # from above
f = lambda v, how, tol=0.25: photo(v, "FR", how, tol)  # front wall
b = lambda v, how, tol=0.2: photo(v, "BA", how, tol)  # rear wall
m = lambda v, how, tol=0.3: photo(v, "PP+AB1", how, tol)  # where the rays of two solved pictures meet
NUM = lambda *v: [round(float(q), 3) for q in v]
