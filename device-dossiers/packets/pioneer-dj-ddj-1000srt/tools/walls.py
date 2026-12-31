# ---- printing on the front and the rear wall; rect = [x0, z0, x1, z1], z above the desk -----------------------------------------
ZB = lambda r: [r[0], round(r[1] - Z0, 2), r[2], round(r[3] - Z0, 2)]
P.print("printed_text", ZB([263.54, 34.78, 277.53, 37.36]), "M36", face="front", text="PHONES", size_mm=2.58, color=WHITE)
P.brand(ZB([81.53, 18.39, 164.55, 38.17]), "M36", "software partner logo, white", face="front"), P.brand(
    ZB([524.92, 17.59, 644.92, 34.63]), "M36", "maker logo, white", face="front"
)
# label frames of the rear: a light grey band with dark letters on top, thin light frame round the sockets
for x0, x1, cuts in (
    (118.93, 180.63, ()),
    (187.78, 241.28, ()),
    (272.29, 435.78, (321.04, 354.03, 387.03)),
    (472.73, 614.29, (514.39, 550.70)),
):
    P.print(
        "printed_frame",
        ZB([round(x0 + 0.25, 2), 10.38, round(x1 - 0.25, 2), 44.88]),
        "M38",
        face="rear",
        line_mm=0.5,
        corner_r=1.0,
        color=LIGHT,
    )
    edges = [x0, *cuts, x1]
    for a, b in zip(edges, edges[1:]):
        P.print(
            "printed_box",
            ZB([a, 40.13, b, 45.13]),
            "M38",
            face="rear",
            color=LIGHT,
            corner_r=0.3,
            note="heading band with dark letters; round upper corners at the ends of the frame",
        )
    for x in cuts:
        P.print(
            "printed_line",
            ZB([round(x - 0.25, 2), 10.13, round(x + 0.25, 2), 40.13]),
            "M38",
            face="rear",
            points=[[x, round(10.13 - Z0, 2)], [x, round(40.13 - Z0, 2)]],
            line_mm=0.5,
            color=LIGHT,
        )
for text, r, heading in WD["rear"]:
    P.print("printed_text", r, "M38", face="rear", text=text, size_mm=round(r[3] - r[1], 2), color=DARK if heading else WHITE)
for r, what in (
    ([634.29, 39.39, 637.0, 43.46], "padlock with the letter K (security slot)"),
    ([216.95, 42.06, 219.69, 43.74], "laptop"),
    ([555.18, 13.79, 559.58, 18.2], "XLR socket with its three pins numbered"),
    ([95.48, 32.59, 99.52, 37.09], "power (circle open at the top with an upright line)"),
    ([72.75, 33.11, 75.85, 36.21], "minus sign in a diamond"),
    ([62.26, 33.11, 65.36, 36.21], "plus sign in a diamond"),
    ([66.9, 33.0, 71.4, 36.4], "polarity of the plug: dot in an open circle with two lines to the diamonds"),
    ([454.15, 15.56, 462.84, 23.1], "earth sign"),
):
    P.print("printed_icon", r, "M38", face="rear", icon=what, color=WHITE)
for x in (281.8, 426.38):
    P.print(
        "printed_dots",
        [round(x - 1.5, 2), 23.97, round(x + 1.5, 2), 24.97],
        "M38",
        face="rear",
        points=[[round(x - 1.0, 2), 24.47], [round(x + 1.0, 2), 24.47]],
        dot_mm=1.0,
        color=WHITE,
        note="two dots over the LINE / PHONO switch",
    )
P.brand([632.0, 6.0, 696.0, 14.0], "USEDREAR", "maker logo and software partner logo near the end of the wall", face="rear")
P.brand([124.0, 24.0, 246.0, 43.0], "USEDR", "maker logo on the right end", face="right"), P.brand(
    [108.0, 24.0, 230.0, 43.0], "USEDL", "maker logo on the left end", face="left"
)
