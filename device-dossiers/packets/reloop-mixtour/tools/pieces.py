# ---- 3. pieces -------------------------------------------------------------------------------------------------------------
BLACK, SOFT, GLOSS, PRINT, DIM, BLUE, MILK = "#212020", "#1a1a1a", "#0c0c0c", "#c9cdcb", "#a9adab", "#6fb9d8", "#c9c7d0"
GREEN, ORANGE, WHITE, FXBLUE = "#b0d43f", "#e08a2c", "#fdfaf4", "#6f9cf0"  # lit keys as on TP and PP
BAND = "#aeb4b3"
pol = lambda ang, q: (
    q * math.sin(math.radians(ang)),
    -q * math.cos(math.radians(ang)),
)  # angle from the rear edge, clockwise from above
CX, CY = 64.5, 155.0
up = lambda z: round(HV + z, 3)  # z above the top face -> above the desk
SEAM = up(-2.65)

# --- shells. The lower shell leans inward on three sides (ends 11 deg, front 11.7 deg); the rear wall is upright.
TAPER = [[6.3, 1.0], [5.2, 1.35], [4.5, 2.1], [4.1, 3.0], [0.0, SEAM]]
opening = lambda x0, x1, z0, z1, r=0.3: dict(
    box=[round(x1 - x0, 3), 7.0, round(z1 - z0, 3)], r=r, at=[round((x0 + x1) / 2 - CX, 3), -154.6, round(z0, 3)], cut=True
)
round_opening = lambda x, z, dia: dict(cyl=[dia, 7.0], at=[round(x - CX, 3), -157.1, round(z, 3)], axis=[0, 1, 0], cut=True)
R_ = 0.25  # the rear camera reads the top face 0.25 too low at the rear edge: added to every height of the rear wall
rz_ = lambda z: round(HV + z + R_, 2)
IOS, USB, DC = (13.4, 27.6, rz_(-16.45), rz_(-3.8)), (36.7, 49.2, rz_(-16.45), rz_(-5.5)), (92.3, 101.95, rz_(-16.5), rz_(-5.15))
RCA_X, RCA_Z, PWR = dict(white=63.4, red=78.3), rz_(-10.1), (113.4, rz_(-10.5))
recess = lambda x0, x1, x2, x3, z0, z1: dict(
    xy=[[x0 - CX, 157.0], [x3 - CX, 157.0], [x3 - CX, 154.9], [x2 - CX, 150.6], [x1 - CX, 150.6], [x0 - CX, 154.9]],
    h=round(z1 - z0, 2),
    at=[0, 0, z0],
    cut=True,
)
line_ = lambda *pts: dict(path=[[round(x - CX, 2), -154.12, round(z, 2)] for x, z in pts], dia=0.35, cut=True)
P.part(
    "lower_shell",
    "Lower shell: bottom, front wall, rear wall and both ends in one moulding",
    "chassis",
    dict(
        w=b(128.5, "at the seam", 0.3),
        d=m(309.0, "rear wall to the front wall at the seam", 0.6),
        h=b(22.35, "seam to case bottom", 0.3),
    ),
    look=dict(type="chassis"),
    dims=dict(
        end_wall_in_mm=b(4.1, "each end stands this much further in at the lower edge", 0.3),
        front_wall_in_mm=m(4.3, "the front wall at the lower edge against the seam", 0.4),
        lower_edge_r=b(2.0, "rounding at the lower edge", 0.5),
        corner_r=a(3.2, "upright corners", 0.5),
        wall=est(2.5, "usual for a moulded case of this size; no cut edge is seen", 0.8),
        front_recess_floor_y=m(305.6, "upright floor of both front recesses: it meets the leaning wall at the lower edge", 0.6),
        rear_wall_y=m(0.9, "the upper shell stands out over the rear wall", 0.4),
    ),
    profile=dict(
        kind="solids",
        base="desk; x and y from the middle of the unit",
        c="photo",
        src="BA+FR+PP+AB1",
        tol=0.4,
        solids=[
            dict(
                inset=TAPER,
                w=128.5,
                d=332.0,
                r=3.2,
                at=[-0.15, -10.9, 0],
                colour=BLACK,
                within=dict(box=[128.5, 330.0, 40.0], r=3.2, at=[-0.15, 10.9, 0]),
            ),
            dict(
                box=[122.0, 304.0, 2.3], r=2.4, at=[-0.15, 0, round(SEAM - 2.0, 3)], colour="#0a0a0a"
            ),  # lip behind the seam: no light comes through it
            dict(box=[113.0, 298.0, 40.0], r=2.0, at=[-0.15, -2.5, 3.5], cut=True),
            recess(7.3, 10.8, 24.9, 26.1, 0.0, up(-4.0)),
            recess(102.5, 104.3, 117.9, 119.8, 2.2, up(-3.6)),
            opening(*IOS),
            opening(*USB, r=0.8),
            opening(*DC, r=0.8),
            round_opening(RCA_X["white"], RCA_Z, 12.9),
            round_opening(RCA_X["red"], RCA_Z, 12.9),
            round_opening(*PWR, 10.8),
            line_(
                (13.4, rz_(-2.75)),
                (3.95, rz_(-2.75)),
                (8.0, rz_(-23.25)),
                (120.3, rz_(-23.3)),
                (124.2, rz_(-2.8)),
                (27.6, rz_(-2.8)),
            ),
        ],
    ),
    material="moulded plastic",
    colour=BLACK,
    finish="black, fine even grain, satin",
    detail=[
        "Both ends and the front wall lean inward toward the desk; the rear wall is upright.",
        "Two finger recesses in the front wall: left for the LED METER switch, right for the headphone socket. Their floors are upright, so they get shallower downward; the left one runs out at the lower edge, the right one ends just above it.",
        "A fine groove, 0.3 mm, frames the field with the sockets on the rear wall.",
        "A dark seam, 0.3 mm, lies between the two shells all round; a lip behind it closes it (seen only as a dark line, so the shape of the lip is a guess).",
    ],
    refs=[
        ("FR", "front wall, recesses, both leaning ends"),
        ("BA", "rear wall, openings, groove"),
        ("AB1", "left end, front corner"),
        ("AB2", "right end, corners"),
        ("AB3", "rear wall upright, left end"),
    ],
    build=[
        "Tapered box with 3.2 mm corners, cut off upright at the rear.",
        "Hollow it, 2.5 mm walls.",
        "Cut the two recesses with sloping sides.",
        "Cut the six openings and the fine groove in the rear wall.",
    ],
    unknown=["whole underside: spindle cavity, screws, label", "inside", "thickness of the walls"],
)
P.part(
    "top_cover",
    "Upper shell, flat top",
    "plate",
    dict(w=a(126.6, "flat part between the rounded edges", 0.4), d=a(307.6, "flat part between the rounded edges", 0.4), h=COVER),
    look=dict(type="plate"),
    dims=dict(edge_round=b(1.2, "the edge is rounded: see the piece cover_rim", 0.3)),
    material="moulded plastic",
    colour=BLACK,
    finish="black, fine even grain, printed",
    detail=[
        "One moulding with the rounded rim; it is given as two pieces only so that the openings and the print lie on a flat plate."
    ],
    refs=[
        ("TP", "openings and printing"),
        ("PP", "grain and rounded edge"),
        ("USED", "real look, switched off"),
        ("TEA", "gaps round the keys"),
    ],
    build=["Plate with one opening for every control.", "Print the artwork."],
)
P.part(
    "cover_rim",
    "Upper shell, rounded rim",
    "strip",
    dict(w=W, d=D, h=COVER),
    look=dict(type="plate"),
    dims=dict(corner_r=a(3.2, "corner", 0.4), flat_edge=b(1.0, "upright part of the edge", 0.2)),
    profile=dict(
        kind="solids",
        base="seam",
        c="photo",
        src="BA+FR+TP",
        tol=0.2,
        solids=[
            dict(
                inset=[[0.45, 0], [0.05, 0.6], [0.0, 0.75], [0.0, 1.15], [0.15, 1.65], [0.5, 2.05], [1.2, 2.35]],
                w=129.0,
                d=310.0,
                r=3.4,
                colour=BLACK,
            ),
            dict(box=[126.6, 307.6, 6.0], r=3.2, at=[0, 0, -2.0], cut=True),
        ],
    ),
    material="moulded plastic",
    colour=BLACK,
    finish="black, fine even grain; a bright line runs along the rounding",
    detail=["Stands out about 0.9 mm over the rear wall; flush with the ends and the front wall."],
    refs=[
        ("BA", "outline at both ends"),
        ("FR", "outline at both ends"),
        ("TP", "corner and width of the rounding"),
        ("AB2", "real look"),
    ],
    build=["Ring with the given outline, joined to the flat top without a seam."],
)
P.part(
    "foot",
    "Foot block",
    "foot",
    dict(
        w=b(28.2, "27.7 left and 28.65 right, on the front and the rear picture", 0.7),
        d=est(12.0, "no picture shows the underside", 10),
        h=FOOT,
    ),
    look=dict(type="foot"),
    profile=dict(
        kind="solids",
        base="desk",
        c="photo",
        src="FR+BA",
        tol=0.5,
        solids=[dict(pts=[[-14.1, 0], [12.9, 0], [14.1, 1.05], [-14.1, 1.05]], d=12.0, colour="#101010")],
    ),
    material="black, plastic or rubber",
    colour="#101010",
    finish="matt",
    detail=["Outer end upright, inner end slopes at about 45 degrees."],
    refs=[("FR", "two blocks under the front, their ends"), ("BA", "the same two blocks seen from behind")],
    build=["Extrude the outline."],
    unknown=["length from front to rear: four short blocks or two long rails", "material"],
)


