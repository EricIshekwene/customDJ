# ---- 3b. sockets, screws and the small pieces of the walls. On a wall the piece's own x runs right and its own y down as you look at that wall, z out of it
OPEN = "#030303"


def rca(ring_white):
    return [
        dict(rz=[[0, -1.0], [5.45, -1.0], [5.45, 0.3], [5.3, 0.45], [0, 0.45]], colour="#0e0e0f"),
        dict(
            rz=[[3.12, 0.4], [4.15, 0.4], [4.15, 6.35], [4.0, 6.85], [3.65, 7.05], [3.25, 6.9], [3.12, 6.7], [3.12, 0.4]],
            colour=GOLD,
            metal=True,
        ),
        dict(rz=[[1.7, 1.2], [3.12, 1.2], [3.12, 6.4], [2.9, 6.6], [1.85, 6.6], [1.7, 6.45], [1.7, 1.2]], colour=ring_white),
        dict(cyl=[3.4, 0.2], at=[0, 0, 1.1], colour=OPEN),
    ]


for col, code in (("white", "#eceae4"), ("red", "#c0202a")):
    P.part(
        f"rca_{col}",
        f"RCA socket, {col}",
        "socket",
        dict(
            dia=p(8.3, "REAL_REAR", "gold barrel", 0.3),
            h=t(7.05, "end 5.7 behind the edge of the plate, wall 1.35 in front of it", 0.3),
        ),
        look=dict(type="socket", style=f"rca_{col}"),
        dims=dict(
            flange_dia=p(10.9, "REAL_REAR+REAR_D", "black collar in its hole", 0.2),
            hole_dia=r(3.4, "hole for the pin", 0.3),
            insert_dia=p(6.24, "REAL_REAR", "coloured ring", 0.3),
            rear_protrude=t(5.7, "rear sockets: end behind the edge of the top plate", 0.3),
            opening_dia=t(10.95, "hole in the top plate (AUX pair)", 0.2),
        ),
        profile=dict(kind="solids", solids=rca(code), base="outer face of the wall", c="drw", src="REAR_D+REAL_REAR", tol=0.3),
        material="gold-plated barrel, plastic insert, black plastic collar",
        colour=GOLD,
        finish="polished, rolled front edge",
        standard="rca-jack",
        detail=["Real units have a black collar round each gold barrel; the maker's renders paint the collar gold."],
        refs=[
            ("REAR_D", "rings and pitch"),
            ("REAL_REAR", "real unit, straight on"),
            ("TOP", "length"),
            ("AB6", "close"),
            ("USED_REAR", "real unit, also the AUX pair on the top"),
        ],
        build=["Revolve barrel, insert and collar."],
    )
P.part(
    "combo_mic",
    "MIC 1 combo socket",
    "socket",
    dict(dia=t(24.15, "lip"), h=f(1.2, "lip above the panel", 0.15)),
    look=dict(type="socket", style="combo"),
    dims=dict(
        groove_r=[t(7.9, "ring-shaped groove for the XLR plug, inner", 0.15), t(10.0, "the same, outer", 0.15)],
        insert_dia=t(15.8, "disc with the holes", 0.2),
        jack_hole_dia=t(6.35, "hole for a 6.35 mm plug", 0.2),
        pin_hole_dia=t(2.3, "three contact holes", 0.3),
        pin_circle_r=t(4.5, "contact holes from the middle: left, right and front", 0.3),
        tab=[t(5.7, "black release tab, across", 0.3), t(3.8, "release tab, along", 0.3)],
        opening_dia=t(24.3, "hole in the plate", 0.2),
        groove_deep=est(12, "usual depth of a combo socket", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[10.0, -12.0], [12.07, -12.0], [12.07, 0.75], [11.65, 1.2], [10.3, 1.2], [10.0, 0.9], [10.0, -12.0]],
                colour="#0f0f10",
            ),
            dict(rz=[[0, -12.0], [7.9, -12.0], [7.9, 0.4], [7.6, 0.7], [0, 0.7]], colour="#111112"),
            dict(cyl=[6.35, 14.0], at=[0, 0, -11.5], cut=True),
        ]
        + [dict(cyl=[2.3, 14.0], at=[a, b, -11.5], cut=True) for a, b in ((-4.5, 0), (4.5, 0), (0, 4.5))]
        + [
            dict(cyl=[24.0, 0.3], at=[0, 0, -12.2], colour=OPEN),
            dict(box=[5.7, 3.8, 1.2], at=[0, -9.55, 0.4], r=0.5, bevel=0.25, colour="#0c0c0d"),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.25,
    ),
    material="black plastic",
    colour="#0f0f10",
    finish="satin",
    detail=["All black; the release tab lies at the rear edge."],
    standard="combo-xlr",
    refs=[("TOP", "all rings and holes"), ("TP", "from above"), ("TH_CORNER", "real unit, from the front"), ("USED_TOP", SEEN)],
    build=["Revolve lip and inner disc with the groove between them.", "Cut the four holes.", "Add the release tab."],
)
P.part(
    "jack_phones_top",
    "Headphones 1, 6.35 mm jack on the top",
    "socket",
    dict(dia=t(11.0, "ring"), h=f(0.9, "above the panel", 0.3)),
    look=dict(type="socket", style="jack_6_35 chrome"),
    dims=dict(
        hole_dia=t(7.0, "hole", 0.3), opening_dia=est(9.0, "hidden under the ring", 1.0), hole_deep=est(14, "usual depth", 4)
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [3.5, -2.5],
                    [4.4, -2.5],
                    [4.4, 0.0],
                    [5.5, 0.0],
                    [5.5, 0.35],
                    [5.0, 0.8],
                    [4.3, 0.9],
                    [3.8, 0.75],
                    [3.5, 0.3],
                    [3.5, -2.5],
                ],
                colour="#d2d3d5",
                metal=True,
            ),
            dict(cyl=[7.6, 0.4], at=[0, 0, -2.6], colour=OPEN),
        ],
        base="top face",
        c="drw",
        src="TOP+FRONT_D",
        tol=0.25,
    ),
    material="nickel-plated brass, black inside",
    colour="#d2d3d5",
    finish="polished",
    standard="jack-6-35",
    refs=[("TOP", "rings"), ("FRONT_D", "height"), ("TH_CORNER", "real unit"), ("TP", "from above"), ("AB4", "close")],
    build=["Revolve the polished ring, dark hole behind it."],
    unknown=["contacts"],
)


