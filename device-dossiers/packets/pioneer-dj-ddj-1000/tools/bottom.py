# feet, screws and label of the bottom: the places of the DDJ-1000SRT, which has the same bottom case (see pieces.py)
for i, (x, y, z) in enumerate(FEET):
    P.place("foot", f"foot_{i + 1}", photo(x, "SRTBOTTOM", SAME, 1.5), photo(y, "SRTBOTTOM", SAME, 1.5), z, parent="case_bottom")
for i, (x, y) in enumerate(SCREWS):
    P.place(
        "bottom_screw",
        f"bottom_screw_{i + 1}",
        photo(x, "SRTBOTTOM", SAME, 1.5),
        photo(y, "SRTBOTTOM", SAME, 1.5),
        12.0,
        face="bottom",
        parent="case_bottom",
    )
WHERE = "the photos of the DDJ-1000 show a label; place and size are those of the DDJ-1000SRT"
P.place("rating_label", "rating_label", est(565.5, WHERE, 5.0), est(110.3, WHERE, 5.0), 2.0, face="bottom", parent="case_bottom")