# --- knobs
def flutes(n, first, r0, r1, z0, z1, deep, wide, skip=()):
    "round grooves that follow the cone of the knob, with a round lower end"
    q = (wide * wide / 4 + deep * deep) / (2 * deep)
    lean = (r0 - r1) / (z1 - z0)
    out = []
    for k in range(n):
        ang = first + 360 / n * k
        if round(ang % 360, 1) in skip:
            continue
        x, y = pol(ang, r0 - deep + q)
        ux, uy = pol(ang, -lean)
        out.append(
            dict(
                cyl=[round(2 * q, 3), z1 - z0 + 2],
                at=[round(x, 3), round(y, 3), z0],
                axis=[round(ux, 4), round(uy, 4), 1.0],
                cut=True,
            )
        )
    return out


def fluted(rs, rb, rt, ztop, zs, n, first, line, w, inner):
    "rs skirt, rb body at the foot, rt body at the top, zs top of the skirt, inner = inner end of the pointer on the top"
    body = [
        dict(
            rz=[[0, zs - 0.2], [rb, zs - 0.2], [rb, zs], [rt, ztop - 0.6], [rt - 0.18, ztop - 0.18], [rt - 0.6, ztop], [0, ztop]],
            colour=SOFT,
        )
    ]
    return (
        body
        + flutes(n, first, rb - 0.05, rt, 2.6, ztop, 0.35, 1.3, skip=(0.0,))
        + [
            dict(rz=[[0, -0.8], [rs, -0.8], [rs, 0.0], [rb + 0.45, zs - 0.35], [rb, zs], [0, zs]], colour=GLOSS),
            dict(
                pts=[
                    [-(rb + 0.05), zs],
                    [-(rt + 0.05), ztop - 0.6],
                    [-(rt - 0.12), ztop - 0.1],
                    [-(rt - 0.6), ztop + 0.05],
                    [-inner, ztop + 0.05],
                    [-inner, ztop - 0.4],
                    [-(rt - 1.0), ztop - 0.4],
                    [-(rb - 1.0), zs],
                ],
                d=w,
                turn=90,
                colour=line,
            ),
        ]
    )