def xlr():
    pins = [(0, -4.05), (0, 4.05), (4.05, 0)]
    return [
        dict(
            rz=[
                [8.4, -0.5],
                [12.2, -0.5],
                [12.2, 0.55],
                [11.9, 0.85],
                [11.3, 0.85],
                [10.9, 0.45],
                [10.5, 0.35],
                [8.65, 0.35],
                [8.4, 0.1],
                [8.4, -0.5],
            ],
            colour="#121213",
        ),
        dict(rz=[[8.4, -12.5], [9.0, -12.5], [9.0, -0.4], [8.4, -0.4], [8.4, -12.5]], colour="#0b0b0c"),
        dict(cyl=[17.6, 0.5], at=[0, 0, -12.5], colour="#060607"),
        dict(box=[2.7, 5.1, 9.0], at=[-9.6, 0, -8.0], cut=True),
        dict(box=[0.4, 5.6, 9.0], at=[-10.9, 0, -8.2], colour=OPEN),
    ] + [
        dict(
            rz=[[0, -12.0], [1.2, -12.0], [1.2, -2.2], [0.95, -1.5], [0.5, -1.15], [0, -1.05]],
            at=[a, b, 0],
            colour="#dcdddf",
            metal=True,
        )
        for a, b in pins
    ]


P.part(
    "xlr_male",
    "XLR socket, male",
    "socket",
    dict(dia=r(24.4, "outer rim"), protrude=t(0.85, "rim in front of the wall", 0.3)),
    look=dict(type="socket", style="xlr_male"),
    dims=dict(
        rim_in_dia=r(22.6, "raised rim, inner edge", 0.2),
        face_dia=p(21.0, "REAL_REAR", "flat ring round the cup", 0.4),
        cup_dia=r(16.8, "dark cup", 0.2),
        pin_dia=p(2.4, "REAL_REAR", "pins with round ends", 0.3),
        pin_circle_r=r(4.05, "pins from the middle", 0.1),
        key_w=r(5.1, "guide slot at the left as seen from behind", 0.3),
        recess=est(12, "usual depth of a chassis plug", 3),
        pin_below_face=est(1.1, "the pins end just inside the cup in AB6", 0.8),
    ),
    profile=dict(kind="solids", solids=xlr(), base="outer face of the wall", c="drw", src="REAR_D+REAL_REAR", tol=0.25),
    material="black plastic shell, silver-plated pins",
    colour="#121213",
    finish="satin",
    detail=["Pins at the top, the bottom and the right as seen from behind; the guide slot of the shell is at the left."],
    standard="xlr-male",
    refs=[("REAR_D", "rings and pins"), ("REAL_REAR", "real unit, straight on"), ("AB6", "close"), ("BA", SEEN)],
    build=["Revolve rim, face and cup.", "Cut the guide slot.", "Add three pins with round ends."],
)


def jack(washer, washer_h, nut, nut_h, barrel, hole, long, turn, bright):
    s, z = [], 0.0
    if washer:
        s.append(
            dict(
                rz=[
                    [barrel / 2 - 0.2, -0.5],
                    [washer / 2, -0.5],
                    [washer / 2, washer_h - 0.2],
                    [washer / 2 - 0.25, washer_h],
                    [barrel / 2 - 0.2, washer_h],
                    [barrel / 2 - 0.2, -0.5],
                ],
                colour=STEEL,
                metal=True,
            )
        )
        z = washer_h
    q = nut / math.sqrt(3)
    s.append(
        dict(
            xy=[
                [round(q * math.sin(math.radians(a + turn)), 3), round(-q * math.cos(math.radians(a + turn)), 3)]
                for a in range(0, 360, 60)
            ],
            h=nut_h,
            at=[0, 0, z],
            colour=STEEL,
            metal=True,
        )
    )
    s.append(
        dict(
            rz=[
                [hole / 2, -3.0],
                [barrel / 2, -3.0],
                [barrel / 2, long - 0.7],
                [barrel / 2 - 0.35, long - 0.35],
                [hole / 2, long - 0.35],
                [hole / 2, -3.0],
            ],
            colour="#0d0d0e",
        )
    )
    top = z + nut_h + 0.2
    for k in range(int((long - 0.9 - top) / 0.75)):
        s.append(
            dict(
                rz=[
                    [barrel / 2 - 0.1, top + 0.75 * k],
                    [barrel / 2 + 0.16, top + 0.75 * k + 0.3],
                    [barrel / 2 - 0.1, top + 0.75 * k + 0.6],
                    [barrel / 2 - 0.1, top + 0.75 * k],
                ],
                colour="#0d0d0e",
            )
        )
    if bright:
        s.append(
            dict(
                rz=[
                    [hole / 2, long - 1.6],
                    [barrel / 2 - 0.5, long - 1.6],
                    [barrel / 2 - 0.5, long - 0.25],
                    [barrel / 2 - 0.9, long],
                    [hole / 2 + 0.3, long],
                    [hole / 2, long - 0.25],
                    [hole / 2, long - 1.6],
                ],
                colour="#d2d3d5",
                metal=True,
            )
        )
    s.append(dict(cyl=[hole + 0.4, 0.3], at=[0, 0, -2.9], colour=OPEN))
    return s


