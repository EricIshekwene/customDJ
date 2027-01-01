# both ends of the case: the pressed name field and, on the right end, the lock slot. Read from PP (right end) and B_FRONT (left end), laid flat through the solved cameras.
def _rr(w, h, r, n=6):
    return [
        [
            round(sx * (w / 2 - r) + r * math.cos(math.radians(a0 + 90 * i / n)), 2),
            round(sy * (h / 2 - r) + r * math.sin(math.radians(a0 + 90 * i / n)), 2),
        ]
        for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270))
        for i in range(n + 1)
    ]


P.part(
    "name_field",
    "Pressed name field on each end",
    "label",
    dict(
        w=photo(121.7, "PP", "outer edge of the groove, right end; 121 on the left end", 1.0),
        hgt=photo(19.6, "PP", "outer edge of the groove, right end; 20 on the left end", 1.0),
        protrude=est(0.1, "groove level with the end wall", 0.1),
    ),
    dims=dict(
        groove_w=photo(1.3, "PP", "dark line round the field", 0.4),
        corner_r=photo(4.5, "PP", "outer corner", 1.0),
        groove_depth=est(0.6, "read by eye from its shadow", 0.4),
        divider_from_logo_end=photo(25.0, "PP", "upright groove between the sign and the word", 1.0),
    ),
    profile=dict(
        what="shallow groove round the field and one upright groove; shown here as thin dark lines",
        solids=[dict(xy=_rr(121.7, 19.6, 4.5), holes=[_rr(119.1, 17.0, 3.2)], h=0.1, colour="#060607")],
        c="photo",
        src="PP",
        tol=1.0,
    ),
    look=dict(type="label"),
    material="pressed into the sheet of the end wall (est)",
    colour="#141415",
    finish="satin black like the shell",
    detail=[
        "The same field sits on both ends; the maker sign is toward the front on the right end and toward the rear on the left end.",
        "Inside it the maker name stands in pressed letters: leave the inside blank.",
    ],
    refs=[("PP", "right end"), ("AB5", "right end at a low angle"), ("B_FRONT", "left end of a real unit")],
    build=["Cut a rounded groove 0.6 mm deep into the end wall.", "Leave the lettering out."],
    unknown=["exact depth of the groove"],
)
P.part(
    "lock_slot",
    "Security lock slot with its dent",
    "socket",
    dict(
        w=photo(3.7, "PP", "dark opening", 0.5),
        hgt=photo(7.4, "PP", "dark opening", 0.5),
        recess=est(1.5, "dent read by eye", 0.8),
    ),
    dims=dict(
        dent_w=photo(12.5, "PP", "flat floor of the dent", 1.0),
        dent_outer_w=photo(14.3, "PP", "with its slope", 1.0),
        dent_top_above_desk=photo(23.0, "PP", "top of the round end", 1.0),
        dent_r=photo(6.5, "PP", "round upper end", 1.0),
        dent_depth=est(1.5, "read by eye", 0.8),
        corner_r=photo(0.7, "PP", "corners of the opening", 0.3),
    ),
    profile=dict(
        what="dark opening; the dent round it runs down to the lower edge of the wall",
        solids=[dict(box=[3.7, 7.4, 0.1], r=0.7, colour="#020202")],
        c="photo",
        src="PP",
        tol=0.5,
    ),
    look=dict(type="socket", style="lock_slot"),
    material="opening in the sheet",
    colour="#020202",
    finish="dark",
    refs=[("PP", "right end near the rear"), ("AB5", "the dent at a low angle")],
    build=[
        "Press a dent with a round top into the right end wall, open toward the lower edge.",
        "Cut the slot through its floor.",
    ],
    unknown=["depth of the dent"],
)
P.place(
    "name_field",
    "right.name_field",
    WW,
    photo(171.0, "PP", "right end laid flat", 1.0),
    photo(17.0, "PP", "right end laid flat", 1.0),
    face="right",
    parent="case",
)
P.place(
    "name_field",
    "left.name_field",
    0,
    photo(173.0, "B_FRONT", "left end laid flat; 171 on the other end", 3.0),
    photo(17.5, "B_FRONT", "left end laid flat", 1.5),
    face="left",
    parent="case",
)
P.place(
    "lock_slot",
    "right.lock_slot",
    WW,
    photo(13.9, "PP", "right end laid flat", 1.0),
    photo(11.5, "PP", "right end laid flat", 1.0),
    face="right",
    parent="case",
)
P.brand([112.5, 9.0, 229.5, 25.0], "PP", "maker sign and name, pressed", face="right")
P.brand([114.5, 9.5, 231.5, 25.5], "B_FRONT", "maker sign and name, pressed", face="left")
P.print(
    "printed_icon",
    [11.8, 15.8, 16.0, 20.4],
    "PP",
    face="right",
    icon="padlock (draw a plain one)",
    color=WHITE,
    outlines=[
        [
            [11.9, 15.8],
            [15.9, 15.8],
            [15.9, 18.6],
            [15.3, 18.6],
            [15.3, 19.6],
            [14.6, 20.3],
            [13.2, 20.3],
            [12.5, 19.6],
            [12.5, 18.6],
            [11.9, 18.6],
        ],
        [[13.2, 18.6], [14.6, 18.6], [14.6, 19.2], [14.2, 19.6], [13.6, 19.6], [13.2, 19.2]],
    ],
)