TURN = lambda how: a(300, how, 4)
P.part(
    "knob_small",
    "Small knob, white pointer",
    "knob",
    dict(
        dia=b(12.4, "body at the foot"),
        skirt_dia=m(15.3, "glossy skirt at the panel", 0.4),
        h=m(16.82, "flat top above the panel: 8 knobs, spread 0.06", 0.1),
    ),
    look=dict(type="knob", style="pointer fluted skirt", body_color=SOFT, cap_color="#232222", pointer_color="#f2f2f0"),
    dims=dict(
        top_dia=b(10.7, "at the upper edge"),
        skirt_h=b(1.6, "upper edge of the skirt"),
        flute_count=12,
        flute_from=b(2.65, "round lower end of the grooves"),
        pointer_w=b(1.16, "white line"),
        pointer_from_r=m(2.15, "inner end on the top", 0.2),
        opening_dia=a(16.5, "dark hole in the cover", 0.3),
        edge_r=b(0.5, "upper edge", 0.2),
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="BA+PP+AB1",
        tol=0.2,
        solids=fluted(7.65, 6.2, 5.35, 16.82, 1.6, 12, 0, "#f2f2f0", 1.16, 2.15),
    ),
    material="plastic with a soft matt coat, glossy skirt, white line moulded in",
    colour=SOFT,
    finish="body and top matt, skirt glossy",
    detail=[
        "12 fine round grooves, 30 degrees apart; the white line stands in the place of one.",
        "Each groove ends in a small round hollow that catches the light.",
        "The line runs from the top over the edge down to the skirt.",
        "On the maker's unit the knobs lean by up to 0.4 mm at the top: play on the shaft.",
    ],
    motion=dict(kind="rotate", axis="z", range_deg=TURN("outer dots of the scale at -150 and +150 degrees")),
    mount="push fit on the potentiometer shaft",
    refs=[
        ("BA", "side outline, straight on"),
        ("TP", "from above, 12 grooves"),
        ("PP", "skirt, grooves, line"),
        ("AB1", "the same from the left"),
        ("TEA", "real look"),
    ],
    build=["Revolve body and skirt.", "Cut 11 leaning grooves with round lower ends.", "Lay in the white line."],
    unknown=["shaft"],
)
P.part(
    "knob_filter",
    "FILTER knob, light blue pointer",
    "knob",
    dict(
        dia=m(16.4, "body at the foot", 0.4),
        skirt_dia=m(19.8, "glossy skirt at the panel", 0.5),
        h=m(13.75, "flat top above the panel", 0.3),
    ),
    look=dict(type="knob", style="pointer fluted skirt", body_color=SOFT, cap_color="#232222", pointer_color="#8fd0ea"),
    dims=dict(
        top_dia=m(14.8, "at the upper edge"),
        skirt_h=m(1.7, "upper edge of the skirt", 0.4),
        flute_count=16,
        flute_from=est(2.6, "as on the small knob; the light dots at the lower ends stand alike", 0.4),
        pointer_w=m(1.25, "light blue line"),
        pointer_from_r=m(4.0, "inner end on the top", 0.2),
        opening_dia=T["hole_filter1"].dia,
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="PP+AB1+TP",
        tol=0.3,
        solids=fluted(9.9, 8.2, 7.4, 13.75, 1.7, 16, 0, "#8fd0ea", 1.25, 4.0),
    ),
    material="plastic with a soft matt coat, glossy skirt, light blue line",
    colour=SOFT,
    finish="body and top matt, skirt glossy",
    detail=["16 fine round grooves, 22.5 degrees apart; the line stands in the place of one."],
    motion=dict(kind="rotate", axis="z", range_deg=TURN("ends of the printed arc at -150 and +150 degrees")),
    refs=[
        ("PP", "side, skirt, grooves"),
        ("AB1", "the same from the left"),
        ("TP", "from above"),
        ("DETFX", "from above, close"),
        ("TEA", "real look"),
    ],
    build=["As the small knob, larger and lower."],
    unknown=["shaft"],
)
P.part(
    "knob_cue",
    "CUE VOL and CUE MIX knob",
    "knob",
    dict(dia=m(9.7, "over the fine ribs", 0.3), h=m(10.6, "rear picture 10.8, front picture 10.4", 0.3)),
    look=dict(type="knob", style="pointer fluted smooth", body_color=SOFT, cap_color="#232222", pointer_color="#f4f4f2"),
    dims=dict(
        top_dia=m(7.5, "flat top inside the bevel"),
        bevel_w=m(1.1, "bevel seen from above"),
        bevel_h=f(1.05, "bevel, front picture"),
        rib_count=est(90, "fine upright ribs; too fine to count", 25),
        pointer_w=m(1.3, "white bar"),
        pointer_len=m(3.5, "from the edge inward", 0.3),
        opening_dia=T["hole_cuevol"].dia,
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FR+BA+PP+AB1",
        tol=0.3,
        solids=[
            dict(rz=[[0, -1.0], [4.95, -1.0], [4.85, 9.55], [0, 9.55]], colour="#161616"),
            dict(rz=[[0, 9.5], [4.8, 9.5], [3.75, 10.55], [0, 10.6]], colour="#3a3a3b", metal=True),
            dict(cyl=[7.5, 0.05], at=[0, 0, 10.58], colour="#232222"),
            dict(
                pts=[[-4.75, 9.35], [-4.75, 9.65], [-3.7, 10.68], [-1.3, 10.68], [-1.3, 10.4], [-3.6, 10.4], [-4.4, 9.35]],
                d=1.3,
                turn=90,
                colour="#f4f4f2",
            ),
        ],
    ),
    material="plastic",
    colour=SOFT,
    finish="body matt with fine upright ribs, bevel glossy like polished metal, top matt",
    detail=["The bevel mirrors light in bright and dark sectors.", "The white bar runs from the top down over the bevel."],
    motion=dict(
        kind="rotate",
        axis="z",
        range_deg=est(290, "both stand at the left end in the maker's pictures, about 145 degrees from the rear", 15),
    ),
    refs=[
        ("PP", "bevel, ribs, white bar"),
        ("AB1", "the same from the left"),
        ("FR", "side outline"),
        ("BA", "side outline"),
        ("TP", "from above"),
    ],
    build=["Revolve body and bevel.", "Fine upright ribs on the body.", "Lay the white bar over top and bevel."],
    unknown=["number of ribs"],
)
P.part(
    "knob_browse",
    "TRACK SELECT encoder knob",
    "encoder",
    dict(
        dia=m(23.0, "side outline, front and rear picture"),
        h=m(11.8, "11.3 from three-quarter views, 11.8 front, 12.1 rear", 0.4),
    ),
    look=dict(type="encoder", style="metal_top no_pointer", body_color="#131313", cap_color="#4a4846"),
    dims=dict(
        top_dia=m(22.3, "turned face"), edge_bevel=f(0.4, "bright bevel round the face", 0.15), opening_dia=T["hole_browse"].dia
    ),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="FR+BA+PP+AB1",
        tol=0.4,
        solids=[
            dict(rz=[[0, -1.5], [11.6, -1.5], [11.5, 11.3], [0, 11.3]], colour="#131313"),
            dict(rz=[[0, 11.2], [11.5, 11.2], [11.15, 11.8], [0, 11.8]], colour="#57544f", metal=True),
        ],
    ),
    material="black plastic body, aluminium face (est)",
    colour="#131313",
    finish="body smooth satin black; face turned, light runs from the middle in sectors",
    detail=["No pointer: turns without end.", "Smooth side, no ribs.", "Thin bright bevel between face and side."],
    motion=dict(kind="rotate", axis="z", range_deg=None),
    refs=[
        ("PP", "face, bevel, side"),
        ("AB1", "the same from the left"),
        ("FR", "side outline"),
        ("DETNAV", "from above, close"),
        ("TEA", "real look"),
    ],
    build=["Revolve the outline.", "Give the face a circular brushed (anisotropic) metal look."],
    unknown=["whether it can be pressed: the quick start guide names turning only"],
)