P.part(
    "jack_booth",
    "6.35 mm jack with washer and hexagon nut",
    "socket",
    dict(dia=r(18.2, "washer"), protrude=t(8.45, "end 7.1 behind the edge of the plate, wall 1.35 in front of it", 0.3)),
    look=dict(type="socket", style="jack_6_35 hex"),
    dims=dict(
        washer_h=est(0.64, "bright rim seen from the side in PP", 0.3),
        nut_af=f(14.0, "hexagon nut, across the flats", 0.2),
        nut_h=est(2.0, "seen from the side in AB2 and TH_FR", 0.5),
        barrel_dia=r(10.85, "threaded sleeve", 0.2),
        hole_dia=r(6.4, "hole", 0.2),
        front_protrude=t(9.2, "at the front: end 380.0 from the rear edge of the plate, wall at 370.8", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=jack(18.2, 0.64, 14.0, 2.0, 10.85, 6.4, 8.45, 0, True),
        base="outer face of the wall",
        c="drw",
        src="REAR_D+TOP+FRONT_D",
        tol=0.3,
    ),
    material="nickel-plated steel, black plastic sleeve, bright ring in its end",
    colour=STEEL,
    finish="polished washer and nut, black thread",
    standard="jack-6-35",
    detail=[
        "Three pieces: BOOTH left and right at the rear, MIC 2 at the front.",
        "The nut can stand at any angle; the drawing shows a corner at the top.",
    ],
    refs=[
        ("REAR_D", "washer, nut, sleeve, hole"),
        ("FRONT_D", "the same at the front"),
        ("TOP", "length"),
        ("REAL_REAR", "real unit"),
        ("AB2", "from the side"),
        ("USED_REAR", SEEN),
    ],
    build=["Washer, hexagon nut, black sleeve with thread, bright front ring."],
)
P.part(
    "jack_35",
    "Headphones 2, 3.5 mm jack with slotted nut",
    "socket",
    dict(
        dia=p(10.05, "TH_FRONT", "nut on the real unit; the drawing has 11.1", 0.25),
        protrude=t(4.0, "end 374.8 from the rear edge of the plate, wall at 370.8", 0.5),
    ),
    look=dict(type="socket", style="jack_3_5 nut"),
    dims=dict(
        sleeve_dia=p(8.0, "TH_FRONT", "black inside of the nut", 0.25),
        hole_dia=p(3.7, "TH_FRONT", "hole", 0.2),
        slot_w=p(2.0, "AB4+REAL", "two slots across the nut for the tool", 0.4),
        slot_deep=est(1.5, "seen in AB1", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[4.0, 0], [5.02, 0], [5.02, 3.6], [4.78, 3.9], [4.2, 3.9], [4.0, 3.7], [4.0, 0]], colour="#c4c5c7", metal=True
            ),
            dict(box=[13.0, 2.0, 3.0], at=[0, 0, 2.4], cut=True),
            dict(rz=[[1.85, 0], [4.0, 0], [4.0, 3.4], [3.5, 4.0], [2.15, 4.0], [1.85, 3.7], [1.85, 0]], colour="#0e0e0f"),
            dict(cyl=[3.8, 0.3], at=[0, 0, 0.1], colour=OPEN),
        ],
        base="outer face of the wall",
        c="photo",
        src="TH_FRONT+TOP+AB4",
        tol=0.3,
    ),
    material="nickel-plated nut, black plastic sleeve",
    colour="#c4c5c7",
    finish="polished nut, satin sleeve",
    standard="jack-3-5",
    detail=["A round nut with two slots lies round the black sleeve; the slots can stand at any angle."],
    refs=[
        ("FRONT_D", "rings"),
        ("TH_FRONT", "real unit, straight on"),
        ("AB4", "close"),
        ("REAL", "real unit"),
        ("TH_CORNER", "real unit, from above"),
    ],
    build=["Revolve the nut, cut the two slots.", "Black sleeve with its hole."],
)
P.part(
    "gnd_post",
    "GND post",
    "terminal",
    dict(dia=r(7.3, "knurled head"), protrude=t(11.25, "end 9.9 behind the edge of the plate, wall 1.35 in front of it", 0.5)),
    look=dict(type="terminal", style="ground"),
    dims=dict(
        slot_w=p(1.2, "REAL_REAR", "screwdriver slot", 0.3),
        slot_deep=est(1.0, "shadow in REAL_REAR and USED_REAR", 0.4),
        neck_dia=est(4.0, "thin foot at the wall in USED_REAR", 1.0),
        knurls=est(24, "not countable", 12),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[0, 0], [2.0, 0], [2.0, 1.6], [3.4, 1.7], [3.65, 2.0], [3.65, 10.6], [3.3, 11.1], [2.2, 11.25], [0, 11.25]],
                colour=NICKEL,
                metal=True,
            )
        ]
        + [
            dict(
                box=[0.4, 0.5, 8.2],
                at=[round(3.68 * math.sin(k * math.pi / 12), 3), round(-3.68 * math.cos(k * math.pi / 12), 3), 2.2],
                turn=15 * k,
                cut=True,
            )
            for k in range(24)
        ]
        + [dict(box=[1.2, 9.0, 3.0], at=[0, 0, 10.25], turn=45, cut=True)],
        base="outer face of the wall",
        c="drw",
        src="TOP+REAR_D+REAL_REAR",
        tol=0.4,
    ),
    material="nickel-plated metal",
    colour=NICKEL,
    finish="bright, straight knurl, slot across the end",
    detail=[
        "Real units have a flat end with a slot; the maker's renders show a smooth post with a cone-shaped end.",
        "The slot stands at any angle.",
    ],
    refs=[
        ("REAR_D", "end"),
        ("REAL_REAR", "real unit: slot and knurl"),
        ("TOP", "length"),
        ("USED_REAR", "real unit, from the side"),
        ("AB2", "render, from the side"),
    ],
    build=["Turned post on a thin foot, straight knurl, slot across the end."],
    unknown=["count of the knurls"],
)
RX, RZ = float(R["rocker"].x), float(R["rocker"].y)
ROCK = [
    (281.95, 0.9),
    (283.0, 2.5),
    (284.2, 4.3),
    (285.1, 5.5),
    (285.55, 5.75),
    (286.1, 5.6),
    (287.2, 4.95),
    (288.6, 4.1),
    (290.4, 3.3),
    (292.6, 2.6),
    (295.0, 2.0),
    (297.6, 1.45),
]
P.part(
    "power_switch",
    "POWER rocker switch",
    "switch",
    dict(
        w=r(21.14, "frame"),
        hgt=r(15.10, "frame"),
        protrude=t(6.55, "ridge 5.2 behind the edge of the plate, wall 1.35 in front of it", 0.4),
    ),
    look=dict(type="switch", style="rocker", cap_color="#131314"),
    dims=dict(
        frame_h=p(1.2, "BA+AB2", "frame in front of the wall", 0.4),
        rocker_w=r(15.9, "opening of the frame", 0.2),
        rocker_h=r(11.4, "opening of the frame", 0.2),
        dot_dia=r(1.7, "white dot", 0.2),
        dot_x=r(2.3, "dot to the right of the middle as seen from behind", 0.2),
        ridge_x=t(4.2, "ridge to the right of the middle as seen from behind", 0.4),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[21.14, 15.10, 1.2], r=1.0, bevel=0.3, colour="#161617"),
            dict(box=[15.9, 11.4, 4.0], at=[0, 0.05, 0.3], cut=True),
            dict(box=[15.8, 11.3, 0.1], at=[0, 0.05, 0.32], colour=OPEN),
            dict(
                pts=[[round(RX - x, 3), round(h + 0.8, 3)] for x, h in ROCK] + [[-7.84, 0.4], [7.81, 0.4]],
                d=11.0,
                at=[0, 0.05, 0],
                colour="#131314",
            ),
            dict(cyl=[1.7, 0.08], at=[2.3, 0.05, 5.5], axis=[-0.5, 0, 0.866], colour="#e8e8e8"),
        ],
        base="outer face of the wall",
        c="drw",
        src="REAR_D+TOP",
        tol=0.4,
    ),
    material="black plastic",
    colour="#131314",
    finish="fine texture",
    detail=[
        "Seen from behind the ON side is at the right; that side is raised in the drawing and in the pictures, the white dot lies on its slope.",
        "The side outline follows the same switch of the sister mixer RMX-60 Digital, read from its top drawing.",
    ],
    motion=dict(kind="rocker", axis="z", range_deg=est(16, "usual rocker", 6)),
    standard="rocker-switch",
    refs=[
        ("REAR_D", "frame, opening, dot"),
        ("TOP", "ridge behind the plate"),
        ("REAL_REAR", "real unit"),
        ("AB2", "from the side"),
        ("BA", SEEN),
    ],
    build=["Frame, opening, rocker with its ridge, white dot."],
)
iec_open = lambda k=0.0: [
    [-12.63 - k, -3.0 - k * 0.4],
    [-7.2 - k * 0.4, -8.45 - k],
    [7.2 + k * 0.4, -8.45 - k],
    [12.63 + k, -3.0 - k * 0.4],
    [12.63 + k, 6.2 + k * 0.4],
    [10.4 + k * 0.4, 8.44 + k],
    [-10.4 - k * 0.4, 8.44 + k],
    [-12.63 - k, 6.2 + k * 0.4],
]
P.part(
    "iec_inlet",
    "Mains inlet IEC C14",
    "socket",
    dict(w=r(31.76, "outer body"), hgt=r(23.26, "outer body"), protrude=t(1.0, "in front of the wall", 0.4)),
    look=dict(type="socket", style="iec"),
    dims=dict(
        corner_r=r(4.0, "outer corners", 0.4),
        inner_w=r(25.26, "opening"),
        inner_h=r(16.89, "opening"),
        chamfer=r(5.5, "two upper corners cut at 45 degrees", 0.4),
        pin_w=r(2.2, "pin", 0.2),
        pin_h=r(4.2, "pin", 0.2),
        pin_pitch=r(14.1, "outer pins", 0.1),
        earth_offset=r(4.1, "middle pin above the others", 0.15),
        recess=est(16, "usual depth of a C14 inlet", 3),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(xy=round_rect(31.76, 23.26, 4.0), holes=[iec_open()], h=0.75, colour="#1b1b1c"),
            dict(xy=round_rect(31.2, 22.7, 3.75), holes=[iec_open()], h=0.25, at=[0, 0, 0.75], colour="#1b1b1c"),
            dict(xy=iec_open(0.9), holes=[iec_open()], h=16.0, at=[0, 0, -16.0], colour="#121213"),
            dict(xy=iec_open(0.9), h=0.5, at=[0, 0, -16.4], colour="#0a0a0b"),
        ]
        + [
            dict(box=[2.2, 4.2, 14.0], at=[x, y, -16.0], r=0.3, bevel=0.5, colour="#d9b36a" if x else "#d9b36a", metal=True)
            for x, y in ((0.0, -2.0), (7.05, 2.1), (-7.05, 2.1))
        ],
        base="outer face of the wall",
        c="drw",
        src="REAR_D",
        tol=0.25,
    ),
    material="black plastic, brass pins",
    colour="#1b1b1c",
    finish="satin",
    standard="iec-c14",
    refs=[("REAR_D", "outline, opening, pins"), ("REAL_REAR", "real unit"), ("AB6", "close"), ("AB2", "from the side")],
    build=["Body with 4 mm corners, sunk opening with two cut corners at the top, three flat brass pins."],
)
P.part(
    "usb_b",
    "USB type B socket behind its opening",
    "socket",
    dict(w=r(12.7, "opening in the wall"), hgt=r(11.2, "opening in the wall"), h=est(0.3, "nothing stands out of the wall", 0.3)),
    look=dict(type="socket", style="usb_b"),
    dims=dict(
        shell_w=p(11.9, "REAL_REAR", "steel shell", 0.3),
        shell_below_wall=est(0.5, "the shell lies slightly behind the wall in AB6", 0.4),
        opening_w=p(8.8, "REAL_REAR", "red inside", 0.4),
        opening_h=p(7.8, "REAL_REAR", "red inside", 0.4),
        tongue_w=p(5.7, "REAL_REAR", "tongue", 0.3),
        tongue_h=p(3.3, "REAL_REAR", "tongue", 0.3),
        recess=est(9, "usual depth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=round_rect(11.9, 10.6, 0.5),
                holes=[[[-4.4, 3.4], [-4.4, -2.5], [-2.7, -4.4], [2.7, -4.4], [4.4, -2.5], [4.4, 3.4]]],
                h=10.0,
                at=[0, 0, -10.5],
                colour="#c9c6c0",
                metal=True,
            ),
            dict(
                xy=[[-4.4, 3.4], [-4.4, -2.5], [-2.7, -4.4], [2.7, -4.4], [4.4, -2.5], [4.4, 3.4]],
                h=0.3,
                at=[0, 0, -10.0],
                colour="#7a1712",
            ),
            dict(
                xy=[[-4.38, 3.38], [-4.38, -2.5], [-2.7, -4.38], [2.7, -4.38], [4.38, -2.5], [4.38, 3.38]],
                holes=[[[-4.0, 3.0], [-4.0, -2.3], [-2.55, -4.0], [2.55, -4.0], [4.0, -2.3], [4.0, 3.0]]],
                h=9.4,
                at=[0, 0, -10.0],
                colour="#b4231a",
            ),
            dict(box=[5.7, 3.3, 8.6], at=[0, -0.75, -10.0], bevel=0.3, colour="#e8432e"),
        ],
        base="outer face of the wall",
        c="photo",
        src="REAL_REAR+REAR_D",
        tol=0.4,
    ),
    material="steel shell, red plastic",
    colour="#c9c6c0",
    finish="bright shell",
    standard="usb-b-receptacle",
    detail=[
        "Two pieces, USB B and USB A (the names of the two ports). The inside is bright red.",
        "It stands behind a square opening of the wall.",
    ],
    refs=[("REAR_D", "openings"), ("REAL_REAR", "real unit: red inside"), ("AB6", "close"), ("USED_REAR", SEEN)],
    build=[
        "Cut the opening in the wall.",
        "Shell 0.5 behind it, opening with two cut corners at the top, red lining and tongue.",
    ],
)
P.part(
    "usb_hub_port",
    "USB type A port of the hub behind its opening",
    "socket",
    dict(
        w=r(12.97, "opening in the wall"), hgt=r(6.08, "opening in the wall"), h=est(0.3, "nothing stands out of the wall", 0.3)
    ),
    look=dict(type="socket", style="usb_a"),
    dims=dict(
        shell_below_wall=est(0.6, "seen in AB6", 0.4),
        tongue_w=est(11.1, "standard type A tongue", 0.4),
        tongue_h=est(1.84, "standard type A tongue", 0.2),
        recess=est(10, "usual depth", 2),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=round_rect(12.95, 6.0, 0.4),
                holes=[round_rect(12.2, 5.12, 0.3)],
                h=11.0,
                at=[0, 0, -11.6],
                colour="#c9c6c0",
                metal=True,
            ),
            dict(box=[12.2, 5.12, 0.3], at=[0, 0, -11.6], colour="#0a0a0b"),
            dict(box=[11.1, 1.84, 9.6], at=[0, -1.0, -11.5], bevel=0.2, colour="#17171a"),
        ],
        base="outer face of the wall",
        c="drw",
        src="REAR_D+AB6",
        tol=0.4,
    ),
    material="steel shell, black plastic tongue",
    colour="#c9c6c0",
    finish="bright shell",
    standard="usb-a-receptacle",
    detail=["Two pieces, one above the other, each in a white printed frame."],
    refs=[("REAR_D", "openings"), ("AB6", "close"), ("REAL_REAR", "real unit"), ("AB2", SEEN)],
    build=["Cut the opening in the wall.", "Shell 0.6 behind it with a black tongue in its upper half."],
)
P.part(
    "lock_slot",
    "Security slot",
    "socket",
    dict(w=r(3.45, "slot", 0.15), hgt=r(7.4, "slot", 0.15), h=est(0.1, "an opening", 0.1)),
    look=dict(type="socket", style="kensington"),
    dims=dict(corner_r=r(0.7, "corner", 0.4), place_z=p(43.75, "TPS_REAR", "middle above the desk; the drawing has 46.5", 0.2)),
    profile=dict(
        kind="solids",
        solids=[
            dict(box=[5.5, 9.5, 0.5], at=[0, 0, -4.5], colour="#020202"),
            dict(xy=round_rect(5.5, 9.5, 0.9), holes=[round_rect(3.5, 7.45, 0.6)], h=3.0, at=[0, 0, -4.3], colour="#0b0b0c"),
        ],
        base="outer face of the wall",
        c="drw",
        src="REAR_D+REAL_REAR",
        tol=0.2,
    ),
    material="opening in the rear wall, dark plate behind it",
    colour="#020202",
    finish="dark",
    standard="kensington-slot",
    refs=[("REAR_D", "slot"), ("REAL_REAR", "place on a real unit"), ("BA", SEEN)],
    build=["Cut the slot; a dark box shows behind it."],
)
P.part(
    "lock_dimple",
    "Small round dimple under the security slot",
    "other",
    dict(dia=r(3.6, "dimple", 0.2), h=est(0.2, "slightly sunk", 0.15)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[
            dict(rz=[[1.35, 0.0], [1.8, 0.0], [1.8, 0.05], [1.5, 0.16], [1.35, 0.05], [1.35, 0.0]], colour="#0e0e0f"),
            dict(cyl=[2.7, 0.03], colour="#161617"),
        ],
        base="outer face of the wall",
        c="drw",
        src="REAR_D",
        tol=0.2,
    ),
    material="pressed into the sheet",
    colour="#0e0e0f",
    finish="as the wall",
    detail=["Two of them hold the steel piece of the security slot inside; they are blind."],
    refs=[("REAR_D", "two circles"), ("REAL_REAR", "real unit"), ("AB2", SEEN)],
    build=["Press two shallow round dimples."],
)
cross = lambda dia, z, deep=0.5, turn=0: [
    dict(box=[round(0.5 * dia, 2), round(0.13 * dia, 2), 1.0], at=[0, 0, round(z - deep, 3)], turn=turn, cut=True),
    dict(box=[round(0.13 * dia, 2), round(0.5 * dia, 2), 1.0], at=[0, 0, round(z - deep, 3)], turn=turn, cut=True),
]


