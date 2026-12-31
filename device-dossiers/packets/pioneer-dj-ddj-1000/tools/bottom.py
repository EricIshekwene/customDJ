# feet and screws of the bottom: first values, to be read from the exploded view
for i, (x, y, z) in enumerate(
    ((64.1, 40.0, 0.0), (643.9, 40.0, 0.0), (64.1, 313.0, 0.0), (643.9, 313.0, 0.0), (354.0, 176.6, 1.0))
):
    P.place(
        "foot",
        f"foot_{i + 1}",
        fr(x, "outer and middle feet in the front drawing", 1.0),
        est(y, "row not read yet", 15),
        z,
        parent="case_bottom",
    )
for i, (x, y) in enumerate(((45.0, 20.0), (663.0, 20.0), (45.0, 333.0), (663.0, 333.0))):
    P.place(
        "bottom_screw",
        f"bottom_screw_{i + 1}",
        est(x, "place not read yet", 15),
        est(y, "place not read yet", 15),
        2.0,
        face="bottom",
        parent="case_bottom",
    )