# --- fader caps: one moulding for all three faders
WIDE = [[11.1, 2.2], [10.35, 16.2], [10.0, 16.95], [9.2, 17.35]]
NARROW = [[4.95, 2.2], [3.3, 15.4], [2.9, 16.6], [2.1, 17.35]]
sides = lambda L, s=0.0, t_=0.0: [[round(x - s, 3), round(min(z, 17.35 - t_), 3)] for x, z in L] + [
    [-round(x - s, 3), round(min(z, 17.35 - t_), 3)] for x, z in reversed(L)
]
for id, name, typ in (("fader_cap", "Channel fader cap", "channel_fader"), ("crossfader_cap", "Crossfader cap", "crossfader")):
    P.part(
        id,
        name,
        "fader_cap",
        dict(
            cap=dict(
                w=f(22.2, "long side at the foot, 18.44 px/mm at the caps"),
                d=f(9.9, "short side at the foot, crossfader seen end on"),
                h=f(17.35, "17.26 crossfader, 17.6 channel caps", 0.3),
                color=SOFT,
                finish="satin",
                line=True,
                line_color="#f4f4f2",
            )
        ),
        look=dict(type=typ),
        dims=dict(
            base_above_panel=f(2.2, "free gap under the cap", 0.3),
            top_w=f(18.4, "flat top, long side", 0.4),
            top_d=f(4.2, "flat top, short side", 0.4),
            upper_width=f(6.6, "short side just under the rounding"),
            line_w=f(1.05, "white line"),
            lever_w=f(3.7, "steel lever along the travel"),
            lever_t=f(1.0, "steel lever across"),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="FR",
            tol=0.25,
            solids=[
                dict(pts=sides(WIDE), d=10.0, within=dict(pts=sides(NARROW), d=22.4, turn=90), colour=SOFT),
                dict(box=[30, 1.05, 2.0], at=[0, 0, 17.2], cut=True),
                dict(pts=sides(WIDE, -0.02, 0.1), d=1.05, colour="#f4f4f2"),
                dict(box=[1.0, 3.7, 9.0], at=[0, 0, -5.0], colour="#8d8c8a", metal=True),
            ],
        ),
        material="plastic with a soft matt coat, white insert, steel lever",
        colour=SOFT,
        finish="satin black, fine grain",
        detail=[
            "The white line runs over the top and down both narrow ends.",
            "Both broad faces carry the maker's emblem, sunk by a few tenths of a millimetre, 45 degrees askew: leave them plain.",
            "A bright steel lever shows in the gap under the cap.",
        ],
        motion=dict(kind="slide", axis="y" if typ == "channel_fader" else "x", travel_mm=pub(45.0, "SPEC", "45 mm faders")),
        mount="push fit on the lever",
        refs=[
            ("FR", "both outlines: channel caps from the broad side, crossfader from the narrow side"),
            ("PP", "top, line, grain"),
            ("AB1", "the same from the left"),
            ("TEA", "real look"),
            ("TP", "from above"),
        ],
        build=[
            "Take the body that both outlines share.",
            "Round the edges by 0.8 mm.",
            "Cut the groove and lay in the white strip.",
            "Add the lever.",
        ],
        unknown=[],
        same_as=None if typ == "channel_fader" else "fader_cap",
    )