def screw(id, name, dia, h, colour, finish, refs, src, tol=0.15, extra=(), dims=None, metal=False, detail=(), turn=20, rz=None):
    P.part(
        id,
        name,
        "screw",
        dict(dia=dia, h=h),
        look=dict(type="screw"),
        dims=dict(dict(cross_w=est(round(0.5 * float(dia), 1), "cross recess, about half the head", 0.5)), **(dims or {})),
        profile=dict(
            kind="solids",
            solids=[
                dict(
                    rz=rz
                    or [
                        [0, 0],
                        [float(dia) / 2, 0],
                        [float(dia) / 2, float(h) * 0.35],
                        [float(dia) * 0.42, float(h) * 0.75],
                        [float(dia) * 0.25, float(h) * 0.96],
                        [0, float(h)],
                    ],
                    colour=colour,
                    metal=metal,
                )
            ]
            + cross(float(dia), float(h), min(0.8, 0.6 * float(h)), turn)
            + list(extra),
            base="surface it sits on",
            c=src[0],
            src=src[1],
            tol=tol,
        ),
        material="steel",
        colour=colour,
        finish=finish,
        detail=list(detail),
        refs=refs,
        build=["Head by its outline, cross recess (Phillips)."],
    )


screw(
    "screw_top",
    "Countersunk screw of the top plate",
    t(4.82, "head with its ring"),
    est(0.15, "flat head, level with the panel", 0.15),
    "#19191a",
    "black, satin",
    [
        ("TOP", "place and size"),
        ("TP", "ring and cross"),
        ("TPS_TOP", "all twelve on a real unit"),
        ("TPS_XF", "real unit, close"),
        ("AB4", "close"),
    ],
    ("drw", "TOP"),
    dims=dict(ring_dia=t(3.7, "inner ring of the head", 0.3)),
    detail=["Twelve pieces; the drawing leaves out the one under GAIN of channel 3."],
)
screw(
    "screw_crossfader",
    "Screw of the crossfader plate",
    t(5.7, "head"),
    est(0.35, "low round head", 0.25),
    "#19191a",
    "black, satin",
    [("TOP", "place and size"), ("AB4", "close"), ("TH_XF", "real unit, close")],
    ("drw", "TOP"),
)
screw(
    "screw_wall",
    "Round-head screw of the rear wall and the ends",
    r(6.2, "head"),
    p(1.2, "AB1+AB2", "head in front of the wall", 0.4),
    "#141415",
    "black, glossy",
    [
        ("REAR_D", "place and size"),
        ("REAL_REAR", "real unit"),
        ("AB6", "close"),
        ("AB2", "from the side, also on the end"),
        ("REAL", "on the left end of a real unit"),
    ],
    ("drw", "REAR_D"),
    detail=[
        "Twelve on the rear wall between the RCA blocks, at the XLR sockets and at the lower edge, two beside the mains inlet, two on each end near the upright edges."
    ],
)
screw(
    "screw_usb",
    "Small screw over a USB socket",
    r(3.2, "head"),
    est(0.7, "small round head", 0.3),
    "#141415",
    "black",
    [("REAR_D", "place and size"), ("REAL_REAR", "real unit"), ("AB6", "close")],
    ("drw", "REAR_D"),
)
TEETH = [dict(cyl=[8.0, 0.35], colour="#b9babc", metal=True)] + [
    dict(
        box=[1.35, 1.1, 0.5],
        at=[round(3.75 * math.sin(math.radians(a)), 3), round(-3.75 * math.cos(math.radians(a)), 3), 0],
        turn=a,
        colour="#d5d6d8",
        metal=True,
        r=0.3,
    )
    for a in range(0, 360, 36)
]
screw(
    "screw_earth",
    "Earth screw with toothed washer",
    r(6.2, "head", 0.2),
    est(1.7, "round head on its washer", 0.4),
    "#141415",
    "black head on a bright washer",
    [("REAR_D", "head and teeth"), ("REAL_REAR", "real unit: bright washer"), ("BA", SEEN)],
    ("drw", "REAR_D"),
    extra=TEETH,
    dims=dict(washer_dia=r(8.4, "tips of the teeth", 0.3), teeth=p(10, "REAL_REAR", "ten or eleven teeth", 1)),
    detail=["Bright toothed washer under a black screw."],
)
P.part(
    "dish_screw",
    "Black screw in a pressed dish",
    "screw",
    dict(
        dia=f(10.05, "dish"),
        h=p(0.4, "REAL+AB1", "top of the head in front of the wall: 0.4 on a real unit, about 1 in the render", 0.5),
    ),
    look=dict(type="screw"),
    dims=dict(
        head_dia=f(5.6, "screw head: 5.35 in the drawing, 5.4 to 6.2 in the pictures", 0.4),
        dish_deep=est(1.5, "shadow in AB1 and REAL", 0.6),
        dish_floor_dia=f(8.05, "flat floor round the head"),
        cross_w=est(2.8, "cross recess, about half the head", 0.5),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[
                    [0, -2.7],
                    [4.3, -2.7],
                    [5.02, -1.2],
                    [5.02, -0.02],
                    [4.9, -0.12],
                    [4.45, -0.7],
                    [4.02, -1.35],
                    [3.6, -1.5],
                    [0, -1.5],
                    [0, -2.7],
                ],
                colour=BLACK,
            ),
            dict(rz=[[0, -1.5], [2.8, -1.5], [2.8, -0.45], [2.5, 0.1], [1.6, 0.36], [0, 0.42]], colour="#101011"),
        ]
        + cross(5.6, 0.42, 0.9, 25),
        base="outer face of the wall",
        c="drw",
        src="FRONT_D+REAR_D+REAL",
        tol=0.4,
    ),
    material="steel",
    colour="#101011",
    finish="black, glossy",
    detail=[
        "The wall is pressed inward to a round dish; the screw sits in it and its head comes up to the surface of the wall.",
        "Three in the front wall, three in the rear wall, three in each end.",
    ],
    refs=[
        ("FRONT_D", "dish and head"),
        ("REAR_D", "the same in the rear wall"),
        ("AB1", "front and left end, from the side"),
        ("REAL", "real unit, close"),
        ("AB2", "rear"),
    ],
    build=["Press a round dish 1.5 mm deep into the wall.", "Set the screw at its bottom."],
)
P.part(
    "wall_tab",
    "Bent edge of a mounting tab between two relief notches",
    "strip",
    dict(
        w=f(13.5, "between the notches", 0.3),
        hgt=est(1.1, "bend of the sheet", 0.3),
        h=est(0.1, "it does not stand out of the wall", 0.1),
    ),
    look=dict(type="bezel"),
    dims=dict(
        notch_w=f(1.9, "each notch, round at the bottom", 0.3),
        notch_pitch=f(15.4, "notch to notch", 0.2),
        bright_w=p(9.4, "REAL", "bright line on the bend", 0.8),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(cyl=[1.1, 13.5], axis=[1, 0, 0], at=[-6.75, 0, -0.5], colour=BLACK),
            dict(cyl=[1.16, 9.4], axis=[1, 0, 0], at=[-4.7, 0, -0.5], colour="#8d8f92", metal=True),
        ],
        base="outer face of the wall",
        c="drw",
        src="FRONT_D+REAL",
        tol=0.3,
    ),
    material="sheet steel, painted, worn or bright at the bend",
    colour="#8d8f92",
    finish="bright line",
    detail=[
        "The wall's upper edge is bent inward here to carry the top plate; the bend shines on real units.",
        "Two at the front, two at the rear.",
    ],
    refs=[
        ("FRONT_D", "both notches"),
        ("REAR_D", "both notches"),
        ("REAL", "bright line, real unit"),
        ("USED_REAR", "rear, real unit"),
        ("BA", "dark notches"),
    ],
    build=["Cut two small notches with round ends into the upper edge of the wall.", "Bend the piece between them inward."],
)
U_ = lambda v, how, tol=0.4: p(v, "TH_BOTTOM", how, tol)
screw(
    "screw_foot",
    "Screw in the hollow of a foot",
    U_(7.3, "head"),
    est(1.0, "round head", 0.4),
    "#17171a",
    "black, satin",
    [("TH_BOTTOM", "all four from below"), ("FRONT_D", "feet")],
    ("photo", "TH_BOTTOM"),
    tol=0.5,
    detail=["Four pieces, one in each foot; cross recess."],
)
P.part(
    "bottom_dish_screw",
    "Pressed dimple with a stud in the underside",
    "screw",
    dict(
        dia=U_(18.0, "dimple, its soft outer edge", 1.0),
        h=est(0.3, "a shallow dimple; its depth can not be read from straight below", 0.3),
    ),
    look=dict(type="screw"),
    dims=dict(ring_dia=U_(9.3, "ring round the stud"), stud_dia=U_(2.8, "bright end of the stud")),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                rz=[[4.65, 0.0], [9.0, 0.0], [9.0, 0.03], [7.9, 0.16], [6.6, 0.05], [4.65, 0.04], [4.65, 0.0]], colour="#161617"
            ),
            dict(rz=[[0.0, 0.0], [4.65, 0.0], [4.65, 0.12], [4.3, 0.2], [3.9, 0.08], [0.0, 0.08]], colour="#131314"),
            dict(rz=[[0.0, 0.0], [1.4, 0.0], [1.4, 0.24], [1.2, 0.3], [0.0, 0.3]], colour="#b9babc", metal=True),
        ],
        base="underside of the case",
        c="photo",
        src="TH_BOTTOM",
        tol=0.6,
    ),
    material="pressed sheet, steel stud",
    colour="#161617",
    finish="black paint, bright end of the stud",
    detail=["Four of them; a post inside the case is fixed here."],
    refs=[("TH_BOTTOM", "all four"), ("FRONT_D", "the case's lower edge")],
    build=["Press a flat dimple with a soft edge.", "Set the bright stud end into its middle."],
)
P.part(
    "bottom_screw",
    "Pressed-in hexagon nut with a screw end in the underside",
    "screw",
    dict(dia=U_(6.9, "hexagon over its corners", 0.6), h=est(0.12, "almost level with the sheet", 0.1)),
    look=dict(type="screw"),
    dims=dict(
        af=U_(6.0, "faint hexagon, across the flats", 0.5),
        hole_dia=U_(3.1, "dark ring round the screw end"),
        screw_dia=U_(2.2, "bright screw end"),
    ),
    profile=dict(
        kind="solids",
        solids=[
            dict(
                xy=[
                    [
                        round(6.0 / math.sqrt(3) * math.sin(math.radians(60 * k)), 3),
                        round(6.0 / math.sqrt(3) * math.cos(math.radians(60 * k)), 3),
                    ]
                    for k in range(6)
                ],
                h=0.06,
                colour="#19191a",
            ),
            dict(cyl=[3.1, 0.07], colour=OPEN),
            dict(cyl=[2.2, 0.12], colour="#a9aaac", metal=True),
        ],
        base="underside of the case",
        c="photo",
        src="TH_BOTTOM",
        tol=0.6,
    ),
    material="steel",
    colour="#19191a",
    finish="black paint over the nut, bright screw end",
    detail=["Four of them in a rectangle of 141.3 x 58.3 mm; they hold a board or a plate inside."],
    refs=[("TH_BOTTOM", "all four"), ("FRONT_D", "the case's lower edge")],
    build=["Faint hexagon level with the sheet, dark ring, bright screw end."],
)
P.part(
    "bottom_hole",
    "Small round hole in the underside",
    "other",
    dict(dia=U_(3.4, "hole"), h=est(0.05, "a hole", 0.05)),
    look=dict(type="label"),
    profile=dict(
        kind="solids",
        solids=[dict(cyl=[3.4, 0.05], colour="#020202")],
        base="underside of the case",
        c="photo",
        src="TH_BOTTOM",
        tol=0.5,
    ),
    material="hole in the sheet",
    colour="#020202",
    finish="dark",
    refs=[("TH_BOTTOM", "four of them beside the feet"), ("FRONT_D", "the case's lower edge")],
    build=["Drill the hole."],
)
P.part(
    "rating_label",
    "Rating label under the case",
    "label",
    dict(w=U_(72.7, "label", 0.6), d=U_(42.2, "label", 0.6), h=est(0.1, "sticker", 0.05)),
    look=dict(type="label"),
    dims=dict(corner_r=U_(1.6, "corner")),
    profile=dict(
        kind="solids",
        solids=[dict(box=[72.7, 42.2, 0.1], r=1.6, colour="#a9abad")],
        base="underside of the case",
        c="photo",
        src="TH_BOTTOM",
        tol=0.6,
    ),
    material="foil sticker",
    colour="#a9abad",
    finish="silver-grey, black print",
    detail=[
        'Its words, line by line: "Reloop - a division of" (bold), "Global Distribution GmbH & Co. KG", "Schuckertstr. 28", "48153 Muenster / Germany"; beside them the maker\'s logo (leave blank), "www.reloop.com" (bold), "Designed by Reloop Germany", "Assembled in China"; then "Name: RMX-95", "Voltage: AC IN 100-240 V ~ 50/60 Hz / 29W", "CID#: CE2110181", "Serial No.:" with a white sticker for the number (leave it blank) and a row of approval signs (leave blank).',
        "It can be read when you stand at the front edge and look at the underside; it lies near the rear edge.",
    ],
    refs=[("TH_BOTTOM", "place, size and words"), ("SPEC", "power data that it repeats")],
    build=["Thin silver-grey rectangle; print the words in black or leave it blank."],
)
# ---- single pieces on sale
P.spare(
    "fader_cap",
    "231170",
    "https://www.reloop.com/media/catalog/product/2/3/231170_Reloop_PP.jpg",
    "https://www.reloop.com/reloop-fader-cap-set-white",
    "the maker's fader cap set in white: same shape, five caps, one from below",
)
P.spare(
    "knob_white",
    "231175",
    "https://www.reloop.com/media/catalog/product/2/3/231175_Reloop_PP.jpg",
    "https://www.reloop.com/reloop-knob-cap-set-white",
    "the maker's knob cap set in white: eight caps, one from below with its D-shaped hole",
)
P.spare(
    "crossfader_bed",
    "234052",
    "https://www.reloop.com/media/catalog/product/2/3/234052_Reloop_PP.jpg",
    "https://www.reloop.com/reloop-rmx-innofader",
    "the maker's extra crossfader for the RMX mixers: body, lever, cable, cap",
)