# --- keys: milky clear body, black field printed on top, words left clear
GAP = "dark gap round the key in TEA and PP"


def key(id, name, w, d, h, r, fw, fd, light, off, what, kind="button", style="framed", rubber=False, travel=0.5, refs=()):
    hh, W_, D_ = float(h), float(w), float(d)
    P.part(
        id,
        name,
        kind,
        dict(w=w, d=d, h=h),
        look=dict(type="performance_pad" if kind == "pad" else "button", style=style, light=light, photo_color=light),
        dims=dict(
            corner_r=a(r, "corner", 0.3),
            top_print_w=fw,
            top_print_d=fd,
            opening_w=a(W_ + 1.0, GAP, 0.4),
            opening_d=a(D_ + 1.0, GAP, 0.4),
            opening_corner_r=a(r + 0.3, GAP, 0.3),
        ),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="TP+PP+AB1",
            tol=0.25,
            solids=[
                dict(
                    inset=[[0, -2.0], [0, round(hh - 0.45, 2)], [0.15, round(hh - 0.12, 2)], [0.5, round(hh, 2)]],
                    w=NUM(W_)[0],
                    d=NUM(D_)[0],
                    r=r,
                    colour=light,
                    glow=0.35,
                ),
                dict(
                    box=[NUM(fw)[0], NUM(fd)[0], 0.06],
                    r=max(r - 0.2, 0.2),
                    bevel=0.02,
                    at=[0, 0, round(hh - 0.02, 2)],
                    colour="#111110",
                ),
            ],
        ),
        material="milky clear rubber, black print on top" if rubber else "milky clear plastic, black print on top",
        colour=light,
        finish="sides satin, print matt",
        light=dict(colour=light, where="sides, frame round the black field and the clear words", off=off),
        motion=dict(kind="press", axis="z", travel_mm=est(travel, "usual for this kind of key", 0.3)),
        printed=what,
        refs=[
            ("TP", "plan, lit"),
            ("PP", "sides and height"),
            ("AB1", "sides and height"),
            ("TEA", "lit and unlit, gaps"),
            *refs,
        ],
        build=["Box with nearly upright sides.", "Black field on top with the words left clear.", "Light it from inside."],
    )


hz = lambda v, how="the height at which three pictures agree", tol=0.25: m(v, how, tol)
p10, p10f = T["pad1_0"], (a(17.3, "black field"), a(8.5, "black field"))
key(
    "pad",
    "Trigger key (LOOP, SYNC, CUE, PLAY)",
    p10.w,
    p10.h,
    hz(2.75),
    0.6,
    *p10f,
    GREEN,
    "white-grey, smoky (TEA, USED)",
    "a word at the upper left, a clear box with C1 to C4 at the lower right",
    kind="pad",
    style="framed pad_rgb",
    rubber=True,
    refs=[("USED", "switched off")],
)
key(
    "key_load",
    "LOAD key",
    T["load1"].w,
    T["load1"].h,
    hz(1.55),
    0.5,
    T["load1t"].w,
    T["load1t"].h,
    WHITE,
    "grey-lilac sides, grey word",
    "LOAD",
    refs=[("DETNAV", "from above, close")],
)
key(
    "key_cue",
    "Headphone CUE key",
    T["cue1"].w,
    T["cue1"].h,
    hz(1.4),
    0.5,
    T["cue1t"].w,
    T["cue1t"].h,
    ORANGE,
    "pale grey sides and sign (USED)",
    "headphone sign",
    refs=[("DETNAV", "from above, close")],
)
key(
    "key_small",
    "SHIFT and BACK key",
    T["shift"].w,
    T["shift"].h,
    hz(1.55),
    0.5,
    T["shiftt"].w,
    T["shiftt"].h,
    WHITE,
    "grey-lilac sides, grey word",
    "SHIFT; BACK with an arrow",
    refs=[("DETNAV", "from above, close")],
)
for id, name, q, qf, h, light, off, what in (
    ("key_mode", "Round mode key T", T["t1"], a(6.0, "black field"), hz(2.75), GREEN, "white (TEA)", "T"),
    ("key_mode_c", "Round mode key C", T["c1"], a(6.0, "black field"), hz(2.75), ORANGE, "white (TEA)", "C, dark in a clear box"),
    ("key_fx", "Round FX key", T["fx1"], T["fx1t"].dia, hz(1.55), FXBLUE, "grey-lilac (USED)", "FX"),
):
    hh, rr = float(h), round(float(q.dia) / 2, 3)
    P.part(
        id,
        name,
        "button",
        dict(dia=q.dia, h=h),
        look=dict(type="button", style="round_icon", light=light),
        dims=dict(top_print_dia=qf, opening_dia=a(float(q.dia) + 0.9, GAP, 0.4)),
        profile=dict(
            kind="solids",
            base="top face",
            c="photo",
            src="TP+PP+AB1",
            tol=0.25,
            solids=[
                dict(
                    rz=[[0, -2.0], [rr, -2.0], [rr, hh - 0.5], [rr - 0.15, hh - 0.15], [rr - 0.55, hh], [0, hh]],
                    colour=light,
                    glow=0.4,
                ),
                dict(cyl=[NUM(qf)[0], 0.06], at=[0, 0, round(hh - 0.02, 2)], colour="#111110"),
            ],
        ),
        material="milky clear plastic, black print on top",
        colour=light,
        finish="sides satin, print matt",
        light=dict(colour=light, where="ring, sides and letters", off=off),
        motion=dict(kind="press", axis="z", travel_mm=est(0.5, "usual for a tact switch", 0.3)),
        printed=what,
        refs=[("TP", "plan, lit"), ("PP", "sides and height"), ("TEA", "lit and unlit"), ("AB1", "sides and height")],
        build=["Short cylinder with a rounded upper edge.", "Black disc on top with the letters left clear."],
        same_as="key_mode" if id == "key_mode_c" else None,
    )
P.part(
    "led_filter",
    "Filter lamp",
    "led",
    dict(dia=T["filterled1"].dia, h=est(0.2, "flat dome, flush with the panel in all pictures", 0.2)),
    look=dict(type="lamp", style="led", light="#5eafcd"),
    dims=dict(opening_dia=a(2.5, "hole", 0.2)),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="TP",
        tol=0.2,
        solids=[dict(rz=[[0, -1.5], [1.15, -1.5], [1.15, 0.05], [0.7, 0.2], [0, 0.25]], colour="#7fc6e4", glow=0.9)],
    ),
    material="clear plastic",
    colour="#7fc6e4",
    light=dict(colour="#3f8cff", where="whole lamp, when the filter knob is off its middle", off="dark, smoky (USED)"),
    refs=[("TP", "plan, lit"), ("DETFX", "lit, close"), ("USED", "switched off")],
    build=["Small dome set into the panel."],
)
P.part(
    "led_segment",
    "Window of a level lamp",
    "lens",
    dict(w=T["led1_1"].w, d=T["led1_1"].h, h=est(0.1, "flush; a fine edge shows round each window", 0.1)),
    look=dict(type="lamp", style="led_rect", light="#c8de55"),
    dims=dict(opening_w=a(2.3, "window", 0.15), opening_d=a(5.15, "window", 0.15), opening_corner_r=a(0.15, "window", 0.1)),
    profile=dict(
        kind="solids",
        base="top face",
        c="photo",
        src="TP",
        tol=0.15,
        solids=[dict(box=[2.19, 5.04, 1.5], r=0.12, at=[0, 0, -1.45], colour="#8c919c")],
    ),
    material="smoky clear plastic",
    colour="#8c919c",
    finish="satin",
    light=dict(colour="#c8de55", where="whole window: three green, one amber, OVR at the rear", off="smoky grey (TEA)"),
    refs=[("TP", "plan, four of five lit"), ("TEA", "switched off"), ("PP", "from the front right")],
    build=["Bar set flush into its window."],
    unknown=["colour of OVR when lit: off in every picture"],
)
P.part(
    "slot_floor",
    "Black floor under a fader slot",
    "bezel",
    dict(w=est(6.0, "wider than the slot", 3), d=est(60.0, "longer than the slot", 4), h=est(0.6, "black film", 0.4)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        base="its own underside",
        c="est",
        src="TP",
        tol=2,
        solids=[dict(box=[6.0, 60.0, 0.6], r=0.3, colour="#050505")],
    ),
    material="black film or fader body (est)",
    colour="#050505",
    finish="matt",
    refs=[
        ("TP", "dark slot, a brass contact strip shows at the left end of the crossfader slot"),
        ("PP", "nothing is seen in the slot"),
    ],
    build=["Put it 4 mm below the panel."],
    unknown=["what really lies under the slots"],
)

# --- front wall
P.part(
    "meter_switch_frame",
    "LED METER switch, window",
    "bezel",
    dict(w=f(8.8, "window"), hgt=f(5.4, "window"), h=est(0.6, "metal plate of the switch behind the window", 0.4)),
    look=dict(type="bezel"),
    profile=dict(
        kind="solids",
        base="floor of the window",
        c="photo",
        src="FR",
        tol=0.3,
        solids=[dict(box=[8.8, 5.4, 0.3], r=0.1, colour="#0a0a0a")],
    ),
    material="dark metal",
    colour="#0a0a0a",
    finish="satin, scratched",
    refs=[("FR", "window with the bare plate at the left"), ("AB1", "recess")],
    build=["Dark floor behind the window."],
)
P.part(
    "meter_switch_knob",
    "LED METER switch, slider",
    "switch",
    dict(
        w=f(6.0, "slider with ribs; right end lies in the dark", 0.6),
        hgt=f(3.8, "slider"),
        h=est(1.0, "stays inside the recess", 0.6),
    ),
    look=dict(type="switch", style="slide", cap_color="#1b1b1b"),
    dims=dict(rib_count=5, rib_pitch=f(1.05, "upright ribs"), rib_w=f(0.35, "ribs")),
    profile=dict(
        kind="solids",
        base="floor of the window",
        c="photo",
        src="FR",
        tol=0.4,
        solids=[dict(box=[6.0, 3.8, 0.7], r=0.1, colour="#161616")]
        + [dict(box=[0.4, 3.8, 0.35], at=[round(-2.45 + 1.05 * i, 2), 0, 0.65], colour="#343433") for i in range(5)],
    ),
    material="plastic",
    colour="#1b1b1b",
    finish="satin, ribbed",
    motion=dict(kind="slide", axis="x", travel_mm=f(2.6, "free length of the window", 0.7)),
    refs=[("FR", "ribs, window"), ("NAMES", "19: VU meter switch")],
    build=["Small block with five upright ribs."],
)
P.part(
    "jack_35",
    "3.5 mm headphone socket",
    "socket",
    dict(dia=f(6.9, "collar"), protrude=est(0.4, "collar stands a little out of the recess floor", 0.3)),
    look=dict(type="socket", style="jack_3_5 black"),
    dims=dict(hole_dia=f(3.6, "plug hole", 0.2), inner_dia=f(4.9, "inner edge of the collar", 0.3)),
    profile=dict(
        kind="solids",
        base="floor of the recess",
        c="photo",
        src="FR",
        tol=0.3,
        solids=[
            dict(
                rz=[[1.8, -3.0], [3.45, -3.0], [3.45, 0.25], [3.2, 0.4], [2.5, 0.4], [2.25, 0.1], [1.8, 0.1], [1.8, -3.0]],
                colour="#121212",
            ),
            dict(cyl=[3.6, 0.4], at=[0, 0, -3.0], colour="#020202"),
        ],
    ),
    material="black plastic collar",
    colour="#121212",
    finish="glossy",
    standard="3.5 mm TRS jack",
    refs=[("FR", "collar and hole"), ("USE", "3.5 mm headphones")],
    build=["Ring with a dark hole."],
)
# --- rear wall
P.part(
    "power_button",
    "POWER push button",
    "button",
    dict(dia=b(9.9, "button"), h=est(3.0, "stands out of its hole, length not measured", 1.5), hgt=b(9.9, "button")),
    look=dict(type="button", style="round"),
    dims=dict(
        hole_dia=b(10.8, "hole in the wall"), protrude=est(3.0, "seen from above in the used unit's photo; not measured", 1.5)
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        c="photo",
        src="BA",
        tol=0.6,
        solids=[dict(rz=[[0, -3.0], [4.95, -3.0], [4.95, 2.3], [4.6, 2.75], [3.0, 3.0], [0, 3.1]], colour="#1c1c1c")],
    ),
    material="plastic",
    colour="#1c1c1c",
    finish="satin black, slightly domed",
    motion=dict(kind="push push", axis="y", travel_mm=est(2.0, "the two signs on the wall show it in and out", 1)),
    refs=[("BA", "circle, dome"), ("AB3", "stands out of the wall"), ("USED", "seen from above")],
    build=["Revolve the outline."],
)
P.part(
    "dc_in",
    "DC IN socket",
    "socket",
    dict(w=b(8.8, "black block"), hgt=b(11.0, "black block"), protrude=est(0.1, "flush with the wall", 0.3)),
    look=dict(type="socket", style="dc"),
    dims=dict(
        hole_dia=b(6.3, "plug hole"),
        pin_dia=b(2.4, "steel pin, seen at the end of the hole", 0.4),
        hole_above_middle=b(0.9, "plug hole against the block"),
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        c="photo",
        src="BA",
        tol=0.3,
        solids=[
            dict(box=[8.8, 11.0, 6.0], r=0.3, at=[0, 0, -6.0], colour="#191919"),
            dict(cyl=[6.3, 8.0], at=[0.1, -0.9, -5.0], cut=True),
            dict(cyl=[2.4, 4.0], at=[0.1, -0.9, -5.0], bevel=0.8, colour="#b9b5ae", metal=True),
        ],
    ),
    material="black plastic, steel pin",
    colour="#191919",
    finish="satin",
    standard="DC barrel socket",
    refs=[("BA", "block, hole, pin"), ("USE", "power supply 12 V")],
    build=["Block with a round hole and a pin."],
    unknown=["plug size"],
)
for col, tint in (("white", "#e6e4de"), ("red", "#c5304f")):
    P.part(
        f"rca_{col}",
        f"MASTER OUT, {'left' if col == 'white' else 'right'} ({col})",
        "socket",
        dict(dia=b(7.7, "gold sleeve"), protrude=est(-0.5, "sits in a round hole of the wall; its end is about flush", 1.0)),
        look=dict(type="socket", style=f"rca_{col}"),
        dims=dict(
            hole_in_wall=b(12.9, "round hole of the wall"),
            inset_dia=b(6.2, "coloured insert"),
            pin_hole=b(3.4, "hole for the pin"),
        ),
        profile=dict(
            kind="solids",
            base="rear wall",
            c="photo",
            src="BA",
            tol=0.4,
            solids=[
                dict(box=[10.2, 11.8, 0.8], r=0.3, at=[0, 0, -4.0], colour="#7d2233" if col == "red" else "#a9a69d"),
                dict(
                    rz=[[3.1, -4.0], [3.85, -4.0], [3.85, -0.75], [3.6, -0.5], [3.1, -0.5], [3.1, -4.0]],
                    colour="#c9a45a",
                    metal=True,
                ),
                dict(rz=[[1.7, -4.0], [3.1, -4.0], [3.1, -0.6], [1.7, -0.9], [1.7, -4.0]], colour=tint),
                dict(cyl=[3.42, 0.3], at=[0, 0, -3.2], colour="#050505"),
                dict(box=[3.9, 1.5, 0.3], at=[0, 5.05, -3.2], colour="#6e5a34", metal=True),
            ],
        ),
        material="gold-plated sleeve, coloured insert, coloured plate behind",
        colour=tint,
        finish="plated",
        standard="RCA phono socket",
        refs=[("BA", "sleeve, insert, hole"), ("AB3", "from the side")],
        detail=[
            "The square plate behind the sleeve has the colour of the insert and lies in deep shade.",
            "A small brass tab shows below the sleeve, 3.9 mm wide.",
        ],
        build=["Set the socket in the round hole."],
        same_as=None if col == "white" else "rca_white",
    )
P.part(
    "usb_b",
    "USB type B socket",
    "socket",
    dict(w=b(11.9, "steel shell"), hgt=b(10.6, "steel shell"), protrude=est(0.2, "about flush with the wall", 0.4)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        opening_w=b(9.8, "plug opening"),
        opening_h=b(8.5, "plug opening"),
        tongue_w=b(5.5, "white tongue"),
        tongue_h=b(3.2, "white tongue"),
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        c="photo",
        src="BA",
        tol=0.3,
        solids=[
            dict(box=[11.9, 10.6, 7.0], r=0.5, at=[0, 0, -6.8], colour="#a5a39f", metal=True),
            dict(
                xy=[[-4.9, 4.25], [4.9, 4.25], [4.9, -2.2], [2.9, -4.25], [-2.9, -4.25], [-4.9, -2.2]],
                h=9.0,
                at=[0, 0, -6.0],
                cut=True,
            ),
            dict(box=[9.7, 8.4, 0.4], at=[0, 0, -6.4], colour="#d8d6d0"),
            dict(box=[5.5, 3.2, 5.0], r=0.3, at=[0, 0.05, -6.0], colour="#f1f0ec"),
        ],
    ),
    material="steel shell, white insulator",
    colour="#a5a39f",
    finish="plated",
    standard="usb-b-receptacle",
    refs=[("BA", "shell, opening, tongue"), ("USE", "USB")],
    build=["Steel frame with the usual six-cornered opening and a white tongue."],
)
PINS = [
    (2.05, -1.4),
    (-0.05, -1.4),
    (-2.05, -1.4),
    (2.55, 0.6),
    (0.55, 0.6),
    (-2.45, 0.6),
    (1.05, 2.6),
    (-1.05, 2.6),
]  # as seen from behind
P.part(
    "ios_din",
    "iOS Connection, round 8-pin socket",
    "socket",
    dict(w=b(13.6, "square black plate"), hgt=b(12.5, "square black plate"), protrude=est(0.0, "flush with the wall", 0.3)),
    look=dict(type="socket", style="mini_din"),
    dims=dict(
        ring_dia=b(10.3, "metal ring, inner edge"),
        insert_dia=b(7.7, "black insert"),
        pin_hole_dia=b(1.2, "pin holes"),
        pin_count=8,
        key_w=b(1.9, "slot in the insert, at the top"),
    ),
    profile=dict(
        kind="solids",
        base="rear wall",
        c="photo",
        src="BA",
        tol=0.3,
        solids=[
            dict(box=[13.6, 12.5, 6.0], r=0.2, at=[0, 0, -6.0], colour="#191919"),
            dict(cyl=[10.3, 9.0], at=[0, 0, -5.0], cut=True),
            dict(rz=[[4.95, -5.0], [5.15, -5.0], [5.15, -0.1], [4.95, -0.1], [4.95, -5.0]], colour="#8f8d88", metal=True),
            dict(cyl=[7.7, 4.4], at=[0, 0, -5.0], colour="#101010"),
        ]
        + [dict(cyl=[1.2, 3.0], at=[x, y, -1.8], cut=True) for x, y in PINS]
        + [dict(box=[1.9, 1.3, 5.0], at=[0, -3.4, -4.0], cut=True)],
    ),
    material="black plastic, metal ring",
    colour="#191919",
    finish="satin",
    standard="8-pin mini-DIN",
    refs=[("BA", "plate, ring, eight holes, key slot"), ("USED", "the cable with the round plug"), ("USE", "iOS connection")],
    build=["Square block with a round opening, metal ring, insert with eight holes."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=photo(6.8, "AB3", "along the end", 0.5), hgt=photo(2.7, "AB3", "height", 0.4), protrude=est(0.0, "a hole", 0.1)),
    look=dict(type="socket", style="kensington"),
    profile=dict(
        kind="solids",
        base="left end",
        c="photo",
        src="AB3",
        tol=0.5,
        solids=[dict(box=[6.8, 2.7, 0.06], r=1.0, at=[0, 0, 0.0], colour="#030303")],
    ),
    material="hole in the case",
    colour="#030303",
    finish="dark",
    standard="Kensington security slot, 7 x 3 mm",
    refs=[("AB3", "slot below the lock sign"), ("AB1", "lock sign, slot in the shade"), ("SPEC", "Kensington lock port")],
    build=["Cut a slot with rounded corners."],
)
